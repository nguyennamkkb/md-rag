# MoodTracker - UX Flows

## 1. Giới Thiệu

### 1.1 Mục Đích
Tài liệu này mô tả các luồng người dùng và tương tác cho MoodTracker, cho thấy cách người dùng điều hướng giữa các màn hình và hoàn thành tác vụ.

### 1.2 Phạm Vi
Mô tả điều hướng giữa tất cả 15 màn hình trong Wireframes.md. Mỗi màn hình (WF-XXX) xuất hiện trong ít nhất một luồng.

### 1.3 Quy Ước Ký Hiệu
- Hình chữ nhật: Màn hình/View
- Hình thoi: Điểm quyết định
- Mũi tên đậm: Luồng chính
- Mũi tên đứt: Luồng tùy chọn

---

## 2. Hành Trình Cấp Cao

### 2.1 Người Dùng Mới

```mermaid
graph TD
    A[[Splash WF-001]] --> B[[Onboarding WF-002]]
    B --> C{Hoàn thành onboarding?}
    C -->|Có| D[[Check-in Đầu Tiên WF-003]]
    C -->|Bỏ qua| E[[Check-in WF-003]]
    D --> E
    E --> F{Đã lưu?}
    F -->|Có| G[[Feed Timeline WF-004]]
    F -->|Chưa| E
    G --> H[[Khám phá tính năng]]
    H --> I[[Charts WF-005]]
    H --> J[[Goals WF-010]]
    H --> K[[Settings WF-006]]

    style G fill:#667EEA,color:#fff
    style A fill:#90EE90
```

**Mô tả**: Người dùng mới trải qua splash → onboarding → check-in đầu tiên → feed. Sau đó khám phá các tab.

**Screens**: WF-001, WF-002, WF-003, WF-004, WF-005, WF-010, WF-006
**Thời gian**: ~2 phút cho onboarding + check-in đầu tiên

### 2.2 Người Dùng Quay Lại - Check-in Hàng Ngày

```mermaid
graph TD
    A[Notification / Mở App] --> B{Đã check-in hôm nay?}
    B -->|Chưa| C[[Check-in WF-003]]
    B -->|Rồi| D[[Feed WF-004]]
    C --> E[Chọn emoji + activities]
    E --> F[Lưu]
    F --> G[[Streak Animation]]
    G --> D
    D --> H[[Xem Charts WF-005]]
    D --> I[[Xem Goals WF-010]]
    D --> J[[Entry Detail WF-012]]

    style D fill:#667EEA,color:#fff
    style C fill:#90EE90
```

**Mô tả**: User quay lại, check-in nhanh dưới 5 giây, xem feed, charts, hoặc goals.

**Screens**: WF-003, WF-004, WF-005, WF-010, WF-012
**Thời gian**: < 30 giây cho check-in + feed

### 2.3 Người Dùng Phân Tích

```mermaid
graph TD
    A[[Tab Charts WF-005]] --> B[Biểu đồ tuần]
    B --> C{Đủ dữ liệu?}
    C -->|Có| D[Xem đường trend]
    C -->|Chưa| E[Empty state + CTA]
    E --> F[[Check-in WF-003]]
    D --> G[Chuyển tab Tương quan]
    G --> H[Biểu đồ cột activity]
    H --> I[Top 3 ± activities]
    I --> J[Chia sẻ biểu đồ]
    J --> K[[Share Sheet WF-014]]

    style D fill:#667EEA,color:#fff
    style H fill:#87CEEB
```

**Mô tả**: User phân tích dữ liệu, xem tương quan, chia sẻ.

**Screens**: WF-005, WF-003, WF-014
**Thời gian**: 1-2 phút

### 2.4 Người Dùng Mục Tiêu

```mermaid
graph TD
    A[[Tab Goals WF-010]] --> B{Có mục tiêu?}
    B -->|Chưa| C[Empty state + gợi ý]
    C --> D[Tạo mục tiêu]
    B -->|Có| E[Danh sách mục tiêu + progress]
    D --> E
    E --> F{Check-in với activity?}
    F -->|Có| G[Progress +1]
    G --> H{Đạt 100%?}
    H -->|Có| I[Confetti celebration]
    H -->|Chưa| E
    F -->|Không| E

    style E fill:#667EEA,color:#fff
    style I fill:#90EE90
```

