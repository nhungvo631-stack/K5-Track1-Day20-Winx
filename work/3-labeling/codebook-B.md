# Bộ nhãn B · Nhu cầu khi nhắn AI

**[AI hỗ trợ]** Bản đề xuất để nhóm soát. Đọc 50 tin đầu của mẫu xáo trộn seed 20261203 sau khi lọc. Các mã dẫn chứng có lấy thêm từ phần còn lại của mẫu để minh họa nhãn hiếm. Dùng cùng codebook cho cả mẫu 300; phiếu tay được giữ riêng để kiểm nhãn A.

| Nhãn | Định nghĩa | Hai mã ví dụ | Dễ nhầm và cách xử lý | Việc sản phẩm có thể làm |
|---|---|---|---|---|
| `hieu_khai_niem` | Muốn hiểu một thuật ngữ, cơ chế, phân biệt hai khái niệm hoặc lý do chung. | `T01312`, `T00637` | Câu so sánh khái niệm dùng nhãn này; câu hỏi áp dụng vào một tình huống cụ thể dùng `van_dung`. | Giải thích có ví dụ nhỏ, gắn ý với mốc bài. |
| `van_dung` | Muốn triển khai, chọn phương án trong bối cảnh thực tế, kiểm một giả định hoặc trao đổi có nội dung về tình huống. | `T01515`, `T00625` | Bài tập/quiz có ngữ cảnh đánh giá dùng `luyen_tap`; bài toán thực tế mở dùng nhãn này. | Thêm ví dụ áp dụng và câu hỏi chỉ ra điều kiện quyết định. |
| `luyen_tap` | Muốn làm quiz/lab, xem vì sao sai, lấy đáp án hoặc phản hồi một tình huống đánh giá có sẵn. | `T01473`, `T01724` | Yêu cầu tìm vị trí đoạn kiến thức để tự đọc dùng `tim_noi_dung`. | Gợi ý từng bước và đề kiểm tra lại cùng ý. |
| `tim_noi_dung` | Muốn biết bài nào, slide nào, tóm ý học hoặc xin tài liệu, mốc video và lộ trình. | `T01202`, `T02056` | Muốn hiểu một khái niệm cụ thể dùng `hieu_khai_niem`; tóm tắt theo phạm vi bài dùng nhãn này. | Hiện mục lục, mốc giây và bản tóm tắt. |
| `ho_tro_app` | Muốn biết cách vận hành app, vai trò AI đang hiện, khả năng hỗ trợ hoặc xử lý lỗi khi dùng. | `T00690`, `T01607` | Hỏi để học kiến thức về mô hình nói chung dùng `hieu_khai_niem`; muốn biết sản phẩm đang dùng model nào thuộc nhãn này. | Thêm trợ giúp trong app, chỉnh tiếng và tần suất bạn học AI. |
| `khac` | Không suy ra được nhu cầu hoặc rõ ràng nằm ngoài học tập và sử dụng app. | `T00730`, `T01969` | Câu ngắn có nhu cầu rõ nhờ ngữ cảnh vẫn chọn nhãn theo mục đích, ví dụ gửi một lựa chọn trong quiz là `luyen_tap`. | Dùng lời hỏi làm rõ ngắn khi thiếu ý định. |

Mỗi tin đúng một nhãn. Ưu tiên mục đích chính của yêu cầu hiện tại. Với mẫu nút A, vẫn gắn B theo nội dung câu hỏi. Với tin phản hồi, đọc câu AI ngay trước để khôi phục mục đích khi có thể. Nếu có hai mục đích ngang nhau, ưu tiên quiz/lab, kế đến hỏi cách làm, sau đó giải thích, tìm nội dung và trợ giúp app tùy câu hỏi. Mẫu 300 có 22/300 tin `khac` (7,3%).
