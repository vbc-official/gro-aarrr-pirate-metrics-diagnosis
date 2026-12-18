---
name: gro-aarrr-pirate-metrics-diagnosis
description: >-
  Use when: Overall revenue or user growth stalls despite steady top-of-funnel traffic. Diagnoses growth bottlenecks across Acquisition, Activation, Retention, Revenue, and Referral stages using cohort data, conversion ratios, and dollar-impact prioritization. Produces: Completed AARRR stage baseline table with 90-day conversion rates and segment splits. | Kích hoạt khi cần: Chẩn đoán điểm nghẽn toàn phễu tăng trưởng với mô hình AARRR - Phát hiện nút thắt tăng trưởng xuyên suốt 5 giai đoạn Acquisition, Activation, Retention, Revenue và Referral bằng dữ liệu cohort, tỷ lệ chuyển đổi và ưu tiên theo tác động doanh thu..
---

# Diagnosing Full-Funnel Bottlenecks Using AARRR Pirate Metrics (Chẩn đoán điểm nghẽn toàn phễu tăng trưởng với mô hình AARRR)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-aarrr-pirate-metrics-diagnosis`
> **VI Summary:** Phát hiện nút thắt tăng trưởng xuyên suốt 5 giai đoạn Acquisition, Activation, Retention, Revenue và Referral bằng dữ liệu cohort, tỷ lệ chuyển đổi và ưu tiên theo tác động doanh thu.

## 1. When to Use / Khi nào kích hoạt
- Overall revenue or user growth stalls despite steady top-of-funnel traffic.
- Leadership debates whether to invest in paid acquisition, onboarding, or pricing.
- Quarterly growth planning requires quantifying which funnel stage yields the highest ROI.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Fix retention and activation leaks before scaling paid acquisition spend.
- Measure stage transitions using time-bounded cohorts rather than blended averages.
- Rank bottlenecks by marginal revenue or LTV impact per engineering/marketing week.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Funnel Volume & Conversion Table** | Weekly or monthly counts for Visitors, Signups, Activated Users, Retained D30/M3, Paid Customers, and Referrers. |
| **Cohort Retention Curves** | D1, D7, D30, and D90 retention percentages segmented by acquisition channel and plan tier. |
| **Unit Economics Baseline** | Blended CAC, gross margin percentage, ARPU, payback period target, and current LTV. |
| **North Star & Activation Definition** | Exact behavioral event(s) that define an activated user within the first 24-72 hours. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Baseline Each AARRR Stage
  - Map every user-facing event to Acquisition, Activation, Retention, Revenue, or Referral.
  - Calculate stage-to-stage conversion rates and median time-to-convert over the trailing 90 days.

### Step 2: Segment by Channel and Persona
  - Break down activation and D30 retention by top 5 acquisition sources (organic, paid search, paid social, referral, direct).
  - Isolate high-volume low-retention channels that artificially depress blended funnel performance.

### Step 3: Detect the Primary Bottleneck
  - Compare each stage against category benchmarks and internal historical bests.
  - Flag the earliest stage showing both steep absolute drop-off and recoverable variance across segments.

### Step 4: Model Marginal Dollar Impact
  - Run a sensitivity table simulating a +10% relative lift at each AARRR stage independently.
  - Compute projected 12-month net revenue and CAC payback improvement for each scenario.

### Step 5: Sequence the 30-Day Intervention Plan
  - Select the top 1-2 bottleneck stages and assign 3-5 hypothesis-backed experiments.
  - Define leading indicator guardrails so downstream teams do not optimize vanity metrics.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Activation Rate = (Users reaching Aha-Moment within T hours / New Signups) x 100%.
- Effective LTV = (ARPU x Gross Margin %) / Monthly Revenue Churn Rate.
- Rule of Thumb: Never scale paid Acquisition if D30 cohort retention has not flattened above zero.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using unsegmented blended conversion rates that hide broken paid channels behind strong organic traffic.
- [!] Treating raw signup volume as Activation instead of requiring core product value delivery.
- [!] Pouring budget into Referral programs before users organically retain and love the product.

### Verification Checklist
- [ ] Completed AARRR stage baseline table with 90-day conversion rates and segment splits.
- [ ] Sensitivity model showing 12-month revenue lift per 10% improvement at each stage.
- [ ] Ranked bottleneck diagnosis memo naming the #1 constraint and supporting cohort evidence.
- [ ] 30-day action backlog mapped directly to the primary bottleneck stage.
