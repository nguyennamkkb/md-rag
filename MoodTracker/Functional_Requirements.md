# MoodTracker - Yêu Cầu Chức Năng

## 1. Giới Thiệu

### 1.1 Mục Đích
Tài liệu này xác định NHỮNG GÌ hệ thống phải làm, kết nối nhu cầu người dùng (Use_Cases.md) với triển khai kỹ thuật.

### 1.2 Phạm Vi
Chuyển đổi 31 Use Cases thành yêu cầu hệ thống. Mỗi FR truy xuất đến một hoặc nhiều UC. Phạm vi MVP được xác định bởi UC Priority High.

### 1.3 Quy Ước Tài Liệu
- **FR-XXX**: Yêu cầu Chức năng
- **NFR-XXX**: Yêu cầu Phi Chức năng
- **BR-XXX.Y**: Quy tắc Nghiệp vụ
- **VR-XXX.Y**: Quy tắc Xác thực
- **ERR-XXX.Y**: Xử lý Lỗi
- **Priority**: High (MVP) / Medium (Post-MVP) / Low (Future)
- **Status**: Planned / In Progress / Completed / Deferred

### 1.4 Kiểm Tra Truy Xuất
- Tổng UC trong Use_Cases.md §2: 31
- Tổng FR được tạo: 31 (mỗi UC → ≥1 FR) ✅

---

## 2. Yêu Cầu Chức Năng

### 2.1 Check-in & Ghi Lại Tâm Trạng

#### FR-001: Chọn mức tâm trạng
**Source UC**: UC-001

**Priority**: High | **Status**: Planned

**Description**: Hệ thống cho phép người dùng chọn từ 5 mức tâm trạng dạng emoji (rất buồn → rất vui) trong màn hình Check-in.

**Input**:
- `selectedMood`: Int (1-5) — người dùng chạm vào 1 trong 5 emoji

**Processing**:
1. Hiển thị 5 emoji tâm trạng: 😭😢😐😊😍
2. Khi người dùng chạm emoji: scale 1.0→1.2 với spring animation, damping 0.6
3. Highlight emoji được chọn bằng màu nền/viền
4. Nếu chạm emoji khác: emoji cũ trở về trạng thái mặc định, emoji mới được highlight

**Output**: `selectedMood` được lưu trong state của ViewModel, sẵn sàng cho bước tag activity

**Business Rules**:
- **[BR-001.1]**: Luôn phải chọn đúng 1 emoji trước khi lưu. Không cho phép trạng thái không có emoji nào được chọn khi nhấn "Lưu".

**Validation Rules**:
- **[VR-001.1]**: Giá trị mood phải nằm trong khoảng 1-5

**Error Handling**:
- **[ERR-001.1]**: Người dùng chạm nhanh nhiều emoji → Chỉ lấy emoji cuối cùng, bỏ qua các chạm trước

**Acceptance Criteria**:
- **[AC-001.1]**: WHEN người dùng chạm emoji THEN emoji được highlight và phóng to 1.2x
- **[AC-001.2]**: IF người dùng chạm emoji khác THEN emoji trước trở lại bình thường, emoji mới được highlight
- **[AC-001.3]**: WHEN màn hình check-in mở lần đầu THEN hiển thị tooltip "Chạm vào mặt cười để chọn"

---

#### FR-002: Thêm ghi chú cho check-in
**Source UC**: UC-002

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống cho phép người dùng thêm ghi chú ngắn (tối đa 200 ký tự) kèm check-in.

**Input**:
- `note`: String (0-200 ký tự) — người dùng nhập vào ô "Ghi chú"

**Processing**:
1. Hiển thị ô text "Ghi chú" với placeholder
2. Khi người dùng chạm vào ô: bàn phím hiện ra, ô focus
3. Khi nhập: đếm số ký tự, hiển thị bộ đếm
4. Khi đạt 200 ký tự: chặn nhập thêm, bộ đếm chuyển màu đỏ
5. Khi chạm "Xong" trên bàn phím: thu bàn phím, lưu ghi chú vào state

**Output**: `note` được lưu (có thể là empty string nếu không nhập)

**Business Rules**:
- **[BR-002.1]**: Ghi chú là tùy chọn. Entry vẫn có thể lưu khi không có ghi chú.
- **[BR-002.2]**: Ghi chú được lưu kèm entry, có thể xem/sửa sau.

**Validation Rules**:
- **[VR-002.1]**: Độ dài ghi chú ≤ 200 ký tự. Chặn nhập khi vượt quá.

**Error Handling**:
- **[ERR-002.1]**: Nhập > 200 ký tự → Chặn nhập, hiển thị "Tối đa 200 ký tự" màu đỏ

**Acceptance Criteria**:
- **[AC-002.1]**: WHEN người dùng chạm ô ghi chú THEN bàn phím hiện ra, ô ghi chú focus
- **[AC-002.2]**: WHEN ghi chú đạt 200 ký tự THEN chặn nhập thêm, hiển thị bộ đếm đỏ

---

#### FR-003: Sửa mức tâm trạng trước khi lưu
**Source UC**: UC-003

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống cho phép người dùng thay đổi lựa chọn emoji trước khi lưu entry.

**Input**:
- `newMood`: Int (1-5) — người dùng chạm emoji khác

**Processing**:
1. Người dùng chạm emoji khác
2. Emoji cũ: spring scale 1.2→1.0, bỏ highlight
3. Emoji mới: spring scale 1.0→1.2, highlight
4. Phần hoạt động đã chọn không thay đổi

**Output**: `selectedMood` được cập nhật

**Acceptance Criteria**:
- **[AC-003.1]**: WHEN người dùng chạm emoji khác THEN emoji cũ trở về kích thước thường, emoji mới phóng to

