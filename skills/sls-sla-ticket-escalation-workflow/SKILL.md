---
name: sls-sla-ticket-escalation-workflow
description: >-
  Kích hoạt khi: Khiếu nại của khách hàng gửi về qua nhiều kênh (Hotline, Email, Zalo, Facebook) bị trôi, xử lý chậm trễ hoặc đùn đẩy trách nhiệm giữa các bộ phận. Xây dựng hệ thống Cam kết chất lượng dịch vụ (SLA) theo mức độ nghiêm trọng của sự cố (P1-P4), chuẩn hóa quy trình phân loại ticket và luồng chuyển cấp (Escalation L1/L2/L3) giúp xử lý khiếu nại kịp thời, minh bạch và đo lường được. Đầu ra: Bảng Ma trận phân loại mức độ sự cố (P1-P4) và Thời gian cam kết SLA (FRT, Resolution).
---

# Thiết lập SLA xử lý ticket khiếu nại và quy trình chuyển cấp (Escalation)

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Repository:** `vbc-official/sls-sla-ticket-escalation-workflow`

## 1. Khi nào kích hoạt
- Khiếu nại của khách hàng gửi về qua nhiều kênh (Hotline, Email, Zalo, Facebook) bị trôi, xử lý chậm trễ hoặc đùn đẩy trách nhiệm giữa các bộ phận.
- Nhân viên CSKH tuyến đầu không biết lỗi nào cần báo gấp cho Kỹ thuật/Quản lý, dẫn đến sự cố nghiêm trọng bị xử lý như yêu cầu thông thường.
- Doanh nghiệp cần thiết lập bộ chỉ số FRT, MTTR và SLA Compliance trên phần mềm Helpdesk (Zendesk, Freshdesk, Jira Service, Pancake).

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 (trách nhiệm tiếp nhận, giải quyết phản ánh, yêu cầu của người tiêu dùng đúng thời hạn).
- Chuẩn quản trị dịch vụ ITIL / Helpdesk (Ma trận Mức độ ưu tiên = Tác động x Độ khẩn cấp; Phân tầng hỗ trợ Tier 1 - Tier 2 - Tier 3).
- Các chỉ số SLA chuẩn: First Response Time (FRT - Thời gian phản hồi đầu), Resolution Time (Thời gian xử lý dứt điểm), Escalation Rate.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Các kênh tiếp nhận khiếu nại** | Hotline, Livechat, Email, Zalo OA, Fanpage, Portal hỗ trợ. |
| **Danh mục nhóm vấn đề thường gặp** | Lỗi kỹ thuật/sản phẩm, Sai sót giao nhận/thanh toán, Yêu cầu hướng dẫn, Khiếu nại thái độ nhân viên. |
| **Cơ cấu đội ngũ xử lý** | Tuyến 1 (CSKH), Tuyến 2 (Chuyên viên kỹ thuật/Vận hành), Tuyến 3 (Quản lý/Lãnh đạo/Pháp chế). |
| **Cam kết hợp đồng hiện hành** | Các điều khoản SLA đã ký với khách hàng B2B VIP hoặc chính sách công bố với khách lẻ. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xây dựng Ma trận phân loại mức độ ưu tiên (Severity P1-P4)
  - Định nghĩa rõ 4 mức độ: P1 - Khẩn cấp (sập hệ thống/ảnh hưởng toàn bộ hoặc an toàn), P2 - Cao (lỗi chức năng chính chưa có giải pháp thay thế), P3 - Trung bình (lỗi nhỏ có thể lách), P4 - Thấp (hỏi thông tin/góp ý).
  - Quy định nâng bậc ưu tiên tự động nếu khách hàng là VIP/Key Account hoặc khiếu nại có nguy cơ lan truyền mạng xã hội.