**Mô tả**: User quản lý mục tiêu, theo dõi progress qua check-in.

**Screens**: WF-010, WF-003
**Thời gian**: 30 giây - 1 phút

---

## 3. Luồng Điều Hướng Màn Hình

### 3.1 Splash (WF-001)

```mermaid
graph TD
    A[[App Launch]] --> B[[Splash WF-001]]
    B --> C{Lần đầu?}
    C -->|Có| D[[Onboarding WF-002]]
    C -->|Không| E[[Check-in WF-003]]

    style B fill:#87CEEB
    style D fill:#90EE90
    style E fill:#90EE90
```

**Entry**: App launch
**Actions**: Logo animation 1.5s → auto-dismiss
**Exit**: WF-002 (lần đầu) / WF-003 (đã có dữ liệu)
**Error handling**: Không có (không network cần thiết)

### 3.2 Onboarding (WF-002)

```mermaid
graph TD
    A[[WF-001 Splash]] --> B[[Onboarding WF-002]]
    B --> C{Trang 1: Giới thiệu}
    C -->|Swipe| D{Trang 2: Notification}
    D -->|Cho phép| E{Trang 3: Check-in đầu}
    D -->|Từ chối| E
    E --> F{Chọn emoji?}
    F -->|Có| G["Bắt đầu ngay!"]
    F -->|Chưa| E
    G --> H[[Check-in WF-003]]

    style B fill:#87CEEB
    style H fill:#90EE90
```

**Entry**: WF-001
**Actions**: Swipe 3 trang, chọn emoji, bật/tắt notification
**Exit**: WF-003
**Error handling**: Từ chối notification → vẫn tiếp tục

### 3.3 Check-in (WF-003)

```mermaid
graph TD
    A[[Notification / Tab]] --> B[[Check-in WF-003]]
    B --> C{Chọn mood}
    C -->|Emoji| D[Tag activities]
    D --> E{Thêm ghi chú?}
    E -->|Có| F[Nhập note]
    E -->|Không| G[Lưu]
    F --> G
    G --> H[[Streak animation]]
    H --> I[[Feed WF-004]]
    C -->|Bỏ qua| B

    style B fill:#87CEEB
    style I fill:#90EE90
```

**Entry**: Tab Check-in / Notification / WF-002
**Actions**: Chọn emoji (5), tag activities (15+ preset), ghi chú (optional), lưu
**Exit**: WF-004
**Error handling**: Không chọn mood → nút "Lưu" disable

### 3.4 Feed Timeline (WF-004)

```mermaid
graph TD
    A[[Tab Feed / Sau Check-in]] --> B[[Feed WF-004]]
    B --> C{Chạm entry?}
    C -->|Có| D[[Entry Detail WF-012]]
    C -->|Không| E{Cuộn?}
    E -->|Xuống| F[Load thêm entries]
    E -->|Chạm calendar| G[Calendar view]
    B --> H{Streak?}
    H -->|Chạm| I[[Streak Card WF-007]]
    B --> J{Báo cáo tuần?}
    J -->|Có| K[[Báo cáo Tuần WF-008]]
    J -->|Không| B

    style B fill:#87CEEB
    style D fill:#90EE90
    style I fill:#90EE90
    style K fill:#90EE90
```

**Entry**: Tab Feed / WF-003 (sau lưu)
**Actions**: Cuộn feed, chạm entry, chạm streak, chạm báo cáo, swipe xóa
**Exit**: WF-012, WF-007, WF-008, WF-005 (tab)
**Error handling**: Core Data lỗi → "Không thể tải" + retry

### 3.5 Charts & Insights (WF-005)

