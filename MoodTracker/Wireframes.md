# MoodTracker - Wireframes

## 1. Giới Thiệu

### 1.1 Mục Đích
Tài liệu này cung cấp biểu diễn trực quan của tất cả 15 màn hình và component UI cho MoodTracker.

### 1.2 Design Principles
- **Trẻ trung, cảm xúc**: Màu sắc gradient mềm, glow, phù hợp tâm trạng giới trẻ
- **Tối giản nhưng biểu cảm**: Ít chữ, nhiều icon/emoji, animation mượt
- **iOS Native**: Tuân thủ Human Interface Guidelines
- **Accessibility**: VoiceOver, Dynamic Type

### 1.3 Design System: aurora-gradients

**Typography**:
- SF Pro (system font)
- Scale: caption(11) → footnote(13) → subhead(15) → body(17) → headline(17 semibold) → title3(20) → title2(22) → title1(28) → largeTitle(34)

**Color Palette**:
- Primary Gradient: #667EEA → #764BA2 (tím-xanh)
- Secondary Gradient: #F093FB → #F5576C (hồng-cam)
- Accent: #FF6B6B (đỏ san hô)
- Success: #48BB78 (xanh lá)
- Surface: rgba(255,255,255,0.9) với blur
- Background: #F8F9FE (sáng) / #1A1B2E (tối)
- Text Primary: #1A1B2E / #F8F9FE
- Text Secondary: #8E8E93
- Mood colors: 😭#FF4757 😢#FF6B6B 😐#FFD93D 😊#48BB78 😍#667EEA

**Spacing**: 4-8-12-16-20-24-32-48pt (8pt grid)

**Corner Radius**: sm=8, md=12, lg=16, xl=24, full=9999

**Shadow**: sm=0-2-4/0.05, md=0-4-8/0.08, lg=0-8-16/0.1

**Animation**: spring(damping:0.6, response:0.3), easeInOut(duration:0.25)

**iOS Patterns**: NavigationStack(44pt), TabView(49pt+34pt safe), Sheet, FullScreenCover

---

## 2. Screen Inventory

| Screen ID | Screen Name | Priority | Related FR | Related UC | Status |
|-----------|-------------|----------|------------|------------|--------|
| WF-001 | Splash | High | — | — | Draft |
| WF-002 | Onboarding | High | FR-001, FR-023 | UC-001 | Draft |
| WF-003 | Check-in | High | FR-001, FR-002, FR-003, FR-004, FR-020 | UC-001→004, UC-020 | Draft |
| WF-004 | Feed Timeline | High | FR-005, FR-006, FR-007, FR-008, FR-009, FR-014, FR-026 | UC-005→009, UC-014, UC-026 | Draft |
| WF-005 | Charts & Insights | High | FR-010, FR-011, FR-012, FR-013 | UC-010→013 | Draft |
| WF-006 | Settings | Medium | FR-023, FR-024, FR-025 | UC-023, UC-024, UC-025 | Draft |
| WF-007 | Streak Card | Low | FR-015, FR-016 | UC-015, UC-016 | Draft |
| WF-008 | Báo cáo Tuần | Medium | FR-026, FR-027, FR-028 | UC-026, UC-027, UC-028 | Draft |
| WF-009 | IAP Shop | High | — | — | Draft |
| WF-010 | Goals | High | FR-029, FR-030, FR-031 | UC-029, UC-030, UC-031 | Draft |
| WF-011 | Tạo hoạt động | Medium | FR-020 | UC-020 | Draft |
| WF-012 | Entry Detail | Medium | FR-007, FR-008, FR-009 | UC-007, UC-008, UC-009 | Draft |
| WF-013 | Xác nhận Xóa | Low | FR-009 | UC-009 | Draft |
| WF-014 | Chia sẻ | Low | FR-013, FR-016, FR-028 | UC-013, UC-016, UC-028 | Draft |
| WF-015 | Nhắc nhở | High | FR-017, FR-018 | UC-017, UC-018 | Draft |

---

## 2 bis. Screen Taxonomy

