// Ở localhost, /anh/ lấy ảnh trong thư mục .anh/. Máy chưa có ảnh đó thì xem từ web thật.
import { readFile } from 'node:fs/promises';

const local = new URL('../.anh/', import.meta.url);

export const localPhotos = () => ({
  name: 'anh-localhost',
  hooks: {
    'astro:server:setup': ({ server }) => {
      server.middlewares.use(async (req, res, next) => {
        const file = /^\/anh\/([\w-]+\.webp)(?:\?|$)/.exec(req.url)?.[1];
        if (!file) return next();
        try {
          const data = await readFile(new URL(file, local));
          res.setHeader('Content-Type', 'image/webp').end(data);
        } catch {
          res.writeHead(302, { Location: `https://giaoxugiangdien.com/anh/${file}` }).end();
        }
      });
    },
  },
});
