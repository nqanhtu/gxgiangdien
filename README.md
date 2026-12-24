# Website Giáo xứ Giang Điền

Trang tĩnh dựng bằng [Astro](https://docs.astro.build/). Dữ liệu viết sẵn trong `src/data`, chưa dùng CMS.

## Chạy

Cần Node 22.23.4 trở lên (bản chẵn).

```bash
npm install
npm run dev
```

| Lệnh | Việc |
|---|---|
| `npm run dev` | Mở trang ở `http://localhost:4321` |
| `npm run build` | Dựng ra `dist/` |
| `npm run check` | Kiểm tra kiểu dữ liệu |
| `npm test` | Test phần tính giờ lễ và mùa phụng vụ |
| `npm run anh -- <ảnh>` | Thêm ảnh thật, xem mục Ảnh |
| `npm run cho-trong` | Liệt kê các chỗ `[CÒN THIẾU]` còn phải điền, trang đang tự ẩn |

## Sửa nội dung

| Muốn sửa | Tệp |
|---|---|
| Giờ lễ, giờ lễ riêng (Giáng Sinh, Tết), ba nơi cử hành | `src/data/gio-le.ts` |
| Địa chỉ, điện thoại, cha xứ, giờ giải tội | `src/data/giao-xu.ts` |
| Thông báo | `src/data/thong-bao.ts` |
| Mục "Tôi muốn…" (đang là mẫu nên ẩn, bật bằng `approved` trong `giao-xu.ts`) | `src/data/toi-muon.ts` |
| Thiếu nhi, Giới trẻ và chuyên trang | `src/data/hoi-doan.ts` |
| Giao diện theo mùa và theo dịp (màu, ngày đổi) | `src/data/giao-dien.ts` |
| Các ngày lễ trên trang chủ | `src/data/ngay-le.ts` |

Thêm một mục vào `groups` trong `hoi-doan.ts` là có trang `/<id>/`. `id` không được trùng trang có sẵn như `gio-le`, `thong-bao`; nếu trùng thì `npm run build` báo lỗi.

Khi có giờ lễ riêng, thay `masses: null` bằng **toàn bộ** các lễ trong ngày đó. Giờ này thay hẳn lịch thường của ngày đó ở đồng hồ "Thánh lễ kế tiếp", bảng giờ lễ và phần chọn ngày. Nhớ sửa cả chương trình trong `thong-bao.ts` nếu có.

Trang chủ chỉ nêu giờ lễ đặc biệt của bảy ngày tới và chương trình trong `thong-bao.ts`, ngày đã qua tự ẩn; giờ lễ thường ngày nằm ở trang Giờ lễ. Xem thử một ngày khác bằng `?ngay=2026-12-27`.

Thêm `countdown: 'Tên lễ'` vào một lễ thì trang chủ đếm ngược tới giờ lễ đó, bắt đầu trước chín ngày.

Trong giờ lễ, trang chủ ghi lễ đang cử hành. Mỗi lễ tính chừng một tiếng, lễ dài hơn thì thêm `minutes: 120`. Xem thử bằng `?ngay=2026-12-24&gio=20:15`, đồng hồ chạy tiếp từ giờ đó.

Giao diện tự đổi theo ngày. Xem trước bằng cách thêm `?mua=tet` vào địa chỉ; tên các giao diện ở `giao-dien.ts`. Dây đèn, sao, mây và quầng sáng vẽ bằng `tranh-ve/ve-giang-sinh.py`.

Trên điện thoại, thanh dưới cùng nằm ở `src/components/TabBar.astro`. Trang thêm được vào màn hình chính như một ứng dụng: tên và màu ở `public/manifest.webmanifest`, hình ở `public/icon`. Logo (mái nhọn, cửa vòm và tháp chuông) nằm ở `Header.astro`, `public/favicon.svg` và `public/icon`, đổi thì đổi cả ba.

## Ảnh

Ảnh thật (tin, ảnh bìa hội đoàn) nằm ở kho R2 `gxgiangdien-media`, không nằm trong repo. Ảnh giao diện như logo, hình vẽ vẫn ở `src/assets`.

1. Đặt tên ảnh bằng chữ thường không dấu, ví dụ `gioi-tre-trai-he.jpg`.
2. Chạy `npm run anh -- ~/Downloads/gioi-tre-trai-he.jpg`, ghi được nhiều ảnh một lúc. Lệnh này thu ảnh thành nhiều cỡ, bỏ thông tin ẩn như nơi chụp, tải lên R2 và ghi vào `src/data/anh.json`. Lần đầu cần `npx wrangler login`; thêm `--chi-may-nay` thì chưa tải lên.
3. Trong `hoi-doan.ts` ghi `image: 'gioi-tre-trai-he'` và `imageAlt` tả ảnh. Gõ sai tên thì `npm run check` báo lỗi.

Thay ảnh: chạy lại lệnh với ảnh mới cùng tên. Ảnh có thiếu nhi phải được phụ huynh và hội đoàn đồng ý. Trên web, `worker/index.js` phát ảnh ở `/anh/`; ở localhost ảnh lấy từ thư mục `.anh/`, máy khác chưa có thì xem từ web thật.

## Đưa lên mạng

Repo kết nối với Cloudflare Workers: mỗi lần `main` thay đổi, Cloudflare chạy `npm run build` rồi `npx wrangler deploy`. Cấu hình ở `wrangler.jsonc`, khóa Cloudflare dùng khi dựng cần quyền Workers R2 Storage; `name` phải trùng tên Worker trên Cloudflare.

Trang đang chặn máy tìm kiếm. Khi nội dung đã đủ, đổi `allowSearch` thành `true` trong `src/data/giao-xu.ts`.

## Ghi chú

- Lễ kế tiếp và mùa phụng vụ tính trên máy người xem, theo giờ Việt Nam. Mùa tính từ ngày Phục Sinh nên không phải sửa hằng năm; `ngay-le.ts` `specialDays` và ngày Tết trong `giao-dien.ts` thì phải cập nhật.
- Hình trong `src/assets` là hình vẽ tạm, trừ `huyhieu.png` là huy hiệu Xứ Đoàn Truyền Tin. Nhà thờ trong `hero-nha-tho`, `densao`, `gianhang` vẽ theo ảnh thật của Nhà thờ Giang Điền. Thay ảnh thật cùng tên tệp là được, nhớ sửa phần mô tả `alt`.
- Trang lấy tone sáng làm chủ đạo, mùa nào cũng vậy. Mỗi mùa chỉ đổi màu nhấn, màu nền nhạt và chân trang.
- Cảnh đầu trang chủ (`src/components/Hero.astro`) ghép từ nhà thờ nền trong suốt `hero-nha-tho.webp`, lớp đèn `hero-den.webp` và trời, mây, sao trong `src/assets/troi`, cùng cỡ.
- Cảnh trời sáng tối theo giờ thật ở Việt Nam, tính từ độ cao mặt trời tại Giang Điền. Màu và các mốc ở `src/lib/troi.js`. Xem thử giờ khác bằng cách thêm `?gio=18:30` vào địa chỉ trang chủ.
- Hiệu ứng tự tắt khi máy người xem bật "giảm chuyển động".
