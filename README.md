# Phát hiện cộng đồng trên mạng xã hội đa lớp – Nhóm 8 (SNA), bản V7

Mã nguồn, dữ liệu và kết quả thực nghiệm của đề tài. Cơ sở thuật toán: Santra và cs.,
"Efficient community detection in multilayer networks using boolean compositions",
Frontiers in Big Data 6:1144793 (2023) (bản PDF trong `tai-lieu/`).

## Nội dung kho
| Thư mục / tệp | Nội dung |
|---|---|
| `src/decoupling.py` | CE-AND (Algorithm 5), CE-OR (Algorithm 6) và cải tiến CE-OR-B |
| `src/exp_group.py` | Hàm dùng chung: đọc dữ liệu, NMI, ARI, omega, C-SG-AND/OR, modularity đa lớp, WL-Merge, baseline multinet |
| `src/run.py` | Thí nghiệm E1–E5 → `results/results.json` |
| `src/make_figures.py` | Vẽ hình E2–E5 → `figs/` |
| `src/exp_v7.py` | Thí nghiệm E6–E9 → `results/v7_e6.json` … `v7_e9.json` |
| `src/chay_bo_sung.py` | Chọn λ của WL-Merge (`results/v7_lambda_split.json`) và 7 baseline multinet (`results/multinet.json`) |
| `src/kiem_thu_decoupling.py` | Kiểm thử nhỏ cho `decoupling.py` |
| `src/convert_data.py` | Tách tệp multiplex của CoMuNeLab thành từng lớp (dữ liệu trong `data/` đã tách sẵn) |
| `data/` | AUCS (5 lớp, 61 nút) và Lazega (3 lớp, 71 nút) |

## Thay đổi so với v5
- `decoupling.py`: cạnh nội xét trong **cùng một lớp** (`internal_union`); cạnh cầu = cạnh OR không là cạnh nội ở lớp nào chứa nó; tham số `loops` bật/tắt khuyên độc lập với β (mặc định bật khi β > 0).
- `exp_group.py`: `bridge_fraction` dùng cùng định nghĩa. Chế độ `all` cũ không dùng cho E6–E9 nữa.
- `exp_v7.py`: E6 (thêm bốn cấu hình β × khuyên), E7 (p_out đến 0,03, Wilcoxon + Holm), E8 (10 mẫu nhiễu × 5 hạt giống, mọi lớp), E9 (đo 10 lần, trung vị, IQR).
- `kiem_thu_decoupling.py`: kiểm thử cặp 2–21, β = 0 ≡ CE-OR, tổng trọng số khi β = 1.

## Cách chạy lại
Cần Python 3.12 (gói `uunet` cho baseline multinet chỉ có bản cho Python 3.8–3.12). Chạy từ thư mục gốc của kho.

```
pip install -r requirements.txt
pip install uunet
```

Linux / macOS:
```
PYTHONHASHSEED=0 python src/run.py            # E1–E5 (khoảng 1 phút)
python src/make_figures.py                    # hình E2–E5
PYTHONHASHSEED=0 python src/exp_v7.py all     # E6–E9 (khoảng 8–12 phút)
PYTHONHASHSEED=0 python src/chay_bo_sung.py   # chọn λ + baseline multinet (dưới 1 phút)
python src/kiem_thu_decoupling.py             # kiểm thử
```

Windows (PowerShell): đặt biến môi trường một lần cho cửa sổ đang mở, rồi chạy các lệnh như trên nhưng bỏ phần `PYTHONHASHSEED=0` ở đầu:
```
$env:PYTHONHASHSEED = "0"
py -3.12 src/run.py
```

Với hạt giống cố định và `PYTHONHASHSEED=0`, kết quả E1–E8 chạy lại trùng với các tệp trong `results/`; thời gian chạy (E9) phụ thuộc máy. Baseline multinet không nhận hạt giống nên số của chúng dao động nhẹ giữa các lần chạy.
