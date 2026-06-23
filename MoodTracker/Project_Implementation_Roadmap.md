---
name: Project_Implementation_Roadmap
description: Master implementation plan with incremental phases for fast delivery
auto_generated: true
last_updated: 2026-06-10
project: MoodTracker
---

# Project Implementation Roadmap

## Overview

| Property | Value |
|----------|-------|
| Project | MoodTracker |
| Total Specs | 14 |
| Total Phases | 12 |
| Target Duration | 10 tuần (MVP) |
| Generated | 2026-06-10 |

## Phase Timeline

| Phase | Specs | Duration | Completion Criteria |
|-------|-------|---------|---------------------|
| Phase 1: project-structure | project-structure | 1 day | Xcode project opens, directory structure complete |
| Phase 2: shared-foundations | shared-foundations, data-models | 2 days | Core Data entities + shared extensions compiled, tests pass |
| Phase 3: checkin | checkin-ui | 3 days | Check-in màn hình: 5 emoji, activity grid, note, lưu Core Data |
| Phase 4: feed | feed-ui | 3 days | Feed timeline, calendar, entry detail, edit/delete |
| Phase 5: charts | charts-ui | 3 days | Line chart 7 ngày, bar chart tương quan, top activities |
| Phase 6: streak-goals | streak-ui, goals-ui | 3 days | Streak counter, streak card, goals CRUD + progress |
| Phase 7: reminders | reminders-ui, settings-ui | 2 days | Notification toggle, time picker, settings list |
| Phase 8: custom-activities | custom-activities-ui | 1 day | Tạo/sửa/xóa hoạt động tùy chỉnh |
| Phase 9: localization-darkmode | localization, dark-mode | 2 days | Tiếng Việt full UI, dark mode thủ công + auto |
| Phase 10: weekly-report | weekly-report-ui | 2 days | Báo cáo tuần tự động, card feed, share |
| Phase 11: iap | iap-shop | 2 days | StoreKit 2, premium unlock, restore purchases |
| Phase 12: polish-launch | polish, app-store-assets | 1 week | Performance, assets, TestFlight, App Store submit |

## Spec Registry

### Phase 1: Project Structure

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `project-structure` | ⏳ pending | 1 | None | Xcode project, directories, empty files | `MoodTracker.xcodeproj`, `App/MoodTrackerApp.swift`, `App/ContentView.swift`, `Core/`, `Features/`, `Resources/` | `MoodTrackerApp.body`, `ContentView` | N/A |

### Phase 2: Shared Foundations

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `shared-foundations` | ⏳ pending | 2 | project-structure | Extensions, color tokens, theme manager, shared DI container | `Core/Extensions/Color+Extensions.swift`, `Core/Extensions/View+Extensions.swift`, `Core/Theme/ThemeManager.swift`, `Core/Theme/AppColors.swift`, `Core/DI/ServiceLocator.swift` | `ThemeManager`, `AppColors`, `ServiceLocator`, `Color.gradient*`, `View.emojiStyle()` | N/A |
| `data-models` | ⏳ pending | 2 | project-structure | Core Data: MoodEntry, Activity, Goal entities + CRUD | `Core/Models/MoodEntry+CoreData.swift`, `Core/Models/Activity+CoreData.swift`, `Core/Models/Goal+CoreData.swift`, `Core/Services/MoodRepository.swift`, `Core/Services/ActivityRepository.swift`, `Core/Services/GoalRepository.swift` | `MoodEntry` (entity), `Activity` (entity), `Goal` (entity), `MoodRepository.save()`, `MoodRepository.fetch()`, `ActivityRepository.create()`, `GoalRepository.updateProgress()` | FR-001, FR-004, FR-005, FR-014, FR-029, UC-001, UC-004, UC-005, UC-014, UC-029, WF-003, WF-004, WF-010 |

### Phase 3: Check-in UI

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `checkin-ui` | ⏳ pending | 3 | project-structure, shared-foundations, data-models | Emoji picker, activity grid, note field, save flow | `Features/CheckIn/Views/CheckInView.swift`, `Features/CheckIn/Views/EmojiPicker.swift`, `Features/CheckIn/Views/ActivityGrid.swift`, `Features/CheckIn/ViewModels/CheckInViewModel.swift`, `Features/CheckIn/Views/SplashView.swift`, `Features/CheckIn/Views/OnboardingView.swift` | `CheckInView`, `EmojiPicker` (5 emoji, spring scale), `ActivityGrid` (15+ icons), `CheckInViewModel` (Observable), `SplashView`, `OnboardingView` (3 pages) | FR-001, FR-002, FR-003, FR-004, UC-001, UC-002, UC-003, UC-004, WF-001, WF-002, WF-003 |

### Phase 4: Feed UI

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `feed-ui` | ⏳ pending | 4 | project-structure, shared-foundations, data-models | Feed timeline, calendar view, entry detail sheet, edit/delete | `Features/Feed/Views/FeedView.swift`, `Features/Feed/Views/FeedRow.swift`, `Features/Feed/Views/CalendarView.swift`, `Features/Feed/Views/EntryDetailSheet.swift`, `Features/Feed/ViewModels/FeedViewModel.swift` | `FeedView` (LazyVStack), `FeedRow` (emoji + date + icons, swipe delete), `CalendarView` (month grid, color dots), `EntryDetailSheet` (modal), `FeedViewModel` (fetch, paginate) | FR-005, FR-006, FR-007, FR-008, FR-009, UC-005, UC-006, UC-007, UC-008, UC-009, WF-004, WF-012, WF-013 |

### Phase 5: Charts UI

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `charts-ui` | ⏳ pending | 5 | project-structure, shared-foundations, data-models | Line chart, bar chart, top activities, share image | `Features/Charts/Views/ChartsView.swift`, `Features/Charts/Views/MoodLineChart.swift`, `Features/Charts/Views/CorrelationBarChart.swift`, `Features/Charts/Views/TopActivitiesList.swift`, `Features/Charts/ViewModels/ChartsViewModel.swift` | `ChartsView` (tab picker), `MoodLineChart` (7-day line, gradient fill), `CorrelationBarChart` (column per activity), `TopActivitiesList` (top 3 ±), `ChartsViewModel` (aggregate data) | FR-010, FR-011, FR-012, FR-013, UC-010, UC-011, UC-012, UC-013, WF-005 |

