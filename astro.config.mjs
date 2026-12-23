// @ts-check
import { defineConfig, fontProviders } from 'astro/config';

export default defineConfig({
  // Ngay sau khi cập nhật, vài máy chủ Cloudflare còn bản cũ và báo 404 cho tệp mới.
  // CSS nằm sẵn trong trang thì không bao giờ mất màu.
  build: { inlineStylesheets: 'always' },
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
