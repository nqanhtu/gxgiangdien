import type { Group } from '../data/hoi-doan.ts';
import { filled } from './noi-dung.ts';

const hasDay = (date: string) => /^\d{4}-\d{2}-\d{2}$/.test(date);

/** 2026-12-23 thành 23 tháng 12 năm 2026. Ngày chưa rõ năm thì để nguyên. */
export const postDate = (date: string) => hasDay(date) ? `${Number(date.slice(8))} tháng ${Number(date.slice(5, 7))} năm ${date.slice(0, 4)}` : date;

/** Bốn tin mới nhất cho trang chủ, mỗi hội đoàn nhiều nhất hai tin để không che mất hội đoàn khác */
export const latestNews = (groups: Pick<Group, 'id' | 'name' | 'color' | 'feature' | 'posts'>[]) => groups
  .flatMap((group) => [group.feature, ...group.posts]
    .filter((p) => hasDay(p.date) && filled(p.title, p.body))
    .sort((a, b) => b.date.localeCompare(a.date))
    .slice(0, 2)
    .map((post) => ({ ...post, group })))
  .sort((a, b) => b.date.localeCompare(a.date))
  .slice(0, 4);

/** Tin còn mới trong 30 ngày, sau đó trang chủ tự ẩn */
export const isRecent = (date: string, today: string) => Date.parse(today) - Date.parse(date) <= 30 * 86_400_000;
