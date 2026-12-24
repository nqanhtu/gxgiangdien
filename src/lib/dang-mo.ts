import { groups } from '../data/hoi-doan.ts';

/** Giá trị aria-current của một mục trong menu. Chuyên trang hội đoàn nằm ở gốc nhưng vẫn thuộc mục Hội đoàn. */
export function current(href: string, path: string): 'page' | 'true' | undefined {
  if (path === href) return 'page';
  return href === '/hoi-doan/' && groups.some((g) => path === `/${g.id}/`) ? 'true' : undefined;
}
