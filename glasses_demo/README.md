# Bản mô phỏng kính với AI theo từng ngành

Người đeo nhìn vào một đồ vật và đặt câu hỏi. AI của ngành đang dùng tra cơ sở dữ
liệu của ngành đó, rồi kính hiện ngay trước mắt một hình ảnh có đánh dấu, thông
tin và hướng giải quyết.

**Đây mới là mô phỏng.** Chưa có kính thật, chưa nhận dạng ảnh thật và chưa nối
với cơ sở dữ liệu thật. Mọi hình ảnh, câu hỏi và câu trả lời đều là dữ liệu mẫu tự
soạn, không dùng làm lời khuyên.

Đây là nền tảng riêng, không dùng phần mềm hay nền tảng của Meta. Giao diện chỉ
tham khảo **Meta Ray-Ban Display**, mẫu kính có
[camera và màn hình màu 600x600 trong tròng kính phải](https://www.meta.com/ai-glasses/meta-ray-ban-display/).

## Cách chạy

Chỉ cần Python 3.9 trở lên. Tại thư mục gốc của kho mã, chạy:

```bash
python glasses_demo/demo.py
```

Để đổi sang ngành mẫu thứ hai, nông nghiệp:

```bash
python glasses_demo/demo.py farming
```

Trên Mac hoặc Linux, dùng `python3` nếu máy không tìm thấy `python`. Sau mỗi lần
chạy, mở tệp `glasses_demo/wearer_view.html` bằng trình duyệt trên máy tính để
xem hình trước mắt người đeo.

Chạy kiểm thử: `python glasses_demo/test_demo.py`

## Nền tảng chung và phần của từng ngành

- **Nền tảng chung** (`demo.py`): kính, màn hình và luồng nhìn, hỏi, trả lời. Phần
  này không đổi khi đổi ngành.
- **Phần của từng ngành** (`industries/<tên ngành>/`): `data.json` là cơ sở dữ
  liệu mẫu và `view.svg` là cảnh mẫu. Thêm một thư mục như vậy là có ngành mới,
  không cần sửa `demo.py`.

Khi dùng thật, có thể thay riêng từng phần: kính (`take_picture`, `listen`,
`show`), AI của ngành (`answer`) và cơ sở dữ liệu (`find`).

## Những chỗ còn đoán

| Mục | Bản mô phỏng đang giả định |
| --- | --- |
| Ngành | Mạng Internet và nông nghiệp, chỉ để làm ví dụ |
| Phần cứng kính | Có camera, micro và màn hình; chưa rõ tự làm hay mua sẵn |
| Cách hỏi | Bằng giọng nói, tiếng Việt |
| Vị trí và độ lớn của màn hình | Nằm bên phải tầm nhìn; hình chỉ để minh họa |
| Nhận dạng ảnh | Một mô hình AI trực tuyến đọc được hình ảnh |
| Kết nối | Kính → ứng dụng điện thoại → dịch vụ AI, rồi ngược lại |
