// Thêm ảnh thật: npm run anh -- ~/Downloads/ten-anh.jpg
// Thu nhỏ thành nhiều cỡ, bỏ thông tin ẩn trong ảnh (nơi chụp, máy chụp), ghi vào src/data/anh.json rồi tải lên R2.
import { execFile } from 'node:child_process';
import { createHash } from 'node:crypto';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { basename, extname } from 'node:path';
import { promisify } from 'node:util';
import sharp from 'sharp';

const run = promisify(execFile);
const list = new URL('../src/data/anh.json', import.meta.url);
const local = new URL('../.anh/', import.meta.url);
const localOnly = process.argv.includes('--chi-may-nay');
const sources = process.argv.slice(2).filter((a) => !a.startsWith('--'));
if (sources.length === 0) throw new Error('Thiếu tên ảnh: npm run anh -- <ảnh> [<ảnh>…]');

const photos = JSON.parse(await readFile(list, 'utf8'));
await mkdir(local, { recursive: true });
const files = [];
for (const source of sources) {
  const name = basename(source, extname(source));
  if (!/^[a-z0-9-]+$/.test(name)) throw new Error(`Tên ảnh chỉ gồm chữ thường không dấu, số và gạch ngang: ${name}`);
  const data = await readFile(source);
  const { data: upright, info: { width, height } } = await sharp(data).rotate().toBuffer({ resolveWithObject: true });
  const id = `${name}-${createHash('sha256').update(data).digest('hex').slice(0, 10)}`;
  const widths = [...[400, 700, 1000, 1360, 1800].filter((w) => w < width), Math.min(width, 1800)];
  for (const w of new Set(widths)) {
    const file = `${id}-${w}.webp`;
    await sharp(upright).resize(w).webp({ quality: 80 }).toFile(new URL(file, local).pathname);
    files.push(file);
  }
  photos[name] = { id, width, height, widths: [...new Set(widths)] };
  console.log(`${name}: ${width}x${height}, ${new Set(widths).size} cỡ`);
}
await writeFile(list, `${JSON.stringify(Object.fromEntries(Object.entries(photos).sort(([a], [b]) => a.localeCompare(b))), null, 2)}\n`);

if (!localOnly) {
  const queue = [...files];
  await Promise.all(Array.from({ length: 4 }, async () => {
    for (let file; (file = queue.shift());) {
      await run('npx', ['--yes', 'wrangler@4', 'r2', 'object', 'put', `gxgiangdien-media/${file}`, '--file', new URL(file, local).pathname, '--content-type', 'image/webp', '--remote']);
    }
  }));
  console.log(`Đã tải ${files.length} tệp lên R2.`);
}
