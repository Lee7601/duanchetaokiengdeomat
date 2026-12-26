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

> **Bản nháp thứ hai.** Chủ dự án đã chọn kính Meta Gen 3. Chỗ nào ghi **[ĐOÁN]** là giả định, chưa được xác nhận.

**Mục tiêu:** đeo kính và biết được thông tin từ một thiết bị IoT trong nhà mà không cần cầm điện thoại lên.

**Việc đầu tiên cần làm được:** kính đọc nhiệt độ phòng qua loa, ví dụ "Phòng khách, 27,5 độ". **[ĐOÁN]**

## Các thành phần

| Thành phần | Lựa chọn | Lý do |
|---|---|---|
| Kính | [Ray-Ban Meta (Gen 3)](https://www.meta.com/blog/ray-ban-meta-audio-and-deepest-ai-glasses-lineup/), kiểu Wayfarer cỡ Standard **[ĐOÁN kiểu và cỡ]** | Có loa, micro và camera. Kính **không có màn hình**, nên thông tin được đọc lên thay vì hiện chữ |
| Thiết bị IoT | Bo mạch ESP32 và cảm biến nhiệt độ BME280 **[ĐOÁN]** | Có [hướng dẫn từng bước](https://randomnerdtutorials.com/esp32-web-server-with-bme280/) để xem số đo qua Wi-Fi |
| Cầu nối | Ứng dụng riêng trên điện thoại | Ứng dụng nối với kính bằng [bộ công cụ của Meta](https://wearables.developer.meta.com/docs/develop/dat/build-overview/) và phát tiếng ra loa kính qua Bluetooth |

## Bản vẽ

![Bản vẽ 2D: sơ đồ kết nối, mặt trước và mặt bên của kính](docs/ban-ve/ban-ve-2d.svg)

![Phối cảnh 3D: cảm biến gửi nhiệt độ qua điện thoại, kính đọc lên](docs/ban-ve/phoi-canh-3d.png)

Mở [mô hình 3D](docs/ban-ve/mo-hinh-3d.stl) ngay trên GitHub để xoay và phóng to.

Cỡ kính lấy theo [số đo Meta công bố](https://www.meta.com/is/ai-glasses/ray-ban-meta-gen-3-wayfarer/). Dáng gọng, độ dày, vị trí loa và camera, điện thoại và bo mạch chỉ vẽ gần đúng để minh họa.

## Cách kết nối

```text
Cảm biến + ESP32  --Wi-Fi-->  Điện thoại  --Bluetooth-->  Loa trên kính
```

1. Người đeo nói "Hey Meta, start" và tên ứng dụng.
2. Ứng dụng trên điện thoại lấy số đo mới nhất từ ESP32 qua Wi-Fi trong nhà. **[ĐOÁN]**
3. Điện thoại đổi số đo thành giọng nói tiếng Việt **[ĐOÁN]** và phát qua loa kính.

## Thế nào là xong bước đầu

Các điều kiện dưới đây đều là **[ĐOÁN]**:

- Kính đọc đúng nhiệt độ mà cảm biến đo được.
- Số đo được đọc không cũ quá 60 giây.
- Khi mất kết nối với cảm biến, kính đọc "Mất kết nối" thay vì đọc số cũ.

Chưa làm ở bước này: điều khiển thiết bị (bật tắt đèn, quạt), dùng camera, nhiều cảm biến.

## Cần kiểm tra sớm

- **Phiên bản:** theo [người phụ trách bộ công cụ của Meta](https://github.com/meta/meta-wearables-dat-ios/issues/316), Gen 3 được hỗ trợ khi phần mềm kính từ v128 và ứng dụng Meta AI từ v290 trở lên. Trang hỏi đáp của Meta chưa ghi Gen 3.
- **Mở ứng dụng từ kính:** cũng theo nguồn trên, hiện chỉ mở được bằng giọng nói, chưa dùng được nút bấm. Tên ứng dụng phải được nói đúng.
- **Quốc gia và phát hành:** [Meta](https://developers.meta.com/wearables/faq/) chỉ mở đầy đủ bộ công cụ ở các nước có hỗ trợ kính AI, và chưa nhận ứng dụng để phát hành rộng rãi.

## Câu hỏi cho chủ dự án

1. Bạn muốn kính đọc thông tin từ thiết bị nào, hoặc điều khiển thiết bị nào?
2. Bạn đã có kính chưa, và là kiểu và cỡ nào?
