// Giờ lễ do giáo xứ cung cấp. Giờ ghi là giờ chuông II.
export interface Mass {
  /** Giờ kiểu Việt Nam, ví dụ "4g30" */
  time: string;
  name: string;
  place: string;
  /** Có tên này thì trang chủ đếm ngược tới giờ lễ, bắt đầu trước chín ngày */
  countdown?: string;
  /** Lễ kéo dài chừng bao nhiêu phút, không ghi thì tính 60. Chỉ để trang chủ biết lễ còn đang cử hành. */
  minutes?: number;
}

export interface SpecialDay {
  /** yyyy-mm-dd */
  date: string;
  name: string;
  /** Tên dịp, ghi thành tiêu đề "Giờ lễ Giáng Sinh" ở trang chủ */
  occasion: string;
  /**
   * TẤT CẢ các lễ trong ngày đó, thay hẳn lịch thường.
   * Để null khi chưa có giờ: trang sẽ nhắc giờ có thể khác.
   */
  masses: Mass[] | null;
}

const CHURCH = 'Nhà thờ';
const MARTIN = 'Đền Martinô';
const CHRIST_KING = 'Đền Kitô Vua';

const weekday: Mass[] = [
  { time: '4g30', name: 'Lễ sáng', place: CHURCH },
  { time: '17g30', name: 'Lễ chiều', place: CHURCH },
];

const saturday: Mass[] = [
  { time: '4g30', name: 'Lễ sáng', place: CHURCH },
  { time: '16g30', name: 'Lễ Chúa nhật', place: CHURCH },
  { time: '19g00', name: 'Lễ Chúa nhật', place: MARTIN },
];

const sunday: Mass[] = [
  { time: '4g20', name: 'Lễ I', place: CHURCH },
  { time: '6g45', name: 'Lễ II, Thiếu Nhi', place: CHURCH },
  { time: '15g30', name: 'Lễ III, Thiếu Nhi', place: CHURCH },
  { time: '18g00', name: 'Lễ IV, Giới Trẻ', place: CHURCH },
  { time: '19g00', name: 'Lễ V', place: CHRIST_KING },
];

/** Chỉ số theo Date.getDay(): 0 là Chúa nhật */
export const weekly: Mass[][] = [sunday, weekday, weekday, weekday, weekday, weekday, saturday];

export const dayNames = ['Chúa nhật', 'Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy'];

export const weekGroups = [
  { title: 'Thứ Hai đến thứ Sáu', masses: weekday },
  { title: 'Thứ Bảy', masses: saturday },
  { title: 'Chúa nhật', masses: sunday },
];

export const specialDays: SpecialDay[] = [
  {
    date: '2026-12-24',
    name: 'Vọng Giáng Sinh',
    occasion: 'Giáng Sinh',
    masses: [
      { time: '4g30', name: 'Lễ sáng', place: CHURCH },
      { time: '20g00', name: 'Canh thức và lễ đêm Giáng Sinh', place: CHURCH, countdown: 'Lễ Đêm Giáng Sinh', minutes: 120 },
    ],
  },
  {
    date: '2026-12-25',
    name: 'Chúa Giáng Sinh',
    occasion: 'Giáng Sinh',
    masses: [
      { time: '5g00', name: 'Lễ Giáng Sinh, sáng', place: CHURCH },
      { time: '17g00', name: 'Lễ Giáng Sinh, chiều', place: CHURCH },
    ],
  },
  { date: '2027-02-06', name: 'Mùng Một Tết Đinh Mùi', occasion: 'Tết', masses: null },
];

export const places = [
  { name: CHURCH, masses: 'Mọi lễ ngày thường, 16g30 thứ Bảy, Lễ I đến Lễ IV Chúa nhật', address: '[ĐỊA CHỈ NHÀ THỜ]' },
  { name: MARTIN, masses: '19g00 thứ Bảy', address: '[ĐỊA CHỈ ĐỀN MARTINÔ]' },
  { name: CHRIST_KING, masses: '19g00 Chúa nhật, Lễ V', address: '[ĐỊA CHỈ ĐỀN KITÔ VUA]' },
];
