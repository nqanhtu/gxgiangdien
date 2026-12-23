import assert from 'node:assert/strict';
import { test } from 'node:test';
import { baptismOfTheLord, easter, formatLeft, isoDate, isUncertain, minutesOf, nextCountdown, nextMass, ordinaryDays, seasonOf, themeCalendar, themeOf } from '../src/lib/lich.ts';
import { specialDays, weekly } from '../src/data/gio-le.ts';

const vn = (s: string) => new Date(`${s}+07:00`);
const next = (s: string) => {
  const n = nextMass(vn(s), []);
  return [n.day, n.mass.time, n.mass.place, n.minutesLeft];
};

test('lễ kế tiếp trong ngày thường', () => {
  assert.deepEqual(next('2026-12-22T04:00'), ['Hôm nay', '4g30', 'Nhà thờ', 30]);
  assert.deepEqual(next('2026-12-22T04:30'), ['Hôm nay', '17g30', 'Nhà thờ', 780]);
  assert.deepEqual(next('2026-12-22T18:00'), ['Ngày mai', '4g30', 'Nhà thờ', 630]);
});

test('thứ Bảy và Chúa nhật có lễ ở hai đền', () => {
  assert.deepEqual(next('2026-12-26T17:00'), ['Hôm nay', '19g00', 'Đền Martinô', 120]);
  assert.deepEqual(next('2026-12-26T20:00'), ['Ngày mai', '4g20', 'Nhà thờ', 500]);
  assert.deepEqual(next('2026-12-27T18:30'), ['Hôm nay', '19g00', 'Đền Kitô Vua', 30]);
});

test('tính theo giờ Việt Nam dù đang là hôm trước theo UTC', () => {
  assert.equal(nextMass(new Date('2026-12-26T21:00Z'), []).mass.time, '4g20');
});

test('giờ lễ riêng thay lịch thường, chưa có giờ thì nhắc', () => {
  const night = [{ date: '2026-12-24', name: 'Lễ đêm', occasion: 'Giáng Sinh', masses: [{ time: '20g00', name: 'Lễ đêm', place: 'Nhà thờ' }] }];
  assert.equal(nextMass(vn('2026-12-24T03:00'), night).mass.time, '20g00');
  assert.equal(isUncertain(vn('2026-12-24T03:00'), night), false);
  assert.equal(isUncertain(vn('2026-12-24T03:00'), [{ date: '2026-12-24', name: 'Lễ đêm', occasion: 'Giáng Sinh', masses: null }]), true);
});

test('lịch từng ngày xếp theo giờ tăng dần', () => {
  for (const day of [...weekly, ...specialDays.flatMap((s) => (s.masses ? [s.masses] : []))]) {
    const times = day.map((m) => minutesOf(m.time));
    assert.deepEqual(times, times.toSorted((a, b) => a - b));
  }
});

test('ngày Phục Sinh và Chúa Giêsu Chịu Phép Rửa', () => {
  assert.deepEqual([2024, 2025, 2026, 2027, 2038].map((y) => isoDate(easter(y))), ['2024-03-31', '2025-04-20', '2026-04-05', '2027-03-28', '2038-04-25']);
  assert.deepEqual([2023, 2024, 2026, 2027].map((y) => isoDate(baptismOfTheLord(y))), ['2023-01-09', '2024-01-08', '2026-01-11', '2027-01-10']);
});

test('ranh giới các mùa phụng vụ 2026-2027', () => {
  const s = (d: string) => seasonOf(vn(`${d}T12:00`));
  assert.deepEqual(
    ['2026-11-28', '2026-11-29', '2026-12-24', '2026-12-25', '2027-01-10', '2027-01-11', '2027-02-09', '2027-02-10', '2027-03-27', '2027-03-28', '2027-05-16', '2027-05-17'].map(s),
    ['thuong-nien', 'vong', 'vong', 'giang-sinh', 'giang-sinh', 'thuong-nien', 'thuong-nien', 'chay', 'chay', 'phuc-sinh', 'phuc-sinh', 'thuong-nien'],
  );
});

test('thời gian còn lại', () => {
  assert.equal(formatLeft(265), 'còn 4 giờ 25 phút');
  assert.equal(formatLeft(120), 'còn 2 giờ');
  assert.equal(formatLeft(5), 'còn 5 phút');
});

test('Giáng Sinh 2026 theo chương trình của giáo xứ', () => {
  const at = (s: string) => {
    const n = nextMass(vn(s));
    return [n.day, n.mass.time];
  };
  assert.deepEqual(at('2026-12-24T01:30'), ['Hôm nay', '4g30']);
  assert.deepEqual(at('2026-12-24T12:00'), ['Hôm nay', '20g00']);
  assert.deepEqual(at('2026-12-24T21:00'), ['Ngày mai', '5g00']);
  assert.deepEqual(at('2026-12-25T06:00'), ['Hôm nay', '17g00']);
  assert.deepEqual(at('2026-12-25T18:00'), ['Ngày mai', '4g30']);
  assert.equal(isUncertain(vn('2026-12-24T12:00')), false);
});

test('lịch thường bỏ những ngày đã có giờ lễ riêng', () => {
  const at = (s: string, days = [1, 2, 3, 4, 5]) => ordinaryDays(vn(s), days);
  assert.equal(at('2026-12-24T12:00'), 'Thứ Hai đến thứ Tư');
  assert.equal(at('2026-12-25T12:00'), 'Thứ Hai đến thứ Năm');
  assert.equal(at('2026-12-26T00:10'), 'Thứ Hai đến thứ Sáu');
  assert.equal(at('2026-12-22T12:00'), 'Thứ Hai đến thứ Tư');
  assert.equal(at('2026-12-24T12:00', [5]), '');
  assert.equal(at('2027-02-05T12:00', [6]), 'Thứ Bảy');
});

test('đếm ngược tới Lễ Vọng Giáng Sinh', () => {
  const left = (s: string) => {
    const c = nextCountdown(vn(s));
    return c && (c.at - vn(s).getTime()) / 60_000;
  };
  assert.equal(left('2026-12-15T19:59'), undefined);
  assert.equal(left('2026-12-24T02:00'), 18 * 60);
  assert.equal(left('2026-12-24T19:59'), 1);
  assert.equal(left('2026-12-24T20:00'), undefined);
});

test('giao diện theo mùa', () => {
  assert.equal(themeOf(vn('2026-12-23T23:59')), 'vong');
  assert.equal(themeOf(vn('2026-12-24T00:00')), 'giang-sinh');
  assert.equal(seasonOf(vn('2026-12-24T16:59')), 'vong');
  assert.equal(seasonOf(vn('2026-12-24T17:00')), 'giang-sinh');
  assert.deepEqual(themeCalendar(vn('2026-12-24T02:00'), 200), [
    ['2026-12-24', 'giang-sinh'], ['2027-01-11', 'thuong-nien'], ['2027-02-05', 'tet'], ['2027-02-10', 'chay'], ['2027-03-28', 'phuc-sinh'],
    ['2027-05-01', 'bon-mang'], ['2027-05-02', 'phuc-sinh'], ['2027-05-17', 'thuong-nien'],
  ]);
});
