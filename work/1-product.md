# Chặng 1 · Hiểu Preclass

## Dùng thử và bản đồ dấu vết

### Dùng thử Snoop

Trong bài 01, **AI là gì, vì sao giờ mới bùng nổ**, Nhung gửi yêu cầu **“TÓM TẮT NỘI DUNG”**. Snoop tóm tắt năm phần của buổi học, từ lịch sử AI, cách LLM sinh văn bản và cách huấn luyện mô hình đến agent, chọn model, tính chi phí và gọi API. Phản hồi kèm mốc để mở lại đoạn giảng, chẳng hạn Phần 1 ở 00:40 và 00:59.

**[AI hỗ trợ]** Nhận xét dựa trên ảnh Nhung cung cấp. Phản hồi giúp nắm bố cục buổi học và tìm lại đoạn giảng theo mốc thời gian. Với ý vì sao AI bùng nổ gần đây, Snoop nêu chủ đề ở phần 1. Slide tổng kết đang mở ở 05:29 bổ sung ba yếu tố cụ thể là dữ liệu, kiến trúc và phần cứng.

![Lượt Nhung yêu cầu Snoop tóm tắt bài 01 và câu trả lời có mốc video](snoop.png)

### Bản đồ dấu vết

Bản đồ dưới đây đối chiếu thao tác trong hướng dẫn với bản xuất 30/11/2026. **[AI hỗ trợ]** Tra từ điển dữ liệu và tổng hợp log.

| Bước trong app | File và sự kiện | Cột quan trọng | Đọc được gì từ log |
|---|---|---|---|
| Vào lớp và mở video | 02 `view_opened`, 04 `video_opened` | `man_hinh`, `video`, `mo_tu_giay` | Biết người học mở lớp và điểm bắt đầu phát. |
| Xem, dừng hoặc đổi tab | 04 `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi`, `toc_do_phat` | Biết đoạn trình phát đã phát. Bỏ tab hoặc phát lại có thể làm thời gian phát cao hơn mức người học thực sự chú ý. |
| Tua hoặc gặp câu hỏi trong video | 04 `video_seeked` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | Biết lần tua qua mốc câu hỏi. Bản xuất thiếu sự kiện gửi đáp án và kết quả câu hỏi bật lên. |
| Hỏi Snoop và đọc câu trả lời | 05, một tin nhắn mỗi dòng | `ma_tin`, `kieu`, `agent_tra_loi`, `cau_ai_tra_loi`, `vi_tri_trong_video_giay` | Có câu hỏi và câu AI gửi. Cần phép đo riêng để biết người học đã đọc và tự giải thích lại được. |
| Nghe bạn học AI rồi trả lời | 06 lời hiện ra, 05 `video_discussion_reply` | `loi_ai_ma` ↔ `dang_tra_loi_loi_ai_ma`, `agent` | Tách lời AI tự xuất hiện khỏi hành động phản hồi của người học. |
| Bôi đen đoạn slide và bấm hỏi | 05 `video_question` | `cau_hoc_vien_viet` | Nhận diện được mẫu câu tự điền. Log thiếu sự kiện bôi đen hoặc trường nguồn nhập tin. |
| Mở Sổ, tự viết và nhờ Snoop góp ý | 08 `so_hieu_bai_opened`, `so_hieu_bai_reviewed`; 07 bản viết | `module`, `y_chinh`, `hoc_vien_viet`, `so_lan_nho_nhan_xet` | Thấy mở Sổ, có bản viết và số lần xin nhận xét. File 07 lưu bản cuối nên khó chấm tiến bộ giữa các lần sửa. |

## Core Action Card

Core job của người học là đến buổi lớp với nền tảng để tự giải thích và áp dụng ý chính của bài.

| Phạm vi | Core action | Sự kiện giá trị mong muốn | Vì sao không phải chỉ là thao tác & dấu vết hiện có |
|---|---|---|---|
| Preclass | Người học chuẩn bị một bài, tự giải thích đúng ý chính bằng lời mình trước buổi lớp. | Người học áp dụng đúng ý chính vào một câu kiểm hiểu mới trước lớp. | "Mở app" chỉ là thao tác vào hệ thống, chưa chứng minh có học. Proxy hiện có: xem ≥90% độ phủ một video hoặc lưu bản diễn giải trong Sổ. |
| Video | Người học theo hết phần cốt lõi của một bài và dùng được ý chính khi gặp câu hỏi. | Trả lời đúng một câu kiểm hiểu mới về bài sau khi xem. | "Mở video" hay để video chạy là output (có thể bỏ tab hoặc tua). Hiện hợp đoạn đã phát để đo độ phủ; còn thiếu đáp án câu kiểm hiểu. |
| Trợ giảng AI | Người học nêu chỗ vướng cụ thể và giải thích được cách giải quyết sau khi hỏi. | Xác nhận hiểu qua câu áp dụng tiếp theo hoặc tự diễn giải lại có lý do. | "Nhắn AI" hay "AI đã trả lời" chỉ là output (có thể bấm nút sẵn hoặc hỏi lại vì chưa hiểu). Tin hỏi đào sâu và nêu ý riêng là proxy. |
| Sổ hiểu bài | Người học diễn giải một ý của bài, nhận góp ý, sửa và tự nhớ lại được ý đó. | Diễn giải và áp dụng đúng ý khi ôn lại. | "Mở tab Sổ" chỉ là thao tác xem giao diện. Hiện có bản viết, số lần review, một số bản ôn; chưa có thang chấm chung. |

## Nhịp tự nhiên

Người học cần chuẩn bị theo đợt bài mới. Chọn nhịp tuần làm đơn vị đo vì bản xuất thiếu lịch từng buổi. **[AI hỗ trợ]** Trong 1.831 lần `session_started` của người học ở cửa sổ 07/10–29/11, ngày 09/11 có 238 và ngày 10/11 có 222 (460/1.831, 25,1%). Giờ 09:00 có 367/1.831 phiên. Trong log 04, riêng video ngày học 1 có 390 lượt mở ngày 09/11, 288 ngày 10/11 và 284 ngày 27/11. Có các đợt vào app rõ rệt, và cùng nội dung vẫn có thể được học vào những đợt khác nhau. Dùng nhịp tuần để tính quay lại; cần lịch lớp để đo người học có chuẩn bị đúng từng buổi không.
