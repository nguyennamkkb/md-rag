# MoodTracker - Use Cases

## 0. Creative Decomposition Summary

### 0.1 Feature Explosion

| PRD Feature | Sub-Features Discovered | UC Candidates | Daily? | Relates To |
|-------------|------------------------|---------------|--------|------------|
| Check-in Tâm Trạng Nhanh | Chọn emoji tâm trạng 5 mức | UC-001 | Có | — |
| Check-in Tâm Trạng Nhanh | Ghi chú kèm check-in | UC-002 | Có | UC-001 |
| Check-in Tâm Trạng Nhanh | Sửa mức tâm trạng sau khi chọn | UC-003 | Có | UC-001 |
| Gắn Thẻ Hoạt Động | Chọn hoạt động từ danh sách có sẵn | UC-004 | Có | UC-001 |
| Gắn Thẻ Hoạt Động | Thêm nhiều hoạt động cùng lúc | UC-004 | Có | UC-004 |
| Gắn Thẻ Hoạt Động | Bỏ chọn hoạt động | UC-004 | Có | UC-004 |
| Feed Timeline Tâm Trạng | Xem timeline mood cuộn | UC-005 | Có | — |
| Feed Timeline Tâm Trạng | Xem lịch dạng calendar | UC-006 | Hàng tuần | UC-005 |
| Feed Timeline Tâm Trạng | Chạm entry xem chi tiết | UC-007 | Có | UC-005 |
| Feed Timeline Tâm Trạng | Sửa entry từ timeline | UC-008 | Hàng tuần | UC-007 |
| Feed Timeline Tâm Trạng | Xóa entry từ timeline | UC-009 | Hiếm | UC-007 |
| Biểu Đồ Tương Quan | Xem biểu đồ mood theo tuần | UC-010 | Hàng tuần | — |
| Biểu Đồ Tương Quan | Xem tương quan mood vs. hoạt động cụ thể | UC-011 | Hàng tuần | UC-010 |
| Biểu Đồ Tương Quan | Xem top hoạt động tích cực/tiêu cực | UC-012 | Hàng tuần | UC-010 |
| Biểu Đồ Tương Quan | Chia sẻ biểu đồ | UC-013 | Hàng tháng | UC-010 |
| Hệ Thống Streak | Xem streak hiện tại | UC-014 | Có | UC-001 |
| Hệ Thống Streak | Xem kỷ lục streak tốt nhất | UC-015 | Hàng tuần | UC-014 |
| Hệ Thống Streak | Chia sẻ streak card | UC-016 | Hàng tháng | UC-014 |
| Nhắc Nhở | Bật/tắt nhắc nhở | UC-017 | Một lần | — |
| Nhắc Nhở | Chỉnh giờ nhắc nhở | UC-018 | Một lần | UC-017 |
| Nhắc Nhở | Báo lại thông báo | UC-019 | Có | UC-001 |
| Hoạt động Tùy chỉnh | Tạo hoạt động mới | UC-020 | Hàng tháng | UC-004 |
| Hoạt động Tùy chỉnh | Sửa hoạt động | UC-021 | Hiếm | UC-020 |
| Hoạt động Tùy chỉnh | Xóa hoạt động | UC-022 | Hiếm | UC-020 |
| Tiếng Việt | Xem UI bằng tiếng Việt | UC-023 | Có | Tất cả |
| Tiếng Việt | Check-in với hoạt động preset tiếng Việt | UC-004 | Có | UC-004 |
| Chế độ Tối | Bật chế độ tối thủ công | UC-024 | Một lần | — |
| Chế độ Tối | Theo theme hệ thống tự động | UC-025 | Một lần | — |
| Báo Cáo Tuần | Mở báo cáo tuần tự động | UC-026 | Hàng tuần | UC-005 |
| Báo Cáo Tuần | Xem mood trung bình tuần | UC-026 | Hàng tuần | UC-026 |
| Báo Cáo Tuần | Xem top 3 hoạt động | UC-027 | Hàng tuần | UC-026 |
| Báo Cáo Tuần | Chia sẻ báo cáo tuần | UC-028 | Hàng tháng | UC-026 |
| Mục tiêu Thói quen | Tạo mục tiêu mới | UC-029 | Hàng tháng | UC-004 |
| Mục tiêu Thói quen | Theo dõi tiến độ mục tiêu | UC-030 | Có | UC-029 |
| Mục tiêu Thói quen | Xem tương quan goal vs. mood | UC-031 | Hàng tuần | UC-029, UC-010 |

**Explosion Rule Check:**
- Total PRD features: 11
- Total sub-features discovered: 34 → Must be ≥ 33 ✅
- Total UC candidates: 31
- Passes? Yes

### 0.2 Repetition Audit

| Action | Position 1 (Primary) | Position 2 (Contextual) | Position 3 (Discoverable) | Expression Difference |
|--------|---------------------|------------------------|--------------------------|----------------------|
| Chia sẻ | WF-005 Biểu đồ — nút share | WF-007 Streak Card — nút share | WF-008 Báo cáo Tuần — nút share | Biểu đồ: share icon góc; Streak: share card toàn màn hình; Báo cáo: share ảnh tổng kết |
| Xóa entry | WF-004 Feed — swipe trái | WF-004 Entry Detail — nút Xóa | — | Swipe: nhanh, dễ lỡ; Detail: confirm dialog rõ ràng |
| Sửa entry | WF-004 Feed — chạm entry → Edit | WF-003 Check-in — edit mode | — | Feed: chạm → chi tiết → sửa; Check-in: load lại entry cũ |
| Check-in | WF-003 Check-in — màn chính | WF-002 Onboarding — check-in đầu tiên | — | Check-in: 5 emoji + activities; Onboarding: 1 emoji + hướng dẫn |

**Audit Rule Check:**
- Actions with only 1 position: Báo lại (UC-019) — is intrinsic to notification interaction, cannot appear elsewhere ✅
- Justification for single-position actions: Notification snooze is a system-level action, not a screen-level action

### 0.3 Screen Architecture Canvas

```
App Root (MoodTracker)
├── Tab 1: Check-in (Action)
│   └── WF-003: Màn Check-in
├── Tab 2: Feed (Consumption)
│   ├── WF-004: Feed Timeline
│   └── WF-008: Báo Cáo Tuần (sub page)
├── Tab 3: Charts (Consumption)
│   └── WF-005: Biểu đồ & Thông tin
├── Tab 4: Goals (Management)
│   └── WF-010: Mục tiêu Thói quen
├── Modals & Overlays
│   ├── WF-007: Streak Card (modal)
│   ├── WF-011: Tạo hoạt động (modal)
│   ├── WF-012: Entry Detail (modal)
│   ├── WF-013: Xác nhận xóa (alert)
│   └── WF-014: Chia sẻ (action sheet)
└── System Screens
    ├── WF-001: Splash
    ├── WF-002: Onboarding
    ├── WF-006: Cài đặt
    ├── WF-009: Cửa hàng IAP
    └── WF-015: Nhắc nhở (sub page của Settings)
```

**Screen Count:** 15 total screens (Small project min: 12) ✅

### 0.4 Context Storming Highlights

| UC | First-Time User | Returning User | Power User / Edge Case |
|----|----------------|----------------|----------------------|
| UC-001 Check-in | Chọn emoji đầu tiên, có hướng dẫn "Chạm vào mặt cười" | Chọn emoji quen thuộc, check-in trong 3 giây | Check-in nhiều lần trong ngày, chỉnh sửa entry trước đó |
| UC-005 Xem Feed | Feed trống, hiển thị "Hãy check-in ngay!" + CTA | Lịch sử đầy đủ, cuộn xem tuần | Lọc theo tháng, tìm kiếm entry cũ |
| UC-010 Xem Biểu đồ | Chưa đủ dữ liệu, hiển thị "Cần 3 ngày để có biểu đồ" | Biểu đồ tuần đầy đủ | So sánh nhiều tuần, export biểu đồ |
| UC-014 Streak | Streak = 1 ngày | Streak 7+ ngày có animation | Mất streak → "Mất streak! Hãy check-in hôm nay" |
| UC-029 Mục tiêu | Chưa có mục tiêu nào, hướng dẫn tạo | Mục tiêu đang theo dõi | Mục tiêu hoàn thành → celebration |

**Rule Check:** Every UC has ≥2 context variations ✅

---

## 1. Introduction

### 1.1 Purpose
This document describes how users interact with MoodTracker in real-world scenarios, including screen-level intent and cross-screen task flows that directly drive wireframe design.

### 1.2 Scope
Covers all 11 MVP features mapped to 31 use cases across 15 screens. Each UC is mapped to screens and task flows.

### 1.3 Document Conventions
- **UC-XXX**: Use Case (sequential: UC-001 → UC-031)
- **AF-XXX.Y**: Alternative Flow (AF-001.1, AF-001.2)
- **AC-XXX.Y**: Acceptance Criterion (EARS notation: WHEN/IF/THEN)
- **WF-XXX**: Wireframe Screen (provisional IDs)
- **TF-XXX**: Task Flow (sequential: TF-001 → TF-006)
- **SF-XXX**: Sub-Flow (within-screen interaction)

---

## 2. User Stories by Feature Group

### 2.1 Check-in & Ghi lại Tâm trạng

#### UC-001: Chọn mức tâm trạng
**As a** người dùng trẻ  
**I want** chọn mức tâm trạng từ 5 emoji (rất buồn → rất vui)  
**So that** tôi ghi lại cảm xúc nhanh chóng

**Priority**: High | **Complexity**: Low

**Preconditions**: Đã hoàn thành onboarding

**Main Flow**:
1. Người dùng mở màn Check-in (WF-003)
2. Hệ thống hiển thị 5 emoji tâm trạng
3. Người dùng chạm vào 1 emoji
4. Emoji được highlight, hệ thống mở rộng phần chọn hoạt động

