<div align="center">

# 🕸️ Phát hiện cộng đồng trên mạng xã hội đa lớp

### CE-OR-B: đưa cạnh cầu trở lại phương pháp tách lớp của Santra và cộng sự (2023)

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![NetworkX](https://img.shields.io/badge/NetworkX-3.7-2C7FB8)](https://networkx.org/)
[![SciPy](https://img.shields.io/badge/SciPy-1.18-8CAAE6?logo=scipy&logoColor=white)](https://scipy.org/)
[![Thí nghiệm](https://img.shields.io/badge/th%C3%AD%20nghi%E1%BB%87m-E1%E2%80%93E9-success)](#cac-thi-nghiem)
[![Dữ liệu](https://img.shields.io/badge/d%E1%BB%AF%20li%E1%BB%87u-ODbL%201.0-orange)](DATA_LICENSE.md)

Đề tài môn **Phân tích Mạng Xã hội (SNA)** · Cao học Công nghệ thông tin · **Nhóm 8** · Bản **V7** (12/2026)

[Tóm tắt](#tom-tat) · [Ý tưởng](#y-tuong) · [Kết quả](#ket-qua) · [Báo cáo và slide](#bao-cao) · [Chạy lại](#chay-lai) · [Cấu trúc kho](#cau-truc) · [Tài liệu tham khảo](#tham-khao)

</div>

---

<a id="tom-tat"></a>
## 📌 Tóm tắt

Một nhóm người thường có **nhiều loại quan hệ cùng lúc** (bạn bè, đồng nghiệp, xin lời khuyên…). Mỗi loại quan hệ là một **lớp**, và cả nhóm tạo thành một **mạng đa lớp**. Kho này cài đặt lại phương pháp **tách lớp (network decoupling)** của Santra và cộng sự [1], rồi đề xuất cải tiến **CE-OR-B**.

> [!NOTE]
> - **Vấn đề:** CE-OR của bài gốc bỏ các **cạnh cầu** (cạnh không nằm trọn trong một cộng đồng của chính lớp chứa nó), nên khi cạnh cầu nhiều thì cộng đồng bị tách vụn.
> - **Cải tiến CE-OR-B:** đưa cạnh cầu trở lại đồ thị meta với hệ số β, kèm self-loop (cạnh tự nối) trên mỗi nút meta. β được chọn theo modularity, **không dùng nhãn**.
> - **Kết quả:** CE-OR-B gần C-SG-OR hơn CE-OR gốc trên cả hai mạng thật. Trên mạng tổng hợp, CE-OR-B hơn CE-OR có ý nghĩa thống kê khi cạnh cầu chiếm từ 58,4% trở lên, nhưng **không vượt** C-SG-OR.

<a id="y-tuong"></a>
## 💡 Ý tưởng chính

### CE-OR của bài gốc hoạt động thế nào?

CE-OR (Algorithm 6 trong [1]) gom mỗi cộng đồng chung thành một **nút meta**, rồi chỉ nối các nút meta bằng **cạnh nội**. Cạnh nội của lớp *i* là cạnh có hai đầu cùng một cộng đồng của **chính lớp *i***. Những cạnh không là cạnh nội ở lớp nào chứa nó gọi là **cạnh cầu**, và CE-OR bỏ chúng đi.

### CE-OR-B thay đổi gì?

```mermaid
flowchart LR
    A["Mạng đa lớp<br/>G1, G2, ..., Gk"] --> B["Louvain<br/>trên từng lớp"]
    B --> C["CE-AND<br/>cộng đồng chung"]
    C --> D["Đồ thị meta<br/>mỗi cộng đồng chung là một nút"]
    D -->|"CE-OR: chỉ cạnh nội"| E["Cộng đồng CE-OR"]
    D -->|"CE-OR-B: cạnh nội + β × cạnh cầu + self-loop"| F["Cộng đồng CE-OR-B"]
    style F fill:#d4edda,stroke:#28a745,stroke-width:2px
```

Trọng số cạnh meta giữa hai nút meta *A* và *B*, và trọng số self-loop của nút *A*:

```math
w(A,B) = |E_{AB}| + \beta \, |B_{AB}|, \qquad w(A,A) = |I_A|
```

- $E_{AB}$: các cạnh nội nối *A* với *B*; $B_{AB}$: các cạnh cầu nối *A* với *B*; $I_A$: các cạnh bên trong nút meta *A*.
- β ∈ {0; 0,25; 0,5; 0,75; 1}, chọn giá trị cho **modularity cao nhất trên mạng OR**.
- Khi β = 0 và tắt self-loop, CE-OR-B **trùng** CE-OR.

**WL-Merge** là phương pháp gộp các lớp có trọng số theo độ hữu ích, do nhóm thiết kế và giữ lại làm **đối chứng**.

<a id="ket-qua"></a>
## 📊 Kết quả nổi bật

Hai bộ dữ liệu thật: **Lazega Law Firm** (71 luật sư, 3 lớp: advice, friendship, co-work; có nhãn văn phòng và lĩnh vực) và **AUCS** (61 người, 5 lớp: lunch, facebook, coauthor, leisure, work; chưa có nhãn).

### E6: CE-OR-B gần C-SG-OR hơn CE-OR gốc

*Đồng thuận* là NMI giữa kết quả của một phương pháp và kết quả của C-SG-OR. Trung bình 20 lần chạy, seed (giá trị khởi tạo ngẫu nhiên) từ 0 đến 19.

| Phương pháp | Đồng thuận (Lazega) | Đồng thuận (AUCS) | NMI văn phòng (Lazega) |
|---|:---:|:---:|:---:|
| CE-OR (w_a) | 0,951 | 0,893 | 0,530 |
| **CE-OR-B** | **0,997** | **0,972** | **0,583** |
| C-SG-OR (mốc tham chiếu) | | | 0,583 |

**Cần cả cạnh cầu lẫn self-loop** (β cố định ở 0 hoặc 1):

| β | Self-loop | Đồng thuận (Lazega) | Đồng thuận (AUCS) | NMI văn phòng (Lazega) |
|:---:|:---:|:---:|:---:|:---:|
| 0 | tắt (= CE-OR) | 0,951 | 0,893 | 0,530 |
| 0 | bật | 0,984 | 0,892 | 0,567 |
| 1 | tắt | 0,821 | 0,970 | 0,351 |
| **1** | **bật** | **0,997** | **0,974** | **0,583** |

Trên AUCS, phần tăng đến từ cạnh cầu. Trên Lazega, thêm cạnh cầu mà thiếu self-loop lại làm kết quả xấu đi.

### E7: mạng tổng hợp có nhãn sinh, đo được độ đúng

Mạng khối ngẫu nhiên 2 lớp, 1000 nút, 10 cộng đồng; tăng dần xác suất cạnh ngoài để tăng tỉ lệ cạnh cầu. NMI với nhãn sinh, trung bình 20 mạng. Giá trị p: kiểm định Wilcoxon ghép cặp, hiệu chỉnh Holm cho 14 phép so sánh.

| Cạnh cầu | C-SG-OR | CE-OR | CE-OR-B | p (CE-OR-B so với CE-OR) | p (CE-OR-B so với C-SG-OR) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 16,0% | 1,000 | 1,000 | 1,000 | không có chênh lệch | không có chênh lệch |
| 32,5% | 1,000 | 1,000 | 1,000 | không có chênh lệch | không có chênh lệch |
| 48,8% | 0,998 | 0,999 | 1,000 | 0,228 | 1,000 |
| 58,4% | 0,994 | 0,996 | 0,999 | **0,016** | 0,543 |
| 64,3% | 0,986 | 0,967 | **0,995** | **< 0,001** | 1,000 |
| 68,8% | 0,959 | 0,665 | **0,972** | **< 0,001** | 1,000 |
| 72,8% | **0,926** | 0,149 | 0,881 | **< 0,001** | **0,037** |

Khi cạnh cầu còn ít, cả ba phương pháp gần như hoàn hảo, đúng với Lemma 3.2 của [1]. Khi cạnh cầu tăng, CE-OR giảm mạnh còn CE-OR-B giữ được, nhưng ở 72,8% C-SG-OR cao hơn CE-OR-B.

### E8: chịu nhiễu theo lớp

Thay lần lượt từng lớp bằng cạnh ngẫu nhiên với tỉ lệ p; 10 mẫu nhiễu × 5 seed. Số trong bảng là NMI với phân hoạch của chính phương pháp đó trên dữ liệu sạch (mô tả, chưa kiểm định).

| Phương pháp | Lazega p = 0,3 | Lazega p = 1 | AUCS p = 0,3 | AUCS p = 1 |
|---|:---:|:---:|:---:|:---:|
| C-SG-OR | 0,937 | 0,695 | 0,923 | 0,819 |
| CE-OR | 0,914 | **0,888** | **0,939** | **0,872** |
| CE-OR-B | **0,963** | 0,793 | 0,922 | 0,828 |

Nhiễu nhẹ trên Lazega thì CE-OR-B giữ tốt nhất; khi thay toàn bộ một lớp thì CE-OR bền nhất trên cả hai mạng.

### E9: thời gian chạy

Trung vị của 10 lần đo, tính bằng giây, gồm cả bước tìm cộng đồng trên từng lớp.

| Số nút | C-SG-OR | CE-OR | CE-OR-B | Modularity đa lớp |
|:---:|:---:|:---:|:---:|:---:|
| 500 | 0,06 | 0,20 | 0,48 | 0,33 |
| 1000 | 0,13 | 0,41 | 1,07 | 0,73 |
| 2000 | 0,26 | 0,88 | 2,30 | 1,47 |
| 4000 | 0,67 | 2,15 | 5,28 | 2,80 |

CE-OR-B chậm hơn C-SG-OR khoảng 7,9 lần ở 4000 nút, vì phải thử 5 giá trị β.

### So với các thuật toán có sẵn trong thư viện multinet

Trên Lazega, glouvain (0,583), flat_nw (0,583) và flat_ec (0,581) cho NMI văn phòng ngang nhóm phương pháp mạnh (0,58 đến 0,59). Infomap đa lớp gộp cả 71 nút thành một cộng đồng (NMI 0); MDLP dao động rất mạnh (0,213 ± 0,294).

<details>
<summary><b>🔍 Phương pháp đối chứng WL-Merge (E1–E5)</b></summary>

<br/>

- Gộp lớp cho omega cao hơn lớp riêng tốt nhất ở nhãn văn phòng Lazega (0,47 so với 0,43).
- Khi dữ liệu sạch, WL-Merge **không** tốt hơn gộp đều, C-SG-OR và modularity đa lớp.
- Trọng số của lớp bị nhiễu giảm đúng thiết kế. Trên Lazega, khi lớp đồng nghiệp bị thay hoàn toàn, WL-Merge cho NMI 0,59 so với 0,41 của C-SG-OR.

**E3: NMI với nhãn văn phòng khi một lớp của Lazega bị nhiễu**

![E3 trên Lazega](figs/e3_lazega.png)

**Trọng số WL-Merge của lớp bị nhiễu giảm dần theo tỉ lệ cạnh bị thay**

![Trọng số lớp bị nhiễu](figs/wnoisy.png)

</details>

<a id="bao-cao"></a>
## 📑 Báo cáo, slide và poster

| Tài liệu | Tệp |
|---|---|
| Báo cáo đề tài (PDF) | [`bao-cao/Bao_cao_SNA_V7_Nhom8.pdf`](bao-cao/Bao_cao_SNA_V7_Nhom8.pdf) |
| Báo cáo đề tài (Word) | [`bao-cao/Bao_cao_SNA_V7_Nhom8.docx`](bao-cao/Bao_cao_SNA_V7_Nhom8.docx) |
| Slide thuyết trình (PDF) | [`bao-cao/Slide_SNA_V7_Nhom8.pdf`](bao-cao/Slide_SNA_V7_Nhom8.pdf) |
| Poster A0 | [`bao-cao/Poster_SNA_V7_Nhom8.pdf`](bao-cao/Poster_SNA_V7_Nhom8.pdf) |

<a id="chay-lai"></a>
## 🚀 Chạy lại

Cần **Python 3.12** (gói `uunet` cho baseline multinet chỉ có bản cho Python 3.8 đến 3.12). Chạy các lệnh từ thư mục gốc của kho.

Các lệnh dưới đây chạy trên **Windows (PowerShell)**. Đặt biến môi trường `PYTHONHASHSEED` một lần cho cửa sổ đang mở, rồi chạy lần lượt:

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m pip install uunet          # tùy chọn, chỉ cần cho 7 baseline multinet

$env:PYTHONHASHSEED = "0"
py -3.12 src/run.py                    # E1–E5 -> results/results.json (khoảng 1 phút)
py -3.12 src/make_figures.py           # hình E2–E5 -> figs/
py -3.12 src/exp_v7.py all             # E6–E9 -> results/v7_*.json (lâu nhất)
py -3.12 src/chay_bo_sung.py           # chọn λ + 7 baseline multinet
py -3.12 src/kiem_thu_decoupling.py    # kiểm thử
```

Muốn chạy riêng một thí nghiệm của CE-OR-B, thay `all` bằng `e6`, `e7`, `e8` hoặc `e9`.

> [!TIP]
> Với seed cố định và `PYTHONHASHSEED=0`, kết quả E1–E8 chạy lại trùng với các tệp trong `results/`; thời gian chạy (E9) phụ thuộc máy. Môi trường của lần chạy trong `results/`: Windows 11, Python 3.12.10, NetworkX 3.7, NumPy 2.5.5, SciPy 1.18.1.

> [!WARNING]
> Gói `uunet` không nhận seed nên số của 7 baseline multinet dao động nhẹ giữa các lần chạy. Nếu cài `uunet` báo lỗi cmake, đặt biến `CMAKE_POLICY_VERSION_MINIMUM=3.5` rồi cài lại. Nếu không cài được `uunet`, `chay_bo_sung.py` vẫn chạy phần chọn λ và báo bỏ qua phần multinet.

<a id="cau-truc"></a>
## 🗂️ Cấu trúc kho

```text
.
├── src/
│   ├── decoupling.py            # CE-AND, CE-OR, CE-OR-B (tham số beta, loops)
│   ├── exp_group.py             # đọc dữ liệu, NMI, ARI, omega, C-SG-AND/OR,
│   │                            # modularity đa lớp, WL-Merge, baseline multinet
│   ├── run.py                   # thí nghiệm E1–E5
│   ├── make_figures.py          # vẽ hình E2–E5
│   ├── exp_v7.py                # thí nghiệm E6–E9
│   ├── chay_bo_sung.py          # chọn λ của WL-Merge và 7 baseline multinet
│   ├── kiem_thu_decoupling.py   # kiểm thử cho decoupling.py
│   └── convert_data.py          # tách dữ liệu CoMuNeLab thành từng lớp, tạo nhãn Lazega
├── data/
│   ├── AUCS/                    # 61 nút, 5 lớp
│   └── Lazega/                  # 71 nút, 3 lớp, nhãn văn phòng và lĩnh vực
├── results/                     # results.json (E1–E5), v7_e6…v7_e9.json, multinet.json,
│                                # v7_lambda_split.json
├── figs/                        # hình E2–E5 và trọng số lớp khi có nhiễu
├── bao-cao/                     # báo cáo (PDF, Word), slide, poster
├── tai-lieu/                    # bài báo gốc (PDF)
├── requirements.txt
└── DATA_LICENSE.md              # nguồn và giấy phép dữ liệu
```

<a id="cac-thi-nghiem"></a>
## 🧪 Các thí nghiệm

| | Nội dung | Lệnh | Kết quả |
|:---:|---|---|---|
| **E1** | Độ chính xác trên Lazega theo nhãn văn phòng và lĩnh vực (omega, NMI); AUCS chỉ có Q̄ và số cộng đồng | `run.py` | `results.json` |
| **E2** | Ảnh hưởng của λ (WL-Merge) | `run.py` | `results.json` |
| **E3** | Chịu nhiễu theo lớp: WL-Merge so với gộp đều và C-SG-OR | `run.py` | `results.json` |
| **E4** | Độ ổn định khi lấy mẫu lại 90% cạnh | `run.py` | `results.json` |
| **E5** | Phân tích trọng số lớp của WL-Merge | `run.py` | `results.json` |
| **E6** | So sánh C-SG-AND/OR, CE-AND, CE-OR (w_a, w_f), CE-OR-B, bốn cấu hình β × self-loop, modularity đa lớp; 7 baseline multinet | `exp_v7.py e6` | `v7_e6.json` |
| **E7** | Mạng tổng hợp, tỉ lệ cạnh cầu từ 16,0% đến 72,8%, 20 mạng mỗi mức | `exp_v7.py e7` | `v7_e7.json` |
| **E8** | Thay từng lớp bằng cạnh ngẫu nhiên (p = 0,3; 0,7; 1), 10 mẫu nhiễu × 5 seed | `exp_v7.py e8` | `v7_e8.json` |
| **E9** | Thời gian chạy theo số nút (500 đến 4000), 10 lần đo | `exp_v7.py e9` | `v7_e9.json` |

Mỗi cấu hình trên dữ liệu thật chạy 20 lần với seed 0–19; baseline multinet chạy 5 lần.

<details>
<summary><b>🧾 Nguồn gốc của mã</b></summary>

<br/>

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

</details>

<details>
<summary><b>🆕 Thay đổi của V7 so với bản trước</b></summary>

<br/>

- `decoupling.py`: cạnh nội xét trong **cùng một lớp** (`internal_union`). Bản trước ghép "có cạnh" của lớp này với "cùng cộng đồng" của lớp khác. Cạnh cầu là cạnh OR không là cạnh nội ở lớp nào chứa nó. Tham số `loops` bật/tắt self-loop độc lập với β (mặc định bật khi β > 0).
- `exp_group.py`: `bridge_fraction` dùng cùng định nghĩa. Chế độ `all` cũ không dùng cho E6–E9 nữa.
- `exp_v7.py`: E6 thêm bốn cấu hình β × self-loop; E7 mở rộng xác suất cạnh ngoài đến 0,03, kiểm định Wilcoxon ghép cặp với hiệu chỉnh Holm; E8 dùng 10 mẫu nhiễu × 5 seed cho mọi lớp; E9 đo 10 lần, báo cáo trung vị và khoảng tứ phân vị.
- `chay_bo_sung.py` (mới): một lệnh tạo lại `v7_lambda_split.json` và `multinet.json`.
- Toàn bộ E1–E9 và baseline multinet chạy lại trên cùng một máy Windows 11.

</details>

## ⚠️ Hạn chế

- Chỉ có hai bộ dữ liệu thật, đều nhỏ (61 và 71 nút); AUCS chưa có nhãn nên chưa đánh giá được độ chính xác.
- Thuật toán tìm cộng đồng bên trong là Louvain, trong khi bài gốc dùng Infomap, nên CE-AND và CE-OR của nhóm chưa được so với bài gốc trong cùng điều kiện.
- CV-AND và cơ chế trụ cột (pillar) của bài gốc chưa được cài đặt.
- CE-OR-B chưa vượt C-SG-OR, chậm hơn, và kém CE-OR khi một lớp bị nhiễu nặng.
- E8 mới mô tả, chưa kiểm định; E9 chỉ dùng một mạng cho mỗi kích thước; baseline multinet không cố định được seed.

## 📄 Dữ liệu và giấy phép

Hai bộ dữ liệu lấy nguyên bản từ kho CoMuNeLab, theo giấy phép **ODbL 1.0** (xem [`DATA_LICENSE.md`](DATA_LICENSE.md)):

- AUCS (CS-Aarhus): https://github.com/CoMuNeLab/CS-Aarhus
- Lazega Law Firm: https://github.com/CoMuNeLab/Lazega-Law-Firm

Các tệp từng lớp trong `data/AUCS/` và `data/Lazega/` là bản tách ra từ dữ liệu gốc bằng `src/convert_data.py`. Khi dùng lại dữ liệu, cần trích dẫn theo hướng dẫn trong kho gốc. Bản PDF trong `tai-lieu/` được đăng lại theo giấy phép Creative Commons Attribution (CC BY) của tạp chí.

<a id="tham-khao"></a>
## 📚 Tài liệu tham khảo

[1] A. Santra, F. A. Irany, K. Madduri, S. Chakravarthy, and S. Bhowmick, "Efficient community detection in multilayer networks using Boolean compositions," *Front. Big Data*, vol. 6, Art. no. 1144793, 2023, doi: [10.3389/fdata.2023.1144793](https://doi.org/10.3389/fdata.2023.1144793).

```bibtex
@article{santra2023efficient,
  author  = {Santra, Abhishek and Irany, Fariba Afrin and Madduri, Kamesh and
             Chakravarthy, Sharma and Bhowmick, Sanjukta},
  title   = {Efficient community detection in multilayer networks using Boolean compositions},
  journal = {Frontiers in Big Data},
  volume  = {6},
  pages   = {1144793},
  year    = {2023},
  doi     = {10.3389/fdata.2023.1144793}
}
```

## 👥 Nhóm thực hiện

| Thành viên |
|---|
| Nguyễn Thị Cúc |
| Phạm Thị Hồng Nhung |
| Hoàng Anh Trúc |

Giảng viên hướng dẫn: **TS. Phạm Nguyễn Huy Phương**

<div align="center">
<sub>Nhóm 8 · Phân tích Mạng Xã hội · 2026</sub>
</div>
