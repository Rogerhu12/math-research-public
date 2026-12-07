# q151 工程分析复现说明

第334批固定原文共41182字节、305行，SHA-256 `a378de306ee57afebd00566e992192bbeb845f08b2c93556007776edafc986dd`。各段行号连续，从原标题起算，段摘要包含原文件中的换行。完整命令、参数、历史失败和原链接均可在固定版本查阅。[整份原文](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)

第1至227批的完整命令、环境、输入身份与恢复记录共99,539字节，SHA-256 为 `2c646247e18913ff5fa0fc6424ef657a732927e67044f9709c390cc29ed3e3dc`。原提交为 `2263f74c1bd13ad645905155b733be204de394b2`。复现单次运行时用该运行的 `run.json` 中的 `source_sha` 和登记参数。[原位置浏览全部命令](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md) · [完整逐字归档](notes/REPRODUCE_through_227_4f20805d.md)

[原文第1–4行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L1-L4) · SHA-256 `8a969a4463a928aa4554777e27c6527d8d25d6f90e56a910d251a975d45c1263`

## 检出和恢复

```sh
git clone --filter=blob:none --sparse https://github.com/Rogerhu12/math-research-public.git
cd math-research-public
git sparse-checkout set topics/visible-flex-held-10pct/scripts topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
git checkout --detach 2263f74c1bd13ad645905155b733be204de394b2
cd topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export Q151_CACHE=/tmp/q151-inputs Q151_OUT=/tmp/q151-mechanics-output
mkdir -p "$Q151_CACHE" "$Q151_OUT"
```

原手持和定幅计算使用mm、N和MPa，报告将能量和扭矩分别换算为J与N·m。对照已发布的小结果时，直接使用该批接收器和来源清单。需要恢复源输入或早期已归档诊断时，在工程目录执行相应命令。

```sh
python scripts/recover_inputs.py --cache "$Q151_CACHE" --archived-basis
python scripts/q151_geometry_audit.py --cache "$Q151_CACHE" --out "$Q151_OUT/geometry_audit.json"
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
```

原研究工件、数值依赖和凭证环境见完整复现说明的第1、2节。每个归档记录绑定原Git提交和相对路径，恢复时核对字节数与哈希。第227批以后新作业所需的脚本和参数，以其自己的 `source_sha` 为准。[数值环境与源输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L5) · [工程来源清单](SOURCE_MANIFEST.json)

[原文第5–29行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L5-L29) · SHA-256 `9e12179a9c3b25c7f40d99a7917826c1f7646bbde988aebabb7eb3c690182a33`

## 当前数值作业入口

第334批的125°作业从0.6 mm固定自由120°末态继续。所有待回读源与数值窗口的工况、稳定作业和保存游标见[接续入口表](RUN_LOG.md#在运行的源与窗口)。

工程的 [extension_jobs_4f20805d.json](parameters/extension_jobs_4f20805d.json) 列出当前批次的作业。该文件随提交进入 main 时会自动启动；手工启动同一入口可在仓库中执行：

```sh
gh workflow run mechanics-q151-extension-4f20805d.yml --repo Rogerhu12/math-research-public --ref main -f request=extension_jobs_4f20805d.json
```

复现某一历史工况时，从该工况原 `run.json` 的 `source_sha` 检出版本，并核对 `request_sha256`。工作流从该提交的清单按 `job.name` 选取 `script` 与 `args`，将 `{cache}`、`{grid}`、`{out}` 换成缓存、数值网格和输出目录，将 `{task}` 换成工程目录，然后以该目录为工作目录运行对应 Python 脚本。原工件的字节数、整档 SHA-256 及成员 SHA-256 由各任务的登记参数提供。[实际加载和调用程序](https://github.com/Rogerhu12/math-research-public/blob/94f21d1e7a32a889bafa116d08eef21a8116018b/.github/workflows/mechanics-q151-extension-4f20805d.yml)

[原文第30–39行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L30-L39) · SHA-256 `a2656c2cbf2fb1780bd93143416c8c89442e14b7303e212671d7abb3644535ef`

## 按物理问题复现

| 范围 | 命令与数据 |
|---|---|
| 规定相位路径、独立表面应变与能量 | [两套积分及方位步进](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L38) · [独立面峰](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L53) |
| 逐工况手持、释放与稳定性 | [完整手持循环与独立读回](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L573) · [第225批真实手持](notes/reproduction_batch225_4f20805d.md) · [第227批手持与松手](notes/reproduction_batch227_4f20805d.md) |
| 定幅、方位往返与近满瓣折点 | [定幅和折叠命令](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L591) · [两源与材料方向](notes/reproduction_batch226_4f20805d.md) |
| 最新各批的输入及实测范围 | [第225批](notes/reproduction_batch225_4f20805d.md) · [第226批](notes/reproduction_batch226_4f20805d.md) · [第227批](notes/reproduction_batch227_4f20805d.md) · [运行记录](RUN_LOG.md) |

[原文第40–48行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L40-L48) · SHA-256 `2c5545268736a1dea7a3d87781413e14bfb79b9c4f3e234a1936e9b80131f288`

## 既有报告与专题引用的命令

[原文第49–50行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L49-L50) · SHA-256 `1dca28823f85c93315f7fd1c802560a17c58066a2b758d6d8d93843fc5230091`

### 6.1 自然 A 的初始释放与实际候选加密

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L161)

[原文第51–54行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L51-L54) · SHA-256 `3b3e4f472f2f4723044bd11735f0e6cf02f450cadb61eeb9d63b85b2fbe66b46`

### 6.2 自由自然 B 的候选与加密

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L180)

