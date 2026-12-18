#!/usr/bin/env python3
"""Python runner and input validator for gro-aarrr-pirate-metrics-diagnosis."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "326",
  "slug": "gro-aarrr-pirate-metrics-diagnosis",
  "title": "Diagnosing Full-Funnel Bottlenecks Using AARRR Pirate Metrics",
  "description": "Diagnoses growth bottlenecks across Acquisition, Activation, Retention, Revenue, and Referral stages using cohort data, conversion ratios, and dollar-impact prioritization.",
  "category": "Growth, Paid Ads & CRO",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Funnel Volume & Conversion Table",
      "detail": "Weekly or monthly counts for Visitors, Signups, Activated Users, Retained D30/M3, Paid Customers, and Referrers."
    },
    {
      "field": "Cohort Retention Curves",
      "detail": "D1, D7, D30, and D90 retention percentages segmented by acquisition channel and plan tier."
    },
    {
      "field": "Unit Economics Baseline",
      "detail": "Blended CAC, gross margin percentage, ARPU, payback period target, and current LTV."
    },
    {
      "field": "North Star & Activation Definition",
      "detail": "Exact behavioral event(s) that define an activated user within the first 24-72 hours."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Baseline Each AARRR Stage",
      "actions": [
        "Map every user-facing event to Acquisition, Activation, Retention, Revenue, or Referral.",
        "Calculate stage-to-stage conversion rates and median time-to-convert over the trailing 90 days."
      ]
    },
    {
      "stepTitle": "Segment by Channel and Persona",
      "actions": [
        "Break down activation and D30 retention by top 5 acquisition sources (organic, paid search, paid social, referral, direct).",
        "Isolate high-volume low-retention channels that artificially depress blended funnel performance."
      ]
    },
    {
      "stepTitle": "Detect the Primary Bottleneck",
      "actions": [
        "Compare each stage against category benchmarks and internal historical bests.",
        "Flag the earliest stage showing both steep absolute drop-off and recoverable variance across segments."
      ]
    },
    {
      "stepTitle": "Model Marginal Dollar Impact",
      "actions": [
        "Run a sensitivity table simulating a +10% relative lift at each AARRR stage independently.",
        "Compute projected 12-month net revenue and CAC payback improvement for each scenario."
      ]
    },
    {
      "stepTitle": "Sequence the 30-Day Intervention Plan",
      "actions": [
        "Select the top 1-2 bottleneck stages and assign 3-5 hypothesis-backed experiments.",
        "Define leading indicator guardrails so downstream teams do not optimize vanity metrics."
      ]
    }
  ],
  "rules": [
    "Activation Rate = (Users reaching Aha-Moment within T hours / New Signups) x 100%.",
    "Effective LTV = (ARPU x Gross Margin %) / Monthly Revenue Churn Rate.",
    "Rule of Thumb: Never scale paid Acquisition if D30 cohort retention has not flattened above zero."
  ],
  "pitfalls": [
    "Using unsegmented blended conversion rates that hide broken paid channels behind strong organic traffic.",
    "Treating raw signup volume as Activation instead of requiring core product value delivery.",
    "Pouring budget into Referral programs before users organically retain and love the product."
  ],
  "checklist": [
    "Completed AARRR stage baseline table with 90-day conversion rates and segment splits.",
    "Sensitivity model showing 12-month revenue lift per 10% improvement at each stage.",
    "Ranked bottleneck diagnosis memo naming the #1 constraint and supporting cohort evidence.",
    "30-day action backlog mapped directly to the primary bottleneck stage."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
