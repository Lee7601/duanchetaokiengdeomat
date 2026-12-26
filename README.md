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

# 🎯 Mục tiêu dự án: kết nối kính với IoT

> **Bản nháp đầu tiên.** Chỗ nào ghi **[ĐOÁN]** là giả định, chưa được chủ dự án xác nhận.

**Mục tiêu:** đeo kính và xem được thông tin từ một thiết bị IoT trong nhà mà không cần cầm điện thoại lên.

**Việc đầu tiên cần làm được:** hiện nhiệt độ phòng trên kính, ví dụ `Phòng khách: 27,5 °C`. **[ĐOÁN]**

## Các thành phần

| Thành phần | Lựa chọn tạm thời | Lý do |
|---|---|---|
| Kính | Even Realities G2 **[ĐOÁN]** | Có màn hình và có [bộ công cụ cho lập trình viên](https://hub.evenrealities.com/docs/get-started/overview) |
| Thiết bị IoT | Bo mạch ESP32 và cảm biến nhiệt độ BME280 **[ĐOÁN]** | Có [hướng dẫn từng bước](https://randomnerdtutorials.com/esp32-web-server-with-bme280/) để xem số đo qua Wi-Fi |
| Cầu nối | Ứng dụng chạy trên điện thoại | Với kính G2, ứng dụng chạy trên điện thoại, còn kính là màn hình |

## Bản vẽ

![Bản vẽ 2D: sơ đồ kết nối, mặt trước và mặt bên của kính](docs/ban-ve/ban-ve-2d.svg)

![Phối cảnh 3D: cảm biến gửi nhiệt độ qua điện thoại sang kính](docs/ban-ve/phoi-canh-3d.png)

Mở [mô hình 3D](docs/ban-ve/mo-hinh-3d.stl) ngay trên GitHub để xoay và phóng to.

Cỡ kính lấy theo [số đo hãng công bố cho G2 B](https://support.evenrealities.com/hc/en-us/articles/13499229138959-Specs). Mẫu kính, dáng gọng, điện thoại và bo mạch là **[ĐOÁN]**. Chữ trên tròng kính vẽ hướng ra ngoài cho dễ thấy; thực tế người đeo mới là người đọc.

## Cách kết nối

```text
Cảm biến + ESP32  --Wi-Fi-->  Điện thoại  --Bluetooth-->  Kính
```

1. ESP32 đọc nhiệt độ và gửi qua mạng Wi-Fi trong nhà. **[ĐOÁN]**
2. Ứng dụng trên điện thoại lấy số đo mới nhất.
3. Điện thoại gửi dòng chữ sang kính qua Bluetooth.

## Thế nào là xong bước đầu

Các con số dưới đây đều là **[ĐOÁN]**:

- Kính hiện đúng nhiệt độ mà cảm biến đo được.
- Số trên kính tự cập nhật ít nhất mỗi 60 giây.
- Khi mất kết nối, kính báo "Mất kết nối" thay vì hiện số cũ.

Chưa làm ở bước này: điều khiển thiết bị (bật tắt đèn, quạt), ra lệnh bằng giọng nói, nhiều cảm biến.

## Cần kiểm tra sớm

Ứng dụng cho G2 chỉ gọi được các địa chỉ đã khai báo trước, và [tài liệu của hãng](https://hub.evenrealities.com/docs/build/networking) yêu cầu HTTPS khi dùng chính thức. ESP32 trong hướng dẫn trên chỉ dùng HTTP, nên có thể cần thêm một máy chủ nhỏ ở giữa.

## Câu hỏi cho chủ dự án

1. Kính của bạn là hãng nào, mẫu nào? Nếu kính không có màn hình, bước đầu nên đổi thành đọc nhiệt độ bằng âm thanh.
2. Bạn muốn kính hiển thị hoặc điều khiển thiết bị nào?
