export interface Featured {
  title: string;
  place: string;
  /** Chương trình từng ngày, giờ lễ phải khớp với specialDays trong gio-le.ts */
  days: { date: string; name: string; items: { when: string; text: string }[] }[];
  notes: string[];
}

// Theo bảng "Chương trình mừng đại lễ Chúa Giáng Sinh 2026" của giáo xứ
export const featured: Featured = {
  title: 'Chương trình mừng đại lễ Chúa Giáng Sinh 2026',
  place: 'Các thánh lễ cử hành tại Nhà thờ Giáo xứ Giang Điền.',
  days: [
    {
      date: '2026-12-24',
      name: 'Thứ Năm, 24/12',
      items: [
        { when: 'Sáng', text: 'Thánh lễ như thường lệ, 4g30.' },
        { when: 'Chiều', text: 'Không cử hành thánh lễ.' },
        { when: 'Tối', text: '19g30 chuông I, 20g00 chuông II. Nguyện kinh, canh thức Giáng Sinh, rước Chúa Hài Đồng từ cuối nhà thờ lên cung thánh, thánh lễ trọng thể mừng Chúa Giáng Sinh.' },
      ],
    },
    {
      date: '2026-12-25',
      name: 'Thứ Sáu, 25/12',
      items: [
        { when: 'Sáng', text: '4g30 chuông I, 5g00 chuông II. Nguyện kinh, thánh lễ trọng thể mừng Chúa Giáng Sinh.' },
        { when: 'Chiều', text: '16g30 chuông I, 17g00 chuông II. Nguyện kinh, cung nghinh Chúa Hài Đồng, thánh lễ trọng thể mừng Chúa Giáng Sinh.' },
      ],
    },
  ],
  notes: [
    'Lễ Giáng Sinh là lễ trọng, lễ buộc, buộc kiêng việc xác.',
    'Khi đọc Kinh Tin Kính đến chỗ “Bởi phép Chúa Thánh Thần…”, xin cộng đoàn quỳ gối.',
    'Chương trình này đã được niêm yết ở cuối thánh đường.',
  ],
};

/** Các thông báo khác, mới nhất ở đầu */
export const notices: { date: string; title: string; body: string }[] = [];
