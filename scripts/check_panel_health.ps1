param([string]$LogPath = 'D:/LogisticOptimization-_Capstone_168/work/panel/review-readiness-20261125/health-monitor.jsonl')
$ErrorActionPreference = 'Stop'
$deadline = [DateTimeOffset]::Parse('2026-11-26T14:00:00+05:30')
if ([DateTimeOffset]::UtcNow -gt $deadline) { Write-Output 'Panel health monitor expired.'; exit 0 }
$row = @{ checkedAt = [DateTimeOffset]::Now.ToString('o'); healthy = $false; url = 'https://india-portwatch.vercel.app/api/health' }
try {
    $response = Invoke-WebRequest -Uri $row.url -TimeoutSec 20
    $health = $response.Content | ConvertFrom-Json
    $row.http = [int]$response.StatusCode
    $row.service = $health.service.status
    $row.sha = $health.release.sha
    $row.freeBytes = $health.stateCapacity.freeBytes
    $row.freePercent = $health.stateCapacity.freePercent
    $row.schedulerRunning = $health.service.scheduler.running
    $row.singleOwner = $health.service.scheduler.singleOwner
    $row.failedWriters = @($health.service.failedWriters).Count
    $row.reasons = @($health.service.reasons)
    $row.healthy = $row.http -eq 200 -and $row.service -eq 'ok' -and
        $row.sha -eq '3aa285903d795d785b562d44502b6f72d5bf6f8d' -and
        $health.release.provider.serviceId -eq '128a61e8-a333-4c93-aa77-550d4e923495' -and
        $health.service.durableStoresOk -and $row.schedulerRunning -and $row.singleOwner -and
        $row.failedWriters -eq 0 -and $row.freePercent -ge 20
} catch { $row.error = $_.Exception.Message }
New-Item -ItemType Directory -Force -Path (Split-Path -Parent $LogPath) | Out-Null
$line = $row | ConvertTo-Json -Compress -Depth 8
Add-Content -LiteralPath $LogPath -Value $line -Encoding utf8
Write-Output $line
if (-not $row.healthy) { exit 1 }
exit 0