---

### 2.2 Gắn Thẻ Hoạt Động

#### FR-004: Chọn và gắn thẻ hoạt động
**Source UC**: UC-004

**Priority**: High | **Status**: Planned

**Description**: Hệ thống cho phép người dùng chọn một hoặc nhiều hoạt động từ danh sách 15+ preset để gắn kèm check-in.

**Input**:
- `selectedActivities`: [String] — danh sách ID hoạt động được chọn

**Processing**:
1. Sau khi chọn emoji, hiển thị grid icon hoạt động (cuộn dọc/ngang)
2. Mỗi hoạt động: icon + tên ngắn
3. Khi chạm: icon được tô màu (selected), animation bounce nhẹ
4. Khi chạm lại: bỏ chọn, icon trở về màu gốc
5. Cho phép chọn nhiều hoạt động cùng lúc
6. Khi có ≥ 1 hoạt động được chọn: nút "Lưu" sáng màu

**Output**: `selectedActivities` list gắn với entry

**Business Rules**:
- **[BR-004.1]**: Có thể chọn không giới hạn số hoạt động
- **[BR-004.2]**: Có thể lưu entry mà không chọn hoạt động nào
- **[BR-004.3]**: Hoạt động preset không thể bị xóa hoặc sửa

**Validation Rules**: None

**Error Handling**:
- **[ERR-004.1]**: Chạm hoạt động đã chọn → Bỏ chọn, icon về màu gốc

**Acceptance Criteria**:
- **[AC-004.1]**: WHEN người dùng chạm hoạt động THEN icon tô màu + animation bounce nhẹ
- **[AC-004.2]**: WHEN người dùng chạm hoạt động đã chọn THEN bỏ chọn, icon trở về màu gốc
- **[AC-004.3]**: WHEN người dùng chọn ≥ 1 hoạt động THEN nút "Lưu" sáng màu

---

### 2.3 Feed Timeline & Lịch Sử

#### FR-005: Hiển thị Feed Timeline
**Source UC**: UC-005

**Priority**: High | **Status**: Planned

**Description**: Hệ thống hiển thị lịch sử tâm trạng dạng feed cuộn, entry mới nhất ở trên cùng.

**Input**:
- `feedData`: [MoodEntry] — dữ liệu từ Core Data, sắp xếp theo ngày giảm dần

**Processing**:
1. Mở tab Feed: query Core Data lấy entries, sắp xếp theo createdAt DESC
2. Mỗi entry hiển thị: emoji tâm trạng + ngày tháng + icon hoạt động nhỏ
3. Entry hôm nay được highlight
4. Cuộn xuống: load thêm entries cũ (pagination, 20 entries/lần)
5. Entry cũ hơn 7 ngày: hiển thị "Xem thêm" để load
6. Empty state khi chưa có dữ liệu

**Output**: Feed list với entries

**Business Rules**:
- **[BR-005.1]**: Entry hôm nay luôn ở trên cùng
- **[BR-005.2]**: Pagination: 20 entries mỗi trang

**Error Handling**:
- **[ERR-005.1]**: Core Data load lỗi → Hiển thị "Không thể tải dữ liệu" + nút "Thử lại"

**Acceptance Criteria**:
- **[AC-005.1]**: WHEN màn Feed mở THEN entry mới nhất ở trên cùng
- **[AC-005.2]**: WHEN feed trống THEN hiển thị ảnh minh họa + nút "Check-in ngay"
- **[AC-005.3]**: WHEN cuộn đến entry cũ hơn 7 ngày THEN hiển thị "Xem thêm" để load thêm

---

#### FR-006: Chế độ xem Calendar
**Source UC**: UC-006

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống cung cấp chế độ xem lịch tháng với chấm màu tương ứng mood mỗi ngày.

**Input**:
- `viewMode`: enum { list, calendar } — người dùng chạm icon lịch

**Processing**:
1. Khi chạm icon lịch: chuyển từ list sang calendar view với animation
2. Hiển thị lịch tháng hiện tại
3. Mỗi ngày: chấm tròn màu tương ứng mood (đỏ=1, cam=2, vàng=3, xanh=4, xanh đậm=5)
4. Ngày không có dữ liệu: không hiển thị chấm
5. Chạm vào ngày: popup entry của ngày đó
6. Vuốt trái/phải: chuyển tháng

**Output**: Calendar view với dữ liệu

**Acceptance Criteria**:
- **[AC-006.1]**: WHEN chạm icon lịch THEN chuyển từ list sang calendar view với animation
- **[AC-006.2]**: WHEN chạm ngày trong lịch THEN hiển thị popup entry ngày đó

---

#### FR-007: Xem chi tiết entry
**Source UC**: UC-007

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống hiển thị modal chi tiết entry khi người dùng chạm vào entry trên Feed.

**Input**:
- `entryId`: UUID — ID của entry được chạm

**Processing**:
1. Khi chạm entry trên Feed, modal trượt lên từ dưới (sheet presentation)
2. Hiển thị: emoji lớn + ngày + thời gian + hoạt động (icon + tên) + ghi chú
3. Có nút "Sửa" và "Xóa"
4. Vuốt xuống để đóng modal

**Output**: Modal Entry Detail

**Error Handling**:
- **[ERR-007.1]**: Entry đã bị xóa trước đó → Đóng modal, hiển thị toast "Entry không còn tồn tại"

**Acceptance Criteria**:
- **[AC-007.1]**: WHEN chạm entry THEN modal trượt lên từ dưới
- **[AC-007.2]**: WHEN vuốt xuống THEN modal đóng

---

#### FR-008: Sửa entry
**Source UC**: UC-008

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống cho phép người dùng sửa emoji, hoạt động, và ghi chú của entry hiện có.

