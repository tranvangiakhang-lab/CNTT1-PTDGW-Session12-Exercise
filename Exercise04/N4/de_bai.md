## N4. Lưới tám chuyến kayak 1, 2, 4 cột

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `flex-wrap`, `gap`, kích thước cơ sở và hệ số giãn đổi theo `min-width` (Lesson 03, Session 09)

**Bối cảnh.** Bến thuyền kayak Sóng Lặng có tám chuyến chèo trong tuần, đang xếp thành một cột dài ở mọi màn hình. Chủ bến muốn một cột trên điện thoại, hai cột trên máy tính bảng, bốn cột trên máy tính; thẻ cùng dòng rộng bằng nhau, dòng lấp kín bề ngang, khoảng cách 1rem đều hai chiều.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N4, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu N4, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu N4, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css`, viết ưu tiên điện thoại trước, điểm ngắt 768 px và 1024 px:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.tour-list` | Hộp linh hoạt, tự xuống dòng, khoảng cách 1rem cả hai chiều |
| `.tour-card` | Không còn lề; 1, 2, 4 thẻ mỗi dòng ở 390, 768, từ 1024 px; thẻ cùng dòng rộng bằng nhau, dòng lấp kín |

Tệp phát: `N4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa và `tra_loi.md` ghi: (1) bề rộng thẻ ở 390, 768, 1024, 1280 px; (2) đặt thử `flex-basis: 50%` ở khối 768 px thì mỗi dòng mấy thẻ, vì sao. Đối chiếu: 358 px ở 390 px, 360 px ở 768 px.

**Tự kiểm.** Trong thư mục `N4`, chạy `python kiem_tra.py`.
