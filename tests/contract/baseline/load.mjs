import http from 'node:http';
import { setTimeout as sleep } from 'node:timers/promises';

const smoke = process.argv[2] === 'smoke';
const duration = smoke ? 6000 : 300000;
const samples = smoke ? 20 : 1000;
const probes = smoke ? 2 : 30;
const schedule = [];
for (let i = 1; i <= samples; i++) {
  schedule.push({ at: (i - 1) * 300, path: i % 20 ? '/v1/approval' : '/v1/approval?fault=1' });
}
for (let i = 0; i < probes; i++) {
  schedule.push({ at: 150 + i * duration / probes, path: '/health' });
}
schedule.sort((a, b) => a.at - b.at);

function counters() {
  return { requests: 0, responses: 0, http200: 0, http5xx: 0, errors: 0, late: 0, times: [] };
}

const client = { synthetic: counters(), probes: counters() };
const startUtc = new Date().toISOString();
const start = performance.now();
async function waitUntil(target) {
  while (performance.now() < target) await sleep(target - performance.now());
}

function measure(path) {
  const counts = path === '/health' ? client.probes : client.synthetic;
  const begin = performance.now();
  counts.requests++;
  return new Promise(resolve => {
    const request = http.get({ host: 'approval-api', port: 8080, path, agent: false });
    const timer = setTimeout(() => request.destroy(), 2000);
    request.on('response', response => {
      response.resume();
      response.on('end', () => {
        counts.responses++;
        if (response.statusCode === 200) counts.http200++;
        if (response.statusCode >= 500 && response.statusCode < 600) counts.http5xx++;
        const end = performance.now();
        counts.times.push(end - begin);
        if (end >= start + duration) counts.late++;
      });
    });
    request.on('error', () => counts.errors++);
    request.on('close', () => {
      clearTimeout(timer);
      resolve();
    });
  });
}

const pending = [];
for (const { at, path } of schedule) {
  await waitUntil(start + at);
  pending.push(measure(path));
}
await Promise.all(pending);
await waitUntil(start + duration);
const elapsedMs = Math.round(performance.now() - start);
for (const counts of Object.values(client)) {
  const times = counts.times.sort((a, b) => a - b);
  delete counts.times;
  const quantile = p => Number(times[Math.ceil(p * times.length) - 1]?.toFixed(3));
  counts.latencyMs = { p50: quantile(0.5), p95: quantile(0.95), max: quantile(1) };
}
console.log(JSON.stringify({ startUtc, elapsedMs, client }));
