import { parish } from './giao-xu.ts';

// NỘI DUNG MẪU, đang ẩn. Cha xứ duyệt xong thì đổi approved.requests trong giao-xu.ts.
export const requests = [
  { title: 'Đi lễ lần đầu', body: 'Bạn cứ đến trước giờ lễ khoảng 10 phút, ngồi chỗ nào cũng được.', action: 'Có thể hỏi ban tiếp đón ở cửa chính.' },
  { title: 'Xưng tội', body: 'Đến trong giờ giải tội, hoặc hẹn riêng với cha xứ.', action: parish.confession },
  { title: 'Rửa tội cho con', body: 'Ghi danh trước, mang giấy khai sinh của bé và chọn người đỡ đầu.', action: `Văn phòng: ${parish.officePhone}` },
  { title: 'Đăng ký hôn phối', body: 'Báo sớm cho cha xứ, mang giấy rửa tội, thêm sức và chứng chỉ giáo lý hôn nhân.', action: 'Nên báo trước [SỐ THÁNG] tháng' },
  { title: 'Xin lễ', body: 'Ghi ý lễ và tên người được cầu nguyện tại văn phòng.', action: `Văn phòng: ${parish.officeHours}` },
  { title: 'Mời cha thăm bệnh nhân', body: 'Gọi ngay, kể cả ban đêm. Cho biết tên người bệnh và địa chỉ.', action: `Khẩn cấp: ${parish.emergencyPhone}` },
];