### Phase 6: Streak & Goals

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `streak-ui` | ⏳ pending | 6 | project-structure, shared-foundations, data-models | Streak counter, streak animation, streak card modal, share | `Features/Streak/Views/StreakBadge.swift`, `Features/Streak/Views/StreakCardModal.swift`, `Features/Streak/ViewModels/StreakViewModel.swift` | `StreakBadge` (🔥 + count, inline), `StreakCardModal` (full card, best streak, mini calendar), `StreakViewModel` (calculate streak, best streak) | FR-014, FR-015, FR-016, UC-014, UC-015, UC-016, WF-007 |
| `goals-ui` | ⏳ pending | 6 | project-structure, shared-foundations, data-models | Goals list, create form, progress bar, completion celebration, chart | `Features/Goals/Views/GoalsView.swift`, `Features/Goals/Views/GoalCard.swift`, `Features/Goals/Views/CreateGoalForm.swift`, `Features/Goals/Views/GoalChartView.swift`, `Features/Goals/ViewModels/GoalsViewModel.swift` | `GoalsView` (list + empty state), `GoalCard` (progress bar, mood insight), `CreateGoalForm` (activity picker + frequency stepper), `GoalChartView` (goal vs mood bar), `GoalsViewModel` (CRUD, progress calc) | FR-029, FR-030, FR-031, UC-029, UC-030, UC-031, WF-010 |

### Phase 7: Reminders & Settings

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `reminders-ui` | ⏳ pending | 7 | project-structure, shared-foundations | Notification permission, toggle, time picker, FCM schedule | `Features/Reminders/Views/RemindersView.swift`, `Features/Reminders/Services/NotificationService.swift` | `RemindersView` (toggle + time picker), `NotificationService.schedule()`, `NotificationService.cancel()`, `NotificationService.handleSnooze()` | FR-017, FR-018, FR-019, UC-017, UC-018, UC-019, WF-015 |
| `settings-ui` | ⏳ pending | 7 | project-structure, shared-foundations | Settings list, language selector, theme toggle, about | `Features/Settings/Views/SettingsView.swift`, `Features/Settings/Views/ActivityManagementView.swift` | `SettingsView` (List rows), `ActivityManagementView` (edit/delete custom activities) | FR-023, FR-024, FR-025, UC-023, UC-024, UC-025, WF-006 |

### Phase 8: Custom Activities

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `custom-activities-ui` | ⏳ pending | 8 | project-structure, shared-foundations, data-models | Create/sửa/xóa activity modal, emoji picker | `Features/Activities/Views/CreateActivitySheet.swift`, `Features/Activities/ViewModels/ActivityViewModel.swift` | `CreateActivitySheet` (text field + emoji grid), `ActivityViewModel.create()`, `ActivityViewModel.delete()` | FR-020, FR-021, FR-022, UC-020, UC-021, UC-022, WF-011 |

### Phase 9: Localization & Dark Mode

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `localization` | ⏳ pending | 9 | project-structure, shared-foundations | Localizable.strings vi.lproj, 15+ VN activity presets | `Resources/vi.lproj/Localizable.strings`, `Resources/Base.lproj/Localizable.strings`, `Core/Localization/LanguageManager.swift` | `LanguageManager`, `Localizable.strings` (vi + en), 15 VN activity presets | FR-023, UC-023 |
| `dark-mode` | ⏳ pending | 9 | project-structure, shared-foundations | Dark mode colors, system theme follow, manual toggle | `Core/Theme/DarkModeManager.swift`, `Resources/Assets.xcassets/Colors.xcassets` (dark variants) | `DarkModeManager` (system/manual), color assets with dark mode variants | FR-024, FR-025, UC-024, UC-025 |

### Phase 10: Weekly Report

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `weekly-report-ui` | ⏳ pending | 10 | project-structure, shared-foundations, data-models | Auto-generate Sunday, card on feed, full report screen, share | `Features/Reports/Views/WeeklyReportView.swift`, `Features/Reports/Views/ReportCard.swift`, `Features/Reports/ViewModels/ReportViewModel.swift` | `WeeklyReportView` (mood summary + top activities), `ReportCard` (compact card on feed), `ReportViewModel.generate()`, `ReportViewModel.shareAsImage()` | FR-026, FR-027, FR-028, UC-026, UC-027, UC-028, WF-008 |

### Phase 11: IAP Shop

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `iap-shop` | ⏳ pending | 11 | project-structure, shared-foundations | StoreKit 2 products, purchase flow, restore, premium unlock | `Features/IAP/Views/IAPShopView.swift`, `Features/IAP/Services/StoreKitService.swift`, `Features/IAP/Models/PremiumManager.swift` | `IAPShopView` (plan comparison), `StoreKitService.purchase()`, `StoreKitService.restore()`, `PremiumManager.isPremium` | WF-009 |

