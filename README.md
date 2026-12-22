# Phát hiện cộng đồng trên mạng xã hội đa lớp – Nhóm 8 (SNA), bản V7

Mã nguồn, dữ liệu và kết quả thực nghiệm cho đề tài môn **Phân tích Mạng Xã hội (SNA)**, cao học Công nghệ thông tin (Nhóm 8). Đây là bản **V7 (22/12/2026)**: toàn bộ thí nghiệm E1–E9 và baseline multinet được chạy lại trên cùng một máy.

Thuật toán cơ sở: A. Santra *et al.*, "Efficient community detection in multilayer networks using Boolean compositions," *Front. Big Data*, vol. 6, 1144793, 2023.

Nội dung đề tài:

- **CE-AND, CE-OR**: cài đặt theo Algorithm 5 và 6 của bài báo. Cạnh nội của lớp *i* là cạnh có hai đầu cùng một cộng đồng của chính lớp *i*.
- **CE-OR-B** (cải tiến của nhóm): đưa cạnh cầu trở lại đồ thị meta của CE-OR với trọng số `w(A,B) = |E_AB| + β·|B_AB|`, kèm khuyên trên mỗi nút meta bằng số cạnh bên trong nút đó; β ∈ {0; 0,25; 0,5; 0,75; 1} được chọn theo modularity trên mạng OR (không dùng nhãn). Khi β = 0 và tắt khuyên, CE-OR-B trùng CE-OR.
- **WL-Merge**: gộp các lớp có trọng số theo độ hữu ích, do nhóm thiết kế, giữ lại làm phương pháp đối chứng.

## Nội dung kho

| Thư mục / tệp | Nội dung |
|---|---|
| `src/decoupling.py` | CE-AND, CE-OR, CE-OR-B (tham số `beta`, `loops`) |
| `src/exp_group.py` | Hàm dùng chung: đọc dữ liệu, NMI, ARI, omega, C-SG-AND/OR, modularity đa lớp, WL-Merge, baseline multinet |
| `src/run.py` | Thí nghiệm E1–E5 → `results/results.json` |
| `src/make_figures.py` | Vẽ hình E2–E5 → `figs/` |
| `src/exp_v7.py` | Thí nghiệm E6–E9 → `results/v7_e6.json` … `v7_e9.json` |
| `src/chay_bo_sung.py` | Chọn λ của WL-Merge (`results/v7_lambda_split.json`) và 7 baseline multinet (`results/multinet.json`) |
| `src/kiem_thu_decoupling.py` | Kiểm thử nhỏ cho `decoupling.py` |
| `src/convert_data.py` | Tách tệp multiplex của CoMuNeLab thành từng lớp, tạo tệp nhãn Lazega |
| `data/AUCS/` | AUCS: 61 nút, 5 lớp (lunch, facebook, coauthor, leisure, work) |
| `data/Lazega/` | Lazega Law Firm: 71 nút, 3 lớp (advice, friendship, co-work), nhãn văn phòng và lĩnh vực |
| `results/results.json` | Kết quả E1–E5 |
| `results/v7_e6.json` … `v7_e9.json` | Kết quả E6–E9 |
| `results/v7_lambda_split.json` | Chọn λ trên tập hạt giống tách riêng |
| `results/multinet.json` | Kết quả 7 baseline multinet |
| `figs/` | Các hình đã vẽ (E2–E5, trọng số lớp khi có nhiễu) |
| `tai-lieu/` | Bài báo gốc (bản PDF) |
| `DATA_LICENSE.md` | Nguồn và giấy phép của dữ liệu |

## Thay đổi của V7 so với bản trước

- `decoupling.py`: cạnh nội xét trong **cùng một lớp** (`internal_union`). Bản trước ghép "có cạnh" của lớp này với "cùng cộng đồng" của lớp khác. Cạnh cầu là cạnh OR không là cạnh nội ở lớp nào chứa nó. Tham số `loops` bật/tắt khuyên độc lập với β (mặc định bật khi β > 0).
- `exp_group.py`: `bridge_fraction` dùng cùng định nghĩa. Chế độ `all` cũ không dùng cho E6–E9 nữa.
- `exp_v7.py`: E6 thêm bốn cấu hình β × khuyên; E7 mở rộng xác suất cạnh ngoài đến 0,03, kiểm định Wilcoxon ghép cặp với hiệu chỉnh Holm; E8 dùng 10 mẫu nhiễu × 5 hạt giống cho mọi lớp; E9 đo 10 lần, báo cáo trung vị và khoảng tứ phân vị.
- `chay_bo_sung.py` (mới): một lệnh tạo lại `v7_lambda_split.json` và `multinet.json`.
- Toàn bộ E1–E9 và baseline multinet chạy lại trên cùng một máy (Windows 11). Kết quả E1–E8 trùng hoàn toàn với lần chạy trước trên Linux (trừ thời gian chạy).

