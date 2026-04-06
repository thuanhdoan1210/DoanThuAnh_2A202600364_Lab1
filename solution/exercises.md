# Ngày 1 — Bài Tập & Phản Ánh
## Nền Tảng LLM API | Phiếu Thực Hành

**Thời lượng:** 1:30 giờ  
**Cấu trúc:** Lập trình cốt lõi (60 phút) → Bài tập mở rộng (30 phút)

---

## Phần 1 — Lập Trình Cốt Lõi (0:00–1:00)

Chạy các ví dụ trong Google Colab tại: https://colab.research.google.com/drive/172zCiXpLr1FEXMRCAbmZoqTrKiSkUERm?usp=sharing

Triển khai tất cả TODO trong `template.py`. Chạy `pytest tests/` để kiểm tra tiến độ.

**Điểm kiểm tra:** Sau khi hoàn thành 4 nhiệm vụ, chạy:
```bash
python template.py
```
Bạn sẽ thấy output so sánh phản hồi của GPT-4o và GPT-4o-mini.

---

## Phần 2 — Bài Tập Mở Rộng (1:00–1:30)

### Bài tập 2.1 — Độ Nhạy Của Temperature
Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt **"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

**Bạn nhận thấy quy luật gì qua bốn phản hồi?** (2–3 câu)
> Khi temperature càng thấp, câu trả lời càng ổn định, có cấu trúc rõ hơn và ít thay đổi giữa các lần chạy. Ở mức cao hơn, phản hồi đa dạng hơn về cách diễn đạt và ví dụ, nhưng cũng dễ đổi thứ tự ý hoặc thêm chi tiết không cần thiết.

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> Tôi sẽ đặt khoảng 0.2 đến 0.4 để ưu tiên tính nhất quán, giảm rủi ro trả lời lan man, và giữ giọng điệu chuyên nghiệp. Với chatbot hỗ trợ khách hàng, độ ổn định và chính xác thường quan trọng hơn sự sáng tạo.

---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**
> GPT-4o đắt hơn GPT-4o-mini khoảng 16.7 lần cho cùng số token đầu ra, vì $0.010 / 0.0006 xấp xỉ 16.67$. Với 10.000 người dùng, 3 lần gọi mỗi người, chênh lệch này sẽ tăng rất nhanh theo quy mô.

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> GPT-4o đáng giá khi cần suy luận sâu, viết nội dung chất lượng cao, hoặc xử lý các tác vụ đòi hỏi độ chính xác và ngữ cảnh phức tạp. GPT-4o-mini phù hợp hơn cho chatbot FAQ, phân loại văn bản, hoặc các bài toán có lưu lượng lớn mà chi phí và tốc độ là ưu tiên chính.

---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> Streaming quan trọng nhất khi người dùng cần thấy phản hồi ngay lập tức, đặc biệt với câu trả lời dài hoặc các trợ lý hội thoại tương tác. Non-streaming phù hợp hơn khi kết quả ngắn, cần lấy toàn bộ phản hồi một lần để xử lý tiếp, hoặc khi hệ thống ưu tiên đơn giản hóa luồng xử lý hơn là hiển thị từng token.


## Danh Sách Kiểm Tra Nộp Bài
- [ ] Tất cả tests pass: `pytest tests/ -v`
- [ ] `call_openai` đã triển khai và kiểm thử
- [ ] `call_openai_mini` đã triển khai và kiểm thử
- [ ] `compare_models` đã triển khai và kiểm thử
- [ ] `streaming_chatbot` đã triển khai và kiểm thử
- [ ] `retry_with_backoff` đã triển khai và kiểm thử
- [ ] `batch_compare` đã triển khai và kiểm thử
- [ ] `format_comparison_table` đã triển khai và kiểm thử
- [ ] `exercises.md` đã điền đầy đủ
- [ ] Sao chép bài làm vào folder `solution` và đặt tên theo quy định 