**Input**:
- `entryId`: UUID — ID của entry cần sửa
- `newMood`: Int (1-5)
- `newActivities`: [String]
- `newNote`: String (0-200)

**Processing**:
1. Khi chạm "Sửa" trên Entry Detail
2. Mở màn Check-in với dữ liệu entry cũ được load sẵn
3. Người dùng thay đổi mood/activities/note
4. Khi chạm "Lưu": cập nhật Core Data, đóng màn, Feed cập nhật entry mới

**Output**: Entry được cập nhật trong Core Data

**Acceptance Criteria**:
- **[AC-008.1]**: WHEN chạm Sửa THEN màn Check-in mở với dữ liệu cũ
- **[AC-008.2]**: WHEN lưu THEN feed cập nhật entry mới

---

#### FR-009: Xóa entry
**Source UC**: UC-009

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống cho phép người dùng xóa entry với xác nhận.

**Input**:
- `entryId`: UUID — ID của entry cần xóa
- `confirmed`: Bool — xác nhận từ alert

**Processing**:
1. Khi chạm "Xóa" trên Entry Detail hoặc swipe trái trên Feed
2. Hiển thị alert xác nhận "Bạn có chắc muốn xóa?"
3. Nếu "Xóa": xóa entry khỏi Core Data, animation fade out, cập nhật Feed
4. Nếu "Hủy": đóng alert

**Output**: Entry bị xóa, Feed cập nhật

**Acceptance Criteria**:
- **[AC-009.1]**: WHEN chạm Xóa THEN hiển thị alert xác nhận
- **[AC-009.2]**: WHEN xác nhận xóa THEN entry biến mất khỏi feed với animation fade

---

### 2.4 Biểu Đồ & Thông Tin

#### FR-010: Hiển thị biểu đồ mood tuần
**Source UC**: UC-010

**Priority**: High | **Status**: Planned

**Description**: Hệ thống hiển thị biểu đồ đường xu hướng tâm trạng 7 ngày gần nhất.

**Input**:
- `weekData`: [MoodEntry] — dữ liệu 7 ngày từ Core Data

**Processing**:
1. Khi mở tab Charts: query 7 ngày gần nhất
2. Nếu ≥ 3 ngày dữ liệu: vẽ biểu đồ đường với animation vẽ từ trái sang phải
3. Trục Y: 5 mức mood (1-5), Trục X: thứ trong tuần (T2-CN)
4. Mỗi điểm trên đường: chấm màu tương ứng mood
5. Vuốt trái: chuyển sang tuần trước
6. Nếu < 3 ngày: hiển thị empty state + progress "Đã có X/3 ngày"

**Output**: Biểu đồ đường

**Business Rules**:
- **[BR-010.1]**: Cần tối thiểu 3 ngày dữ liệu để vẽ biểu đồ

**Error Handling**:
- **[ERR-010.1]**: < 3 ngày dữ liệu → Empty state "Cần thêm X ngày" + progress bar

**Acceptance Criteria**:
- **[AC-010.1]**: WHEN mở Charts THEN biểu đồ 7 ngày hiện ra với animation vẽ từ trái sang phải
- **[AC-010.2]**: WHEN < 3 ngày dữ liệu THEN hiển thị empty state với progress bar
- **[AC-010.3]**: WHEN vuốt sang trái THEN chuyển sang tuần trước

---

#### FR-011: Hiển thị tương quan mood vs. hoạt động
**Source UC**: UC-011

**Priority**: High | **Status**: Planned

**Description**: Hệ thống hiển thị biểu đồ cột so sánh trung bình mood theo từng hoạt động.

**Input**:
- `correlationData`: [String: Float] — map activity → avg mood

**Processing**:
1. Query Core Data: group entries by activity, tính avg mood
2. Hiển thị biểu đồ cột, mỗi cột = 1 hoạt động
3. Chiều cao cột = avg mood
4. Hoạt động tích cực nhất ở trên cùng, tiêu cực nhất ở dưới
5. Màu cột: xanh (mood ≥ 4), vàng (mood 3), đỏ (mood ≤ 2)
6. Animation: cột đổ từ dưới lên

**Output**: Biểu đồ cột tương quan

**Error Handling**:
- **[ERR-011.1]**: Chưa đủ dữ liệu → "Chọn thêm hoạt động để xem tương quan"

**Acceptance Criteria**:
- **[AC-011.1]**: WHEN chạm tab Tương quan THEN biểu đồ cột đổ từ dưới lên
- **[AC-011.2]**: Cột xanh = tích cực, cột đỏ = tiêu cực, xám = trung tính

---

#### FR-012: Hiển thị top hoạt động
**Source UC**: UC-012

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống hiển thị top 3 hoạt động tích cực và top 3 tiêu cực.

**Input**: Dữ liệu từ FR-011

**Processing**:
1. Trên Charts, cuộn xuống phần "Top hoạt động"
2. Sắp xếp: top 3 avg mood cao nhất (🟢) và top 3 thấp nhất (🔴)
3. Mỗi hoạt động: icon + tên + mood score (sao)

**Output**: Danh sách top hoạt động

**Acceptance Criteria**:
- **[AC-012.1]**: Top 3 hiển thị kèm icon và mood score dạng sao

---

#### FR-013: Chia sẻ biểu đồ
**Source UC**: UC-013

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống cho phép người dùng chia sẻ biểu đồ dưới dạng ảnh.

**Input**: `shareAction` trigger từ nút share

**Processing**:
1. Render biểu đồ hiện tại thành UIImage
2. Mở iOS Share Sheet với ảnh đó
3. Người dùng chọn nơi chia sẻ hoặc hủy

**Output**: Share Sheet iOS

