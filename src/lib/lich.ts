// Tính lịch theo giờ Việt Nam (UTC+7, không đổi giờ mùa hè), dù người xem ở đâu.
import { occasions, type ThemeId } from '../data/giao-dien.ts';
import { dayNames, specialDays, weekly, type Mass, type SpecialDay } from '../data/gio-le.ts';

const DAY = 86_400_000;

/** Date có các hàm getUTC* trả về giờ Việt Nam */
export const toVietnam = (now: Date) => new Date(now.getTime() + 7 * 3_600_000);
export const isoDate = (d: Date) => d.toISOString().slice(0, 10);

export function minutesOf(time: string): number {
  const [h, m] = time.split('g').map(Number);
  return h * 60 + m;
}

export interface NextMass {
  mass: Mass;
  /** "Hôm nay", "Ngày mai" hoặc tên thứ */
  day: string;
  minutesLeft: number;
}

export function nextMass(now: Date, special: SpecialDay[] = specialDays): NextMass {
  const vn = toVietnam(now);
  const minutes = vn.getUTCHours() * 60 + vn.getUTCMinutes();
  for (let i = 0; i < 9; i++) {
    const date = new Date(vn.getTime() + i * DAY);
    const dow = date.getUTCDay();
    const masses = special.find((s) => s.date === isoDate(date))?.masses ?? weekly[dow];
    for (const mass of masses) {
      const minutesLeft = i * 1440 + minutesOf(mass.time) - minutes;
      if (minutesLeft > 0) return { mass, minutesLeft, day: ['Hôm nay', 'Ngày mai'][i] ?? dayNames[dow] };
    }
  }
  throw new Error('Lịch lễ trống');
}

/** Thời điểm mọi lễ có đếm ngược, tính sẵn khi dựng trang */
export const countdownTimes = (special: SpecialDay[] = specialDays): number[] =>
  special.flatMap((s) => (s.masses ?? []).filter((m) => m.countdown).map((m) => Date.parse(`${s.date}T00:00:00+07:00`) + minutesOf(m.time) * 60_000));

/** Lễ gần nhất có đếm ngược trong chín ngày tới, `at` là thời điểm bắt đầu */
export function nextCountdown(now: Date, special: SpecialDay[] = specialDays): { mass: Mass; at: number } | undefined {
  return special
    .flatMap((s) => (s.masses ?? []).filter((m) => m.countdown).map((mass) => ({ mass, at: Date.parse(`${s.date}T00:00:00+07:00`) + minutesOf(mass.time) * 60_000 })))
    .filter(({ at }) => at > now.getTime() && at - now.getTime() <= 9 * DAY)
    .sort((a, b) => a.at - b.at)[0];
}

/** Hôm nay là ngày đặc biệt nhưng chưa có giờ lễ riêng */
export const isUncertain = (now: Date, special: SpecialDay[] = specialDays) =>
  special.some((s) => s.date === isoDate(toVietnam(now)) && s.masses === null);

/**
 * Tên các thứ còn theo lịch thường trong bảy ngày tới, bỏ ngày đã có giờ lễ riêng.
 * Trả về chuỗi rỗng khi mọi ngày trong nhóm đều đã được thay.
 */
export function ordinaryDays(now: Date, days: number[], special: SpecialDay[] = specialDays): string {
  const vn = toVietnam(now);
  const replaced = new Set<number>();
  for (let i = 0; i < 7; i++) {
    const date = new Date(vn.getTime() + i * DAY);
    if (special.some((s) => s.date === isoDate(date) && s.masses)) replaced.add(date.getUTCDay());
  }
  const left = days.filter((d) => !replaced.has(d));
  if (left.length === 0) return '';
  const names = left.map((d, i) => (i ? dayNames[d].replace('Thứ', 'thứ') : dayNames[d]));
  const inARow = left.at(-1)! - left[0] === left.length - 1;
  return left.length > 2 && inARow ? `${names[0]} đến ${names.at(-1)}` : names.join(', ');
}

