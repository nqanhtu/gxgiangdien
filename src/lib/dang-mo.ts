import { groups } from '../data/hoi-doan.ts';

/** Giá trị aria-current của một mục trong menu. Chuyên trang của từng nhóm nằm ở gốc nhưng vẫn thuộc mục Thiếu nhi và Giới trẻ. */
export function current(href: string, path: string): 'page' | 'true' | undefined {
  if (path === href) return 'page';
  return href === '/nguoi-tre/' && groups.some((g) => path === `/${g.id}/`) ? 'true' : undefined;
}
