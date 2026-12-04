# Chặng 2 · Đo lường và dashboard

**[AI hỗ trợ]** Tính số, đối chiếu phương án và dựng dashboard. Nhung phụ trách duyệt định nghĩa; nhóm đã thống nhất các lựa chọn đo lường dưới đây.

## Bộ metric

Giờ Việt Nam. Cửa sổ chung 07/10–29/11/2026 gồm các ngày trọn vẹn có log app, video, chat và bạn học AI. Dữ liệu ngày 30/11 kết thúc giữa ngày, được loại khỏi so sánh. Sổ dùng cửa sổ 17–29/11. Dấu vết hoạt động là ít nhất một dòng trong 02, 04, 05, 06, 07 hoặc 08, dùng `tao_luc_vn` cho 07. Tín hiệu 06 là lời AI hiện ra trong bài nên có thể hiện cùng lúc với video đang mở.

| Metric | Định nghĩa và nguồn | Loại | Liên hệ giá trị |
|---|---|---|---|
| 1. North Star · Học có dấu vết giá trị | **206/593 (34,7%)** người hoạt động xem ≥90% độ phủ ít nhất một video (03+04) hoặc có bản viết lưu trong Sổ (07). Đếm hợp để tránh trùng. | Proxy outcome | Thấy người học đã theo một bài hoặc tự lưu diễn giải. |
| 2. Activation | **161/538 (29,9%)** người có dấu vết giá trị lần đầu trong 7 ngày kể từ ngày hoạt động đầu tiên quan sát được. Lọc người có đủ ngày 0–6; tính lại hợp đoạn riêng trong cửa sổ đó. | Proxy outcome | Đo thời gian đến giá trị từ lúc thực sự vào app, giảm sai lệch do tạo tài khoản hàng loạt. |
| 3. Retention tuần 2 | **169/518 (32,6%)** người đủ theo dõi trở lại trong ngày 7–13; chi tiết bên dưới. | Output | Đo việc quay lại theo đợt học. |
| 4. Độ sâu video | **2.005/4.875 (41,1%)** cặp người × video có độ dài đạt ≥90% độ phủ 03+04. | Proxy outcome | Đếm giây khác nhau đã phát. |
| 5. Engagement · Ngày hoạt động | **393/593 (66,3%)** người có dấu vết trên ≥2 ngày khác nhau; các nguồn như retention. | Output | Tần suất theo ngày, tránh nhiều thao tác cùng phiên. |
| 6. Chỉ báo sớm · Tự nhắn AI | **165/593 (27,8%)** người có ít nhất một tin đủ điều kiện trong 05. Lọc hai mẫu câu nút và lời chào/xác nhận cộc lốc nhận diện được bằng luật văn bản. | Output | Tín hiệu tự mở đối thoại. Nội dung chuyên môn và mức chủ động được kiểm qua mẫu nhãn A. |
| 7. Viết Sổ | **24/303 (7,9%)** người hoạt động sau ra mắt có bản viết không rỗng trong 07. | Proxy outcome | Có đầu ra tự diễn giải; cần chấm bản viết để biết hiểu đúng. |
| 8. Canh chừng · Tin theo mẫu nút hoặc cộc lốc | **555/1.615 (34,4%)** tin không đạt luật tự nhắn, gồm 511 tin theo mẫu nút và 44 tin trống/cộc lốc theo heuristic (05). | Output | Nếu lượng chat tăng, kiểm xem tăng từ hành động dễ bấm hay người học tự nêu vấn đề. |

### Retention đủ sáu thành phần

1. **Ai** · Tài khoản đủ điều kiện có dấu vết trong 07/10–29/11, loại `dev` và `labcoach-k3`.
2. **Mốc bắt đầu** · Ngày quan sát hoạt động đầu tiên trong cửa sổ chung; có thể là người đã dùng trước 07/10.
3. **Hành vi quay lại** · Có ít nhất một ngày quan sát được hoạt động trong 02/04/05/06/07/08.
4. **Nhịp** · Tuần tương đối kể từ mốc từng người, theo đợt học.
5. **Kỳ** · Tuần 2, ngày 7 đến hết ngày 13 kể từ ngày 0.
6. **Mẫu số** · 518 người đủ quan sát hết ngày 13 đến 29/11. Có 169 người quay lại.