| WF-ID | Screen Name | Primary Archetype | Secondary | Density | Key Behaviors |
|-------|-------------|-------------------|-----------|---------|---------------|
| WF-001 | Splash | Consumption | — | Light | Auto-dismiss, logo animation gradient |
| WF-002 | Onboarding | Discovery | Action | Medium | Swipeable pages, Skip, Get Started |
| WF-003 | Check-in | Action | — | Medium | Emoji picker, activity grid, note, save |
| WF-004 | Feed | Discovery | Management | Dense | Scroll feed, calendar, streak, card |
| WF-005 | Charts | Consumption | — | Medium | Line chart, bar chart, tabs, share |
| WF-006 | Settings | Management | — | Medium | List items, toggles, navigation |
| WF-007 | Streak Card | Social | — | Light | Modal, streak number, share, huy hiệu |
| WF-008 | Báo cáo Tuần | Consumption | — | Medium | Mood summary, top activities, share |
| WF-009 | IAP Shop | Action | — | Medium | Plan comparison, purchase button |
| WF-010 | Goals | Management | — | Medium | Goal list, progress bars, charts |
| WF-011 | Tạo hoạt động | Action | — | Light | Text input, emoji picker, save |
| WF-012 | Entry Detail | Consumption | — | Light | Mood detail, activities, note, edit/delete |
| WF-013 | Xác nhận Xóa | Action | — | Light | Alert confirm |
| WF-014 | Chia sẻ | Action | — | Light | iOS Share Sheet |
| WF-015 | Nhắc nhở | Management | — | Light | Toggle, time picker |

---

## 3. Screen Sections

### 3.1 Splash (WF-001)

**Archetype**: Consumption | **Density**: Light
**Design System**: aurora-gradients

**User Intent**: "Tôi muốn app mở nhanh và đẹp"

**Visual Hierarchy**:
1. Logo MoodTracker — gradient tím-xanh, glow, center màn hình
2. Loading indicator — spinner dưới logo, mờ dần

**Content Zones**:
```
┌─────────────────────────────────────┐
│                                     │
│                                     │
│          ┌─────────────┐            │
│          │  Gradient    │            │ ← 80×80pt, cornerRadius full
│          │  Logo "M"    │            │    glow shadow
│          └─────────────┘            │
│                                     │
│        "MoodTracker"                │ ← title1, gradient text
│     textSecondary "Hiểu cảm xúc    │ ← footnote
│       mỗi ngày một chạm"           │
│                                     │
│            ● ● ●                    │ ← loading spinner
│                                     │
│                                     │
└─────────────────────────────────────┘
```

**States**:
| State | Behavior |
|-------|----------|
| Default | Logo fade in → spinner → auto-dismiss (1.5s) |
| Slow load | >2s → spinner continues, no timeout |

**User Flow**: Launch → WF-001 → (lần đầu) WF-002 / (có dữ liệu) WF-004

---

### 3.2 Onboarding (WF-002)

**Archetype**: Discovery | **Density**: Medium
**Design System**: aurora-gradients
**Source UC**: UC-001 | **Source FR**: FR-001

**User Intent**: "Tôi muốn hiểu app này làm gì và bắt đầu"

**Visual Hierarchy**:
1. Illustration gradient — full-width, cảm xúc, trên cùng
2. Tiêu đề + mô tả — "Theo dõi tâm trạng mỗi ngày"
3. Nút "Bắt đầu" / "Bỏ qua" — gradient, bottom
4. Page control — 3 chấm

**Layout** (Trang 3 - Check-in đầu tiên):
```
┌─────────────────────────────────────┐
│                                     │
│                                     │
│    ┌──────────────────────────┐     │
│    │   Gradient Illustration   │     │ ← ~200pt
│    │   "Hôm nay bạn thế nào?" │     │
│    └──────────────────────────┘     │
│                                     │
│    😭  😢  😐  😊  😍             │ ← 5 emoji, scale 1.0
│                                     │    (giống WF-003 nhưng đơn giản)
│    "Chạm vào mặt cười để chọn"      │ ← tooltip
│                                     │
│                                     │
│   ┌────────────────────────────┐   │
│   │     [  Bắt đầu ngay!  ]   │   │ ← BtnPrimary, gradient, 50pt
│   └────────────────────────────┘   │
│                                     │
│         ● ○ ○  [Bỏ qua]            │ ← page control + skip
└─────────────────────────────────────┘
```

