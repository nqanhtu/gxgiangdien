import assert from 'node:assert/strict';
import { test } from 'node:test';
import { skyAt, sunAltitude } from '../src/lib/troi.js';

const vn = (s: string) => new Date(`${s}+07:00`);

test('mặt trời mọc và lặn đúng giờ quanh năm', () => {
  // Giờ mọc, lặn ở vùng Đồng Nai, cho phép lệch vài phút
  for (const [date, rise, set] of [['2026-12-24', '06:08', '17:37'], ['2027-06-21', '05:31', '18:17']]) {
    for (const time of [rise, set]) assert.ok(Math.abs(sunAltitude(vn(`${date}T${time}`))) < 1.2, `${date} ${time}`);
  }
});

test('trưa sáng, đêm tối có sao và đèn', () => {
  const noon = skyAt(vn('2026-12-24T12:00'));
  const night = skyAt(vn('2026-12-24T20:00'));
  assert.equal(noon.dark, false);
  assert.deepEqual([noon.vars.stars, noon.vars.lights, noon.vars.tint], [0, 0, 'rgb(255 255 255)']);
  assert.equal(night.dark, true);
  assert.deepEqual([night.vars.stars, night.vars.lights], [1, 1]);
});

test('cả năm không giờ nào bị lỗi màu', () => {
  for (let t = vn('2027-01-01T00:00').getTime(); t < vn('2028-01-01T00:00').getTime(); t += 37 * 60_000) {
    const { vars } = skyAt(new Date(t));
    assert.doesNotMatch(Object.values(vars).join(' '), /NaN|undefined/);
  }
});