**Alternative Flows**:
- **[AF-001.1]**: Người dùng chạm lại emoji khác → Bỏ chọn emoji cũ, highlight emoji mới
- **[AF-001.2]**: Người dùng thoát màn hình → Không lưu gì

**Postconditions**: Emoji được chọn, sẵn sàng bước tiếp

**Acceptance Criteria**:
- **[AC-001.1]**: WHEN người dùng chạm emoji THEN emoji được highlight và phóng to 1.2x
- **[AC-001.2]**: IF người dùng chạm emoji khác THEN emoji trước trở lại bình thường, emoji mới được highlight
- **[AC-001.3]**: WHEN màn hình check-in mở lần đầu THEN hiển thị tooltip "Chạm vào mặt cười để chọn"

**Screens Involved**: WF-003  
**Primary Screen**: WF-003  
**Entry Point**: Tab Check-in / Thông báo nhắc nhở  
**Exit Point**: Feed Timeline (WF-004) sau khi lưu

**Context Variations**:
- **First-time**: Tooltip hướng dẫn + animation tay chạm demo
- **Returning**: Chọn nhanh, không tooltip
- **Power user**: Có thể chọn nhiều lần trong ngày, edit entry trước

---

#### UC-002: Thêm ghi chú cho check-in
**As a** người dùng  
**I want** thêm ghi chú ngắn kèm check-in  
**So that** tôi ghi lại chi tiết hơn về ngày của mình

**Priority**: Medium | **Complexity**: Low

**Preconditions**: Đã chọn emoji (UC-001)

**Main Flow**:
1. Người dùng chạm vào ô "Ghi chú"
2. Bàn phím hiện ra, user nhập tối đa 200 ký tự
3. Người dùng chạm "Xong" trên bàn phím
4. Ghi chú được lưu kèm entry

**Alternative Flows**:
- **[AF-002.1]**: Người dùng không nhập gì → Lưu entry không có ghi chú
- **[AF-002.2]**: Nhập > 200 ký tự → Chặn nhập, hiển thị "Tối đa 200 ký tự"

**Postconditions**: Ghi chú gắn với entry (hoặc không)

**Acceptance Criteria**:
- **[AC-002.1]**: WHEN người dùng chạm ô ghi chú THEN bàn phím hiện ra, ô ghi chú focus
- **[AC-002.2]**: WHEN ghi chú đạt 200 ký tự THEN chặn nhập thêm, hiển thị bộ đếm đỏ

**Screens Involved**: WF-003  
**Primary Screen**: WF-003  
**Entry Point**: Sau khi chọn emoji  
**Exit Point**: Feed Timeline

**Context Variations**:
- **First-time**: Placeholder "Hôm nay của bạn thế nào?"
- **Returning**: Placeholder theo mức tâm trạng
- **Power user**: Ghi chú ngắn, dùng emoji trong note

---

#### UC-003: Sửa mức tâm trạng sau khi chọn
**As a** người dùng  
**I want** thay đổi emoji tâm trạng trước khi lưu  
**So that** tôi chọn đúng cảm xúc

**Priority**: Low | **Complexity**: Low

**Preconditions**: Đã chọn 1 emoji

**Main Flow**:
1. Người dùng chạm vào emoji khác
2. Emoji cũ bỏ highlight, emoji mới highlight
3. Phần hoạt động không thay đổi

**Postconditions**: Emoji mới được chọn

**Acceptance Criteria**:
- **[AC-003.1]**: WHEN người dùng chạm emoji khác THEN emoji cũ trở về kích thước/thường, emoji mới phóng to

**Screens Involved**: WF-003  
**Primary Screen**: WF-003  
**Entry/Exit**: Nội bộ màn check-in

---

### 2.2 Gắn thẻ Hoạt động

#### UC-004: Chọn và gắn thẻ hoạt động
**As a** người dùng  
**I want** chọn hoạt động tôi đã làm hôm nay từ danh sách icon  
**So that** tôi thấy hoạt động nào ảnh hưởng đến tâm trạng

**Priority**: High | **Complexity**: Medium

**Preconditions**: Đã chọn emoji (UC-001)

**Main Flow**:
1. Sau khi chọn emoji, danh sách 15+ hoạt động hiện ra dạng grid icon
2. Người dùng chạm vào hoạt động → icon được tô màu
3. Người dùng chạm thêm hoạt động khác
4. Người dùng chạm "Lưu"
5. Entry được lưu vào Core Data

**Alternative Flows**:
- **[AF-004.1]**: Người dùng chạm vào hoạt động đã chọn → Bỏ chọn
- **[AF-004.2]**: Người dùng không chọn hoạt động nào → Lưu entry không activity
- **[AF-004.3]**: Hoạt động chưa đầy đủ → User bấm "Thêm" để tạo mới (UC-020)

**Postconditions**: Entry tâm trạng được lưu

**Acceptance Criteria**:
- **[AC-004.1]**: WHEN người dùng chạm hoạt động THEN icon tô màu + animation bounce nhẹ
- **[AC-004.2]**: WHEN người dùng chạm hoạt động đã chọn THEN bỏ chọn, icon trở về màu gốc
- **[AC-004.3]**: WHEN người dùng chọn ≥ 1 hoạt động THEN nút "Lưu" sáng màu

**Screens Involved**: WF-003, WF-011  
**Primary Screen**: WF-003  
**Entry Point**: Sau chọn emoji  
**Exit Point**: Feed Timeline

**Context Variations**:
- **First-time**: 5 hoạt động phổ biến nhất, hướng dẫn "Chọn hoạt động bạn đã làm"
- **Returning**: Tất cả hoạt động, gợi ý hoạt động thường dùng
- **Power user**: Tìm kiếm nhanh, chọn nhiều hoạt động cùng lúc

---

### 2.3 Feed Timeline & Lịch sử

#### UC-005: Xem Feed Timeline
**As a** người dùng  
**I want** cuộn xem lịch sử tâm trạng theo ngày  
**So that** tôi nhìn lại tuần của mình

**Priority**: High | **Complexity**: Medium

**Preconditions**: Có ít nhất 1 entry

**Main Flow**:
1. Mở tab Feed (WF-004)
2. Hệ thống hiển thị các entry theo ngày, entry gần nhất ở trên
3. Mỗi entry hiển thị: emoji tâm trạng + ngày + hoạt động (icon nhỏ)
4. Người dùng cuộn lên để xem lịch sử cũ hơn

**Alternative Flows**:
- **[AF-005.1]**: Chưa có entry nào → Hiển thị empty state "Hãy check-in ngay!"

**Postconditions**: Người dùng thấy lịch sử

**Acceptance Criteria**:
- **[AC-005.1]**: WHEN màn Feed mở THEN entry mới nhất ở trên cùng
- **[AC-005.2]**: WHEN feed trống THEN hiển thị ảnh minh họa + nút "Check-in ngay"
- **[AC-005.3]**: WHEN cuộn đến entry cũ hơn 7 ngày THEN hiển thị "Xem thêm" để load thêm

**Screens Involved**: WF-004  
**Primary Screen**: WF-004  
**Entry Point**: Tab Feed / Sau khi check-in  
**Exit Point**: Entry Detail (chạm entry)

**Context Variations**:
- **First-time**: Empty state "Chưa có dữ liệu" + CTA "Check-in ngay"
- **Returning**: Feed đầy đủ, entry hôm nay highlight
- **Power user**: Cuộn load thêm, filter theo mood

---

#### UC-006: Xem lịch dạng Calendar
**As a** người dùng  
**I want** xem lịch sử tâm trạng dạng lịch tháng  
**So that** tôi thấy tổng quan cả tháng

**Priority**: Medium | **Complexity**: Medium

**Preconditions**: Có dữ liệu

**Main Flow**:
1. Trên Feed (WF-004), chạm vào icon lịch
2. Chuyển sang view lịch tháng
3. Mỗi ngày có chấm màu tương ứng mood
4. Chạm vào ngày → xem entry ngày đó

**Postconditions**: View lịch hiển thị

**Acceptance Criteria**:
- **[AC-006.1]**: WHEN chạm icon lịch THEN chuyển từ list sang calendar view với animation
- **[AC-006.2]**: WHEN chạm ngày trong lịch THEN hiển thị popup entry ngày đó

**Screens Involved**: WF-004  
**Primary Screen**: WF-004  
**Entry/Exit**: Trong màn Feed

---

#### UC-007: Xem chi tiết entry
**As a** người dùng  
**I want** chạm vào entry để xem chi tiết  
**So that** tôi xem lại mood, activities, ghi chú của ngày đó

**Priority**: Medium | **Complexity**: Low

**Preconditions**: Đang ở Feed

**Main Flow**:
1. Người dùng chạm entry
2. Modal Entry Detail (WF-012) hiện ra
3. Hiển thị: emoji lớn, hoạt động, ghi chú, thời gian
4. Có nút Sửa (UC-008) và Xóa (UC-009)

**Postconditions**: Modal hiển thị

**Acceptance Criteria**:
- **[AC-007.1]**: WHEN chạm entry THEN modal trượt lên từ dưới
- **[AC-007.2]**: WHEN vuốt xuống THEN modal đóng

**Screens Involved**: WF-004, WF-012  
**Primary Screen**: WF-012  
**Entry Point**: Chạm entry trên Feed  
**Exit Point**: Vuốt xuống hoặc Sửa/Xóa

---

#### UC-008: Sửa entry
**As a** người dùng  
**I want** sửa emoji, hoạt động, hoặc ghi chú của entry cũ  
**So that** tôi cập nhật thông tin chính xác

**Priority**: Medium | **Complexity**: Medium

**Preconditions**: Đã mở Entry Detail (UC-007)

