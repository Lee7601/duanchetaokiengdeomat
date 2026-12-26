# Bản mô phỏng kính và cảm biến

Một cảm biến giả lập đo nhiệt độ phòng một lần, rồi kính giả lập đọc số đo đó cho
người đeo nghe. Chưa có thiết bị thật nào được kết nối, và nhiệt độ là số ngẫu
nhiên.

Mẫu kính được chọn là **Ray-Ban Meta (Gen 3)**. Thông số hãng công bố có
[loa mở tai và 6 micro](https://india.ray-ban.com/discover-ray-ban-meta), không
nêu màn hình nào, nên bản mô phỏng dùng giọng nói thay vì hiện chữ.

## Cách chạy

Chỉ cần Python 3.9 trở lên. Tại thư mục gốc của kho mã, chạy:

```bash
python glasses_demo/demo.py
```

Trên Mac hoặc Linux, dùng `python3` nếu máy không tìm thấy `python`. Kết quả sẽ
gần giống như sau (kết quả in ra chữ, không phát âm thanh):

```text
Bản mô phỏng: chưa kết nối cảm biến hay kính thật.
[Loa kính] "Nhiệt độ phòng là 25,7 độ C."
```

Chạy kiểm thử: `python glasses_demo/test_demo.py`

## Những chỗ còn đoán

| Mục | Bản mô phỏng đang giả định | Cần xác nhận |
| --- | --- | --- |
| Thiết bị | Một cảm biến nhiệt độ phòng, đơn vị độ C | Cảm biến hoặc thiết bị IoT nào? |
| Ngôn ngữ | Kính đọc tiếng Việt | Bạn muốn nghe tiếng Việt hay tiếng Anh? |
| Kết nối | Gọi hàm trực tiếp, chưa có mạng | Nhiều khả năng là cảm biến → ứng dụng điện thoại → kính |

## Khi dùng thiết bị thật

Bộ công cụ của Meta cho ứng dụng điện thoại (Device Access Toolkit) chạy trên iOS
và Android. Khi kiểm tra ngày 26/12/2026,
[trang hỏi đáp của Meta](https://developers.meta.com/wearables/faq/) mới nêu tên
Ray-Ban Meta Gen 1 và Gen 2, chưa nêu Gen 3. Hãy kiểm tra lại trước khi mua kính
hoặc viết ứng dụng.

Trong `demo.py`, viết một lớp có hàm `read()` cho cảm biến thật và một lớp có hàm
`speak(text)` cho kính thật, rồi truyền chúng vào `send_reading`.
