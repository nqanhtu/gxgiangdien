# Bản vẽ gốc

Tranh trong `src/assets` được vẽ bằng Python ra SVG, rồi chụp thành ảnh bằng trình duyệt.

- `giangdien.py`: Nhà thờ Giang Điền, vẽ theo ảnh chụp mặt trước.
- `ve_hero.py`: các lớp của cảnh đầu trang chủ (`hero`, `left`, `right`, `lights`), cỡ 1800x1000.
- `ve_hinh_nho.py`: đèn ông sao (1200x800), gian hàng và lớp học (1800x900).
- `nen.py`, `hoi_doan.py`: các hàm và cảnh nền dùng chung.

Chạy trong thư mục này: `mkdir -p img && python3 ve_hero.py && python3 ve_hinh_nho.py`. Mở các tệp trong `img/` bằng trình duyệt để xem. Lớp `left`, `right`, `lights` cần chụp với nền trong suốt.
