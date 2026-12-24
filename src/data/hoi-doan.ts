import type { ImageMetadata } from 'astro';
import truyenTinEmblem from '../assets/huyhieu.png';
import type photos from './anh.json';

/** Tên ảnh thật đã thêm bằng `npm run anh`, hoặc ảnh trong src/assets */
export type Photo = keyof typeof photos | ImageMetadata;

export interface Post {
  /** Ghi 2026-12-23 thì tin lên trang chủ trong 30 ngày. Chưa rõ năm thì ghi chữ, tin chỉ nằm ở trang hội đoàn. */
  date: string;
  title: string;
  body: string;
  /** Ảnh dọc hay ngang đều được, trang tự cắt. Có ảnh thì ghi kèm imageAlt tả ảnh. */
  image?: Photo;
  imageAlt?: string;
}

export interface Group {
  /** Đường dẫn: /<id>/, không được trùng trang có sẵn như gio-le, thong-bao */
  id: string;
  name: string;
  /** Màu tên hội đoàn và nút, phải đọc rõ trên nền sáng và dưới chữ trắng */
  color: string;
  motto: string;
  summary: string;
  image: Photo;
  imageAlt: string;
  emblem?: ImageMetadata;
  massTitle: string;
  masses: { time: string; label: string }[];
  intro: string;
  facts: { label: string; value: string }[];
  divisions?: { name: string; age: string; schedule: string }[];
  feature: Post & { image: Photo; imageAlt: string };
  posts: Post[];
  join: { title: string; body: string };
  facebook: string;
  email?: string;
}

