// Gộp mọi script của một trang rồi đặt thẳng vào HTML.
// Ngay sau khi cập nhật, vài máy chủ Cloudflare còn bản cũ và báo 404 cho tệp script mới,
// nên trang không được phụ thuộc vào tệp script nào.
import { readdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { rolldown } from 'rolldown';

const external = /<script type="module" src="(\/_astro\/[^"]+\.js)"><\/script>/g;

export const inlineScripts = () => ({
  name: 'gop-script',
  hooks: {
    'astro:build:done': async ({ dir, logger }) => {
      const root = fileURLToPath(dir);
      const pages = (await readdir(root, { recursive: true })).filter((f) => f.endsWith('.html'));
      await Promise.all(pages.map(async (page) => {
        const file = join(root, page);
        const html = await readFile(file, 'utf8');
        const sources = [...new Set([...html.matchAll(external)].map((m) => m[1]))];
        if (sources.length === 0) return;
        const bundle = await rolldown({
          input: 'trang',
          plugins: [{
            name: 'trang',
            resolveId: (id) => (id === 'trang' ? '\0trang' : id.startsWith('/_astro/') ? join(root, id) : null),
            load: (id) => (id === '\0trang' ? sources.map((src) => `import ${JSON.stringify(src)};`).join('\n') : null),
          }],
        });
        const { output } = await bundle.generate({ format: 'esm', minify: true });
        await bundle.close();
        if (output.length !== 1) throw new Error(`${page}: script bị tách thành nhiều tệp`);
        const code = output[0].code.replaceAll('</script', '<\\/script');
        const out = html.replace(external, '').replace('</body>', () => `<script type="module">${code}</script></body>`);
        if (/<script[^>]+src=/.test(out)) throw new Error(`${page} vẫn còn script nằm ngoài`);
        await writeFile(file, out);
      }));
      logger.info(`Đã gộp script vào ${pages.length} trang`);
    },
  },
});
