import type { SeasonId } from '../lib/lich.ts';

/** Các ngày lễ trên trang chủ. Ngày đã qua tự ẩn. */
export const feasts: { date: string; name: string; note: string; color: SeasonId }[] = [
  { date: '2026-12-25', name: 'Chúa Giáng Sinh', note: 'Thứ Sáu', color: 'giang-sinh' },
  { date: '2027-02-06', name: 'Mùng Một Tết Đinh Mùi', note: 'Thứ Bảy', color: 'thuong-nien' },
  { date: '2027-02-10', name: 'Thứ Tư Lễ Tro', note: 'Bắt đầu Mùa Chay', color: 'chay' },
  { date: '2027-03-28', name: 'Chúa Phục Sinh', note: 'Chúa nhật', color: 'phuc-sinh' },
  { date: '2027-05-01', name: 'Thánh Giuse Thợ', note: 'Bổn mạng giáo xứ', color: 'giang-sinh' },
];
