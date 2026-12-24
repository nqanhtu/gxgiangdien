// Tạm: thanh xem thử kiểu chữ, chỉ nạp khi địa chỉ có ?editfont=true. Cách gỡ: xem cuối Layout.astro.
const names = [
  'EB Garamond + Be Vietnam Pro', 'Playfair Display + Source Sans 3', 'Lora + Mulish', 'Cormorant Garamond + Montserrat',
  'Noto Serif + Noto Sans', 'Merriweather + Open Sans', 'Philosopher + Nunito', 'Yeseva One + Inter',
  'Bitter + Roboto', 'Be Vietnam Pro', 'Lexend', 'Quicksand',
];
const root = document.documentElement;
const original = getComputedStyle(root).getPropertyValue('--font-noi-dung');
const valid = (n) => (names[n - 1] ? n : 1);
const fromUrl = () => valid(Number(new URLSearchParams(location.search).get('font')));

const css = document.createElement('link');
css.rel = 'stylesheet';
css.href = '/chon-font/chon-font.css';
const cssReady = new Promise((done, fail) => { css.onload = done; css.onerror = fail; });
document.head.append(css);

const style = document.createElement('style');
style.textContent = `
  .chon-font { position: fixed; inset: auto 0 var(--tabs); z-index: 50; background: #26181a; color: #fff; font-family: ${original}; padding: 0.5rem max(0.75rem, env(safe-area-inset-right)) 0.5rem max(0.75rem, env(safe-area-inset-left)); }
  .chon-font > div { display: flex; align-items: center; gap: 0.6rem; max-width: 34rem; margin: 0 auto; }
  .chon-font button { flex: none; width: 3.25rem; height: 3.25rem; padding: 0; border: 1px solid #fff; border-radius: 50%; background: none; color: #fff; cursor: pointer; }
  .chon-font button svg { display: block; margin: auto; }
  .chon-font label { position: relative; flex: 1; min-width: 0; min-height: 3.25rem; display: grid; align-content: center; text-align: center; line-height: 1.3; border-radius: 0.5rem; }
  .chon-font b { font-size: 1.375rem; font-weight: 600; }
  .chon-font span { font-size: 0.9375rem; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .chon-font select { position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; font-size: 1rem; cursor: pointer; }
  .chon-font :is(button:focus-visible, label:focus-within) { outline: 3px solid #ffd98a; outline-offset: 2px; }
  body { padding-bottom: calc(4.25rem + var(--tabs)); }
  @media (min-width: 48rem) { .chon-font { padding-bottom: max(0.5rem, env(safe-area-inset-bottom)); } body { padding-bottom: calc(4.25rem + env(safe-area-inset-bottom)); } :root button.music { bottom: calc(5.25rem + env(safe-area-inset-bottom)); } }
  @media print { .chon-font { display: none; } }`;
document.head.append(style);

const arrow = (d) => `<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="${d}"/></svg>`;
const bar = document.createElement('section');
bar.className = 'chon-font';
bar.setAttribute('aria-label', 'Xem thử kiểu chữ');
bar.innerHTML = `<div>
  <button type="button" aria-label="Kiểu chữ trước">${arrow('M15 5l-7 7 7 7')}</button>
  <label><b aria-live="polite"></b><span></span><select aria-label="Chọn kiểu chữ">${names.map((name, i) => `<option value="${i + 1}">Số ${i + 1}: ${name}</option>`).join('')}</select></label>
  <button type="button" aria-label="Kiểu chữ sau">${arrow('M9 5l7 7-7 7')}</button>
</div>`;
document.body.append(bar);
const [previous, next] = bar.querySelectorAll('button');
const [number, name, select] = ['b', 'span', 'select'].map((tag) => bar.querySelector(tag));

let current = 1;
async function show(n) {
  current = n;
  select.value = String(n);
  number.textContent = `Kiểu số ${n}`;
  name.textContent = names[n - 1];

  // Giữ kiểu đang xem khi sang trang khác
  const url = new URL(location.href);
  url.searchParams.set('editfont', 'true');
  url.searchParams.set('font', String(n));
  history.replaceState(history.state, '', url);
  try { sessionStorage.setItem('chon-font', String(n)); } catch {}
  for (const link of document.querySelectorAll('a[href^="/"]')) {
    const to = new URL(link.href);
    to.search = url.search;
    link.href = to.pathname + to.search + to.hash;
  }

  if (n === 1) {
    root.style.removeProperty('--font-tieu-de');
    root.style.removeProperty('--font-noi-dung');
    return;
  }
  // Tải xong mới đổi để chữ không nhảy hai lần
  const slow = setTimeout(() => { if (current === n) name.textContent = 'Đang tải kiểu chữ…'; }, 400);
  try {
    await cssReady;
    const faces = await Promise.all([`500 1em GD${n}T`, `400 1em GD${n}N`, `500 1em GD${n}N`, `600 1em GD${n}N`].map((font) => document.fonts.load(font, 'Giờ lễ')));
    if (faces.some((list) => list.length === 0)) throw new Error('thiếu font');
    if (current !== n) return;
    root.style.setProperty('--font-tieu-de', `GD${n}T, Georgia, serif`);
    root.style.setProperty('--font-noi-dung', `GD${n}N, sans-serif`);
    name.textContent = names[n - 1];
  } catch {
    if (current === n) name.textContent = 'Chưa tải được, xin chọn lại';
  } finally {
    clearTimeout(slow);
  }
}

previous.onclick = () => show(current === 1 ? names.length : current - 1);
next.onclick = () => show(current === names.length ? 1 : current + 1);
select.onchange = () => show(Number(select.value));

// Bấm nút quay lại của trình duyệt vẫn giữ kiểu chọn sau cùng
const last = () => { try { return valid(Number(sessionStorage.getItem('chon-font'))); } catch { return fromUrl(); } };
addEventListener('pageshow', (event) => { if (event.persisted) show(last()); });
show(performance.getEntriesByType('navigation')[0]?.type === 'back_forward' ? last() : fromUrl());
