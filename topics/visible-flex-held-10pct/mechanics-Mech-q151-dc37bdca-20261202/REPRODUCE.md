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

### 第316批

[原文第177–180行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L177-L180) · SHA-256 `31a8370f5063c4e818565710ece8d2518555cb7126e406339bc8397536234d32`

### 第317批原件与单井对照

[原文第181–190行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L181-L190) · SHA-256 `d97548a3087d666a83a95164875a094376e3a878753b2824c0d101af95734c4f`

### 第318批当前2447场

[原文第191–194行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L191-L194) · SHA-256 `1ef47f583b5d0e060530f5720eab3a4f7b05c42193918d56f6d486f5762cafae`

### 第319批原任务修复

0.4 mm软指自由270°沿用第318批同一[参数](parameters/contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d.json)与[作业](parameters/contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d_job.json)。唯一入口修订为峰窗模块延后导入，使原冻结模型身份检查先执行；脚本17355字节、SHA `4f471905b9056a945a850db1068d1871c5663e1326fa0f1648d3f908261cc98c`。本轮不使用318的空数值输出作恢复状态，仍使用原305已完成2218块、实端和九个材料frame；各物理门、坐标、指簧、独立规则与面网不变。

[原文第195–200行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L195-L200) · SHA-256 `1fa41afa63bdafe578250915696dc684c7959101e91e7557ce445f479548e038`

### 第320批

[原文第201–204行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L201-L204) · SHA-256 `b1841d67c0d6d96af3212b0d24c6e9c0eb3da6ba90092c246abd49cd2797c7c0`

### 第321批原模型身份修复

[原文第205–208行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L205-L208) · SHA-256 `79a5bd3adb6888f7d025deccb0664316cb9bd68949d0e88aa2b3dd20a634521f`

### 第322批原270°停点

[原文第209–212行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L209-L212) · SHA-256 `1b10625a4fd3f0c1afb7e97333aa1d121a5b9d0147a61091197d6bafc9570e9c`

### 600控制载荷库存

[原文第213–216行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L213-L216) · SHA-256 `28631014d8e0a4999d9fd569bc873aa9486f6ff70203867117415a4f0e28a610`

### 第323批两邻角

[原文第217–220行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L217-L220) · SHA-256 `60a176c150de006a42145a618a6d6665d32b076e534a08a7acd769d2e56cd9ad`

### 第324批当前2752游标

[入口](scripts/contact_H080_soft_free270_from_the_changed_field_and_2752_complete_material_tiles_4f20805d.py)7865字节，SHA `4efd6daf8146277ca66e5a70198e81a8e9ecc4ffb209746997a992fdcafa3b16`；[参数](parameters/contact_H080_soft_free270_from_the_changed_field_and_2752_complete_material_tiles_4f20805d.json)1946字节、SHA `888226c73136fb1a433d71f071edc30684696ec92a20b231a26dce7a1007d94d`。按照[原命令](parameters/contact_H080_soft_free270_from_the_changed_field_and_2752_complete_material_tiles_4f20805d_job.json)启动，270分钟、每片2环及kernel-cache-mib 14000均沿原305。先由322原读者重放原ZIP中两组与当前指针，再直接调用原continue_material；不经过原305入口写死的旧场3744检查。当前x、d、端NPZ、raw梯度、W、五试场及六累计数组须各自一致。该组实际循环从2752开始至4436；已成旧组不增加材料遍历。

[原文第221–224行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L221-L224) · SHA-256 `701f2f4c2c3fec2e498a41ec7fef4b52234a0503a65aae4f492253d1e9ae9c3c`

### 第325批两份原档

[原文第225–230行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L225-L230) · SHA-256 `3247095d0e79d130ce7fa1474edcdf8743f49b1ae7ced8f39ad7a57dc66e9dc0`

### 第326批最小续算与原档读取

[fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d](scripts/fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d.py) 8334字节，SHA `1b063193cce525b679c7106206599fa072d1a0ab66e5261c5cd40dea3fbbe53a`；[固定参数](parameters/fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d.json) 1606字节，SHA `5376103d3e13a25d7909e1ef54951876ac851bfa57ccc68a7ea91835eab41b8f`。按[单项原命令](parameters/fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d_job.json)运行。

[原文第231–240行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L231-L240) · SHA-256 `e183a0f622fee611a3d118f08b7b37238a8ea27d0e1278d7012ccb4b950ee564`

