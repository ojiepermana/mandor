import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync, readdirSync } from 'node:fs';

function verifyGraph(path, admin) {
  const { inputs, outputs } = JSON.parse(readFileSync(path));
  const modules = Object.keys(inputs);
  const sdk = 'generated/services/deployments.service.ts';
  if (admin) {
    assert.ok(Object.values(outputs).some(output => output.inputs[sdk]?.bytesInOutput > 0), path);
  } else {
    for (const file of modules) {
      assert.doesNotMatch(file, /^(generated|console)\/|^(controls|client)\.ts$|angular-layout-shell-app|angular-sdk\.mjs/, path + ' ' + file);
    }
  }
  console.log(path, modules.length, 'modul', admin ? 'layanan SDK aktif' : 'tanpa SDK privat');
}

function build(project, render = false) {
  const admin = project === 'console';
  const folder = 'dist/' + (render ? 'render-console' : project);
  execFileSync('node_modules/.bin/ng', ['build', project, '--progress=false', '--stats-json'], { stdio: 'inherit' });
  verifyGraph(folder + '/browser-stats.json', admin);
  if (admin && !render) return;

  verifyGraph(folder + '/server-stats.json', admin);
  const html = readFileSync(folder + '/browser/index.html', 'utf8');
  const title = project[0].toUpperCase() + project.slice(1);
  assert.ok(html.includes('Mandor ' + title + ' system'), project);
  if (admin) {
    for (const marker of ['<shellapp', '<dialog', '<button button', '<input input', '<table class="table__table"',
      '<chartbar', '<chartline', 'STALE 0 true 202 sample 503 true']) {
      assert.ok(html.includes(marker), marker);
    }
  } else {
    assert.ok(html.includes('<shellweb'), project);
    for (const file of readdirSync(folder + '/browser', { recursive: true, withFileTypes: true })) {
      if (!file.isFile()) continue;
      const path = file.parentPath + '/' + file.name;
      assert.doesNotMatch(readFileSync(path, 'utf8'), /\/lab\/private|mandor\.invalid|DeploymentsService|lab-controls|<shellapp/i, path);
    }
  }
  console.log('HTML', title, admin ? 'ShellApp + STALE 0 true 202 sample 503 true' : 'ShellWeb');
}

for (const project of ['website', 'docs', 'console']) build(project);
execFileSync(process.execPath, ['prepare.mjs', '--render-console']);
build('console', true);