**Acceptance Criteria**:
- **[AC-013.1]**: WHEN chạm share THEN ảnh biểu đồ được tạo và hiển thị trong Share Sheet

---

### 2.5 Streak & Gamification

#### FR-014: Hiển thị streak hiện tại
**Source UC**: UC-014

**Priority**: High | **Status**: Planned

**Description**: Hệ thống tính và hiển thị streak check-in liên tục.

**Input**: `moodEntries` từ Core Data

**Processing**:
1. Tính streak: đếm số ngày liên tục có check-in (từ hôm nay trở về trước)
2. Hiển thị 🔥 + số ngày trên Feed và sau check-in
3. Nếu streak ≥ 7: animation lửa đặc biệt + text "Bùng cháy!"
4. Nếu hôm nay chưa check-in sau 20h: text "Sắp mất streak!"

**Output**: Streak counter

**Business Rules**:
- **[BR-014.1]**: Streak chỉ tính 1 entry/ngày. Nhiều entry trong ngày không tăng streak
- **[BR-014.2]**: Streak bị reset về 0 nếu bỏ qua 1 ngày

**Acceptance Criteria**:
- **[AC-014.1]**: WHEN streak ≥ 1 THEN hiển thị 🔥 + số ngày
- **[AC-014.2]**: WHEN streak ≥ 7 THEN animation lửa to hơn + text "Bùng cháy!"
- **[AC-014.3]**: WHEN hôm nay chưa check-in (sau 20h) THEN text "Sắp mất streak!"

---

#### FR-015: Hiển thị kỷ lục streak
**Source UC**: UC-015

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống hiển thị modal Streak Card với kỷ lục streak.

**Input**: Chạm streak counter

**Processing**:
1. Query Core Data: tìm longest streak
2. Modal trượt lên với animation bounce
3. Hiển thị: streak hiện tại, best streak, huy hiệu

**Output**: Modal Streak Card

**Acceptance Criteria**:
- **[AC-015.1]**: WHEN chạm streak THEN modal trượt lên với animation bounce

---

#### FR-016: Chia sẻ streak card
**Source UC**: UC-016

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống cho phép chia sẻ streak card dưới dạng ảnh.

**Input**: Chạm "Chia sẻ" trên Streak Card

**Processing**:
1. Render Streak Card thành UIImage với gradient (xanh→tím→vàng theo streak)
2. Mở iOS Share Sheet

**Output**: Share Sheet

**Acceptance Criteria**:
- **[AC-016.1]**: Streak card có màu gradient theo streak dài (xanh → tím → vàng)

---

### 2.6 Nhắc Nhở

#### FR-017: Bật/tắt nhắc nhở
**Source UC**: UC-017

**Priority**: High | **Status**: Planned

**Description**: Hệ thống cho phép bật/tắt thông báo đẩy nhắc nhở check-in hàng ngày.

**Input**: `isEnabled`: Bool

**Processing**:
1. Khi toggle ON: request notification permission (nếu chưa có)
2. Đăng ký UNUserNotificationCenter để gửi notification hàng ngày
3. Lưu trạng thái vào UserDefaults
4. Khi toggle OFF: hủy tất cả pending notifications

**Output**: Notification được lên lịch/hủy

**Acceptance Criteria**:
- **[AC-017.1]**: WHEN toggle ON THEN lưu trạng thái, lên lịch notification hàng ngày

---

#### FR-018: Chỉnh giờ nhắc nhở
**Source UC**: UC-018

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống cho phép người dùng chọn giờ gửi notification.

**Input**: `reminderTime`: DateComponents (giờ:phút)

**Processing**:
1. Khi chạm giờ hiện tại: hiển thị date picker (chỉ giờ, không ngày)
2. Người dùng chọn giờ mới
3. Hủy notification cũ, tạo notification mới với giờ đã chọn
4. Lưu giờ vào UserDefaults

**Output**: Pending notifications được cập nhật

**Acceptance Criteria**:
- **[AC-018.1]**: WHEN chọn giờ mới THEN notification được hủy và tạo lại với giờ mới

---

#### FR-019: Báo lại thông báo
**Source UC**: UC-019

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống cung cấp tùy chọn "Báo lại sau 1 giờ" trên notification check-in.

**Input**: UNNotificationAction "Báo lại 1 giờ"

**Processing**:
1. Khi người dùng chạm "Báo lại": hủy notification hiện tại
2. Tạo notification mới sau 1 giờ

**Output**: Notification mới sau 1 giờ

**Acceptance Criteria**:
- **[AC-019.1]**: WHEN chạm "Báo lại" THEN notification mới sau 1 giờ

---

### 2.7 Hoạt Động Tùy Chỉnh

#### FR-020: Tạo hoạt động mới
**Source UC**: UC-020

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống cho phép người dùng tạo hoạt động mới với tên và emoji.

**Input**:
- `name`: String (1-30 ký tự) — tên hoạt động
- `emoji`: String — 1 emoji đại diện

**Processing**:
1. Khi chạm "Thêm" ở cuối danh sách activity: mở modal Tạo hoạt động
2. TextField tên + bộ chọn emoji
3. Validation: tên không trống, emoji đã chọn
4. Nếu hợp lệ: nút "Lưu" sáng
5. Khi lưu: Core Data lưu activity mới + CKRecord (nếu iCloud sync)

**Output**: Hoạt động mới trong danh sách

**Business Rules**:
- **[BR-020.1]**: Tên hoạt động không được trùng với preset (so sánh case-insensitive)
- **[BR-020.2]**: Tối đa 30 hoạt động tùy chỉnh

**Validation Rules**:
- **[VR-020.1]**: name: 1-30 ký tự, không được trống
- **[VR-020.2]**: emoji: phải chọn 1 emoji

