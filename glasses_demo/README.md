# Bản mô phỏng kính cho thợ sửa thiết bị gia dụng

Người thợ đeo kính và nhìn vào một thiết bị. Kính hiện ngay trước mắt năm bước:

1. **Khám ban đầu:** thương hiệu, đời máy, loại lỗi (phần cứng, phần mềm, hoặc cả
   hai), dấu hiệu (vận hành sai, hoặc thương tổn nhìn thấy được) và kết quả khám từ
   ba nguồn: *mắt nhìn* hiện trạng, *tai nghe* lời khách kể về tình trạng máy (ghi là
   "Khách kể"), và *đo* bằng thiết bị. Nếu
   chưa đọc được thương hiệu hay đời máy, kính nhắc xem tem máy.
2. **Phỏng đoán nguyên nhân:** AI tra cơ sở dữ liệu và xếp các nguyên nhân theo phần
   trăm. Mỗi nguyên nhân thuộc một nhóm: vận hành, sử dụng, hoặc môi trường.
3. **Giải pháp:** mỗi nguyên nhân có một giải pháp, xếp từ khả năng cao xuống thấp,
   kèm hình khoanh chỗ cần kiểm tra. Nếu chưa có dữ liệu, kính nhắc tra tài liệu
   của hãng.
4. **Soát xét, sửa hay thay:** nêu khi nào nên sửa chữa, khi nào nên thay thế, và
   chọn một cách theo kết quả khám.
5. **Thao tác:** mọi giải pháp đều có thao tác sửa chữa và thao tác thay thế. Nếu nên
   sửa, kính hiện thao tác sửa rồi đến thao tác thay, phòng khi sửa không được. Nếu
   nên thay, kính chỉ hiện thao tác thay.

**Đây mới là mô phỏng.** Chưa có kính thật, chưa nhận dạng ảnh thật và chưa nối
với cơ sở dữ liệu thật. Thương hiệu và đời máy là tên bịa.

**Các con số phần trăm là số bịa.** Mỗi nguyên nhân có một trọng số mẫu (`weight`),
và mỗi kết quả khám nhân trọng số đó lên hoặc xuống (`findings`). Chương trình rồi
quy ra phần trăm, tổng là 100. Muốn phần trăm có ý nghĩa thì cần số liệu sửa chữa
thật để thay các trọng số này.

**Các bước sửa là dữ liệu mẫu, chưa được thợ chuyên môn kiểm tra.** Chúng viết cho
thợ có tay nghề, không dành cho người dùng tại nhà. Khi sửa thật, hãy theo tài liệu
kỹ thuật của hãng.

Chữ hướng dẫn và vòng khoanh có màu xanh lá để dễ nhìn ngoài trời. Hình nhận diện
vẫn hiện đủ màu. Độ dễ nhìn thật phải thử trên kính thật, dưới nắng.

Đây là nền tảng riêng, không dùng phần mềm hay nền tảng của Meta. Giao diện chỉ
tham khảo **Meta Ray-Ban Display**, mẫu kính có
[camera và màn hình màu 600x600 trong tròng kính phải](https://www.meta.com/ai-glasses/meta-ray-ban-display/).

## Cách chạy

Chỉ cần Python 3.9 trở lên. Tại thư mục gốc của kho mã, chạy:

```bash
python glasses_demo/demo.py
```

Lệnh trên chạy tình huống máy giặt. Thêm tên để xem tình huống khác:

| Lệnh | Tình huống |
| --- | --- |
| `python glasses_demo/demo.py may-giat` | Máy giặt không xả nước: phần cứng, vận hành |
| `python glasses_demo/demo.py tivi` | Tivi khởi động lại liên tục: phần mềm, vận hành |
| `python glasses_demo/demo.py tu-lanh` | Tủ lạnh kém lạnh, báo lỗi cảm biến: cả hai, vận hành |
| `python glasses_demo/demo.py quat-dien` | Quạt nứt vỏ dây nguồn: phần cứng, thương tổn, chưa đọc được đời máy |

Kính mở giải pháp của nguyên nhân nghi nhất. Để xem thao tác của giải pháp khác,
thêm số của nó, ví dụ giải pháp thứ hai của máy giặt:

```bash
python glasses_demo/demo.py may-giat --solution 2
```

Trên Mac hoặc Linux, dùng `python3` nếu máy không tìm thấy `python`. Sau mỗi lần
chạy, mở tệp `glasses_demo/wearer_view.html` bằng trình duyệt trên máy tính để
xem hình trước mắt người đeo.

Chạy kiểm thử: `python glasses_demo/test_demo.py`

## Thêm thiết bị hoặc ngành mới

Không cần sửa `demo.py`:

- **Thiết bị mới:** thêm hướng dẫn vào `industries/appliances/database.json`, rồi
  thêm cảnh mẫu (`.json` và `.svg`) vào `industries/appliances/scenes/`. Hướng dẫn
  không ghi `brand` hoặc `model` sẽ áp dụng cho mọi hãng hoặc mọi đời máy.
- **Ngành mới:** thêm một thư mục trong `industries/` có cùng cấu trúc.

Khi dùng thật, có thể thay riêng từng phần: kính (`take_picture`, `listen`,
`show`), AI của ngành (`examine`, `diagnose`,
`solve`) và cơ sở dữ liệu (`find`).

## Những chỗ còn đoán

| Mục | Bản mô phỏng đang giả định |
| --- | --- |
| Phần cứng kính | Mẫu có sẵn, đặt làm theo thương hiệu riêng, có camera, micro và màn hình |
| Cách đọc đời máy | Đọc chữ trên tem máy |
| Kết quả khám | Camera nhìn hiện trạng; thợ đọc cho kính lời khách kể và số đo |
| Chọn giải pháp | Thợ nói số của giải pháp |
| Cách hỏi | Bằng giọng nói, tiếng Việt |
| Vị trí và độ lớn của màn hình | Nằm bên phải tầm nhìn; hình chỉ để minh họa |
| Nhận dạng ảnh | Một mô hình AI trực tuyến đọc được hình ảnh |
| Kết nối | Kính → ứng dụng điện thoại → dịch vụ AI, rồi ngược lại |
