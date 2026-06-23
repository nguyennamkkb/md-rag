# MoodTracker - Tổng Quan Dự Án

## 0. Tham Chiếu PRD

- **Nguồn PRD**: `.opencode/specs/MoodTracker/PRD.md`
- **Chính Sách Tham Chiếu**: Chiến lược sản phẩm, bối cảnh thị trường và phân tích đối thủ được định nghĩa trong PRD, không sao chép tại đây.
- **Ảnh Chụp Sử Dụng**: PRD v1.0 (2026-06-10)

## 1. Giới Thiệu

### 1.1 Vấn Đề Cần Giải Quyết
Giới trẻ Việt Nam (Gen Z và Millennials trẻ) thiếu một công cụ đơn giản, trực quan để hiểu mối tương quan giữa thói quen hàng ngày và cảm xúc của họ. Các ứng dụng hiện tại quá khô khan, quá nặng về chữ, hoặc không đưa ra được thông tin hữu ích — dẫn đến người dùng bỏ cuộc sau vài ngày.

### 1.2 Giải Pháp Tổng Quan
MoodTracker là ứng dụng iOS theo dõi tâm trạng dành riêng cho giới trẻ, với thiết kế feed-style quen thuộc như mạng xã hội. Người dùng check-in tâm trạng chỉ với một chạm, gắn thẻ hoạt động, và xem biểu đồ tương quan đẹp mắt — giúp họ hiểu bản thân qua dữ liệu, mỗi ngày một lần.

### 1.3 Mục Tiêu Kinh Doanh
1. Đạt 10.000 lượt tải trong 3 tháng đầu, 50.000 trong 6 tháng
2. Tỷ lệ giữ chân D7 đạt 30% (3 tháng) và 40% (6 tháng)
3. Doanh thu IAP (MRR) đạt $2.500 trong 3 tháng, $15.000 trong 6 tháng

## 2. Người Dùng Mục Tiêu

### 2.1 Chân Dung Người Dùng Chính

#### Persona 1: Linh - Sinh viên Gen Z
- **Nhân khẩu**: 19 tuổi, sinh viên TP. HCM, dùng TikTok/Instagram hàng ngày
- **Mục tiêu**: Hiểu tại sao có ngày vui, có ngày mệt mỏi; muốn thấy mô hình giữa ngủ, học, chơi và tâm trạng
- **Điểm đau**: App tâm trạng hiện tại như "bài tập về nhà", không có thông tin hữu ích
- **Bối cảnh sử dụng**: Check-in nhanh trước khi ngủ, lướt feed trong giờ giải lao

#### Persona 2: Minh - Dân văn phòng
- **Nhân khẩu**: 28 tuổi, kỹ sư phần mềm Hà Nội, làm remote
- **Mục tiêu**: Tối ưu hóa thói quen (tập thể dục, caffeine) để cải thiện năng suất và tâm trạng
- **Điểm đau**: Cần dữ liệu, không chỉ cảm xúc; muốn check-in nhanh giữa meeting
- **Bối cảnh sử dụng**: Check-in sau mỗi hoạt động chính, xem biểu đồ cuối tuần

### 2.2 Người Dùng Phụ
- Chuyên gia sức khỏe tâm thần / nhà trị liệu (xem dữ liệu client — Giai đoạn 3+)
- Phụ huynh (theo dõi con em — cần cân nhắc quyền riêng tư)

## 3. Kiến Trúc Cao Cấp

### 3.1 Công Nghệ

#### Frontend
- **Nền tảng**: iOS (SwiftUI)
- **Phiên bản tối thiểu**: iOS 16.0
- **Mô hình kiến trúc**: MVVM
- **Quản lý State**: @Observable / @Published (iOS 17+), ObservableObject (iOS 16)
- **Điều hướng**: NavigationStack + TabView
- **Lưu trữ local**: Core Data / SwiftData

#### Backend
- **Backend**: Firebase (ban đầu)
- **Xác thực**: Sign in with Apple (dự phòng ẩn danh)
- **Cơ sở dữ liệu đám mây**: Cloud Firestore
- **Phân tích**: Firebase Analytics
- **Crash Reporting**: Crashlytics
- **Push Notification**: Firebase Cloud Messaging

#### Dịch vụ Bên Thứ Ba
| Dịch vụ | Mục đích | Chi phí |
|---------|----------|---------|
| Firebase | Analytics, Crashlytics, Push, Auth | Miễn phí (Spark) |
| StoreKit 2 | In-App Purchases | Miễn phí (Apple cắt 30%) |
| CloudKit | Đồng bộ iCloud (Giai đoạn 2) | Miễn phí |

### 3.2 Sơ Đồ Kiến Trúc Hệ Thống