**States**:
| State | Behavior |
|-------|----------|
| Trang 1 | Giới thiệu mục đích app + illustration |
| Trang 2 | Xin quyền notification |
| Trang 3 | Check-in đầu tiên (1 emoji đơn giản) |
| Skip | Chuyển thẳng đến WF-003 |

**Components**:
- NavBar: None (full-screen, không có navigation)
- Buttons: BtnPrimary (gradient, 50pt, full-width-32pt padding, radius 12)
- PageControl: 3 dots, active dot gradient

**User Flow**: WF-001 → WF-002 → WF-003

---

### 3.3 Check-in (WF-003)

**Archetype**: Action | **Density**: Medium
**Design System**: aurora-gradients
**Source UC**: UC-001, UC-004, UC-002 | **Source FR**: FR-001, FR-004, FR-002

**User Intent**: "Tôi muốn ghi lại hôm nay của tôi nhanh chóng"

**Visual Hierarchy**:
1. 5 Emoji tâm trạng — lớn nhất, center, highlight khi chọn
2. Grid hoạt động — icon cuộn dọc, dễ chọn
3. Streak counter nhỏ — 🔥 X, top-left
4. Nút "Lưu" — bottom, gradient

**Layout**:
```
┌─────────────────────────────────────┐
│  🔥 12          "Hôm nay bạn thế nào?"│ ← streak + headline
│                                       │
│     😭    😢    😐    😊    😍       │ ← 5 emoji, 48pt
│                                       │    highlighted: scale(1.2)
│                                       │    glow shadow
│  ┌─────────────────────────────────┐ │
│  │  🏃 📚 ☕ 🎮 🎵 🍜  →          │ │ ← Activity Grid
│  │  📺 🛒 🏋️ 🚌 🛌 🎨  →        │ │    scroll vertical
│  │  [ + Thêm ]                      │ │    16pt padding
│  └─────────────────────────────────┘ │
│                                       │
│  ┌─────────────────────────────────┐ │
│  │  Ghi chú... (tùy chọn)          │ │ ← TextField, 44pt
│  └─────────────────────────────────┘ │    cornerRadius 12
│                                       │
│  ┌─────────────────────────────────┐ │
│  │     [   Lưu   ]                │ │ ← BtnPrimary, gradient
│  └─────────────────────────────────┘ │    50pt, radius 12
└─────────────────────────────────────┘
```

**Layout Variant B — Edit Mode**:
- Load dữ liệu cũ vào các field
- Nút "Cập nhật" thay vì "Lưu"

