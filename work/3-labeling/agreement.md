# Độ khớp và đọc kết quả

**[AI]** Model gắn nhãn: Codex (GPT-6). Cửa sổ 07/10–29/11, sau khi loại `dev` và `labcoach-k3`. Sắp theo mã tin, bỏ 30 mã phiếu tay rồi lấy 300 không hoàn lại với `random.Random(20261203).sample(..., 300)`. Sáu lô 50. [labels.csv](labels.csv) gồm mã và hai nhãn. [model-phieu-30.csv](model-phieu-30.csv) gồm dự đoán V1 cho toàn bộ phiếu, V2 chỉ cho nửa cuối.

## Độ khớp

Tính toán chạy bởi `python -X utf8 work/3-labeling/cham_nhan.py` sau khi ba thành viên đã gắn tay độc lập 30 tin và chốt nhãn.

### Người ↔ người (trên 30 tin phiếu tay)
- Người 1 / Người 2: 24/30 (80,0%)
- Người 1 / Người 3: 25/30 (83,3%)
- Người 2 / Người 3: 29/30 (96,7%)

### Người ↔ model (Codex V1, toàn bộ 30 tin)
- V1 toàn bộ: 28/30 (93,3%)
- V1 nửa kiểm tra (15 tin sau): 15/15 (100,0%)
- V2 nửa kiểm tra (15 tin sau): 14/15 (93,3%)

### Bảng nhầm lẫn V1 (nhãn chốt ↓ / V1 →)
| Nhãn chốt ↓ \ V1 → | `coc_loc` | `ngoai_bai` | `bam_nut` | `dap_ngan` | `tu_hoi` | `hoi_sau` | `neu_y_rieng` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `coc_loc` | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| `ngoai_bai` | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| `bam_nut` | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| `dap_ngan` | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| `tu_hoi` | 0 | 0 | 0 | 0 | 10 | 2 | 0 |
| `hoi_sau` | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| `neu_y_rieng` | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

### 3 tin model gắn sai so với nhãn chốt
Trên phiếu 30 tin, V1 gắn sai 2 tin (`T00288`, `T00399`) và trên nửa kiểm tra (15 tin sau) V2 gắn sai 1 tin (`T00350`):

| Mã | Phiên bản | Nhãn chốt | Model gắn | Lý do lệch |
|---|---|---|---|---|
| `T00288` | V1 | `tu_hoi` | `hoi_sau` | Tin lặp gần nguyên câu hỏi về nội dung bài. Model bị đánh lừa bởi từ nối "thế" ở đầu câu, trong khi theo luật 3 hỏi lại gần y câu cũ vẫn là `tu_hoi`. |
| `T00399` | V1 | `tu_hoi` | `hoi_sau` | Tin hỏi sang ý mới về pipeline tuần tự (dù cùng chủ đề prompt); model dựa vào chữ "thế" và cùng video nên gắn nhầm `hoi_sau`. |
| `T00350` | V2 | `hoi_sau` | `coc_loc` | Câu ngắn hỏi tiếp hướng xử lý ngay sau tin trước của cùng người học. Luật siết ở V2 yêu cầu thấy đối tượng tường minh khiến model hạ nhầm câu ngắn phụ thuộc ngữ cảnh xuống `coc_loc`. |

Ngoài phiếu 30 tin, khi rà soát mẫu 300 tin cũng phát hiện 3 tin theo mẫu nút (`T00949`, `T01819`, `T01603`) bị model gắn nhầm theo nội dung thành `tu_hoi`/`hoi_sau` thay vì ưu tiên nguồn `bam_nut`.

### Lưu ý độ ổn định giữa prompt (V1 vs V2)
Trên 15 mã ở nửa kiểm tra, V1 và V2 cùng dự đoán nhãn A cho **14/15** tin. Hai phiên bản đổi nhãn ở một mã: `T00350` (V1=`hoi_sau`, V2=`coc_loc`; nhãn chốt=`hoi_sau`). Con số này đo mức nhất quán giữa hai lượt dự đoán; độ đúng vẫn so với nhãn chốt ở trên.

## Phân bố mẫu 300

### Nhãn A

**[AI hỗ trợ]** Soát lại mẫu 300 với hai mẫu câu do app tự điền. Sửa `T00949` và `T01819` từ `tu_hoi` thành `bam_nut`, và `T01603` từ `hoi_sau` thành `bam_nut`. Nội dung có thể là câu hỏi sâu, nhưng quy tắc A ưu tiên nguồn sinh tin. Đối chiếu này áp dụng cho mẫu 300; dự đoán trên phiếu 30 dùng đánh giá prompt được giữ theo từng lượt chạy.

| Nhãn | Số tin | Tỷ lệ |
|---|---:|---:|
| `coc_loc` | 17/300 | 5,7% |
| `ngoai_bai` | 9/300 | 3,0% |
| `bam_nut` | 95/300 | 31,7% |
| `dap_ngan` | 22/300 | 7,3% |
| `tu_hoi` | 95/300 | 31,7% |
| `hoi_sau` | 42/300 | 14,0% |
| `neu_y_rieng` | 20/300 | 6,7% |

### Nhãn B

| Nhãn | Số tin | Tỷ lệ |
|---|---:|---:|
| `hieu_khai_niem` | 137/300 | 45,7% |
| `van_dung` | 68/300 | 22,7% |
| `luyen_tap` | 36/300 | 12,0% |
| `tim_noi_dung` | 28/300 | 9,3% |
| `ho_tro_app` | 9/300 | 3,0% |
| `khac` | 22/300 | 7,3% |

H3 có tín hiệu ủng hộ trên mẫu: **205/300 (68,3%)** tin thuộc hiểu khái niệm hoặc vận dụng theo nhãn B của model. Độ khớp trên phiếu 30 tin (V1: 28/30 = 93,3%; V2 nửa kiểm tra: 14/15 = 93,3%) cho thấy nhãn A đủ tin cậy để đọc phân bố tổng thể, song vẫn cần lưu ý ranh giới `tu_hoi`/`hoi_sau` và câu ngắn phụ thuộc ngữ cảnh. Bộ A cho thấy **95/300** tin theo mẫu nút và **17/300** cộc lốc. Dashboard toàn kỳ dùng bộ quy tắc văn bản có thể lặp lại để loại hai mẫu nút và tin cộc lốc dễ nhận diện; mẫu nhãn A dùng để kiểm độ sâu và nhận ra các trường hợp quy tắc văn bản bỏ sót.