### 0.2 mm固定同步三点确定性小表

在工程目录执行`node scripts/receive_H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.mjs .`。[入口](scripts/receive_H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.mjs)10506字节，SHA `3377fe488e0db0a69e8726a34b045ef873e6bf5c859012c7ee84bdc52b31981e`；[参数](parameters/H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.json)868字节、SHA `d8e7dc2ef38cc55c8e6c0696e7a860a2dee3ed24d3fc1236750a40b36dd3dde7`。两个原件各自固定完整SHA、字节及提交；[结果](results/source_receipts/H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.json)16157字节、SHA `8b016041d6b093106fa6ad87a1ecea265dfea92c6559374aa9f130a51abaf465`，根与独立复核均逐字重放一致。同场材料源、面网、罚参数和混合粗细历程差分别列出。

[原文第241–244行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L241-L244) · SHA-256 `93a200f87e9ea37c4d314abc666ac10aeaa708d067fb36e18911d15e4799e7c2`

### 第327批

[入口](scripts/contact_H060_fixed_free80_from_the_rejected_full_step_and_2373_half_step_tiles_4f20805d.py) 18220字节，SHA `f26afa420f2907f64202961562e88b11c1dcb1d7e9bbd9bc851decc721667ae8`；[参数](parameters/contact_H060_fixed_free80_from_the_rejected_full_step_and_2373_half_step_tiles_4f20805d.json) SHA `639d5c4dcc8bf164aad58cd637c5f277e2a10feb4292a88245c4320c9753a234`。按[登记命令](parameters/contact_H060_fixed_free80_from_the_rejected_full_step_and_2373_half_step_tiles_4f20805d_job.json)执行。

[原文第245–253行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L245-L253) · SHA-256 `a8d63267c94b8f1ddbbe8d3296bc8444bbcffa69f33efa70933978aeb0c69c64`

### 延续328：五个实际停止档和同650空间的材料校正

```sh
python scripts/read_five_held_fields_and_their_saved_material_source_cursors_4f20805d.py --plan parameters/read_five_held_fields_and_their_saved_material_source_cursors_4f20805d.json --plan-sha256 9f6408046eead6a5b7e8640ba1bf04f24720d1089e3c82d7a3889892e5475dc6 --grid-dir work/328-read-grid --out work/328-read-output
python scripts/contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d.py --plan parameters/contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d.json --plan-sha256 35addb44412309b264bc3ec4b7b438e8133a87b9e6b876ae056382fb216c1bdc --cache work/328-cache --grid-dir work/328-correct-grid --out work/328-correct-output --tile-rings 4 --minutes 270
```

[原文第254–265行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L254-L265) · SHA-256 `aaf6a516c75b4ce3069d2fb1ca20d544033992168fa817ec9f32b5ac405e0423`

### 第329批：五个原材料搜索的续算

三正权案共用[入口](scripts/contact_continue_three_held_fields_from_their_measured_positive_material_trials_4f20805d.py)，15498字节、SHA `aa4f764c518614bbf3b23dcd74af9ef8f0bf8e84a4f1e69c88514c69908e5a6b`；295°与返310°共用[入口](scripts/contact_continue_measured_295_and_return310_material_searches_in_their_held_spaces_4f20805d.py)，24163字节、SHA `ab27f4b180111cee50eedac8d433f72e7fbb514bcb7505b89fbeb3fd784884f4`。从工程目录按下列五个登记job的`script`与`args`运行；`{task}`替换为工程目录，`{cache}`、`{grid}`、`{out}`分别替换为不同工作目录。

- [0.4 mm固定自由75°](parameters/contact_H040_free75_continue_its_measured_positive_material_trial_4f20805d_job.json)：参数1092字节，SHA `5b98c415fa503d9aa32755323180b559dc41e738255713a4836a67fada494bda`。
- [0.8 mm软指同步90°](parameters/contact_H080_soft90_continue_its_measured_positive_material_trial_4f20805d_job.json)：参数1092字节，SHA `171b3f0122d2af8e5956bb0ad60c9bf45385be0ac18df2bdc28a700d82bfb53c`。
- [0.8 mm固定自由50°](parameters/contact_H080_free50_continue_its_measured_positive_material_trial_4f20805d_job.json)：参数1092字节，SHA `bad33e7d0761658da60d448db788672998f15975d1ee11f78240b4d587b82382`。
- [0.2 mm软指自由295°](parameters/contact_H020_soft_free295_from_the_accepted_short_step_and_measured_trial_groups_4f20805d_job.json)：参数648字节，SHA `ab4c16ad2590148d528a7f0083f862186d7443ab2f46e2fc5fb7397d17eefd46`。
- [0.8 mm固定同步返310°](parameters/contact_H080_fixed_sync_return310_from_the_saved_3599_direction_and_1815_tiles_4f20805d_job.json)：参数648字节，SHA `0a50cf4713989b141e941e158bcdf2e9687a93c5d168d6394eae0f0cd6502957`。

