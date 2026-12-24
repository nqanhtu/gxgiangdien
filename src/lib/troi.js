// Cảnh trời quanh nhà thờ theo giờ thật ở Việt Nam, tính từ độ cao mặt trời tại Giang Điền,
// nên giờ sáng tối tự xê dịch theo ngày trong năm.
// Tệp này được chép nguyên vào trang (xem Hero.astro) để tranh đúng màu ngay khi vừa mở, nên không import gì.

const LATITUDE = 10.92;
const LONGITUDE = 107;

/** Độ cao mặt trời tính bằng độ, âm là đã lặn. @param {Date} now */
export function sunAltitude(now) {
  const rad = Math.PI / 180;
  const day = (now.getTime() - Date.UTC(now.getUTCFullYear(), 0, 1)) / 86_400_000;
  const b = 2 * Math.PI * (day - 81) / 365;
  const drift = 9.87 * Math.sin(2 * b) - 7.53 * Math.cos(b) - 1.5 * Math.sin(b);
  const tilt = -23.44 * Math.cos(2 * Math.PI * (day + 10) / 365) * rad;
  const solar = now.getUTCHours() * 60 + now.getUTCMinutes() + now.getUTCSeconds() / 60 + LONGITUDE * 4 + drift;
  const angle = (solar / 4 - 180) * rad;
  const lat = LATITUDE * rad;
  // 0,83 độ là khúc xạ và nửa bề ngang mặt trời, để 0 đúng lúc mọc và lặn
  return Math.asin(Math.sin(lat) * Math.sin(tilt) + Math.cos(lat) * Math.cos(tilt) * Math.cos(angle)) / rad + 0.83;
}

/**
 * Các mốc theo độ cao mặt trời, giữa hai mốc thì pha dần.
 * top, middle, low: màu trời từ trên xuống. tint: màu nhân lên cả tranh, trắng là để nguyên.
 * glow: quầng sáng chân trời. lights: đèn nhà thờ. stars, clouds: độ rõ.
 */
export const stops = [
  { at: -14, top: '#1b2f63', middle: '#3c5590', low: '#7f8bb8', tint: '#66739f', glow: 0, lights: 1, stars: 1, clouds: 0.1 },
  { at: -6, top: '#4d6ba6', middle: '#a59cc0', low: '#f0b49a', tint: '#8f93b8', glow: 0.5, lights: 1, stars: 0.35, clouds: 0.35 },
  { at: 0, top: '#7fb0d6', middle: '#efd3c0', low: '#ffcf94', tint: '#ead8d0', glow: 1, lights: 0.8, stars: 0, clouds: 0.75 },
  { at: 9, top: '#86c1df', middle: '#d6e8e6', low: '#fbe6c4', tint: '#ffffff', glow: 0.75, lights: 0.35, stars: 0, clouds: 0.8 },
  { at: 28, top: '#6db8e2', middle: '#b4dcee', low: '#e9f4f4', tint: '#ffffff', glow: 0, lights: 0, stars: 0, clouds: 1 },
];

/** Màu trời ở một thời điểm. @param {Date} now */
export function skyAt(now) {
  const altitude = sunAltitude(now);
  const i = stops.findIndex((s) => s.at > altitude);
  const b = i < 0 ? stops[stops.length - 1] : stops[i];
  const a = i > 0 ? stops[i - 1] : b;
  const t = a === b ? 0 : (altitude - a.at) / (b.at - a.at);
  const mix = (/** @type {number} */ x, /** @type {number} */ y) => x + (y - x) * t;
  const color = (/** @type {string} */ x, /** @type {string} */ y) =>
    `rgb(${[1, 3, 5].map((k) => Math.round(mix(parseInt(x.slice(k, k + 2), 16), parseInt(y.slice(k, k + 2), 16)))).join(' ')})`;
  const amount = (/** @type {'glow' | 'lights' | 'stars' | 'clouds'} */ key) => Math.round(mix(a[key], b[key]) * 1000) / 1000;
  return {
    /** Trời tối, chữ trên tranh phải đổi sang màu trắng */
    dark: altitude < -1.8,
    vars: {
      top: color(a.top, b.top), middle: color(a.middle, b.middle), low: color(a.low, b.low), tint: color(a.tint, b.tint),
      glow: amount('glow'), lights: amount('lights'), stars: amount('stars'), clouds: amount('clouds'),
    },
  };
}

/** Thời điểm đang xem: bây giờ, hoặc giờ Việt Nam ghi trong ?gio=18:30 để xem thử. @param {string} search */
export function viewedTime(search) {
  const now = new Date();
  const wanted = /[?&]gio=(\d{1,2})(?::|%3A|g)(\d{2})/.exec(search);
  if (!wanted) return now;
  const today = new Date(now.getTime() + 7 * 3_600_000).toISOString().slice(0, 10);
  const time = new Date(`${today}T${wanted[1].padStart(2, '0')}:${wanted[2]}:00+07:00`);
  return Number.isNaN(time.getTime()) ? now : time;
}

/** Tô màu trời lên tranh và tô lại mỗi phút. @param {HTMLElement} hero */
export function followSky(hero) {
  const paint = () => {
    const { dark, vars } = skyAt(viewedTime(location.search));
    for (const [key, value] of Object.entries(vars)) hero.style.setProperty(`--${key}`, String(value));
    hero.toggleAttribute('data-dark', dark);
  };
  paint();
  setInterval(paint, 60_000);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) paint(); });
}
