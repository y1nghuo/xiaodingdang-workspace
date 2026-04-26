$ErrorActionPreference = "Stop"
$openclawDir = "C:\Users\Administrator\.openclaw"
$configPath = "$openclawDir\openclaw.json"
$backupPath = "$openclawDir\openclaw.json.bak"

$KNOWN_GOOD_BYTES = 40178
$KNOWN_GOOD_HASH = "4be1e46310b545efa32d662b9d5e0dc8df8f6160e67d985238c399a7faaa7a9c"

function Get-FileHashRaw($path) {
    $bytes = [System.IO.File]::ReadAllBytes($path)
    $sha256 = [System.Security.Cryptography.SHA256]::Create()
    $hash = $sha256.ComputeHash($bytes)
    return [BitConverter]::ToString($hash).Replace("-", "").ToLower()
}

function Get-ConfigBytes($path) {
    $f = Get-Item $path -ErrorAction SilentlyContinue
    return [int]($f.Length)
}

Write-Host "[config-health] Checking openclaw.json..."
$currentBytes = Get-ConfigBytes $configPath
$currentHash = Get-FileHashRaw $configPath

Write-Host "[config-health] Current: $currentBytes bytes, hash: $currentHash"
Write-Host "[config-health] Known good: $KNOWN_GOOD_BYTES bytes, hash: $KNOWN_GOOD_HASH"

if ($currentBytes -eq $KNOWN_GOOD_BYTES -and $currentHash -eq $KNOWN_GOOD_HASH) {
    Write-Host "[config-health] Config is healthy, no action needed."
    exit 0
}

Write-Host "[config-health] CONFIG MISMATCH! Attempting auto-recovery..."

$backupBytes = Get-ConfigBytes $backupPath
$backupHash = Get-FileHashRaw $backupPath
Write-Host "[config-health] Backup: $backupBytes bytes, hash: $backupHash"

if ($backupBytes -ne $KNOWN_GOOD_BYTES -or $backupHash -ne $KNOWN_GOOD_HASH) {
    Write-Host "[config-health] Backup is also corrupted. Cannot auto-recover."
    exit 1
}

Write-Host "[config-health] Restoring from backup..."
Copy-Item $backupPath $configPath -Force

$restoredBytes = Get-ConfigBytes $configPath
$restoredHash = Get-FileHashRaw $configPath

if ($restoredBytes -eq $KNOWN_GOOD_BYTES -and $restoredHash -eq $KNOWN_GOOD_HASH) {
    Write-Host "[config-health] Restore successful!"
    $sentinel = @{
        action = "restart"
        reason = "config-auto-recovery"
        timestamp = (Get-Date -Format "o")
        previousBytes = $currentBytes
        previousHash = $currentHash
    }
    $sentinel | ConvertTo-Json | Set-Content "$openclawDir\restart-sentinel.json" -Encoding UTF8
    Write-Host "[config-health] Restart sentinel written."
} else {
    Write-Host "[config-health] Restore FAILED!"
    exit 1
}
