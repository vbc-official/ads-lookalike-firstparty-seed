#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="141"
SKILL_SLUG="ads-lookalike-firstparty-seed"
REPO_URL="https://github.com/vbc-official/ads-lookalike-firstparty-seed.git"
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
  printf '  - %s: %s\n' "Dữ liệu đơn hàng CRM / POS" "Lịch sử giao dịch 6-12 tháng (Customer ID, Email, SĐT, Tổng chi tiêu LTV, Số lần mua, Ngày mua gần nhất)."
  printf '  - %s: %s\n' "Tiêu chí phân hạng khách hàng" "Ngưỡng giá trị đơn hàng cao (High AOV) hoặc Top 20% khách hàng tạo ra 80% doanh thu."
  printf '  - %s: %s\n' "Nền tảng quảng cáo đích" "Meta Ads Manager, TikTok Ads Manager, Google Ads (Customer Match)."
  printf '  - %s: %s\n' "Tài khoản quảng cáo lịch sử" "Hiệu suất hiện tại của Broad Targeting vs các tệp Lookalike đang chạy."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Quy chuẩn lọc và làm sạch file CSV First-Party Seed Audience (Top LTV / Repeat Buyers)."
  printf '%s\n' "2. [ ] Hướng dẫn chuẩn hóa các trường dữ liệu (84-phone, email, LTV) để đạt Match Rate >= 60%."
  printf '%s\n' "3. [ ] Kế hoạch test đối chứng Advantage+ Audience (có Seed) vs Broad Targeting."
  printf '%s\n' "4. [ ] Lịch trình cập nhật và đồng bộ tệp First-Party định kỳ."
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
