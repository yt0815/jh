#requires -version 5.1
$ErrorActionPreference = 'Stop'

function Test-Admin {
  $id = [Security.Principal.WindowsIdentity]::GetCurrent()
  $p = New-Object Security.Principal.WindowsPrincipal($id)
  return $p.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

if (-not (Test-Admin)) {
  Write-Host 'Relaunching with admin privileges...'
  $arg = "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`""
  Start-Process -FilePath 'powershell.exe' -Verb RunAs -ArgumentList $arg
  exit
}

$log = Join-Path $env:TEMP ("vmware_fix_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.log')
Start-Transcript -Path $log -Force | Out-Null
Write-Host "Log: $log"

try {
  Write-Host 'Step 1/5: Stop and remove VMware services...'
  $svcNames = @('VMAuthdService','VMnetDHCP','VMware NAT Service','VMUSBArbService','VmwareAutostartService')
  foreach ($name in $svcNames) {
    $svc = Get-Service -Name $name -ErrorAction SilentlyContinue
    if ($svc) {
      if ($svc.Status -ne 'Stopped') {
        Stop-Service -Name $name -Force -ErrorAction SilentlyContinue
      }
      sc.exe delete "$name" | Out-Null
      Write-Host "  removed service: $name"
    }
  }

  Write-Host 'Step 2/5: Remove broken VMware MSI registration...'
  $productRoot = 'HKLM:\SOFTWARE\Classes\Installer\Products'
  $featureRoot = 'HKLM:\SOFTWARE\Classes\Installer\Features'
  $userDataRoot = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Installer\UserData\S-1-5-18\Products'

  $vmKeys = @()
  if (Test-Path $productRoot) {
    $vmKeys = Get-ChildItem $productRoot | Where-Object {
      try { (Get-ItemProperty $_.PSPath -ErrorAction Stop).ProductName -eq 'VMware Workstation' } catch { $false }
    }
  }

  foreach ($k in $vmKeys) {
    $name = $k.PSChildName
    foreach ($path in @(
      "$productRoot\\$name",
      "$featureRoot\\$name",
      "$userDataRoot\\$name"
    )) {
      if (Test-Path $path) {
        Remove-Item -Path $path -Recurse -Force -ErrorAction SilentlyContinue
        Write-Host "  removed key: $path"
      }
    }
  }

  Write-Host 'Step 3/5: Remove stale uninstall entries...'
  $uninstallRoots = @(
    'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall',
    'HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall'
  )
  foreach ($root in $uninstallRoots) {
    if (Test-Path $root) {
      Get-ChildItem $root | ForEach-Object {
        try {
          $p = Get-ItemProperty $_.PSPath -ErrorAction Stop
          if ($p.DisplayName -like 'VMware Workstation*') {
            Remove-Item $_.PSPath -Recurse -Force -ErrorAction SilentlyContinue
            Write-Host "  removed uninstall key: $($_.PSChildName)"
          }
        } catch {}
      }
    }
  }

  Write-Host 'Step 4/5: Remove leftover VMware Workstation files...'
  $paths = @(
    'C:\Program Files (x86)\VMware\VMware Workstation',
    'C:\ProgramData\VMware'
  )
  foreach ($p in $paths) {
    if (Test-Path $p) {
      Remove-Item $p -Recurse -Force -ErrorAction SilentlyContinue
      Write-Host "  removed: $p"
    }
  }

  Write-Host 'Step 5/5: Launch VMware 17.6.1 installer...'
  $installer = 'D:\VMware-workstation-17.6.1-24319023.exe'
  if (-not (Test-Path $installer)) {
    $installer = Get-ChildItem -Path 'C:\Users' -Filter 'VMware-workstation-17.6.1-24319023.exe' -Recurse -ErrorAction SilentlyContinue |
      Sort-Object LastWriteTime -Descending |
      Select-Object -First 1 -ExpandProperty FullName
  }

  if (-not $installer) {
    throw 'Installer not found. Please put VMware-workstation-17.6.1-24319023.exe on D:\ and run again.'
  }

  Write-Host "  installer: $installer"
  $proc = Start-Process -FilePath $installer -PassThru -Wait
  Write-Host "Installer exit code: $($proc.ExitCode)"

  if ($proc.ExitCode -eq 0) {
    Write-Host 'Done. VMware installer completed successfully.'
  } else {
    Write-Host 'Installer returned non-zero code. Check the log and share it for next-step diagnosis.'
  }
}
catch {
  Write-Host "ERROR: $($_.Exception.Message)"
  throw
}
finally {
  Stop-Transcript | Out-Null
  Write-Host "Full log saved to: $log"
}