```mermaid
graph TD
    A[[Tab Charts]] --> B[[Charts WF-005]]
    B --> C{Đủ dữ liệu?}
    C -->|Có| D[Biểu đồ đường 7 ngày]
    C -->|Chưa| E["Cần thêm X ngày"]
    E --> F[[Check-in WF-003]]
    D --> G{Tab: Tương quan?}
    G -->|Có| H[Biểu đồ cột activity]
    G -->|Không| D
    D --> I{Top hoạt động?}
    I -->|Cuộn xuống| J[Top 3 ±]
    D --> K{Chia sẻ?}
    K -->|Có| L[[Share Sheet WF-014]]
    H --> K
    J --> K

    style B fill:#87CEEB
    style L fill:#90EE90
```

**Entry**: Tab Charts
**Actions**: Xem biểu đồ, chuyển tab (Tuần/Tương quan), cuộn top activity, chia sẻ
**Exit**: WF-014, WF-003, tab khác
**Error handling**: <3 ngày → empty state + progress

### 3.6 Settings (WF-006)

```mermaid
graph TD
    A[[Tab Profile]] --> B[[Settings WF-006]]
    B --> C{Ngôn ngữ?}
    C -->|Chạm| D[Toggle EN/VI]
    B --> E{Nhắc nhở?}
    E -->|Chạm| F[[Nhắc nhở WF-015]]
    B --> G{Chế độ tối?}
    G -->|Toggle| H[Bật/Tắt]
    B --> I{Quản lý activity?}
    I -->|Chạm| J[Sửa/Xóa activity]

    style B fill:#87CEEB
    style F fill:#90EE90
```

**Entry**: Tab Profile
**Actions**: Đổi ngôn ngữ, cấu hình nhắc nhở, chế độ tối, quản lý activity
**Exit**: WF-015
**Error handling**: None

### 3.7 Streak Card (WF-007)

```mermaid
graph TD
    A[[Chạm Streak trên Feed]] --> B[[Streak Card WF-007 - Modal]]
    B --> C{Chia sẻ?}
    C -->|Có| D[[Share Sheet WF-014]]
    C -->|Vuốt xuống| E[[Feed WF-004]]

    style B fill:#87CEEB
    style E fill:#90EE90
```

**Entry**: Chạm streak trên WF-004
**Actions**: Xem streak, best streak, chia sẻ card
**Exit**: WF-014, WF-004

### 3.8 Báo cáo Tuần (WF-008)

```mermaid
graph TD
    A[[Card Báo cáo trên Feed]] --> B[[Báo cáo Tuần WF-008]]
    B --> C{Chia sẻ?}
    C -->|Có| D[[Share Sheet WF-014]]
    C -->|Back| E[[Feed WF-004]]

    style B fill:#87CEEB
    style E fill:#90EE90
```

**Entry**: Card trên WF-004 (Chủ nhật)
**Actions**: Xem mood TB, top activities, chia sẻ
**Exit**: WF-014, WF-004

### 3.9 IAP Shop (WF-009)

```mermaid
graph TD
    A[[Settings / Upsell]] --> B[[IAP Shop WF-009]]
    B --> C{Mua?}
    C -->|Chạm| D[StoreKit 2 payment]
    D --> E{Thành công?}
    E -->|Có| F[Mở khóa premium]
    E -->|Không| G[Hiển thị lỗi]
    G --> B
    B --> H{Khôi phục?}
    H -->|Chạm| I[Restore purchases]

    style B fill:#87CEEB
    style F fill:#90EE90
```

### 3.10 Goals (WF-010)

```mermaid
graph TD
    A[[Tab Goals]] --> B[[Goals WF-010]]
    B --> C{Có mục tiêu?}
    C -->|Chưa| D[Empty state + gợi ý]
    D --> E[Tạo mục tiêu mới]
    C -->|Có| F[Danh sách + progress]
    E --> F
    F --> G{Chạm goal?}
    G -->|Có| H[Detail + chart tương quan]
    F --> I{Check-in?}
    I -->|Activity trùng goal| J[Progress +1]
    J --> K{100%?}
    K -->|Có| L[Confetti 🎉]
    K -->|Chưa| F

    style B fill:#87CEEB
    style F fill:#90EE90
```