### Ba giả thuyết

| Giả thuyết | Kiểm bằng dữ liệu |
|---|---|
| H1. Người tự nhắn AI có tỷ lệ xem hết ≥1 video cao hơn vì họ có thêm cách gỡ vướng. | Trong người có video biết độ dài, **103/165 (62,4%)** so với **92/422 (21,8%)**. Có liên hệ mô tả. Người tích cực có thể vừa xem nhiều vừa hỏi nhiều. |
| H2. Ma sát chính của Sổ nằm sau khi mở. | **111/303** người hoạt động mở, **24/111 (21,6%)** người mở có bản viết lưu. Đo được vị trí rơi trong phễu, cần dữ liệu để giải thích nguyên nhân. |
| H3. Người học tìm đến trợ giảng để hiểu hoặc vận dụng nội dung. | Kiểm bằng phân bố bộ nhãn B ở [Chặng 3](3-labeling/agreement.md). |

## Lọc và năm ngã rẽ

| Ngã rẽ | Phương án chọn và số | Phương án đối chiếu và số | Lý do đề xuất |
|---|---|---|---|
| N1 · Tài khoản | Loại 5 `dev`, 21 `labcoach-k3` theo `nhom_lop`. Còn 2.089 tài khoản, 593 hoạt động, 206 người gửi 1.615 tin, 2.005/4.875 cặp xem hết. | Giữ tất cả: 2.115 tài khoản, 596 hoạt động, 208 người gửi 1.688 tin, 2.012/4.954 cặp xem hết. Loại thêm 53 tài khoản thiếu nhóm: 586 hoạt động, 203 người gửi 1.595 tin, 2.004/4.855 cặp xem hết. | Dev tạo 1.278 log video và 73 tin trong cửa sổ chung, chỉ 3 tài khoản có dấu vết. Nhóm coach không có log trong kỳ. Dữ liệu thiếu cờ phân biệt test/UAT với nội bộ, nên loại theo nhóm vai trò quan sát được; giữ nhóm chưa ghi tên vì thiếu căn cứ loại. |
| N2 · Ai hoạt động | Dấu vết từ bất kỳ nguồn hành vi nào trong cửa sổ chung: **593**. | Chỉ nguồn 02 cùng kỳ: **593**. Dùng mọi nguồn và phần lịch sử 16/09–29/11: **681**. Riêng 17–29/11 có **303**. | Người chỉ chat vẫn được tính theo luật. Trong cửa sổ này, không có người chat mà vắng file 02. So sánh xuyên tính năng cần kỳ ghi tương thích. |
| N3 · Xem hết | Đơn vị người × video, gộp đoạn trùng rồi lấy ≥90%: **2.005/4.875 (41,1%)**. | Dùng `video_ended` trên cùng cặp: **1.956/4.875 (40,1%)**. Chênh 149 cặp chỉ đạt độ phủ và 100 cặp chỉ có tín hiệu cuối. | Phát tới giây cuối có thể do tua. Có 9.471 sự kiện mở trên 4.906 cặp có dấu vết; một cặp có thể mở nhiều lần hoặc tiếp tục phiên trước. Loại 31 cặp thiếu độ dài khỏi mẫu số độ phủ. |
| N4 · Dùng Sổ | Có bản viết trong 07: **24/303 (7,9%)** người hoạt động 17–29/11. | Có mở Sổ theo 08: **111/303 (36,6%)**. Chia người viết cho toàn bộ tài khoản đủ điều kiện: **24/2.089 (1,1%)**. | Ghi nhận người đã thử diễn giải và giữ mẫu số trong thời gian tính năng tồn tại. |
| N5 · Quay lại | Có ngày hoạt động trong ngày 7–13: **169/518 (32,6%)**. | Chỉ nhận `session_started` trong ngày 7–13: **100/518 (19,3%)**. Toàn kỳ: ≥2 phiên mở **321/593**, ≥2 ngày hoạt động **393/593**. | Tách hai ngày học với nhiều lần mở cùng ngày. Một tab mở cả tuần có thể chỉ sinh một lần mở phiên; phải có dấu vết trong tuần 2. |