## Nguồn gốc của mã

Mã trong `src/` được viết mới cho đề tài, không sao chép từ mã nguồn của bài gốc.

| Thành phần | Nguồn |
|---|---|
| Louvain (thuật toán đơn lớp) | Thư viện NetworkX |
| Omega index | Công thức của bài báo gốc, tự cài đặt |
| C-SG-OR, C-SG-AND | Theo định nghĩa phép OR/AND giữa các lớp của bài báo gốc |
| CE-AND, CE-OR | Theo Algorithm 5 và 6 của bài báo gốc, tự cài đặt |
| CE-OR-B | Cải tiến của đề tài |
| Modularity đa lớp | Dạng của Mucha *et al.* (Science, 2010); tự cài đặt Louvain tổng quát |
| WL-Merge | Đề xuất của đề tài, dùng làm phương pháp đối chứng |
| Mô hình nhiễu (E3, E8), lấy mẫu lại cạnh (E4) | Thiết kế của đề tài |
| Kiểm định Wilcoxon | Thư viện SciPy |
| Baseline multinet (glouvain, Infomap đa lớp, ABACUS, clique percolation, flat_ec, flat_nw, MDLP) | Gói `uunet` (multinet), chỉ dùng để so sánh trong E6 |

## Các thí nghiệm

- **E1**: độ chính xác trên Lazega so với nhãn văn phòng và lĩnh vực (omega index, NMI). AUCS chưa có nhãn nên chỉ báo cáo modularity trung bình Q̄ và số cộng đồng.
- **E2**: ảnh hưởng của λ (WL-Merge).
- **E3**: chịu nhiễu theo lớp: lần lượt thay một tỉ lệ cạnh của từng lớp bằng cạnh ngẫu nhiên, so WL-Merge với gộp đều và C-SG-OR.
- **E4**: độ ổn định khi lấy mẫu lại 90% cạnh.
- **E5**: phân tích trọng số lớp của WL-Merge.
- **E6**: so sánh C-SG-AND/OR, CE-AND, CE-OR (hai dạng trọng số w_a, w_f), CE-OR-B, bốn cấu hình β × khuyên và modularity đa lớp trên Lazega và AUCS (20 hạt giống); 7 baseline multinet, mỗi phương pháp 5 lần.
- **E7**: mạng tổng hợp 2 lớp, 1000 nút, 10 cộng đồng; tăng dần tỉ lệ cạnh cầu (16,0% đến 72,8%); NMI với nhãn sinh trên 20 mạng.
- **E8**: thay lần lượt từng lớp bằng cạnh ngẫu nhiên (p = 0,3; 0,7; 1), 10 mẫu nhiễu × 5 hạt giống.
- **E9**: thời gian chạy toàn bộ quy trình theo kích thước mạng (500 đến 4000 nút), 10 lần đo.

Mỗi cấu hình của nhóm chạy 20 lần với hạt giống 0–19; E7 dùng 20 mạng sinh; baseline multinet chạy 5 lần.

## Cách chạy lại

Cần Python 3.12 (gói `uunet` cho baseline multinet chỉ có bản cho Python 3.8–3.12). Chạy các lệnh từ thư mục gốc của kho.

```
pip install -r requirements.txt
pip install uunet
```

Linux / macOS:

```
PYTHONHASHSEED=0 python src/run.py            # E1–E5 -> results/results.json (khoảng 1 phút)
python src/make_figures.py                    # hình E2–E5 -> figs/
PYTHONHASHSEED=0 python src/exp_v7.py all     # E6–E9 -> results/v7_*.json (khoảng 8–12 phút)
PYTHONHASHSEED=0 python src/chay_bo_sung.py   # chọn λ + 7 baseline multinet (dưới 1 phút)
python src/kiem_thu_decoupling.py             # kiểm thử
```

Windows (PowerShell): đặt biến môi trường một lần cho cửa sổ đang mở, rồi chạy các lệnh như trên nhưng bỏ phần `PYTHONHASHSEED=0` ở đầu:

```
$env:PYTHONHASHSEED = "0"
py -3.12 src/run.py
py -3.12 src/make_figures.py
py -3.12 src/exp_v7.py all
py -3.12 src/chay_bo_sung.py
py -3.12 src/kiem_thu_decoupling.py
```

Môi trường của lần chạy trong `results/`: Windows 11, Python 3.12.10, NetworkX 3.7, NumPy 2.5.5, SciPy 1.18.1. Với hạt giống cố định và `PYTHONHASHSEED=0`, kết quả E1–E8 chạy lại trùng với các tệp trong `results/`; thời gian chạy (E9) phụ thuộc máy.