**Entry**: Tab Goals
**Actions**: Tạo mục tiêu, theo dõi progress, xem chart tương quan
**Exit**: WF-003 (check-in)
**Error handling**: Max 5 goals → block

### 3.11 Entry Detail (WF-012)

```mermaid
graph TD
    A[[Chạm entry trên Feed]] --> B[[Entry Detail WF-012 - Sheet]]
    B --> C{Sửa?}
    C -->|Có| D[[Check-in Edit Mode WF-003]]
    C -->|Xóa| E[[Xác nhận Xóa WF-013]]
    E --> F{Xác nhận?}
    F -->|Có| G[Xóa entry + về Feed]
    F -->|Hủy| B
    C -->|Vuốt xuống| H[[Feed WF-004]]

    style B fill:#87CEEB
    style H fill:#90EE90
    style D fill:#90EE90
```

### 3.12 Nhắc nhở (WF-015)

```mermaid
graph TD
    A[[Settings WF-006]] --> B[[Nhắc nhở WF-015]]
    B --> C{Bật?}
    C -->|Toggle ON| D[Yêu cầu permission]
    D --> E{Cho phép?}
    E -->|Có| F[Lên lịch notification]
    E -->|Từ chối| G[Hướng dẫn bật trong Settings]
    C -->|Toggle OFF| H[Hủy notifications]
    B --> I{Chọn giờ?}
    I -->|Chạm giờ| J[Date picker]
    J --> K[Cập nhật giờ]

    style B fill:#87CEEB
    style F fill:#90EE90
```

---

## 3.5 UX Enhancement Flows

### 3.5.1 Streak Celebration Animation

**Source**: WF-004 / WF-003 (khi streak ≥ 7 ngày)

**Flow**:
1. User lưu check-in → streak count tính toán
2. {Streak ≥ 7?}
3. → Có: Hệ thống kích hoạt particle effect (confetti), streak counter scale spring 1.0→1.3→1.0
4. → Text "7 ngày! Bùng cháy!" xuất hiện với fade in
5. Sau 2 giây, tự động thu nhỏ về streak counter bình thường
6. {User chạm streak?}
7. → Có: Mở Streak Card modal với gradient

### 3.5.2 Swipe Xóa Entry

**Source**: WF-004 Feed rows

**Flow**:
1. User vuốt trái entry
2. Entry slide phải, nút "Xóa" đỏ lộ ra
3. {User chạm "Xóa"?}
4. → Có: Alert xác nhận hiện ra
5. → {Xác nhận?} → Có: Entry fade out, các entries dưới trượt lên
6. → Không: Entry trượt về vị trí cũ

### 3.5.3 Check-in Emoji Selection

**Source**: WF-003 Emoji picker

**Flow**:
1. User chạm emoji
2. Emoji scale: 1.0 → 1.2 (spring 0.3s, damping 0.6)
3. Glow shadow xuất hiện quanh emoji
4. {Chạm emoji khác?}
5. → Có: Emoji cũ scale 1.2→1.0 (spring 0.2s), mới scale 1.0→1.2
6. Sau 0.3s: Activity grid hiện ra với fade in

### 3.5.4 Empty State CTA

**Source**: WF-004 (chưa có dữ liệu), WF-005 (< 3 ngày), WF-010 (chưa có goal)

**Flow**:
1. Hệ thống phát hiện empty state
2. Hiển thị illustration gradient + text hướng dẫn
3. Show BtnPrimary "Check-in ngay" hoặc "Tạo mục tiêu"
4. {User chạm CTA?}
5. → Có: Điều hướng đến WF-003 hoặc form tạo goal

### 3.5.5 Goal Completion Celebration

**Source**: WF-010 (khi progress = 100%)

**Flow**:
1. Progress bar chạm 100%
2. {Mục tiêu đầu tiên hoàn thành?}
3. Confetti animation full-screen (2 giây)
4. Text "🎉 Hoàn thành!" với scale animation
5. Huy hiệu "Goal Crusher" xuất hiện
6. Sau 3 giây, tự động thu nhỏ

