# 6_kie_seedance.ps1  (#6_render)
# Gui 1 luot render Seedance 2.5 len KIE, cho ket qua, tai clip ve, ghi so chi credit.
# Khoa doc tu bien moi truong nguoi dung KIE_API_KEY; khong in ra, khong ghi vao file nao.
#
# Chot chan: tu choi gui neu (tong da tieu trong so + chi phi du kien) > -Cap.
# Moi luot ghi 1 dong vao so_chi_credit.jsonl ngay sau khi KIE tra taskId, de khong gui trung.
#
# Vi du:
#   powershell -NoProfile -ExecutionPolicy Bypass -File 6_kie_seedance.ps1 -Label G7_S10_t1 `
#     -Model bytedance/seedance-2-5-flash -PromptFile <prompt.txt> -Images a.jpg,b.jpg -Audios a.wav `
#     -Duration 4 -OutDir <thu muc>
#   ... -Resume <taskId> -Label ... -OutDir ...     (chi cho va tai ve, khong gui lai)
param(
    [Parameter(Mandatory = $true)][string]$Label,
    [string]$Model = 'bytedance/seedance-2-5-flash',
    [string]$PromptFile,
    [string[]]$Images = @(),
    [string[]]$Audios = @(),
    [string]$FirstFrame,
    [string]$LastFrame,
    [int]$Duration = 4,
    [string]$Resolution = '480p',
    [string]$Aspect = '16:9',
    [bool]$GenerateAudio = $true,
    [Parameter(Mandatory = $true)][string]$OutDir,
    [double]$Cap = 1000,
    [string]$Resume,
    [int]$WaitSeconds = 540
)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object System.Text.UTF8Encoding $false
$key = [Environment]::GetEnvironmentVariable('KIE_API_KEY', 'User')
if (-not $key) { throw 'Chua co KIE_API_KEY (bien moi truong nguoi dung).' }
$auth = "Authorization: Bearer $key"
$ledger = Join-Path (Split-Path $PSScriptRoot -Parent) 'seedance_v001\so_chi_credit.jsonl'
New-Item -ItemType Directory -Force $OutDir | Out-Null
New-Item -ItemType Directory -Force (Split-Path $ledger -Parent) | Out-Null

function Read-JsonFile([string]$p) { [System.IO.File]::ReadAllText($p, $utf8) | ConvertFrom-Json }
function Get-Credit {
    $t = Join-Path $OutDir '_credit.json'
    curl.exe -s -H $auth 'https://api.kie.ai/api/v1/chat/credit' -o $t
    $j = Read-JsonFile $t; Remove-Item $t -Force
    if ($j.code -ne 200) { throw "Khong doc duoc so du: code=$($j.code) $($j.msg)" }
    [double]$j.data
}
function Add-Ledger($obj) { [System.IO.File]::AppendAllText($ledger, (($obj | ConvertTo-Json -Compress -Depth 6) + "`n"), $utf8) }
function Get-Spent {
    if (-not (Test-Path $ledger)) { return 0.0 }
    $sum = 0.0
    foreach ($line in [System.IO.File]::ReadAllLines($ledger, $utf8)) {
        if (-not $line.Trim()) { continue }
        $o = $line | ConvertFrom-Json
        if ($o.event -eq 'result' -and $o.credits_consumed) { $sum += [double]$o.credits_consumed }
    }
    $sum
}
function Get-Pending {
    # luot da gui nhung chua co dong ket qua: coi nhu da tieu chi phi du kien
    if (-not (Test-Path $ledger)) { return 0.0 }
    $sub = @{}; $done = @{}
    foreach ($line in [System.IO.File]::ReadAllLines($ledger, $utf8)) {
        if (-not $line.Trim()) { continue }
        $o = $line | ConvertFrom-Json
        if ($o.event -eq 'submit') { $sub[$o.task_id] = [double]$o.expected_credits }
        if ($o.event -eq 'result') { $done[$o.task_id] = $true }
    }
    $p = 0.0; foreach ($k in $sub.Keys) { if (-not $done.ContainsKey($k)) { $p += $sub[$k] } }
    $p
}
function Send-File([string]$path) {
    if (-not (Test-Path $path)) { throw "Khong thay file: $path" }
    $t = Join-Path $OutDir '_upload.json'
    $name = [System.IO.Path]::GetFileName($path)
    curl.exe -s -X POST 'https://kieai.redpandaai.co/api/file-stream-upload' -H $auth -F "file=@$path" -F 'uploadPath=rau-cau/seedance' -F "fileName=$name" -o $t
    $j = Read-JsonFile $t; Remove-Item $t -Force
    if ($j.code -ne 200 -or -not $j.data.downloadUrl) { throw "Tai len loi ($name): code=$($j.code) $($j.msg)" }
    $j.data.downloadUrl
}

$rates = @{ 'bytedance/seedance-2-5-flash|480p' = 18.5; 'bytedance/seedance-2-5-flash|720p' = 41; 'bytedance/seedance-2-5|480p' = 28; 'bytedance/seedance-2-5|720p' = 63 }
$taskId = $Resume

