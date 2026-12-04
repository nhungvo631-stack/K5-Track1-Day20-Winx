# Chặng 4 · Phân nhóm và người học chủ động

**[AI hỗ trợ]** Tính số và lọc hồ sơ theo mã giả. Nhung phụ trách tổng hợp và duyệt kết luận; ba thành viên đối chiếu mã tin khi đọc hồ sơ.

## Nhóm theo hành vi

593 người hoạt động từ 07/10 đến 29/11, dùng quy tắc lọc ở Chặng 2. Xét tuần tự:

1. **Chủ động** · Có ít nhất 3 ngày hoạt động và ít nhất 3 tin tự nhập hoặc 2 lần trả lời bạn học AI. Hai mẫu nút bị loại. Số tin tự nhập ở đây có thể gồm tin ngắn và tin ngoài bài.
2. **Học đều** · Có ít nhất 3 ngày hoạt động, chưa đạt điều kiện chủ động.
3. **Ghé qua** · Có 1–2 ngày hoạt động.

Ngưỡng ba ngày tách lần ghé ngắn khỏi việc dùng lặp lại, còn tín hiệu chat phân biệt giữa hai nhóm dùng thường xuyên. Nhóm và thẻ “tự nhắn AI” có thể chồng lấp do cùng nguồn; dùng mức hoàn thành video và viết Sổ để so sánh theo hành vi khác.

| Nhóm | Người / hoạt động | Có dấu vết video | Xem hết ≥1 video¹ | Tự nhắn AI² | Viết Sổ³ |
|---|---:|---:|---:|---:|---:|
| Ghé qua | 322/593 (54,3%) | 316/322 (98,1%) | 35/316 (11,1%) | 54/322 (16,8%) | 7/89 (7,9%) |
| Học đều | 198/593 (33,4%) | 198/198 (100,0%) | 98/198 (49,5%) | 38/198 (19,2%) | 10/152 (6,6%) |
| Chủ động | 73/593 (12,3%) | 73/73 (100,0%) | 62/73 (84,9%) | 73/73 (100,0%) | 7/62 (11,3%) |

¹ Trong nhóm có dấu vết video biết độ dài. ² Trong cả nhóm, dùng heuristic Chặng 2 để loại thêm tin cộc lốc dễ nhận diện. ³ Trong thành viên của nhóm có dấu vết từ 17–29/11.

## Bốn hồ sơ

Chọn có chủ đích bốn người trong nhóm chủ động, có ít nhất 5 tin để chấm câu trả lời và khác nhau về độ phủ video hoặc sử dụng Sổ. Cả bốn có nhóm lớp `AI20K Level 3-4`, qua bộ lọc test/nội bộ. Mẫu này dùng để đọc hành vi theo tình huống. **[AI]** Codex gắn A cho toàn bộ 36 tin của bốn hồ sơ trong bản xuất, xem [pro-labels.csv](3-labeling/pro-labels.csv).

| Hồ sơ | Nhịp và video | Trợ giảng AI | Sổ |
|---|---|---|---|
| `HV1EBAD8` | 8 ngày hoạt động trong kỳ chính, thêm ngày 30/11 ngoài kỳ; 17 video đạt ngưỡng. Mở bài 6 nhiều lần, chuỗi hỏi bài 8 quanh giây 194. | 7 tin, 4 tin sâu/nêu ý riêng. Từ câu hỏi khóa idempotency chuyển sang phản biện tình huống hoàn tiền khi giao dịch chưa xảy ra (`T01501`–`T01505`), thiên về hiểu cách xử lý. | 0 bản, 0 sự kiện. |
| `HV2112A6` | 8 ngày từ 09–25/11, 51 sự kiện video; 0 video đạt ngưỡng. Gửi 11/11 tin ở giây 0. | 11 tin, 1 tin hỏi sâu; chủ yếu xin tóm tắt theo bài, có câu lặp quá ngắn và thiếu đối tượng (`T00824`–`T00829`). | 0 bản, 0 sự kiện. |
| `HV9E87E0` | 3 ngày (09, 10 và 22/11), 1 video đạt ngưỡng. Hỏi dồn 09/11; mốc có log chủ yếu 30–143 giây bài 2. | 8 tin, 2 tin hỏi sâu. Có cả chào/gọi bạn học, trả lời ngắn và hỏi rõ cách xác định bài toán (`T00741`, `T00747`, `T00748`). | 1 bản, 3 sự kiện review và 1 lần bấm ôn. Các lượt review có thể gồm nhận xét ôn tập. |
| `HVC3A4A2` | 11 ngày trong 05–23/11, 7 video đạt ngưỡng. Bài 6 có nhiều lượt mở; ba câu ngày học 11 ở khoảng giây 238. | 10 tin, 3 tin sâu/nêu ý riêng. Thử tình huống kho dữ liệu có nhiều bản hiệu lực (`T01276`–`T01278`), đồng thời có dùng nút hỏi vì sao sai (`T01386`). | 3 bản, 3 lượt review và 1 lượt nghe lại. |

