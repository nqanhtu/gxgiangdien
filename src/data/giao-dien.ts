// Giao diện theo mùa và theo dịp. Trang tự đổi đúng ngày, tính theo giờ Việt Nam.
// Trang lấy tone sáng làm chủ đạo: đầu trang nền trắng, phần còn lại trắng xen kẽ `mist`.
// Thêm một dịp: chép một khối trong `themes`, đặt màu, rồi thêm ngày vào `occasions`.
// Xem thử: thêm ?mua=tet (hoặc tên khác bên dưới) vào địa chỉ trang.
export interface Theme {
  name: string;
  /** Nền chân trang và nút đang chọn, phải đọc rõ chữ trắng */
  band: string;
  /** Nền dưới tranh đầu trang và các mục xen kẽ, phải là màu sáng */
  mist: string;
  /** Màu nhấn, phải đọc rõ trên nền trắng và trên `mist` */
  season: string;
  /** Các biến màu khác trong global.css, nếu muốn đổi thêm */
  more?: Record<string, string>;
  /** Nhạc nền, tệp mp3 đặt trong public/nhac. Tự phát nếu trình duyệt cho phép. */
  music?: { src: string; title: string };
}

export const themes = {
  'thuong-nien': { name: 'Mùa Thường Niên', band: '#15302a', mist: '#edf2ee', season: '#2f6b4f' },
  vong: { name: 'Mùa Vọng', band: '#251d3d', mist: '#f0eef4', season: '#5b3a7a' },
  'giang-sinh': {
    name: 'Giáng Sinh', band: '#4a111b', mist: '#f8f2e6', season: '#8a1f2c',
    more: { line: '#e2d6c1', 'line-strong': '#c4b08d', muted: '#5f5148', ink: '#26181a' },
    music: { src: '/nhac/dem-thanh-vo-cung.mp3', title: 'Đêm Thánh Vô Cùng' },
  },
  chay: { name: 'Mùa Chay', band: '#2a2230', mist: '#f0eeee', season: '#5b3a7a' },
  'phuc-sinh': { name: 'Mùa Phục Sinh', band: '#4a3710', mist: '#f8f4e8', season: '#7f5a14' },
  tet: { name: 'Tết Nguyên Đán', band: '#7d1518', mist: '#fdf5e1', season: '#a3201f', more: { line: '#ecdcb8', 'line-strong': '#cfb67c' } },
  'bon-mang': { name: 'Bổn mạng Thánh Giuse Thợ', band: '#3a291c', mist: '#f5f0e7', season: '#7a4a1c', more: { line: '#ddd3c4', 'line-strong': '#b9a88f' } },
} satisfies Record<string, Theme>;

export type ThemeId = keyof typeof themes;

/** Các dịp, ưu tiên hơn mùa phụng vụ. Ghi mm-dd nếu năm nào cũng vậy, ghi yyyy-mm-dd nếu ngày thay đổi. */
export const occasions: { theme: ThemeId; from: string; to: string }[] = [
  { theme: 'giang-sinh', from: '12-24', to: '12-24' }, // từ 25/12 đã là Mùa Giáng Sinh
  { theme: 'bon-mang', from: '05-01', to: '05-01' },
  // Giao thừa đến mùng Bốn, tránh Thứ Tư Lễ Tro
  { theme: 'tet', from: '2027-02-05', to: '2027-02-09' },
  { theme: 'tet', from: '2028-01-25', to: '2028-01-29' },
  { theme: 'tet', from: '2029-02-12', to: '2029-02-13' },
];
