# Độ khớp và đọc kết quả

**[AI]** Model gắn nhãn: Codex (GPT-6). Cửa sổ 07/10–29/11, sau khi loại `dev` và `labcoach-k3`. Sắp theo mã tin, bỏ 30 mã phiếu tay rồi lấy 300 không hoàn lại với `random.Random(20261203).sample(..., 300)`. Sáu lô 50. [labels.csv](labels.csv) gồm mã và hai nhãn. [model-phieu-30.csv](model-phieu-30.csv) gồm dự đoán V1 cho toàn bộ phiếu, V2 chỉ cho nửa cuối.

## Độ khớp

Cột `nhan_AI_tham_chieu` trong [hand-labels.csv](hand-labels.csv) chứa đủ 30 nhãn do Codex rà. Các cột của ba thành viên và nhãn chốt dùng để ghi kết quả gắn độc lập theo đề. Độ khớp người–người, người–model và bảng nhầm lẫn sẽ tính khi có đủ 30 nhãn chốt. Chạy `python -X utf8 work/3-labeling/cham_nhan.py` sau khi điền file [hand-labels.csv](hand-labels.csv). Công cụ in độ khớp theo từng cặp thành viên, V1 trên 30, V1/V2 trên cùng 15 tin kiểm tra, ma trận V1 và các mã lệch. Mẫu 15 tin đầu dùng thảo luận quy tắc; mẫu 15 tin sau dùng so V1 với V2.

**[AI] Kiểm độ ổn định giữa prompt.** Trên 15 mã ở nửa kiểm tra, V1 và V2 cùng dự đoán nhãn A cho **14/15** tin. Hai phiên bản đổi nhãn ở một mã. Con số này đo mức nhất quán giữa hai lượt dự đoán; độ đúng vẫn cần so với nhãn chốt.

### [AI] Đối chiếu thử với nhãn do Codex rà lại

Codex đọc phiếu 30 tin với ngữ cảnh kèm theo và áp dụng lại quy tắc A. Lượt rà này diễn ra sau khi đã có dự đoán và dùng cùng công cụ, nên kết quả có thể bị ảnh hưởng bởi dự đoán ban đầu. Nhóm nên hoàn thành nhãn độc lập trước khi xem bảng dưới.

| So sánh với nhãn AI rà lại | Số khớp |
|---|---:|
| V1, cả phiếu | 27/30 |
| V1, nửa kiểm tra | 14/15 |
| V2, cùng nửa kiểm tra | 15/15 |

Bảng nhầm lẫn thử của V1 trên 30 tin

| Nhãn AI rà lại ↓ / V1 → | `coc_loc` | `ngoai_bai` | `bam_nut` | `dap_ngan` | `tu_hoi` | `hoi_sau` | `neu_y_rieng` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `coc_loc` | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| `ngoai_bai` | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| `bam_nut` | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| `dap_ngan` | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| `tu_hoi` | 0 | 0 | 0 | 0 | 10 | 2 | 0 |
| `hoi_sau` | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| `neu_y_rieng` | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

| Mã | V1 | AI rà lại | Lý do lệch |
|---|---|---|---|
| `T00288` | `hoi_sau` | `tu_hoi` | Tin lặp gần nguyên câu hỏi về nội dung bài. Từ nối chưa tạo thêm một nhánh hỏi. |
| `T00399` | `hoi_sau` | `tu_hoi` | Tin chuyển từ thành phần prompt sang cách chạy pipeline. |
| `T00350` | `hoi_sau` | `coc_loc` | Câu rút gọn chưa xác định được yêu cầu học nào từ ngữ cảnh phiếu. V2 cũng chọn `coc_loc`. |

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

H3 có tín hiệu ủng hộ trên mẫu: **205/300** tin thuộc hiểu khái niệm hoặc vận dụng theo nhãn B của model. Mẫu còn chờ đánh giá sai số nhãn. Bộ A cho thấy **95/300** tin theo mẫu nút và **17/300** cộc lốc. Dashboard toàn kỳ dùng bộ quy tắc văn bản có thể lặp lại để loại hai mẫu nút và tin cộc lốc dễ nhận diện; mẫu nhãn A dùng để kiểm độ sâu và nhận ra các trường hợp quy tắc văn bản bỏ sót.
