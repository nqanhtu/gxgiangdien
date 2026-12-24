import type { ImageMetadata } from 'astro';
import classroom from '../assets/lophoc.jpg';
import stalls from '../assets/gianhang.jpg';
import lanterns from '../assets/densao.jpg';
import bible from '../assets/giaoly.jpg';
import truyenTinEmblem from '../assets/huyhieu.png';

interface Post {
  /** Ghi 2026-12-23 thì tin lên trang chủ trong 30 ngày. Chưa rõ năm thì ghi chữ, tin chỉ nằm ở trang hội đoàn. */
  date: string;
  title: string;
  body: string;
  /** Ảnh dọc hay ngang đều được, trang tự cắt. Có ảnh thì ghi kèm imageAlt tả ảnh. */
  image?: ImageMetadata;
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
  image: ImageMetadata;
  imageAlt: string;
  emblem?: ImageMetadata;
  massTitle: string;
  masses: { time: string; label: string }[];
  intro: string;
  facts: { label: string; value: string }[];
  divisions?: { name: string; age: string; schedule: string }[];
  feature: Post & { image: ImageMetadata; imageAlt: string };
  posts: Post[];
  join: { title: string; body: string };
  facebook: string;
  email?: string;
}

const emptyPost: Post = { date: '[NGÀY]', title: '[TIÊU ĐỀ BÀI VIẾT]', body: '[TÓM TẮT MỘT CÂU]' };

// Thêm một hội đoàn: chép một khối bên dưới rồi sửa, trang riêng sẽ tự có.
export const groups: Group[] = [
  {
    id: 'gioi-tre',
    name: 'Giới Trẻ',
    color: '#9e1b1b',
    motto: 'Sống Đức Tin, Nuôi Dưỡng Hy Vọng, Thắp Sáng Yêu Thương',
    summary: 'Lễ Giới Trẻ 18g00 Chúa nhật. Bổn mạng Thánh Giáo hoàng Gioan Phaolô II.',
    image: stalls,
    imageAlt: 'Gian hàng ẩm thực buổi tối trước nhà thờ, hình minh họa tạm',
    massTitle: 'Lễ Giới Trẻ',
    masses: [{ time: '18g00', label: 'Chúa nhật, Lễ IV, tại Nhà thờ' }],
    intro: '[GIỚI THIỆU NGẮN: Giới Trẻ dành cho ai, sinh hoạt những gì]',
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
      body: 'Giới Trẻ giáo xứ mở gian hàng ẩm thực lúc 18g ngày 23/12/2026.',
      image: lanterns,
      imageAlt: 'Đèn ông sao trong đêm, hình minh họa tạm',
    },
    posts: [
      { date: '22 tháng 10', title: 'Mừng bổn mạng Giới Trẻ', body: 'Thánh lễ mừng Thánh Giáo hoàng Gioan Phaolô II.' },
      emptyPost,
      emptyPost,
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
    image: classroom,
    imageAlt: 'Các em thiếu nhi đeo khăn quàng trong lớp giáo lý, hình minh họa tạm',
    emblem: truyenTinEmblem,
    massTitle: 'Lễ Thiếu Nhi',
    masses: [
      { time: '6g45', label: 'Chúa nhật, Lễ II' },
      { time: '15g30', label: 'Chúa nhật, Lễ III' },
    ],
    intro: '[GIỚI THIỆU NGẮN: số đoàn sinh, số huynh trưởng, sinh hoạt chính]',
    facts: [
      { label: 'Bổn mạng', value: 'Lễ Truyền Tin, 25 tháng 3' },
      { label: 'Sinh hoạt', value: '[NGÀY GIỜ SINH HOẠT]' },
      { label: 'Xứ đoàn trưởng', value: '[TÊN XỨ ĐOÀN TRƯỞNG]' },
      { label: 'Điện thoại', value: '[SỐ LIÊN HỆ]' },
    ],
    // Tên ngành theo Thiếu Nhi Thánh Thể nói chung, chờ xứ đoàn xác nhận
    divisions: ['Chiên Con', 'Ấu Nhi', 'Thiếu Nhi', 'Nghĩa Sĩ', 'Hiệp Sĩ'].map((name) => ({ name, age: '[ĐỘ TUỔI]', schedule: '[GIỜ, PHÒNG]' })),
    feature: {
      date: '[NGÀY]',
      title: '[TIN CHÍNH CỦA XỨ ĐOÀN]',
      body: '[TÓM TẮT HAI CÂU]',
      image: bible,
      imageAlt: 'Sách và nến, hình minh họa tạm',
    },
    posts: [{ date: '25 tháng 3', title: 'Mừng lễ Truyền Tin', body: 'Bổn mạng Xứ Đoàn Truyền Tin.' }, emptyPost, emptyPost],
    join: { title: 'Ghi danh cho con', body: 'Phụ huynh nhắn cho xứ đoàn để ghi danh và hỏi ngành phù hợp với tuổi của con.' },
    facebook: 'https://www.facebook.com/glv.gd',
  },
];

// Tên gợi ý, chờ giáo xứ gửi danh sách
export const otherGroups = [
  { name: 'Ca đoàn', note: '[TÊN CÁC CA ĐOÀN, GIỜ TẬP HÁT]' },
  { name: 'Gia trưởng', note: '[NGƯỜI LIÊN HỆ]' },
  { name: 'Hiền mẫu', note: '[NGƯỜI LIÊN HỆ]' },
  { name: 'Legio Mariae', note: '[NGÀY GIỜ HỌP]' },
  { name: 'Caritas', note: '[NGƯỜI LIÊN HỆ]' },
  { name: '[TÊN HỘI ĐOÀN]', note: '[NGƯỜI LIÊN HỆ]' },
];
