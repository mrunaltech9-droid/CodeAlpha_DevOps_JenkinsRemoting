if (Test-Path ".env") {
  Write-Host "[INFO] .env already exists. Skipping creation."
  exit 0
}

$adminPw = -join ((48..57) + (65..90) + (97..122) | Get-Random -Count 24 | ForEach-Object { [char]$_ })
$content = (Get-Content ".env.example" -Raw) -replace "CHANGE_ME_STRONG_ADMIN_PASSWORD", $adminPw
Set-Content -Path ".env" -Value $content -NoNewline
Write-Host "[OK] Generated .env with a randomized JENKINS_ADMIN_PASSWORD."
Write-Host "[NEXT] Start controller first, retrieve JNLP agent secrets from Manage Jenkins -> Nodes, and update .env."
