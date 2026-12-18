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