```
┌──────────────────────────────────────────────────┐
│               iOS App (SwiftUI)                  │
│  ┌──────────────────────────────────────────┐   │
│  │  Presentation Layer (Views)              │   │
│  │  - Splash, Onboarding, Check-in, Feed    │   │
│  │  - Charts, Settings, Streak Card         │   │
│  └──────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────┐   │
│  │  Business Logic (ViewModels)             │   │
│  │  - MoodCheckinViewModel                  │   │
│  │  - FeedViewModel                         │   │
│  │  - ChartViewModel                        │   │
│  │  - StreakViewModel                       │   │
│  │  - SettingsViewModel                     │   │
│  └──────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────┐   │
│  │  Data Layer (Services + Repositories)    │   │
│  │  - MoodRepository (Core Data)            │   │
│  │  - ActivityRepository                    │   │
│  │  - StreakService                         │   │
│  │  - NotificationService                   │   │
│  │  - AnalyticsService (Firebase)           │   │
│  └──────────────────────────────────────────┘   │
└──────────────────────────────────────────────────┘
                        ↓
┌──────────────────────────────────────────────────┐
│            Firebase Services                      │
│  ┌────────────┐ ┌──────────┐ ┌──────────────┐   │
│  │ Firestore  │ │ FCM Push │ │ Analytics    │   │
│  │ (optional) │ │          │ │ + Crashlytics│   │
│  └────────────┘ └──────────┘ └──────────────┘   │
└──────────────────────────────────────────────────┘
```

### 3.3 Quyết Định Kiến Trúc Chính
1. **Local-first, cloud-optional**: Dữ liệu tâm trạng nhạy cảm, cần ưu tiên quyền riêng tư. Lưu local, đồng bộ đám mây là tùy chọn (Giai đoạn 2). Điều này khác với hầu hết đối thủ (Daylio, Day One) yêu cầu tài khoản.
2. **SwiftUI thuần (không UIKit wrapper)**: Tận dụng tối đa SwiftUI 16+ cho animation mượt, feed cuộn, hỗ trợ dark mode tự nhiên. Giảm dependency phức tạp.
3. **Không AI trong MVP**: On-device Core ML cho pattern detection ở Giai đoạn 2. Tránh chi phí backend AI và lo ngại quyền riêng tư ngay từ đầu.

## 4. Tổng Quan Tính Năng Cốt Lõi

### 4.1 Tính Năng MVP (Phải Có — 11 tính năng)

| # | Tính năng | Mô tả ngắn |
|---|-----------|-----------|
| 1 | Check-in Tâm Trạng Nhanh | Chọn emoji 5 mức, dưới 5 giây |
| 2 | Gắn Thẻ Hoạt Động | 15+ hoạt động mặc định, chọn bằng icon |
| 3 | Feed Timeline | Lịch sử tâm trạng dạng cuộn, mã màu theo cảm xúc |
| 4 | Biểu Đồ Tương Quan | Cột tâm trạng vs. hoạt động, xu hướng tuần |
| 5 | Hệ Thống Streak | Streak counter, animation, chia sẻ |
| 6 | Nhắc Nhở | Thông báo đẩy tùy chỉnh giờ |
| 7 | Hoạt động Tùy chỉnh | Tạo/sửa/xóa hoạt động riêng |
| 8 | Tiếng Việt | Full UI localization + activity preset VN |
| 9 | Chế độ Tối | Tự động theo hệ thống + thủ công |
| 10 | Báo Cáo Tuần | Tổng kết mood trung bình, top hoạt động |
| 11 | Mục tiêu Thói quen | Đặt mục tiêu tuần, theo dõi hoàn thành vs. tâm trạng |

### 4.2 Tính Năng Hậu MVP (Giai đoạn 2)
1. **Thông tin AI**: Phát hiện mô hình bằng Core ML trên thiết bị
2. **Chia sẻ Xã hội**: Đăng streak/báo cáo lên Instagram/TikTok
3. **Xuất Dữ liệu**: CSV/PDF cho trị liệu
4. **Cửa hàng IAP**: Giao diện, sticker, emoji packs
5. **Widget iOS**: Màn hình chính

### 4.3 Tương Lai (Giai đoạn 3+)
- Thử thách cộng đồng, kết nối bạn bè, Apple Health, Android

## 5. Lộ Trình Phát Triển

### Giai đoạn 1: Nền tảng (Tuần 1-2)
- Tạo project Xcode, cấu hình SwiftUI + Core Data
- Thiết lập Firebase (Analytics, Crashlytics)
- Xây dựng mô hình dữ liệu: MoodEntry, Activity
- Màn hình Splash + Onboarding
- **Kiểm thử**: Build thành công, splash hiển thị đúng

### Giai đoạn 2: Tính năng Cốt lõi (Tuần 3-5)
- Check-in tâm trạng (emoji 5 mức)
- Gắn thẻ hoạt động (15+ preset)
- Feed Timeline cuộn + calendar
- Lưu trữ Core Data + CRUD
- **Kiểm thử**: Check-in workflow hoàn chỉnh

