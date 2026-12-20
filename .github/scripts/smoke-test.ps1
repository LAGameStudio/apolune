<#
  Launches the packaged Apolune.exe windowed on the runner and fails if it crashes,
  exits early, or shows an error dialog within -Seconds.

  The runner has no GPU and no sound card, so the test copy gets:
    - Mesa llvmpipe (software OpenGL) as opengl32.dll beside the exe,
    - OpenAL Soft with its null output device (and, for Win32, OpenAL Soft as OpenAL32.dll).
  These are test-only and never go into the shipped package.
#>
param(
  [Parameter(Mandatory)] [string] $Package,
  [Parameter(Mandatory)] [ValidateSet('Win32','x64')] [string] $Platform,
  [Parameter(Mandatory)] [string] $GameDir,
  [Parameter(Mandatory)] [string] $MesaDir,
  [Parameter(Mandatory)] [string] $OpenALDir,
  [int] $Seconds = 60,
  [string] $Screenshot = 'smoke.png'
)
$ErrorActionPreference = 'Stop'

$arch = if ($Platform -eq 'x64') { 'x64' } else { 'x86' }
$test = Join-Path $env:RUNNER_TEMP "smoke-$Platform"
Remove-Item -Recurse -Force $test -ErrorAction SilentlyContinue
New-Item -ItemType Directory $test | Out-Null
Copy-Item "$Package\*" $test
Copy-Item "$MesaDir\$arch\opengl32.dll", "$MesaDir\$arch\libgallium_wgl.dll" $test
if (Test-Path "$MesaDir\$arch\libglapi.dll") { Copy-Item "$MesaDir\$arch\libglapi.dll" $test }
if ($Platform -eq 'Win32') {
  Copy-Item "$OpenALDir\bin\Win32\soft_oal.dll" (Join-Path $test 'OpenAL32.dll')
}

$env:GALLIUM_DRIVER = 'llvmpipe'
$env:ALSOFT_DRIVERS = 'null'

# Crash straight to an exit code instead of a Windows Error Reporting dialog.
$wer = 'HKCU:\Software\Microsoft\Windows\Windows Error Reporting'
New-Item -Force $wer | Out-Null
Set-ItemProperty $wer DontShowUI 1

Add-Type -ReferencedAssemblies System.Drawing, System.Windows.Forms @'
using System;
using System.Collections.Generic;
using System.Runtime.InteropServices;
using System.Text;
public static class Win {
  delegate bool EnumProc(IntPtr h, IntPtr p);
  [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc f, IntPtr p);
  [DllImport("user32.dll")] static extern bool EnumChildWindows(IntPtr h, EnumProc f, IntPtr p);
  [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll", CharSet=CharSet.Auto)] static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll", CharSet=CharSet.Auto)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  static string Cls(IntPtr h) { var s = new StringBuilder(256); GetClassName(h, s, 256); return s.ToString(); }
  static string Txt(IntPtr h) { var s = new StringBuilder(4096); GetWindowText(h, s, 4096); return s.ToString(); }
  // Visible top-level windows of a process: "class|title|child text".
  public static List<string> Windows(uint pid) {
    var r = new List<string>();
    EnumWindows((h, p) => {
      uint w; GetWindowThreadProcessId(h, out w);
      if (w == pid && IsWindowVisible(h)) {
        var body = new StringBuilder();
        EnumChildWindows(h, (c, q) => { var t = Txt(c); if (t.Length > 0) body.Append(t).Append(' '); return true; }, IntPtr.Zero);
        r.Add(Cls(h) + "|" + Txt(h) + "|" + body.ToString().Trim());
      }
      return true;
    }, IntPtr.Zero);
    return r;
  }
  public static void Screenshot(string path) {
    var b = System.Windows.Forms.Screen.PrimaryScreen.Bounds;
    using (var bmp = new System.Drawing.Bitmap(b.Width, b.Height))
    using (var g = System.Drawing.Graphics.FromImage(bmp)) {
      g.CopyFromScreen(b.Location, System.Drawing.Point.Empty, b.Size);
      bmp.Save(path, System.Drawing.Imaging.ImageFormat.Png);
    }
  }
}
'@

$exe = Join-Path $test 'Apolune.exe'
Write-Host "Launching $exe -nosteam -window (working directory $GameDir) for $Seconds s"
$p = Start-Process -FilePath $exe -ArgumentList '-nosteam', '-window' -WorkingDirectory $GameDir -PassThru

$failure = $null
$sawWindow = $false
for ($t = 0; $t -lt $Seconds; $t++) {
  Start-Sleep -Seconds 1
  if ($p.HasExited) {
    $code = $p.ExitCode
    $failure = 'Apolune.exe exited after {0} s with code {1} (0x{2:X8})' -f $t, $code, ($code -band 0xFFFFFFFFL)
    break
  }
  $wins = [Win]::Windows([uint32]$p.Id)
  if ($wins.Count) { $sawWindow = $true }
  $dialog = $wins | Where-Object { $_ -like '#32770|*' } | Select-Object -First 1
  if ($dialog) {
    $parts = $dialog -split '\|', 3
    $failure = "Apolune.exe showed a dialog after $t s: [$($parts[1])] $($parts[2])"
    break
  }
}

try { [Win]::Screenshot((Join-Path (Get-Location) $Screenshot)) } catch { Write-Host "Screenshot failed: $_" }

if (-not $p.HasExited) {
  try {
    $mods = (Get-Process -Id $p.Id).Modules.ModuleName
    $gl = if ($mods -contains 'libgallium_wgl.dll') { 'Mesa llvmpipe' } else { 'not Mesa (check opengl32.dll)' }
    Write-Host "OpenGL driver in use: $gl"
  } catch {}
  Stop-Process -Id $p.Id -Force
}
if (-not $failure -and -not $sawWindow) { $failure = "Apolune.exe ran $Seconds s but never opened a window" }

if ($env:GITHUB_STEP_SUMMARY) {
  $line = if ($failure) { ":x: $failure" } else { ":white_check_mark: Ran $Seconds s windowed on software OpenGL with no crash or error dialog." }
  "### Smoke test: $Platform`n`n$line`n" | Out-File -Append -Encoding utf8 $env:GITHUB_STEP_SUMMARY
}
if ($failure) { Write-Host "::error title=$Platform smoke test::$failure"; exit 1 }
Write-Host "Smoke test passed: $Platform"
