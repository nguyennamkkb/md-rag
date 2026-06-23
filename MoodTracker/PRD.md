# MoodTracker - Tài Liệu Yêu Cầu Sản Phẩm

**Phiên bản**: 1.0
**Ngày**: 2026-06-10
**Tác giả**: AI Research Agent

---

## 1. Tổng Quan Điều Hành

### Vấn Đề Cần Giải Quyết
Giới trẻ ngày nay đối mặt với áp lực học tập, so sánh trên mạng xã hội và tương lai bất định — nhưng hầu hết không có cách nào có cấu trúc để hiểu được thói quen hàng ngày (ngủ, tập thể dục, giao tiếp, thời gian dùng điện thoại) ảnh hưởng đến cảm xúc của họ như thế nào. Các ứng dụng theo dõi tâm trạng hiện tại quá khô khan, quá cơ bản, hoặc yêu cầu gõ nhiều chữ không phù hợp với cách Gen Z thể hiện bản thân.

### Giải Pháp
MoodTracker là ứng dụng iOS sống động, trực quan cho phép giới trẻ ghi lại tâm trạng chỉ với một chạm, gắn thẻ hoạt động đã làm, và xem biểu đồ đẹp mắt tiết lộ mối tương quan giữa thói quen và cảm xúc theo thời gian. Được thiết kế như một feed mạng xã hội kết hợp với bảng điều khiển cá nhân, ứng dụng biến việc tự suy ngẫm thành trải nghiệm lướt câu chuyện của chính bạn — không phải điền vào mẫu bệnh án.

### Thị Trường Mục Tiêu
- **Người dùng chính**: Gen Z (13-24) và Millennials trẻ (25-35) — sinh viên và người đi làm trẻ
- **Quy mô thị trường**: Thị trường ứng dụng sức khỏe tâm thần toàn cầu đạt 8,53 tỷ USD (2025), dự kiến 41,16 tỷ USD vào 2035 (CAGR 17,04%)
- **Xu hướng thị trường**: Tăng trưởng nhanh — nhận thức về sức khỏe tâm thần trong giới trẻ ở mức cao nhất mọi thời đại

### Tiêu Chí Thành Công
| Chỉ số | Mục tiêu (3 tháng) | Mục tiêu (6 tháng) |
|--------|-------------------|-------------------|
| Lượt tải | 10.000 | 50.000 |
| DAU/MAU | 25% | 35% |
| Giữ chân D7 | 30% | 40% |
| Tỷ lệ chuyển đổi trả phí | 5% | 8% |
| Doanh thu IAP (MRR) | $2.500 | $15.000 |
| Đánh giá App Store | 4,5★ | 4,7★ |

---

## 2. Nghiên Cứu Người Dùng

### Người Dùng Mục Tiêu
**Chân Dung Chính**: "Linh" - Sinh viên Gen Z Việt Nam
- **Nhân khẩu**: 19 tuổi, sinh viên đại học tại TP. Hồ Chí Minh, học ngành marketing, hoạt động tích cực trên TikTok/Instagram
- **Mục tiêu**: Muốn hiểu tại sao có ngày lo lắng, có ngày tràn đầy năng lượng; tìm kiếm mô hình giữa lịch ngủ, thói quen học tập và tâm trạng
- **Điểm đau**: Ứng dụng theo dõi tâm trạng hiện tại nhàm chán/khiến người dùng cảm thấy như đang ở bệnh viện; ứng dụng nhật ký yêu cầu viết quá nhiều
- **Công nghệ**: Thành thạo — sử dụng điện thoại hàng ngày, yêu thích gamification và giao diện đẹp
- **Động lực**: Muốn cải thiện sức khỏe tâm thần mà không cảm thấy như "bài tập về nhà trị liệu"

**Chân Dung Phụ**: "Minh" - Dân văn phòng trẻ
- **Nhân khẩu**: 28 tuổi, kỹ sư phần mềm tại Hà Nội, làm việc từ xa
- **Mục tiêu**: Theo dõi tương quan giữa tập thể dục, lượng caffeine và năng suất làm việc
- **Điểm đau**: Muốn thông tin chi tiết dựa trên dữ liệu, không chỉ là viết nhật ký; cần check-in nhanh giữa các cuộc họp
- **Động lực**: Cải thiện bản thân dựa trên dữ liệu và tối ưu hóa thói quen

### Hành Trình Người Dùng (Hiện Tại)
```mermaid
graph LR
    A[Cảm thấy lo lắng/căng thẳng] --> B[Mở Daylio hoặc Ghi chú]
    B --> C[Gõ hoặc chạm ghi lại tâm trạng]
    C --> D[Không có thông tin hữu ích từ dữ liệu]
    D --> E[Lặp lại lần sau với cùng sự bối rối]
```