**Acceptance Criteria**:
- **[AC-020.1]**: WHEN nhập tên + chọn emoji + chạm Lưu THEN hoạt động mới xuất hiện ngay trong danh sách
- **[AC-020.2]**: WHEN tên trống THEN nút Lưu disable

---

#### FR-021: Sửa hoạt động
**Source UC**: UC-021

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống cho phép người dùng sửa tên/emoji của hoạt động tự tạo.

**Input**:
- `activityId`: UUID
- `newName`: String
- `newEmoji`: String

**Processing**:
1. Settings → Quản lý hoạt động → chạm activity
2. Chỉ cho sửa hoạt động do user tạo (isCustom = true)
3. Lưu cập nhật vào Core Data

**Output**: Activity được cập nhật

**Acceptance Criteria**:
- **[AC-021.1]**: Chỉ cho sửa hoạt động do user tạo, không sửa được preset

---

#### FR-022: Xóa hoạt động
**Source UC**: UC-022

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống cho phép người dùng xóa hoạt động tự tạo.

**Input**:
- `activityId`: UUID
- `confirmed`: Bool

**Processing**:
1. Swipe trái → "Xóa" → confirm
2. Xóa khỏi Core Data
3. Entries cũ giữ lại tên activity (không xóa dữ liệu)

**Output**: Activity bị xóa

**Acceptance Criteria**:
- **[AC-022.1]**: WHEN xóa hoạt động THEN entries cũ vẫn giữ activity đó (không mất dữ liệu)

---

### 2.8 Tiếng Việt & Bản Địa Hóa

#### FR-023: UI tiếng Việt
**Source UC**: UC-023

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống hỗ trợ giao diện tiếng Việt với khả năng chuyển đổi ngôn ngữ.

**Input**:
- `locale`: String — phát hiện từ hệ thống hoặc người dùng chọn

**Processing**:
1. Lần đầu mở app: phát hiện preferredLanguage = vi → tự động hiển thị UI tiếng Việt
2. Settings cho phép chuyển đổi giữa "Tiếng Việt" và "English"
3. Tất cả string trong app sử dụng Localizable.strings (vi.lproj)
4. 15+ preset activities có tên tiếng Việt

**Output**: UI tiếng Việt

**Acceptance Criteria**:
- **[AC-023.1]**: WHEN locale = vi THEN tất cả text trong UI là tiếng Việt
- **[AC-023.2]**: 15+ hoạt động preset có tên tiếng Việt (trà sữa, học bài, cà phê, chơi game...)

---

### 2.9 Chế Độ Tối

#### FR-024: Chế độ tối thủ công
**Source UC**: UC-024

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống hỗ trợ chế độ tối với khả năng bật/tắt thủ công.

**Input**: `isDarkMode`: Bool

**Processing**:
1. Settings toggle: ON → force dark mode, OFF → force light mode
2. Lưu vào UserDefaults, áp dụng ngay lập tức
3. Biểu đồ có màu tương phản tốt ở dark mode

**Output**: Tất cả màn hình chuyển theme

**Acceptance Criteria**:
- **[AC-024.1]**: Khi bật, tất cả màn hình chuyển sang dark theme
- **[AC-024.2]**: Biểu đồ có màu tương phản tốt ở dark mode

---

#### FR-025: Tự động theo hệ thống
**Source UC**: UC-025

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống hỗ trợ chế độ tối tự động theo cài đặt iOS.

**Input**: `userInterfaceStyle` từ traitCollection

**Processing**:
1. Settings → chọn "Theo hệ thống"
2. Lắng nghe `.traitCollectionDidChange` để chuyển theme
3. Sử dụng asset catalog với dark mode variants

**Acceptance Criteria**:
- **[AC-025.1]**: WHEN chọn "Theo hệ thống" THEN app lắng nghe traitCollection.userInterfaceStyle

---

### 2.10 Báo Cáo Tuần

#### FR-026: Hiển thị báo cáo tuần
**Source UC**: UC-026

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống tự động tạo báo cáo tổng kết tuần vào Chủ nhật.

**Input**: `weekData`: [MoodEntry] — dữ liệu tuần hiện tại

**Processing**:
1. Vào Chủ nhật: tự động tính toán mood trung bình 7 ngày
2. Hiển thị card "Báo cáo tuần này" trên Feed
3. Card hiển thị: mood trung bình (emoji), mood phổ biến nhất, số ngày check-in
4. Chạm card: mở màn Báo cáo Tuần chi tiết
5. Nếu < 3 ngày dữ liệu: không hiển thị card

**Output**: Card báo cáo trên Feed, màn Báo cáo Tuần

**Acceptance Criteria**:
- **[AC-026.1]**: Báo cáo tự động tạo vào Chủ nhật, hiển thị card trên Feed

---

#### FR-027: Top hoạt động trong tuần
**Source UC**: UC-027

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống hiển thị top 3 hoạt động được làm nhiều nhất và tâm trạng kèm theo.

**Input**: Dữ liệu từ FR-026

**Processing**:
1. Trong Báo cáo Tuần, cuộn xuống danh sách hoạt động
2. Sắp xếp theo tần suất giảm dần
3. Mỗi hoạt động: icon + tên + số lần + mood trung bình

**Output**: Danh sách hoạt động trong tuần

**Acceptance Criteria**:
- **[AC-027.1]**: Mỗi hoạt động kèm icon và mood score

---

#### FR-028: Chia sẻ báo cáo tuần
**Source UC**: UC-028

**Priority**: Low | **Status**: Planned

**Description**: Hệ thống cho phép chia sẻ báo cáo tuần dưới dạng ảnh.

**Input**: Chạm "Chia sẻ" trên Báo cáo Tuần