[原文第266–278行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L266-L278) · SHA-256 `063ac76323aaa9bc7d3fe190a9caee2a4d9a2611d23e3b035572ebbc90bb64c7`

### 第330批：30°M13同厚双根的接收

[原文第279–283行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L279-L283) · SHA-256 `90c2ea84acadb390f81faac53105bfad4d5ba8dd4045d610aebf4e9794806a3d`

### 第331批原规则拉取

继续使用`scripts/rules_pull_private_sparse_index_4f20805d.py`（5128字节，SHA `b815923d1b64a96b2d15e56ee15005c1ae2629fed1610de4f973d5d34cbd52f0`）。其单项原命令为`python scripts/rules_pull_private_sparse_index_4f20805d.py --work work/rules-checkout --out work/rules.json`；凭据仍只经现有工作流的进程环境与git命令传入。新独立运行不重派已启动的科学任务。

[原文第284–288行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L284-L288) · SHA-256 `b013f28164849f4331e9d581dcfb36437352405dfecd430206b30e59ce6ed4d1`

### 第332批：30°原鞍支第三截面

[入口](scripts/fold_a30_K81_M13_saddle_from_39_G3_blocks_on_the_third_measured_section_4f20805d.py)8483字节、SHA `34f7bd2fb4024df9907e00f0286999cb35712e28db984275e73194559e6b84f3`；[参数](parameters/fold_a30_K81_M13_saddle_from_39_G3_blocks_on_the_third_measured_section_4f20805d.json)922字节、SHA `81a1bdbea5d5e3c5c39449d0951dc9a5517745ccac398f1309e791f71e2cbdd9`。按[登记job](parameters/fold_a30_K81_M13_saddle_from_39_G3_blocks_on_the_third_measured_section_4f20805d_job.json)运行。完整官方ZIP及330小进度均先验签；恢复共同负母、两已受截面的G3/G5六个来源，再恢复第三G3实际父态与39个原块。原归档核验恢复后释放ZIP。沿原292求根流程仅执行鞍支，已受井由316原件引用；完成后才按各源鞍减井给净、膜和弯差。`restored_third_M13_saddle_section.json`登记此次实际恢复成员集和第三点游标。大数组继续只归档、仓库保生成器与哈希。

[原文第289–293行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L289-L293) · SHA-256 `7a5c1f125f3199a237b7d705bbbbd6f9b36e062d969a1ecd29804c58df5cfaa9`

### 第333批两项独立入口

[M15框架](scripts/fold_a30_K81_M15_native_frame_and_embedded_material_border_4f20805d.py)5573字节、SHA `b8d32063f1f965c6fc65795a2259191cc29f5b294f2c730a4cc372397e36f3c8`；[共母入口](scripts/fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d.py)10996字节、SHA `ac7ec1c28249218bf4197965c283ac7de05818141c990a8aa6926e8a59439792`；[参数](parameters/fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d.json)2713字节、SHA `902037ceb5b91d810f6a1b1437f4b2459ee462861c6a49d0476d45167b6833e7`。按[登记命令](parameters/fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d_job.json)运行。旧M13负母的实际328／556材料块、x、g、H、D/L各自绑定原SHA；新H0沿原30°参考厚度.05，求解物理厚度始终.00365。受理后`a30_K81_M15_measured_common_negative_section.json`登记共母、原天然框索引与已求幅值导数，`common_M15_relaxed_amplitude_derivative.npz`只进归档，后继两角色复用。未完成时按自身实际游标续算。

[原文第294–300行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L294-L300) · SHA-256 `e48d5c53fa2f774fa9536fc5f65d95aef1c8bff07c9a20300146eed0d4b385a2`

### 第334批：603控制与同母125°

