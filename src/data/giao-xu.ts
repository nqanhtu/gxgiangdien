// Thông tin chung. Chỗ trong [NGOẶC VUÔNG] là chưa có, chạy `npm run cho-trong` để liệt kê.
export const parish = {
  name: 'Giáo xứ Giang Điền',
  dedication: 'Kính Thánh Giuse Thợ, Giáo phận Xuân Lộc',
  church: 'Nhà thờ Giang Điền',
  address: '[SỐ NHÀ, TÊN ĐƯỜNG]',
  area: 'Trảng Bom, Đồng Nai',
  deanery: 'Giáo hạt Phú Thịnh',
  diocese: 'Giáo phận Xuân Lộc',
  officePhone: '[SỐ VĂN PHÒNG]',
  emergencyPhone: '[SỐ KHẨN CẤP]',
  officeHours: '[GIỜ MỞ CỬA]',
  email: '[EMAIL GIÁO XỨ]',
  priest: '[TÊN CHA XỨ]',
  subparishes: '[DANH SÁCH GIÁO KHU]',
  history: '[LỊCH SỬ GIÁO XỨ: năm thành lập, các cha xứ, những lần xây dựng nhà thờ]',
  confession: '[GIỜ GIẢI TỘI]',
  mapUrl: 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent('Nhà thờ Giang Điền'),
};

// Đổi thành true khi nội dung đã đủ, để Google được đưa trang vào kết quả tìm kiếm
export const allowSearch = false;
