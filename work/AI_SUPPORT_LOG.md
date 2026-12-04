# AI Support Log · Winx

Nhung phụ trách bản nộp; Hồng và Hưng cùng duyệt. Nhãn **[AI]** chỉ phần model trực tiếp xử lý; **[AI hỗ trợ]** chỉ phần Codex tính hoặc soạn hỗ trợ để nhóm kiểm lại.

| Chặng | AI phụ trách | Điểm phát hiện khi kiểm | Nhóm phụ trách |
|---|---|---|---|
| 1 | **[AI hỗ trợ]** Đối chiếu thao tác với từ điển, thống kê nhịp và diễn giải ảnh Snoop do Nhung cung cấp. | Log tua qua câu hỏi chỉ là tín hiệu tua. | Trải nghiệm tài khoản thật, chọn ảnh và nhận xét Snoop. |
| 2 | **[AI hỗ trợ]** Script tính, so hai phương án, dashboard và đọc lại log 10 cặp. **[AI]** Trả lời hai câu hỏi đối chiếu. | Đổi đơn vị người sang cặp người × video hoặc tính luôn tin nút làm đổi tỷ lệ. | Duyệt luật đo và kiểm độc lập 10 cặp. |
| 3 | **[AI]** Codex (GPT-6) gắn A/B mẫu 300 và dự đoán cho phiếu đánh giá riêng. **[AI hỗ trợ]** Chuẩn bị codebook và công cụ chấm (`cham_nhan.py`). | Mẫu 300 có 3 tin theo mẫu nút (`T00949`, `T01819`, `T01603`) bị gắn nhầm thành `tu_hoi`/`hoi_sau`, đã sửa về `bam_nut`. Khi chấm với nhãn chốt 30 tin: V1 đạt 28/30 (93,3%, sai `T00288`, `T00399` do bị từ nối "thế" đánh lừa); V2 nửa kiểm tra đạt 14/15 (93,3%, sai `T00350` do siết luật câu ngắn). | Ba người gắn tay độc lập 30 tin, chốt nhãn, chạy đối chiếu độ khớp và phân tích 3 ca lỗi. |
| 4 | **[AI hỗ trợ]** Tổng hợp phân nhóm, đọc theo mã. **[AI]** Gắn A cho 36 tin của bốn hồ sơ. | Nhắn ở giây 0 có thể là xin tóm tắt; review lặp chỉ là proxy sửa bản viết. | Soát các mã dẫn chứng, duyệt kết luận và bảo vệ. |