在工程目录执行`node scripts/receive_sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.mjs .`。[入口](scripts/receive_sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.mjs)8784字节，SHA `5d4ae7614d10e31bbce5d05e790a407fc05b9a4b2e3891b79f4e724666f4ace2`；[参数](parameters/sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.json)1965字节，SHA `2b6c098188ab6a927762a66fdb60152c9178f0dc165f9a19d96405a73e0d4761`。五原件按提交、字节、SHA固定，重放[10484字节结果](results/source_receipts/sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.json)，SHA `4016c839334f7775711b0e702191b4ec297a6853ccee69c40634ee1ccedf84f4`。三源余力和逐量源／面网比较的原件身份分别列出。

[125°入口](scripts/contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d.py)8346字节、SHA `d46e96a166f7177e3b0bffffe17f4ec6fc4bfadea2e86d3c669d86e679fd87f9`；[固定参数](parameters/contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d.json)5180字节、SHA `0305b898ac5223739b1edb00f4b0b7ea6e7bf4ac7ea2f41613bac43aaa9245aa`。按[原作业命令](parameters/contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d_job.json)运行。沿原25节点和4131／4125位移空间、六刚体条件、固定零指移，从实际120°只接至索引25；原G5末梯度和各前驱均验签。先保存`H060_110_115_120_original_material_and_surface_differences.json`，零新材料积分摘录三点原两源、两面网逐量差与异常。125°未受理时只保留其真实候选和游标，不增加正式库存。

[原文第301–305行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L301-L305) · SHA-256 `cd09ff55324fddcbdab3dcdf5d745f6f06f3192ca9d630c6a229d4743c47df95`


### 第335批：只取三个已完成的源与面网原件

[入口](scripts/read_H060_fixed_free_original_material_and_surface_differences_at_110_115_and_120_4f20805d.py)1932字节、SHA `5cb4528219913df641fff11d7a3fd770dcf6531018aec94b3b71f60c61a882a6`；[单项命令](parameters/read_H060_fixed_free_original_material_and_surface_differences_at_110_115_and_120_4f20805d_job.json)484字节、SHA `bac331c31e89bcf1815f327defb6b682f6c9ab0b3531ba78a22ab2417937d31c`。直接复用334的5180字节固定参数（SHA `0305b898ac5223739b1edb00f4b0b7ea6e7bf4ac7ea2f41613bac43aaa9245aa`）及其已签`pointer_120`、`publish_observations`。官方档仍16034482238、136468208字节、SHA `f22b2c9186c897de105754e38a3f72040b11ddca06a8cc02c6c13bb748388e4a`；核333实际25节点、38561字节原指针及三份原JSON，输出`H060_110_115_120_original_material_and_surface_differences.json`。不调用物理入口、不新增积分，只收原粗／细值、绝差、相对差、2%状态和零分母标记。


335输出[三点逐量表](results/runs/47772134097/extension-1-read-H060-fixed-free-110-115-120-original-material-and-surface-differences/output/H060_110_115_120_original_material_and_surface_differences.json)23487字节、SHA `f9fc846fb5883f73d9c453d02004100c9b1b4e900505741b15243576bf4b4b7d`；运行清单2122字节、SHA `50520b8f1d1ddabef403d6d13ceb4ad923bced7ab36e9d29d96c02d481ab81a7`。同一field的二元组粗、细值可直接重算`abs(coarse-fine)/abs(fine)`；细分母为0时保留绝差，未代作相对通过。该读者输出中的`fine_envelope`仅为独立面网读数，正式膜／弯／总势沿用333所指G5材料场。


### 第336批：原332同厚M13鞍点小表

[入口](scripts/read_a30_K81_M13_saddle_after_the_third_material_section_and_same_wall_pair_4f20805d.py)9408字节、SHA `a4c51191c4887cdf01a8e3c36ebfa01ec4374cf147d7e1dd0033a854c8056ac7`；[参数](parameters/read_a30_K81_M13_saddle_after_the_third_material_section_and_same_wall_pair_4f20805d.json)1435字节、SHA `10ced8aec56191e13efdade932c9f54d0f032cddee872b31840414ee1e410dfe`；按[原命令](parameters/read_a30_K81_M13_saddle_after_the_third_material_section_and_same_wall_pair_4f20805d_job.json)执行。新档16040461323按完整3183787551字节及SHA `9f90811f8a3162972dfde752cfe36ede73f9b07269be3a2a01c14af1e9af5742`校验。