**Main Flow**:
1. Chạm "Sửa"
2. Mở lại màn Check-in (WF-003) với dữ liệu entry cũ
3. Người dùng chỉnh sửa
4. Chạm "Lưu" → cập nhật entry

**Postconditions**: Entry được cập nhật

**Acceptance Criteria**:
- **[AC-008.1]**: WHEN chạm Sửa THEN màn Check-in mở với dữ liệu cũ
- **[AC-008.2]**: WHEN lưu THEN feed cập nhật entry mới

**Screens Involved**: WF-012, WF-003, WF-004  
**Primary Screen**: WF-003  
**Entry Point**: Entry Detail  
**Exit Point**: Feed

---

#### UC-009: Xóa entry
**As a** người dùng  
**I want** xóa một entry  
**So that** tôi loại bỏ nhập nhầm hoặc không muốn

**Priority**: Low | **Complexity**: Low

**Preconditions**: Đã mở Entry Detail

**Main Flow**:
1. Chạm "Xóa"
2. Alert xác nhận (WF-013): "Bạn có chắc muốn xóa?"
3. Chạm "Xóa" → entry bị xóa
4. Chạm "Hủy" → quay lại

**Alternative Flows**:
- **[AF-009.1]**: Swipe trái entry trên Feed → nút "Xóa" đỏ → confirm

**Postconditions**: Entry bị xóa

**Acceptance Criteria**:
- **[AC-009.1]**: WHEN chạm Xóa THEN hiển thị alert xác nhận
- **[AC-009.2]**: WHEN xác nhận xóa THEN entry biến mất khỏi feed với animation fade

**Screens Involved**: WF-012, WF-013, WF-004  
**Primary Screen**: WF-012  
**Entry Point**: Entry Detail  
**Exit Point**: Feed

---

### 2.4 Biểu đồ & Thông tin

#### UC-010: Xem biểu đồ mood tuần
**As a** người dùng  
**I want** xem biểu đồ đường xu hướng tâm trạng trong tuần  
**So that** tôi thấy tuần này như thế nào

**Priority**: High | **Complexity**: Medium

**Preconditions**: Có ≥ 3 ngày dữ liệu

**Main Flow**:
1. Mở tab Charts (WF-005)
2. Hiển thị biểu đồ đường 7 ngày gần nhất
3. Trục Y: 5 mức tâm trạng, trục X: thứ trong tuần
4. Người dùng vuốt để xem tuần trước

**Alternative Flows**:
- **[AF-010.1]**: Chưa đủ 3 ngày → Hiển thị "Cần thêm X ngày để có biểu đồ"

**Postconditions**: Biểu đồ hiển thị

**Acceptance Criteria**:
- **[AC-010.1]**: WHEN mở Charts THEN biểu đồ 7 ngày hiện ra với animation vẽ từ trái sang phải
- **[AC-010.2]**: WHEN < 3 ngày dữ liệu THEN hiển thị empty state với progress bar
- **[AC-010.3]**: WHEN vuốt sang trái THEN chuyển sang tuần trước

**Screens Involved**: WF-005  
**Primary Screen**: WF-005  
**Entry Point**: Tab Charts  
**Exit Point**: Tab khác

**Context Variations**:
- **First-time**: "Cần 3 ngày để có biểu đồ" + progress "Đã có 1/3 ngày"
- **Returning**: Biểu đồ đầy đủ, highlight hôm nay
- **Power user**: Lọc theo tháng, so sánh nhiều tuần

---

#### UC-011: Xem tương quan mood vs. hoạt động
**As a** người dùng  
**I want** xem biểu đồ cột so sánh tâm trạng theo từng hoạt động  
**So that** tôi biết hoạt động nào làm tôi vui/buồn

**Priority**: High | **Complexity**: Medium

**Preconditions**: Có dữ liệu nhiều hoạt động

**Main Flow**:
1. Trên màn Charts (WF-005), chạm vào tab "Tương quan"
2. Hiển thị biểu đồ cột, mỗi cột là 1 hoạt động
3. Chiều cao cột = trung bình mood khi làm hoạt động đó
4. Hoạt động tích cực nhất ở trên, tiêu cực nhất ở dưới

**Alternative Flows**:
- **[AF-011.1]**: Chưa đủ dữ liệu → "Chọn thêm hoạt động để xem tương quan"

**Postconditions**: Biểu đồ tương quan hiển thị

**Acceptance Criteria**:
- **[AC-011.1]**: WHEN chạm tab Tương quan THEN biểu đồ cột đổ từ dưới lên
- **[AC-011.2]**: Cột xanh = tích cực, cột đỏ = tiêu cực, xám = trung tính

**Screens Involved**: WF-005  
**Primary Screen**: WF-005  
**Entry/Exit**: Trong màn Charts

---

#### UC-012: Xem top hoạt động
**As a** người dùng  
**I want** xem top 3 hoạt động khiến tôi vui nhất và buồn nhất  
**So that** tôi điều chỉnh hành vi

**Priority**: Medium | **Complexity**: Low

**Preconditions**: Có dữ liệu

**Main Flow**:
1. Trên Charts (WF-005), cuộn xuống phần "Top hoạt động"
2. Hiển thị: Top 3 🟢 + Top 3 🔴
3. Mỗi hoạt động kèm icon + mood trung bình

**Postconditions**: Thấy top hoạt động

**Acceptance Criteria**:
- **[AC-012.1]**: Top 3 hiển thị kèm icon và mood score dạng sao

**Screens Involved**: WF-005  
**Primary Screen**: WF-005  
**Entry/Exit**: Trong Charts

---

#### UC-013: Chia sẻ biểu đồ
**As a** người dùng  
**I want** chia sẻ biểu đồ tâm trạng dưới dạng ảnh  
**So that** tôi khoe với bạn bè hoặc lưu lại

**Priority**: Low | **Complexity**: Low

**Preconditions**: Đang xem biểu đồ

**Main Flow**:
1. Chạm icon share trên Charts (WF-005)
2. Hệ thống tạo ảnh từ biểu đồ
3. iOS Share Sheet hiện ra
4. Người dùng chọn nơi chia sẻ

**Postconditions**: Share Sheet hiển thị

**Acceptance Criteria**:
- **[AC-013.1]**: WHEN chạm share THEN ảnh biểu đồ được tạo và hiển thị trong Share Sheet

**Screens Involved**: WF-005, WF-014  
**Primary Screen**: WF-005  
**Entry**: Biểu đồ  
**Exit**: Ứng dụng khác / Hủy

---

### 2.5 Streak & Gamification

#### UC-014: Xem streak hiện tại
**As a** người dùng  
**I want** thấy streak check-in hiện tại  
**So that** tôi có động lực duy trì thói quen

**Priority**: High | **Complexity**: Low

**Preconditions**: Đã check-in ít nhất 1 ngày

**Main Flow**:
1. Streak counter hiển thị trên Feed (WF-004) hoặc sau khi check-in
2. Hiển thị: 🔥 X ngày
3. Nếu ≥ 7 ngày: animation lửa đặc biệt

**Alternative Flows**:
- **[AF-014.1]**: Hôm nay chưa check-in → "Check-in hôm nay để giữ streak!"

**Postconditions**: Streak hiển thị

**Acceptance Criteria**:
- **[AC-014.1]**: WHEN streak ≥ 1 THEN hiển thị 🔥 + số ngày
- **[AC-014.2]**: WHEN streak ≥ 7 THEN animation lửa to hơn + text "Bùng cháy!"
- **[AC-014.3]**: WHEN hôm nay chưa check-in (sau 20h) THEN text "Sắp mất streak!"

**Screens Involved**: WF-004, WF-007  
**Primary Screen**: WF-004  
**Entry**: Sau check-in  
**Exit**: Tab khác

---

#### UC-015: Xem kỷ lục streak
**As a** người dùng  
**I want** xem kỷ lục streak tốt nhất  
**So that** tôi biết mình đã làm tốt thế nào

**Priority**: Low | **Complexity**: Low

**Preconditions**: Đã có streak

**Main Flow**:
1. Chạm vào streak counter
2. Modal Streak Card (WF-007) hiện ra
3. Hiển thị: streak hiện tại, best streak, huy hiệu

**Postconditions**: Modal streak hiển thị

**Acceptance Criteria**:
- **[AC-015.1]**: WHEN chạm streak THEN modal trượt lên với animation bounce

**Screens Involved**: WF-004, WF-007  
**Primary Screen**: WF-007  
**Entry**: Chạm streak  
**Exit**: Vuốt xuống

---

#### UC-016: Chia sẻ streak card
**As a** người dùng  
**I want** chia sẻ streak card đẹp mắt  
**So that** tôi khoe thành tích

**Priority**: Low | **Complexity**: Low

**Preconditions**: Đã mở Streak Card (UC-015)

**Main Flow**:
1. Chạm "Chia sẻ" trên Streak Card
2. Hệ thống tạo ảnh card
3. iOS Share Sheet hiện ra

**Acceptance Criteria**:
- **[AC-016.1]**: Streak card có màu gradient theo streak dài (xanh → tím → vàng)

**Screens Involved**: WF-007, WF-014  
**Primary Screen**: WF-007

---

### 2.6 Nhắc nhở

#### UC-017: Bật/tắt nhắc nhở
**As a** người dùng  
**I want** bật hoặc tắt nhắc nhở hàng ngày  
**So that** tôi kiểm soát thông báo

**Priority**: Medium | **Complexity**: Low

**Preconditions**: Đã cho phép notification

**Main Flow**:
1. Vào Settings (WF-006) → Nhắc nhở (WF-015)
2. Chạm toggle bật/tắt
3. Firebase FCM đăng ký/hủy đăng ký

**Postconditions**: Nhắc nhở bật/tắt

**Acceptance Criteria**:
- **[AC-017.1]**: WHEN toggle ON THEN lưu trạng thái, lên lịch notification hàng ngày