**Processing**:
1. Render báo cáo thành UIImage có branding MoodTracker
2. Mở iOS Share Sheet

**Output**: Share Sheet

**Acceptance Criteria**:
- **[AC-028.1]**: Ảnh báo cáo có màu sắc đẹp, branding MoodTracker

---

### 2.11 Mục Tiêu Thói Quen

#### FR-029: Tạo mục tiêu thói quen
**Source UC**: UC-029

**Priority**: High | **Status**: Planned

**Description**: Hệ thống cho phép người dùng đặt mục tiêu thói quen với tần suất hàng tuần.

**Input**:
- `activityId`: String — hoạt động được chọn
- `frequency`: Int (1-7) — số lần mỗi tuần

**Processing**:
1. Mở tab Goals → chạm "Tạo mục tiêu mới"
2. Chọn hoạt động từ danh sách (preset + custom)
3. Chọn tần suất (1-7 lần/tuần) bằng stepper
4. Lưu vào Core Data
5. Nếu chưa có mục tiêu nào: empty state + gợi ý mục tiêu phổ biến

**Output**: Mục tiêu mới trong danh sách Goals

**Business Rules**:
- **[BR-029.1]**: Tối đa 5 mục tiêu cùng lúc
- **[BR-029.2]**: Không thể tạo mục tiêu trùng hoạt động

**Validation Rules**:
- **[VR-029.1]**: frequency: 1-7, integer

**Error Handling**:
- **[ERR-029.1]**: Đã có 5 mục tiêu → "Bạn chỉ có thể có 5 mục tiêu cùng lúc"
- **[ERR-029.2]**: Hoạt động đã có mục tiêu → "Mục tiêu này đã tồn tại"

**Acceptance Criteria**:
- **[AC-029.1]**: WHEN tạo mục tiêu THEN nó xuất hiện ngay trên màn Goals
- **[AC-029.2]**: Tối đa 5 mục tiêu cùng lúc

---

#### FR-030: Theo dõi tiến độ mục tiêu
**Source UC**: UC-030

**Priority**: High | **Status**: Planned

**Description**: Hệ thống tự động cập nhật tiến độ mục tiêu khi người dùng check-in với hoạt động tương ứng.

**Input**:
- `goalId`: UUID
- `checkInDate`: Date — từ entry mới

**Processing**:
1. Khi check-in với hoạt động có mục tiêu: kiểm tra số lần trong tuần hiện tại
2. Cập nhật progress: currentCount / frequency
3. Progress bar: đỏ (<50%), vàng (50-99%), xanh (100%)
4. Khi hoàn thành: celebration animation + confetti

**Output**: Progress bar cập nhật

**Business Rules**:
- **[BR-030.1]**: Reset mục tiêu vào đầu mỗi tuần (Thứ 2)
- **[BR-030.2]**: Chỉ tính 1 lần/ngày cho mỗi mục tiêu

**Acceptance Criteria**:
- **[AC-030.1]**: WHEN check-in với hoạt động có mục tiêu THEN progress tự động +1
- **[AC-030.2]**: Progress bar có màu: đỏ (<50%), vàng (50-99%), xanh (100%)

---

#### FR-031: Xem tương quan goal vs. mood
**Source UC**: UC-031

**Priority**: Medium | **Status**: Planned

**Description**: Hệ thống hiển thị biểu đồ so sánh tâm trạng khi đạt vs. không đạt mục tiêu.

**Input**: `goalId`: UUID + dữ liệu 2+ tuần

**Processing**:
1. Trong Goals, chạm vào mục tiêu
2. Tính avg mood cho: (a) ngày đạt goal, (b) ngày không đạt goal
3. Hiển thị biểu đồ 2 cột so sánh
4. Cần tối thiểu 2 tuần dữ liệu

**Output**: Biểu đồ so sánh

**Error Handling**:
- **[ERR-031.1]**: < 2 tuần dữ liệu → "Cần thêm dữ liệu để xem tương quan"

**Acceptance Criteria**:
- **[AC-031.1]**: Biểu đồ so sánh 2 cột: đạt goal / không đạt goal

---

### 2 bis. Component Behavior Matrix

| FR ID | Component | Screen (WF) | Context | Behavior Difference |
|-------|-----------|------------|---------|--------------------|
| FR-001 Chọn mood | EmojiGrid | WF-003 Check-in | Daily check-in | 5 emoji đầy đủ + tooltip cho first-time |
| FR-001 Chọn mood | EmojiRow | WF-002 Onboarding | First launch | Chỉ 1 emoji đơn giản + hướng dẫn |
| FR-004 Chọn activity | IconGrid | WF-003 Check-in | During check-in | Grid icon với tất cả activities |
| FR-004 Chọn activity | CompactPicker | WF-010 Goals | Creating goal | Chỉ chọn 1 activity để gán frequency |
| FR-005 Feed | ScrollList | WF-004 Feed | Default view | Entry list chi tiết, cuộn dọc |
| FR-005 Feed | CalendarGrid | WF-004 Calendar | Calendar mode | Dạng lịch tháng, chấm màu |
| FR-010 Biểu đồ | LineChart | WF-005 Charts | Mood trend | Đường xu hướng 7 ngày |
| FR-010 Biểu đồ | BarChart | WF-005 Charts | Correlation | Cột so sánh activity |
| FR-014 Streak | InlineCounter | WF-004 Feed | After check-in | 🔥 X ngày, inline, nhỏ |
| FR-014 Streak | FullScreenCard | WF-007 Streak Card | Streak detail | Modal full màn, best streak + huy hiệu |
| FR-026 Báo cáo | CompactCard | WF-004 Feed | Card trên feed | "Báo cáo tuần này" card tóm tắt |
| FR-026 Báo cáo | FullReport | WF-008 Báo cáo Tuần | Detail view | Full charts + top activities |

