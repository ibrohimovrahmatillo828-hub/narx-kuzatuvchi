# Narxlarni oladi va narxlar.xlsx ni GitHub'ga yuklaydi. Windows Task Scheduler uni har soatda ishga tushiradi
Set-Location $PSScriptRoot
$log = "yangilash.log"
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') ===" | Out-File $log -Append -Encoding utf8

git pull --rebase --quiet 2>&1 | Out-File $log -Append -Encoding utf8
python scraper.py 2>&1 | Out-File $log -Append -Encoding utf8
if ($LASTEXITCODE -ne 0) { exit 1 }

git add narxlar.xlsx
git commit --quiet -m "Narxlar yangilandi" 2>&1 | Out-File $log -Append -Encoding utf8
git push --quiet 2>&1 | Out-File $log -Append -Encoding utf8
