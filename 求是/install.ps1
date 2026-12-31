# 求是 安装脚本（PowerShell）
# 用法：
#   .\install.ps1                         # 复制技能到 %USERPROFILE%\.trae-cn\skills\求是，并在同级目录挂接原文库（junction，不占空间）
#   .\install.ps1 -CopyCorpus             # 改为把原文库实际复制到技能同级目录
#   .\install.ps1 -Target "D:\some\skills\求是"
param(
    [string]$Target = (Join-Path $env:USERPROFILE ".trae-cn\skills\求是"),
    [switch]$CopyCorpus
)

$ErrorActionPreference = "Stop"
$src = Split-Path -Parent $MyInvocation.MyCommand.Path
$corpusSrc = Join-Path (Split-Path -Parent $src) "求是原文库"

if (-not (Test-Path (Join-Path $src "SKILL.md"))) { throw "未在 $src 找到 SKILL.md" }
if (Test-Path $Target) {
    Write-Host "[i] 目标已存在，覆盖更新：$Target"
    Remove-Item -LiteralPath $Target -Recurse -Force -ErrorAction SilentlyContinue
    if (Test-Path $Target) {
        Write-Host "[!] 目录删除不干净，改用 Python 清理：$Target"
        python -c "import shutil,sys; shutil.rmtree(sys.argv[1])" "$Target"
    }
}
New-Item -ItemType Directory -Force -Path $Target | Out-Null
# 复制技能本体：逐文件复制（跳过 Python/pytest 缓存），个别文件被锁/被拒时记录跳过而不是中断整体安装
$skip = @("__pycache__", ".pytest_cache")
$failed = New-Object System.Collections.Generic.List[string]
foreach ($it in Get-ChildItem -LiteralPath $src -Force) {
    if ($skip -contains $it.Name) { continue }
    if ($it.PSIsContainer) {
        Get-ChildItem -LiteralPath $it.FullName -Recurse -File -Force | ForEach-Object {
            if ($_.FullName -match '\\(__pycache__|\.pytest_cache)\\') { return }
            $rel = $_.FullName.Substring($src.Length + 1)
            $dst = Join-Path $Target $rel
            $dd = Split-Path -Parent $dst
            if (-not (Test-Path -LiteralPath $dd)) { New-Item -ItemType Directory -Force -Path $dd | Out-Null }
            try { Copy-Item -LiteralPath $_.FullName -Destination $dst -Force -ErrorAction Stop }
            catch { $failed.Add($rel) }
        }
    } else {
        try { Copy-Item -LiteralPath $it.FullName -Destination (Join-Path $Target $it.Name) -Force -ErrorAction Stop }
        catch { $failed.Add($it.Name) }
    }
}
if ($failed.Count -gt 0) {
    Write-Host "[!] 有 $($failed.Count) 个文件复制失败（已跳过，不影响其余安装）："
    $failed | Select-Object -First 10 | ForEach-Object { Write-Host "    - $_" }
}
Write-Host "[OK] 已安装技能 → $Target（$( (Get-ChildItem -Recurse -File $Target).Count ) 个文件）"

# 原文库：技能按「同级目录的 求是原文库」自动定位（scripts/corpus.py）
$corpusDst = Join-Path (Split-Path -Parent $Target) "求是原文库"
if (Test-Path $corpusDst) {
    Write-Host "[i] 原文库已存在，跳过：$corpusDst"
} elseif (-not (Test-Path $corpusSrc)) {
    Write-Host "[!] 未找到原文库 $corpusSrc；请把 求是原文库 放到 $corpusDst，或设置环境变量 QIUSHI_CORPUS。"
} elseif ($CopyCorpus) {
    Copy-Item -Path $corpusSrc -Destination $corpusDst -Recurse -Force
    Write-Host "[OK] 已复制原文库 → $corpusDst"
} else {
    try {
        New-Item -ItemType Junction -Path $corpusDst -Target $corpusSrc | Out-Null
        Write-Host "[OK] 已挂接原文库（junction）→ $corpusDst => $corpusSrc"
    } catch {
        Copy-Item -Path $corpusSrc -Destination $corpusDst -Recurse -Force
        Write-Host "[OK] junction 不可用，已改为复制原文库 → $corpusDst"
    }
}

# 安装后验证原文库可被技能定位
$probe = Join-Path $Target "scripts\corpus.py"
if (Test-Path $probe) {
    python $probe
}
Write-Host "[i] 自检：cd `"$Target`"; python evals\check.py"
