# 6_kie_upscale.ps1  (#6_render, 6.2)
# Nang do phan giai 1 video bang KIE "video/upscale" (1080P / 2K / 4K), tai ket qua ve, ghi so chi credit.
# Khoa doc tu bien moi truong nguoi dung KIE_API_KEY; khong in ra, khong ghi vao file nao.
# Chot chan: tu choi gui neu (tong da tieu trong so + chi phi du kien) > -Cap. Dung chung so chi voi cac luot Seedance.
# Vi du:
#   powershell -NoProfile -ExecutionPolicy Bypass -File 6_kie_upscale.ps1 -Label UP_v009 -Video <vao.mp4> -OutFile <ra.mp4>
param(
    [Parameter(Mandatory = $true)][string]$Label,
    [Parameter(Mandatory = $true)][string]$Video,
    [Parameter(Mandatory = $true)][string]$OutFile,
    [ValidateSet('1080P', '2K', '4K')][string]$Resolution = '1080P',
    [double]$Cap = 1000,
    [int]$WaitSeconds = 900
)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object System.Text.UTF8Encoding $false
$key = [Environment]::GetEnvironmentVariable('KIE_API_KEY', 'User')
if (-not $key) { throw 'Chua co KIE_API_KEY (bien moi truong nguoi dung).' }
$auth = "Authorization: Bearer $key"
$ledger = Join-Path (Split-Path $PSScriptRoot -Parent) 'seedance_v001\so_chi_credit.jsonl'
$work = Split-Path $OutFile -Parent; New-Item -ItemType Directory -Force $work | Out-Null

function Read-JsonFile([string]$p) { [System.IO.File]::ReadAllText($p, $utf8) | ConvertFrom-Json }
function Add-Ledger($obj) { [System.IO.File]::AppendAllText($ledger, (($obj | ConvertTo-Json -Compress -Depth 6) + "`n"), $utf8) }
function Get-Credit {
    $t = Join-Path $work '_credit.json'; curl.exe -s -H $auth 'https://api.kie.ai/api/v1/chat/credit' -o $t
    $j = Read-JsonFile $t; Remove-Item $t -Force
    if ($j.code -ne 200) { throw "Khong doc duoc so du: code=$($j.code) $($j.msg)" }; [double]$j.data
}
function Get-Spent {
    if (-not (Test-Path $ledger)) { return 0.0 }
    $s = 0.0; $sub = @{}; $done = @{}
    foreach ($line in [System.IO.File]::ReadAllLines($ledger, $utf8)) {
        if (-not $line.Trim()) { continue }; $o = $line | ConvertFrom-Json
        if ($o.event -eq 'result' -and $o.credits_consumed) { $s += [double]$o.credits_consumed; $done[$o.task_id] = $true }
        if ($o.event -eq 'submit') { $sub[$o.task_id] = [double]$o.expected_credits }
    }
    foreach ($k in $sub.Keys) { if (-not $done.ContainsKey($k)) { $s += $sub[$k] } }
    $s
}

$rates = @{ '1080P' = 1.5; '2K' = 3; '4K' = 6 }
$dur = [double](& ffprobe -v error -show_entries format=duration -of csv=p=0 $Video)
$expected = [math]::Ceiling($dur) * $rates[$Resolution]
$size = (Get-Item $Video).Length
if ($size -gt 50MB) { throw "File qua 50 MB ($size byte)." }
if ($dur -gt 60) { throw "Video qua 60 giay ($dur)." }
$spent = Get-Spent; $before = Get-Credit
Write-Host ("So du: {0} | da tieu theo so: {1} | luot nay du kien: {2} ({3} giay x {4}) | tran: {5}" -f $before, $spent, $expected, [math]::Round($dur, 3), $rates[$Resolution], $Cap)
if (($spent + $expected) -gt $Cap) { throw "TU CHOI: vuot tran $Cap credit." }
if ($expected -gt $before) { throw 'TU CHOI: so du khong du.' }

# tai len kho tam cua KIE
$t = Join-Path $work "$Label.upload.json"
curl.exe -s -X POST 'https://kieai.redpandaai.co/api/file-stream-upload' -H $auth -F "file=@$Video" -F 'uploadPath=rau-cau/upscale' -F "fileName=$([IO.Path]::GetFileName($Video))" -o $t
$u = Read-JsonFile $t
if ($u.code -ne 200 -or -not $u.data.downloadUrl) { throw "Tai len loi: code=$($u.code) $($u.msg)" }

$body = [ordered]@{ model = 'video/upscale'; input = [ordered]@{ video_url = $u.data.downloadUrl; resolution = $Resolution } }
$req = Join-Path $work "$Label.request.json"; [System.IO.File]::WriteAllText($req, ($body | ConvertTo-Json -Depth 5), $utf8)
$resp = Join-Path $work "$Label.submit.json"
curl.exe -s -X POST 'https://api.kie.ai/api/v1/jobs/createTask' -H $auth -H 'Content-Type: application/json' --data-binary "@$req" -o $resp
$r = Read-JsonFile $resp
if ($r.code -ne 200 -or -not $r.data.taskId) { Write-Host "KIE TU CHOI: code=$($r.code) msg=$($r.msg)"; Add-Ledger ([ordered]@{ event = 'rejected'; label = $Label; model = 'video/upscale'; code = $r.code; msg = $r.msg; time = (Get-Date -Format s) }); exit 2 }
$taskId = $r.data.taskId
Add-Ledger ([ordered]@{ event = 'submit'; label = $Label; task_id = $taskId; model = 'video/upscale'; resolution = $Resolution; duration = [math]::Round($dur, 3); expected_credits = $expected; balance_before = $before; time = (Get-Date -Format s) })
Write-Host "Da gui. taskId=$taskId"

$info = Join-Path $work "$Label.result.json"; $deadline = (Get-Date).AddSeconds($WaitSeconds); $state = ''
while ($true) {
    curl.exe -s -H $auth "https://api.kie.ai/api/v1/jobs/recordInfo?taskId=$taskId" -o $info
    $i = Read-JsonFile $info
    if ($i.code -ne 200) { Write-Host "recordInfo loi: code=$($i.code) $($i.msg)"; break }
    if ($i.data.state -ne $state) { $state = $i.data.state; Write-Host ("[{0}] state={1}" -f (Get-Date -Format T), $state) }
    if ($state -eq 'success' -or $state -eq 'fail') { break }
    if ((Get-Date) -ge $deadline) { Write-Host "HET THOI GIAN CHO. taskId=$taskId"; exit 3 }
    Start-Sleep -Seconds 5
}
$d = $i.data; $after = Get-Credit; $files = 0
if ($d.state -eq 'success') {
    $res = $d.resultJson | ConvertFrom-Json; $url = @($res.resultUrls)[0]
    curl.exe -s -L $url -o $OutFile; $files = 1; Write-Host "Da tai: $OutFile"
}
Add-Ledger ([ordered]@{ event = 'result'; label = $Label; task_id = $taskId; state = $d.state; credits_consumed = $d.creditsConsumed; cost_time_s = $d.costTime; fail_code = $d.failCode; fail_msg = $d.failMsg; balance_after = $after; files = $files; time = (Get-Date -Format s) })
Write-Host ("KET QUA: state={0} | credit tieu={1} | so du={2} | failCode={3} | failMsg={4}" -f $d.state, $d.creditsConsumed, $after, $d.failCode, $d.failMsg)