export function formatLeft(minutes: number): string {
  const h = Math.floor(minutes / 60);
  const m = minutes % 60;
  return 'còn ' + [h && `${h} giờ`, m && `${m} phút`].filter(Boolean).join(' ');
}

export type SeasonId = 'vong' | 'giang-sinh' | 'thuong-nien' | 'chay' | 'phuc-sinh';

export const seasonNames: Record<SeasonId, string> = {
  vong: 'Mùa Vọng',
  'giang-sinh': 'Mùa Giáng Sinh',
  'thuong-nien': 'Mùa Thường Niên',
  chay: 'Mùa Chay',
  'phuc-sinh': 'Mùa Phục Sinh',
};

/** Chúa nhật Phục Sinh, lịch Gregory (thuật toán Meeus/Jones/Butcher) */
export function easter(year: number): Date {
  const a = year % 19;
  const b = Math.floor(year / 100);
  const c = year % 100;
  const h = (19 * a + b - Math.floor(b / 4) - Math.floor((b - Math.floor((b + 8) / 25) + 1) / 3) + 15) % 30;
  const l = (32 + 2 * (b % 4) + 2 * Math.floor(c / 4) - h - (c % 4)) % 7;
  const m = Math.floor((a + 11 * h + 22 * l) / 451);
  const n = h + l - 7 * m + 114;
  return new Date(Date.UTC(year, Math.floor(n / 31) - 1, (n % 31) + 1));
}

/** Lễ Chúa Giêsu Chịu Phép Rửa, khi Hiển Linh mừng vào Chúa nhật từ 2 đến 8 tháng 1 như ở Việt Nam */
export function baptismOfTheLord(year: number): Date {
  const jan2 = new Date(Date.UTC(year, 0, 2));
  const epiphany = 2 + ((7 - jan2.getUTCDay()) % 7);
  return new Date(Date.UTC(year, 0, epiphany + (epiphany >= 7 ? 1 : 7)));
}

export function seasonOf(now: Date): SeasonId {
  const vn = toVietnam(now);
  const year = vn.getUTCFullYear();
  const today = Date.UTC(year, vn.getUTCMonth(), vn.getUTCDate());
  const e = easter(year).getTime();
  const dec24 = new Date(Date.UTC(year, 11, 24));
  const advent = dec24.getTime() - (dec24.getUTCDay() + 21) * DAY;

  if (today <= baptismOfTheLord(year).getTime()) return 'giang-sinh';
  if (today < e - 46 * DAY) return 'thuong-nien';
  if (today < e) return 'chay';
  if (today <= e + 49 * DAY) return 'phuc-sinh';
  if (today < advent) return 'thuong-nien';
  // Mùa Giáng Sinh bắt đầu từ Kinh Chiều I ngày 24/12
  const evening = today === dec24.getTime() && vn.getUTCHours() >= 17;
  return today <= dec24.getTime() && !evening ? 'vong' : 'giang-sinh';
}

/** Giao diện của ngày: dịp riêng trước, không có thì theo mùa phụng vụ */
export function themeOf(now: Date): ThemeId {
  const date = isoDate(toVietnam(now));
  return occasions.find(({ from, to }) => date.slice(-from.length) >= from && date.slice(-to.length) <= to)?.theme ?? seasonOf(now);
}

/** Các ngày đổi giao diện, tính sẵn khi dựng trang để đặt màu trước lần vẽ đầu tiên */
export function themeCalendar(from: Date, days = 1100): [string, ThemeId][] {
  const noon = Date.parse(`${isoDate(toVietnam(from))}T12:00:00+07:00`);
  const list: [string, ThemeId][] = [];
  for (let i = 0; i < days; i++) {
    const date = new Date(noon + i * DAY);
    const theme = themeOf(date);
    if (list.at(-1)?.[1] !== theme) list.push([isoDate(toVietnam(date)), theme]);
  }
  return list;
}