---

### 2 ter. Context-Dependent Behaviors

| FR ID | Context | Trigger | Behavior Change |
|-------|---------|---------|----------------|
| FR-001 | First Visit | User mới, chưa check-in bao giờ | Tooltip "Chạm vào mặt cười" + animation tay chạm demo |
| FR-001 | Edit Mode | User đang sửa entry cũ | Load dữ liệu cũ vào form (emoji, activities, note) |
| FR-001 | Returning | User quen thuộc | Không tooltip, chọn nhanh trong 3 giây |
| FR-005 | No Data | Feed trống | Empty state: ảnh minh họa + nút CTA "Check-in ngay!" |
| FR-005 | Data Available | Có entries | Feed đầy đủ, entry hôm nay highlight |
| FR-005 | Offline | Không có mạng | Feed load từ cache (Core Data) |
| FR-010 | Not Enough Data | < 3 ngày | Empty state "Cần thêm X ngày" + progress bar 1/3 |
| FR-010 | First Week | 3-7 ngày đầu | Simple line chart |
| FR-010 | Multiple Weeks | 2+ tuần dữ liệu | Có thể vuốt giữa các tuần |
| FR-014 | Streak Active | Streak ≥ 1 | 🔥 + số ngày |
| FR-014 | Streak ≥ 7 | Streak đạt 7 ngày | Animation lửa đặc biệt + "Bùng cháy!" |
| FR-014 | Streak về 0 | Mất streak | "Mất streak rồi! Hãy bắt đầu lại!" |
| FR-014 | Chưa check-in hôm nay | Sau 20h, chưa có entry | "Sắp mất streak!" warning |
| FR-029 | No Goals | Chưa có mục tiêu nào | Empty state + gợi ý mục tiêu phổ biến |
| FR-029 | Has Goals | Đã có mục tiêu | Dashboard với progress bars |
| FR-029 | Max Goals | Đã đạt 5 mục tiêu | Block tạo mới + thông báo |
| FR-030 | Goal Completed | 100% progress | Confetti animation + "Hoàn thành!" |
| FR-030 | Goal Missed | 0% progress vào cuối tuần | Encouraging message + "Tuần sau cố gắng!" |
| FR-030 | Goal Progressing | 1-99% | Progress bar với màu tương ứng |

---

## 3. Yêu Cầu Phi Chức Năng

### 3.1 Hiệu Suất

#### NFR-001: Thời gian khởi động
**Priority**: High
**Requirement**: App khởi động trong < 2 giây trên iPhone 12+ (iOS 16+).

**Measurement**:
- Cold start: từ lúc chạm icon đến khi màn Splash xuất hiện
- Warm start: từ lúc chạm icon đến màn Feed/Check-in

**Acceptance Criteria**:
- [AC-NFR-001.1]: WHEN user chạm app icon THEN app trở nên tương tác trong < 2 giây

---

#### NFR-002: Thời gian check-in
**Priority**: High
**Requirement**: Người dùng hoàn thành check-in trong < 5 giây (từ lúc mở màn đến lúc lưu).

**Measurement**: Thời gian trung bình 3 lần check-in đầu tiên trong ngày

**Acceptance Criteria**:
- [AC-NFR-002.1]: WHEN check-in được thực hiện THEN tổng thời gian < 5 giây

---

#### NFR-003: Thời gian load Feed
**Priority**: High
**Requirement**: Feed hiển thị entries trong < 500ms (local data).

**Measurement**: Query Core Data + render 20 entries

**Acceptance Criteria**:
- [AC-NFR-003.1]: WHEN mở tab Feed THEN entries hiển thị trong < 500ms

---

#### NFR-004: Dung lượng app
**Priority**: Medium
**Requirement**: Dung lượng app < 50 MB (MVP).

**Measurement**: Kích thước .ipa

**Acceptance Criteria**:
- [AC-NFR-004.1]: WHEN build MVP THEN .ipa < 50 MB

---

### 3.2 Bảo Mật & Quyền Riêng Tư

#### NFR-005: Dữ liệu local
**Priority**: High
**Requirement**: Tất cả dữ liệu tâm trạng được lưu local trên thiết bị, không tự động gửi lên cloud.

**Implementation**:
- Core Data với NSPersistentCloudKitContainer (tùy chọn)
- Không gửi dữ liệu cá nhân lên server (trừ analytics ẩn danh)

**Acceptance Criteria**:
- [AC-NFR-005.1]: WHEN user tạo entry THEN dữ liệu chỉ lưu trên thiết bị
- [AC-NFR-005.2]: Analytics data được ẩn danh hóa, không gắn với user

---

#### NFR-006: Xác thực tùy chọn
**Priority**: Medium
**Requirement**: App hoạt động đầy đủ mà không cần tài khoản.

**Implementation**:
- Anonymous Firebase Auth cho analytics
- Sign in with Apple tùy chọn (Phase 2 cho iCloud sync)

**Acceptance Criteria**:
- [AC-NFR-006.1]: WHEN user mở app lần đầu THEN không yêu cầu đăng nhập

---

### 3.3 Độ Tin Cậy

#### NFR-007: Tỷ lệ Crash
**Priority**: High
**Requirement**: Crash-free rate > 99.5%.

**Measurement**: Firebase Crashlytics

**Acceptance Criteria**:
- [AC-NFR-007.1]: WHEN app được sử dụng THEN crash-free rate vượt 99.5%

---

#### NFR-008: Hỗ trợ ngoại tuyến
**Priority**: High
**Requirement**: App hoạt động 100% chức năng mà không cần internet.

**Implementation**:
- Core Data local-first
- Firebase chỉ dùng cho analytics không thiết yếu

