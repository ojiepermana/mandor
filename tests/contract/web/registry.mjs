import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const name = '@ojiepermana/angular';
const pinned = JSON.parse(readFileSync('package.json')).dependencies[name];
const view = spec => JSON.parse(execFileSync('npm', [
  'view', name + '@' + spec, 'version', 'peerDependencies', 'engines', 'dist.integrity',
  '--json', '--registry=https://registry.npmjs.org', '--fetch-retries=0'
], { timeout: 30000, stdio: ['ignore', 'pipe', 'ignore'] }));

export function checkRegistry(query, expected = pinned) {
  let latest;
  try {
    latest = query('latest');
  } catch {
    throw Error('Registry tidak tersedia. Resolusi baru dihentikan.');
  }
  if (latest.version !== expected) {
    const peers = new Set([...Object.keys(query(expected).peerDependencies), ...Object.keys(latest.peerDependencies)]);
    const previous = query(expected).peerDependencies;
    const changes = [...peers].filter(key => previous[key] !== latest.peerDependencies[key])
      .map(key => key + ' ' + previous[key] + ' → ' + latest.peerDependencies[key]);
    throw Error(`Tag berubah ${expected} → ${latest.version}. Periksa ulang peer: ${changes.join(', ') || 'rentang tetap'}.`);
  }
  return latest;
}

if (import.meta.main) {
  const metadata = checkRegistry(view);
  console.log(new Date().toISOString(), process.version, process.platform, process.arch);
  console.log(JSON.stringify(metadata, null, 2));
}
