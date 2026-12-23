// Liệt kê các chỗ [CHƯA CÓ NỘI DUNG] trong src
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const root = new URL('../src/', import.meta.url).pathname;
let count = 0;
for (const file of readdirSync(root, { recursive: true }).filter((f) => /\.(ts|astro)$/.test(f)).sort()) {
  readFileSync(join(root, file), 'utf8').split('\n').forEach((line, i) => {
    if (line.trimStart().startsWith('//')) return;
    for (const [text] of line.matchAll(/\[\p{Lu}{2}[^\]]*\]/gu)) {
      console.log(`src/${file}:${i + 1}  ${text}`);
      count++;
    }
  });
}
console.log(count ? `\nCòn ${count} chỗ cần điền.` : 'Đã điền đủ.');
