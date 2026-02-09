<#
secure_folder.ps1
Usage: Run in PowerShell as Administrator or a user with permissions.
Example: .\secure_folder.ps1 -TargetPath 'C:\Users\hp\Desktop\medical'

This script disables inheritance, grants full control to the running user,
removes generic group access, and sets the folder hidden attribute.
Note: This reduces access for other accounts on this machine but is NOT
an absolute defense against an attacker with admin access. Use BitLocker /
full-disk-encryption and vault secrets externally for stronger protection.
#>

param(
    [string]$TargetPath = (Get-Location).ProviderPath
)

Write-Host "Securing and hiding folder: $TargetPath"

if (-not (Test-Path $TargetPath)) {
    Write-Error "Path not found: $TargetPath"
    exit 1
}

# Ensure we run icacls available
Write-Host "Disabling inheritance and resetting ACLs (icacls)..."

# Disable inheritance and remove inherited rules
icacls `"$TargetPath`" /inheritance:r | Out-Null

# Get current user (DOMAIN\User or MachineName\User)
$currentUser = ([System.Security.Principal.WindowsIdentity]::GetCurrent()).Name
Write-Host "Current user: $currentUser"

# Grant full control to current user, replacing existing explicit permissions
icacls `"$TargetPath`" /grant:r "$currentUser:(OI)(CI)F" /T | Out-Null

# Remove common broad groups
icacls `"$TargetPath`" /remove "Everyone" "Users" "Authenticated Users" /T 2>$null | Out-Null

Write-Host "Setting hidden attribute (attrib +h)..."
attrib +h `"$TargetPath`" /S /D

Write-Host "Done. Folder hidden and ACLs tightened." -ForegroundColor Green
Write-Host "Caveat: A local administrator can reverse these changes. Use encryption and avoid committing secrets to source control." -ForegroundColor Yellow