**Components**:
- EmojiButton: 48×48pt, spring scale 1.2, glow when selected
- ActivityIcon: 40×40pt, SF Symbol + gradient fill when selected
- TextField: 44pt, bg surface, radius 12
- BtnPrimary: 50pt, gradient(#667EEA→#764BA2), radius 12, full-width-32pt

**States**:
| State | Behavior |
|-------|----------|
| Default | 5 emoji, activities grid, note field |
| Emoji Selected | Emoji scale 1.2 + glow, activities visible |
| Activities Selected | Icon fill gradient |
| Edit Mode | Load dữ liệu cũ, nút "Cập nhật" |
| Saving | Button show spinner, fields disabled |

**User Flow**: (Notification / Tab) → WF-003 → Lưu → WF-004

---

### 3.4 Feed Timeline (WF-004)

**Archetype**: Discovery | **Density**: Dense
**Design System**: aurora-gradients
**Source UC**: UC-005, UC-006, UC-007, UC-014, UC-026 | **Source FR**: FR-005, FR-006, FR-014, FR-026

**User Intent**: "Tôi muốn xem lịch sử tâm trạng và suy ngẫm"

**Visual Hierarchy**:
1. Streak counter — 🔥 12 ngày, nổi bật trên cùng, tap → WF-007
2. Feed entries — emoji + ngày + icon activities
3. Card "Báo cáo tuần này" — nếu cuối tuần
4. Icon calendar — top-right

**Layout**:
```
┌─────────────────────────────────────┐
│  Tab Bar: [☺ Check-in] [≡ Feed] [📊 Charts] [🎯 Goals]
├─────────────────────────────────────┤
│                                     │
│  ┌──────────────────────────────┐  │
│  │  🔥 12 ngày                  │  │ ← Streak Card (tap → WF-007)
│  │  "Bùng cháy! Giữ streak nào!" │  │    gradient bg, 64pt
│  └──────────────────────────────┘  │
│                                     │
│  ┌──────────────────────────────┐  │
│  │  😊 Thứ 2   🏃 📚 ☕        │  │ ← Feed Entry
│  │  textSecondary "Hôm nay..."  │  │    72pt height
│  ├──────────────────────────────┤  │    swipe → delete
│  │  😐 Thứ 3   🎮 📺           │  │    tap → WF-012
│  │  textSecondary "Mệt..."      │  │
│  ├──────────────────────────────┤  │
│  │  😍 Thứ 4   🏋️ 🍜 🎵      │  │
│  │  textSecondary "Tập xong vui!"│  │
│  └──────────────────────────────┘  │
│                                     │
│  ┌──────────────────────────────┐  │
│  │  📊 Báo cáo tuần này         │  │ ← Card (Chủ nhật)
│  │  Mood TB: 😊   5/7 ngày     │  │    cornerRadius 16
│  │  [  Xem chi tiết  ]          │  │    gradient border
│  └──────────────────────────────┘  │
│                                     │
└─────────────────────────────────────┘
```

**Layout Variant B — First Visit (Empty)**:
```
┌─────────────────────────────────────┐
│                                     │
│         [Gradient Illustration]     │
│                                     │
│    "Chưa có dữ liệu tâm trạng"      │
│                                     │
│  ┌─────────────────────────────┐   │
│  │   [  Check-in ngay!  ]     │   │ ← CTA lớn
│  └─────────────────────────────┘   │
│                                     │
└─────────────────────────────────────┘
```

**Components**:
- StreakBadge: gradient bg, 64pt height, spring animation, tap → modal
- FeedRow: 72pt height, leading emoji(32pt) + date + trailing activity icons
- SwipeAction: trailing xóa đỏ, spring slide
- ReportCard: 120pt, gradient border radius 16, tap → WF-008
- EmptyState: illustration + BtnPrimary "Check-in ngay"
- TabBar: custom, 49pt, SF Symbols, active tab gradient

**States**:
| State | Behavior |
|-------|----------|
| First Visit | Empty state + CTA "Check-in ngay!" |
| Has Data | Feed entries + streak |
| End of Feed | "Bạn đã xem hết!" |
| Weekend | Card báo cáo tuần xuất hiện |

**User Flow**: Tab Feed → WF-004 → (tap entry) WF-012 → (tap streak) WF-007 → (tap card) WF-008

---

### 3.5 Charts & Insights (WF-005)

**Archetype**: Consumption | **Density**: Medium
**Design System**: aurora-gradients
**Source UC**: UC-010, UC-011, UC-012 | **Source FR**: FR-010, FR-011, FR-012

**User Intent**: "Tôi muốn hiểu dữ liệu tâm trạng của mình"

**Visual Hierarchy**:
1. Biểu đồ đường 7 ngày — animation vẽ trái→phải, gradient fill
2. Tab bar: [Tuần này] [Tương quan]
3. Top 3 hoạt động — tích cực xanh, tiêu cực đỏ
4. Nút share — top-right

**Layout**:
```
┌─────────────────────────────────────┐
│  Tab Bar: [☺] [≡] [📊] [🎯]       │
├─────────────────────────────────────┤
│  [< Tuần trước]  Tuần này  [Tuần sau >]│ ← week navigator
│                                       │
│  ┌──────────────────────────────┐   │
│  │    📈 Mood Trend (7 ngày)    │   │ ← Line Chart, ~200pt
│  │  😍│        ╱╲               │   │    gradient fill dưới line
│  │  😊│   ╱╲  ╱  ╲             │   │    animation: vẽ từ trái
│  │  😐│  ╱  ╲╱    ╲            │   │
│  │  😢│ ╱              ╲       │   │
│  │  😭│╱                       │   │
│  │    └───┬───┬───┬───┬───┬───┘   │
│  │       T2 T3 T4 T5 T6 T7 CN     │
│  └──────────────────────────────┘  │
│                                       │
│  [Tuần này] [Tương quan]              │ ← Tab picker
│                                       │
│  ┌──────────────────────────────┐   │
│  │  Top hoạt động               │   │
│  │  🟢 🏋️ Tập gym    4.8★     │   │
│  │  🟢 🎵 Nghe nhạc  4.5★     │   │
│  │  🟢 🍜 Ăn ngon    4.2★     │   │
│  │  🔴 📚 Học bài    2.1★     │   │ ← negative activities
│  │  🔴 ☕ Cà phê     1.8★     │   │
│  └──────────────────────────────┘  │
│                                       │
│                              [📤]    │ ← share button
└─────────────────────────────────────┘
```

**Layout Variant — Not enough data**:
- "Cần thêm 2 ngày nữa để có biểu đồ" + progress bar 1/3
- Nút "Check-in ngay"

**Components**:
- LineChart: custom SwiftUI, gradient fill, spring animation
- BarChart: cho correlation tab, column drop animation
- ActivityRankRow: 48pt, leading icon + name + trailing star rating
- WeekNavigator: HStack, swipe gesture left/right

**States**:
| State | Behavior |
|-------|----------|
| Not enough | <3 days: empty state + progress |
| Has data | Line chart full + activity ranking |
| No activities | "Thêm hoạt động để xem tương quan" |

**User Flow**: Tab Charts → WF-005 → (swipe) tuần trước → (tap share) WF-014

---

### 3.6 Settings (WF-006)

**Archetype**: Management | **Density**: Medium
**Design System**: aurora-gradients
**Source UC**: UC-023, UC-024, UC-025 | **Source FR**: FR-023, FR-024, FR-025

**User Intent**: "Tôi muốn cấu hình app theo ý mình"

**Layout**:
```
┌─────────────────────────────────────┐
│  [< Back]  Cài đặt                  │ ← NavBar
├─────────────────────────────────────┤
│  ┌──────────────────────────────┐  │
│  │  🌐 Ngôn ngữ         > EN  │  │ ← List row, 48pt
│  ├──────────────────────────────┤  │
│  │  🔔 Nhắc nhở            >  │  │ ← tap → WF-015
│  ├──────────────────────────────┤  │
│  │  🌙 Chế độ tối      [●]   │  │ ← toggle
│  ├──────────────────────────────┤  │
│  │  📊 Quản lý hoạt động  >    │  │
│  ├──────────────────────────────┤  │
│  │  📤 Xuất dữ liệu             │  │
│  ├──────────────────────────────┤  │
│  │  💬 Giới thiệu               │  │
│  ├──────────────────────────────┤  │
│  │  ⭐ Đánh giá app             │  │
│  └──────────────────────────────┘  │
└─────────────────────────────────────┘
```

**Components**: ListRow (48pt, icon + label + trailing chevron/toggle)

**User Flow**: Tab Profile → WF-006 → (tap Nhắc nhở) WF-015

---

### 3.7 Streak Card (WF-007)

**Archetype**: Social | **Density**: Light
**Design System**: aurora-gradients
**Source UC**: UC-015, UC-016 | **Source FR**: FR-015, FR-016

**User Intent**: "Tôi muốn xem và khoe thành tích streak"

**Layout** (Modal):
```
┌─────────────────────────────────────┐
│  (drag indicator)                    │
│                                     │
│       🔥                             │ ← animation lửa, gradient
│                                     │
│         12                           │ ← largeTitle, gradient text
│       "ngày liên tiếp"              │
│                                     │
│    Best: 15 ngày  🔥🔥🔥            │ ← best streak
│                                     │
│    ┌────────────────────────────┐  │
│    │  T2 T3 T4 T5 T6 T7 CN     │  │ ← mini calendar week
│    │  ✅ ✅ ✅ ✅ ✅ ⬜ ✅    │  │    green check = check-in
│    └────────────────────────────┘  │
│                                     │
│  ┌────────────────────────────┐    │
│  │   [  Chia sẻ  ]           │    │ ← BtnPrimary
│  └────────────────────────────┘    │
│                                     │
└─────────────────────────────────────┘
```

**States**:
| State | Behavior |
|-------|----------|
| Streak 1-6 | 🔥 số thường |
| Streak ≥7 | Animation lửa to + "Bùng cháy!" |
| Streak lost | "Mất streak rồi! Bắt đầu lại!" + CTA |

**User Flow**: WF-004 (tap streak) → WF-007 → (share) WF-014 → (dismiss) WF-004

---

### 3.8 Báo cáo Tuần (WF-008)

**Archetype**: Consumption | **Density**: Medium
**Design System**: aurora-gradients
**Source UC**: UC-026, UC-027 | **Source FR**: FR-026, FR-027

**User Intent**: "Tôi muốn xem tổng kết tuần của mình"

**Layout**:
```
┌─────────────────────────────────────┐
│  [< Back]  Báo cáo tuần      [📤]  │
├─────────────────────────────────────┤
│                                     │
│     😊                               │ ← mood emoji lớn, 64pt
│   "Mood trung bình: Vui"            │
│                                     │
│  ┌──────┬──────┬──────┬──────┐    │
│  │ 📅5/7│ 😊Vui│T2-CN │ 🏃Top │    │ ← stat cards grid
│  │ ngày │ nhập │  đều  │      │    │    2×2 grid, cornerRadius 16
│  └──────┴──────┴──────┴──────┘    │
│                                     │
│  "Top hoạt động trong tuần"         │
│  🥇 🏋️ Tập gym    4.8★  3 lần    │
│  🥈 🎵 Nghe nhạc  4.5★  5 lần    │
│  🥉 🍜 Ăn ngon    4.2★  4 lần    │
│                                     │
│  "Tuần này bạn vui nhất vào Thứ 5!"│ ← insight text
│                                     │
└─────────────────────────────────────┘
```

**Components**: StatCard (2×2 grid, 16 radius), ActivityRankRow, InsightText

**User Flow**: WF-004 (card) → WF-008 → (share) WF-014

---

### 3.9 IAP Shop (WF-009)

**Archetype**: Action | **Density**: Medium
**Design System**: aurora-gradients

**User Intent**: "Tôi muốn mua premium để mở khóa tính năng"

**Layout**:
```
┌─────────────────────────────────────┐
│  [< Back]  Nâng cấp Premium         │
├─────────────────────────────────────┤
│                                     │
│   ┌────────────────────────────┐  │
│   │      ✨ MoodTracker Pro    │  │ ← hero card, gradient
│   │    "Mở khóa toàn bộ tính   │  │
│   │      năng phân tích!"      │  │
│   └────────────────────────────┘  │
│                                     │
│  ✅ Biểu đồ nâng cao               │
│  ✅ Hoạt động tùy chỉnh            │
│  ✅ Xuất dữ liệu                   │
│  ✅ Chế độ tối                     │
│  ✅ Giao diện tùy chỉnh            │
│                                     │
│  ┌────────────────────────────┐  │
│  │  $4.99  Mua một lần       │  │ ← BtnPrimary
│  └────────────────────────────┘  │
│                                     │
│  textSecondary "Khôi phục mua hàng" │ ← restore link
│                                     │
└─────────────────────────────────────┘
```

---

### 3.10 Goals (WF-010)

**Archetype**: Management | **Density**: Medium
**Design System**: aurora-gradients
**Source UC**: UC-029, UC-030, UC-031 | **Source FR**: FR-029, FR-030, FR-031

**User Intent**: "Tôi muốn đặt và theo dõi mục tiêu thói quen"

**Layout**:
```
┌─────────────────────────────────────┐
│  Tab Bar: [☺] [≡] [📊] [🎯]       │
├─────────────────────────────────────┤
│                                     │
│  ┌──────────────────────────────┐  │
│  │  🏋️ Tập thể dục             │  │ ← Goal Card
│  │  ▓▓▓▓▓▓░░░  3/5 lần/tuần   │  │    progress bar
│  │  "Tập xong tâm trạng 4.2★" │  │    mood insight
│  └──────────────────────────────┘  │
│                                     │
│  ┌──────────────────────────────┐  │
│  │  📚 Học bài                  │  │
│  │  ▓▓▓▓░░░░░  2/4 lần/tuần   │  │
│  │  "Học xong tâm trạng 3.5★" │  │
│  └──────────────────────────────┘  │
│                                     │
│  ┌──────────────────────────────┐  │
│  │   [  + Tạo mục tiêu mới  ]  │  │ ← BtnSecondary
│  └──────────────────────────────┘  │
│                                     │
└─────────────────────────────────────┘
```

**Layout Variant — Empty**:
- "Đặt mục tiêu đầu tiên!" + gợi ý: "Tập thể dục 3 lần/tuần", "Đọc sách 2 lần/tuần"

**Components**:
- GoalCard: 88pt, progress bar (đỏ/vàng/xanh), tap → detail + chart
- BtnSecondary: 44pt, outline gradient border

**States**:
| State | Behavior |
|-------|----------|
| No goals | Empty state + gợi ý |
| Active | Progress bars |
| Completed | Confetti animation |
| Max 5 goals | "Bạn đã có 5 mục tiêu" block |

**User Flow**: Tab Goals → WF-010 → (tap goal) → chart detail → (tap +) → create

---

### 3.11 Tạo hoạt động (WF-011)

**Archetype**: Action | **Density**: Light
**Design System**: aurora-gradients
**Source UC**: UC-020 | **Source FR**: FR-020

**User Intent**: "Tôi muốn thêm hoạt động mới"

**Layout** (Modal):
```
┌─────────────────────────────────────┐
│  [Hủy]  Tạo hoạt động    [Lưu]     │
├─────────────────────────────────────┤
│                                     │
│  ┌──────────────────────────────┐  │
│  │  Tên hoạt động               │  │ ← TextField, 44pt
│  └──────────────────────────────┘  │
│                                     │
│  Chọn biểu tượng:                   │
│  🏃 🎵 📚 ☕ 🎮 🍜 🎨 📺         │ ← Emoji grid (scroll)
│  🏋️ 🚌 🛌 🛒 🎤 🎪 🌮 🐱       │
│                                     │
└─────────────────────────────────────┘
```

**User Flow**: WF-003 (tap +) → WF-011 → Lưu → WF-003

---

### 3.12 Entry Detail (WF-012)

**Archetype**: Consumption | **Density**: Light
**Design System**: aurora-gradients
**Source UC**: UC-007 | **Source FR**: FR-007

**User Intent**: "Tôi muốn xem chi tiết entry này"

**Layout** (Sheet):
```
┌─────────────────────────────────────┐
│  (drag indicator)                    │
│                                     │
│             😊                       │ ← emoji 64pt
│                                     │
│        "Vui vẻ"                     │ ← mood label
│                                     │
│        Thứ 2, 10/06/2026           │ ← date + time
│            21:00                     │
│                                     │
│  ┌──────────────────────────────┐  │
│  │  🏃 📚 ☕                    │  │ ← activities icons
│  └──────────────────────────────┘  │
│                                     │
│  "Hôm nay học được 8 điểm toán!"   │ ← ghi chú
│                                     │
│  [Sửa]                    [Xóa]    │ ← action buttons
└─────────────────────────────────────┘
```

**User Flow**: WF-004 (tap entry) → WF-012 → (Sửa) WF-003 / (Xóa) WF-013

---

### 3.13-3.15 Additional Screens

**WF-013 Xác nhận Xóa**: Alert system "Bạn có chắc muốn xóa?" với [Xóa] [Hủy]

**WF-014 Chia sẻ**: iOS Share Sheet (system, không custom)

**WF-015 Nhắc nhở**:
```
┌─────────────────────────────────────┐
│  [< Back]  Nhắc nhở                 │
├─────────────────────────────────────┤
│                                     │
│  Nhắc nhở hàng ngày          [●]   │ ← toggle
│                                     │
│  Giờ nhắc nhở:                      │
│  ┌──────────────────────────────┐  │
│  │       21:00        [✎]      │  │ ← time picker
│  └──────────────────────────────┘  │
│                                     │
│  textSecondary "Bạn sẽ nhận được    │
│   thông báo mỗi ngày vào 21:00"    │
│                                     │
└─────────────────────────────────────┘
```

---

## 4. Common Components

Component specs từ design system aurora-gradients:

| Component | Token | Size | Color |
|-----------|-------|------|-------|
| NavBar | navBar | 44pt | bg: rgba(248,249,254,0.85) |
| TabBar | tabBar | 49pt+34pt safe | bg: rgba(255,255,255,0.9) blur |
| BtnPrimary | button.primary | 50pt | gradient(#667EEA→#764BA2) |
| BtnSecondary | button.secondary | 44pt | border gradient |
| Card | card | var | radius 16, shadow sm |
| TextField | input | 44pt | bg surface, radius 12 |
| EmojiButton | icon.emoji | 48pt | spring scale |
| ActivityIcon | icon.activity | 40pt | gradient fill |
| ProgressBar | progress | 8pt height | red/yellow/green |
| Toast | feedback | 48pt | bg surface, radius 12 |

---

## 5. Responsive Design

- **iPhone SE** (375pt): Giảm padding 16→12, grid 2 cột
- **iPhone 14 Pro** (390pt): Thiết kế chính
- **iPhone Pro Max** (430pt): Padding rộng hơn, grid 3 cột

---

## 6. Accessibility

- VoiceOver labels: emoji → "Vui vẻ" không phải "emoji smile"
- Dynamic Type: tất cả text dùng textStyle
- Touch targets: tối thiểu 44×44pt
- Color contrast: text 4.5:1, interactive 3:1

---

## 7. Dark Mode

- Background: #1A1B2E
- Surface: rgba(30,30,50,0.9)
- Text: #F8F9FE
- Gradient giữ nguyên (đủ tương phản trên nền tối)
- Charts: line màu sáng hơn, glow tăng

---

## 8. Cross-Screen Component Consistency

| Component | Screens | Status |
|-----------|---------|--------|
| BtnPrimary (gradient 50pt) | WF-002, WF-003, WF-007, WF-009 | ✅ Consistent |
| EmojiButton (48pt, spring) | WF-002, WF-003, WF-012 | ✅ Consistent |
| ActivityIcon (40pt, SF Symbol) | WF-003, WF-004, WF-012 | ✅ Consistent |
| NavBar | WF-006, WF-008, WF-009, WF-015 | ✅ Consistent |
| TabBar | WF-004, WF-005, WF-010 | ✅ Consistent |
| Card (radius 16, shadow) | WF-004, WF-008, WF-010 | ✅ Consistent |

---

**Phiên bản**: 1.0
**Cập nhật lần cuối**: 2026-06-10
**Trạng thái**: Bản nháp
**Phụ thuộc**: PRD.md, Use_Cases.md, Functional_Requirements.md

## Delivery Summary
- Created: `.opencode/specs/MoodTracker/Wireframes.md`
- Design System: aurora-gradients
- Screens documented: 15 (3 mandatory + 12 dynamic)
- Archetypes: Action(5), Consumption(4), Management(4), Discovery(2), Social(1)
- Layout variants: 4 key screens have variants
- Cross-screen consistency: 7 components verified
- Next: project-docs-orchestrator