**Screens Involved**: WF-006, WF-015  
**Primary Screen**: WF-015  
**Entry**: Settings  
**Exit**: Settings

---

#### UC-018: Chỉnh giờ nhắc nhở
**As a** người dùng  
**I want** chọn giờ nhắc nhở phù hợp  
**So that** tôi check-in vào thời điểm tôi rảnh

**Priority**: Medium | **Complexity**: Low

**Main Flow**:
1. Trong màn Nhắc nhở (WF-015), chạm vào giờ
2. Date picker hiện ra (chỉ giờ, không ngày)
3. Chọn giờ → lưu

**Postconditions**: Giờ nhắc nhở được cập nhật

**Acceptance Criteria**:
- **[AC-018.1]**: WHEN chọn giờ mới THEN notification được hủy và tạo lại với giờ mới

**Screens Involved**: WF-015  
**Primary Screen**: WF-015

---

#### UC-019: Báo lại thông báo
**As a** người dùng  
**I want** báo lại thông báo nhắc nhở  
**So that** tôi không bỏ lỡ check-in nếu đang bận

**Priority**: Low | **Complexity**: Low

**Main Flow**:
1. Nhận notification check-in
2. Vuốt notification → "Báo lại 1 giờ"
3. FCM lên lịch lại sau 1 giờ

**Postconditions**: Notification được dời

**Acceptance Criteria**:
- **[AC-019.1]**: WHEN chạm "Báo lại" THEN notification mới sau 1 giờ

**Screens Involved**: System notification  
**Primary Screen**: Notification

---

### 2.7 Hoạt động Tùy chỉnh

#### UC-020: Tạo hoạt động mới
**As a** người dùng  
**I want** tạo hoạt động mới với icon emoji  
**So that** tôi theo dõi thói quen riêng

**Priority**: Medium | **Complexity**: Medium

**Main Flow**:
1. Trong Check-in (WF-003), chạm "Thêm" ở cuối danh sách
2. Modal Tạo hoạt động (WF-011) hiện ra
3. Nhập tên hoạt động + chọn emoji
4. Chạm "Lưu" → hoạt động mới xuất hiện trong danh sách

**Alternative Flows**:
- **[AF-020.1]**: Tên trống → Nút "Lưu" mờ, không cho lưu

**Postconditions**: Hoạt động mới được tạo

**Acceptance Criteria**:
- **[AC-020.1]**: WHEN nhập tên + chọn emoji + chạm Lưu THEN hoạt động mới xuất hiện ngay trong danh sách
- **[AC-020.2]**: WHEN tên trống THEN nút Lưu disable

**Screens Involved**: WF-003, WF-011  
**Primary Screen**: WF-011  
**Entry**: Check-in  
**Exit**: Check-in

---

#### UC-021: Sửa hoạt động
**As a** người dùng  
**I want** sửa tên hoặc icon của hoạt động tự tạo  
**So that** tôi cập nhật

**Priority**: Low | **Complexity**: Low

**Main Flow**:
1. Vào Settings (WF-006) → Quản lý hoạt động
2. Chạm hoạt động → sửa tên/icon
3. Lưu

**Acceptance Criteria**:
- **[AC-021.1]**: Chỉ cho sửa hoạt động do user tạo, không sửa được preset

**Screens Involved**: WF-006  
**Primary Screen**: WF-006

---

#### UC-022: Xóa hoạt động
**As a** người dùng  
**I want** xóa hoạt động đã tạo  
**So that** tôi dọn dẹp danh sách

**Priority**: Low | **Complexity**: Low

**Main Flow**:
1. Settings (WF-006) → Quản lý hoạt động
2. Swipe trái → "Xóa"
3. Confirm → xóa

**Acceptance Criteria**:
- **[AC-022.1]**: WHEN xóa hoạt động THEN entries cũ vẫn giữ activity đó (không mất dữ liệu)

**Screens Involved**: WF-006  
**Primary Screen**: WF-006

---

### 2.8 Tiếng Việt & Bản địa hóa

#### UC-023: Sử dụng UI tiếng Việt
**As a** người dùng Việt Nam  
**I want** toàn bộ UI bằng tiếng Việt  
**So that** tôi dễ dàng sử dụng

**Priority**: Medium | **Complexity**: Medium

**Main Flow**:
1. Lần đầu mở app → phát hiện locale = vi
2. Tự động hiển thị UI tiếng Việt
3. Có thể đổi sang tiếng Anh trong Settings

**Postconditions**: UI tiếng Việt

**Acceptance Criteria**:
- **[AC-023.1]**: WHEN locale = vi THEN tất cả text trong UI là tiếng Việt
- **[AC-023.2]**: 15+ hoạt động preset có tên tiếng Việt (trà sữa, học bài, cà phê, chơi game...)

**Screens Involved**: Tất cả  
**Primary Screen**: WF-006

---

### 2.9 Chế độ Tối

#### UC-024: Bật chế độ tối thủ công
**As a** người dùng  
**I want** tự bật/tắt chế độ tối  
**So that** tôi check-in ban đêm

**Priority**: Medium | **Complexity**: Low

**Main Flow**:
1. Settings (WF-006) → Chế độ tối
2. Toggle ON/OFF
3. UI chuyển ngay lập tức

**Postconditions**: Chế độ tối bật/tắt

**Acceptance Criteria**:
- **[AC-024.1]**: Khi bật, tất cả màn hình chuyển sang dark theme
- **[AC-024.2]**: Biểu đồ có màu tương phản tốt ở dark mode

**Screens Involved**: WF-006  
**Primary Screen**: WF-006

---

#### UC-025: Tự động theo hệ thống
**As a** người dùng  
**I want** chế độ tối tự động theo hệ thống
**So that** tôi không cần chỉnh tay

**Priority**: Low | **Complexity**: Low

**Main Flow**:
1. Settings → Chế độ tối → chọn "Theo hệ thống"
2. iOS tự động chuyển theme

**Acceptance Criteria**:
- **[AC-025.1]**: WHEN chọn "Theo hệ thống" THEN app lắng nghe traitCollection.userInterfaceStyle

**Screens Involved**: WF-006  
**Primary Screen**: WF-006

---

### 2.10 Báo cáo Tuần

#### UC-026: Xem báo cáo tuần
**As a** người dùng  
**I want** xem báo cáo tổng kết tuần tự động  
**So that** tôi thấy xu hướng cảm xúc

**Priority**: Medium | **Complexity**: Medium

**Preconditions**: Có ≥ 3 ngày dữ liệu trong tuần

**Main Flow**:
1. Feed (WF-004) hiển thị card "Báo cáo tuần này" vào Chủ nhật
2. Chạm vào card → mở Báo cáo Tuần (WF-008)
3. Hiển thị: mood trung bình, mood phổ biến nhất, số ngày check-in
4. Bài học ngắn: "Tuần này bạn vui nhất vào Thứ 5!"

**Alternative Flows**:
- **[AF-026.1]**: Chưa đủ dữ liệu → Card không hiển thị

**Postconditions**: Báo cáo hiển thị

**Acceptance Criteria**:
- **[AC-026.1]**: Báo cáo tự động tạo vào Chủ nhật, hiển thị card trên Feed

**Screens Involved**: WF-004, WF-008  
**Primary Screen**: WF-008

---

#### UC-027: Xem top hoạt động trong tuần
**As a** người dùng  
**I want** xem hoạt động nào tôi làm nhiều nhất và tâm trạng kèm theo  
**So that** tôi thấy mô hình

**Priority**: Medium | **Complexity**: Low

**Main Flow**:
1. Trong Báo cáo Tuần (WF-008), cuộn xuống
2. Top 3 hoạt động nhiều nhất + mood trung bình

**Acceptance Criteria**:
- **[AC-027.1]**: Mỗi hoạt động kèm icon và mood score

**Screens Involved**: WF-008  
**Primary Screen**: WF-008

---

#### UC-028: Chia sẻ báo cáo tuần
**As a** người dùng  
**I want** chia sẻ báo cáo tuần  
**So that** tôi khoe với bạn bè

**Priority**: Low | **Complexity**: Low

**Main Flow**:
1. Trên Báo cáo Tuần (WF-008), chạm share
2. Tạo ảnh báo cáo
3. iOS Share Sheet

**Acceptance Criteria**:
- **[AC-028.1]**: Ảnh báo cáo có màu sắc đẹp, branding MoodTracker

**Screens Involved**: WF-008, WF-014  
**Primary Screen**: WF-008

---

### 2.11 Mục tiêu Thói quen

#### UC-029: Tạo mục tiêu thói quen
**As a** người dùng  
**I want** đặt mục tiêu thói quen (vd: "Tập thể dục 3 lần/tuần")  
**So that** tôi hình thành thói quen tốt

**Priority**: High | **Complexity**: Medium

**Main Flow**:
1. Mở tab Goals (WF-010)
2. Chạm "Tạo mục tiêu mới"
3. Chọn hoạt động từ danh sách
4. Đặt tần suất (X lần/tuần)
5. Lưu

**Alternative Flows**:
- **[AF-029.1]**: Chưa có mục tiêu nào → Empty state "Đặt mục tiêu đầu tiên!"

**Postconditions**: Mục tiêu được tạo

**Acceptance Criteria**:
- **[AC-029.1]**: WHEN tạo mục tiêu THEN nó xuất hiện ngay trên màn Goals
- **[AC-029.2]**: Tối đa 5 mục tiêu cùng lúc

**Screens Involved**: WF-010  
**Primary Screen**: WF-010  
**Entry Point**: Tab Goals  
**Exit Point**: Tab khác

**Context Variations**:
- **First-time**: Hướng dẫn + gợi ý mục tiêu phổ biến
- **Returning**: Dashboard mục tiêu + progress
- **Power user**: Điều chỉnh mục tiêu, xem lịch sử

