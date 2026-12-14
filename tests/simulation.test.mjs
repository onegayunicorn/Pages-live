import test from 'node:test';
import assert from 'node:assert/strict';
import { access, readFile } from 'node:fs/promises';
import path from 'node:path';
import { spawn } from 'node:child_process';

const root = path.resolve(new URL('..', import.meta.url).pathname);
const page = await readFile(path.join(root, 'simulations/plate-laboratory.html'), 'utf8');

test('laboratory has all public views and portable controls', () => {
  for (const id of ['p-plate', 'p-quantum', 'p-sound', 'p-an', 'cp', 'cq', 'wav', 'csv', 'res', 'cfgload']) {
    assert.match(page, new RegExp(`id=["']${id}["']`));
  }
  assert.match(page, /Web Audio|AudioContext/);
  assert.match(page, /localStorage/);
});

test('portal links to the laboratory and build script copies it', async () => {
  const portal = await readFile(path.join(root, 'index.html'), 'utf8');
  const build = await readFile(path.join(root, 'scripts/build-pages.mjs'), 'utf8');
  assert.match(portal, /\.\/simulations\/plate-laboratory\.html/);
  assert.match(build, /STATIC_DIRECTORIES/);
  assert.match(build, /simulations/);
});

test('production build contains simulation but not optional service source', async () => {
  await new Promise((resolve, reject) => {
    const child = spawn(process.execPath, ['scripts/build-pages.mjs'], { cwd: root, stdio: 'pipe' });
    let stderr = '';
    child.stderr.on('data', (chunk) => { stderr += chunk; });
    child.on('error', reject);
    child.on('close', (code) => code === 0 ? resolve() : reject(new Error(stderr || `build exited ${code}`)));
  });
  await access(path.join(root, 'dist/simulations/plate-laboratory.html'));
  await assert.rejects(access(path.join(root, 'dist/services')));
});