### Bước 2: Thiết lập bảng Cam kết SLA (FRT & Resolution Time)
  - Gán mục tiêu Thời gian phản hồi đầu tiên (FRT) và Thời gian xử lý hoàn tất (Resolution Time) cho từng mức P1-P4 (ví dụ: P1 FRT <= 15 phút, xử lý <= 4 giờ; P3 FRT <= 2 giờ, xử lý <= 24 giờ).
  - Cài đặt cảnh báo sắp vi phạm SLA (SLA Breach Warning) ở mốc 75% thời gian cho phép.

### Bước 3: Thiết kế luồng Chuyển cấp (Escalation Matrix L1 -> L2 -> L3)
  - Quy định rõ phạm vi L1 (CSKH) tự xử lý (mục tiêu giải quyết ngay lần đầu FCR >= 70%) và điều kiện chuyển lên L2 (Kỹ thuật/Vận hành) hoặc L3 (Quản lý).
  - Bắt buộc L1 phải đính kèm đủ thông tin tái hiện lỗi/ảnh chụp/mã đơn khi chuyển ticket để L2 không phải hỏi lại khách hàng.

### Bước 4: Quy định nhịp độ cập nhật thông tin cho khách hàng
  - Thiết lập quy tắc cập nhật chủ động (Proactive Update): Với ticket P1/P2 chưa xong ngay, phải cập nhật tiến độ cho khách ít nhất 1-2 giờ/lần.
  - Tuyệt đối không tự ý đóng ticket khi chưa xác nhận khách hàng đã hài lòng với kết quả xử lý.

### Bước 5: Đo lường, phân tích nguyên nhân gốc (RCA) và cải tiến
  - Theo dõi hàng tuần các chỉ số: Tỷ lệ đạt SLA (>= 95%), FCR (First Contact Resolution), Thời gian xử lý trung bình (MTTR).
  - Thực hiện họp phân tích nguyên nhân gốc (Root Cause Analysis) cho mọi sự cố P1 và các nhóm lỗi lặp lại nhiều nhất.

## 5. Công thức & Quy tắc kiểm soát
- Tỷ lệ tuân thủ SLA (%) = (Số ticket xử lý đúng hạn SLA / Tổng số ticket tiếp nhận) x 100% (Mục tiêu chuẩn >= 95%).
- Quy tắc Chuyển cấp chức năng vs Phân cấp: Chuyển cấp chức năng khi vượt quá chuyên môn (L1 -> L2); Chuyển cấp quản lý khi quá hạn SLA hoặc khách hàng yêu cầu gặp cấp trên.
- Nguyên tắc 'Một đầu mối chịu trách nhiệm': Dù ticket được chuyển sang L2/L3 xử lý bên trong, CSKH (hoặc người giữ ticket chính) vẫn chịu trách nhiệm theo dõi và báo kết quả cuối cùng cho khách.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Đặt SLA quá tham vọng trên giấy (ví dụ: xử lý mọi lỗi trong 1 giờ) nhưng không có nhân sự trực, dẫn đến tỷ lệ vi phạm SLA 60-70%.
- [!] Chuyển ticket lòng vòng giữa CSKH và Kỹ thuật mà không ai chịu trách nhiệm cập nhật lại cho khách hàng đang chờ.
- [!] Nhân viên bấm đóng ticket vội vàng để đẹp báo cáo SLA dù vấn đề của khách chưa được giải quyết triệt để.

### Checklist đầu ra bắt buộc
- [ ] Bảng Ma trận phân loại mức độ sự cố (P1-P4) và Thời gian cam kết SLA (FRT, Resolution).
- [ ] Sơ đồ luồng Chuyển cấp (Escalation Workflow) L1 - L2 - L3 kèm biểu mẫu chuyển giao thông tin.
- [ ] Bộ mẫu tin nhắn phản hồi xác nhận, cập nhật tiến độ và thông báo hoàn tất xử lý.
- [ ] Dashboard theo dõi SLA Compliance, FCR, MTTR và báo cáo Root Cause Analysis.
