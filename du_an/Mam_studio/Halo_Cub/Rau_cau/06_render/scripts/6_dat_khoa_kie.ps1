# 6_dat_khoa_kie.ps1  (#6_render)
# Hoi khoa KIE ngay trong Terminal (ky tu bi an khi go/dan), luu vao bien moi truong
# nguoi dung KIE_API_KEY. Khoa KHONG duoc in ra man hinh va KHONG ghi vao file nao.
# Chay:  powershell -NoProfile -ExecutionPolicy Bypass -File "<duong dan>\6_dat_khoa_kie.ps1"

$sec = Read-Host -AsSecureString "Dan khoa KIE roi nhan Enter (ky tu se bi an)"
$bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec)
try { $key = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr) }
finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr) }

$key = "$key".Trim()
if (-not $key) {
    Write-Host "Chua nhap gi. Khong thay doi gi."
    return
}

[Environment]::SetEnvironmentVariable('KIE_API_KEY', $key, 'User')
Write-Host ("Da luu KIE_API_KEY vao bien moi truong nguoi dung (" + $key.Length + " ky tu).")
Write-Host "Dang thu khoa voi KIE..."

try {
    $r = Invoke-RestMethod -Uri 'https://api.kie.ai/api/v1/chat/credit' -Headers @{ Authorization = "Bearer $key" } -TimeoutSec 30
    Write-Host ("KIE tra loi: code=" + $r.code + " | msg=" + $r.msg + " | so du credit=" + $r.data)
}
catch {
    Write-Host ("Khong goi duoc KIE: " + $_.Exception.Message)
}

$key = $null
Write-Host "Xong. Quay lai chat va bao: da dat khoa."
