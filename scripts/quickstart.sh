#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="326"
SKILL_SLUG="gro-aarrr-pirate-metrics-diagnosis"
REPO_URL="https://github.com/vbc-official/gro-aarrr-pirate-metrics-diagnosis.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Funnel Volume & Conversion Table" "Weekly or monthly counts for Visitors, Signups, Activated Users, Retained D30/M3, Paid Customers, and Referrers."
  printf '  - %s: %s\n' "Cohort Retention Curves" "D1, D7, D30, and D90 retention percentages segmented by acquisition channel and plan tier."
  printf '  - %s: %s\n' "Unit Economics Baseline" "Blended CAC, gross margin percentage, ARPU, payback period target, and current LTV."
  printf '  - %s: %s\n' "North Star & Activation Definition" "Exact behavioral event(s) that define an activated user within the first 24-72 hours."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Completed AARRR stage baseline table with 90-day conversion rates and segment splits."
  printf '%s\n' "2. [ ] Sensitivity model showing 12-month revenue lift per 10% improvement at each stage."
  printf '%s\n' "3. [ ] Ranked bottleneck diagnosis memo naming the #1 constraint and supporting cohort evidence."
  printf '%s\n' "4. [ ] 30-day action backlog mapped directly to the primary bottleneck stage."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
