import { mkdirSync, writeFileSync } from 'node:fs';

const renderConsole = process.argv.includes('--render-console');
const workspace = { version: 1, projects: {} };
for (const name of ['website', 'docs', 'console']) {
  const admin = name === 'console';
  const shell = admin ? 'ShellApp' : 'ShellWeb';
  const page = admin ? 'Console' : name === 'docs' ? 'Docs' : 'Website';
  mkdirSync(name, { recursive: true });
  const write = (path, text) => writeFileSync(name + '/' + path, text + '\n');
  write('index.html', '<!doctype html><html><head><base href="/"></head><body><lab-root></lab-root></body></html>');
  write('main.ts', `import { bootstrapApplication } from '@angular/platform-browser';
import { App, config } from './app';
bootstrapApplication(App, config);`);
  write('app.ts', `import { Component } from '@angular/core';
import { provideRouter, RouterOutlet } from '@angular/router';
import { ${shell}, provide${shell} } from '@ojiepermana/angular/layout/shell/${admin ? 'app' : 'web'}';
import { PageComponent, PageContentComponent } from '@ojiepermana/angular/layout/page';
import { DEFAULT_THEME_MODE } from '@ojiepermana/angular/theme/styles';
${admin ? `import { Controls } from '../controls';
import { labDiagnosis, labHttp } from '../client';` : ''}

@Component({
  imports: [PageComponent, PageContentComponent${admin ? ', Controls' : ''}],
  template: '<Page><PageContent>Mandor ${page} {{ mode }}${admin ? '<p>{{ diagnosis }}</p><lab-controls />' : ''}</PageContent></Page>'
})
class Home {
  mode = DEFAULT_THEME_MODE;
  ${admin ? 'diagnosis = labDiagnosis();' : ''}
}

@Component({
  selector: 'lab-root',
  imports: [${shell}, RouterOutlet],
  template: '<${shell}><router-outlet /></${shell}>'
})
export class App {}

export const config = { providers: [provide${shell}(), ${admin ? 'labHttp, ' : ''}provideRouter([{ path: '', component: Home }])] };`);
  const options = {
    browser: name + '/main.ts',
    index: name + '/index.html',
    tsConfig: name + '/tsconfig.json',
    outputPath: 'dist/' + name,
    styles: ['@ojiepermana/angular/theme/theme.css'],
    optimization: true,
    sourceMap: false
  };
  const prerender = !admin || renderConsole;
  if (prerender) {
    if (admin) options.outputPath = 'dist/render-console';
    write('server.ts', `import { mergeApplicationConfig } from '@angular/core';
import { bootstrapApplication, BootstrapContext } from '@angular/platform-browser';
import { provideServerRendering, withRoutes, RenderMode } from '@angular/ssr';
import { App, config } from './app';
const server = { providers: [provideServerRendering(withRoutes([{ path: '', renderMode: RenderMode.Prerender }]))] };
export default (context: BootstrapContext) => bootstrapApplication(App, mergeApplicationConfig(config, server), context);`);
    options.server = name + '/server.ts';
    options.outputMode = 'static';
  }
  write('tsconfig.json', JSON.stringify({
    extends: '../tsconfig.json',
    files: prerender ? ['main.ts', 'server.ts'] : ['main.ts']
  }));
  workspace.projects[name] = {
    projectType: 'application', root: name,
    architect: { build: { builder: '@angular/build:application', options } }
  };
}
writeFileSync('angular.json', JSON.stringify(workspace, null, 2));