读者复用330的原状态／分块／父链接收器和已受井读取函数，校`restored_third_M13_saddle_section.json`、第三G3的39/328入场及原292合同。h=.00365 mm、K81/M13、6600坐标／6592允许方向固定；G3/G5各自完整源与原鞍受理条件齐全才出两套“鞍−井”的净／膜／弯差。输出`a30_K81_M13_actual_third_saddle_section_and_signed_pair_at_00365.json`；实际未受根保持空并列真实材料游标，原井不重算。

336实际小表[见原输出](results/runs/47777281390/extension-1-read-a30-M13-third-saddle-section-and-signed-same-thickness-barrier/output/a30_K81_M13_actual_third_saddle_section_and_signed_pair_at_00365.json)30372字节、SHA `ca3f64dcfc8ee96c3547b43f76b498fc40d54824686c208f370d1145f2db2899`；run.json2123字节、SHA `28760e06d71c15ebe25ae029ac566b12ec7e39db4b49a68c3c9648f4255bb3bd`。源88915fec4768ec3cead5a2927eae2c669070b0d5，新增平衡和源积分均为0。用`accepted_saddle.by_rule`与`accepted_minimum.by_rule`各自同源的三能相减；再与同厚M11三差比较，以M13绝对值为分母。实际鞍k<0、固定截面正、反力区间含0；净垒的5.25262%空间差不得替换成.00002137%的材料源差。原`stage`保留历史入场字符串，当前根以已核`accepted_saddle`和`accepted_pair`为准。归一分母沿用原Fourier能量，未代成单一正弦平方。

### 第337批：2447允许方向下的原源与表面小表

[读取脚本](scripts/read_H040_soft_free270_2447_measured_independent_material_rules_and_actual_angular_face_grid_4f20805d.py)12103字节、SHA `6b148ae24b4a19110935b236272932e0bc440b57deac021bd689429abf9df452`；[参数](parameters/read_H040_soft_free270_2447_measured_independent_material_rules_and_actual_angular_face_grid_4f20805d.json)1355字节、SHA `b5c40f943742261f38107a0a3c6cb2a6680e91ce122377539138e77d92d8cf7c`；[作业](parameters/read_H040_soft_free270_2447_measured_independent_material_rules_and_actual_angular_face_grid_4f20805d_job.json)519字节、SHA `420eb05a6c0e5d9f15ce1fe6372a0bd8504b98403f76fe12a8790dbe164e2803`。原producer源1de1aa0995687d7934b08e0a7c94a72175d72418；ZIP16041777620按96626字节和完整SHA校验。输出`actual_H040_soft_free270_2447_independent_sources_faces_and_cursors.json`；输出将分别记录初场与最后已受场，须同x/d及算子才能比较各源与面网。原2435→2447位移空间差与同场源／面网差分列；319仅有停因时，相应新源和面网留空。

337实际输出[见原件](results/runs/47780609256/extension-1-read-H040-soft-free270-2447-actual-sources-faces-and-material-cursors/output/actual_H040_soft_free270_2447_independent_sources_faces_and_cursors.json)27718字节／SHA `1178278f8b6ab4f3d4307356c36cdaf85b09d4b6fe603bc78c847e815a786d7b`，物理来源为319档。核`actual_stops`、`initial_field.verified_sources`及`measured_material_cursors`：G3完整1308/1308，G5/8192原部分缓存1443/2218。按`face_grids`的同x/d六有号峰及三绝峰直接重算角向差，按原主源与G3的`actual`重算物理量源差；第三源不存在时`all_three_stationary`仍为空。源接收器与后续续算均不得把面网近似能量填进正式材料源列。

### 第338批：从已签1443块接至完整G5/8192

[入口](scripts/contact_H040_soft_free270_2447_from_its_measured_1443_8192_tiles_4f20805d.py)7506字节／SHA `72650fef258e40e2e1c915030996b9109020a36bc1d84397efa9574f839fa1f9`；[参数](parameters/contact_H040_soft_free270_2447_from_its_measured_1443_8192_tiles_4f20805d.json)719字节／SHA `3d1eefdec087ad9965c9bba54fdb8d721c5fdc61894ca9bd5f21146edaf6ac0f`；[作业](parameters/contact_H040_soft_free270_2447_from_its_measured_1443_8192_tiles_4f20805d_job.json)584字节／SHA `2b1e242a221e438b9ac2117be46918bb4d0b05a4ae1b5c20f1da70675a91c6f6`。作业按原319规则接775块，预算270分钟不改变数值验收。先复核337完整回执和真实TimeOut位置，保留同x/d的原G3全记录和8192部分累加状态；`received_2447_source_at_1443_tiles.json`记录实际接入签。初场两角网直接沿用；只有位移或指簧改变才为新场重新计算。输出仍是原`actual_soft_free270_independent_rules_faces_and_same_space_correction.json`和真实源缓存，大数组留归档及完整签名。