**Lưu ý về baseline multinet.** Gói `uunet` không nhận hạt giống ngẫu nhiên nên số của 7 baseline dao động nhẹ giữa các lần chạy. Nếu cài `uunet` báo lỗi cmake, đặt biến `CMAKE_POLICY_VERSION_MINIMUM=3.5` rồi cài lại. Nếu không cài được `uunet`, `chay_bo_sung.py` vẫn chạy phần chọn λ và báo bỏ qua phần multinet.

## Kết quả chính (V7)

- **E6, dữ liệu thật**: CE-OR-B gần C-SG-OR hơn CE-OR gốc. Độ đồng thuận với C-SG-OR tăng từ 0,951 lên 0,997 (Lazega) và từ 0,893 lên 0,972 (AUCS). NMI văn phòng trên Lazega: CE-OR-B 0,583 (bằng C-SG-OR), CE-OR (w_a) 0,530. Cần cả cạnh cầu lẫn khuyên: trên Lazega, thêm cạnh cầu mà thiếu khuyên làm kết quả xấu đi.
- **E6, CE-OR và CE-AND**: CE-OR dạng w_a ổn định hơn dạng w_f (S = 0,985 so với 0,735). CE-AND chỉ đồng thuận 0,674 với C-SG-AND trên Lazega vì giả định tự bảo toàn không thỏa.
- **E6, baseline multinet**: trên Lazega, glouvain (0,583), flat_nw (0,583), flat_ec (0,581) cho NMI văn phòng ngang nhóm phương pháp mạnh (0,58–0,59). Infomap gộp cả 71 nút thành một cộng đồng (NMI 0); MDLP dao động rất mạnh (0,213 ± 0,294).
- **E7, mạng tổng hợp**: đến khoảng 48,8% cạnh cầu, ba phương pháp cho NMI từ 0,998 trở lên, đúng với Lemma 3.2. Ở 68,8% cạnh cầu, CE-OR còn 0,665 trong khi CE-OR-B giữ 0,972; CE-OR-B hơn CE-OR có ý nghĩa từ 58,4% cạnh cầu (Wilcoxon ghép cặp, hiệu chỉnh Holm), nhưng ở 72,8% thấp hơn C-SG-OR (0,881 so với 0,926; p = 0,037).
- **E8, nhiễu**: khi nhiễu nhẹ (p = 0,3) trên Lazega, CE-OR-B giữ phân hoạch gốc tốt nhất (0,963). Khi một lớp bị thay hoàn toàn (p = 1), CE-OR bền nhất trên cả hai mạng (0,888 Lazega, 0,872 AUCS), CE-OR-B thứ hai, C-SG-OR thấp nhất.
- **E9, thời gian**: ở n = 4000, C-SG-OR 0,67 s, CE-OR 2,15 s, CE-OR-B 5,28 s (khoảng 7,9 lần C-SG-OR, vì phải thử 5 giá trị β), modularity đa lớp 2,80 s.
- **WL-Merge (E1–E5)**: gộp lớp cho omega cao hơn lớp riêng tốt nhất ở nhãn văn phòng Lazega (0,47 so với 0,43). Khi dữ liệu sạch, WL-Merge không tốt hơn gộp đều, C-SG-OR và modularity đa lớp. Trọng số của lớp bị nhiễu giảm đúng thiết kế; trên Lazega khi lớp đồng nghiệp bị thay hoàn toàn, WL-Merge cho NMI 0,59 so với 0,41 của C-SG-OR.
- **Hạn chế**: chỉ có hai bộ dữ liệu nhỏ; AUCS chưa có nhãn; CV-AND và cơ chế trụ cột (pillar) của bài gốc chưa được cài đặt; baseline multinet không cố định được hạt giống.

## Dữ liệu và giấy phép

Hai bộ dữ liệu lấy nguyên bản từ kho CoMuNeLab, theo giấy phép ODbL 1.0 (xem `DATA_LICENSE.md`). Các tệp từng lớp trong `data/AUCS/` và `data/Lazega/` là bản tách ra từ dữ liệu gốc. Khi dùng lại dữ liệu, cần trích dẫn theo hướng dẫn trong kho gốc.

## Tài liệu tham khảo

A. Santra, F. A. Irany, K. Madduri, S. Chakravarthy, and S. Bhowmick, "Efficient community detection in multilayer networks using Boolean compositions," *Front. Big Data*, vol. 6, Art. no. 1144793, 2023, doi: 10.3389/fdata.2023.1144793. Bản PDF trong `tai-lieu/` được đăng lại theo giấy phép Creative Commons Attribution (CC BY) của tạp chí.
