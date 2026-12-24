// @ts-check
import { defineConfig, fontProviders } from 'astro/config';
import { localPhotos } from './scripts/anh-localhost.mjs';
import { inlineScripts } from './scripts/gop-script.mjs';

export default defineConfig({
  // Ngay sau khi cập nhật, vài máy chủ Cloudflare còn bản cũ và báo 404 cho tệp mới.
  // CSS và script nằm sẵn trong trang thì không bao giờ mất màu hay đứng đồng hồ.
  build: { inlineStylesheets: 'always', redirects: false },
  // Link cũ của chuyên trang, chỉ dùng ở localhost. Trên web thật dùng public/_redirects
  redirects: {
    '/hoi-doan': '/nguoi-tre/',
    '/hoi-doan/gioi-tre': '/gioi-tre/',
    '/hoi-doan/xu-doan-truyen-tin': '/xu-doan-truyen-tin/',
  },
  // Thanh công cụ của Astro che mất thanh dưới cùng khi xem ở localhost
  devToolbar: { enabled: false },
  // Tải sẵn trang ngay lúc ngón tay chạm vào liên kết
  prefetch: { prefetchAll: true, defaultStrategy: 'tap' },
  integrations: [inlineScripts(), localPhotos()],
  fonts: [
    {
      name: 'EB Garamond',
      cssVariable: '--font-tieu-de',
      provider: fontProviders.google(),
      weights: [500],
      styles: ['normal'],
      subsets: ['latin', 'vietnamese'],
      fallbacks: ['Georgia', 'serif'],
    },
    {
      name: 'Be Vietnam Pro',
      cssVariable: '--font-noi-dung',
      provider: fontProviders.google(),
      weights: [400, 500, 600],
      styles: ['normal'],
      subsets: ['latin', 'vietnamese'],
      fallbacks: ['sans-serif'],
    },
  ],
});