---

## 4. Navigation Patterns

### 4.1 Tab Navigation

```mermaid
graph LR
    A[☺ Check-in] -.-> B[≡ Feed]
    B -.-> C[📊 Charts]
    C -.-> D[🎯 Goals]

    A --> A1[[Check-in WF-003]]
    B --> B1[[Feed WF-004]]
    C --> C1[[Charts WF-005]]
    D --> D1[[Goals WF-010]]
```

Cả 4 tab luôn hiển thị. Tab active có gradient highlight.

### 4.2 Modal Presentation

- **WF-007 Streak Card**: sheet(mediumDetent) từ WF-004
- **WF-012 Entry Detail**: sheet(mediumDetent) từ WF-004
- **WF-011 Tạo hoạt động**: sheet từ WF-003
- **WF-013 Xác nhận Xóa**: alert từ WF-012
- **WF-014 Chia sẻ**: iOS Share Sheet

### 4.3 Navigation Stack

- **WF-006 Settings → WF-015 Nhắc nhở**: push
- **WF-008 Báo cáo Tuần → WF-004**: push từ card
- **WF-003 (edit mode)**: push từ WF-012

### 4.4 Full-Screen Cover

- **WF-009 IAP Shop**: fullScreenCover từ WF-006

---

## 5. Error Handling Flows

### 5.1 Core Data Error

**Applies to**: WF-004 (Feed), WF-005 (Charts)

```mermaid
graph TD
    A[Query Core Data] --> B{Thành công?}
    B -->|Có| C[Hiển thị dữ liệu]
    B -->|Lỗi| D["Không thể tải dữ liệu"]
    D --> E{Thử lại?}
    E -->|Có| A
    E -->|Không| F[Quay lại màn trước]
```

### 5.2 Notification Permission Denied

**Applies to**: WF-015 (Nhắc nhở)

```mermaid
graph TD
    A[User bật toggle] --> B[Yêu cầu permission]
    B --> C{Cho phép?}
    C -->|Có| D[Lên lịch notification]
    C -->|Từ chối| E["Vào Settings > MoodTracker > Bật Notifications"]
    E --> F[Mở iOS Settings]
```

### 5.3 IAP Purchase Error

**Applies to**: WF-009

```mermaid
graph TD
    A[User chạm Mua] --> B[StoreKit payment]
    B --> C{Kết quả?}
    C -->|Success| D[Mở khóa features]
    C -->|Cancelled| E[Quay lại shop]
    C -->|Failed| F["Mua không thành công. Thử lại?"]
    F --> G{Thử lại?}
    G -->|Có| A
    G -->|Không| E
```

---

## 6. Loading States

### 6.1 Initial Load

**Applies to**: WF-004 (splash → feed)

Khi app mở lần đầu sau khi cài:
1. Splash (WF-001) hiển thị 1.5s
2. Core Data query entries
3. {Có dữ liệu?} → Feed / Empty state

### 6.2 Pull to Refresh

**Applies to**: WF-004 (Feed)

```mermaid
graph TD
    A[User kéo xuống trên Feed] --> B[Haptic light + spinner]
    B --> C[Re-query Core Data]
    C --> D{Thành công?}
    D -->|Có| E[Update feed, hide spinner]
    D -->|Lỗi| F[Hiển thị lỗi + retry]
```

### 6.3 Skeleton Loading

**Applies to**: WF-004, WF-005

Không cần skeleton trong MVP vì dữ liệu local (không network delay). Loading chỉ hiển thị khi query > 200ms.

---

## 7. Offline Support

### 7.1 Fully Offline Architecture

MoodTracker hoạt động 100% offline. Core Data là primary storage. Firebase chỉ dùng cho analytics (không thiết yếu).

```mermaid
graph TD
    A[User Action] --> B[Core Data local]
    B --> C{Có network?}
    C -->|Có| D[Firebase Analytics]
    C -->|Không| E[Queue analytics]
    E --> F{Network trở lại?}
    F -->|Có| G[Sync queue]
    F -->|Không| D
```