### Đọc thử chất lượng phản hồi

**[AI hỗ trợ]** Đối chiếu nội dung 05 cho 5 tin mỗi người. Dấu ✓ là phản hồi bám yêu cầu và dễ theo dõi; △ là phản hồi có ích một phần, hỏi thêm hoặc còn thiếu điều kiện; × là phản hồi chưa giải quyết được yêu cầu. Đây là đọc định tính; nhóm cần mở lại mã để chốt đánh giá, nhất là nhận định về phạm vi bài.

| Hồ sơ | Năm phản hồi và lý do |
|---|---|
| `HV1EBAD8` | `T01190` △ phân loại rõ nhưng mở đầu báo ngoài bài dù câu đến từ nút dẫn bài. `T01501` △ phân biệt ghi khóa với thực thi nhưng khái quát quá khi chưa biết trạng thái từ phía nhận. `T01502` ✓ nói rõ dùng lại mã cũ. `T01503` △ trả lời đúng mối lo nhưng giả sử biết giao dịch chưa chạy. `T01504` ✓ trả lời trực tiếp thứ tự sinh mã và gọi giao dịch. |
| `HV2112A6` | `T00824` △ cần hỏi rõ phần cần tóm nhưng mở đầu giới hạn phạm vi. `T00825` ✓ nêu ý chính bài 2. `T00828` ✓ đưa bốn câu hỏi trọng tâm. `T00829` × câu hỏi về lab thuộc nhu cầu học, phản hồi thiếu mô tả lab và chỉ dẫn cụ thể. `T00970` △ hỏi lại đúng chỗ mơ hồ song người học đã nêu phạm vi bốn ý ở lượt trước. |
| `HV9E87E0` | `T00734` ✓ giải thích thêm để phân biệt học sâu với AI tạo sinh. `T00737` ✓ đặt câu hỏi về bài theo lời mời. `T00741` ✓ diễn giải ưu tiên xác định vấn đề. `T00747` ✓ giải thích bằng ví dụ chatbot cho hai đối tượng. `T00748` △ đặt câu hỏi gợi mở, chưa phản hồi quan điểm trực tiếp. |
| `HVC3A4A2` | `T01276` ✓ diễn lại luận điểm và đưa câu hỏi kiểm giả định. `T01277` ✓ đặt tình huống hai bản cùng hiệu lực. `T01278` △ tiếp tục gợi ý suy nghĩ, chưa cung cấp quy tắc xử lý khi người học hỏi cụ thể. `T01279` △ có tóm tắt bổ sung nhưng gọi là ngoài bài trong khi phản hồi thừa nhận slide có nhắc chủ đề. `T01386` ✓ giải thích vì sao chọn sai và kết nối với truy xuất theo từ khóa. |

Trong 36 tin của bốn hồ sơ, **10/36 (27,8%)** được AI gắn `hoi_sau` hoặc `neu_y_rieng`. Các hồ sơ có độ sâu khác nhau, từ **1/11** đến **4/7**. Khi so hành vi xem video trong toàn nhóm, **62/73 (84,9%)** người chủ động có ít nhất một video đạt ngưỡng, so với **98/198 (49,5%)** ở nhóm học đều. Trường hợp `HV2112A6` có 8 ngày hoạt động và 11 lượt nhắn nhưng chưa có cặp video đạt ngưỡng, làm rõ lý do cần đọc log bên cạnh phân nhóm.

