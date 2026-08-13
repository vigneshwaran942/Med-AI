try {
  $res = Invoke-WebRequest http://127.0.0.1:8000/admin/model-status -UseBasicParsing -TimeoutSec 5
  $json = $res.Content | ConvertFrom-Json
  Write-Output "Model status:"
  $json | Format-List
} catch {
  Write-Output "Failed to query /admin/model-status: $($_.Exception.Message)"
  Write-Output "Make sure the server is running and reachable on http://127.0.0.1:8000"
}
