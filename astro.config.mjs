// @ts-check
import { defineConfig, fontProviders } from 'astro/config';

export default defineConfig({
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