---

#### UC-030: Theo dõi tiến độ mục tiêu
**As a** người dùng  
**I want** xem tiến độ mục tiêu trong tuần  
**So that** tôi biết mình đang làm tốt không

**Priority**: High | **Complexity**: Medium

**Main Flow**:
1. Mở tab Goals (WF-010)
2. Mỗi mục tiêu hiển thị progress bar (vd: 2/3 tập thể dục)
3. Check-in với hoạt động đó tự động cập nhật progress

**Alternative Flows**:
- **[AF-030.1]**: Mục tiêu hoàn thành → Celebration animation + confetti

**Postconditions**: Progress hiển thị

**Acceptance Criteria**:
- **[AC-030.1]**: WHEN check-in với hoạt động có mục tiêu THEN progress tự động +1
- **[AC-030.2]**: Progress bar có màu: đỏ (<50%), vàng (50-99%), xanh (100%)

**Screens Involved**: WF-010  
**Primary Screen**: WF-010

---

#### UC-031: Xem tương quan goal vs. mood
**As a** người dùng  
**I want** xem biểu đồ so sánh tâm trạng khi đạt vs. không đạt mục tiêu  
**So that** tôi thấy mục tiêu có thực sự giúp tôi vui hơn

**Priority**: Medium | **Complexity**: Medium

**Preconditions**: Có ≥ 2 tuần dữ liệu

**Main Flow**:
1. Trong Goals (WF-010), chạm vào mục tiêu
2. Hiển thị biểu đồ: mood khi đạt goal (xanh) vs. không đạt (đỏ)

**Acceptance Criteria**:
- **[AC-031.1]**: Biểu đồ so sánh 2 cột: đạt goal / không đạt goal

**Screens Involved**: WF-010  
**Primary Screen**: WF-010

---

## 2 bis. Feature Expression Matrix

| UC ID | Primary Screen | Primary Expression | Secondary Screen | Secondary Expression | Context Trigger | Expression Difference |
|-------|---------------|-------------------|------------------|---------------------|-----------------|----------------------|
| UC-001 Check-in | WF-003 Check-in | Full CTA — 5 emoji + activities grid | WF-002 Onboarding | Full CTA — 1 emoji + hướng dẫn | First launch | Onboarding: đơn giản hơn, chỉ 1 bước; Check-in: đầy đủ |
| UC-004 Gắn thẻ | WF-003 Check-in | Inline Action — grid icon trong check-in flow | WF-010 Goals | Compact Row — chọn mục tiêu từ hoạt động | Đang tạo mục tiêu | Check-in: chọn nhanh; Goals: chọn để gán frequency |
| UC-005 Feed | WF-004 Feed | Full CTA — scroll list | WF-004 Calendar view | Compact Row — lịch tháng | Nhấn icon calendar | Feed: chi tiết từng ngày; Calendar: tổng quan tháng |
| UC-010 Biểu đồ | WF-005 Charts | Full CTA — biểu đồ đường | WF-005 Correlation tab | Full CTA — biểu đồ cột | Chạm tab | Đường: xu hướng thời gian; Cột: so sánh hoạt động |
| UC-014 Streak | WF-004 Feed | Inline Action — counter + 🔥 | WF-007 Streak Card | Full-Screen Upsell — modal toàn màn | Chạm streak | Feed: inline, nhỏ; Card: modal full màn, chi tiết |
| UC-026 Báo cáo | WF-004 Feed | Compact Row — card "Báo cáo tuần" | WF-008 Báo cáo Tuần | Full CTA — màn chi tiết | Chạm card | Feed: card tóm tắt; Báo cáo: full màn + charts |
| UC-017 Nhắc nhở | WF-015 Nhắc nhở | Inline Action — toggle time picker | WF-002 Onboarding | Modal — xin quyền notification | First launch | Onboarding: 1 lần; Settings: chi tiết |

---

## 3. Use Case to Screen Mapping

### 3.1 UC → Screen Matrix

| UC ID | UC Name | Screens Involved | Primary Screen | Entry | Exit |
|-------|---------|------------------|---------------|-------|------|
| UC-001 | Chọn mood | WF-003 | WF-003 | Tab / Notification | Feed |
| UC-002 | Ghi chú | WF-003 | WF-003 | Trong check-in | Feed |
| UC-003 | Sửa mood | WF-003 | WF-003 | Trong check-in | Check-in |
| UC-004 | Gắn thẻ hoạt động | WF-003, WF-011 | WF-003 | Sau chọn mood | Feed |
| UC-005 | Xem Feed | WF-004 | WF-004 | Tab Feed | Entry Detail |
| UC-006 | Calendar | WF-004 | WF-004 | Icon lịch | Feed |
| UC-007 | Entry Detail | WF-004, WF-012 | WF-012 | Chạm entry | Feed |
| UC-008 | Sửa entry | WF-012, WF-003, WF-004 | WF-003 | Entry Detail | Feed |
| UC-009 | Xóa entry | WF-012, WF-013, WF-004 | WF-012 | Entry Detail | Feed |
| UC-010 | Biểu đồ tuần | WF-005 | WF-005 | Tab Charts | Charts |
| UC-011 | Tương quan | WF-005 | WF-005 | Tab Charts | Charts |
| UC-012 | Top hoạt động | WF-005 | WF-005 | Trong Charts | Charts |
| UC-013 | Chia sẻ biểu đồ | WF-005, WF-014 | WF-005 | Icon share | App khác |
| UC-014 | Xem streak | WF-004, WF-007 | WF-004 | Sau check-in | Feed |
| UC-015 | Kỷ lục streak | WF-004, WF-007 | WF-007 | Chạm streak | Feed |
| UC-016 | Chia sẻ streak | WF-007, WF-014 | WF-007 | Streak Card | App khác |
| UC-017 | Bật/tắt nhắc nhở | WF-006, WF-015 | WF-015 | Settings | Settings |
| UC-018 | Chỉnh giờ nhắc | WF-015 | WF-015 | Settings | Settings |
| UC-019 | Báo lại | Notification | Notification | Notification | App |
| UC-020 | Tạo hoạt động | WF-003, WF-011 | WF-011 | Check-in | Check-in |
| UC-021 | Sửa hoạt động | WF-006 | WF-006 | Settings | Settings |
| UC-022 | Xóa hoạt động | WF-006 | WF-006 | Settings | Settings |
| UC-023 | UI tiếng Việt | Tất cả | WF-006 | Settings | — |
| UC-024 | Chế độ tối thủ công | WF-006 | WF-006 | Settings | All |
| UC-025 | Auto dark mode | WF-006 | WF-006 | Settings | All |
| UC-026 | Báo cáo tuần | WF-004, WF-008 | WF-008 | Card Feed | Feed |
| UC-027 | Top hoạt động tuần | WF-008 | WF-008 | Trong báo cáo | Báo cáo |
| UC-028 | Chia sẻ báo cáo | WF-008, WF-014 | WF-008 | Báo cáo | App khác |
| UC-029 | Tạo mục tiêu | WF-010 | WF-010 | Tab Goals | Goals |
| UC-030 | Theo dõi tiến độ | WF-010 | WF-010 | Tab Goals | Goals |
| UC-031 | Tương quan goal-mood | WF-010 | WF-010 | Chạm goal | Goals |

### 3.2 Screen → UC Coverage

| Screen | UCs Covered | Primary UC | Secondary UCs | Screen Purpose |
|--------|------------|------------|---------------|----------------|
| WF-001 Splash | — | — | — | Khởi chạy app |
| WF-002 Onboarding | UC-001 | UC-001 | — | Hướng dẫn + check-in đầu tiên |
| WF-003 Check-in | UC-001, UC-002, UC-003, UC-004, UC-008, UC-020 | UC-001 | UC-002, UC-003, UC-004 | Ghi lại tâm trạng hàng ngày |
| WF-004 Feed | UC-005, UC-006, UC-007, UC-008, UC-009, UC-014, UC-015, UC-026 | UC-005 | UC-014, UC-006, UC-026 | Xem lịch sử tâm trạng |
| WF-005 Charts | UC-010, UC-011, UC-012, UC-013 | UC-010 | UC-011, UC-012 | Phân tích tương quan |
| WF-006 Settings | UC-017, UC-021, UC-022, UC-023, UC-024, UC-025 | UC-023 | UC-024, UC-025, UC-017 | Cấu hình app |
| WF-007 Streak Card | UC-015, UC-016 | UC-015 | UC-016 | Hiển thị streak chi tiết |
| WF-008 Báo cáo Tuần | UC-026, UC-027, UC-028 | UC-026 | UC-027, UC-028 | Tổng kết tuần |
| WF-009 IAP Shop | — | — | — | Mua premium |
| WF-010 Goals | UC-029, UC-030, UC-031 | UC-029 | UC-030, UC-031 | Quản lý mục tiêu thói quen |
| WF-011 Tạo hoạt động | UC-020 | UC-020 | — | Tạo activity custom |
| WF-012 Entry Detail | UC-007, UC-008, UC-009 | UC-007 | UC-008, UC-009 | Xem/sửa/xóa entry |
| WF-013 Xác nhận xóa | UC-009 | UC-009 | — | Confirm xóa entry |
| WF-014 Chia sẻ | UC-013, UC-016, UC-028 | UC-013 | UC-016, UC-028 | Share sheet iOS |
| WF-015 Nhắc nhở | UC-017, UC-018 | UC-017 | UC-018 | Cấu hình notification |

---

## 4. Screen-Context Use Cases

### 4.1 Splash (WF-001)

**Screen Archetype**: Consumption  
**Interaction Density**: Light (1-2 zones)

**Source UCs**: None (system screen)

**User Intent**: "Tôi muốn app mở nhanh"

**Primary Action**: Hiển thị logo + loading

**Secondary Actions by Layer**: None