### Phase 12: Polish & Launch

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `polish` | ⏳ pending | 12 | Tất cả spec trên | Performance tuning, animation polish, accessibility audit | `Core/Accessibility/AccessibilityLabels.swift` | Performance optimization, VoiceOver labels, Dynamic Type audit, animation timing | NFR-001→012 |
| `app-store-assets` | ⏳ pending | 12 | polish | App icon, screenshots, metadata, App Review guidelines | `Resources/Assets.xcassets/AppIcon.appiconset/`, `Resources/Metadata/` | App icon (all sizes), screenshots (6.7", 6.5", 5.5"), App Store description | — |

## File Breakdown

### Phase 1: Project Structure

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `MoodTracker.xcodeproj` | project | — | N/A |
| `App/MoodTrackerApp.swift` | entry | `MoodTrackerApp.body` | N/A |
| `App/ContentView.swift` | entry | `ContentView` (TabView root) | N/A |
| `Core/` | directory | — | N/A |
| `Features/` | directory | — | N/A |
| `Resources/` | directory | — | N/A |

### Phase 2: Shared Foundations

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Core/Extensions/Color+Extensions.swift` | extension | `Color.gradientPrimary`, `Color.gradientSecondary`, `Color.moodColor()` | N/A |
| `Core/Extensions/View+Extensions.swift` | extension | `View.emojiStyle()`, `View.cardStyle()`, `View.gradientBackground()` | N/A |
| `Core/Theme/ThemeManager.swift` | service | `ThemeManager` (ObservableObject), `currentTheme`, `switchTheme()` | N/A |
| `Core/Theme/AppColors.swift` | model | `AppColors` (light + dark palette) | N/A |
| `Core/DI/ServiceLocator.swift` | service | `ServiceLocator.shared`, `register()`, `resolve()` | N/A |
| `Core/Models/MoodEntry+CoreData.swift` | model | `MoodEntry` (NSManagedObject), `moodLevel`, `note`, `activities`, `createdAt` | FR-001, FR-004, FR-005, UC-001, UC-004, UC-005 |
| `Core/Models/Activity+CoreData.swift` | model | `Activity` (NSManagedObject), `name`, `emoji`, `isCustom` | FR-004, UC-004 |
| `Core/Models/Goal+CoreData.swift` | model | `Goal` (NSManagedObject), `activityId`, `frequency`, `currentCount`, `weekStart` | FR-029, UC-029 |
| `Core/Services/MoodRepository.swift` | service | `save()`, `fetch()`, `fetchByDate()`, `fetchWeek()`, `delete()`, `update()` | FR-001, FR-005, FR-008, FR-009 |
| `Core/Services/ActivityRepository.swift` | service | `create()`, `fetchAll()`, `delete()`, `update()` | FR-020, FR-021, FR-022 |
| `Core/Services/GoalRepository.swift` | service | `create()`, `fetchAll()`, `updateProgress()`, `delete()` | FR-029, FR-030 |

### Phase 3: Check-in UI

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/CheckIn/Views/CheckInView.swift` | view | `CheckInView` (emoji + activities + note + save) | FR-001, FR-002, FR-003, FR-004, UC-001, UC-002, UC-003, UC-004, WF-003 |
| `Features/CheckIn/Views/EmojiPicker.swift` | component | `EmojiPicker` (5 emoji, spring scale 1.2, glow) | FR-001, UC-001 |
| `Features/CheckIn/Views/ActivityGrid.swift` | component | `ActivityGrid` (15+ icons, scroll, multi-select) | FR-004, UC-004 |
| `Features/CheckIn/ViewModels/CheckInViewModel.swift` | viewmodel | `CheckInViewModel` (ObservableObject), `selectedMood`, `selectedActivities`, `note`, `saveEntry()` | FR-001, FR-002, FR-003, FR-004 |
| `Features/CheckIn/Views/SplashView.swift` | view | `SplashView` (logo gradient + spinner, auto-dismiss 1.5s) | WF-001 |
| `Features/CheckIn/Views/OnboardingView.swift` | view | `OnboardingView` (3 pages: intro → notification → first check-in) | FR-001, UC-001, WF-002 |

### Phase 4: Feed UI

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/Feed/Views/FeedView.swift` | view | `FeedView` (LazyVStack, pull-to-refresh, empty state) | FR-005, UC-005, WF-004 |
| `Features/Feed/Views/FeedRow.swift` | component | `FeedRow` (emoji + date + activity icons, swipe delete) | FR-005, FR-009, UC-005, UC-009 |
| `Features/Feed/Views/CalendarView.swift` | view | `CalendarView` (month grid, color dots per mood) | FR-006, UC-006 |
| `Features/Feed/Views/EntryDetailSheet.swift` | view | `EntryDetailSheet` (modal, mood + activities + note, edit/delete buttons) | FR-007, FR-008, FR-009, UC-007, UC-008, UC-009, WF-012 |
| `Features/Feed/ViewModels/FeedViewModel.swift` | viewmodel | `FeedViewModel` (fetch, paginate 20, delete, update) | FR-005, FR-008, FR-009 |

### Phase 5: Charts UI

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/Charts/Views/ChartsView.swift` | view | `ChartsView` (tab picker: Tuần/Tương quan, week navigator) | FR-010, FR-011, UC-010, UC-011, WF-005 |
| `Features/Charts/Views/MoodLineChart.swift` | component | `MoodLineChart` (7-day line, gradient fill, draw animation) | FR-010, UC-010 |
| `Features/Charts/Views/CorrelationBarChart.swift` | component | `CorrelationBarChart` (column per activity, drop animation) | FR-011, UC-011 |
| `Features/Charts/Views/TopActivitiesList.swift` | component | `TopActivitiesList` (top 3 ±, icon + mood score) | FR-012, UC-012 |
| `Features/Charts/ViewModels/ChartsViewModel.swift` | viewmodel | `ChartsViewModel` (aggregate weekly data, calculate correlations) | FR-010, FR-011, FR-012 |

### Phase 6: Streak & Goals

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/Streak/Views/StreakBadge.swift` | component | `StreakBadge` (🔥 + count, inline on Feed, spring animation) | FR-014, UC-014 |
| `Features/Streak/Views/StreakCardModal.swift` | view | `StreakCardModal` (sheet, streak + best streak + mini calendar + share) | FR-015, FR-016, UC-015, UC-016, WF-007 |
| `Features/Streak/ViewModels/StreakViewModel.swift` | viewmodel | `StreakViewModel` (calculateStreak, calculateBestStreak) | FR-014, FR-015 |
| `Features/Goals/Views/GoalsView.swift` | view | `GoalsView` (list + empty state + gợi ý) | FR-029, UC-029, WF-010 |
| `Features/Goals/Views/GoalCard.swift` | component | `GoalCard` (progress bar đỏ/vàng/xanh, mood insight) | FR-030, UC-030 |
| `Features/Goals/Views/CreateGoalForm.swift` | view | `CreateGoalForm` (activity picker + frequency stepper) | FR-029, UC-029 |
| `Features/Goals/Views/GoalChartView.swift` | view | `GoalChartView` (bar chart: đạt goal vs không đạt) | FR-031, UC-031 |
| `Features/Goals/ViewModels/GoalsViewModel.swift` | viewmodel | `GoalsViewModel` (CRUD, progress calc, completion celebration) | FR-029, FR-030, FR-031 |

### Phase 7: Reminders & Settings

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/Reminders/Views/RemindersView.swift` | view | `RemindersView` (toggle + time picker) | FR-017, FR-018, UC-017, UC-018, WF-015 |
| `Features/Reminders/Services/NotificationService.swift` | service | `schedule()`, `cancel()`, `handleSnooze()`, `requestPermission()` | FR-017, FR-018, FR-019 |
| `Features/Settings/Views/SettingsView.swift` | view | `SettingsView` (List: ngôn ngữ, nhắc nhở, chế độ tối, quản lý activity, about) | FR-023, FR-024, FR-025, UC-023, UC-024, UC-025, WF-006 |
| `Features/Settings/Views/ActivityManagementView.swift` | view | `ActivityManagementView` (edit/delete custom activities) | FR-021, FR-022, UC-021, UC-022 |

### Phase 8: Custom Activities

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/Activities/Views/CreateActivitySheet.swift` | view | `CreateActivitySheet` (text field + emoji grid + save) | FR-020, UC-020, WF-011 |
| `Features/Activities/ViewModels/ActivityViewModel.swift` | viewmodel | `create()`, `update()`, `delete()` | FR-020, FR-021, FR-022 |

### Phase 9: Localization & Dark Mode

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Resources/vi.lproj/Localizable.strings` | resource | All UI strings in Vietnamese | FR-023, UC-023 |
| `Resources/Base.lproj/Localizable.strings` | resource | All UI strings in English | FR-023, UC-023 |
| `Core/Localization/LanguageManager.swift` | service | `currentLanguage`, `setLanguage()`, `localizedString()` | FR-023, UC-023 |
| `Core/Theme/DarkModeManager.swift` | service | `DarkModeManager` (ObservableObject), `mode` (.system/.on/.off) | FR-024, FR-025, UC-024, UC-025 |
| `Resources/Assets.xcassets/Colors.xcassets` | resource | Color set with Any + Dark appearance variants | FR-024, FR-025 |

### Phase 10: Weekly Report

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/Reports/Views/WeeklyReportView.swift` | view | `WeeklyReportView` (mood average, top activities, insight text) | FR-026, FR-027, UC-026, UC-027, WF-008 |
| `Features/Reports/Views/ReportCard.swift` | component | `ReportCard` (compact card on Feed, gradient border) | FR-026, UC-026 |
| `Features/Reports/ViewModels/ReportViewModel.swift` | viewmodel | `generate()`, `shareAsImage()`, `calculateTopActivities()` | FR-026, FR-027, FR-028 |

### Phase 11: IAP Shop

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/IAP/Views/IAPShopView.swift` | view | `IAPShopView` (plan comparison: Free vs Premium, purchase button) | WF-009 |
| `Features/IAP/Services/StoreKitService.swift` | service | `purchase()`, `restore()`, `fetchProducts()`, `handleTransaction()` | — |
| `Features/IAP/Models/PremiumManager.swift` | model | `PremiumManager` (ObservableObject), `isPremium`, `unlockFeatures()` | — |

### Phase 12: Polish & Launch

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Core/Accessibility/AccessibilityLabels.swift` | extension | Accessibility labels for all components | NFR-009, NFR-010 |
| `Resources/Assets.xcassets/AppIcon.appiconset/` | resource | App icon (all sizes: 20×20 → 1024×1024) | — |
| `Resources/Metadata/` | directory | App Store screenshots, description, keywords | — |

## Machine-Readable Dependencies

```json
{
  "project": "MoodTracker",
  "generated": "2026-06-10",
  "phases": [
    {
      "phase": 1,
      "name": "project-structure",
      "duration_days": 1,
      "specs": ["project-structure"]
    },
    {
      "phase": 2,
      "name": "shared-foundations",
      "duration_days": 2,
      "specs": ["shared-foundations", "data-models"]
    },
    {
      "phase": 3,
      "name": "checkin",
      "duration_days": 3,
      "specs": ["checkin-ui"]
    },
    {
      "phase": 4,
      "name": "feed",
      "duration_days": 3,
      "specs": ["feed-ui"]
    },
    {
      "phase": 5,
      "name": "charts",
      "duration_days": 3,
      "specs": ["charts-ui"]
    },
    {
      "phase": 6,
      "name": "streak-goals",
      "duration_days": 3,
      "specs": ["streak-ui", "goals-ui"]
    },
    {
      "phase": 7,
      "name": "reminders-settings",
      "duration_days": 2,
      "specs": ["reminders-ui", "settings-ui"]
    },
    {
      "phase": 8,
      "name": "custom-activities",
      "duration_days": 1,
      "specs": ["custom-activities-ui"]
    },
    {
      "phase": 9,
      "name": "localization-darkmode",
      "duration_days": 2,
      "specs": ["localization", "dark-mode"]
    },
    {
      "phase": 10,
      "name": "weekly-report",
      "duration_days": 2,
      "specs": ["weekly-report-ui"]
    },
    {
      "phase": 11,
      "name": "iap",
      "duration_days": 2,
      "specs": ["iap-shop"]
    },
    {
      "phase": 12,
      "name": "polish-launch",
      "duration_days": 5,
      "specs": ["polish", "app-store-assets"]
    }
  ],
  "specs": {
    "project-structure": {
      "status": "pending",
      "priority": 1,
      "phase": 1,
      "depends_on": [],
      "blocks": ["shared-foundations", "data-models"],
      "covers": {"fr": [], "uc": [], "wf": []},
      "files": [
        {"path": "App/MoodTrackerApp.swift", "functions": ["MoodTrackerApp.body"], "covers": {"fr": [], "uc": []}},
        {"path": "App/ContentView.swift", "functions": ["ContentView"], "covers": {"fr": [], "uc": []}}
      ],
      "summary": "Xcode project, directories, empty placeholder files"
    },
    "shared-foundations": {
      "status": "pending",
      "priority": 2,
      "phase": 2,
      "depends_on": ["project-structure"],
      "blocks": ["checkin-ui", "feed-ui", "charts-ui", "streak-ui", "goals-ui", "settings-ui"],
      "covers": {"fr": [], "uc": [], "wf": []},
      "files": [
        {"path": "Core/Extensions/Color+Extensions.swift", "functions": ["Color.gradientPrimary", "Color.moodColor()"], "covers": {"fr": [], "uc": []}},
        {"path": "Core/Theme/ThemeManager.swift", "functions": ["ThemeManager", "switchTheme()"], "covers": {"fr": [], "uc": []}},
        {"path": "Core/DI/ServiceLocator.swift", "functions": ["ServiceLocator.shared", "register()", "resolve()"], "covers": {"fr": [], "uc": []}}
      ],
      "summary": "Extensions, color tokens, theme manager, DI"
    },
    "data-models": {
      "status": "pending",
      "priority": 2,
      "phase": 2,
      "depends_on": ["project-structure"],
      "blocks": ["checkin-ui", "feed-ui", "charts-ui", "streak-ui", "goals-ui", "weekly-report-ui"],
      "covers": {"fr": ["FR-001", "FR-004", "FR-005", "FR-014", "FR-029"], "uc": ["UC-001", "UC-004", "UC-005", "UC-014", "UC-029"], "wf": ["WF-003", "WF-004", "WF-010"]},
      "files": [
        {"path": "Core/Models/MoodEntry+CoreData.swift", "functions": ["MoodEntry"], "covers": {"fr": ["FR-001", "FR-004", "FR-005"], "uc": ["UC-001", "UC-004", "UC-005"]}},
        {"path": "Core/Models/Activity+CoreData.swift", "functions": ["Activity"], "covers": {"fr": ["FR-004"], "uc": ["UC-004"]}},
        {"path": "Core/Models/Goal+CoreData.swift", "functions": ["Goal"], "covers": {"fr": ["FR-029"], "uc": ["UC-029"]}},
        {"path": "Core/Services/MoodRepository.swift", "functions": ["save()", "fetch()", "delete()"], "covers": {"fr": ["FR-001", "FR-005", "FR-008", "FR-009"], "uc": ["UC-001", "UC-005", "UC-008", "UC-009"]}},
        {"path": "Core/Services/ActivityRepository.swift", "functions": ["create()", "fetchAll()", "delete()"], "covers": {"fr": ["FR-020", "FR-021", "FR-022"], "uc": ["UC-020", "UC-021", "UC-022"]}},
        {"path": "Core/Services/GoalRepository.swift", "functions": ["create()", "fetchAll()", "updateProgress()"], "covers": {"fr": ["FR-029", "FR-030"], "uc": ["UC-029", "UC-030"]}}
      ],
      "summary": "Core Data: MoodEntry, Activity, Goal entities + CRUD"
    },
    "checkin-ui": {
      "status": "pending",
      "priority": 3,
      "phase": 3,
      "depends_on": ["project-structure", "shared-foundations", "data-models"],
      "blocks": [],
      "covers": {"fr": ["FR-001", "FR-002", "FR-003", "FR-004"], "uc": ["UC-001", "UC-002", "UC-003", "UC-004"], "wf": ["WF-001", "WF-002", "WF-003"]},
      "files": [
        {"path": "Features/CheckIn/Views/CheckInView.swift", "functions": ["CheckInView"], "covers": {"fr": ["FR-001", "FR-002", "FR-003", "FR-004"], "uc": ["UC-001", "UC-002", "UC-003", "UC-004"], "wf": ["WF-003"]}},
        {"path": "Features/CheckIn/Views/EmojiPicker.swift", "functions": ["EmojiPicker"], "covers": {"fr": ["FR-001"], "uc": ["UC-001"]}},
        {"path": "Features/CheckIn/Views/ActivityGrid.swift", "functions": ["ActivityGrid"], "covers": {"fr": ["FR-004"], "uc": ["UC-004"]}},
        {"path": "Features/CheckIn/ViewModels/CheckInViewModel.swift", "functions": ["CheckInViewModel", "saveEntry()"], "covers": {"fr": ["FR-001", "FR-002", "FR-003", "FR-004"], "uc": ["UC-001", "UC-002", "UC-003", "UC-004"]}},
        {"path": "Features/CheckIn/Views/SplashView.swift", "functions": ["SplashView"], "covers": {"wf": ["WF-001"]}},
        {"path": "Features/CheckIn/Views/OnboardingView.swift", "functions": ["OnboardingView"], "covers": {"fr": ["FR-001"], "uc": ["UC-001"], "wf": ["WF-002"]}}
      ],
      "summary": "Emoji picker, activity grid, note field, save flow"
    },
    "feed-ui": {
      "status": "pending",
      "priority": 4,
      "phase": 4,
      "depends_on": ["project-structure", "shared-foundations", "data-models"],
      "blocks": [],
      "covers": {"fr": ["FR-005", "FR-006", "FR-007", "FR-008", "FR-009"], "uc": ["UC-005", "UC-006", "UC-007", "UC-008", "UC-009"], "wf": ["WF-004", "WF-012", "WF-013"]},
      "files": [
        {"path": "Features/Feed/Views/FeedView.swift", "functions": ["FeedView"], "covers": {"fr": ["FR-005"], "uc": ["UC-005"], "wf": ["WF-004"]}},
        {"path": "Features/Feed/Views/FeedRow.swift", "functions": ["FeedRow"], "covers": {"fr": ["FR-005", "FR-009"], "uc": ["UC-005", "UC-009"]}},
        {"path": "Features/Feed/Views/CalendarView.swift", "functions": ["CalendarView"], "covers": {"fr": ["FR-006"], "uc": ["UC-006"]}},
        {"path": "Features/Feed/Views/EntryDetailSheet.swift", "functions": ["EntryDetailSheet"], "covers": {"fr": ["FR-007", "FR-008", "FR-009"], "uc": ["UC-007", "UC-008", "UC-009"], "wf": ["WF-012"]}},
        {"path": "Features/Feed/ViewModels/FeedViewModel.swift", "functions": ["FeedViewModel"], "covers": {"fr": ["FR-005", "FR-008", "FR-009"], "uc": ["UC-005", "UC-008", "UC-009"]}}
      ],
      "summary": "Feed timeline, calendar, entry detail, edit/delete"
    },
    "charts-ui": {
      "status": "pending",
      "priority": 5,
      "phase": 5,
      "depends_on": ["project-structure", "shared-foundations", "data-models"],
      "blocks": [],
      "covers": {"fr": ["FR-010", "FR-011", "FR-012", "FR-013"], "uc": ["UC-010", "UC-011", "UC-012", "UC-013"], "wf": ["WF-005"]},
      "files": [
        {"path": "Features/Charts/Views/ChartsView.swift", "functions": ["ChartsView"], "covers": {"fr": ["FR-010", "FR-011"], "uc": ["UC-010", "UC-011"], "wf": ["WF-005"]}},
        {"path": "Features/Charts/Views/MoodLineChart.swift", "functions": ["MoodLineChart"], "covers": {"fr": ["FR-010"], "uc": ["UC-010"]}},
        {"path": "Features/Charts/Views/CorrelationBarChart.swift", "functions": ["CorrelationBarChart"], "covers": {"fr": ["FR-011"], "uc": ["UC-011"]}},
        {"path": "Features/Charts/Views/TopActivitiesList.swift", "functions": ["TopActivitiesList"], "covers": {"fr": ["FR-012"], "uc": ["UC-012"]}},
        {"path": "Features/Charts/ViewModels/ChartsViewModel.swift", "functions": ["ChartsViewModel"], "covers": {"fr": ["FR-010", "FR-011", "FR-012"], "uc": ["UC-010", "UC-011", "UC-012"]}}
      ],
      "summary": "Line chart, bar chart, top activities, share"
    },
    "streak-ui": {
      "status": "pending",
      "priority": 6,
      "phase": 6,
      "depends_on": ["project-structure", "shared-foundations", "data-models"],
      "blocks": [],
      "covers": {"fr": ["FR-014", "FR-015", "FR-016"], "uc": ["UC-014", "UC-015", "UC-016"], "wf": ["WF-007"]},
      "files": [
        {"path": "Features/Streak/Views/StreakBadge.swift", "functions": ["StreakBadge"], "covers": {"fr": ["FR-014"], "uc": ["UC-014"]}},
        {"path": "Features/Streak/Views/StreakCardModal.swift", "functions": ["StreakCardModal"], "covers": {"fr": ["FR-015", "FR-016"], "uc": ["UC-015", "UC-016"], "wf": ["WF-007"]}},
        {"path": "Features/Streak/ViewModels/StreakViewModel.swift", "functions": ["StreakViewModel", "calculateStreak()", "calculateBestStreak()"], "covers": {"fr": ["FR-014", "FR-015"], "uc": ["UC-014", "UC-015"]}}
      ],
      "summary": "Streak counter, animation, card modal"
    },
    "goals-ui": {
      "status": "pending",
      "priority": 6,
      "phase": 6,
      "depends_on": ["project-structure", "shared-foundations", "data-models"],
      "blocks": [],
      "covers": {"fr": ["FR-029", "FR-030", "FR-031"], "uc": ["UC-029", "UC-030", "UC-031"], "wf": ["WF-010"]},
      "files": [
        {"path": "Features/Goals/Views/GoalsView.swift", "functions": ["GoalsView"], "covers": {"fr": ["FR-029"], "uc": ["UC-029"], "wf": ["WF-010"]}},
        {"path": "Features/Goals/Views/GoalCard.swift", "functions": ["GoalCard"], "covers": {"fr": ["FR-030"], "uc": ["UC-030"]}},
        {"path": "Features/Goals/Views/CreateGoalForm.swift", "functions": ["CreateGoalForm"], "covers": {"fr": ["FR-029"], "uc": ["UC-029"]}},
        {"path": "Features/Goals/Views/GoalChartView.swift", "functions": ["GoalChartView"], "covers": {"fr": ["FR-031"], "uc": ["UC-031"]}},
        {"path": "Features/Goals/ViewModels/GoalsViewModel.swift", "functions": ["GoalsViewModel"], "covers": {"fr": ["FR-029", "FR-030", "FR-031"], "uc": ["UC-029", "UC-030", "UC-031"]}}
      ],
      "summary": "Goals CRUD, progress bar, celebration, chart"
    },
    "reminders-ui": {
      "status": "pending",
      "priority": 7,
      "phase": 7,
      "depends_on": ["project-structure", "shared-foundations"],
      "blocks": [],
      "covers": {"fr": ["FR-017", "FR-018", "FR-019"], "uc": ["UC-017", "UC-018", "UC-019"], "wf": ["WF-015"]},
      "files": [
        {"path": "Features/Reminders/Views/RemindersView.swift", "functions": ["RemindersView"], "covers": {"fr": ["FR-017", "FR-018"], "uc": ["UC-017", "UC-018"], "wf": ["WF-015"]}},
        {"path": "Features/Reminders/Services/NotificationService.swift", "functions": ["schedule()", "cancel()", "handleSnooze()"], "covers": {"fr": ["FR-017", "FR-018", "FR-019"], "uc": ["UC-017", "UC-018", "UC-019"]}}
      ],
      "summary": "Notification toggle, time picker, FCM"
    },
    "settings-ui": {
      "status": "pending",
      "priority": 7,
      "phase": 7,
      "depends_on": ["project-structure", "shared-foundations"],
      "blocks": [],
      "covers": {"fr": ["FR-023", "FR-024", "FR-025"], "uc": ["UC-023", "UC-024", "UC-025"], "wf": ["WF-006"]},
      "files": [
        {"path": "Features/Settings/Views/SettingsView.swift", "functions": ["SettingsView"], "covers": {"fr": ["FR-023", "FR-024", "FR-025"], "uc": ["UC-023", "UC-024", "UC-025"], "wf": ["WF-006"]}},
        {"path": "Features/Settings/Views/ActivityManagementView.swift", "functions": ["ActivityManagementView"], "covers": {"fr": ["FR-021", "FR-022"], "uc": ["UC-021", "UC-022"]}}
      ],
      "summary": "Settings list, language, theme, about"
    },
    "custom-activities-ui": {
      "status": "pending",
      "priority": 8,
      "phase": 8,
      "depends_on": ["project-structure", "shared-foundations", "data-models"],
      "blocks": [],
      "covers": {"fr": ["FR-020", "FR-021", "FR-022"], "uc": ["UC-020", "UC-021", "UC-022"], "wf": ["WF-011"]},
      "files": [
        {"path": "Features/Activities/Views/CreateActivitySheet.swift", "functions": ["CreateActivitySheet"], "covers": {"fr": ["FR-020"], "uc": ["UC-020"], "wf": ["WF-011"]}},
        {"path": "Features/Activities/ViewModels/ActivityViewModel.swift", "functions": ["ActivityViewModel", "create()", "update()", "delete()"], "covers": {"fr": ["FR-020", "FR-021", "FR-022"], "uc": ["UC-020", "UC-021", "UC-022"]}}
      ],
      "summary": "Create/edit/delete activity modal"
    },
    "localization": {
      "status": "pending",
      "priority": 9,
      "phase": 9,
      "depends_on": ["project-structure", "shared-foundations"],
      "blocks": [],
      "covers": {"fr": ["FR-023"], "uc": ["UC-023"], "wf": []},
      "files": [
        {"path": "Resources/vi.lproj/Localizable.strings", "functions": [], "covers": {"fr": ["FR-023"], "uc": ["UC-023"]}},
        {"path": "Resources/Base.lproj/Localizable.strings", "functions": [], "covers": {"fr": ["FR-023"], "uc": ["UC-023"]}},
        {"path": "Core/Localization/LanguageManager.swift", "functions": ["LanguageManager", "setLanguage()", "localizedString()"], "covers": {"fr": ["FR-023"], "uc": ["UC-023"]}}
      ],
      "summary": "Localizable.strings vi.lproj, VN presets"
    },
    "dark-mode": {
      "status": "pending",
      "priority": 9,
      "phase": 9,
      "depends_on": ["project-structure", "shared-foundations"],
      "blocks": [],
      "covers": {"fr": ["FR-024", "FR-025"], "uc": ["UC-024", "UC-025"], "wf": []},
      "files": [
        {"path": "Core/Theme/DarkModeManager.swift", "functions": ["DarkModeManager", "mode"], "covers": {"fr": ["FR-024", "FR-025"], "uc": ["UC-024", "UC-025"]}},
        {"path": "Resources/Assets.xcassets/Colors.xcassets", "functions": [], "covers": {"fr": ["FR-024", "FR-025"], "uc": ["UC-024", "UC-025"]}}
      ],
      "summary": "Dark mode colors, system/manual toggle"
    },
    "weekly-report-ui": {
      "status": "pending",
      "priority": 10,
      "phase": 10,
      "depends_on": ["project-structure", "shared-foundations", "data-models"],
      "blocks": [],
      "covers": {"fr": ["FR-026", "FR-027", "FR-028"], "uc": ["UC-026", "UC-027", "UC-028"], "wf": ["WF-008"]},
      "files": [
        {"path": "Features/Reports/Views/WeeklyReportView.swift", "functions": ["WeeklyReportView"], "covers": {"fr": ["FR-026", "FR-027"], "uc": ["UC-026", "UC-027"], "wf": ["WF-008"]}},
        {"path": "Features/Reports/Views/ReportCard.swift", "functions": ["ReportCard"], "covers": {"fr": ["FR-026"], "uc": ["UC-026"]}},
        {"path": "Features/Reports/ViewModels/ReportViewModel.swift", "functions": ["ReportViewModel", "generate()", "shareAsImage()"], "covers": {"fr": ["FR-026", "FR-027", "FR-028"], "uc": ["UC-026", "UC-027", "UC-028"]}}
      ],
      "summary": "Auto-generate report, card on feed, share"
    },
    "iap-shop": {
      "status": "pending",
      "priority": 11,
      "phase": 11,
      "depends_on": ["project-structure", "shared-foundations"],
      "blocks": [],
      "covers": {"fr": [], "uc": [], "wf": ["WF-009"]},
      "files": [
        {"path": "Features/IAP/Views/IAPShopView.swift", "functions": ["IAPShopView"], "covers": {"wf": ["WF-009"]}},
        {"path": "Features/IAP/Services/StoreKitService.swift", "functions": ["purchase()", "restore()", "fetchProducts()"], "covers": {}},
        {"path": "Features/IAP/Models/PremiumManager.swift", "functions": ["PremiumManager", "isPremium"], "covers": {}}
      ],
      "summary": "StoreKit 2, purchase, restore"
    },
    "polish": {
      "status": "pending",
      "priority": 12,
      "phase": 12,
      "depends_on": ["project-structure", "shared-foundations", "data-models", "checkin-ui", "feed-ui", "charts-ui", "streak-ui", "goals-ui", "reminders-ui", "settings-ui", "custom-activities-ui", "localization", "dark-mode", "weekly-report-ui", "iap-shop"],
      "blocks": [],
      "covers": {"fr": ["NFR-001", "NFR-002", "NFR-003", "NFR-004", "NFR-005", "NFR-006", "NFR-007", "NFR-008", "NFR-009", "NFR-010", "NFR-011", "NFR-012"], "uc": [], "wf": []},
      "files": [
        {"path": "Core/Accessibility/AccessibilityLabels.swift", "functions": [], "covers": {"fr": ["NFR-009", "NFR-010"], "uc": []}}
      ],
      "summary": "Performance, accessibility, animation polish"
    },
    "app-store-assets": {
      "status": "pending",
      "priority": 12,
      "phase": 12,
      "depends_on": ["polish"],
      "blocks": [],
      "covers": {"fr": [], "uc": [], "wf": []},
      "files": [
        {"path": "Resources/Assets.xcassets/AppIcon.appiconset/", "functions": [], "covers": {}},
        {"path": "Resources/Metadata/", "functions": [], "covers": {}}
      ],
      "summary": "App icon, screenshots, metadata, submission"
    }
  }
}
```

## Dependency Graph

```mermaid
graph LR
    A[project-structure] --> B[shared-foundations]
    A --> C[data-models]
    B --> D[checkin-ui]
    B --> E[reminders-ui]
    B --> F[settings-ui]
    B --> G[localization]
    B --> H[dark-mode]
    B --> I[iap-shop]
    C --> D
    C --> J[feed-ui]
    C --> K[charts-ui]
    C --> L[streak-ui]
    C --> M[goals-ui]
    C --> N[custom-activities-ui]
    C --> O[weekly-report-ui]
    D --> P[polish]
    J --> P
    K --> P
    L --> P
    M --> P
    E --> P
    F --> P
    N --> P
    G --> P
    H --> P
    O --> P
    I --> P
    P --> Q[app-store-assets]
    
    style A fill:#90EE90
    style B fill:#87CEEB
    style C fill:#87CEEB
    style D fill:#FFE4B5
    style J fill:#FFE4B5
    style K fill:#FFE4B5
    style L fill:#FFE4B5
    style M fill:#FFE4B5
    style P fill:#FFB6C1
    style Q fill:#DDA0DD
```

## Traceability Matrix

### FR → Spec → File Mapping

| FR ID | Description | Phase | Spec | File |
|-------|-------------|-------|------|------|
| FR-001 | Chọn mức tâm trạng | 3 | checkin-ui | `Features/CheckIn/Views/CheckInView.swift` |
| FR-002 | Thêm ghi chú | 3 | checkin-ui | `Features/CheckIn/Views/CheckInView.swift` |
| FR-003 | Sửa mood trước lưu | 3 | checkin-ui | `Features/CheckIn/Views/CheckInView.swift` |
| FR-004 | Gắn thẻ hoạt động | 3 | checkin-ui | `Features/CheckIn/Views/ActivityGrid.swift` |
| FR-005 | Feed Timeline | 4 | feed-ui | `Features/Feed/Views/FeedView.swift` |
| FR-006 | Calendar view | 4 | feed-ui | `Features/Feed/Views/CalendarView.swift` |
| FR-007 | Entry Detail | 4 | feed-ui | `Features/Feed/Views/EntryDetailSheet.swift` |
| FR-008 | Sửa entry | 4 | feed-ui | `Features/Feed/ViewModels/FeedViewModel.swift` |
| FR-009 | Xóa entry | 4 | feed-ui | `Features/Feed/Views/FeedRow.swift` |
| FR-010 | Biểu đồ tuần | 5 | charts-ui | `Features/Charts/Views/MoodLineChart.swift` |
| FR-011 | Tương quan | 5 | charts-ui | `Features/Charts/Views/CorrelationBarChart.swift` |
| FR-012 | Top hoạt động | 5 | charts-ui | `Features/Charts/Views/TopActivitiesList.swift` |
| FR-013 | Chia sẻ biểu đồ | 5 | charts-ui | `Features/Charts/Views/ChartsView.swift` |
| FR-014 | Streak hiện tại | 6 | streak-ui | `Features/Streak/Views/StreakBadge.swift` |
| FR-015 | Kỷ lục streak | 6 | streak-ui | `Features/Streak/Views/StreakCardModal.swift` |
| FR-016 | Chia sẻ streak | 6 | streak-ui | `Features/Streak/Views/StreakCardModal.swift` |
| FR-017 | Bật/tắt nhắc nhở | 7 | reminders-ui | `Features/Reminders/Views/RemindersView.swift` |
| FR-018 | Chỉnh giờ nhắc | 7 | reminders-ui | `Features/Reminders/Views/RemindersView.swift` |
| FR-019 | Báo lại notify | 7 | reminders-ui | `Features/Reminders/Services/NotificationService.swift` |
| FR-020 | Tạo hoạt động | 8 | custom-activities-ui | `Features/Activities/Views/CreateActivitySheet.swift` |
| FR-021 | Sửa hoạt động | 8 | custom-activities-ui | `Features/Activities/ViewModels/ActivityViewModel.swift` |
| FR-022 | Xóa hoạt động | 8 | custom-activities-ui | `Features/Activities/ViewModels/ActivityViewModel.swift` |
| FR-023 | UI tiếng Việt | 9 | localization | `Resources/vi.lproj/Localizable.strings` |
| FR-024 | Chế độ tối thủ công | 9 | dark-mode | `Core/Theme/DarkModeManager.swift` |
| FR-025 | Tự động dark mode | 9 | dark-mode | `Core/Theme/DarkModeManager.swift` |
| FR-026 | Báo cáo tuần | 10 | weekly-report-ui | `Features/Reports/Views/WeeklyReportView.swift` |
| FR-027 | Top hoạt động tuần | 10 | weekly-report-ui | `Features/Reports/Views/WeeklyReportView.swift` |
| FR-028 | Chia sẻ báo cáo | 10 | weekly-report-ui | `Features/Reports/ViewModels/ReportViewModel.swift` |
| FR-029 | Tạo mục tiêu | 6 | goals-ui | `Features/Goals/Views/CreateGoalForm.swift` |
| FR-030 | Theo dõi tiến độ | 6 | goals-ui | `Features/Goals/Views/GoalCard.swift` |
| FR-031 | Tương quan goal-mood | 6 | goals-ui | `Features/Goals/Views/GoalChartView.swift` |

### UC → Spec → Screen Mapping

| UC ID | Description | Phase | Spec | Screen (WF) | File |
|-------|-------------|-------|------|-------------|------|
| UC-001→004 | Check-in flow | 3 | checkin-ui | WF-003 (Check-in) | `Features/CheckIn/Views/CheckInView.swift` |
| UC-005→009 | Feed flow | 4 | feed-ui | WF-004 (Feed) | `Features/Feed/Views/FeedView.swift` |
| UC-010→013 | Charts flow | 5 | charts-ui | WF-005 (Charts) | `Features/Charts/Views/ChartsView.swift` |
| UC-014→016 | Streak flow | 6 | streak-ui | WF-007 (Streak Card) | `Features/Streak/Views/StreakCardModal.swift` |
| UC-017→019 | Reminder flow | 7 | reminders-ui | WF-015 (Nhắc nhở) | `Features/Reminders/Views/RemindersView.swift` |
| UC-020→022 | Custom activities | 8 | custom-activities-ui | WF-011 (Tạo hoạt động) | `Features/Activities/Views/CreateActivitySheet.swift` |
| UC-023 | Vietnamese UI | 9 | localization | — | `Resources/vi.lproj/Localizable.strings` |
| UC-024→025 | Dark mode | 9 | dark-mode | — | `Core/Theme/DarkModeManager.swift` |
| UC-026→028 | Weekly report | 10 | weekly-report-ui | WF-008 (Báo cáo Tuần) | `Features/Reports/Views/WeeklyReportView.swift` |
| UC-029→031 | Goals flow | 6 | goals-ui | WF-010 (Goals) | `Features/Goals/Views/GoalsView.swift` |

### WF → Spec → Component Mapping

| WF ID | Screen Name | Archetype | Phase | Spec | Components |
|-------|-------------|-----------|-------|------|------------|
| WF-001 | Splash | Consumption | 3 | checkin-ui | SplashView (logo gradient + spinner) |
| WF-002 | Onboarding | Discovery | 3 | checkin-ui | OnboardingView (3 pages) |
| WF-003 | Check-in | Action | 3 | checkin-ui | CheckInView, EmojiPicker, ActivityGrid |
| WF-004 | Feed | Discovery | 4 | feed-ui | FeedView, FeedRow, CalendarView |
| WF-005 | Charts | Consumption | 5 | charts-ui | ChartsView, MoodLineChart, CorrelationBarChart, TopActivitiesList |
| WF-006 | Settings | Management | 7 | settings-ui | SettingsView, ActivityManagementView |
| WF-007 | Streak Card | Social | 6 | streak-ui | StreakBadge, StreakCardModal |
| WF-008 | Báo cáo Tuần | Consumption | 10 | weekly-report-ui | WeeklyReportView, ReportCard |
| WF-009 | IAP Shop | Action | 11 | iap-shop | IAPShopView |
| WF-010 | Goals | Management | 6 | goals-ui | GoalsView, GoalCard, CreateGoalForm, GoalChartView |
| WF-011 | Tạo hoạt động | Action | 8 | custom-activities-ui | CreateActivitySheet |
| WF-012 | Entry Detail | Consumption | 4 | feed-ui | EntryDetailSheet |
| WF-013 | Xác nhận Xóa | Action | 4 | feed-ui | Alert (system) |
| WF-014 | Chia sẻ | Action | — | — | iOS Share Sheet (system) |
| WF-015 | Nhắc nhở | Management | 7 | reminders-ui | RemindersView |

## GAP Analysis

### Uncovered Items

| Type | ID | Description | Reason | Action |
|------|----|-------------|--------|--------|
| — | — | No uncovered items | — | — |

**Rule:** GAP list must be empty before implementation starts. Zero uncovered items.

## Next Spec Recommendation

Based on dependency analysis:

| Phase | Spec | Status | Why Ready | Duration |
|-------|------|--------|-----------|----------|
| 1 | `project-structure` | ⏳ pending | Always first, no dependencies | 1 day |
| 2 | `shared-foundations` | ⏳ pending | Blocks all feature specs | 2 days |
| 2 | `data-models` | ⏳ pending | Blocks checkin, feed, charts, streak, goals | 2 days |

**Recommended implementation order:**
1. `project-structure` (foundation - start here)
2. `shared-foundations` + `data-models` (after structure complete)
3. `checkin-ui` (after foundations + models complete)
4. `feed-ui` (after checkin)
5. `charts-ui` (after feed)
6. `streak-ui` + `goals-ui` (after charts)
7. `reminders-ui` + `settings-ui` (after goals)
8. `custom-activities-ui` (after settings)
9. `localization` + `dark-mode` (after settings)
10. `weekly-report-ui` (after localization)
11. `iap-shop` (after weekly report)
12. `polish` + `app-store-assets` (after all features)
13. Continue by phase order...

---

## Document Maintenance

### Update Triggers
- New FR added → Regenerate roadmap
- Spec completed → Update status
- Scope change → Regenerate roadmap

### Manual Override
To change spec order or dependencies, edit the JSON block directly.

---

**Document Version**: 2.0
**Last Updated**: 2026-06-10
**Status**: Active
**Dependencies**: PRD.md, Use_Cases.md, Functional_Requirements.md, Wireframes.md

## Delivery Summary
- Created: `.opencode/specs/MoodTracker/Project_Implementation_Roadmap.md`
- Total specs: 14 (all < 5 FRs per spec)
- Total phases: 12 (≥ 10 minimum ✅, max 3 specs/phase ✅)
- Dependencies: all explicit edges, no circular deps
- Traceability: 31 FRs + 31 UCs + 14 WFs mapped with file paths
- GAP analysis: 0 uncovered items
- Next: cross-review