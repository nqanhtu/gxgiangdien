# Bản vẽ gốc

Tranh trong `src/assets` được vẽ bằng Python ra SVG, rồi chụp thành ảnh bằng trình duyệt.

- `giangdien.py`: Nhà thờ Giang Điền, vẽ theo ảnh chụp mặt trước.
- `ve_hero.py`: các lớp của cảnh đầu trang chủ (`hero`, `lights`), cỡ 2880x1000, trục nhà thờ nằm chính giữa.
- `ve_hinh_nho.py`: đèn ông sao (1200x800), gian hàng và lớp học (1800x900).
- `ve-trang-tri.py`: chữ Mừng Chúa Giáng Sinh, băng rôn, ngôi sao đèn LED trên tháp chuông, ghi thẳng vào `src/assets/giang-sinh`. Mỗi năm đổi `YEAR` rồi chạy lại, xong mới đổi `decorUntil` trong `src/components/Hero.astro`; chưa đổi thì mùa sau trang tự ẩn phần này.
- `nen.py`, `hoi_doan.py`: các hàm và cảnh nền dùng chung.

Chạy trong thư mục này: `mkdir -p img && python3 ve_hero.py && python3 ve_hinh_nho.py`. Mở các tệp trong `img/` bằng trình duyệt để xem. Lớp `lights` cần chụp với nền trong suốt.
