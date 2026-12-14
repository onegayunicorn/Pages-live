import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import { readFile } from 'node:fs/promises';

const html = await readFile(new URL('../simulations/plate-laboratory.html', import.meta.url), 'utf8');
const start = html.indexOf('const PlateCore=');
const end = html.indexOf('\n\n\n(function(){', start);
assert.ok(start >= 0 && end > start, 'PlateCore block is present');
const context = { console, Math, Float32Array, Float64Array, Array, Object };
vm.createContext(context);
new vm.Script(`${html.slice(start, end)}\nthis.PlateCore = PlateCore;`).runInContext(context);
const { solveSS, solveFree, freq } = context.PlateCore;

test('simply-supported modes are sorted and retain degenerate pairs', () => {
  const modes = solveSS(24, 12);
  assert.equal(modes.length, 12);
  assert.deepEqual(Array.from(modes.slice(0, 4), (mode) => mode.label), ['(1,1)', '(1,2)', '(2,1)', '(2,2)']);
  for (let i = 1; i < modes.length; i += 1) assert.ok(modes[i].s >= modes[i - 1].s);
});

test('thin-plate reference frequency has expected geometry/material scaling', () => {
  const base = { E: 69e9, rho: 2700, nu: 0.33, h: 0.001, a: 0.2 };
  const thicker = { ...base, h: 0.002 };
  const wider = { ...base, a: 0.4 };
  assert.ok(Math.abs(freq(Math.PI ** 2 * 5, thicker) / freq(Math.PI ** 2 * 5, base) - 2) < 1e-12);
  assert.ok(Math.abs(freq(Math.PI ** 2 * 5, wider) / freq(Math.PI ** 2 * 5, base) - 0.25) < 1e-12);
});

test('free-edge Rayleigh–Ritz modes are finite and positive', () => {
  const modes = solveFree(0.33, 5, 24, 6);
  assert.equal(modes.length, 6);
  for (const mode of modes) {
    assert.ok(Number.isFinite(mode.s) && mode.s > 0);
    assert.equal(mode.f.length, 24 * 24);
  }
});
