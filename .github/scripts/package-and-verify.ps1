<#
  Packages Apolune.exe with exactly the DLLs it needs, and fails if any are missing.

  Walks the import tables (dumpbin /dependents) from Apolune.exe down through every
  bundled DLL. Each dependency must resolve to one of:
    - a DLL already in the package or copied from -DllSource (DLLs\32-bit or DLLs\64-bit),
    - a Windows system DLL or API set,
    - a name in -ExpectedOnSystem (reported as a warning: players must install it).
  Every bundled DLL must also match the executable's architecture.
#>
param(
  [Parameter(Mandatory)] [string] $BuildDir,
  [Parameter(Mandatory)] [ValidateSet('Win32','x64')] [string] $Platform,
  [Parameter(Mandatory)] [string] $DllSource,
  [Parameter(Mandatory)] [string] $Package,
  [string] $ExpectedOnSystem = ''   # comma-separated DLL names
)
$ErrorActionPreference = 'Stop'
$ExpectedOnSystem = @($ExpectedOnSystem -split ',' | ForEach-Object { $_.Trim() } | Where-Object { $_ })

$vswhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"
$dumpbin = & $vswhere -latest -products * -find 'VC\Tools\MSVC\**\bin\Hostx64\x64\dumpbin.exe' | Select-Object -First 1
if (-not $dumpbin) { throw 'dumpbin.exe not found' }

$wantMachine = if ($Platform -eq 'x64') { 'x64' } else { 'x86' }
$systemDir   = if ($Platform -eq 'x64') { "$env:WINDIR\System32" } else { "$env:WINDIR\SysWOW64" }
# The VC++ runtime is installed on the runner but not on every player's PC.
$vcRuntime   = '^(vcruntime|msvcp|concrt|vcomp|vccorlib|ucrtbase)\d*(_\d+)?d?\.dll$'

function Get-Machine([string] $path) {
  $out = & $dumpbin /nologo /headers $path | Select-String -Pattern 'machine \((\w+)\)' | Select-Object -First 1
  if ($out) { $out.Matches[0].Groups[1].Value } else { 'unknown' }
}

function Get-Imports([string] $path) {
  $lines = & $dumpbin /nologo /dependents $path
  $normal = @(); $delay = @(); $section = $null
  foreach ($l in $lines) {
    if ($l -match 'has the following dependencies') { $section = 'normal'; continue }
    if ($l -match 'has the following delay load dependencies') { $section = 'delay'; continue }
    if ($l -match '^\s*Summary') { break }
    if ($section -and $l -match '^\s+(\S+\.(dll|DLL|drv|DRV))\s*$') {
      if ($section -eq 'normal') { $normal += $Matches[1] } else { $delay += $Matches[1] }
    }
  }
  [pscustomobject]@{ Normal = $normal; Delay = $delay }
}

New-Item -ItemType Directory -Force $Package | Out-Null
$exe = Join-Path $BuildDir 'Apolune.exe'
if (-not (Test-Path $exe)) { throw "Apolune.exe not found in $BuildDir" }
Copy-Item $exe $Package

$rows = [System.Collections.Generic.List[object]]::new()
$errors = [System.Collections.Generic.List[string]]::new()
$warnings = [System.Collections.Generic.List[string]]::new()

$exeMachine = Get-Machine $exe
if ($exeMachine -ne $wantMachine) { $errors.Add("Apolune.exe is $exeMachine, expected $wantMachine") }

$seen = @{}
$queue = [System.Collections.Generic.Queue[object]]::new()
$queue.Enqueue([pscustomobject]@{ Path = (Join-Path $Package 'Apolune.exe'); Name = 'Apolune.exe' })

while ($queue.Count -gt 0) {
  $item = $queue.Dequeue()
  $imports = Get-Imports $item.Path
  $all = @($imports.Normal | ForEach-Object { @{ Name = $_; Delay = $false } }) +
         @($imports.Delay  | ForEach-Object { @{ Name = $_; Delay = $true } })
  foreach ($dep in $all) {
    $name = $dep.Name; $key = $name.ToLowerInvariant()
    if ($seen.ContainsKey($key)) { continue }
    $seen[$key] = $true

    $where = $null
    $inPackage = Join-Path $Package $name
    $inSource  = Join-Path $DllSource $name
    $inBuild   = Join-Path $BuildDir $name
    if ($key -match '^(api|ext)-ms-') {
      $where = 'Windows API set'
    } elseif ((Test-Path $inBuild) -or (Test-Path $inSource)) {
      $from = if (Test-Path $inBuild) { $inBuild } else { $inSource }
      Copy-Item $from $Package -Force
      $m = Get-Machine $inPackage
      if ($m -ne $wantMachine) { $errors.Add("$name is $m, expected $wantMachine") }
      $where = 'bundled'
      $queue.Enqueue([pscustomobject]@{ Path = $inPackage; Name = $name })
    } elseif ($key -match $vcRuntime) {
      $where = 'VC++ runtime'
      $warnings.Add("$name comes from the Visual C++ Redistributable ($Platform); players need it installed.")
    } elseif (Test-Path (Join-Path $systemDir $name)) {
      $where = 'Windows'
    } elseif ($ExpectedOnSystem -contains $name) {
      $where = 'player must install'
      $warnings.Add("$name is not bundled; players must have it installed.")
    } elseif ($dep.Delay) {
      $where = 'MISSING (delay-loaded)'
      $warnings.Add("$name (delay-loaded by $($item.Name)) was not found; the feature that uses it will fail.")
    } else {
      $where = 'MISSING'
      $errors.Add("$name (needed by $($item.Name)) was not found in the build, $DllSource or Windows.")
    }
    $rows.Add([pscustomobject]@{ DLL = $name; 'Needed by' = $item.Name; Source = $where })
  }
}

$rows | Sort-Object Source, DLL | Format-Table -AutoSize | Out-String -Width 200 | Write-Host

if ($env:GITHUB_STEP_SUMMARY) {
  $md = @("### Dependency check: $Platform", '', "Apolune.exe is **$exeMachine**. $(@($rows | Where-Object Source -eq 'bundled').Count) DLLs bundled.", '')
  $md += '| DLL | Needed by | Source |'; $md += '|---|---|---|'
  $md += $rows | Sort-Object Source, DLL | ForEach-Object { "| $($_.DLL) | $($_.'Needed by') | $($_.Source) |" }
  if ($warnings.Count) { $md += ''; $md += $warnings | ForEach-Object { "- :warning: $_" } }
  if ($errors.Count)   { $md += ''; $md += $errors   | ForEach-Object { "- :x: $_" } }
  $md += ''
  $md -join "`n" | Out-File -Append -Encoding utf8 $env:GITHUB_STEP_SUMMARY
}

foreach ($w in $warnings) { Write-Host "::warning title=$Platform dependency::$w" }
foreach ($e in $errors)   { Write-Host "::error title=$Platform dependency::$e" }
if ($errors.Count) { exit 1 }
Write-Host "Dependency check passed: $Platform"