Sau lọc, **1.406/2.089 (67,3%)** tài khoản không có dấu vết trong bản xuất đầy đủ. Nhóm 2A có 0/148 và 2B có 1/148 tài khoản có log; đây là độ phủ quan sát, cần lịch lớp để giải thích. Trong 53 tài khoản thiếu tên nhóm, 9 có dấu vết toàn bản xuất, 7 hoạt động trong cửa sổ chuẩn.

### Kiểm tay 10 cặp video

**Kết quả kiểm tay: 10/10 cặp khớp.** Nhóm trích ngẫu nhiên 10 cặp người × video (Python seed 20, AI hỗ trợ xuất log raw của từng cặp), sau đó chia nhau tự đọc dấu vết trong `04_video_events.csv` (Nhung 4 cặp, Hồng 3 cặp, Hưng 3 cặp), ghép các đoạn phát và tự kết luận xem hết hay chưa để đối chiếu với luật ≥90%. Năm cặp đạt ngưỡng xem hết và năm cặp dưới ngưỡng. Phép kiểm đối chiếu bằng script chia video tại mọi đầu mút đoạn phát rồi cộng các khoảng được phủ cũng cho cùng số giây và kết luận ở cả 10 cặp (`python -X utf8 work/tinh_so_lieu.py`, trường `audit_agreement`).

| # | Người | Video | Số dòng 04 | Hợp đoạn phát, giây | Độ dài, giây | Theo luật ≥90% | Tín hiệu cuối | Nhóm kiểm tay |
|---|---|---|---:|---|---:|---|---|---|
| 1 | `HV372AC3` | `d11-r1-v01` | 15 | [0; 13,2] | 245 | Không | Không | Không |
| 2 | `HV61FDC6` | `d05-r2-v01` | 2 | ∅ | 288,9 | Không | Không | Không |
| 3 | `HV2CCF09` | `d03-r2-v03` | 7 | [0; 158,8] | 158,8 | Có | Có | Có |
| 4 | `HV790A24` | `d02-r2-v01` | 12 | [0; 103,3] | 352,7 | Không | Không | Không |
| 5 | `HVFA5331` | `d13-r1-v01` | 2 | ∅ | 292 | Không | Không | Không |
| 6 | `HV40DBB4` | `d08-r1-v03` | 15 | [0; 220,3] | 220,3 | Có | Có | Có |
| 7 | `HV0C9965` | `d01-r1-v01` | 98 | [0; 343,8] | 343,8 | Có | Có | Có |
| 8 | `HVA9758D` | `d02-r2-v06` | 4 | [0; 192] | 192 | Có | Có | Có |
| 9 | `HVA2D2E8` | `d27-r1-v01` | 7 | [0; 543,7] | 543,7 | Có | Có | Có |
| 10 | `HV233925` | `d05-r2-v01` | 1 | ∅ | 288,9 | Không | Không | Không |

∅ là không ghi được đoạn phát. Ví dụ dòng 1 có hai khoảng 0–5,1 và 5,1–13,2 nối liền, tổng 13,2 giây. Dòng 6 có đoạn 0–4,4 nằm trọn trong 0–70,5 nên chỉ tính một lần. Dòng 7 có nhiều đoạn chồng lấp, các đầu mút nối từ 0 tới 343,8 giây.

