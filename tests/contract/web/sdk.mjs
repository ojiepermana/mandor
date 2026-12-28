import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFileSync, readdirSync, renameSync, writeFileSync } from 'node:fs';

function generate() {
  const log = execFileSync('node_modules/.bin/ng', [
    'generate', '@ojiepermana/angular:sdk', '--config', 'sdk.config.json'
  ], { encoding: 'utf8' });
  console.log(log.split('\n')[0]);
  const hash = createHash('sha256');
  const files = readdirSync('generated', { recursive: true, withFileTypes: true })
    .filter(file => file.isFile())
    .map(file => file.parentPath + '/' + file.name)
    .sort();
  for (const name of files) {
    hash.update(name).update('\0').update(readFileSync(name)).update('\0');
  }
  return hash.digest('hex');
}

function check(hash, baseline) {
  if (hash !== baseline) throw Error(`SDK berubah. Tinjau operationId, model dan layanan. ${baseline} → ${hash}`);
}

// Hanya di workspace sementara milik matrix.mjs.
const first = generate();
renameSync('generated', 'first');
const second = generate();
console.log('SHA256 SDK', first, second);
assert.equal(second, first, 'Dua hasil generator berbeda');
const baseline = readFileSync('sdk.sha256', 'utf8').trim();
check(second, baseline);

const input = readFileSync('openapi.yaml', 'utf8');
renameSync('generated', 'second');
try {
  writeFileSync('openapi.yaml', input.replace('listDeployments', 'renamedList'));
  const drift = generate();
  assert.throws(() => check(drift, baseline), /SDK berubah/);
  console.log('Perubahan operationId diblokir', drift);
  renameSync('generated', 'drift');
} finally {
  writeFileSync('openapi.yaml', input);
  renameSync('second', 'generated');
}
