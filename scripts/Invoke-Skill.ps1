<#
.SYNOPSIS
PowerShell runner for standalone skill repository ads-lookalike-firstparty-seed.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ads-lookalike-firstparty-seed'
)

$ErrorActionPreference = 'Stop'
$SkillId = '141'
$SkillSlug = 'ads-lookalike-firstparty-seed'
$RepoUrl = 'https://github.com/vbc-official/ads-lookalike-firstparty-seed.git'

$RequiredInputs = @(
    @{ Field = 'Dữ liệu đơn hàng CRM / POS'; Detail = 'Lịch sử giao dịch 6-12 tháng (Customer ID, Email, SĐT, Tổng chi tiêu LTV, Số lần mua, Ngày mua gần nhất).' },
    @{ Field = 'Tiêu chí phân hạng khách hàng'; Detail = 'Ngưỡng giá trị đơn hàng cao (High AOV) hoặc Top 20% khách hàng tạo ra 80% doanh thu.' },
    @{ Field = 'Nền tảng quảng cáo đích'; Detail = 'Meta Ads Manager, TikTok Ads Manager, Google Ads (Customer Match).' },
    @{ Field = 'Tài khoản quảng cáo lịch sử'; Detail = 'Hiệu suất hiện tại của Broad Targeting vs các tệp Lookalike đang chạy.' }
)
$Checklist = @(
    'Quy chuẩn lọc và làm sạch file CSV First-Party Seed Audience (Top LTV / Repeat Buyers).',
    'Hướng dẫn chuẩn hóa các trường dữ liệu (84-phone, email, LTV) để đạt Match Rate >= 60%.',
    'Kế hoạch test đối chứng Advantage+ Audience (có Seed) vs Broad Targeting.',
    'Lịch trình cập nhật và đồng bộ tệp First-Party định kỳ.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng tệp gốc First-Party LTV cao và Advantage+ Audience'
            Category = 'Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)'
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
