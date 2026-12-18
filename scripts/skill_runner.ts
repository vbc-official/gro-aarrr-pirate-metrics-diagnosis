import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