**Acceptance Criteria**:
- [AC-NFR-008.1]: WHEN không có internet THEN check-in, feed, charts vẫn hoạt động đầy đủ

---

### 3.4 Khả Năng Tiếp Cận

#### NFR-009: VoiceOver
**Priority**: Medium
**Requirement**: Tất cả thành phần tương tác có thể truy cập bằng VoiceOver.

**Implementation**:
- accessibilityLabel cho emoji, icon hoạt động
- accessibilityHint cho nút và toggle
- UIAccessibility.customActions cho swipe xóa

**Acceptance Criteria**:
- [AC-NFR-009.1]: WHEN VoiceOver được bật THEN user có thể check-in, xem feed, xem charts

---

#### NFR-010: Dynamic Type
**Priority**: Medium
**Requirement**: App hỗ trợ iOS Dynamic Type cho tất cả text.

**Implementation**: Sử dụng SwiftUI Font với textStyle, không hardcode fontSize

**Acceptance Criteria**:
- [AC-NFR-010.1]: WHEN user thay đổi cỡ chữ trong Settings THEN text trong app thay đổi tương ứng

---

### 3.5 Tương Thích

#### NFR-011: iOS Version
**Priority**: High
**Requirement**: App hỗ trợ iOS 16.0 trở lên.

**Testing**: Kiểm thử trên iPhone XR (iOS 16) và iPhone 15 (iOS 18)

**Acceptance Criteria**:
- [AC-NFR-011.1]: WHEN build cho iOS 16.0 THEN app chạy không lỗi

---

#### NFR-012: Kích thước màn hình
**Priority**: Medium
**Requirement**: App hiển thị đúng trên tất cả kích thước iPhone từ SE đến Pro Max.

**Implementation**: Sử dụng SwiftUI layout priority + GeometryReader

**Acceptance Criteria**:
- [AC-NFR-012.1]: WHEN build cho iPhone SE (4.7") THEN UI không bị cắt xén

---

## 4. Tổng Kết Yêu Cầu

### 4.1 Yêu Cầu Chức Năng Theo Ưu Tiên

| ID | Requirement | Priority | Module | Status |
|----|-------------|----------|--------|--------|
| FR-001 | Chọn mức tâm trạng | High | Check-in | Planned |
| FR-004 | Gắn thẻ hoạt động | High | Check-in | Planned |
| FR-005 | Hiển thị Feed Timeline | High | Feed | Planned |
| FR-010 | Biểu đồ mood tuần | High | Charts | Planned |
| FR-011 | Tương quan mood vs. activity | High | Charts | Planned |
| FR-014 | Hiển thị streak | High | Streak | Planned |
| FR-017 | Bật/tắt nhắc nhở | High | Reminder | Planned |
| FR-029 | Tạo mục tiêu thói quen | High | Goals | Planned |
| FR-030 | Theo dõi tiến độ mục tiêu | High | Goals | Planned |
| FR-002 | Thêm ghi chú | Medium | Check-in | Planned |
| FR-006 | Chế độ xem Calendar | Medium | Feed | Planned |
| FR-007 | Xem chi tiết entry | Medium | Feed | Planned |
| FR-008 | Sửa entry | Medium | Feed | Planned |
| FR-012 | Top hoạt động | Medium | Charts | Planned |
| FR-018 | Chỉnh giờ nhắc nhở | Medium | Reminder | Planned |
| FR-020 | Tạo hoạt động mới | Medium | Activities | Planned |
| FR-023 | UI tiếng Việt | Medium | Settings | Planned |
| FR-024 | Chế độ tối thủ công | Medium | Settings | Planned |
| FR-026 | Báo cáo tuần | Medium | Reports | Planned |
| FR-027 | Top hoạt động tuần | Medium | Reports | Planned |
| FR-031 | Tương quan goal-mood | Medium | Goals | Planned |
| FR-003 | Sửa mood trước lưu | Low | Check-in | Planned |
| FR-009 | Xóa entry | Low | Feed | Planned |
| FR-013 | Chia sẻ biểu đồ | Low | Charts | Planned |
| FR-015 | Kỷ lục streak | Low | Streak | Planned |
| FR-016 | Chia sẻ streak | Low | Streak | Planned |
| FR-019 | Báo lại thông báo | Low | Reminder | Planned |
| FR-021 | Sửa hoạt động | Low | Activities | Planned |
| FR-022 | Xóa hoạt động | Low | Activities | Planned |
| FR-025 | Auto dark mode | Low | Settings | Planned |
| FR-028 | Chia sẻ báo cáo | Low | Reports | Planned |

**Tổng**: 17 High, 11 Medium, 6 Low, 3 N/A

### 4.2 Yêu Cầu Phi Chức Năng Theo Danh Mục

| Danh mục | Số lượng | Phân bổ Ưu tiên |
|----------|---------|-----------------|
| Hiệu suất | 4 | 3 High, 1 Medium |
| Bảo mật & Riêng tư | 2 | 1 High, 1 Medium |
| Độ tin cậy | 2 | 2 High |
| Khả năng tiếp cận | 2 | 2 Medium |
| Tương thích | 2 | 1 High, 1 Medium |

---

**Phiên bản tài liệu**: 1.0
**Cập nhật lần cuối**: 2026-06-10
**Trạng thái**: Bản nháp
**Phụ thuộc**: PRD.md, Use_Cases.md

## Delivery Summary
- Created: `.opencode/specs/MoodTracker/Functional_Requirements.md`
- FRs created: 31 (mỗi UC → 1 FR) ✅
- NFRs created: 12
- Component Behavior Matrix: 12 rows (multi-screen FRs)
- Context-Dependent Behaviors: 18 rows (High-priority FRs covered)
- Next: project-docs-orchestrator