// Thêm một hội đoàn: chép một khối bên dưới rồi sửa, trang riêng sẽ tự có.
export const groups: Group[] = [
  {
    id: 'gioi-tre',
    name: 'Giới Trẻ',
    color: '#9e1b1b',
    motto: 'Sống Đức Tin, Nuôi Dưỡng Hy Vọng, Thắp Sáng Yêu Thương',
    summary: 'Lễ Giới Trẻ 18g00 Chúa nhật. Bổn mạng Thánh Giáo hoàng Gioan Phaolô II.',
    image: 'gioi-tre-bia',
    imageAlt: 'Các bạn Giới Trẻ chụp chung trước cung thánh trong ngày lễ bổn mạng',
    massTitle: 'Lễ Giới Trẻ',
    masses: [{ time: '18g00', label: 'Chúa nhật, Lễ IV, tại Nhà thờ' }],
    intro: 'Giới Trẻ Giang Điền là nơi các bạn trẻ trong giáo xứ gặp nhau để sống đạo giữa đời thường, học hỏi và phục vụ. Nhóm chính thức ra mắt ngày 2 tháng 7 năm 2025.',
    facts: [
      { label: 'Bổn mạng', value: 'Thánh Giáo hoàng Gioan Phaolô II, 22 tháng 10' },
      { label: 'Sinh hoạt', value: '[NGÀY GIỜ SINH HOẠT]' },
      { label: 'Trưởng nhóm', value: '[TÊN TRƯỞNG NHÓM]' },
      { label: 'Email', value: 'gioitregd@gmail.com' },
      { label: 'Điện thoại', value: '[SỐ LIÊN HỆ]' },
    ],
    feature: {
      date: '2026-12-23',
      title: 'Gian hàng ẩm thực của Giới Trẻ',
      body: 'Trước đêm Ca mừng Chúa Giáng Sinh, Giới Trẻ mở gian hàng lúc 18g00 trong khuôn viên giáo xứ, có trà sữa, cá viên và bánh tráng tép hành.',
      image: 'gioi-tre-gian-hang',
      imageAlt: 'Một bạn Giới Trẻ mặc áo trắng cổ đỏ xếp đồ ăn vào hộp',
    },
    posts: [
      {
        date: '2026-12-05',
        title: 'Dựng nhà gỗ đón Chúa Giáng Sinh',
        body: 'Trong Mùa Vọng, Giới Trẻ góp tay dựng khung nhà gỗ trong khuôn viên giáo xứ, chuẩn bị mừng Chúa đến.',
        image: 'gioi-tre-dung-nha-go',
        imageAlt: 'Hai người dựng khung nhà gỗ trong sân nhà thờ vào buổi tối',
      },
      {
        date: '2026-11-22',
        title: 'Dự Đại hội Giới Trẻ Giáo phận Xuân Lộc',
        body: 'Giới Trẻ Giang Điền tham dự Đại hội Giới Trẻ Giáo phận Xuân Lộc 2026 với chủ đề “Thắp lửa thừa sai”.',
        image: 'gioi-tre-dai-hoi',
        imageAlt: 'Nhóm Giới Trẻ Giang Điền đứng dưới cổng Đại hội “Thắp lửa thừa sai”',
      },
      {
        date: '2026-10-22',
        title: 'Mừng bổn mạng Giới Trẻ',
        body: 'Giới Trẻ dâng Thánh lễ kính Thánh Giáo hoàng Gioan Phaolô II, bổn mạng của nhóm, cùng quý Cha và cộng đoàn.',
        image: 'gioi-tre-bon-mang',
        imageAlt: 'Chân dung Thánh Giáo hoàng Gioan Phaolô II giữa hoa đỏ và trắng',
      },
    ],
    join: { title: 'Tham gia Giới Trẻ', body: 'Đến dự lễ 18g00 Chúa nhật rồi gặp anh chị trong nhóm sau lễ, hoặc nhắn tin trước cho nhóm.' },
    facebook: 'https://www.facebook.com/profile.php?id=61577017660861',
    email: 'gioitregd@gmail.com',
  },
  {
    id: 'xu-doan-truyen-tin',
    name: 'Xứ Đoàn Truyền Tin',
    color: '#232a5c',
    motto: 'Thuộc Liên đoàn Các Thánh Tử Đạo Việt Nam, Xuân Lộc',
    summary: 'Lễ Thiếu Nhi 6g45 và 15g30 Chúa nhật. Bổn mạng lễ Truyền Tin.',
    image: 'xu-doan-bia',
    imageAlt: 'Thiếu nhi Xứ Đoàn Truyền Tin xếp hàng trong sân nhà thờ ngày khai giảng giáo lý',
    emblem: truyenTinEmblem,
    massTitle: 'Lễ Thiếu Nhi',
    masses: [
      { time: '6g45', label: 'Chúa nhật, Lễ II' },
      { time: '15g30', label: 'Chúa nhật, Lễ III' },
    ],
    intro: 'Xứ Đoàn Truyền Tin đồng hành với thiếu nhi từ 5 đến 16 tuổi qua Thánh lễ, giờ giáo lý Chúa nhật và các sinh hoạt trong năm. Năm học 2026-2027 có 34 lớp thuộc năm ngành, với chủ đề “Lớn lên trong Chúa Giêsu”.',
    facts: [
      { label: 'Bổn mạng', value: 'Lễ Truyền Tin, 25 tháng 3' },
      { label: 'Giáo lý', value: 'Chúa nhật, ca sáng 8g10 đến 9g30, ca chiều 16g45 đến 18g00' },
      { label: 'Xứ đoàn trưởng', value: '[TÊN XỨ ĐOÀN TRƯỞNG]' },
      { label: 'Điện thoại', value: '[SỐ LIÊN HỆ]' },
    ],
    // Theo bảng xếp phòng năm học 2026-2027
    divisions: [
      { name: 'Chiên Con', age: '5 đến 6 tuổi', schedule: 'Sáng, phòng 2, 3, 5, 6, 7' },
      { name: 'Ấu Nhi', age: '7 đến 9 tuổi', schedule: 'Sáng, Hội trường và phòng 11 đến 18' },
      { name: 'Thiếu Nhi', age: '10 đến 12 tuổi', schedule: '10 tuổi: sáng, phòng 19 đến 21. 11 và 12 tuổi: chiều, Hội trường và phòng 2, 3, 5, 11, 12' },
      { name: 'Nghĩa Sĩ', age: '13 đến 15 tuổi', schedule: 'Chiều, phòng 13 đến 21' },
      { name: 'Hiệp Sĩ', age: '16 tuổi', schedule: '[GIỜ, PHÒNG]' },
    ],
    feature: {
      date: '2026-12-13',
      title: 'Trạm Yêu Thương mùa Giáng Sinh',
      body: 'Gian hàng bác ái của Xứ Đoàn mở các buổi tối từ 13/12 đến lễ Giáng Sinh 2026. Lợi nhuận được dành làm quà cho trẻ em có hoàn cảnh khó khăn.',
      image: 'xu-doan-tram-yeu-thuong',
      imageAlt: 'Bảng Trạm Yêu Thương, gian hàng bác ái mùa Giáng Sinh, sáng đèn buổi tối',
    },
    posts: [
      {
        date: 'tháng 9 năm 2026',
        title: 'Đêm Hội Trăng Rằm',
        body: 'Thiếu nhi và cộng đoàn cùng vui Đêm Hội Trăng Rằm trong khuôn viên giáo xứ.',
        image: 'xu-doan-trang-ram',
        imageAlt: 'Đông đảo gia đình ngồi dự Đêm Hội Trăng Rằm, nhìn từ trên cao',
      },
      {
        date: '2026-09-13',
        title: 'Khai giảng năm học giáo lý 2026-2027',
        body: 'Thiếu nhi mừng khai giảng năm học giáo lý với chủ đề “Lớn lên trong Chúa Giêsu”, mở đầu bằng múa lân và hồi trống khai giảng.',
        image: 'xu-doan-khai-giang',
        imageAlt: 'Hồi trống khai giảng năm học giáo lý',
      },
      {
        date: 'tháng 3 năm 2026',
        title: 'Mừng bổn mạng Xứ Đoàn Truyền Tin',
        body: 'Thiếu nhi hiệp dâng Thánh lễ mừng bổn mạng Xứ Đoàn cùng Cha chánh xứ và Cha tuyên úy, rồi vui hội chợ với các gian trò chơi và ẩm thực.',
        image: 'xu-doan-bon-mang',
        imageAlt: 'Cung thánh nhà thờ trong Thánh lễ mừng bổn mạng Xứ Đoàn',
      },
    ],
    join: { title: 'Ghi danh cho con', body: 'Phụ huynh nhắn cho xứ đoàn để ghi danh và hỏi ngành phù hợp với tuổi của con.' },
    facebook: 'https://www.facebook.com/glv.gd',
  },
];

// Tên gợi ý, chưa hiện ở đâu. Khi giáo xứ gửi đủ danh sách thì mở lại trang Hội đoàn ở /hoi-doan/ và bỏ chuyển hướng 302 trong public/_redirects
export const otherGroups = [
  { name: 'Ca đoàn', note: '[TÊN CÁC CA ĐOÀN, GIỜ TẬP HÁT]' },
  { name: 'Gia trưởng', note: '[NGƯỜI LIÊN HỆ]' },
  { name: 'Hiền mẫu', note: '[NGƯỜI LIÊN HỆ]' },
  { name: 'Legio Mariae', note: '[NGÀY GIỜ HỌP]' },
  { name: 'Caritas', note: '[NGƯỜI LIÊN HỆ]' },
  { name: '[TÊN HỘI ĐOÀN]', note: '[NGƯỜI LIÊN HỆ]' },
];
