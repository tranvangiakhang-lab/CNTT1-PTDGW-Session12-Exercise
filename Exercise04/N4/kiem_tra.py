"""Bài N4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
Script đọc mã như đã viết. Bố cục thật (số phần tử mỗi dòng, bề rộng, cuộn ngang) xem bằng chế độ thiết bị của trình duyệt.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N4")
k.bo_khung(tieu_de="Bến thuyền kayak Sóng Lặng")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s11()
k.nhom("Lưới tám chuyến")
k.hop_linh_hoat(".tour-list", "Danh sách chuyến là hộp linh hoạt, có đúng tám thẻ", con="li", so_con=8)
k.hop_huong_dong(".tour-list", "Danh sách chuyến xếp theo hàng, tự xuống dòng", huong="row", dong="wrap")
k.kiem_gap_s09(".tour-list", "Khoảng cách 1rem cả giữa hai thẻ cùng dòng lẫn giữa hai dòng", hang="1rem", cot="1rem")
k.khong_dat_thuoc_tinh(".tour-card", ["margin", "margin-top", "margin-right", "margin-bottom", "margin-left"], "Thẻ không còn lề (khoảng cách do gap)",
                       "Lề cộng thêm vào gap làm khoảng cách và số thẻ mỗi dòng sai.")
k.nhom("Ưu tiên điện thoại trước")
k.uu_tien_dien_thoai_s11(it_nhat=2)
k.co_khoi_s11("Hai khối @media: (min-width: 768px) và (min-width: 1024px)", (768, 1024))
k.thu_tu_truy_van_s11()
k.khoi_sau_goc_s11()
k.nhom("Số thẻ mỗi dòng (ước theo mã) và dòng lấp kín")
k.uoc_so_moi_dong_s11(".tour-list", ".tour-card", "Ước theo mã: 1, 2, 4, 4 thẻ mỗi dòng ở 390, 768, 1024, 1280 px",
                      {390: (358, 1), 768: (736, 2), 1024: (992, 4), 1280: (1248, 4)})
for w in (390, 768, 1024, 1280):
    with k.be_rong(w):
        k.phan_tu_co_gian(".tour-card", f"Ở {w} px thẻ có hệ số giãn từ 1 (dòng lấp kín bề ngang)", gian_toi_thieu=1, so=8)
k.ket_luan()
