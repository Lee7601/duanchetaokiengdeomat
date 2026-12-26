# Test any system before use  AI , to give AI agent best answers base on hardware and version of software it uses. 
# 🛠️ AI Environment Surveyor (Chặn đứng AI đoán mò cấu hình)

Một công cụ nhỏ bằng Python giúp tự động quét cấu hình phần cứng, hệ điều hành và các phần mềm sẵn có trên máy tính của bạn, xuất ra định dạng Markdown chuẩn để nạp làm ngữ cảnh (Context) cho AI (ChatGPT, Gemini, Claude...).

## 🛑 Vấn đề giải quyết
AI thường hướng dẫn sai, đưa ra các câu lệnh lỗi thời hoặc lệch hệ điều hành (ví dụ máy chạy chip Apple M1 nhưng đưa lệnh cài của chip Intel, hoặc máy Windows nhưng đưa lệnh của Linux) do **không được khảo sát cấu hình máy trước khi trả lời**.

## 🚀 Cách sử dụng cực nhanh

1. Tải tệp `survey.py` về máy tính của bạn.
2. Mở Terminal / Command Prompt tại thư mục chứa tệp và chạy lệnh:
   ```bash
   python survey.py   # Hoặc python3 survey.py trên Mac/Linux
   ```

---

# 🎯 Mục tiêu dự án: nền tảng kính AI cho từng ngành, bắt đầu từ sửa chữa thiết bị gia dụng

> **Bản nháp.** Chỗ nào ghi **[ĐOÁN]** là giả định, chưa được chủ dự án xác nhận.

**Mục tiêu:** người đeo nhìn vào một vật, ra lệnh hoặc đặt câu hỏi. Kính nhận dạng vật đó, rồi hiện hình ảnh, thông tin và hướng giải quyết ngay trước mắt.

**Điểm khác biệt:** một nền tảng chung, cài được AI riêng cho từng ngành. Mỗi AI làm việc với cơ sở dữ liệu của ngành đó.

**Ngành đầu tiên:** sửa chữa thiết bị gia dụng. Ví dụ: nhìn vào máy giặt và hỏi "sao máy không xả nước?", kính hiện hình, nguyên nhân có thể và từng bước xử lý.

**Phần kính:** dựa trên một nền tảng kính có sẵn, đặt nhà sản xuất làm theo tiêu chuẩn của dự án và mang tên riêng. Kính Meta chỉ để tham khảo trải nghiệm.

## Các thành phần

| Thành phần | Việc phải làm |
|---|---|
| Kính | Chụp ảnh vật trước mắt, nhận câu hỏi, hiện câu trả lời trên tròng |
| Điện thoại **[ĐOÁN]** | Chuyển ảnh, câu hỏi và câu trả lời giữa kính và nền tảng |
| Nền tảng chung | Chọn đúng AI của ngành, quản lý việc cài thêm ngành mới |
| AI từng ngành | Nhận dạng vật, trả lời và đề xuất hướng giải quyết |
| Cơ sở dữ liệu ngành | Với đồ gia dụng: tài liệu sửa chữa theo hãng và mẫu máy, mã lỗi, ảnh linh kiện **[ĐOÁN]** |
| Kết nối IoT | Lấy thêm số đo từ thiết bị, ví dụ ổ cắm thông minh đo dòng điện của máy **[ĐOÁN]** |

## Bản vẽ

![Bản vẽ 2D: sơ đồ kết nối, mặt trước, mặt bên của kính và hình người đeo thấy](docs/ban-ve/ban-ve-2d.svg)

![Phối cảnh 3D: kính nhìn vật, gửi qua điện thoại đến nền tảng có AI từng ngành](docs/ban-ve/phoi-canh-3d.png)

Mở [mô hình 3D](docs/ban-ve/mo-hinh-3d.stl) ngay trên GitHub để xoay và phóng to. Dáng và số đo của kính đều là **[ĐOÁN]**, chưa dùng để chế tạo được.

## Tiêu chuẩn khi đặt làm kính

Các con số là **[ĐOÁN]**, cần hỏi lại nhà sản xuất.

| Hạng mục | Yêu cầu đề xuất |
|---|---|
| Quyền cài phần mềm | Được cài phần mềm riêng, được dùng camera, micro và màn hình. **Đây là điều kiện bắt buộc** |
| Màn hình | Hiện được hình màu và chữ, ít nhất 600 x 600 điểm ảnh |
| Camera | Ít nhất 12 MP, chụp rõ ở khoảng cách 20 đến 50 cm để đọc được nhãn máy và mã lỗi, có đèn báo khi đang chụp |
| Ánh sáng | Chụp được ở góc tối phía sau hoặc bên trong máy |
| Ra lệnh | Bằng giọng nói tiếng Việt, vì hai tay đang bận sửa. Có micro và loa |
| Kết nối | Bluetooth và Wi-Fi |
| Pin | Dùng được 4 giờ làm việc |
| Khối lượng | Không quá 70 g |
| Độ bền | Chịu được nước bắn, bụi và mồ hôi. Cần xem có phải đạt chuẩn kính bảo hộ hay không |

Mức 600 x 600 điểm ảnh và khoảng 70 g lấy theo [thông số Meta Ray-Ban Display](https://www.meta.com/ai-glasses/meta-ray-ban-display-shiny-black-transitions-and-neural-band-charcoal-black/), để có một mốc so sánh.

## Thế nào là xong bước đầu

Bước đầu chỉ cần **một loại máy**, ví dụ máy giặt, và **năm lỗi thường gặp** **[ĐOÁN]**:

- Nhìn vào máy và hỏi, kính nhận dạng đúng loại máy và lỗi ít nhất 8 trên 10 lần.
- Câu trả lời có hình, thông tin và hướng giải quyết, lấy từ cơ sở dữ liệu của ngành.
- Câu trả lời hiện trong vòng 10 giây.
- Khi không chắc, kính nói rõ là không chắc thay vì đoán.
- **An toàn:** bước ngắt điện, nước hoặc gas luôn hiện trước tiên. Việc nguy hiểm, như phần điện áp cao của lò vi sóng hoặc đường gas, thì kính khuyên gọi thợ chuyên môn.

## Câu hỏi cho chủ dự án

1. Ai sẽ đeo kính: thợ sửa chữa hay người dùng tại nhà?
2. Loại máy đầu tiên nên là máy nào: máy giặt, tủ lạnh, máy lạnh hay loại khác?
3. Bạn đã có tài liệu sửa chữa hoặc dữ liệu nào chưa?
