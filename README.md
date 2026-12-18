# Diagnosing Full-Funnel Bottlenecks Using AARRR Pirate Metrics (Chẩn đoán điểm nghẽn toàn phễu tăng trưởng với mô hình AARRR)

> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-aarrr-pirate-metrics-diagnosis` | **License:** MIT

- **EN:** Diagnoses growth bottlenecks across Acquisition, Activation, Retention, Revenue, and Referral stages using cohort data, conversion ratios, and dollar-impact prioritization.
- **VI:** **Chẩn đoán điểm nghẽn toàn phễu tăng trưởng với mô hình AARRR** - Phát hiện nút thắt tăng trưởng xuyên suốt 5 giai đoạn Acquisition, Activation, Retention, Revenue và Referral bằng dữ liệu cohort, tỷ lệ chuyển đổi và ưu tiên theo tác động doanh thu.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Diagnosing Full-Funnel Bottlenecks Using AARRR Pirate Metrics** (**Chẩn đoán điểm nghẽn toàn phễu tăng trưởng với mô hình AARRR**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Overall revenue or user growth stalls despite steady top-of-funnel traffic.
- Leadership debates whether to invest in paid acquisition, onboarding, or pricing.
- Quarterly growth planning requires quantifying which funnel stage yields the highest ROI.

**Sample Prompts (EN / VI):**
- *"Use `gro-aarrr-pirate-metrics-diagnosis` to execute Diagnosing Full-Funnel Bottlenecks Using AARRR Pirate Metrics for my current project."*
- *"Áp dụng skill `gro-aarrr-pirate-metrics-diagnosis` (Chẩn đoán điểm nghẽn toàn phễu tăng trưởng với mô hình AARRR) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Diagnosing Full-Funnel Bottlenecks Using AARRR Pirate Metrics."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Fix retention and activation leaks before scaling paid acquisition spend.
- Measure stage transitions using time-bounded cohorts rather than blended averages.
- Rank bottlenecks by marginal revenue or LTV impact per engineering/marketing week.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Funnel Volume & Conversion Table** | Weekly or monthly counts for Visitors, Signups, Activated Users, Retained D30/M3, Paid Customers, and Referrers. |
| **Cohort Retention Curves** | D1, D7, D30, and D90 retention percentages segmented by acquisition channel and plan tier. |
| **Unit Economics Baseline** | Blended CAC, gross margin percentage, ARPU, payback period target, and current LTV. |
| **North Star & Activation Definition** | Exact behavioral event(s) that define an activated user within the first 24-72 hours. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Funnel Volume & Conversion Table": "<Weekly or monthly counts for Visitors, Signups, >",
  "Cohort Retention Curves": "<D1, D7, D30, and D90 retention percentages segme>",
  "Unit Economics Baseline": "<Blended CAC, gross margin percentage, ARPU, payb>",
  "North Star & Activation Definition": "<Exact behavioral event(s) that define an activat>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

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

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Activation Rate = (Users reaching Aha-Moment within T hours / New Signups) x 100%.
- Effective LTV = (ARPU x Gross Margin %) / Monthly Revenue Churn Rate.
- Rule of Thumb: Never scale paid Acquisition if D30 cohort retention has not flattened above zero.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using unsegmented blended conversion rates that hide broken paid channels behind strong organic traffic.
- [!] Treating raw signup volume as Activation instead of requiring core product value delivery.
- [!] Pouring budget into Referral programs before users organically retain and love the product.

### Verification Checklist
- [ ] Completed AARRR stage baseline table with 90-day conversion rates and segment splits.
- [ ] Sensitivity model showing 12-month revenue lift per 10% improvement at each stage.
- [ ] Ranked bottleneck diagnosis memo naming the #1 constraint and supporting cohort evidence.
- [ ] 30-day action backlog mapped directly to the primary bottleneck stage.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/gro-aarrr-pirate-metrics-diagnosis.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\gro-aarrr-pirate-metrics-diagnosis` (Windows) or `~/.gemini/config/plugins/gro-aarrr-pirate-metrics-diagnosis` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/gro-aarrr-pirate-metrics-diagnosis/` into `.agents/skills/gro-aarrr-pirate-metrics-diagnosis` or `.claude/skills/gro-aarrr-pirate-metrics-diagnosis`.

### Repository Layout / Cấu trúc tệp
```text
gro-aarrr-pirate-metrics-diagnosis/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/gro-aarrr-pirate-metrics-diagnosis/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