### 第339批：3023场原末点与独立源游标

[入口](scripts/read_H080_soft_free270_actual_3023_field_after_the_changed_material_group_at_tile_2752_4f20805d.py)10423字节／SHA `272f5f03032eb037eeb7a3b5e49c0ca4a34e557773cfe6679425d56909d10995`；[参数](parameters/read_H080_soft_free270_actual_3023_field_after_the_changed_material_group_at_tile_2752_4f20805d.json)1229字节／SHA `4ebea64559f482c085ab4fdc3b292fd80dc2d36287aa8dc5332135bf3d00277d`；[作业](parameters/read_H080_soft_free270_actual_3023_field_after_the_changed_material_group_at_tile_2752_4f20805d_job.json)506字节／SHA `a984b18e785e16ca830d5a3bdfa5face0566996cc555fec0de3edd5946960cb8`。官方ZIP16044008190按881843字节及完整SHA校验；原运行清单11752字节／SHA `b0e9fd7d6508138ba858c5acad22820dc66ad7bf6feb962232345adfcd2f370c`登记所有成员。读取器区分旧4436全组、入场2752/4436组和其后的各实际候选组，不把试场当作受理场；原终态须核坐标、双指位移、五力与同源／同面网。输出`actual_H080_soft_free270_3023_field_and_material_sources_after_2752_tiles.json`。材料partial NPZ只在Actions原档读取，JSONL虽在原清单，若未发布也由归档读取；无新求解、积分或路径控制。

339输出[原实际表](results/runs/47785237853/extension-1-read-H080-soft-free270-3023-current-material-sources-after-tile-2752/output/actual_H080_soft_free270_3023_field_and_material_sources_after_2752_tiles.json)36236字节／SHA `1f5e93ff8308894c44da130836d666ec58dc71c4840cadf6d83959de9def5c3a`，清单2153字节／SHA `178e8cdf90b03b977bb43868a5553dcd71b995bedb04da527b4667791524eed9`。先以`stationarity`和`last_current`识别主源终态，再看`independent_sources`、`complete_terminal_sources_and_faces`及`all_terminal_rules_stationary`：当前依次为true、有G3部分2455/2614、false、null。不能因主场已驻或两级空间差通过而略去独立源；当前主场与三组已完整五候选不重算，接续用原G3尾159块及原G5/2048规则。全部比较以细级绝对值为分母，近零矩列绝差。

### 第340批：受理终场的两个独立积分及两项面网比较

[入口](scripts/contact_H080_soft_free270_3023_complete_independent_sources_and_face_grids_after_2455_tiles_4f20805d.py)17485字节／SHA `d55faaed52770b57f85e432dea820a2a8d38046b9edef33f7f38b5e35735b392`；[参数](parameters/contact_H080_soft_free270_3023_complete_independent_sources_and_face_grids_after_2455_tiles_4f20805d.json)890字节／SHA `df2a4d51232d6a2347502b1aeb24d5ba1f869bfc0e24bbd5f05e0fcbc9494498`；[作业](parameters/contact_H080_soft_free270_3023_complete_independent_sources_and_face_grids_after_2455_tiles_4f20805d_job.json)645字节／SHA `85effd7559fd409f121ffde909c2e53d4de9e3981aa0c0065fb9086f73b8d402`。先在原881843字节归档中重放339回执、恢复端点bab0898e…、五力和2455块G3缓存，并核原A/W/H0和两个实弹簧反力。主G5/4096读取前后记录遍历数，必须不增；接G3原159尾块并独立读G5/2048，每源保留完整积分、投影力数组及`stationary`。输出`actual_3023_soft_free270_terminal_material_rules_and_face_grids.json`，新增两套网各保留带场身份的小JSON。若独立源不驻定或读网差超2%，保持真实失败项，不在此读取入口改场。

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