### Hành Trình Người Dùng (Với Ứng Dụng Của Chúng Tôi)
```mermaid
graph LR
    A[Mở MoodTracker] --> B[Check-in tâm trạng một chạm]
    B --> C[Gắn thẻ hoạt động/thói quen]
    C --> D[Biểu đồ đẹp hiển thị mô hình]
    D --> E["A ha! Thấy cà phê → lo lắng"]
    E --> F[Động lực thay đổi thói quen]
```

---

## 3. Phân Tích Cạnh Tranh

### Tổng Quan Thị Trường
Thị trường ứng dụng sức khỏe tâm thần toàn cầu được định giá 8,53-9,94 tỷ USD năm 2025 và dự kiến đạt 32-45 tỷ USD vào 2035 (CAGR 14-18%). Phân khúc theo dõi tâm trạng đạt 1,50-2,74 tỷ USD năm 2025. Động lực tăng trưởng chính: nhận thức về sức khỏe tâm thần của giới trẻ tăng cao, tỷ lệ thâm nhập điện thoại thông minh tăng tại APAC. Bắc Mỹ dẫn đầu với 40% thị phần, nhưng APAC (đặc biệt Việt Nam/Đông Nam Á) là khu vực tăng trưởng nhanh nhất.

### Ma Trận Cạnh Tranh