Ca biên `HV492A32 × d04-v01-four-part-prompt` tua từ 380,5 đến 462,4 giây rồi ghi tín hiệu cuối, với độ phủ 0,89%. Cặp `HV07B86D × d03-r2-v03` cho 780,42% nếu cộng cả đoạn lặp và 100% khi lấy hợp.

### Đối chiếu với AI

**[AI]** Câu trả lời nguyên văn của Codex cho hai câu hỏi rộng của đề, dùng tỷ lệ ở cấp người và tính mọi tin nhắn trong cùng tập dữ liệu phân tích:

> Trong 587 người có dấu vết video biết độ dài, 210 người (35,8%) có sự kiện chạy tới cuối ít nhất một video. Nếu tính mọi tin gửi trong log chat, 206/593 người hoạt động (34,7%) dùng trợ giảng AI.

Định nghĩa đọc từ hai câu hỏi có thể chọn đơn vị là người. Giữ mẫu số 587 người và thay tín hiệu cuối bằng độ phủ ≥90%, tỷ lệ giảm từ **210/587 (35,8%)** xuống **195/587 (33,2%)**. Khi đổi đơn vị sang cặp người × video, kết quả dùng trên dashboard là **2.005/4.875 (41,1%)**. Với AI, **34,7%** phản ánh gửi bất kỳ tin nào, còn **27,8%** phản ánh tự nhắn theo quy tắc văn bản. Ưu tiên lần lượt tỷ lệ theo cặp để đo mức theo hết trên mọi video đã chạm và lọc mẫu nút/cộc lốc để gần hơn với chủ động. Hai câu hỏi rộng cần nói rõ mẫu số, đơn vị và luật trước khi so.

## Dashboard và ba insight

[Dashboard PNG](dashboard/dashboard.png) · [Excel tổng hợp](dashboard/dashboard.xlsx). Định nghĩa sáu thẻ theo các dòng 1, 2, 3, 4, 6 và 7 trong bảng metric. Thẻ đầu so hai tuần đầy đủ 16–22/11 và 23–29/11; thẻ activation cho biết số đủ quan sát trên 593 người; các thẻ khác ghi định nghĩa đối chiếu ngay bên dưới số chính.

1. **Video mất nhiều lượt ngay từ độ phủ thấp.** Chỉ **2.593/4.875 (53,2%)** cặp có độ phủ từ 10%; từ 10% lên 90% còn **2.005/2.593 (77,3%)**. Ví dụ 04: `HV372AC3 × d11-r1-v01` đạt 13,2/245 giây. Xem tiếp phiên trước cửa sổ và bỏ sớm đều có thể tạo độ phủ thấp. Đường độ phủ và đường vị trí đã phát trên dashboard đo hai tín hiệu khác nhau. Tua có thể đưa người học đến vị trí xa; chuỗi playback theo thời gian mới giúp xác định mốc bỏ từng lần xem.
2. **Khối lượng hỏi AI tập trung theo đợt bài.** Ngày 11/11 có **148/1.060 (14,0%)** tin tự nhắn trong toàn kỳ. Cụm ngày học 1, phút 0 đến dưới 2 có 120 tin có vị trí, gồm ví dụ T01017 và T01032. Cụm là proxy của nơi cần trợ giúp; nên chuẩn hóa theo số lượt xem trước khi kết luận bài nào khó.
3. **Sổ có nhu cầu thử và ít người đi đến bản viết (kiểm chứng H2: đúng vị trí rơi trong phễu).** Trong 111 người mở, 24 người có bản viết (21,6%), và 12/24 có sự kiện review chế độ viết lần thứ hai trở lên. Ngày 27/11 ghi 45 người mở và 9 người có bản viết được tạo; các số tổng theo ngày chưa phải tỷ lệ chuyển đổi cùng người. Có thể đối chiếu ca theo mã HV6B8552, ý d01-p1-ai-ml-llm, ngày 27/11 ở file 07–08. Cần phỏng vấn hoặc thêm tracking thao tác trong khung soạn để biết vì sao người mở bỏ dở trước khi lưu.
