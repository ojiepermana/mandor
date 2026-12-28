import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { copyFileSync, mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { join } from 'node:path';

const fixture = import.meta.dirname;
const work = mkdtempSync(join(process.cwd(), 'mandor-web-'));
const lock = readFileSync(join(fixture, 'bun.lock'));
function run(command, ...args) {
  console.log(command, ...args);
  execFileSync(command, args, { cwd: work, stdio: 'inherit', env: { ...process.env, CI: 'true', NG_CLI_ANALYTICS: 'false' } });
}

try {
  for (const file of ['package.json', 'bun.lock', 'registry.mjs', 'prepare.mjs', 'tsconfig.json',
    'client.ts', 'controls.ts', 'openapi.yaml', 'sdk.config.json', 'sdk.sha256', 'sdk.mjs', 'build.mjs']) {
    copyFileSync(join(fixture, file), join(work, file));
  }
  run('bun', '--version');
  run('bun', 'install', '--frozen-lockfile', '--ignore-scripts', '--registry=https://registry.npmjs.org');
  assert.deepEqual(readFileSync(join(work, 'bun.lock')), lock);
  run('node', 'registry.mjs');
  execFileSync('npm', ['ls', '--all', '--offline', '--json'], { cwd: work, stdio: ['ignore', 'ignore', 'inherit'] });
  console.log('npm ls --all --offline selesai tanpa konflik');
  run('node', 'prepare.mjs');
  run('node', 'sdk.mjs');
  run('node_modules/.bin/tsc', '--noEmit', '--project', 'console/tsconfig.json');
  run('node', 'build.mjs');
  assert.deepEqual(readFileSync(join(work, 'bun.lock')), lock);
  console.log('PASS SCP-0003', new Date().toISOString(), 'bun.lock identik');
} finally {
  rmSync(work, { recursive: true, force: true });
}