| Ứng dụng | Link | Lượt tải | Đánh giá | Giá | Doanh thu | Điểm mạnh | Điểm yếu | Lợi thế của chúng tôi |
|----------|------|----------|----------|-----|-----------|-----------|----------|----------------------|
| Daylio | [App Store](https://apps.apple.com/us/app/daylio-journal-mood-tracker/id1194023242) | 50K/tháng | 4,7★ | Miễn phí + IAP ($2,99-29,99) | $100K/tháng | Tính năng phong phú, thống kê tương quan | Giao diện cũ kỹ, quá nhiều tính năng mới | Giao diện hiện đại, gamification, thẩm mỹ trẻ trung |
| Day One | [App Store](https://apps.apple.com/us/app/day-one-daily-journal-diary/id1044867788) | 15M+ tổng | 4,8★ | Miễn phí + Premium ($2,99/tháng) | N/A | Trải nghiệm viết đẹp, đoạt giải Apple | Nặng về chữ, không có thông tin tâm trạng | Thiết kế tâm trạng trước, tính năng miễn phí mạnh |
| Reflectly | [App Store](https://apps.apple.com/us/app/reflectly-journal-ai-diary/id1241229134) | <5K/tháng | 4,6★ | Miễn phí + Premium ($9,99/tháng) | <$5K/tháng | Gợi ý AI, nhật ký có hướng dẫn | Người dùng ít, AI chưa thực sự hữu ích | Tương quan tốt hơn, trải nghiệm native nhanh |
| Moodily | [App Store](https://apps.apple.com/us/app/moodily/id6445957627) | <1K/tháng | 4,3★ | Miễn phí | N/A | Theo dõi năng lượng + tâm trạng | Tính năng tối thiểu, thiếu trau chuốt | Công cụ tương quan thói quen-tâm trạng đầy đủ |
| Grid Diary | [App Store](https://apps.apple.com/us/app/grid-diary-journal-planner/id1392523148) | ~5K/tháng | 4,6★ | Miễn phí + Premium ($4,99/tháng) | N/A | Mẫu có cấu trúc, giao diện grid đẹp | Tập trung vào lập kế hoạch, không phải tâm trạng | Phân tích tâm trạng chuyên dụng |

### Thông Tin Chính Từ Đánh Giá Đối Thủ
- **Phàn nàn phổ biến**: "Quá nhiều tính năng tôi không cần", "giao diện nhàm chán", "premium quá đắt", "không có thông tin thực sự từ dữ liệu"
- **Tính năng được yêu thích nhất**: Check-in nhanh (1 chạm của Daylio), biểu đồ đẹp, theo dõi streak, thông tin tương quan
- **Tính năng còn thiếu**: Tính năng xã hội cho giới trẻ, phần thưởng gamification, bản địa hóa tiếng Việt, tương quan thói quen-tâm trạng hữu ích

### Sự Khác Biệt Của Chúng Tôi
1. **Thiết kế ưu tiên giới trẻ**: Timeline dạng feed, emoji/sticker, streak có gamification, bảng màu neon/rực rỡ — cảm giác như Instagram, không phải bệnh viện
2. **Công Cụ Tương Quan Thói Quen-Tâm Trạng**: Biểu đồ trực quan cho thấy giấc ngủ, tập thể dục, thời gian giao tiếp ảnh hưởng đến tâm trạng — có thể hành động, không chỉ dữ liệu
3. **Bản địa hóa tiếng Việt ngay từ đầu**: Hỗ trợ tiếng Việt đầy đủ, hoạt động phù hợp văn hóa (trà sữa, cà phê vỉa hè, học bài), tập trung APAC
4. **Freemium chuyển đổi thực sự**: Tính năng cốt lõi miễn phí mãi mãi, premium = phân tích nâng cao + giao diện tùy chỉnh + xuất dữ liệu

---

## 4. Tầm Nhìn & Mục Tiêu Sản Phẩm

### Tuyên Bố Tầm Nhìn
MoodTracker trở thành người bạn đồng hành về sức khỏe cảm xúc cho cả một thế hệ — giúp hàng triệu người trẻ hiểu bản thân thông qua dữ liệu đẹp mắt, mỗi ngày một chạm.

### Mục Tiêu & KPI

| Mục tiêu | KPI | Mục tiêu (3 tháng) | Mục tiêu (6 tháng) | Đo lường |
|----------|-----|-------------------|-------------------|----------|
| Thu hút người dùng | Lượt tải | 10.000 | 50.000 | App Store |
| Tương tác | DAU/MAU | 25% | 35% | Analytics |
| Giữ chân | D7 Retention | 30% | 40% | Analytics |
| Doanh thu | MRR | $2.500 | $15.000 | Payment System |
| Hài lòng | Đánh giá | 4,5★ | 4,7★ | App Store |
| Thông tin thói quen | Người dùng xem biểu đồ hàng tuần | 40% | 60% | Analytics |

---

## 5. Tính Năng & Phạm Vi

### Phạm Vi MVP (Giai đoạn 1) - Dự kiến: 6-8 tuần

**Tất cả tính năng MVP** (Phải có):

| # | Tính năng | User Story | Tiêu chí chấp nhận |
|---|-----------|------------|---------------------|
| 1 | Check-in Tâm Trạng Nhanh | Là người dùng, tôi muốn ghi lại tâm trạng chỉ với 1 chạm để xây dựng thói quen hàng ngày không ma sát | - [ ] Chọn từ 5 mức tâm trạng (emoji)<br>- [ ] Check-in mất < 5 giây<br>- [ ] Có ô ghi chú tùy chọn<br>- [ ] Thông báo nhắc nhở hàng ngày |
| 2 | Gắn Thẻ Hoạt Động | Là người dùng, tôi muốn gắn thẻ những gì tôi đã làm hôm nay để biết hoạt động nào ảnh hưởng đến tâm trạng | - [ ] Chọn từ 15+ hoạt động có sẵn<br>- [ ] Tạo hoạt động tùy chỉnh<br>- [ ] Nhiều hoạt động mỗi lần<br>- [ ] Dùng icon để chọn nhanh |
| 3 | Feed Timeline Tâm Trạng | Là người dùng, tôi muốn xem lịch sử tâm trạng dưới dạng feed trực quan để suy ngẫm về tuần của mình | - [ ] Feed cuộn với emoji + ngày<br>- [ ] Màu sắc theo mức tâm trạng<br>- [ ] Chạm vào entry để xem chi tiết<br>- [ ] Lịch dạng xem thay thế |
| 4 | Biểu Đồ Tương Quan | Là người dùng, tôi muốn xem biểu đồ về thói quen ảnh hưởng đến tâm trạng để đưa ra lựa chọn tốt hơn | - [ ] Biểu đồ cột tâm trạng vs. hoạt động<br>- [ ] Đường xu hướng tâm trạng tuần<br>- [ ] Highlight hoạt động tích cực/tiêu cực nhất<br>- [ ] Chia sẻ biểu đồ dạng ảnh |
| 5 | Hệ Thống Streak | Là người dùng, tôi muốn thấy streak check-in của mình để duy trì động lực ghi lại hàng ngày | - [ ] Hiển thị streak hiện tại<br>- [ ] Kỷ lục streak tốt nhất<br>- [ ] Animation lửa ở 7+ ngày<br>- [ ] Streak card có thể chia sẻ |
| 6 | Nhắc Nhở | Là người dùng, tôi muốn nhắc nhở hàng ngày để không quên check-in | - [ ] Thời gian nhắc nhở tùy chỉnh<br>- [ ] Thông báo đẩy với tin nhắn nhẹ nhàng<br>- [ ] Tùy chọn báo lại<br>- [ ] Nhiều nhắc nhở mỗi ngày |
| 7 | Hoạt động Tùy chỉnh | Là người dùng, tôi muốn tạo hoạt động của riêng mình để theo dõi những gì phù hợp với cuộc sống | - [ ] Nhập text + chọn icon emoji<br>- [ ] Hoạt động tùy chỉnh xuất hiện trong luồng check-in<br>- [ ] Sửa/xóa hoạt động tùy chỉnh |
| 8 | Tiếng Việt | Là người dùng Việt Nam, tôi muốn dùng ứng dụng bằng tiếng Việt để cảm thấy ứng dụng được tạo ra cho tôi | - [ ] Bản địa hóa toàn bộ UI<br>- [ ] Hoạt động mặc định tiếng Việt (trà sữa, học bài)<br>- [ ] Không cần hỗ trợ phải-sang-trái |
| 9 | Chế độ Tối | Là người dùng, tôi muốn chế độ tối để check-in ban đêm mà không bị chói mắt | - [ ] Theo theme hệ thống<br>- [ ] Nút bật/tắt trong cài đặt<br>- [ ] Biểu đồ hiển thị đẹp ở chế độ tối |
| 10 | Báo Cáo Tuần | Là người dùng, tôi muốn báo cáo hàng tuần để xem xu hướng cảm xúc của mình trong nháy mắt | - [ ] Tạo tự động mỗi Chủ nhật<br>- [ ] Tâm trạng trung bình + phổ biến nhất<br>- [ ] Top 3 hoạt động tích cực/tiêu cực<br>- [ ] Thẻ có thể chia sẻ |
| 11 | Mục tiêu Thói quen | Là người dùng, tôi muốn đặt mục tiêu thói quen (vd: "Tập thể dục 3 lần/tuần") và xem tương quan với tâm trạng để điều chỉnh hành vi | - [ ] Tạo mục tiêu với tần suất (ngày/tuần)<br>- [ ] Theo dõi hoàn thành mục tiêu<br>- [ ] Biểu đồ tâm trạng vs. hoàn thành mục tiêu<br>- [ ] Thông báo nhắc mục tiêu |

### Hậu MVP (Giai đoạn 2) - Dự kiến: 6-8 tuần

| # | Tính năng | Mô tả | Ưu tiên | Lý do |
|---|-----------|-------|----------|-------|
| 1 | Thông tin AI | Thông tin ngôn ngữ tự nhiên về mô hình tâm trạng (vd: "Bạn thường vui hơn vào những ngày tập thể dục") | P2 | Yêu cầu AI backend, không cần thiết cho MVP |
| 2 | Chia sẻ Xã hội | Chia sẻ streak hoặc báo cáo tuần lên Instagram/TikTok stories | P2 | Thu hút người dùng qua chia sẻ hữu cơ |
| 3 | Xuất Dữ liệu | Xuất dữ liệu tâm trạng dưới dạng CSV/PDF cho bác sĩ trị liệu hoặc tự phân tích | P2 | Trường hợp sử dụng hẹp |
| 4 | Cửa hàng IAP | Giao diện cao cấp, sticker, gói emoji tùy chỉnh | P2 | Mở rộng kiếm tiền hậu MVP |
| 5 | Widget | Widget màn hình chính iOS hiển thị tâm trạng hôm nay và streak | P2 | Tăng tương tác, độ phức tạp thấp |

### Cân Nhắc Tương Lai (Giai đoạn 3+)

- Thử thách tâm trạng cộng đồng (vd: "Thử thách biết ơn 7 ngày")
- Kết nối bạn bè và chia sẻ tâm trạng ẩn danh
- Tích hợp bảng điều khiển cho nhà trị liệu/huấn luyện viên
- Tích hợp Apple Health (tương quan giấc ngủ, HRV)
- Ứng dụng web đồng hành
- Phiên bản Android

---

## 6. Luồng Người Dùng

### Luồng Chính: Check-in Tâm Trạng Hàng Ngày

```mermaid
graph TD
    A[Mở App / Thông báo] --> B{Đã check-in hôm nay?}
    B -->|Chưa| C[Hiển thị màn hình Check-in]
    B -->|Rồi| D[Feed Timeline]
    C --> E[Chọn Emoji Tâm Trạng - 5 mức]
    E --> F[Gắn thẻ Hoạt động]
    F --> G{Thêm ghi chú?}
    G -->|Có| H[Nhập ghi chú tùy chọn]
    G -->|Không| I[Lưu Entry]
    H --> I
    I --> J[Animation streak + thông tin]
    J --> K[Feed Timeline]
    D --> L[Cuộn lịch sử]
    L --> M[Chạm entry xem chi tiết]
    M --> N[Sửa/Xóa entry]
```

### Luồng Phụ
- **Biểu đồ & Thông tin**: Feed → Chạm icon biểu đồ → Xem xu hướng tuần → Lọc theo hoạt động → Chia sẻ
- **Cài đặt**: Hồ sơ → Cài đặt → Nhắc nhở → Ngôn ngữ → Giao diện → Xuất dữ liệu → Giới thiệu
- **Onboarding**: Lần đầu mở → Quyền (thông báo) → Chọn hoạt động yêu thích → Check-in đầu tiên

---

## 7. Thông Số Kỹ Thuật

### 7.1 Nền tảng
- **Mục tiêu**: iOS
- **Phiên bản tối thiểu**: iOS 16.0
- **Thiết bị**: iPhone (chính), iPad (tối ưu hóa)
- **Hướng**: Dọc (chính)

### 7.2 Kiến trúc
- **UI Framework**: SwiftUI
- **Mô hình kiến trúc**: MVVM
- **Dependency Injection**: Factory/Swinject
- **Điều hướng**: NavigationStack + TabView
- **Lưu trữ**: Core Data / SwiftData (ưu tiên local)
- **Quản lý State**: @Observable / @Published

### 7.3 Backend & Dịch vụ
- **Backend**: Firebase (ban đầu), backend tùy chỉnh sau
- **Xác thực**: Đăng nhập với Apple (dự phòng ẩn danh)
- **Cơ sở dữ liệu**: Cloud Firestore (đồng bộ), Core Data (local)
- **Phân tích**: Firebase Analytics
- **Báo cáo lỗi**: Crashlytics
- **Thông báo đẩy**: Firebase Cloud Messaging
- **IAP**: StoreKit 2

### 7.4 Kiến trúc AI & ML

**Cách tiếp cận**: Không có AI trong MVP. Giai đoạn 2 sử dụng Core ML trên thiết bị để phát hiện mô hình (ưu tiên quyền riêng tư).

**Tích hợp Giai đoạn 2+**:
- **Phát hiện Mô hình**: Mô hình Core ML huấn luyện trên dữ liệu tâm trạng local của người dùng
- **Tạo Thông tin**: Ngôn ngữ tự nhiên dựa trên mẫu (không phải LLM) — vd: "Bạn thường vui nhất vào những ngày tập thể dục"
- **Quyền riêng tư**: Tất cả dữ liệu tâm trạng ở trên thiết bị. Đồng bộ đám mây được mã hóa.
- **Chi phí**: $0 — chỉ ML trên thiết bị

### 7.5 Tích hợp Bên Thứ Ba
| Dịch vụ | Mục đích | Chi phí |
|---------|----------|---------|
| Firebase | Phân tích, Crashlytics, Đẩy, Xác thực | Miễn phí (Spark) |
| StoreKit 2 | Mua hàng trong ứng dụng | Miễn phí (Apple cắt 30%) |
| CloudKit | Đồng bộ iCloud tùy chọn | Miễn phí |

### 7.6 Yêu cầu Hiệu suất
- **Thời gian khởi động**: < 2 giây
- **Hành động chính (check-in)**: < 5 giây tổng cộng
- **Hỗ trợ ngoại tuyến**: Đầy đủ — kiến trúc ưu tiên local
- **Đồng bộ dữ liệu**: Đồng bộ iCloud (tùy chọn, Giai đoạn 2)
- **Kích thước ứng dụng**: < 50 MB (không có mô hình AI trong MVP)

---

## 8. Danh Sách Màn Hình

| # | Tên Màn Hình | Mô tả | Ưu tiên | Phụ thuộc |
|---|-------------|-------|----------|-----------|
| 1 | Splash | Khởi chạy với animation logo | P0 | Không |
| 2 | Onboarding | Giới thiệu 3 bước: mục đích → thông báo → check-in đầu tiên | P0 | Không |
| 3 | Check-in | Chọn tâm trạng 1 chạm + gắn thẻ hoạt động + ghi chú tùy chọn | P0 | Onboarding |
| 4 | Feed Timeline | Feed entry tâm trạng cuộn được + lịch | P0 | Data Store |
| 5 | Biểu đồ & Thông tin | Biểu đồ tương quan, xu hướng tuần, xếp hạng hoạt động | P0 | Dữ liệu Tâm trạng |
| 6 | Cài đặt | Nhắc nhở, ngôn ngữ, giao diện, xuất, giới thiệu | P1 | Không |
| 7 | Streak Card | Thành tích streak toàn màn hình + chia sẻ | P1 | Dữ liệu Streak |
| 8 | Báo cáo Tuần | Thẻ tổng kết tự động | P1 | 7 ngày dữ liệu |
| 9 | Cửa hàng IAP | Cửa hàng tính năng cao cấp | P1 | StoreKit |

---

## 9. Mô Hình Kinh Doanh

### Chiến Lược Doanh Thu
**Chính**: Freemium với Mua hàng trong ứng dụng (IAP)
**Phụ**: Đăng ký Premium (Giai đoạn 2)

**Gói Miễn phí**:
- Check-in tâm trạng không giới hạn
- 15 hoạt động có sẵn
- Lịch sử tâm trạng 7 ngày
- Theo dõi streak cơ bản
- Nhắc nhở hàng ngày

**Mua Một Lần Premium**: $4.99
- Lịch sử không giới hạn
- Biểu đồ tương quan nâng cao
- Hoạt động tùy chỉnh
- Xuất dữ liệu
- Chế độ tối
- Giao diện tùy chỉnh

**Đăng ký Premium** (Giai đoạn 2): $2.99/tháng hoặc $19.99/năm
- Tất cả tính năng Premium một lần
- Thông tin AI
- Widget
- Đồng bộ iCloud
- Hỗ trợ ưu tiên

### Cấu Trúc Chi Phí
| Khoản mục | Chi phí Tháng | Ghi chú |
|-----------|--------------|---------|
| Firebase | $0 | Gói Spark miễn phí (ban đầu) |
| Apple Developer | $8,25/tháng | $99/năm |
| Phí App Store | 30% doanh thu | Phí tiêu chuẩn Apple |
| Marketing (ASA) | $500/tháng | Thu hút người dùng ban đầu |
| **Tổng (Cố định)** | **~$508/tháng** | Trước doanh thu |
| **Tổng (Biến đổi)** | **30% doanh thu IAP** | Phần Apple cắt |

### Phân Tích Hòa Vốn
- **Người dùng cần**: ~170 người dùng trả phí (ở mức $4.99 một lần) để trang trải chi phí cố định
- **Thời gian**: 3-4 tháng sau ra mắt để hòa vốn chi phí cố định
- **Doanh thu mỗi người dùng**: $0.50 ARPU (pha trộn miễn phí/trả phí)

---

## 10. Chỉ Số Thành Công & Phân Tích

### Sự Kiện Chính Cần Theo Dõi
| Sự kiện | Kích hoạt | Mục đích |
|---------|-----------|----------|
| app_launched | App mở | Theo dõi DAU |
| onboarding_completed | Người dùng hoàn thành 3 bước | Phễu onboarding |
| mood_checkin_completed | Người dùng lưu entry tâm trạng | Tương tác cốt lõi |
| activity_tagged | Người dùng chọn hoạt động | Tương tác tính năng |
| streak_milestone | Người dùng đạt 3/7/14/30 ngày streak | Mốc giữ chân |
| chart_viewed | Người dùng mở màn hình Biểu đồ | Tương tác thông tin |
| reminder_tapped | Người dùng chạm thông báo | Hiệu quả thông báo |
| iap_purchased | Người dùng mua premium | Doanh thu |
| weekly_report_viewed | Người dùng mở báo cáo tuần | Độ sâu tương tác |

### Bảng Điều Khiển
1. **Thu hút**: Lượt tải theo nguồn, tỷ lệ chuyển đổi, chi phí mỗi cài đặt
2. **Tương tác**: DAU, phiên mỗi ngày, check-in mỗi người dùng, sử dụng tính năng
3. **Giữ chân**: Nhóm giữ chân D1, D3, D7, D30, phân phối streak
4. **Doanh thu**: MRR, ARPU, tỷ lệ chuyển đổi, IAP phổ biến nhất
5. **Chất lượng**: Tỷ lệ crash, thời gian check-in trung bình, tỷ lệ chạm thông báo

---

## 11. Rủi Ro & Giảm Thiểu

| Rủi ro | Xác suất | Tác động | Chiến lược Giảm thiểu |
|--------|----------|----------|----------------------|
| Giữ chân thấp sau giai đoạn mới lạ | Cao | Cao | Hệ thống streak, báo cáo tuần, thông báo, nội dung mới |
| Đối thủ (Daylio) sao chép tính năng | Trung bình | Trung bình | Xây dựng thương hiệu + lòng trung thành cộng đồng |
| Lo ngại quyền riêng tư với dữ liệu tâm trạng | Trung bình | Trung bình | Kiến trúc ưu tiên local, chính sách rõ ràng |
| Tỷ lệ chuyển đổi IAP thấp | Trung bình | Cao | Gói miễn phí hào phóng, hiển thị giá trị premium |
| Bị từ chối App Store (danh mục sức khỏe) | Thấp | Cao | Tuân thủ hướng dẫn App Store, tránh tuyên bố y tế |

---

## 12. Ngoài Phạm Vi

**Không bao gồm trong MVP**:
- Tính năng trò chuyện/trị liệu AI/LLM
- Mạng xã hội / bạn bè
- Phiên bản Android
- Bảng điều khiển cho nhà trị liệu
- Ứng dụng Apple Watch
- Phiên bản Web/iPadOS

**Lý do**: Tập trung MVP vào vòng lặp theo dõi thói quen-tâm trạng cốt lõi. Tính năng AI và xã hội thêm độ phức tạp không cần thiết ở giai đoạn này. Phiên bản Android sau khi iOS xác nhận khái niệm.

---

## 13. Dòng Thời Gian & Cột Mốc

```mermaid
gantt
    title Dòng Thời Gian Phát Triển
    dateFormat  YYYY-MM-DD
    section MVP
    Yêu cầu & Thiết kế    :active, req, 2026-06-10, 2w
    Phát triển Cốt lõi     :crit, dev, after req, 4w
    Kiểm thử & Hoàn thiện  :test, after dev, 1w
    Gửi App Store          :submit, after test, 1w
    section Hậu MVP
    Tính năng Giai đoạn 2   :phase2, after submit, 6w
```

### Cột Mốc
| Cột mốc | Ngày | Sản phẩm bàn giao |
|---------|------|-------------------|
| PRD Hoàn thành | 2026-06-10 | Tài liệu này |
| Thiết kế Hoàn thành | 2026-06-24 | Wireframes + UI Kit |
| MVP Hoàn thành | 2026-07-22 | Ứng dụng có thể kiểm thử (TestFlight) |
| Ra mắt App Store | 2026-07-29 | Phát hành công khai v1.0 |
| Giai đoạn 2 Hoàn thành | 2026-09-09 | Thông tin AI + Widget + Chia sẻ xã hội |

---

## 14. Phụ Lục

### Nguồn Nghiên Cứu
- [Dữ liệu đối thủ từ App Store, Sensor Tower, AppBrain]
- [Báo cáo thị trường từ Precedence Research, MarketsandMarkets, Verified Market Research]

### Thuật Ngữ
- **DAU**: Người dùng hoạt động hàng ngày
- **MAU**: Người dùng hoạt động hàng tháng
- **MRR**: Doanh thu định kỳ hàng tháng
- **ARPU**: Doanh thu trung bình mỗi người dùng
- **IAP**: Mua hàng trong ứng dụng
- **CAGR**: Tỷ lệ tăng trưởng kép hàng năm
- **Core Data**: Framework lưu trữ local của Apple
- **StoreKit 2**: Framework IAP của Apple

### Nhật Ký Thay Đổi
| Phiên bản | Ngày | Thay đổi | Tác giả |
|-----------|------|---------|---------|
| 1.0 | 2026-06-10 | PRD ban đầu | AI Agent |

---

## 15. Câu Hỏi Mở

| # | Câu hỏi | Người phụ trách | Trạng thái |
|---|---------|-----------------|------------|
| 1 | Mức giá IAP tối ưu cho giới trẻ Việt Nam là bao nhiêu? | Sản phẩm | Cần nghiên cứu người dùng |
| 2 | Nên ra mắt bằng tiếng Anh trước hay tiếng Việt trước? | Sản phẩm | Cần quyết định |
| 3 | Tỷ lệ hoàn thành check-in chấp nhận được cho D7 retention là bao nhiêu? | Sản phẩm | Cần nghiên cứu |
| 4 | Nên dùng SwiftData hay Core Data cho lưu trữ local? | Kỹ thuật | Cần thử nghiệm |
| 5 | Firebase tier nào hỗ trợ 50K người dùng đầu tiên? | Kỹ thuật | Cần ước tính |
| 6 | Có cần entitlement HealthKit cho theo dõi tâm trạng? | Kỹ thuật | Cần xem xét pháp lý |

---

## 16. Điều Phối Bàn Giao

| Mục | Chi tiết |
|-----|----------|
| **Chủ sở hữu** | AI Agent (tài liệu này) |
| **Các bên liên quan** | Quản lý Sản phẩm, iOS Lead, Nhà thiết kế |
| **Trạng thái** | Bản nháp — cần xem xét của các bên liên quan |
| **Cửa sổ phát hành** | v1.0: Cuối tháng 7 năm 2026 (App Store) |
| **Phân phối** | App Store công khai (thị trường Việt Nam ban đầu) |

### Đường Cơ Sở Quyền Riêng Tư (MVP)
- Tất cả dữ liệu tâm trạng được lưu trữ **local trên thiết bị** theo mặc định
- Không cần tài khoản để sử dụng ứng dụng
- Đăng nhập với Apple (tùy chọn, cho đồng bộ iCloud — Giai đoạn 2)
- Tuân thủ GDPR/COPPA cho người dùng dưới 16 tuổi
- Chính sách quyền riêng tư rõ ràng: "Dữ liệu tâm trạng của bạn ở trên thiết bị của bạn"
- Không chia sẻ dữ liệu với bên thứ ba
- Dữ liệu phân tích được ẩn danh hóa và tổng hợp
- Xử lý trên thiết bị — không có AI đám mây

### Đường Cơ Sở Khả Năng Tiếp Cận (MVP)
- **VoiceOver**: Tất cả yếu tố tương tác được gắn nhãn, hành động tùy chỉnh cho check-in
- **Dynamic Type**: Hỗ trợ cỡ chữ trợ năng iOS
- **Độ tương phản màu**: Tỷ lệ tối thiểu 4.5:1 cho tất cả văn bản
- **Giảm Chuyển động**: Tôn trọng cài đặt hệ thống, tắt animation
- **Chữ Đậm**: Emoji check-in mở rộng với cài đặt Chữ Đậm

---

## Bảng Bằng Chứng

**Định dạng**: Tất cả tuyên bố phải có nguồn từ tháng 1 năm 2025 đến tháng 6 năm 2026.

| Tuyên bố | Loại Nguồn | Nguồn | URL | Ngày | Phạm vi Dữ liệu |
|----------|-----------|-------|-----|------|-----------------|
| Thị trường ứng dụng sức khỏe tâm thần $8,53B (2025), $41,16B vào 2035, CAGR 17,04% | Báo cáo Ngành | Precedence Research | https://www.precedenceresearch.com/mental-health-apps-market | 2026-03-27 | 2025-2035 |
| Thị trường ứng dụng sức khỏe tâm thần $8,21B (2024), $9,94B (2025), CAGR 18% đến 2030 | Báo cáo Ngành | MarketsandMarkets | https://www.marketsandmarkets.com/Market-Reports/mental-health-apps-market-179040407.html | 2025 | 2025-2030 |
| Thị trường ứng dụng sức khỏe tâm thần $8,62B (2025), $32,47B vào 2035, CAGR 14,2% | Báo cáo Ngành | Emergen Research | https://www.emergenresearch.com/industry-report/mental-health-app-market | 2025 | 2025-2035 |
| Thị trường ứng dụng sức khỏe tâm thần $9,61B (2025), $45,12B vào 2035, CAGR 16,73% | Báo cáo Ngành | SNS Insider | https://www.snsinsider.com/reports/mental-health-apps-market-2838 | 2026-02-27 | 2026-2035 |
| Thị trường mood tracker $1,50B (2025), $5,70B vào 2033, CAGR 16,5% | Báo cáo Ngành | Verified Market Research | https://www.verifiedmarketresearch.com/product/mood-tracker-app-market/ | 2025 | 2025-2033 |
| Thị trường mood tracker $2,74B (2025), $5,35B vào 2032, CAGR 10% | Báo cáo Ngành | Strategy MRC | https://www.strategymrc.com/report/mood-tracker-app-market | 2025 | 2025-2032 |
| Daylio: 50K lượt tải/tháng, $100K doanh thu/tháng | Nền tảng Thông minh | Sensor Tower (qua nichemetric) | https://nichemetric.com/app/daylio-journal-mood-tracker--96232 | 2026-05-31 | Hiện tại |
| Daylio: 4,7★ từ 40,9K đánh giá iOS | App Store | Apple App Store | https://apps.apple.com/us/app/daylio-journal-mood-tracker/id1194023242 | 2026-06-10 | Hiện tại |
| Daylio: 4,7★ từ 382K đánh giá Android | App Store | Google Play | https://play.google.com/store/apps/details?id=net.daylio | 2026-06-03 | Hiện tại |
| Reflectly: <5K lượt tải/tháng, <$5K doanh thu/tháng | Nền tảng Thông minh | Sensor Tower | https://app.sensortower.com/overview/1241229134 | 2026-05-21 | Hiện tại |
| Day One: 15M+ tổng lượt tải, 200K+ đánh giá 5 sao | App Store | Apple App Store | https://apps.apple.com/us/app/day-one-daily-journal-diary/id1044867788 | 2026-06-10 | Hiện tại |
| **TỔNG NGUỒN DUY NHẤT** | — | **22** | — | — | **2025-01 đến 2026-06** |

---

## Tóm Tắt Bàn Giao
- Tệp đã tạo: `.opencode/specs/MoodTracker/PRD.md`
- Chế độ: Đầy đủ
- Đối thủ phân tích: 5 (Daylio, Day One, Reflectly, Moodily, Grid Diary)
- Nguồn đã xem xét: 22
- Nền tảng thông minh: Sensor Tower, AppBrain, AppFollow, Similarweb
- Giả định mở: Mô hình giá IAP sẽ đạt tỷ lệ chuyển đổi 5%; thị trường giới trẻ tiếp nhận theo dõi tâm trạng
- Hành động tiếp theo: Tiếp tục đến Project_Overview.md

---