### Giai đoạn 3: Thông tin & Động lực (Tuần 5-7)
- Biểu đồ tương quan (mood vs. activity)
- Hệ thống Streak + animation
- Báo cáo Tuần
- Mục tiêu Thói quen
- **Kiểm thử**: Chart hiển thị dữ liệu đúng

### Giai đoạn 4: Hoàn thiện MVP (Tuần 7-8)
- Tiếng Việt (full localization)
- Chế độ Tối
- Nhắc nhở (Push notification)
- Hoạt động tùy chỉnh
- Settings screen
- Cửa hàng IAP (StoreKit 2)
- **Kiểm thử**: TestFlight beta

### Giai đoạn 5: Phát hành (Tuần 9-10)
- Polish UI/UX, Performance tuning
- App Store assets + metadata
- Review guidelines
- Gửi App Store
- **Kiểm thử**: App Store approval

### Giai đoạn 6: Hậu ra mắt (Liên tục)
- Theo dõi analytics + crash rate
- Phản hồi người dùng
- Giai đoạn 2 features

## 6. Chỉ Số Thành Công

### 6.1 Chỉ Số Kỹ Thuật
- Thời gian khởi động: < 2 giây
- Check-in hoàn chỉnh: < 5 giây
- Tỷ lệ crash: < 0,5%
- Dung lượng app: < 50 MB
- Hỗ trợ ngoại tuyến: 100%

### 6.2 Chỉ Số Kinh Doanh
- Lượt tải: 10.000 (3 tháng) / 50.000 (6 tháng)
- Giữ chân D7: 30% (3 tháng) / 40% (6 tháng)
- DAU/MAU: 25% (3 tháng) / 35% (6 tháng)
- Chuyển đổi trả phí: 5% (3 tháng) / 8% (6 tháng)
- MRR: $2.500 (3 tháng) / $15.000 (6 tháng)
- Đánh giá: 4,5★ (3 tháng) / 4,7★ (6 tháng)

## 7. Ràng Buộc & Giả Định

### 7.1 Ràng Buộc
- **Ngân sách**: $0 backend (Firebase Spark), $99/năm Apple Developer
- **Thời gian**: 8-10 tuần cho MVP
- **Nguồn lực**: 1 iOS developer (SwiftUI), 1 designer
- **Kỹ thuật**: iOS 16+, iPhone, không Apple Watch trong MVP

### 7.2 Giả Định
- Người dùng có iPhone chạy iOS 16+
- Người dùng sẵn sàng check-in tâm trạng 1 lần/ngày
- Tỷ lệ chuyển đổi IAP 5% là khả thi với thị trường Việt Nam
- Không cần backend riêng cho MVP (Firebase đủ)
- Dữ liệu local đủ cho trải nghiệm (đồng bộ đám mây là optional)

## 8. Rủi Ro & Giảm Thiểu

| Rủi ro | Tác động | Xác suất | Chiến lược Giảm thiểu |
|--------|----------|----------|----------------------|
| Người dùng không duy trì thói quen check-in | Cao | Cao | Streak + notification + báo cáo tuần tạo vòng lặp động lực |
| Dung lượng app > 50 MB do Core Data hoặc assets | Trung bình | Trung bình | Asset catalog optimization, lazy load, kiểm tra dung lượng CI |
| Firebase Spark giới hạn 50K reads/ngày | Cao | Thấp | Local-first, giảm tối đa Firebase reads trong MVP |
| IAP conversion thấp do tâm lý người Việt | Trung bình | Cao | Giá VNĐ hợp lý, free tier hào phóng, hiển thị giá trị rõ ràng |
| Bị apple từ chối vì danh mục Health | Cao | Thấp | Không tuyên bố y tế, không diagnosis, disclaimer rõ ràng |

## 9. Các Bên Liên Quan

- **Chủ sở hữu sản phẩm**: AI Agent (tài liệu này)
- **Phát triển**: 1 iOS Developer (SwiftUI)
- **Thiết kế**: 1 UI/UX Designer
- **Kiểm thử**: Developer testing + TestFlight beta

## 10. Tham Chiếu

- [PRD](.opencode/specs/MoodTracker/PRD.md) — Tầm nhìn sản phẩm, phân tích thị trường, đối thủ
- [iOS Architecture Skill](.opencode/skills/ios-architecture/) — Hướng dẫn kiến trúc SwiftUI
- [Wireframes] — (sẽ tạo ở Bước 5)
- [UX Flows] — (sẽ tạo ở Bước 6)

---

**Phiên bản tài liệu**: 1.0
**Cập nhật lần cuối**: 2026-06-10
**Trạng thái**: Bản nháp

## Delivery Summary
- Created: `.opencode/specs/MoodTracker/Project_Overview.md`
- Architecture decisions: 3 key decisions documented
- Development phases: 6 phases mapped (10 week MVP timeline)
- Traceability: Links to PRD, pending iOS Architecture, Wireframes, UX Flows
- Recommended next: project-docs-orchestrator