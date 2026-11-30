Write-Host "=== Chave da ElevenLabs ===" -ForegroundColor Cyan
Write-Host "Crie/copie a chave em https://elevenlabs.io/app/settings/api-keys (comeca com sk_)."
Write-Host "Para colar aqui use o BOTAO DIREITO do mouse (o Ctrl+V corrompe a chave nesta janela)." -ForegroundColor Yellow
for ($i = 1; $i -le 3; $i++) {
  $sec = Read-Host "Chave (oculta)" -AsSecureString
  $raw = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec))
  $key = -join ($raw.ToCharArray() | Where-Object { [int]$_ -ge 33 -and [int]$_ -le 126 })
  if ($key.Length -lt 20) { Write-Host "Chave curta demais ($($key.Length) caracteres). Tente de novo." -ForegroundColor Red; continue }
  try {
    Invoke-RestMethod https://api.elevenlabs.io/v1/user -Headers @{ "xi-api-key" = $key } | Out-Null
  } catch { Write-Host "A ElevenLabs recusou a chave ($($_.Exception.Response.StatusCode.value__)). Tente de novo." -ForegroundColor Red; continue }
  [System.Environment]::SetEnvironmentVariable("ELEVENLABS_API_KEY", $key, "User")
  Write-Host "Chave valida e gravada em ELEVENLABS_API_KEY. Pode fechar." -ForegroundColor Green
  Start-Sleep 4; exit 0
}
Write-Host "3 tentativas sem sucesso. Nada foi gravado." -ForegroundColor Red; Start-Sleep 6; exit 1