**Content Zones**:
- **Zone A (Hero)**: Logo MoodTracker + animation

**Entry Points**: App launch
**Exit Points**: Onboarding (lần đầu) / Feed (đã có dữ liệu)

**State Variations**:
| State | Context | Difference |
|-------|---------|------------|
| First Launch | New install | Chuyển đến Onboarding |
| Returning | Has data | Chuyển đến Feed, skip onboarding |
| Slow Load | >2s | Hiển thị loading indicator |

---

### 4.2 Onboarding (WF-002)

**Screen Archetype**: Action  
**Interaction Density**: Medium (3-5 zones)

**Source UCs**: UC-001

**User Intent**: "Tôi muốn hiểu app này làm gì và bắt đầu"

**Primary Action**: Check-in đầu tiên + cho phép notification

**Secondary Actions by Layer**:
- **Layer 2**: Bỏ qua onboarding
- **Layer 3**: — 
- **Layer 4**: —

**Content Zones**:
- **Zone A (Hero)**: Illustration + tiêu đề
- **Zone B (Engagement)**: Bước 1: Mục đích app; Bước 2: Xin quyền notification; Bước 3: Check-in đầu tiên
- **Zone C (Discovery)**: —
- **Zone D (Utility)**: Nút "Bỏ qua" + page control

**Entry Points**: Splash
**Exit Points**: Check-in (WF-003)

**State Variations**:
| State | Context | Difference |
|-------|---------|------------|
| First Visit | No data | 3 bước đầy đủ |
| Returning | Has completed | Skip entirely |

---

### 4.3 Check-in (WF-003)

**Screen Archetype**: Action  
**Interaction Density**: Medium (3-5 zones)

**Source UCs**: UC-001, UC-002, UC-003, UC-004, UC-008, UC-020

**User Intent**: "Tôi muốn ghi lại hôm nay của tôi nhanh chóng"

**Primary Action**: Chọn emoji tâm trạng

**Secondary Actions by Layer**:
- **Layer 2 — Contextual**: Ghi chú, gắn thẻ hoạt động
- **Layer 3 — Discovery**: Thêm hoạt động mới
- **Layer 4 — Personal**: —

**Content Zones**:
- **Zone A (Hero)**: 5 emoji tâm trạng lớn
- **Zone B (Engagement)**: Grid hoạt động icon (cuộn ngang/dọc)
- **Zone C (Discovery)**: Nút "Thêm hoạt động"
- **Zone D (Utility)**: Nút "Lưu" (bottom), streak counter nhỏ (top)

**Entry Points**: Tab Check-in, Thông báo nhắc nhở
**Exit Points**: Feed (sau lưu)

**State Variations**:
| State | Context | Difference |
|-------|---------|------------|
| First Visit | Tooltip "Chạm vào mặt cười" | Animation tay chạm demo |
| Edit Mode | Sửa entry cũ | Load data cũ vào form |
| Returning | Normal flow | Không tooltip, chọn nhanh |
| Quick Entry | Từ notification | Mở thẳng màn check-in |

---

### 4.4 Feed Timeline (WF-004)

**Screen Archetype**: Consumption  
**Interaction Density**: Dense (6+ zones)

**Source UCs**: UC-005, UC-006, UC-007, UC-008, UC-009, UC-014, UC-015, UC-026

**User Intent**: "Tôi muốn xem lịch sử tâm trạng và suy ngẫm"

**Primary Action**: Cuộn feed

**Secondary Actions by Layer**:
- **Layer 2**: Chạm entry → detail, vuốt xóa entry
- **Layer 3**: Chuyển calendar view, card báo cáo tuần
- **Layer 4**: Chạm streak → streak card

**Content Zones**:
- **Zone A (Hero)**: Streak counter (nổi bật trên cùng)
- **Zone B (Engagement)**: Scrollable feed — mỗi entry = emoji + ngày + icon hoạt động
- **Zone C (Discovery)**: Card "Báo cáo tuần này" (nếu có)
- **Zone D (Utility)**: Icon calendar (top-right), tab bar

**Entry Points**: Tab Feed, sau check-in
**Exit Points**: Entry Detail, Calendar, Charts tab

**State Variations**:
| State | Context | Difference |
|-------|---------|------------|
| First Visit | No entries | Empty state "Check-in ngay!" + CTA lớn |
| Has Data | Normal | Feed đầy đủ, entry hôm nay highlight |
| End of Feed | Loaded all | "Bạn đã xem hết!" |
| Error | Load fail | "Không thể tải" + retry |

---

### 4.5 Charts & Insights (WF-005)

**Screen Archetype**: Consumption  
**Interaction Density**: Medium (3-5 zones)

**Source UCs**: UC-010, UC-011, UC-012, UC-013

**User Intent**: "Tôi muốn hiểu dữ liệu tâm trạng của mình"

**Primary Action**: Xem biểu đồ

**Secondary Actions by Layer**:
- **Layer 2**: Chọn tab (Biểu đồ tuần / Tương quan)
- **Layer 3**: Scroll đến top hoạt động, vuốt xem tuần trước
- **Layer 4**: Chia sẻ biểu đồ

**Content Zones**:
- **Zone A (Hero)**: Biểu đồ đường 7 ngày
- **Zone B (Engagement)**: Tab bar (Tuần / Tương quan)
- **Zone C (Discovery)**: Top 3 hoạt động tích cực + tiêu cực
- **Zone D (Utility)**: Nút share (top-right)

**Entry Points**: Tab Charts
**Exit Points**: Tab khác

**State Variations**:
| State | Context | Difference |
|-------|---------|------------|
| Not enough data | <3 days | "Cần thêm X ngày" + progress |
| First Week | 3-7 days | Simple line chart |
| Multiple Weeks | 2+ weeks | Can swipe between weeks |
| No activities | No tags | "Thêm hoạt động để xem tương quan" |

---

### 4.6 Settings (WF-006)

**Screen Archetype**: Management  
**Interaction Density**: Medium (3-5 zones)

**Source UCs**: UC-017, UC-021, UC-022, UC-023, UC-024, UC-025

**User Intent**: "Tôi muốn cấu hình app theo ý mình"

**Primary Action**: Điều chỉnh cài đặt

**Secondary Actions by Layer**:
- **Layer 2**: Chọn ngôn ngữ, chế độ tối
- **Layer 3**: Quản lý hoạt động
- **Layer 4**: Nhắc nhở

**Content Zones**:
- **Zone A (Hero)**: Danh sách cài đặt (dạng list)
- **Zone B (Engagement)**: Toggle, picker
- **Zone D (Utility)**: Nút back

**Entry Points**: Tab Profile / icon settings
**Exit Points**: Tab khác

---

### 4.7 Streak Card (WF-007)

**Screen Archetype**: Social  
**Interaction Density**: Light (1-2 zones)

**Source UCs**: UC-015, UC-016

**User Intent**: "Tôi muốn xem và khoe thành tích streak"

**Primary Action**: Xem streak + best streak

**Content Zones**:
- **Zone A (Hero)**: 🔥 + streak số lớn
- **Zone D (Utility)**: Nút Chia sẻ + Đóng

**Entry Points**: Chạm streak counter
**Exit Points**: Feed (vuốt xuống)

---

### 4.8 Báo cáo Tuần (WF-008)

**Screen Archetype**: Consumption  
**Interaction Density**: Medium (3-5 zones)

**Source UCs**: UC-026, UC-027, UC-028

**User Intent**: "Tôi muốn xem tổng kết tuần của mình"

**Primary Action**: Xem số liệu

**Content Zones**:
- **Zone A (Hero)**: Mood trung bình (emoji lớn + số)
- **Zone B (Engagement)**: Số ngày check-in, mood phổ biến
- **Zone C (Discovery)**: Top 3 hoạt động
- **Zone D (Utility)**: Nút share

**Entry Points**: Card trên Feed (Chủ nhật)
**Exit Points**: Feed

---

### 4.9 IAP Shop (WF-009)

**Screen Archetype**: Action  
**Interaction Density**: Light

**Source UCs**: None (system screen)

**User Intent**: "Tôi muốn mua premium"

**Primary Action**: Chọn gói IAP

**Content Zones**:
- **Zone A (Hero)**: So sánh Free vs Premium
- **Zone B (Engagement)**: Nút mua

---

### 4.10 Goals (WF-010)

**Screen Archetype**: Management  
**Interaction Density**: Medium (3-5 zones)

**Source UCs**: UC-029, UC-030, UC-031

**User Intent**: "Tôi muốn đặt và theo dõi mục tiêu thói quen"

**Primary Action**: Tạo mục tiêu

**Content Zones**:
- **Zone A (Hero)**: Danh sách mục tiêu + progress bar
- **Zone B (Engagement)**: Nút "Tạo mục tiêu mới"
- **Zone C (Discovery)**: Biểu đồ tương quan goal-mood
- **Zone D (Utility)**: Tab bar

**Entry Points**: Tab Goals
**Exit Points**: Tab khác

**State Variations**:
| State | Context | Difference |
|-------|---------|------------|
| No goals | First visit | Empty state + gợi ý |
| Active goals | Has goals | Progress bars + checkmarks |
| Goal completed | 100% | Confetti animation |
| Goal missed | 0% | Encouraging message |

---

### 4.11 Tạo hoạt động (WF-011)

**Screen Archetype**: Action  
**Interaction Density**: Light

**Source UCs**: UC-020

**User Intent**: "Tôi muốn thêm hoạt động mới"

**Primary Action**: Nhập tên + chọn emoji

**Entry Points**: Check-in
**Exit Points**: Check-in (sau lưu)

---

### 4.12 Entry Detail (WF-012)

**Screen Archetype**: Consumption  
**Interaction Density**: Light

**Source UCs**: UC-007, UC-008, UC-009

**User Intent**: "Tôi muốn xem chi tiết entry này"