[原文第55–58行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L55-L58) · SHA-256 `87e13d480bd53a15fe83d01f3cfcc04e30264ba5550acbac832597ed61e7a24f`

### 10.5 跨运行器的实际积分坐标与续段身份

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L510)

[原文第59–62行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L59-L62) · SHA-256 `cf976f7f1dd78f686fca75f06b505fcc6e89b68f86c5fc53e436e92b60e859fe`

## 11. 自由瓣幅与腰部滑动接触补算

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L546)

[原文第63–66行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L63-L66) · SHA-256 `1f118f2c489bc85e97e15d5b491d158ff4caa2513dc8b7bf60be33dfd4fc95e2`

### 11.5 相位试函数采样与加载步长分开

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L629)

[原文第67–70行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L67-L70) · SHA-256 `c49404356615bc9868d607c80b58c67293a884ff8040708dd70430cf0cfb6488`

### 11.53 第四十计算批：实际L4、相位轴与原厚度后继（4f20805d）

[原命令、源场与复核](notes/REPRODUCE_batches40_to42_history_4f20805d.md)

[原文第71–74行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L71-L74) · SHA-256 `c6d791d65843acfb11187f41702f4758e12076d1fba724561316fc759fea8682`

### 11.69 第五十六计算批的手力、真实折点与固定相位几何（4f20805d）

[原命令与计算参数](notes/REPRODUCE_batches56_to58_history_4f20805d.md)

[原文第75–78行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L75-L78) · SHA-256 `62bf448efade8f2e802ab6aac251ec45e687c7e9e4ae6263eb61e8a19cbec521`

## 稳定单项作业与数值验收

上方检出示例对应第227批。复现第228批及以后时，将示例里的 `git checkout --detach` 提交替换为该运行的 `source_sha`。例如，第289批六项原作业使用 `58d2506355eabdf61d6a492262601e5396ac098e`。进入工程目录后执行上方两条恢复命令。单项作业由 `parameters/*_job.json` 给出，计划中的工件名称、整档字节与SHA、成员SHA和物理前驱决定复现的原场。以下命令从工程根目录执行。

要在相同数值环境中单独执行其中一项，将下面的 `job_path` 换为所选稳定文件。每项使用独立输出目录，原数组从登记的工件按整档及成员签名恢复。

```sh
job_path=parameters/read_a30_K81_upper_flank_from_the_completed_thin_wall_continuation_4f20805d_job.json
python - "$job_path" <<'PY'
import json
import os
from pathlib import Path
import subprocess
import sys

job = json.loads(Path(sys.argv[1]).read_text())
task = Path.cwd()
run_dir = Path(os.environ["Q151_OUT"]).resolve() / job["name"]
out, grid = run_dir / "output", run_dir / "grid"
out.mkdir(parents=True, exist_ok=True)
grid.mkdir(parents=True, exist_ok=True)
paths = dict(task=str(task), cache=str(Path(os.environ["Q151_CACHE"]).resolve()),
             out=str(out), grid=str(grid))
args = [value.format(**paths) for value in job["args"]]
subprocess.run([sys.executable, str(task / "scripts" / job["script"]), *args], check=True)
PY
```

驻定、积分、位移空间和控制步长各用同工况、同控制的实际比较。查阅固定幅的三项能量和三面峰、受持的两指开力和上/下/合矩时，应同时读取其空间、角步、源及实测范围。原2%相对比较和近零量的绝对差记录在[逐量验收表](notes/global_4f20805d/GAPS.md)；完整峰值、原采样窗口和来源见[测量表](notes/held_and_free_shell_measurement_tables_4f20805d.md)。

[原文第79–108行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L79-L108) · SHA-256 `3e70baf3662166cd1b17d7641643584e36a56d4252c41180bc6776706a09aab3`

## 从已保存的原件生成正式小表

