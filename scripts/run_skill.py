#!/usr/bin/env python3
"""Python runner and input validator for sls-sla-ticket-escalation-workflow."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "193",
  "slug": "sls-sla-ticket-escalation-workflow",
  "title": "Thiết lập SLA xử lý ticket khiếu nại và quy trình chuyển cấp (Escalation)",
  "description": "Xây dựng hệ thống Cam kết chất lượng dịch vụ (SLA) theo mức độ nghiêm trọng của sự cố (P1-P4), chuẩn hóa quy trình phân loại ticket và luồng chuyển cấp (Escalation L1/L2/L3) giúp xử lý khiếu nại kịp thời, minh bạch và đo lường được.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Các kênh tiếp nhận khiếu nại",
      "detail": "Hotline, Livechat, Email, Zalo OA, Fanpage, Portal hỗ trợ."
    },
    {
      "field": "Danh mục nhóm vấn đề thường gặp",
      "detail": "Lỗi kỹ thuật/sản phẩm, Sai sót giao nhận/thanh toán, Yêu cầu hướng dẫn, Khiếu nại thái độ nhân viên."
    },
    {
      "field": "Cơ cấu đội ngũ xử lý",
      "detail": "Tuyến 1 (CSKH), Tuyến 2 (Chuyên viên kỹ thuật/Vận hành), Tuyến 3 (Quản lý/Lãnh đạo/Pháp chế)."
    },
    {
      "field": "Cam kết hợp đồng hiện hành",
      "detail": "Các điều khoản SLA đã ký với khách hàng B2B VIP hoặc chính sách công bố với khách lẻ."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xây dựng Ma trận phân loại mức độ ưu tiên (Severity P1-P4)",
      "actions": [
        "Định nghĩa rõ 4 mức độ: P1 - Khẩn cấp (sập hệ thống/ảnh hưởng toàn bộ hoặc an toàn), P2 - Cao (lỗi chức năng chính chưa có giải pháp thay thế), P3 - Trung bình (lỗi nhỏ có thể lách), P4 - Thấp (hỏi thông tin/góp ý).",
        "Quy định nâng bậc ưu tiên tự động nếu khách hàng là VIP/Key Account hoặc khiếu nại có nguy cơ lan truyền mạng xã hội."
      ]
    },
    {
      "stepTitle": "Thiết lập bảng Cam kết SLA (FRT & Resolution Time)",
      "actions": [
        "Gán mục tiêu Thời gian phản hồi đầu tiên (FRT) và Thời gian xử lý hoàn tất (Resolution Time) cho từng mức P1-P4 (ví dụ: P1 FRT <= 15 phút, xử lý <= 4 giờ; P3 FRT <= 2 giờ, xử lý <= 24 giờ).",
        "Cài đặt cảnh báo sắp vi phạm SLA (SLA Breach Warning) ở mốc 75% thời gian cho phép."
      ]
    },
    {
      "stepTitle": "Thiết kế luồng Chuyển cấp (Escalation Matrix L1 -> L2 -> L3)",
      "actions": [
        "Quy định rõ phạm vi L1 (CSKH) tự xử lý (mục tiêu giải quyết ngay lần đầu FCR >= 70%) và điều kiện chuyển lên L2 (Kỹ thuật/Vận hành) hoặc L3 (Quản lý).",
        "Bắt buộc L1 phải đính kèm đủ thông tin tái hiện lỗi/ảnh chụp/mã đơn khi chuyển ticket để L2 không phải hỏi lại khách hàng."
      ]
    },
    {
      "stepTitle": "Quy định nhịp độ cập nhật thông tin cho khách hàng",
      "actions": [
        "Thiết lập quy tắc cập nhật chủ động (Proactive Update): Với ticket P1/P2 chưa xong ngay, phải cập nhật tiến độ cho khách ít nhất 1-2 giờ/lần.",
        "Tuyệt đối không tự ý đóng ticket khi chưa xác nhận khách hàng đã hài lòng với kết quả xử lý."
      ]
    },
    {
      "stepTitle": "Đo lường, phân tích nguyên nhân gốc (RCA) và cải tiến",
      "actions": [
        "Theo dõi hàng tuần các chỉ số: Tỷ lệ đạt SLA (>= 95%), FCR (First Contact Resolution), Thời gian xử lý trung bình (MTTR).",
        "Thực hiện họp phân tích nguyên nhân gốc (Root Cause Analysis) cho mọi sự cố P1 và các nhóm lỗi lặp lại nhiều nhất."
      ]
    }
  ],
  "rules": [
    "Tỷ lệ tuân thủ SLA (%) = (Số ticket xử lý đúng hạn SLA / Tổng số ticket tiếp nhận) x 100% (Mục tiêu chuẩn >= 95%).",
    "Quy tắc Chuyển cấp chức năng vs Phân cấp: Chuyển cấp chức năng khi vượt quá chuyên môn (L1 -> L2); Chuyển cấp quản lý khi quá hạn SLA hoặc khách hàng yêu cầu gặp cấp trên.",
    "Nguyên tắc 'Một đầu mối chịu trách nhiệm': Dù ticket được chuyển sang L2/L3 xử lý bên trong, CSKH (hoặc người giữ ticket chính) vẫn chịu trách nhiệm theo dõi và báo kết quả cuối cùng cho khách."
  ],
  "pitfalls": [
    "Đặt SLA quá tham vọng trên giấy (ví dụ: xử lý mọi lỗi trong 1 giờ) nhưng không có nhân sự trực, dẫn đến tỷ lệ vi phạm SLA 60-70%.",
    "Chuyển ticket lòng vòng giữa CSKH và Kỹ thuật mà không ai chịu trách nhiệm cập nhật lại cho khách hàng đang chờ.",
    "Nhân viên bấm đóng ticket vội vàng để đẹp báo cáo SLA dù vấn đề của khách chưa được giải quyết triệt để."
  ],
  "checklist": [
    "Bảng Ma trận phân loại mức độ sự cố (P1-P4) và Thời gian cam kết SLA (FRT, Resolution).",
    "Sơ đồ luồng Chuyển cấp (Escalation Workflow) L1 - L2 - L3 kèm biểu mẫu chuyển giao thông tin.",
    "Bộ mẫu tin nhắn phản hồi xác nhận, cập nhật tiến độ và thông báo hoàn tất xử lý.",
    "Dashboard theo dõi SLA Compliance, FCR, MTTR và báo cáo Root Cause Analysis."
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
