<#
.SYNOPSIS
PowerShell runner for standalone skill repository gro-aarrr-pirate-metrics-diagnosis.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/gro-aarrr-pirate-metrics-diagnosis'
)

$ErrorActionPreference = 'Stop'
$SkillId = '326'
$SkillSlug = 'gro-aarrr-pirate-metrics-diagnosis'
$RepoUrl = 'https://github.com/vbc-official/gro-aarrr-pirate-metrics-diagnosis.git'

$RequiredInputs = @(
    @{ Field = 'Funnel Volume & Conversion Table'; Detail = 'Weekly or monthly counts for Visitors, Signups, Activated Users, Retained D30/M3, Paid Customers, and Referrers.' },
    @{ Field = 'Cohort Retention Curves'; Detail = 'D1, D7, D30, and D90 retention percentages segmented by acquisition channel and plan tier.' },
    @{ Field = 'Unit Economics Baseline'; Detail = 'Blended CAC, gross margin percentage, ARPU, payback period target, and current LTV.' },
    @{ Field = 'North Star & Activation Definition'; Detail = 'Exact behavioral event(s) that define an activated user within the first 24-72 hours.' }
)
$Checklist = @(
    'Completed AARRR stage baseline table with 90-day conversion rates and segment splits.',
    'Sensitivity model showing 12-month revenue lift per 10% improvement at each stage.',
    'Ranked bottleneck diagnosis memo naming the #1 constraint and supporting cohort evidence.',
    '30-day action backlog mapped directly to the primary bottleneck stage.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Diagnosing Full-Funnel Bottlenecks Using AARRR Pirate Metrics'
            Category = 'Growth, Paid Ads & CRO'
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