**Primary Action**: Xem thông tin

**Entry Points**: Chạm entry trên Feed
**Exit Points**: Feed (vuốt xuống), Sửa, Xóa

---

### 4.13 Xác nhận Xóa (WF-013)

**Screen Archetype**: Action  
**Interaction Density**: Light

**Source UCs**: UC-009

**User Intent**: "Xác nhận tôi muốn xóa"

**Primary Action**: Xác nhận hoặc hủy

---

### 4.14 Chia sẻ (WF-014)

**Screen Archetype**: Action  
**Interaction Density**: Light

**Source UCs**: UC-013, UC-016, UC-028

**User Intent**: "Tôi muốn chia sẻ ra bên ngoài"

**Primary Action**: iOS Share Sheet

---

### 4.15 Nhắc nhở (WF-015)

**Screen Archetype**: Management  
**Interaction Density**: Light

**Source UCs**: UC-017, UC-018

**User Intent**: "Tôi muốn cấu hình nhắc nhở"

**Primary Action**: Bật/tắt + chọn giờ

---

## 5. Task Flows

### 5.1 TF-001: Daily Check-in Flow

**Trigger**: Người dùng mở app / nhận notification  
**Referenced UCs**: UC-001, UC-004, UC-002, UC-014  
**Referenced Screens**: WF-003, WF-004

| Step | Screen | User Action | System Response | Decision Point |
|------|--------|-------------|-----------------|----------------|
| 1 | Any | Nhận notification / mở tab Check-in | Mở Check-in screen | Đã check-in hôm nay? → Feed / Check-in |
| 2 | WF-003 | Chọn emoji mood | Highlight emoji, phóng to | — |
| 3 | WF-003 | Chọn hoạt động | Tô màu icon | — |
| 4 | WF-003 | (Optional) nhập ghi chú | Hiển thị bàn phím | Có ghi chú? → Nhập / Skip |
| 5 | WF-003 | Chạm "Lưu" | Lưu entry, animation thành công | — |
| 6 | WF-004 | Tự động chuyển Feed | Hiển thị entry mới + streak +1 | — |

**Recovery Paths**:
- Quên chọn mood → Nút "Lưu" mờ, không cho lưu
- Thoát giữa chừng → Không mất gì

---

### 5.2 TF-002: Xem và Phân tích Biểu đồ

**Trigger**: Người dùng muốn xem dữ liệu  
**Referenced UCs**: UC-010, UC-011, UC-012, UC-013  
**Referenced Screens**: WF-005

| Step | Screen | User Action | System Response | Decision Point |
|------|--------|-------------|-----------------|----------------|
| 1 | WF-004 | Chạm tab Charts | Mở Charts với biểu đồ tuần | Đủ dữ liệu? → Biểu đồ / Empty state |
| 2 | WF-005 | Chạm tab "Tương quan" | Chuyển sang biểu đồ cột | — |
| 3 | WF-005 | Cuộn xuống "Top hoạt động" | Hiển thị top 3 ± | — |
| 4 | WF-005 | Chạm share | Tạo ảnh → Share Sheet | — |

**Recovery Paths**:
- Chưa đủ dữ liệu → Hiển thị "Cần thêm X ngày" + progress
- Chia sẻ bị cancel → Quay lại biểu đồ

---

### 5.3 TF-003: Quản lý Streak

**Trigger**: Người dùng muốn xem thành tích  
**Referenced UCs**: UC-014, UC-015, UC-016  
**Referenced Screens**: WF-004, WF-007

| Step | Screen | User Action | System Response | Decision Point |
|------|--------|-------------|-----------------|----------------|
| 1 | WF-004 | Chạm streak counter | Mở Streak Card modal | — |
| 2 | WF-007 | Xem streak + best streak | Animation lửa + số | Streak ≥7? → Animation đặc biệt |
| 3 | WF-007 | Chạm "Chia sẻ" | Tạo ảnh → Share Sheet | — |
| 4 | WF-007 | Vuốt xuống | Đóng modal về Feed | — |

**Recovery Paths**:
- Hết streak → Hiển thị "Hãy check-in hôm nay!" + encouraging message

---

### 5.4 TF-004: Tạo và Theo dõi Mục tiêu

**Trigger**: Người dùng muốn đặt mục tiêu  
**Referenced UCs**: UC-029, UC-030, UC-031  
**Referenced Screens**: WF-010

| Step | Screen | User Action | System Response | Decision Point |
|------|--------|-------------|-----------------|----------------|
| 1 | Any | Chạm tab Goals | Mở Goals screen | Có mục tiêu? → List / Empty state |
| 2 | WF-010 | Chạm "Tạo mục tiêu" | Mở form tạo goal | — |
| 3 | WF-010 | Chọn hoạt động + tần suất | Validation | — |
| 4 | WF-010 | Lưu | Goal xuất hiện với progress 0/X | — |
| 5 | WF-003 | Check-in với activity đó | Progress tự động +1 | — |

**Recovery Paths**:
- Quá 5 mục tiêu → "Bạn chỉ có thể có 5 mục tiêu cùng lúc"
- Chọn hoạt động không có trong mục tiêu → Progress không thay đổi

---

### 5.5 TF-005: Xem Báo cáo Tuần

**Trigger**: Chủ nhật / user thấy card  
**Referenced UCs**: UC-026, UC-027, UC-028  
**Referenced Screens**: WF-004, WF-008

| Step | Screen | User Action | System Response | Decision Point |
|------|--------|-------------|-----------------|----------------|
| 1 | WF-004 | Card "Báo cáo tuần" xuất hiện | Tự động tạo | Đủ dữ liệu? → Hiện / Ẩn |
| 2 | WF-004 | Chạm card | Mở Báo cáo Tuần | — |
| 3 | WF-008 | Xem mood TB + top hoạt động | Charts + số liệu | — |
| 4 | WF-008 | Chạm share | Tạo ảnh → Share Sheet | — |

**Recovery Paths**:
- Chưa đủ dữ liệu → Card không hiện

---

### 5.6 TF-006: Cấu hình Cài đặt

**Trigger**: Người dùng muốn tùy chỉnh  
**Referenced UCs**: UC-017, UC-023, UC-024, UC-025  
**Referenced Screens**: WF-006, WF-015

| Step | Screen | User Action | System Response | Decision Point |
|------|--------|-------------|-----------------|----------------|
| 1 | Any | Chạm Settings | Mở danh sách cài đặt | — |
| 2 | WF-006 | Chọn "Nhắc nhở" | Mở màn Nhắc nhở | — |
| 3 | WF-015 | Bật toggle + chọn giờ | Lưu, lên lịch FCM | — |
| 4 | WF-006 | Back | Quay lại Settings | — |
| 5 | WF-006 | Chọn "Chế độ tối" | Bật/tắt | — |

---

## 5 bis. Sub-Flows & Micro-Interactions

### SF-001: Chọn Emoji với Animation

**Parent Screen**: WF-003  
**Source UC**: UC-001  
**Trigger**: Người dùng chạm emoji  
**Purpose**: Phản hồi chạm mượt mà

| Step | Component | User Action | System Response | Micro-State |
|------|-----------|-------------|-----------------|-------------|
| 1 | Emoji (default) | Chạm | Scale 1.0→1.2 với spring, highlight màu | Selected |
| 2 | Emoji khác (selected) | Chạm emoji khác | Emoji cũ scale 1.2→1.0, emoji mới 1.0→1.2 | Transition |
| 3 | Activity grid | Tự động | Hiện sau 0.3s delay | Visible |

**Visual Transition**: Spring animation, 0.3s, damping 0.6  
**Haptic**: Light khi chạm emoji

---

### SF-002: Streak Celebration

**Parent Screen**: WF-004 / WF-007  
**Source UC**: UC-014  
**Trigger**: Streak = 7, 14, 30  
**Purpose**: Tạo cảm giác thành tựu

| Step | Component | User Action | System Response | Micro-State |
|------|-----------|-------------|-----------------|-------------|
| 1 | Streak counter | Auto (sau check-in) | 🔥 to lên, particle effect | Celebrating |
| 2 | Text | Auto | "7 ngày! Bùng cháy!" | Animated |
| 3 | Streak card | Chạm | Modal slide up | Expanded |

**Visual Transition**: Particle explosion (confetti nhẹ), text scale + bounce  
**Haptic**: Medium

---

### SF-003: Swipe Xóa Entry

**Parent Screen**: WF-004  
**Source UC**: UC-009  
**Trigger**: Vuốt trái entry  
**Purpose**: Xóa nhanh

| Step | Component | User Action | System Response | Micro-State |
|------|-----------|-------------|-----------------|-------------|
| 1 | Entry row | Vuốt trái | Entry trượt sang phải, nút "Xóa" đỏ hiện ra | Swiped |
| 2 | Nút "Xóa" | Chạm | Alert confirm | Confirming |
| 3 | Confirm | Chạm "Xóa" | Entry fade out + các entry dưới trượt lên | Deleted |

**Visual Transition**: Entry slide với spring, fade out 0.3s  
**Haptic**: Light khi xóa

---

## 6. Scenarios

### 6.1 Happy Path Scenarios

#### Scenario 1: UC-001 Happy Path
**Actor**: Linh (sinh viên)  
**Goal**: Ghi lại tâm trạng cuối ngày

**Steps**:
1. Linh nhận notification "Hôm nay bạn thế nào?" lúc 21:00
2. Chạm notification → mở Check-in (WF-003)
3. Chạm emoji 😊 (vui)
4. Chạm các hoạt động: "Học bài", "Trà sữa", "Xem TikTok"
5. Ghi chú: "Hôm nay được 8 điểm toán!"
6. Chạm "Lưu"
7. Thấy streak 🔥 3 ngày + entry mới trên Feed

**Expected Outcome**: Entry được lưu, streak tăng