当前16案载荷库存的生成命令及输入哈希见[第334批](#第334批603控制与同母125)。各历史小表保留在本节固定原文中。

[原文第109–131行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L109-L131) · SHA-256 `a49349d2285477bb6668873a3536972372ec49baebdccb4d46919b88ed6126f2`

## 第228–285批的历史命令

[原文第132–144行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L132-L144) · SHA-256 `f42c0cc502386b922a2be60a40e432b3b79512ccd9ae5a3c13e0f0ecfcab4ef0`

## 第286–315批的稳定命令与来源

[原文第145–167行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L145-L167) · SHA-256 `1323a417f482a8a639715f2ca77e0df110fe771f82f105c756a7165ee35ec459`

### 最新受理的载荷表和同厚净垒

下列命令复放当时的599控制表和60°同厚净垒。最新603控制表由本文件末尾第334批接收器生成。

```sh
node scripts/receive_sixteen_grip_load_bounds_with_actual_599_controls_4f20805d.mjs .
node scripts/receive_a60_M11_released_signed_barrier_and_separated_checks_4f20805d.mjs .
```

[原文第168–176行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L168-L176) · SHA-256 `94e33ded091104b5212229a62ca78f04f670f9087cb485242aa2bce3b71ba7d7`

第316–340批下列各段保存在固定提交 `ba6cfb449977253cf64cb1c717752d39044234fc`；[完整原文](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md) 共50917字节，SHA-256 `8ba66cb129fa15fd917c69662e4e23843961e2d652e9c34aea737fca6d9ff968`。各原标题保留，链接给出原行号和段摘要。当前接续见第341批以后的记录。

### 第316批

[原文第164–167行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L164-L167) · 307字节 · SHA-256 `57bc87aa478d1e23a97ea36a9b1008484832163ad57c6cdb67db4cae63744dad`

### 第317批原件与单井对照

[原文第168–171行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L168-L171) · 328字节 · SHA-256 `445b6bda61a7a08c22c9e717f15cbc926a1dfea5c4bcd8d73cf7a346add92ddd`

### 第318批当前2447场

[原文第172–175行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L172-L175) · 320字节 · SHA-256 `3cb747fcacaa7d89ab884fa7d9cb4f5ea9cffdd1a747ec284917b207b38c2ea5`

### 第319批原任务修复

[原文第176–181行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L176-L181) · 959字节 · SHA-256 `798806c9c28bc41746d0a74d95374e66a03d3158a1cede428ec5f4eab90ec867`

### 第320批

[原文第182–185行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L182-L185) · 307字节 · SHA-256 `db38ee7a7e8c9fd220679cea3576733d8f73e10dba645f8f7aee86cc37551dbb`

### 第321批原模型身份修复

[原文第186–189行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L186-L189) · 328字节 · SHA-256 `f14fb948dd1dc761224f166740b5f4bffca95fa0b0f2637b316d11db6bf0704c`

### 第322批原270°停点

[原文第190–193行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L190-L193) · 321字节 · SHA-256 `008b94e1ebe7a02518cc755136ed541d6ec9e12448e614540a7f4e57d8bd651b`

### 600控制载荷库存

[原文第194–197行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L194-L197) · 319字节 · SHA-256 `395dad2f4a3e9167a28ea18ed8757d65c51ae12c6476dac5c1b8476695cdcca4`

### 第323批两邻角

[原文第198–201行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L198-L201) · 316字节 · SHA-256 `5c3690f9bde11dd9fd16307c0d8f2bf2264dd19036b4687b09cc343cc70f946b`

### 第324批当前2752游标

[原文第202–207行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L202-L207) · 1229字节 · SHA-256 `ca6be66d8f7fadaf2fa6d26b7aeaa14f50cc6e90a27ae159b1ab1507144de4e5`

### 第325批两份原档

[原文第208–211行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L208-L211) · 319字节 · SHA-256 `88ec1cbf6a32a181c6c25fc96277a6bccdc080092a6bb03f83cd4db712736f41`

### 第326批最小续算与原档读取

[原文第212–217行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L212-L217) · 928字节 · SHA-256 `da7723bf13ca3a1a93b55222492d9d08c7031526712278f14c79ef2be93e7f12`

### 0.2 mm固定同步三点确定性小表

[原文第218–223行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L218-L223) · 1225字节 · SHA-256 `71f58b6516ca68bdef96f2ba6c7d2bee215710839a2573ecb9267bdef3bae5d7`

### 第327批

[原文第224–229行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L224-L229) · 827字节 · SHA-256 `1eccfeab72f6f6029df5686cd8a188ca4b4475bcc2816b251d547b0b5f916df9`

### 延续328：五个实际停止档和同650空间的材料校正

[原文第230–238行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L230-L238) · 1116字节 · SHA-256 `428981fa30ff02920839951352665597942be7dc14dc0f91bb48af40f7106ff2`

### 第329批：五个原材料搜索的续算

[原文第239–250行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L239-L250) · 2071字节 · SHA-256 `753e42960b7aa8af3ff394f5dd9d4810b384dc8adf2f9c82de929f15acceb76e`

### 第330批：30°M13同厚双根的接收

[原文第251–254行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L251-L254) · 338字节 · SHA-256 `1265dfc2c67253c48f58ffc59e2f53876a9fa1599c6900b95aa5b7b7105c7021`

### 第331批原规则拉取

[原文第255–260行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L255-L260) · 731字节 · SHA-256 `cd40256f242ac8436686369b61f7073497e628a8a0f7fc3f30a2ee61e5fb8ea6`

### 第332批：30°原鞍支第三截面

[原文第261–266行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L261-L266) · 1300字节 · SHA-256 `a2602c8be1036bafb2d0345207a1c30efc52e41b21a79f46a02ff46fb53f76d4`

### 第333批两项独立入口

[原文第267–272行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L267-L272) · 1423字节 · SHA-256 `2902d148098a150e81c6b987b3615e6c9e4ebc03ba5c48789fa86d57cab3ac81`

### 第334批：603控制与同母125°

[原文第273–281行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L273-L281) · 1968字节 · SHA-256 `0406c88114a43e3ae4e911e4559ea53844ed55ed6e00673b616c59d38cec8e90`

### 第335批：只取三个已完成的源与面网原件

[原文第282–289行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L282-L289) · 1659字节 · SHA-256 `bb44d8949bcdf913549430393186bac638ce5c1712cd206ab134ba52b84ef1b3`

### 第336批：原332同厚M13鞍点小表

[原文第290–297行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L290-L297) · 2075字节 · SHA-256 `c8482ff98403f509cd3bd883b3e01aec46f959f2d23971026b69eb70ca854117`

### 第337批：2447允许方向下的原源与表面小表

[原文第298–303行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L298-L303) · 1834字节 · SHA-256 `ac5513386670161ddd054b53aff82178902acbeb83af895cf4d8d7d6e4931699`

### 第338批：从已签1443块接至完整G5/8192

[原文第304–307行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L304-L307) · 1082字节 · SHA-256 `cef723c6d5fc9551dbfc23691ba9a6bb2c08314764bfd0c38bcc4be382b907bb`

### 第339批：3023场原末点与独立源游标

[原文第308–313行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L308-L313) · 2104字节 · SHA-256 `ec9f08c81a07b10c4bd56384645f1973232797a8e1a6361d181e111c533c1575`

### 第340批：受理终场的两个独立积分及两项面网比较

[原文第314–317行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L314-L317) · 1228字节 · SHA-256 `107960cb808ebd7122287305d0af5909b96b482d013b9d90a38258a0ac112920`

## 341. 读取90° M17续鞍与同厚有符号能垒

执行入口及不可变请求：`scripts/read_a90_M17_resumed_saddle_and_same_thickness_signed_barrier_from_the_155_block_field_4f20805d.py`（12303 B，SHA-256 `9feb03c417ad1fa3699fe859f790f02fc6e859a8ca172ce640e4c83bb7993764`）与 `parameters/read_a90_M17_resumed_saddle_and_same_thickness_signed_barrier_from_the_155_block_field_4f20805d.json`（1470 B，SHA-256 `d19e402bcecca8bd29d53b00f575b07a942b7bd82396c069fae943d07fd63022`）。官方原计算run47751453902、job146405063747，源提交`0d5b100bb756e75ee2ceba7781a59637b6a7fd8f`；归档七字段见参数。读取器校验原入场155/328块身份，报告末场实际完成数；不以入场数充当进展。

```sh
python scripts/read_a90_M17_resumed_saddle_and_same_thickness_signed_barrier_from_the_155_block_field_4f20805d.py --request parameters/read_a90_M17_resumed_saddle_and_same_thickness_signed_barrier_from_the_155_block_field_4f20805d.json --request-sha d19e402bcecca8bd29d53b00f575b07a942b7bd82396c069fae943d07fd63022 --grid-dir /tmp/q151-grid-341 --out /tmp/q151-read-341
```

输出`a90_M17_actual_resumed_saddle_and_same_thickness_signed_barrier.json`。仅当原两端受理时列各源的鞍减井三能和相邻空间差；否则输出真实停止记录与游标。中间数组不提交。

## 342. 读取30° M15共母及已存幅值导数

脚本`read_a30_K81_M15_common_negative_section_and_original_material_cursors_4f20805d.py`为15943 B／SHA-256 `e33ed9410ddc0fc6d9a599ed5b9ee0b71dfe33d977cbf89c6580cdd2e3e5b9b4`，参数为1226 B／`dc34662919fb1e6a8dc144fbcdea7b0970e6366a15fbf80e5cb0f8c836b5c6f4`。原运行47765862921／job146450828055，源提交`08db5b6bd8442938f697085074155318714608de`，官方归档七字段在参数中。

```sh
python scripts/read_a30_K81_M15_common_negative_section_and_original_material_cursors_4f20805d.py --request parameters/read_a30_K81_M15_common_negative_section_and_original_material_cursors_4f20805d.json --request-sha dc34662919fb1e6a8dc144fbcdea7b0970e6366a15fbf80e5cb0f8c836b5c6f4 --grid-dir /tmp/q151-grid-342 --out /tmp/q151-read-342
```

输出`actual_a30_K81_M15_common_negative_section_and_material_sources.json`。读取全部已存源状态、原H0/D/L和幅值导数身份；只有原G3/G5均完整、固定幅截面正定、反力区间全负且导数确属该终场时，才提供`ready_for_two_roles`。未通过则保留实际游标与停止记录，不能以计算步骤success替代这一字段。

## 343. 同厚90° M17第三截面从108块恢复

`fold_a90_M17_saddle_from_the_third_section_after_108_actual_G3_blocks_4f20805d.py`（7476 B，SHA-256 `b0a675d358c436561649badab6d3b7af4a70a31d83e4f83731700c0a59aa2e09`）以341实读参数（1096 B，`a67b31dfb870e41e77e20bfc61abb5f3843e600ab38610c1a1fea066c409e964`）接续。输入原run47751453902／job146405063747的官方档8412313019 B，整档SHA在参数。先核整档和原恢复标记，再按成员原摘要拷贝当前11个状态、索引及其材料块；临时ZIP按已读取成员的偏移逆序释放，原档及哈希保持引用。原共同负截面和井的字节另按先前实读件校验。

```sh
python scripts/fold_a90_M17_saddle_from_the_third_section_after_108_actual_G3_blocks_4f20805d.py --cache /tmp/q151-cache-343 --grid-dir /tmp/q151-grid-343 --out /tmp/q151-out-343 --request parameters/fold_a90_M17_saddle_from_the_third_section_after_108_actual_G3_blocks_4f20805d.json --request-sha a67b31dfb870e41e77e20bfc61abb5f3843e600ab38610c1a1fea066c409e964 --minutes 265
```

新的恢复标记为`restored_M17_saddle_from_the_third_measured_G3_source.json`；最终物理报告仍为`a90_M17_connected_equilibria_and_signed_barrier_at_00218.json`。实际鞍受理后才相减同厚同源的总、膜和弯能。超时保留本次真实末场与游标，不用入场108块代替新进展。

## 344. 读取0.6 mm固定指距／下极自由80°的实际材料搜索

脚本`read_H060_fixed_free80_actual_8192_searches_and_material_cursors_after_the_retained_half_step_4f20805d.py`（13954 B，SHA-256 `9cd009878143b31244bba3f6a7d145132a39302d73be41d0210156ec590ba650`），参数1362 B／`9fff3ed97a73d45abb83aa4e4cdc365c2af5243b6876ef749387330131f1e9e4`。原327源提交`e18456954de259418289d8a5b3ab90c8ab1be022`，正式档ID16047447921；run、job、字节和整档签名在参数。

```sh
python scripts/read_H060_fixed_free80_actual_8192_searches_and_material_cursors_after_the_retained_half_step_4f20805d.py --plan parameters/read_H060_fixed_free80_actual_8192_searches_and_material_cursors_after_the_retained_half_step_4f20805d.json --plan-sha256 9fff3ed97a73d45abb83aa4e4cdc365c2af5243b6876ef749387330131f1e9e4 --grid-dir /tmp/q151-grid-344 --out /tmp/q151-read-344
```

输出`actual_H060_fixed_free80_8192_searches_and_material_cursors_after_the_half_step.json`。原保留组与新方向各自核实x、d、4203坐标／4197允许方向及完整源；每个父场的实差能决策另存小JSON。通过一条Armijo候选不等于已写入接受指针，两者分别核查。缺失末场时保留原停止记录，不代填收敛读数。

## 345：30°同厚M15井、鞍两支

脚本 `scripts/fold_a30_K81_M15_connected_role_from_one_measured_common_negative_section_4f20805d.py`（15403字节；SHA-256 `0c8f2d4ad982bbe85c1d3a6ef93190a07a44a272afd09be6705f6362b43895e8`）。井、鞍分别使用 `parameters/fold_a30_K81_M15_connected_minimum_from_one_measured_common_negative_section_4f20805d.json`（SHA-256 `057bbe54a255e2ece7c51bdbfe2f8549defdec9066a826e456702cf256c93ba5`）与相应 `saddle` 参数（SHA-256 `cc033925b293440a51fd07448645d606a836ed75e8453fff3e7033682a9fc035`）；各自作业登记保存全部命令行。共同源为333归档16047725919，原共同报告SHA-256 `c4ab90bc63f3fecd23e25f30896d9064838065baf1eec628ed8f9d0f0ea43542`；342小原件确认完整G3/G5与已存导数。分别用316井、336鞍的实根作引导；每支新截面仍执行原积分、驻场、反力和径向符号判据。输出 `a30_K81_M15_measured_connected_minimum.json`、`a30_K81_M15_measured_connected_saddle.json`；只在两端受理后以同源鞍减井计算净、膜、弯能。

## 346：125°实际归档读取

脚本 `scripts/read_H060_fixed_free_125_and_its_three_measured_predecessor_source_comparisons_4f20805d.py`（10532字节；SHA-256 `bee209416d2f4718e3373f2e37c5efb053f96e44d28e7ba728047b907d1e3703`），参数 `parameters/read_H060_fixed_free_125_and_its_three_measured_predecessor_source_comparisons_4f20805d.json`（SHA-256 `063efaa10572b82c8c5954fd806db2e2bc9ae2f8c33541236b754df363186331`），作业登记保存完整命令行。绑定334原run47768057529、job146457800114、源码0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25与官方归档16049265720；核对原120°父场及完整记录后，输出 `actual_H060_fixed_free_125_after_the_measured_120.json`。其中 `actual_125`、`accepted_count`、三项有符号 `torque_window` 和每套材料／面网比较取归档原值；未受理或未完成的部分保持空值与实际游标。此读取新增积分、平衡数均为零。

## 347：复用原8192校正入口与实际部分积分

原脚本 `scripts/contact_H060_fixed_free80_from_the_rejected_full_step_and_2373_half_step_tiles_4f20805d.py` 不改（SHA-256 `f26afa420f2907f64202961562e88b11c1dcb1d7e9bbd9bc851decc721667ae8`）。新参 `parameters/contact_H060_fixed_free80_4197_continue_the_saved_projected_gradient_trial_4f20805d.json`，1284字节、SHA-256 `e323976e699def35320df8e7ff83a06b499c24d3a89f4d3057ac9204b1154ea8`；对应job543字节、SHA-256 `ee57c0626364b48d6e23270b3f327c410e3a12c700f915d07e08eed2c82ed611`。其later_archive绑定327归档16047447921、5936338字节、SHA-256 `5536bccce6a6d0a4044c31111e796021a330040f543abe52cd07a69c030ee9d2`。恢复标记与原accepted x/d、算子、已存方向逐项匹配后，原full/half完整游标使积分循环为空，梯度源从1873接后2563块。仍用原能量下降、驻场2×10⁻⁵、各独立源与两面网门槛；未完成与拒绝状态都保留。

## 348：返105°方向与材料实场读取

脚本 `scripts/read_H040_fixed_sync_return105_material_progress_and_saved_650_directions_after_the_measured_restart_4f20805d.py`（11945字节；SHA-256 `07ba59eb4a1a8f57ff356a490d7e879108a5fa67ca4476ac60e9166933e7b0a6`），参数 `parameters/read_H040_fixed_sync_return105_material_progress_and_saved_650_directions_after_the_measured_restart_4f20805d.json`（SHA-256 `63b99fc744932e173145f73d0aeba3672f471baeb04ed0cf85b80ce392e8e712`）及对应job保留命令行。原物理run47758404375／job146426988315、源67ec1c576494f68765cab98aa591cecf11073104、归档16050431000。读取原 `return105_material_restart.json` 与 `return105_direction_history/`，逐核x/d、650向量、算子A/W/H0及同场材料梯度和能量；未复现的旧方向不挪用旧试场积分。输出 `actual_H040_return105_650_material_fields_and_directions_after_the_measured_restart.json`；方向表过30000字节时按实迭代另存小JSON，汇总保留名称与SHA。读取不新增计算。

## 349：由固定原件生成604控制表

纯接收脚本 `scripts/receive_sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.mjs`（10596字节；SHA-256 `24d889ddf59bab3c7046d244399f70cbd51c89c8e64fac9a7f8147f0352a6c4f`）；参数 `parameters/sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.json`（2548字节；SHA-256 `681f3d7114efb005221c986688bf5265ddf40a6ba7dca49198ae64b3882a2f2f`）。在本工程目录运行 `node scripts/receive_sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.mjs .`。参数逐件登记599、600、603底表和346原件的提交、字节及SHA；当前路径不存在或正文不同，则从指定提交的 `git show <commit>:./<path>` 恢复，已归档run.json也可复现。输出 `results/source_receipts/sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.json`（9343字节；SHA-256 `f1344bd5481d78b5f11e750df8db3a9af61ee5d415b1cb9ecfa7520e71da7295`），不作新积分或平衡；逐量重算新增控制、五项载荷并列、源／面差与三个有符号力矩。原件索引与旧失败记录继续保留。

### 350：四个材料校正归档的纯读取

原归档来自 `47761076997`，生产提交 `161821ab016716c0d39bf07c9e90d2866c8c5e53`。参数逐个登记官方 ZIP 的 id、字节数和摘要；完整下载验签后读取已存数值。该入口不建立新平衡点或积分。重现：

```sh
python scripts/read_five_held_material_fields_after_their_measured_search_directions_and_saved_trials_4f20805d.py \
  --plan parameters/read_four_held_material_fields_after_their_measured_search_directions_and_saved_trials_4f20805d.json \
  --plan-sha256 bc90387640c42c148017c9654c8483bf588b4a528fa3dae7f1c7492395b797f1 \
  --grid-dir /tmp/q151-350-grid --out /tmp/q151-350-out
```

输出四个 `actual_*_after_the_measured_searches.json`，按真实受理场、未完源、存储方向及实际势差分列。若某类记录较多，生成有独立语义的类别表并在总表列明摘要；不拆取原大文件来规避读取限制。

### 351：两个实测表面峰的六分量曲率核对

脚本 `contact_H040_soft_free270_two_surface_curvature_directions_at_the_measured_2447_field_4f20805d.py` 使用参数登记的338完整同场三源及原自然参考矩阵，不重算已接受的2447场。局部形函数的位置、宽度和主方向取原外压／内拉峰，不加逐点位移条件。

```sh
python scripts/contact_H040_soft_free270_two_surface_curvature_directions_at_the_measured_2447_field_4f20805d.py \
  --plan parameters/contact_H040_soft_free270_two_surface_curvature_directions_at_the_measured_2447_field_4f20805d.json \
  --plan-sha256 e27ad2741cf068c0c3fe75c41723a58173207a8de5024f959f1e7fc1b6b4fc00 \
  --cache /tmp/q151-cache --grid-dir /tmp/q151-351-grid --out /tmp/q151-351-out --minutes 270
```

输出 `actual_H040_soft_free270_surface_curvature_space_and_measured_material_sources.json`；试步、原始阵列和完整游标留在官方数值归档，仓库只发布小表及摘要。重启只恢复本场签名匹配的材料源与存储试步。

### 352：已完成270°材料源的原件恢复

```sh
python scripts/read_H080_soft_free270_3023_terminal_material_sources_and_surface_peaks_from_the_finished_archive_4f20805d.py \
  --plan parameters/read_H080_soft_free270_3023_terminal_material_sources_and_surface_peaks_from_the_finished_archive_4f20805d.json \
  --plan-sha256 5b5e3af2630cd685832082d1dbad861040065d87c89c2570223fcb26fd91ae56 \
  --grid-dir /tmp/q151-352-grid --out /tmp/q151-352-out
```

入口验签340原ZIP及脚本／参数／作业，原件 `actual_3023_soft_free270_terminal_material_rules_and_face_grids.json` 小于100000 B时完整复制；原大小、SHA-256、归属及输出摘要另存 `original_340_terminal_material_document_source.json`。若原件超过普通读取上限，按完整材料源、面网、终场比较生成语义摘要。不计算新平衡点。

### 353：返105°第三方向的真实材料尾部

```sh
python scripts/contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d.py \
  --plan parameters/contact_H040_fixed_sync_return105_continue_the_saved_third_direction_at_397_tiles_4f20805d.json \
  --plan-sha256 3766275bb8ebbd44e18dddc2cc51b4d98a7ed1550031092748125029ffff8d4b \
  --cache /tmp/q151-cache --grid-dir /tmp/q151-353-grid --out /tmp/q151-353-out --tile-rings 4 --minutes 270
```

复用原脚本SHA-256 `43df6036e512a8caae16ee80115024f6333529a6c0e916ad04428e6fa74e8132`，参数链及运行清单核签不变。新参数仅加入官方ZIP16050431000（901156 B，SHA-256 `d0fe9ba8cb25219e46703ab5269c8ae6ddad3542a65ff7ea7f6dcdd78dee980c`）。恢复须核实际父场、方向δ、α和试场x/d；确认07285122…游标从397增长，才能记为续接该尾部。

### 354–355：独立角源及已生成四案回执

各项可用对应 `_job.json` 中的完整命令参数复现：

- `parameters/contact_H080_soft_free270_G5_8192_angular_source_at_the_accepted_3023_field_4f20805d_job.json`：恢复原受理场，复用340的完整G3、原2048失败观测与三面网，逐块写入独立 `g5t8192` 路径。恢复登记必须绑定同一脚本、计划、x/d和算子；输出 `actual_H080_soft_free270_G5_8192_at_the_accepted_3023_field.json`。
- `parameters/receive_four_held_field_measurements_and_active_material_searches_from_the_completed_reader_4f20805d_job.json`：完整验证350 pure ZIP及源类别表，再生成 `current_<case>_material_state_and_search.json` 和 `original_four_measured_held_material_documents.json`。按四表与目录的实际总字节数执行90000 B发布预算；超限先刊来源和实测小表大小，不删源归档或改变数值。

### 357：恢复原数值库顺序后执行351原命令

沿用351的参数和完整命令，脚本改用提交中SHA-256 `9c17032a03c7b100796205c9ddd9fef92f9156fd1e6f75c448fbe32946e21ba8` 的同名版本。先导入原物理模块，让其设置数值库native profile，再使用该父模块的NumPy实例。351原失败在六列积分之前，故此次无新六列积分块可续；338已经通过的位移场、三套完整材料积分和面网仍直接读取。原失败见运行47806390854及其 `failure_2453_surface_curvature_field.json`。

### 358：四个保存场按实际游标继续

下列 `_job.json` 保存完整可运行命令。H2复用原329参数，以 `--later` 读取355的16813 B原件及其归档；三个正权案各参数只增加本案 `restart_archive`。原命令中 `{task}` 为本目录、`{cache}` 为四源缓存、`{grid}` 与 `{out}` 为各案独立输出目录。真实x/d、方向和材料游标由原程序核对，已完成累加器直接读取。

- `parameters/contact_H020_soft_free295_continue_the_current_4096_source_after_1120_tiles_4f20805d_job.json`，SHA-256 `3a03005fdab0271ed04bd69f551724c744156d8333ccc51908d6d473c05669d7`。
- `parameters/contact_H040_fixed_free75_after_13_accepted_material_steps_and_342_uniform_tiles_4f20805d_job.json`，SHA-256 `afbaeada11ddd53051c366dd5d6621e988575f6dda35dce94d63072eb0aeeaf7`。
- `parameters/contact_H080_fixed_free50_after_3_accepted_material_steps_and_27_rectangles_4f20805d_job.json`，SHA-256 `125fbdaed7432dcfb9a35efcc6c78a92f8a321c436edb80ed0108f8acf467ac1`。
- `parameters/contact_H080_soft_sync90_after_14_accepted_material_steps_and_329_uniform_tiles_4f20805d_job.json`，SHA-256 `fed811173acc68aaa45c93dadd10a1e84cb53ba3d7d1e19aadd3f7cd3466ae44`。

H2入口SHA-256 `ab27f4b180111cee50eedac8d433f72e7fbb514bcb7505b89fbeb3fd784884f4`；三正权入口SHA-256 `aa4f764c518614bbf3b23dcd74af9ef8f0bf8e84a4f1e69c88514c69908e5a6b`。本批未改求解器、接触参数或验收门。原物理档案及当前读数见运行47810967936的 `original_four_measured_held_material_documents.json` 和四份 `current_*_material_state_and_search.json`。整体请求SHA-256 `67aacb85c9ec8c273c40a500db28abdad2c1cb926afc90ac52c5a3d6c3d5c90a`。

### 359：一次接收各物理档案的当前场

`read_current_held_fields_material_searches_and_source_cursors_directly_from_their_physical_archives_4f20805d.py`，SHA-256 `3d5c53893fc6f9c57c7641a77c7d687ef31261594c2e80997875e3ed3133831e`，先按各自实际run/job/source验证原ZIP，再沿350读者与355接收器生成小表和原生成文档的字节／SHA目录。参数模板SHA-256 `ccc2f1b2bfbc98c403ab70614e581be4f3deda2c4ebd0b8c1e2b0769018eb1f2` 已绑定五个实际job，`archive:null` 的案例跳过；填入真实官方归档后另存参数并按其SHA执行。当前没有为模板登记新作业。

完整中间读件在临时目录生成，科学数据可由固定读者和所列物理ZIP重现；目录不会声称这些读件已存在于旧物理ZIP。后续场有可读受理链时逐项核355原前缀，缺步或分歧标读取不完整，无场则明确未核实。四／五表与目录的实际总量限90000 B；超出时保留来源与大小供逐案接收。原物理不重复求解。

`archive_old_owned_run_manifests_4f20805d.py` 的索引编码更新为 `69f0c4436c12887948739471c80758170607169a4c55a87154fced4d8c3d7308`，仅取消专用恢复索引的JSON缩进。由原正常发布入口同时更新索引和源清单中本键的索引SHA，其余条目不变；1 MB索引和200 MB目录边界照旧。旧的逐字恢复记录继续按原commit/成员SHA读取。

### 360：续用已完成的六曲率材料功与自然矩阵

按 `parameters/contact_H040_soft_free270_use_the_measured_six_curvature_components_and_natural_frame_4f20805d_job.json`（SHA-256 `8aef348a5eed8bdf0d3ce618966963e893f96de8452c9fb945a2f734510c2461`）执行。沿用原e27ad274…物理参数，末加 `--resume parameters/contact_H040_soft_free270_use_the_measured_six_curvature_components_and_natural_frame_4f20805d.json --resume-sha256 907aa5c527c56236c7b674c79954ae064c59914af0f5573d052a8c15149f370f`。恢复登记匹配新入口SHA、原母场、原参数和官方ZIP，逐件列两identity及g/gram/source_map/cross/small/local/top的实际字节及SHA。

`new_material_work/g5t4096` 和 `new_natural_frame` 的既成文件由原saved接口按同一owner及数组raw哈希读回，不重新进入这两项积分函数。仅修复fields与terminal父目录创建；初始整体源响应、后续受理步和各级应变差仍以新的实际输出为准。357失败原件见运行47811770188；该次没有新平衡点。

### 361：正文去重后的出处

第11节和GAPS中的省略过程可由原版本 `ddae40526c92bd3b86a59819c0988e901719b1df` 与 `fec57b25532fa0a65884ea10bb8fa9fdead692d4` 的同路径恢复；当前数值仍引用已刊原件和逐量对照。本次文字整理不改变脚本、参数、验收门或图像。360实际运行47817536355沿前节恢复登记使用已成六曲率材料功，未接受新场前仍保留2447→2453待比较状态。

### 362：0.8 mm软指同步90°的原档小表

按 `parameters/read_H080_soft_sync90_actual_material_field_and_comparisons_after_the_completed_search_4f20805d_job.json`（SHA-256 `96b2a4e1cfc850a7e125e9fae39296ffaa04d0aba9a50ded4e92c2513ae8bf56`）执行359直接读者，入口SHA-256 `3d5c53893fc6f9c57c7641a77c7d687ef31261594c2e80997875e3ed3133831e`。单案参数SHA-256 `44095ecf30983d0c710c7945c1638fffb7bc29b29c78741b64b2430cf124670a`，只含官方归档16061721463和已签355基准，固定实际run/job/source。输出 `current_H080_soft90_material_state_and_search.json` 与来源目录，原物理求解和积分均不再执行。
