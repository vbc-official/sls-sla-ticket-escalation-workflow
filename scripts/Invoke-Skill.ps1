<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-sla-ticket-escalation-workflow.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-sla-ticket-escalation-workflow'
)

$ErrorActionPreference = 'Stop'
$SkillId = '193'
$SkillSlug = 'sls-sla-ticket-escalation-workflow'
$RepoUrl = 'https://github.com/vbc-official/sls-sla-ticket-escalation-workflow.git'

$RequiredInputs = @(
    @{ Field = 'Các kênh tiếp nhận khiếu nại'; Detail = 'Hotline, Livechat, Email, Zalo OA, Fanpage, Portal hỗ trợ.' },
    @{ Field = 'Danh mục nhóm vấn đề thường gặp'; Detail = 'Lỗi kỹ thuật/sản phẩm, Sai sót giao nhận/thanh toán, Yêu cầu hướng dẫn, Khiếu nại thái độ nhân viên.' },
    @{ Field = 'Cơ cấu đội ngũ xử lý'; Detail = 'Tuyến 1 (CSKH), Tuyến 2 (Chuyên viên kỹ thuật/Vận hành), Tuyến 3 (Quản lý/Lãnh đạo/Pháp chế).' },
    @{ Field = 'Cam kết hợp đồng hiện hành'; Detail = 'Các điều khoản SLA đã ký với khách hàng B2B VIP hoặc chính sách công bố với khách lẻ.' }
)
$Checklist = @(
    'Bảng Ma trận phân loại mức độ sự cố (P1-P4) và Thời gian cam kết SLA (FRT, Resolution).',
    'Sơ đồ luồng Chuyển cấp (Escalation Workflow) L1 - L2 - L3 kèm biểu mẫu chuyển giao thông tin.',
    'Bộ mẫu tin nhắn phản hồi xác nhận, cập nhật tiến độ và thông báo hoàn tất xử lý.',
    'Dashboard theo dõi SLA Compliance, FCR, MTTR và báo cáo Root Cause Analysis.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết lập SLA xử lý ticket khiếu nại và quy trình chuyển cấp (Escalation)'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
