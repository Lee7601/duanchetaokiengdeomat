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

**Ngành đầu tiên:** sửa chữa thiết bị gia dụng, hướng tới **tất cả thiết bị trong một gia đình**.

**Ngành y sinh:** đề án ban đầu gồm cả hai việc: sửa chữa thiết bị y tế và hỗ trợ bác sĩ với bệnh nhân. Xem [phần y sinh](#ngành-y-sinh-sửa-thiết-bị-y-tế-và-hỗ-trợ-bác-sĩ).

**Người đeo:** với đồ gia dụng là thợ sửa chữa. Nguyên tắc là kiến thức phải ở mức sâu nhất, dành cho thợ: sơ đồ mạch, thông số đo, mã lỗi, quy trình tháo lắp và mã linh kiện **[ĐOÁN danh mục]**.

**Bước đầu tiên:** nhìn vào một thiết bị, kính nhận diện thương hiệu, đời máy và tình trạng hỏng. Tiếp theo là ba bước: nguyên nhân có thể (theo phần trăm), giải pháp và bước thực hiện.

**Phần kính:** dựa trên một nền tảng kính có sẵn, đặt nhà sản xuất làm theo tiêu chuẩn của dự án và mang tên riêng. Kính Meta chỉ để tham khảo trải nghiệm.

## Các thành phần

| Thành phần | Việc phải làm |
|---|---|
| Kính | Chụp ảnh vật trước mắt, nhận câu hỏi, hiện câu trả lời trên tròng |
| Nối mạng **[ĐOÁN]** | Wi-Fi trên kính, hoặc điện thoại nằm trong túi. Thợ không phải lấy điện thoại ra |
| Nền tảng chung | Chọn đúng AI của ngành, quản lý việc cài thêm ngành mới |
| AI từng ngành | Nhận dạng vật, trả lời và đề xuất hướng giải quyết |
| Cơ sở dữ liệu ngành | Với đồ gia dụng: tài liệu kỹ thuật cho thợ theo hãng và đời máy, sơ đồ mạch, mã lỗi, ảnh và mã linh kiện **[ĐOÁN]** |
| Kết nối IoT | Lấy thêm số đo từ thiết bị, ví dụ ổ cắm thông minh đo dòng điện của máy **[ĐOÁN]** |

## Bản vẽ

![Bản vẽ 2D: sơ đồ kết nối, mặt trước, mặt bên của kính, hình người đeo thấy và quy trình khám](docs/ban-ve/ban-ve-2d.svg)

![Phối cảnh 3D: kính nhìn vật, gửi qua điện thoại đến nền tảng có AI từng ngành](docs/ban-ve/phoi-canh-3d.png)

Mở [mô hình 3D](docs/ban-ve/mo-hinh-3d.stl) ngay trên GitHub để xoay và phóng to. Dáng và số đo của kính đều là **[ĐOÁN]**, chưa dùng để chế tạo được.

## Chế tạo kính thế nào để không phải lấy điện thoại ra chụp

Thợ chỉ cần nhìn vào máy và nói "khám". Kính tự chụp, tự gửi và hiện kết quả trước mắt.

![Bản vẽ 2D: so cách dùng điện thoại với cách chỉ cần nhìn qua kính](docs/ban-ve/luong-khong-dien-thoai-2d.svg)

![Hình 3D: camera, đèn, micro, chip, pin, loa và màn hình bên trong kính](docs/ban-ve/cau-tao-kinh-3d.png)

| Bộ phận | Vì sao cần cho việc nhận dạng hỏng hóc |
|---|---|
| Camera giữa hai tròng, lấy nét gần | Thấy đúng chỗ thợ đang nhìn, đọc được nhãn máy và mã lỗi |
| Đèn chiếu sáng | Soi góc tối phía sau và bên trong máy |
| Chip xử lý AI | Chọn ảnh rõ, đọc nhãn ngay trên kính, giảm lượng ảnh phải gửi |
| Micro và loa | Ra lệnh rảnh tay, ghi lời khách kể khi khách đồng ý |
| Màn hình trên tròng | Hiện kết quả khám, nguyên nhân và từng thao tác |
| Wi-Fi và Bluetooth | Gửi ảnh đến nền tảng, nhận số đo từ đồng hồ |
| Pin ở hai càng | Chia đều sức nặng, dễ đeo lâu |

**Hướng chế tạo đề xuất [ĐOÁN]:**

1. **Thử phần mềm trước** trên một mẫu kính có sẵn camera và màn hình, với vài loại máy.
2. **Đặt làm kính mang tên riêng** từ bộ thiết kế mẫu. Một ứng viên là [bộ START của Qualcomm](https://thenextweb.com/news/qualcomm-snapdragon-reality-elite-start-ai-wearables-post-smartphone): bộ dành cho hãng kính gắn tên riêng, gồm chip AR1+, phần mềm, ứng dụng điện thoại và ba thiết kế mẫu, trong đó hai mẫu có màn hình. [Vuzix](https://www.vuzix.com/oem) cũng nhận làm kính cho hãng khác, nhưng trang của họ không nói đến camera.
3. **Chỉnh cho nghề sửa chữa:** thêm đèn, camera lấy nét gần, độ bền và pin.

Theo [Qualcomm](https://www.qualcomm.com/products/mobile/snapdragon/xr-vr-ar/snapdragon-ar1-plus-gen-1-platform), chip AR1+ chạy được mô hình AI nhỏ ngay trên kính mà không cần điện thoại, và hỗ trợ camera 12 MP cùng Wi-Fi. Việc nhận dạng hỏng hóc ở mức của thợ có lẽ vẫn cần AI lớn hơn trên nền tảng **[ĐOÁN]**.

### Một phần cứng dùng chung

**Nguyên tắc của chủ dự án:** phần cứng dùng chung cho mọi ngành, mỗi ngành cài phần mềm riêng. Vì vậy chọn một mẫu kính nối được với cơ sở dữ liệu.

![Bản vẽ 2D: một mẫu kính, nền tảng chung, phần mềm từng ngành và cơ sở dữ liệu riêng](docs/ban-ve/mot-phan-cung-2d.svg)

**Đề xuất: Rokid Glasses làm phần cứng chung cho giai đoạn thử [ĐOÁN, chưa thử trên máy thật].**

| Tiêu chí | Rokid Glasses | RayNeo X3 Pro |
|---|---|---|
| Cài phần mềm riêng | [Được, có bộ công cụ cho camera, micro và màn hình](https://extentos.com/docs/ecosystem/platforms/rokid) | [Được, sau khi mở khóa](https://extentos.com/docs/ecosystem/platforms/rayneo) |
| Nối mạng | [Wi-Fi 6, có ứng dụng điện thoại đi kèm](https://vrarwiki.com/wiki/Rokid_Glasses) | [Wi-Fi 6](https://oxivue.com/guides/rayneo-x3-pro) |
| Pin theo người dùng thử | [4 đến 8 giờ dùng lẫn, gần 2 giờ khi dùng liên tục](https://vrarwiki.com/wiki/Rokid_Glasses) | [Khoảng 1 giờ, 30 phút khi quay nhiều](https://thevirtualreviewer.com/vr-guides/rayneo-x3-pro/) |
| Khối lượng | 49 g | 76 g |
| Màn hình | Chỉ màu xanh lá, 480 x 400 | Nhiều màu, 640 x 480 |

**Màu trên màn hình, theo ý chủ dự án:** phần nhận diện hiện được nhiều màu, phần đề xuất dùng màu xanh lá để dễ nhìn ngoài trời.

- Camera luôn chụp ảnh màu, nên AI vẫn phân biệt được màu dây, vết cháy hay rỉ sét, kể cả khi màn hình chỉ có màu xanh lá.
- Cảnh báo phải có chữ "CHÚ Ý", không chỉ dựa vào màu.
- Ngoài trời, độ sáng của màn hình cũng quan trọng như màu chữ. Phải thử dưới nắng.

Rokid được chọn để thử vì pin, khối lượng và giá, và màn hình xanh lá của mẫu này thử được ngay phần đề xuất. Mẫu này không hiện được phần nhận diện nhiều màu, nên kính đặt làm riêng phải có màn hình màu. Cả hai mẫu đều chưa đạt mức 600 x 600 điểm ảnh, và pin khi dùng liên tục chưa đạt 4 giờ, theo bảng tiêu chuẩn bên dưới.

**Cách dùng cơ sở dữ liệu:** kính gửi câu hỏi đến nền tảng chung, nền tảng kiểm tra quyền rồi mới lấy dữ liệu của ngành. Kính không giữ khóa vào cơ sở dữ liệu. Nhờ vậy, khi chuyển sang kính mang tên riêng, dữ liệu và phần mềm ngành vẫn giữ nguyên, chỉ phải chỉnh phần chạy trên kính.

**Phải thử trước khi mua thêm:** phần mềm trên kính Rokid tự gọi được nền tảng qua Wi-Fi hay phải qua điện thoại, camera có đọc rõ nhãn máy ở 20 đến 50 cm không, pin được bao lâu khi khám liên tục, và chữ xanh lá có đọc được dưới nắng không.

### Nơi đặt thử (tra ngày 26/12/2026)

Giá và tồn kho có thể đổi. Chưa đặt mua và chưa liên hệ nơi nào.

| Nơi | Loại | Giá hoặc số lượng tối thiểu | Lưu ý |
|---|---|---|---|
| [Rokid Úc](https://rokidstore.com.au/products/rokid-glasses) | Mua lẻ để thử phần mềm | 699 AUD, gửi từ Sydney | Camera 12 MP, 49 g, [cho cài phần mềm riêng](https://extentos.com/docs/ecosystem/platforms/rokid). Màn hình chỉ có màu xanh lá |
| RayNeo X3 Pro, [Mobileciti bán qua Kmart](https://www.kmart.com.au/product/rayneo-x3-pro-ai-+-ar-smart-glasses-(32gb4gb-microled-display)-black-110237152/) | Mua lẻ để thử hình màu | 1.698 AUD (trang lưu tháng 10/2026) | [Camera 12 MP, màn hình màu, 76 g](https://www.rayneo.com/products/x3-pro-ai-display-glasses). [Phải mở khóa mới cài được phần mềm riêng](https://extentos.com/docs/ecosystem/platforms/rayneo) |
| [AmByte Tech](https://ambytetech.com/), Quảng Châu | Làm kính mang tên riêng | Mẫu M12: từ 200 chiếc, bán mẫu thử | M12 có camera và màn hình một mắt. Thông tin do công ty tự công bố |

**Chưa rõ, cần hỏi nhà sản xuất:** START có nhận dự án nhỏ không, số lượng tối thiểu, giá, và có cho cài phần mềm riêng cùng dùng camera trực tiếp không.

**Giới hạn:** camera chỉ thấy bề mặt. Hỏng bên trong vẫn cần lời khách kể và số đo.

## Tiêu chuẩn khi đặt làm kính

Các con số là **[ĐOÁN]**, cần hỏi lại nhà sản xuất.

| Hạng mục | Yêu cầu đề xuất |
|---|---|
| Quyền cài phần mềm | Được cài phần mềm riêng, được dùng camera, micro và màn hình. **Đây là điều kiện bắt buộc** |
| Màn hình | Hiện được nhiều màu cho phần nhận diện. Chữ và hình đề xuất dùng **màu xanh lá** để dễ nhìn ngoài trời. Ít nhất 600 x 600 điểm ảnh |
| Độ sáng | Đọc được chữ dưới nắng, có tự chỉnh sáng. Con số cụ thể xác định sau khi thử ngoài trời |
| Camera | Ít nhất 12 MP, chụp rõ ở khoảng cách 20 đến 50 cm để đọc được nhãn máy và mã lỗi, có đèn báo khi đang chụp |
| Ánh sáng | Có đèn chiếu, chụp được ở góc tối phía sau hoặc bên trong máy |
| Ra lệnh | Bằng giọng nói tiếng Việt, vì hai tay đang bận sửa. Có micro và loa |
| Kết nối | Bluetooth và Wi-Fi, nối được với đồng hồ đo |
| Pin | Dùng được 4 giờ làm việc |
| Khối lượng | Không quá 70 g |
| Độ bền | Chịu được nước bắn, bụi và mồ hôi. Cần xem có phải đạt chuẩn kính bảo hộ hay không |

Mức 600 x 600 điểm ảnh và khoảng 70 g lấy theo [thông số Meta Ray-Ban Display](https://www.meta.com/ai-glasses/meta-ray-ban-display-shiny-black-transitions-and-neural-band-charcoal-black/), để có một mốc so sánh.

## Bước đầu tiên: nhận diện thiết bị

| Cần nhận diện | Cách làm đề xuất **[ĐOÁN]** |
|---|---|
| Thương hiệu | Đọc logo và kiểu dáng máy |
| Đời máy | Đọc chữ trên nhãn máy. Nhãn thường ở mặt sau hoặc bên trong cửa, nên kính chỉ chỗ cần nhìn |
| Hỏng khi vận hành | Kết hợp lời khách kể, mắt nhìn và số đo. Một tấm ảnh thường không đủ |
| Thương tổn nhìn thấy | Tìm vết nứt, cháy, rỉ sét, rò nước hoặc dây đứt trên ảnh |

Thông tin khám đến từ ba nguồn:

| Nguồn | Kính nhận gì | Cách nhận **[ĐOÁN]** |
|---|---|---|
| **Tai nghe** | Lời khách gọi sửa kể về tình trạng máy: hỏng gì, từ khi nào, có tiếng lạ hay mã lỗi không, trước đó đã làm gì | Micro trên kính ghi lại khi khách đồng ý, hoặc thợ nói lại |
| **Mắt nhìn** | Hiện trạng, vết cháy, rò nước, mã lỗi, nhãn máy | Camera trên kính |
| **Thiết bị đo** | Điện áp, điện trở, dòng điện, nhiệt độ | Đồng hồ đo có Bluetooth, hoặc camera đọc mặt đồng hồ |

Kính ghép ba nguồn này, báo lại kết quả khám, rồi chuyển sang tìm nguyên nhân. Nếu thiếu thông tin, kính gợi ý câu cần hỏi khách, hoặc nói rõ cần đo chỗ nào và bằng gì. Khi lời khách không khớp với hiện trạng hoặc số đo, kính báo cho thợ biết.

Từ các dấu hiệu trên, kính xếp tình trạng hỏng vào một trong các loại:

| Loại hỏng | Ví dụ |
|---|---|
| Phần cứng | Bơm nghẹt, dây đứt, động cơ cháy |
| Phần mềm | Máy treo, lỗi sau khi cập nhật, mất kết nối Wi-Fi do cài đặt |
| Kết hợp cả hai | Cảm biến hỏng làm chương trình chạy sai |
| Chưa rõ **[ĐOÁN]** | Chưa đủ dấu hiệu, kính hỏi thêm hoặc đề nghị kiểm tra bước tiếp theo |

**Xong bước này khi** (các con số là **[ĐOÁN]**):

- Đúng thương hiệu ít nhất 9 trên 10 lần, và đúng đời máy ít nhất 9 trên 10 lần khi nhìn rõ nhãn.
- Nêu được dấu hiệu khi vận hành, thương tổn nhìn thấy, và loại hỏng: phần cứng, phần mềm hoặc cả hai.
- Kết quả hiện trước mắt trong vòng 10 giây.
- Khi không chắc, kính nói rõ và hỏi thêm thay vì đoán.
- **An toàn:** nhắc ngắt điện, nước hoặc gas và đo lại cho chắc trước khi tháo máy. Với phần điện áp cao, đường gas hoặc môi chất lạnh, kính cảnh báo rõ và nhắc rằng việc đó có thể cần chứng chỉ riêng.

Đích đến là mọi thiết bị trong nhà. Để thử sớm, nên bắt đầu với vài loại phổ biến như máy giặt, tủ lạnh và máy lạnh, rồi thêm dần **[ĐOÁN]**.

## Bước hai: phỏng đoán nguyên nhân

Sau khi có lời khách kể, hiện trạng và số đo, phần mềm tự tìm trong cơ sở dữ liệu, phỏng đoán máy hỏng do đâu và ghi mỗi nguyên nhân bao nhiêu phần trăm. Phần mềm xét ba nhóm:

| Nhóm | Ví dụ thông tin cần xét **[ĐOÁN]** |
|---|---|
| Tình trạng vận hành | Mã lỗi, tiếng động, dòng điện, bước máy dừng lại |
| Cách sử dụng | Tuổi máy, tần suất dùng, quá tải, lần vệ sinh gần nhất |
| Môi trường | Độ ẩm, bụi, nguồn điện chập chờn, nước cứng, cách lắp đặt |

Ví dụ với máy giặt không xả nước (**số phần trăm chỉ để minh họa**): nghẹt lưới lọc bơm xả 55%, bơm xả hỏng 25%, ống xả bị gập 15%, nguyên nhân khác 5%.

**Xong bước này khi** **[ĐOÁN]**:

- Các nguyên nhân được xếp từ cao xuống thấp, tổng là 100%, luôn có mục "nguyên nhân khác".
- Mỗi nguyên nhân kèm lý do và cách kiểm tra để xác nhận hoặc loại trừ. Phần trăm được tính lại sau mỗi lần kiểm tra.
- Nguyên nhân đúng nằm trong ba nguyên nhân đầu ở ít nhất 8 trên 10 ca.

**Lưu ý:** phần trăm chỉ đáng tin khi có đủ ca sửa thật để đối chiếu. Vì vậy thợ cần ghi lại nguyên nhân thật sau mỗi ca. Khi dữ liệu còn ít, kính nên ghi rõ đây là ước lượng.

## Bước ba: giải pháp

**Quy tắc:** mỗi giải pháp luôn đi kèm hướng dẫn thao tác, kể cả khi thay thế. Nếu chưa có hướng dẫn cho đời máy đó, kính nói rõ thay vì tự nghĩ ra.

Với mỗi nguyên nhân có thể, bắt đầu từ phần trăm cao nhất, kính nêu giải pháp. Mỗi giải pháp gồm **[ĐOÁN danh mục]**:

- Hướng xử lý: vệ sinh, chỉnh lại, sửa hoặc thay linh kiện, cập nhật phần mềm.
- Dụng cụ, mã linh kiện, thời gian và chi phí ước tính.
- Lựa chọn khác, kể cả khi sửa không đáng so với thay máy.

## Bước bốn: bước thực hiện

Trước khi làm, kính giúp thợ soát xét: hỏng trong hoàn cảnh nào thì **sửa chữa**, hoàn cảnh nào thì **thay thế**. Sau đó kính hiện thao tác cho cách đã chọn. Thợ là người quyết định cuối cùng.

### Khi nào sửa chữa, khi nào thay thế

Các điều kiện dưới đây là đề xuất ban đầu **[ĐOÁN]**, cần thợ xem lại.

| Xét điều gì | Sửa chữa | Thay thế linh kiện |
|---|---|---|
| Mức hỏng | Nghẹt, lỏng, bẩn, lệch, tiếp xúc kém | Cháy, vỡ, kẹt cứng, ăn mòn nặng |
| Số đo | Đúng chuẩn của hãng | Sai chuẩn của hãng |
| Phần mềm | Khởi động lại, cài lại hoặc cập nhật được | Bo mạch hỏng, không nạp lại được phần mềm |
| An toàn | Sửa xong vẫn an toàn như ban đầu | Linh kiện an toàn đã hỏng: cầu chì nhiệt, van gas, dây nguồn |
| Lặp lại | Hỏng lần đầu | Đã sửa mà lỗi quay lại |
| Chi phí | Rẻ hơn thay mới rõ rệt | Công sửa gần bằng giá linh kiện mới |

Nên cân nhắc **thay cả máy** khi chi phí vượt khoảng một nửa giá máy mới, hãng không còn linh kiện, hoặc máy không còn an toàn.

### Thao tác

| Bước | Sửa chữa | Thay thế |
|---|---|---|
| 1. An toàn | Ngắt điện, nước, gas và đo lại cho chắc | Như bên trái |
| 2. Chuẩn bị | Dụng cụ, tài liệu đúng đời máy | Thêm linh kiện đúng mã, đối chiếu với linh kiện cũ |
| 3. Tháo | Mở đến chỗ hỏng | Chụp vị trí dây và ống, rồi tháo linh kiện cũ |
| 4. Xử lý | Vệ sinh, siết, hàn, chỉnh hoặc cài lại phần mềm | Lắp linh kiện mới, nối lại dây và ống như ảnh |
| 5. Kiểm tra | Đo lại, chạy thử, xem rò nước, rò điện | Như bên trái, thêm cài đặt linh kiện mới nếu hãng yêu cầu |
| 6. Ghi lại | Nguyên nhân thật và cách đã sửa | Thêm mã linh kiện và ngày thay |

Mỗi thao tác hiện trên kính gồm: việc cần làm, hình chỉ đúng vị trí, dụng cụ, và dấu hiệu cho biết đã làm đúng. Thợ nói "tiếp" để sang thao tác sau **[ĐOÁN]**.

### Ví dụ: bơm xả máy giặt

**Sửa chữa**, khi bơm chỉ nghẹt và số đo điện đúng chuẩn của hãng:

1. Ngắt điện, đo lại cho chắc, khóa vòi nước.
2. Đặt khay hứng, xả hết nước còn trong máy.
3. Mở nắp lưới lọc từ từ, lấy vật nghẹt.
4. Rửa lưới lọc, soi đèn xem khoang bơm.
5. Xoay thử cánh bơm, phải quay được.
6. Lắp lại, chạy xả, xem rò nước và nghe tiếng bơm.

**Thay thế**, khi bơm cháy, kẹt, vỡ hoặc số đo điện sai chuẩn của hãng:

1. Ngắt điện, đo lại cho chắc, khóa vòi nước.
2. Đặt khay hứng, xả hết nước còn trong máy.
3. Mở tấm che đến bơm theo tài liệu của hãng.
4. Chụp ảnh vị trí dây và ống, rút giắc điện.
5. Nới kẹp, tháo ống nước khỏi bơm.
6. Tháo vít giữ, lấy bơm cũ ra.
7. So mã, điện áp và giắc của bơm mới với bơm cũ.
8. Lắp bơm mới: vít, ống, kẹp, giắc điện như ảnh.
9. Đóng máy, chạy xả, xem rò nước, ghi mã bơm.

Nếu máy chưa hết lỗi, phần mềm tính lại phần trăm và chuyển sang nguyên nhân kế tiếp.

Nội dung trên là hướng dẫn chung, **chưa được thợ kiểm tra**. Bản dùng thật phải lấy từ tài liệu của hãng cho đúng đời máy.

## Ngành y sinh: sửa thiết bị y tế và hỗ trợ bác sĩ

Hai nhánh dùng chung kính, nền tảng và bốn bước ở trên, nhưng khác người đeo, dữ liệu và mức an toàn. Chủ dự án chọn hai việc này. Chi tiết bên dưới là đề xuất **[ĐOÁN]**, chưa được bác sĩ, kỹ thuật viên hay chuyên gia pháp lý kiểm tra.

![Bản vẽ 2D: bốn bước cho nhánh sửa thiết bị y tế và nhánh hỗ trợ bác sĩ, cùng ba mức mở nhánh bác sĩ](docs/ban-ve/y-sinh-2d.svg)

![Phối cảnh 3D: một kính nhìn máy theo dõi bệnh nhân và nhìn người bệnh trên giường](docs/ban-ve/y-sinh-3d.png)

| Bước | A. Sửa thiết bị y tế | B. Hỗ trợ bác sĩ với bệnh nhân |
|---|---|---|
| Người đeo | Kỹ thuật viên thiết bị y tế | Bác sĩ |
| 1. Khám | Nghe điều dưỡng kể, nhìn máy và mã lỗi, đo bằng máy chuyên dụng | Nghe bệnh nhân kể, bác sĩ nhìn và khám, xem số đo và kết quả đã có |
| 2. Nguyên nhân | Xếp theo phần trăm khi có đủ hồ sơ sửa | Gợi ý các khả năng cần xét, kèm lý do và nguồn. Không ghi phần trăm khi chưa có thử nghiệm lâm sàng |
| 3. Giải pháp | Theo tài liệu và linh kiện hãng cho phép, sửa hay thay | Theo hướng dẫn chuyên môn, nhắc dị ứng và thuốc đang dùng |
| 4. Thực hiện | Từng thao tác, kiểm tra an toàn, ghi hồ sơ, ký rồi mới dùng lại | Bác sĩ quyết định và làm. Kính chỉ nhắc bước và ghi bệnh án khi được đồng ý |
| Dữ liệu | Tài liệu của hãng, lịch sử bảo trì, cảnh báo thu hồi | Hồ sơ bệnh án, hướng dẫn chuyên môn, thông tin thuốc |

### Quy tắc riêng của nhánh A

- Nếu máy đang gắn với bệnh nhân, báo điều dưỡng đổi máy trước, rồi mới sửa.
- Sau khi sửa phải kiểm tra an toàn điện. Chuẩn quốc tế [IEC 62353](https://webstore.iec.ch/en/publication/6913) áp dụng cho việc kiểm tra khi bảo trì và sau khi sửa thiết bị điện y tế.
- Bắt đầu với máy ít rủi ro như giường điện, máy đo huyết áp. Để máy thở và máy gây mê sau cùng.

### Nhánh B nên mở theo ba mức

| Mức | Kính làm gì | Quản lý |
|---|---|---|
| 1. Xem thông tin | Hiện hồ sơ, dị ứng, kết quả đã có, gọi chuyên gia từ xa cùng nhìn | Nhẹ nhất trong ba mức, vẫn phải hỏi cơ quan quản lý |
| 2. Gợi ý cho bác sĩ | Nêu khả năng cần xét từ hồ sơ và lời kể, kèm lý do | Có thể được miễn một phần nếu đủ điều kiện |
| 3. Camera xem người bệnh | Phân tích hình, ví dụ vết thương | Thường phải đăng ký như thiết bị y tế |

Ranh giới giữa mức 2 và mức 3 là việc phân tích hình:

- **Úc:** theo [cơ quan quản lý TGA](https://www.tga.gov.au/node/452893), phần mềm hỗ trợ quyết định chỉ được miễn đăng ký khi đủ năm điều kiện. Một điều kiện là không xử lý hình ảnh y tế hay tín hiệu từ thiết bị y tế khác. Phần mềm được miễn vẫn là thiết bị y tế, và phải báo cho TGA trong 20 ngày làm việc kể từ khi cung cấp.
- **Mỹ:** theo [bản tóm tắt hướng dẫn của FDA](https://www.dlapiper.com/en-au/insights/publications/2026/01/fda-updates-its-clinical-decision-support-and-general-wellness-guidances-key-points), phần mềm phân tích hình ảnh y tế không thuộc nhóm được miễn, và bác sĩ phải tự xem lại được cơ sở của gợi ý.

**Quy tắc chung:** người bệnh đồng ý trước khi ghi hình hoặc ghi âm, dữ liệu nằm trong hệ thống bệnh viện, kính lau khử khuẩn được, và bác sĩ luôn là người quyết định.

Kính thông minh đã được thử trong y khoa. [Một tổng quan năm 2023](https://medinform.jmir.org/2023/1/e44161/) gồm 21 nghiên cứu ghi nhận lợi ích rảnh tay và hội chẩn từ xa. Các hạn chế gồm pin nhanh hết khi truyền hình, hình bị lóa, mạng không ổn định và lo ngại về riêng tư.

## Câu hỏi cho chủ dự án

1. Bạn đã có tài liệu kỹ thuật, ảnh nhãn máy hoặc hồ sơ các ca sửa trước đây chưa?
2. Tên riêng của kính là gì?
3. Ngành y sinh dùng ở nước nào trước? Quy định của mỗi nước khác nhau.
4. Bạn có thể gửi bản đề án ban đầu không, để đối chiếu với bản mô tả này?