if (-not $taskId) {
    if (-not $PromptFile) { throw 'Thieu -PromptFile.' }
    $rk = "$Model|$Resolution"
    if (-not $rates.ContainsKey($rk)) { throw "Chua co gia cho $rk." }
    $expected = $rates[$rk] * $Duration
    $spent = Get-Spent; $pending = Get-Pending; $before = Get-Credit
    Write-Host ("So du: {0} | da tieu theo so: {1} | dang cho: {2} | luot nay du kien: {3} | tran: {4}" -f $before, $spent, $pending, $expected, $Cap)
    if (($spent + $pending + $expected) -gt $Cap) { throw "TU CHOI: vuot tran $Cap credit." }
    if ($expected -gt $before) { throw 'TU CHOI: so du khong du.' }

    $prompt = [System.IO.File]::ReadAllText($PromptFile, $utf8).Trim()
    $inp = [ordered]@{ prompt = $prompt; resolution = $Resolution; duration = $Duration; generate_audio = $GenerateAudio }
    if ($FirstFrame) {
        # che do anh khung dau: khong di cung anh/tieng tham chieu
        if ($Images.Count -or $Audios.Count) { throw 'Anh khung dau khong di cung anh/tieng tham chieu.' }
        $inp.first_frame_url = Send-File $FirstFrame
        if ($LastFrame) { $inp.last_frame_url = Send-File $LastFrame }
        $inp.aspect_ratio = 'adaptive'
    }
    else {
        $inp.aspect_ratio = $Aspect
        if ($Images.Count) { $inp.reference_image_urls = @($Images | ForEach-Object { Send-File $_ }) }
        if ($Audios.Count) { $inp.reference_audio_urls = @($Audios | ForEach-Object { Send-File $_ }) }
        if ($Images.Count -or $Audios.Count) { $inp.omni_reference_task_type = 'reference' }
    }
    $body = [ordered]@{ model = $Model; input = $inp }
    $reqFile = Join-Path $OutDir "$Label.request.json"
    [System.IO.File]::WriteAllText($reqFile, ($body | ConvertTo-Json -Depth 6), $utf8)
    $respFile = Join-Path $OutDir "$Label.submit.json"
    curl.exe -s -X POST 'https://api.kie.ai/api/v1/jobs/createTask' -H $auth -H 'Content-Type: application/json' --data-binary "@$reqFile" -o $respFile
    $r = Read-JsonFile $respFile
    if ($r.code -ne 200 -or -not $r.data.taskId) { Write-Host "KIE TU CHOI: code=$($r.code) msg=$($r.msg)"; Add-Ledger ([ordered]@{ event = 'rejected'; label = $Label; model = $Model; duration = $Duration; code = $r.code; msg = $r.msg; time = (Get-Date -Format s) }); exit 2 }
    $taskId = $r.data.taskId
    Add-Ledger ([ordered]@{ event = 'submit'; label = $Label; task_id = $taskId; model = $Model; resolution = $Resolution; duration = $Duration; expected_credits = $expected; balance_before = $before; time = (Get-Date -Format s) })
    Write-Host "Da gui. taskId=$taskId"
}

$infoFile = Join-Path $OutDir "$Label.result.json"
$deadline = (Get-Date).AddSeconds($WaitSeconds)
$state = ''
while ($true) {
    curl.exe -s -H $auth "https://api.kie.ai/api/v1/jobs/recordInfo?taskId=$taskId" -o $infoFile
    $i = Read-JsonFile $infoFile
    if ($i.code -ne 200) { Write-Host "recordInfo loi: code=$($i.code) $($i.msg)"; break }
    if ($i.data.state -ne $state) { $state = $i.data.state; Write-Host ("[{0}] state={1}" -f (Get-Date -Format T), $state) }
    if ($state -eq 'success' -or $state -eq 'fail') { break }
    if ((Get-Date) -ge $deadline) { Write-Host "HET THOI GIAN CHO. Chay lai voi -Resume $taskId"; exit 3 }
    Start-Sleep -Seconds 5
}
$d = $i.data
$after = Get-Credit
$urls = @()
if ($d.state -eq 'success') {
    $res = $d.resultJson | ConvertFrom-Json
    $urls = @($res.resultUrls)
    $n = 0
    foreach ($u in $urls) { $n++; $ext = if ($u -match '\.mov(\?|$)') { 'mov' } else { 'mp4' }; $dst = Join-Path $OutDir ("{0}_{1}.{2}" -f $Label, $n, $ext); curl.exe -s -L $u -o $dst; Write-Host "Da tai: $dst" }
}
Add-Ledger ([ordered]@{ event = 'result'; label = $Label; task_id = $taskId; state = $d.state; credits_consumed = $d.creditsConsumed; cost_time_s = $d.costTime; fail_code = $d.failCode; fail_msg = $d.failMsg; balance_after = $after; files = $urls.Count; time = (Get-Date -Format s) })
Write-Host ("KET QUA: state={0} | credit tieu={1} | so du={2} | failCode={3} | failMsg={4}" -f $d.state, $d.creditsConsumed, $after, $d.failCode, $d.failMsg)
