#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="193"
SKILL_SLUG="sls-sla-ticket-escalation-workflow"
REPO_URL="https://github.com/vbc-official/sls-sla-ticket-escalation-workflow.git"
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
  printf '  - %s: %s\n' "Các kênh tiếp nhận khiếu nại" "Hotline, Livechat, Email, Zalo OA, Fanpage, Portal hỗ trợ."
  printf '  - %s: %s\n' "Danh mục nhóm vấn đề thường gặp" "Lỗi kỹ thuật/sản phẩm, Sai sót giao nhận/thanh toán, Yêu cầu hướng dẫn, Khiếu nại thái độ nhân viên."
  printf '  - %s: %s\n' "Cơ cấu đội ngũ xử lý" "Tuyến 1 (CSKH), Tuyến 2 (Chuyên viên kỹ thuật/Vận hành), Tuyến 3 (Quản lý/Lãnh đạo/Pháp chế)."
  printf '  - %s: %s\n' "Cam kết hợp đồng hiện hành" "Các điều khoản SLA đã ký với khách hàng B2B VIP hoặc chính sách công bố với khách lẻ."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng Ma trận phân loại mức độ sự cố (P1-P4) và Thời gian cam kết SLA (FRT, Resolution)."
  printf '%s\n' "2. [ ] Sơ đồ luồng Chuyển cấp (Escalation Workflow) L1 - L2 - L3 kèm biểu mẫu chuyển giao thông tin."
  printf '%s\n' "3. [ ] Bộ mẫu tin nhắn phản hồi xác nhận, cập nhật tiến độ và thông báo hoàn tất xử lý."
  printf '%s\n' "4. [ ] Dashboard theo dõi SLA Compliance, FCR, MTTR và báo cáo Root Cause Analysis."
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