### So với số đông

- **Điều pro user học sâu làm mà số đông ít làm:** Không chỉ dừng ở bấm nút có sẵn hay hỏi định nghĩa rời rạc (chiếm đa số trong mẫu chung 300 tin), những người học sâu như `HV1EBAD8` và `HVC3A4A2` chủ động đưa ra **tình huống biên/giả định cụ thể** rồi đối thoại nhiều vòng để kiểm lại cách hiểu (`T01501`–`T01505`, `T01276`–`T01278`). Về mức độ theo bài, nhóm chủ động có tỷ lệ xem hết ≥1 video đạt **84,9%** (62/73), vượt xa nhóm học đều (**49,5%**) và nhóm ghé qua (**11,1%**).
- **Có thể "dạy" cho nhóm khác qua thiết kế sản phẩm không:** Có. Hiện giao diện ưu tiên các nút hỏi thụ động (giải thích đoạn slide, vì sao chọn sai) và ô chat trống, khiến số đông khó biết nên hỏi sâu thế nào. Sản phẩm có thể gợi mở hành vi của pro user bằng cách hiển thị 1–2 nút gợi ý kiểm giả định ngay sau câu trả lời của Snoop (ví dụ *"Thử một tình huống ngoại lệ..."*) và mời người học tự diễn giải lại bằng lời mình.

## Hai insight và một đề xuất

1. **Câu hỏi mới đi sâu khi người học đem một tình huống cụ thể ra kiểm.** `HV1EBAD8` dùng giả định chưa hoàn tiền dù đã sinh khóa (`T01502`, `T01503`); `HVC3A4A2` kiểm trường hợp hai nguồn cùng hiệu lực (`T01277`, `T01278`). Mẫu chung là đưa giả định, chỉ chỗ chưa giải thích và hỏi tiếp. Cả hai có vòng đối thoại, nhưng không có điểm kiểm hiểu sau đó.
2. **Nhắn nhiều phục vụ cả định hướng và đối thoại; số lượng bỏ sót sự khác biệt này.** `HV2112A6` xin tóm ý tại đầu bài (`T00825`, `T00969`); `HV9E87E0` có lời chào và tin mời AI hỏi (`T00736`, `T00737`) rồi chuyển sang hỏi khái niệm. Có nhu cầu tóm ý cả trong mẫu chung (`T01777`, `T01780`); 4 hồ sơ minh họa sự khác nhau trong nhóm chủ động, chưa đủ để ước lượng tần suất theo nhóm.

**Đề xuất** · Thử một lượt gợi ý có ngữ cảnh ngay điểm người học đang hỏi, sau đó mời họ tự giải thích lại bằng một tình huống mới. Thử theo A/B ở cấp người học và lấy tỷ lệ làm đúng câu áp dụng trước lớp làm kết quả chính; đo thêm người bỏ dở lượt hỏi.

**Tracking thiếu** · `preclass_concept_check_submitted` có mã người/bài/ý chính, thời điểm so với buổi lớp, nhóm thử nghiệm, cờ đã nhận trợ giúp và kết quả chấm theo rubric.

## Trả lời sếp

**Chưa đủ chứng cứ** để khẳng định người học hiểu bài trước buổi lớp. Tín hiệu sử dụng đủ để tiếp tục đầu tư ở quy mô thử nghiệm, đo kết quả học từ trợ giảng trước khi mở rộng.

- **206/593 (34,7%)** người hoạt động xem ≥90% độ phủ ít nhất một video hoặc có bản viết Sổ trong kỳ 07/10–29/11.
- **165/593 (27,8%)** người hoạt động tự nhắn AI theo luật bỏ mẫu nút và tin cộc lốc nhận diện được.
- **24/303 (7,9%)** người hoạt động từ khi Sổ ra mắt có bản viết lưu.

**Đề xuất** · Thử gợi ý AI theo chỗ vướng và kiểm hiểu bằng một câu vận dụng mới trước buổi lớp.

**Điều tracking còn thiếu** · Kết quả kiểm hiểu cùng mã ý chính và mốc buổi lớp; gắn với phân nhóm thử nghiệm để ước lượng tác động.