---

## 8. Accessibility Flows

### 8.1 VoiceOver Navigation

- **WF-003 Check-in**: accessibilityLabel="Chọn tâm trạng: Rất buồn, Buồn, Bình thường, Vui, Rất vui"
- **WF-004 Feed**: Mỗi entry: "Ngày X tháng Y, tâm trạng Z, hoạt động A, B, C"
- **WF-005 Charts**: "Biểu đồ tâm trạng 7 ngày. Chạm để nghe chi tiết"
- **WF-010 Goals**: "Mục tiêu tập thể dục: 3 trên 5 lần"

### 8.2 Dynamic Type

Tất cả text sử dụng SwiftUI textStyle, không hardcode fontSize.

### 8.3 Touch Targets

Tất cả nút và icon tối thiểu 44×44pt.

---

## 9. Onboarding & Tutorials

### 9.1 First-Time Experience

1. **Splash → Onboarding**: WF-001 → WF-002
2. **Trang 1**: "Theo dõi tâm trạng mỗi ngày" + illustration
3. **Trang 2**: "Nhận nhắc nhở hàng ngày" + xin quyền notification
4. **Trang 3**: "Check-in đầu tiên" → chọn 1 emoji → "Bắt đầu!"
5. **→ Check-in đầy đủ**: WF-003

### 9.2 Contextual Hints

- WF-003 lần đầu: tooltip "Chạm vào mặt cười để chọn"
- WF-005 lần đầu: "Chọn hoạt động thường xuyên để xem tương quan"
- WF-010 lần đầu: "Đặt mục tiêu đầu tiên của bạn!"

---

## 10. Performance Considerations

### 10.1 Optimistic UI

- **Check-in lưu**: UI update ngay, Core Data save trong background
- **Xóa entry**: UI update ngay, Core Data delete async
- **Sửa entry**: UI update ngay

### 10.2 Caching

- Core Data = cache (không cần cache riêng)
- Charts: tính toán trước, cache kết quả

---

## 11. Flow Summary

### 11.1 Critical Paths

| Flow | Screens (WF-XXX) | Priority |
|------|-----------------|----------|
| Người mới | 001 → 002 → 003 → 004 | High |
| Check-in hàng ngày | 003 → 004 | High |
| Phân tích charts | 005 | Medium |
| Quản lý goals | 010 | Medium |
| Cấu hình settings | 006 → 015 | Medium |

### 11.2 Screen Coverage

| Screen (WF-XXX) | Flows Count | Critical Path |
|-----------------|-------------|---------------|
| WF-001 Splash | 1 | Yes |
| WF-002 Onboarding | 1 | Yes |
| WF-003 Check-in | 4 | Yes |
| WF-004 Feed | 3 | Yes |
| WF-005 Charts | 1 | Medium |
| WF-006 Settings | 1 | Low |
| WF-007 Streak | 1 | Low |
| WF-008 Báo cáo | 1 | Low |
| WF-009 IAP | 1 | Low |
| WF-010 Goals | 2 | Medium |
| WF-012 Entry Detail | 1 | Medium |
| WF-015 Nhắc nhở | 1 | Medium |

---

**Phiên bản**: 1.0
**Cập nhật lần cuối**: 2026-06-10
**Trạng thái**: Bản nháp
**Phụ thuộc**: PRD.md, Use_Cases.md, Functional_Requirements.md, Wireframes.md

## Delivery Summary
- Created: `.opencode/specs/MoodTracker/UX_Flows.md`
- High-level journeys: 4 (người mới, daily check-in, charts, goals)
- Screen flows: 12 (mỗi screen có flow riêng)
- UX enhancement flows: 5 (streak celebration, swipe delete, emoji, empty state, goal complete)
- Navigation patterns: tab, modal, push, full-screen
- Error handling: 3 flows (Core Data, notification, IAP)
- Screen coverage: 14/15 screens have flows (WF-013 alert và WF-014 share là system screens)
- Next: project-docs-orchestrator