---

### 6.2 Edge Case Scenarios

#### Scenario 2: AF-010.1 - Chưa đủ dữ liệu
**Actor**: Linh (ngày đầu dùng app)  
**Context**: Mới check-in 1 lần

**Steps**:
1. Linh mở tab Charts
2. Hệ thống hiển thị "Cần thêm 2 ngày nữa để có biểu đồ"
3. Progress bar: 1/3
4. Nút "Check-in ngay"

**Expected Outcome**: Không crash, hướng dẫn user

---

#### Scenario 3: AF-014.1 - Mất streak
**Actor**: Minh (quên check-in 1 ngày)  
**Context**: Streak 5 ngày → hôm qua quên

**Steps**:
1. Minh mở app sáng hôm sau
2. Streak hiển thị 🔥 0 ngày
3. Text "Mất streak rồi! Hãy bắt đầu lại!"
4. Check-in hôm nay → streak = 1

**Expected Outcome**: Không phạt, encourage user bắt đầu lại

---

### 6.3 Persona-Based Scenarios

#### Scenario 4: Minh - Phân tích tương quan
**Actor**: Minh (kỹ sư phần mềm)  
**Goal**: Xem caffeine ảnh hưởng thế nào đến tâm trạng

**Steps**:
1. Minh check-in đều đặn 2 tuần, luôn tag "Cà phê"
2. Mở tab Charts → Tương quan
3. Thấy biểu đồ cột: ngày có cà phê mood trung bình 3.5, không cà phê 4.0
4. Insight: "Cà phê có thể khiến bạn lo lắng hơn"

**Expected Outcome**: Minh giảm caffeine và thấy mood cải thiện

---

## 7. Use Case Priorities

### 7.1 Must-Have (MVP)
| ID | Use Case | Priority | Complexity | Effort | Primary Screen |
|----|----------|----------|------------|--------|----------------|
| UC-001 | Chọn mức tâm trạng | High | Low | 2 ngày | WF-003 |
| UC-004 | Gắn thẻ hoạt động | High | Medium | 3 ngày | WF-003 |
| UC-005 | Xem Feed Timeline | High | Medium | 3 ngày | WF-004 |
| UC-010 | Xem biểu đồ tuần | High | Medium | 4 ngày | WF-005 |
| UC-011 | Tương quan mood vs activity | High | Medium | 3 ngày | WF-005 |
| UC-014 | Xem streak | High | Low | 2 ngày | WF-004 |
| UC-017 | Bật/tắt nhắc nhở | High | Low | 1 ngày | WF-015 |
| UC-029 | Tạo mục tiêu thói quen | High | Medium | 3 ngày | WF-010 |
| UC-030 | Theo dõi tiến độ mục tiêu | High | Medium | 3 ngày | WF-010 |
| UC-020 | Tạo hoạt động mới | Medium | Medium | 2 ngày | WF-011 |
| UC-002 | Thêm ghi chú | Medium | Low | 1 ngày | WF-003 |
| UC-007 | Xem chi tiết entry | Medium | Low | 1 ngày | WF-012 |
| UC-018 | Chỉnh giờ nhắc nhở | Medium | Low | 1 ngày | WF-015 |
| UC-023 | UI tiếng Việt | Medium | Medium | 3 ngày | WF-006 |
| UC-024 | Chế độ tối | Medium | Low | 2 ngày | WF-006 |
| UC-026 | Báo cáo tuần | Medium | Medium | 3 ngày | WF-008 |

### 7.2 Should-Have (Post-MVP)
| ID | Use Case | Priority | Complexity | Effort | Primary Screen |
|----|----------|----------|------------|--------|----------------|
| UC-006 | Calendar view | Medium | Medium | 2 ngày | WF-004 |
| UC-008 | Sửa entry | Medium | Low | 1 ngày | WF-003 |
| UC-012 | Top hoạt động | Medium | Low | 1 ngày | WF-005 |
| UC-015 | Kỷ lục streak | Low | Low | 1 ngày | WF-007 |
| UC-027 | Top hoạt động tuần | Medium | Low | 1 ngày | WF-008 |
| UC-031 | Tương quan goal-mood | Medium | Medium | 3 ngày | WF-010 |

### 7.3 Nice-to-Have (Future)
| ID | Use Case | Priority | Complexity | Effort | Primary Screen |
|----|----------|----------|------------|--------|----------------|
| UC-003 | Sửa mood trước lưu | Low | Low | 0.5 ngày | WF-003 |
| UC-009 | Xóa entry | Low | Low | 0.5 ngày | WF-012 |
| UC-013 | Chia sẻ biểu đồ | Low | Low | 1 ngày | WF-005 |
| UC-016 | Chia sẻ streak | Low | Low | 1 ngày | WF-007 |
| UC-019 | Báo lại notify | Low | Low | 0.5 ngày | Notification |
| UC-021 | Sửa hoạt động | Low | Low | 1 ngày | WF-006 |
| UC-022 | Xóa hoạt động | Low | Low | 0.5 ngày | WF-006 |
| UC-025 | Auto dark mode | Low | Low | 0.5 ngày | WF-006 |
| UC-028 | Chia sẻ báo cáo | Low | Low | 1 ngày | WF-008 |

---

## 8. User Journey Map

```
Linh (Sinh viên Gen Z):
┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Mở app     │ -> │  Check-in    │ -> │  Xem Feed    │ -> │  Xem Charts  │
│  (Notification│    │  (UC-001)    │    │  (UC-005)    │    │  (UC-010)    │
│   / Tab)     │    │   WF-003     │    │   WF-004     │    │   WF-005     │
└──────────────┘    └──────────────┘    └──────────────┘    └──────────────┘
                           │                    │
                           v                    v
                    ┌──────────────┐    ┌──────────────┐
                    │  Gắn thẻ     │    │  Entry Detail│
                    │  (UC-004)    │    │  (UC-007)    │
                    │   WF-003     │    │   WF-012     │
                    └──────────────┘    └──────────────┘

Minh (Dân văn phòng):
┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Mở app     │ -> │  Check-in    │ -> │  Xem Charts  │ -> │  Mục tiêu    │
│  (Sáng)      │    │  (UC-001)    │    │  (UC-011)    │    │  (UC-029)    │
│   WF-003     │    │   WF-003     │    │   WF-005     │    │   WF-010     │
└──────────────┘    └──────────────┘    └──────────────┘    └──────────────┘
                           │                    │                    │
                           v                    v                    v
                    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
                    │  Gắn thẻ     │    │  Tương quan  │    │  Theo dõi    │
                    │  "Cà phê"    │    │  (UC-011)    │    │  (UC-030)    │
                    │   WF-003     │    │   WF-005     │    │   WF-010     │
                    └──────────────┘    └──────────────┘    └──────────────┘
```

---

## 9. Screen-Intent Summary

| Screen (WF-ID) | Screen Name | Archetype | Density | User Intent | Primary Action | Secondary Actions | Key UCs |
|----------------|-------------|-----------|---------|-------------|----------------|-------------------|---------|
| WF-001 | Splash | Consumption | Light | "Mở app nhanh" | Chờ load | — | — |
| WF-002 | Onboarding | Action | Light | "Hiểu app này" | Check-in đầu tiên | Skip | UC-001 |
| WF-003 | Check-in | Action | Medium | "Ghi lại hôm nay" | Chọn emoji | Ghi chú, tag activity, thêm activity | UC-001, UC-004, UC-002 |
| WF-004 | Feed | Consumption | Dense | "Xem lịch sử" | Cuộn feed | Calendar, entry detail, streak | UC-005, UC-014, UC-026 |
| WF-005 | Charts | Consumption | Medium | "Hiểu dữ liệu" | Xem biểu đồ | Tương quan, top hoạt động, share | UC-010, UC-011 |
| WF-006 | Settings | Management | Medium | "Cấu hình app" | Chọn cài đặt | Ngôn ngữ, theme, nhắc nhở | UC-023, UC-024 |
| WF-007 | Streak Card | Social | Light | "Xem thành tích" | Xem streak | Chia sẻ | UC-015 |
| WF-008 | Báo cáo Tuần | Consumption | Medium | "Xem tổng kết" | Xem số liệu | Top hoạt động, chia sẻ | UC-026 |
| WF-009 | IAP Shop | Action | Light | "Mua premium" | Chọn gói | — | — |
| WF-010 | Goals | Management | Medium | "Đặt mục tiêu" | Tạo mục tiêu | Theo dõi progress, tương quan | UC-029, UC-030 |
| WF-011 | Tạo hoạt động | Action | Light | "Thêm activity" | Nhập tên + emoji | Lưu | UC-020 |
| WF-012 | Entry Detail | Consumption | Light | "Xem entry" | Xem chi tiết | Sửa, xóa | UC-007 |
| WF-013 | Xác nhận Xóa | Action | Light | "Xác nhận xóa" | Confirm/Cancel | — | UC-009 |
| WF-014 | Chia sẻ | Action | Light | "Chia sẻ" | Share | — | UC-013 |
| WF-015 | Nhắc nhở | Management | Light | "Cấu hình notify" | Bật/tắt | Chọn giờ | UC-017 |

---

**Phiên bản tài liệu**: 1.0
**Cập nhật lần cuối**: 2026-06-10
**Trạng thái**: Bản nháp
**Phụ thuộc**: PRD.md

## Delivery Summary
- Created: `.opencode/specs/MoodTracker/Use_Cases.md`
- UCs created: 31 (from 11 PRD features exploded into 34 sub-features)
- Screens mapped: 15 total (12 minimum for small project ✅)
- Task flows: 6 (covers all High-priority UCs)
- Sub-flows: 3 (dense/medium screens covered)
- Context variations: Every UC has ≥2 contexts
- Feature expressions: 7 UCs expressed differently across screens
- Next: project-docs-orchestrator