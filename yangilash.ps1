# Narxlarni oladi va narxlar.xlsx ni GitHub'ga yuklaydi. Windows Task Scheduler uni har 30 daqiqada ishga tushiradi
Set-Location $PSScriptRoot
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') ===" | Out-File yangilash.log -Append -Encoding utf8

git pull --rebase --quiet *>> yangilash.log
python scraper.py *>> yangilash.log
if ($LASTEXITCODE -ne 0) { exit 1 }

git add narxlar.xlsx
git commit --quiet -m "Narxlar yangilandi" *>> yangilash.log
git push --quiet *>> yangilash.log
