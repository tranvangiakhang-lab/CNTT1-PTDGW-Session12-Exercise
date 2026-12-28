# Trả lời N4

1. Bề rộng thẻ theo kích thước hiển thị:

| Bề rộng màn hình | Số thẻ mỗi dòng | Bề rộng mỗi thẻ |
|---:|---:|---:|
| 390 px | 1 | 358 px |
| 768 px | 2 | 360 px |
| 1024 px | 4 | 236 px |
| 1280 px | 4 | 300 px |

2. Nếu đặt `flex-basis: 50%` ở khối 768 px thì mỗi dòng có 2 thẻ. Hai thẻ có tổng kích thước cơ sở bằng 100% chiều rộng vùng chứa, chưa tính `gap: 1rem`, nên tổng kích thước ban đầu lớn hơn vùng chứa. `flex-shrink: 1` cho phép hai thẻ co lại để vừa một dòng; `flex-grow: 1` giúp chúng có chiều rộng bằng nhau và lấp kín dòng.
