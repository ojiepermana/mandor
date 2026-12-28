import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';

const name = '@ojiepermana/angular';
const versions = JSON.parse(readFileSync('package.json')).dependencies;
const pinned = versions[name];
const view = spec => JSON.parse(execFileSync('npm', [
  'view', name + '@' + spec, 'version', 'peerDependencies', 'engines', 'dist.integrity',
  '--json', '--registry=https://registry.npmjs.org', '--fetch-retries=0'
], { timeout: 30000, stdio: ['ignore', 'pipe', 'ignore'] }));

export function checkRegistry(query, expected = pinned) {
  let latest, previous;
  try {
    latest = query('latest');
    if (latest.version !== expected) previous = query(expected).peerDependencies;
  } catch {
    throw Error('Registry tidak tersedia. Resolusi baru dihentikan.');
  }
  if (latest.version !== expected) {
    const next = latest.peerDependencies ?? {};
    const peers = new Set([...Object.keys(previous), ...Object.keys(next)]);
    const changes = [...peers].filter(key => previous[key] !== next[key])
      .map(key => key + ' ' + previous[key] + ' → ' + next[key]);
    throw Error(`Tag berubah ${expected} → ${latest.version}. Periksa ulang peer: ${changes.join(', ') || 'rentang tetap'}.`);
  }
  return latest;
}

if (import.meta.main) {
  const metadata = checkRegistry(view);
  console.log(new Date().toISOString(), process.version, process.platform, process.arch);
  console.log(JSON.stringify(metadata, null, 2));
  const artifact = readFileSync('bun.lock', 'utf8').split('\n').find(line => line.includes(`["${name}@${pinned}",`));
  assert.ok(artifact?.includes(JSON.stringify(metadata['dist.integrity'])), 'Integritas registry berbeda');
  const installed = JSON.parse(readFileSync('node_modules/' + name + '/package.json'));
  assert.equal(installed.version, pinned);
  assert.deepEqual(installed.peerDependencies, metadata.peerDependencies);
  assert.deepEqual(installed.engines, metadata.engines);
  for (const path of ['layout/shell/web', 'layout/shell/app', 'layout/page', 'theme/styles', 'theme/theme.css',
    'navigation', 'component/button', 'component/dialog', 'component/input', 'component/table',
    'chart/core', 'chart/bar', 'chart/line', 'sdk']) {
    assert.ok(installed.exports['./' + path], 'Ekspor hilang ' + path);
    console.log('Ekspor', path, import.meta.resolve(name + '/' + path).split('/').at(-1));
  }
  for (const path of ['theme/shell/web', 'theme/shell/app', 'theme/page', 'static']) {
    console.log(path, installed.exports['./' + path] ? 'tersedia' : 'tidak tersedia');
  }
  assert.throws(() => checkRegistry(() => { throw Error(); }), /Registry tidak tersedia/);
  const moved = { version: '23.0.0-lab', peerDependencies: { ...installed.peerDependencies, '@angular/core': '^23' } };
  assert.throws(() => checkRegistry(tag => tag === 'latest' ? moved : installed), /Tag berubah.*@angular\/core .*→ \^23/);
  console.log('Registry mati dan tag bergeser diblokir');
}
