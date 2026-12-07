# q151 工程分析复现说明

第1至227批的完整命令、环境、输入身份与恢复记录共99,539字节，SHA-256 为 `2c646247e18913ff5fa0fc6424ef657a732927e67044f9709c390cc29ed3e3dc`。原提交为 `2263f74c1bd13ad645905155b733be204de394b2`。复现单次运行时用该运行的 `run.json` 中的 `source_sha` 和登记参数。[原位置浏览全部命令](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md) · [完整逐字归档](notes/REPRODUCE_through_227_4f20805d.md)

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

## 当前数值作业入口

工程的 [extension_jobs_4f20805d.json](parameters/extension_jobs_4f20805d.json) 列出当前批次的作业。该文件随提交进入 main 时会自动启动；手工启动同一入口可在仓库中执行：

```sh
gh workflow run mechanics-q151-extension-4f20805d.yml --repo Rogerhu12/math-research-public --ref main -f request=extension_jobs_4f20805d.json
```

复现某一历史工况时，从该工况原 `run.json` 的 `source_sha` 检出版本，并核对 `request_sha256`。工作流从该提交的清单按 `job.name` 选取 `script` 与 `args`，将 `{cache}`、`{grid}`、`{out}` 换成缓存、数值网格和输出目录，将 `{task}` 换成工程目录，然后以该目录为工作目录运行对应 Python 脚本。原工件的字节数、整档 SHA-256 及成员 SHA-256 由各任务的登记参数提供。[实际加载和调用程序](https://github.com/Rogerhu12/math-research-public/blob/94f21d1e7a32a889bafa116d08eef21a8116018b/.github/workflows/mechanics-q151-extension-4f20805d.yml)

## 按物理问题复现

| 范围 | 命令与数据 |
|---|---|
| 规定相位路径、独立表面应变与能量 | [两套积分及方位步进](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L38) · [独立面峰](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L53) |
| 逐工况手持、释放与稳定性 | [完整手持循环与独立读回](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L573) · [第225批真实手持](notes/reproduction_batch225_4f20805d.md) · [第227批手持与松手](notes/reproduction_batch227_4f20805d.md) |
| 定幅、方位往返与近满瓣折点 | [定幅和折叠命令](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L591) · [两源与材料方向](notes/reproduction_batch226_4f20805d.md) |
| 最新各批的输入及实测范围 | [第225批](notes/reproduction_batch225_4f20805d.md) · [第226批](notes/reproduction_batch226_4f20805d.md) · [第227批](notes/reproduction_batch227_4f20805d.md) · [运行记录](RUN_LOG.md) |

## 既有报告与专题引用的命令

### 6.1 自然 A 的初始释放与实际候选加密

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L161)

### 6.2 自由自然 B 的候选与加密

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L180)

### 10.5 跨运行器的实际积分坐标与续段身份

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L510)

## 11. 自由瓣幅与腰部滑动接触补算

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L546)

### 11.5 相位试函数采样与加载步长分开

[第227批原位置的命令和输入](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L629)

### 11.53 第四十计算批：实际L4、相位轴与原厚度后继（4f20805d）

[原命令、源场与复核](notes/REPRODUCE_batches40_to42_history_4f20805d.md)

### 11.69 第五十六计算批的手力、真实折点与固定相位几何（4f20805d）

[原命令与计算参数](notes/REPRODUCE_batches56_to58_history_4f20805d.md)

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

## 从已保存的原件生成正式小表

先恢复已归档的原运行记录，再执行接收器。

```sh
python scripts/restore_archived_run_manifests_4f20805d.py
mkdir -p "$Q151_OUT/receive-256"
for stem in contact_H080_soft_sync_measured_half_steps_on_70_to_90_4f20805d \
            contact_H020_soft_free295_completed_4096_gradient_and_measured_face_peaks_4f20805d
do
  node "scripts/receive_$stem.mjs" "parameters/$stem.json" > "$Q151_OUT/receive-256/$stem.json"
  cmp "$Q151_OUT/receive-256/$stem.json" "results/$stem.json"
done
stem=a60_M11_measured_affine_minimum_and_current_saddle_section_4f20805d
node "scripts/receive_$stem.mjs" "parameters/$stem.json" "$Q151_OUT/receive-256/$stem.json"
cmp "$Q151_OUT/receive-256/$stem.json" "results/source_receipts/$stem.json"
stem=H040_actual_free_phase_torque_peak_material_comparison_4f20805d
node "scripts/receive_$stem.mjs" "parameters/$stem.json" > "$Q151_OUT/receive-256/$stem.json"
node "scripts/receive_$stem.mjs" "parameters/$stem.json" --csv > "$Q151_OUT/receive-256/$stem.csv"
cmp "$Q151_OUT/receive-256/$stem.json" "results/source_receipts/$stem.json"
cmp "$Q151_OUT/receive-256/$stem.csv" "results/$stem.csv"
```

## 第228–285批的历史命令

| 工程批次 | 实际工作 | 固定版本的原记录 |
|---|---|---|
| 228–241 | 原载荷、材料空间、固定方位与受持路径 | [原运行与结果](https://github.com/Rogerhu12/math-research-public/blob/ceac90f9891e16549cb745b9250d21748887bc1f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L19-L72) · [稳定参数与复放命令](https://github.com/Rogerhu12/math-research-public/blob/e2b23fd601e52d7608df49b88b52ce0d9798d80a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L79-L128) |
| 242–256 | 曲线峰、折点邻壁、手持细步与整档恢复 | [原运行与结果](https://github.com/Rogerhu12/math-research-public/blob/ceac90f9891e16549cb745b9250d21748887bc1f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L73-L83) · [稳定参数与复放命令](https://github.com/Rogerhu12/math-research-public/blob/e2b23fd601e52d7608df49b88b52ce0d9798d80a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L129-L183) |
| 257–261 | 两个已考察的幅值窗口、手持首返及独立面峰 | [原运行与结果](https://github.com/Rogerhu12/math-research-public/blob/ceac90f9891e16549cb745b9250d21748887bc1f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L84-L95) · [稳定参数与复放命令](https://github.com/Rogerhu12/math-research-public/blob/e2b23fd601e52d7608df49b88b52ce0d9798d80a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L184-L229) |
| 262–270 | 两个软指整圈、三个方向虚功与相邻材料空间 | [原运行与结果](https://github.com/Rogerhu12/math-research-public/blob/ceac90f9891e16549cb745b9250d21748887bc1f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L96-L118) · [稳定参数与复放命令](https://github.com/Rogerhu12/math-research-public/blob/e2b23fd601e52d7608df49b88b52ce0d9798d80a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L230-L246) |
| 271–278 | 定幅端点、同支井鞍、H4/H8局部与原索引恢复 | [原运行与结果](https://github.com/Rogerhu12/math-research-public/blob/ceac90f9891e16549cb745b9250d21748887bc1f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L119-L144) · [稳定参数与复放命令](https://github.com/Rogerhu12/math-research-public/blob/e2b23fd601e52d7608df49b88b52ce0d9798d80a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L247-L318) |
| 279–285 | 受持控制、局部表面峰、满幅源与中间位移空间 | [原运行与结果](https://github.com/Rogerhu12/math-research-public/blob/ceac90f9891e16549cb745b9250d21748887bc1f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L145-L213) · [稳定参数与复放命令](https://github.com/Rogerhu12/math-research-public/blob/e2b23fd601e52d7608df49b88b52ce0d9798d80a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L319-L447) |

[全部命令、执行环境与输入，49,846字节，SHA-256 `cb95b13f2cac2f13562b56d120001b399e85de5329c21e3b8139b58e204fd583`](https://github.com/Rogerhu12/math-research-public/blob/e2b23fd601e52d7608df49b88b52ce0d9798d80a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L1-L536)

## 第286–315批的稳定命令与来源

选定批次后，从[运行索引](RUN_LOG.md#batch-286-315-history)打开该批的固定版本，以原 `source_sha` 检出工程。每批原文列出正式小表接收器与稳定作业；单一物理作业的本地执行方法见上文。当前在算的14项及各自 `*_job.json` 见[在运行的源与窗口](RUN_LOG.md#active-20261207-024421)。各次发布的原始命令、失败记录与来源可按下表定位。

| 批次 | 固定命令与来源 |
|---|---|
| 286–288 | [薄壁双源与3009中间场、受持窗口](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L145-L209) |
| 289–293 | [正厚度端点、受持源档和578控制接收器](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L210-L260) |
| 294–302 | [593控制、独立材料源、三层中间场与四角图](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L261-L303) |
| 303–305 | [定幅相邻空间、两处270°积分档与120°实际前驱](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L304-L334) |
| 306–308 | [有限放弦、局部正权源与M17同厚井鞍](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L335-L357) |
| 309–312 | [正权驻场校正、4096完整梯度及90°实选支](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L358-L379) |
| 313–315 | [三案原档、599控制、临界厚度图及60°同厚净垒](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L380-L407) |

完整历史文件的字节数和SHA-256见[两份原文签名](RUN_LOG.md#batch-286-315-history)。从仓库根目录直接读取对应提交的Git对象即可重现这两个签名。

```sh
project=topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
historical_commit=9a251d49b73a583026a246a778ca8ed187c44f1b
git show "$historical_commit:$project/RUN_LOG.md" | sha256sum
git show "$historical_commit:$project/REPRODUCE.md" | sha256sum
```

### 最新受理的载荷表和同厚净垒

在该批工程目录执行以下接收器。第一条从596控制的库存和三个原窗口得到599控制。第二条对60°同厚实井、实鞍分别核对G3和G5后相减，同时保留两项有符号分能和固定弦空间差。[599控制原数](results/source_receipts/sixteen_grip_load_bounds_with_actual_599_controls_4f20805d.json) · [60°井鞍原数](results/source_receipts/a60_M11_released_signed_barrier_and_separated_checks_4f20805d.json)

```sh
node scripts/receive_sixteen_grip_load_bounds_with_actual_599_controls_4f20805d.mjs .
node scripts/receive_a60_M11_released_signed_barrier_and_separated_checks_4f20805d.mjs .
```

### 第316批

按[固定作业](parameters/receive_a30_K81_M13_measured_minimum_and_signed_material_fields_4f20805d_job.json)运行；参数绑定315档及原读者SHA。工程摘要保留已受根的全部两源量，未成根保留实测截面和游标；完整原文以档、成员、字节与SHA定位。引用审计独立落件，无新积分。

### 第317批原件与单井对照

按[270°原档作业](parameters/read_H040_soft_free_270_actual_field_after_the_531_tile_continuation_4f20805d_job.json)和[第95次规则原档作业](parameters/read_original_round95_rules_pull_record_from_completed_archive_4f20805d_job.json)的固定参数调用。前者不把旧2435场的独立材料源用作当前2447场证据；后者只复制原rules.json。两者不重算已完成场。在工程目录重放30°单井数表：

```bash
node scripts/receive_a30_M13_measured_minimum_and_adjacent_M11_observables_4f20805d.mjs .
```

[输入参数](parameters/a30_M13_measured_minimum_and_adjacent_M11_observables_4f20805d.json)逐件固定原字节、SHA和提交；[输出](results/source_receipts/a30_M13_measured_minimum_and_adjacent_M11_observables_4f20805d.json)为2852字节，SHA `ef6b50500a29b37d27aa909d7c41b5cbd2a54129743bed108cd5cf6db07ab09d`，已逐字重放。

### 第318批当前2447场

[单项任务](parameters/contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d_job.json)固定全部命令参数；[输入登记](parameters/contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d.json)绑定原305档、317实端、旧天然材料frame及三个运算脚本。入口SHA `2837951e4a0758fec9844ce1162eb3094686a9a33e671e9ccb6bbb6d789df104`，参数SHA `d9fc9698a246b98e733fe6cb101588aeebb6446a0f43a08621bd64b681f7124f`。运行由现有Actions提供`{cache}/{grid}/{out}`路径并持续保存实际材料块游标。复用的完整G5/4096梯度raw SHA为`203dfd04577939c2df8f877cad92e95e31b2adf61d076b5cb428b191a48aeda3`，先验比较必须确认材料遍历次数未增加；两新积分规则和角面网在相同x、d上实算，校正后不得把旧场标志转给新场。

### 第319批原任务修复

0.4 mm软指自由270°沿用第318批同一[参数](parameters/contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d.json)与[作业](parameters/contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d_job.json)。唯一入口修订为峰窗模块延后导入，使原冻结模型身份检查先执行；脚本17355字节、SHA `4f471905b9056a945a850db1068d1871c5663e1326fa0f1648d3f908261cc98c`。本轮不使用318的空数值输出作恢复状态，仍使用原305已完成2218块、实端和九个材料frame；各物理门、坐标、指簧、独立规则与面网不变。

0.8 mm固定／自由80°由[纯回读任务](parameters/read_H080_fixed_free_80_after_the_measured_75_and_the_saved_same_control_search_4f20805d_job.json)执行，入口9046字节、SHA `6b990ab3b3d3a181897b607ca4530f0a50c54d846884e51b8472505e6f9ae2f5`，参数1274字节、SHA `58e0a30ae41350c02d58fa8d8a0743d10e086cbf60cc4b6af61a2c70a541a8d9`。官方档16026108536固定为501125字节及SHA `6ba8b324f95462fbbc3a13a2b780d2c9327a787085ab3343fd52e1053fa43d5d`。读者逐节点核原16控制与80°候选，实际17节点才报受理；另项发布诊断失败不阻止科学摘要。

### 第320批

[规则原档回读任务](parameters/read_original_round97_rules_pull_record_from_completed_archive_4f20805d_job.json)只复制原第97次双仓pull记录，没有新clone或力学积分。历史[第11节原数据入口](notes/section11_sources_4f20805d.md)的每节指向提交`5db3f084c5a83e0425fc153b7729ba7e2796c297`中的原文，完整SHA `99e76ce3c41f418d37ad84bc96b70e6221e4ca4e37f52aca0dd772810ca74be1`，各分段包含原换行。

### 第321批原模型身份修复

80°纯读沿用319的计划SHA `58e0a30ae41350c02d58fa8d8a0743d10e086cbf60cc4b6af61a2c70a541a8d9`与同一job。修订脚本9504字节，SHA `93d45b40e27baf48bbaee4d70aea5d6f8e17addfe2c8a4a928e4a3c3767302ad`；按原ZIP中的模型数字类型生成材料owner，并要求前后owner一致及每个原NPZ的owner、x、raw梯度和尺寸正确。登记副本仍逐值比较，不用其重编码字节代替原模型身份。

### 第322批原270°停点

按[回读参数](parameters/read_H080_soft_free_270_actual_material_progress_after_the_five_field_3744_tile_checkpoint_4f20805d.json)及[作业](parameters/read_H080_soft_free_270_actual_material_progress_after_the_five_field_3744_tile_checkpoint_4f20805d_job.json)调用。入口10552字节，SHA `23c5180bd386458e23227050fa58052a3ab122feebef96d199bd1b3199f9e90c`；参数959字节，SHA `d1e96ac53649e5e0888c2f3cdbfe49d45bdb3343175f8a4c4467b4787386da9d`。先原样保存`retained_270_source_stop.json`，再核五场父指针、算子、材料frame、数组及真实游标。若场已移动，旧五场和当前指针分别列出；当前驻定只接受当前原位移、两指行程、原终态与五力向量共同通过的结果。

### 600控制载荷库存

在工程目录执行`node scripts/receive_sixteen_grip_load_bounds_with_actual_600_controls_4f20805d.mjs .`。入口7453字节，SHA `d4dd60e13e137b37ca967f47585777c54be29f9bd3bf7684728085fb555d6348`；[参数](parameters/sixteen_grip_load_bounds_with_actual_600_controls_4f20805d.json)1924字节、SHA `ac5b4dd14610e1d2ca73b7792c21daa1ba0ce431ae5d0beebe4481aca9b63499`，固定599底表、75°前驱、80°原实测及321运行清单四原件。接收器核17控制的原父链、材料梯度和余力，逐侧比较70／75／80°；[输出](results/source_receipts/sixteen_grip_load_bounds_with_actual_600_controls_4f20805d.json)5531字节、SHA `c6c9cb5ecd7a0fbea14ed5b8af46e3c29e84c689a1287a59c21517c4dc9c4e21`，已逐字重放。完整16案由599原表的15个未改工况与新表`updated_case`重建；2个整圈、14个前缀，局部卸载和松手不计入该首圈控制库存。

### 第323批两邻角

[固定输入](parameters/read_H020_fixed_sync_275_and_local_unloading_265_from_the_same_measured_270_field_4f20805d.json)1871字节、SHA `2e5932200ec1ab3316bbfce7babfeb9e1cef7e81e5035d89e85e79ba170ae722`；入口12069字节、SHA `c7345040fcbaa6a3e919e320398973e6ff525e6c44094eaffca736599cb270e9`。按[作业](parameters/read_H020_fixed_sync_275_and_local_unloading_265_from_the_same_measured_270_field_4f20805d_job.json)原命令运行。原270°模型的数值类型、A／W、逐角theta.hex及罚256构成各自operator；三个实际端点的位移、零指移、原NPZ和五力逐签核验，G3/512、G5/256各保留实际驻定真假及余力。不新增平衡或材料积分。

### 第324批当前2752游标

[入口](scripts/contact_H080_soft_free270_from_the_changed_field_and_2752_complete_material_tiles_4f20805d.py)7865字节，SHA `4efd6daf8146277ca66e5a70198e81a8e9ecc4ffb209746997a992fdcafa3b16`；[参数](parameters/contact_H080_soft_free270_from_the_changed_field_and_2752_complete_material_tiles_4f20805d.json)1946字节、SHA `888226c73136fb1a433d71f071edc30684696ec92a20b231a26dce7a1007d94d`。按照[原命令](parameters/contact_H080_soft_free270_from_the_changed_field_and_2752_complete_material_tiles_4f20805d_job.json)启动，270分钟、每片2环及kernel-cache-mib 14000均沿原305。先由322原读者重放原ZIP中两组与当前指针，再直接调用原continue_material；不经过原305入口写死的旧场3744检查。当前x、d、端NPZ、raw梯度、W、五试场及六累计数组须各自一致。该组实际循环从2752开始至4436；已成旧组不增加材料遍历。

### 第325批两份原档

105°入口11742字节，SHA `333503b903be3917a68545957a14ad9bcaa3927f8bd814adfb387591ad78014d`；[参数](parameters/read_H040_fixed_sync_return105_actual_positive_source_correction_and_material_cursors_4f20805d.json)992字节、SHA `6282b96de3a339157abe682285d30472efdd62f39a1b1fb336fa8989a6051d90`。按其[作业](parameters/read_H040_fixed_sync_return105_actual_positive_source_correction_and_material_cursors_4f20805d_job.json)执行；接受NPZ的657坐标／650允许分量、两独立材料源、两阶和每个材料场各自的进度均须原签一致。

M17入口11028字节、SHA `6f4d92b453d37b06e6e57f757ee63cb5c6067f88d06ac5a32f562cf84fa536f4`；[参数](parameters/read_a90_M17_same_thickness_connected_roots_and_measured_signed_barrier_4f20805d.json)1180字节、SHA `ce6f16adaf0acd69e9b3d07dd4bccdee180c9fdc5a0fb13e64272ce370e7bd95`。按[作业](parameters/read_a90_M17_same_thickness_connected_roots_and_measured_signed_barrier_4f20805d_job.json)执行，原下载器每4 MiB流式核完整ZIP字节与SHA；只读所需小角色与状态，分别核原分块指纹，不展开大矩阵。M17共6864坐标、6856固定截面方向，原M15为6084／6076；共同负母场、两条原连续支、余力、曲率与双源签均通过才接收同厚净垒。

### 第326批最小续算与原档读取

[contact_H040_fixed_sync_return105_from_measured_positive_material_trials_and_the_1722_tile_cursor_4f20805d](scripts/contact_H040_fixed_sync_return105_from_measured_positive_material_trials_and_the_1722_tile_cursor_4f20805d.py) 10450字节，SHA `49293d2b7330d73ad6076d4d8cfe0f47f5e9b97c268ff5dcaa46ccb0e80b3fb4`；[固定参数](parameters/contact_H040_fixed_sync_return105_from_measured_positive_material_trials_and_the_1722_tile_cursor_4f20805d.json) 1396字节，SHA `2f7f41bc11973b5985c243fd6de0804870bdfd134ddb6ee56a0399182b72156f`。按[单项原命令](parameters/contact_H040_fixed_sync_return105_from_measured_positive_material_trials_and_the_1722_tile_cursor_4f20805d_job.json)运行。

[read_H060_fixed_free80_saved_8192_field_and_material_trials_after_its_4197_correction_4f20805d](scripts/read_H060_fixed_free80_saved_8192_field_and_material_trials_after_its_4197_correction_4f20805d.py) 11177字节，SHA `4b829a0eb3570dd8859a8a81a70374b19995757779a8fb0f2a7d02fdd5dd726b`；[固定参数](parameters/read_H060_fixed_free80_saved_8192_field_and_material_trials_after_its_4197_correction_4f20805d.json) 1025字节，SHA `42675462e99e48ed2ce9e0a9a8e838dd27ad30c792b69fbcc89327377becca1e`。按[单项原命令](parameters/read_H060_fixed_free80_saved_8192_field_and_material_trials_after_its_4197_correction_4f20805d_job.json)运行。

[fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d](scripts/fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d.py) 8334字节，SHA `1b063193cce525b679c7106206599fa072d1a0ab66e5261c5cd40dea3fbbe53a`；[固定参数](parameters/fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d.json) 1606字节，SHA `5376103d3e13a25d7909e1ef54951876ac851bfa57ccc68a7ea91835eab41b8f`。按[单项原命令](parameters/fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d_job.json)运行。

H4只恢复原签名material_fields，前8完整试步加载原能／梯度，第9场从1722接至2218；新长度用完整N·mm势能、允许坐标梯度与原方向求值，最终仍由实际Armijo决定。M17保持原K65/M17、6864坐标／6856截面，原native框架、分块shape/dtype和SHA逐项复核；已受井直接读原G5状态，鞍G3从155接至328。H6读取原296与307两档，各自只接受原owner、x/d、实际field和判决相符的数据，不新增80°积分。

### 0.2 mm固定同步三点确定性小表

在工程目录执行`node scripts/receive_H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.mjs .`。[入口](scripts/receive_H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.mjs)10506字节，SHA `3377fe488e0db0a69e8726a34b045ef873e6bf5c859012c7ee84bdc52b31981e`；[参数](parameters/H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.json)868字节、SHA `d8e7dc2ef38cc55c8e6c0696e7a860a2dee3ed24d3fc1236750a40b36dd3dde7`。两个原件各自固定完整SHA、字节及提交；[结果](results/source_receipts/H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.json)16157字节、SHA `8b016041d6b093106fa6ad87a1ecea265dfea92c6559374aa9f130a51abaf465`，根与独立复核均逐字重放一致。同场材料源、面网、罚参数和混合粗细历程差分别列出。

### 第327批

[入口](scripts/read_H040_fixed_sync_return105_actual_stop_and_material_field_changes_after_tile_1722_4f20805d.py) 7787字节，SHA `aab24adb3512f240e1607736c89bd824f920297602906a1f11a03a2e3410e6ba`；[参数](parameters/read_H040_fixed_sync_return105_actual_stop_and_material_field_changes_after_tile_1722_4f20805d.json) SHA `322b25a8b72c67a4bbdb5968016365a8f9178b4026578396b60cb737dca55f8f`。按[登记命令](parameters/read_H040_fixed_sync_return105_actual_stop_and_material_field_changes_after_tile_1722_4f20805d_job.json)执行。

[入口](scripts/contact_H060_fixed_free80_from_the_rejected_full_step_and_2373_half_step_tiles_4f20805d.py) 18220字节，SHA `f26afa420f2907f64202961562e88b11c1dcb1d7e9bbd9bc851decc721667ae8`；[参数](parameters/contact_H060_fixed_free80_from_the_rejected_full_step_and_2373_half_step_tiles_4f20805d.json) SHA `639d5c4dcc8bf164aad58cd637c5f277e2a10feb4292a88245c4320c9753a234`。按[登记命令](parameters/contact_H060_fixed_free80_from_the_rejected_full_step_and_2373_half_step_tiles_4f20805d_job.json)执行。

H4先保存真实stop，即使后续字段核验失败也保留已读结果。H6先核326原运行清单、7个原成员、当前场和两试步；完整全步只读，半步从2373接续。新方向与旧方向使用各自的x/d、父场、方向与材料缓存身份；能量和梯度均按N·mm判步。壳模型冻结后才导入存取器，原模型、指距、物理维数和2×10⁻⁵门不变。


### 延续328：五个实际停止档和同650空间的材料校正

当前派发参数为`parameters/extension_jobs_4f20805d.json`。下列两个job沿用原工作流的缓存、源恢复、数组归档和小结果发布。纯读只下载参数登记的五个官方ZIP，核完整ZIP及原成员身份，输出`actual_H040_free75_material_state.json`、`actual_H020_free295_material_state.json`、`actual_H080_free50_material_state.json`、`actual_H080_soft90_material_state.json`、`actual_H080_sync310_material_state.json`；每案的已接受场和未完试步分开记录。

```sh
python scripts/read_five_held_fields_and_their_saved_material_source_cursors_4f20805d.py --plan parameters/read_five_held_fields_and_their_saved_material_source_cursors_4f20805d.json --plan-sha256 9f6408046eead6a5b7e8640ba1bf04f24720d1089e3c82d7a3889892e5475dc6 --grid-dir work/328-read-grid --out work/328-read-output
python scripts/contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d.py --plan parameters/contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d.json --plan-sha256 35addb44412309b264bc3ec4b7b438e8133a87b9e6b876ae056382fb216c1bdc --cache work/328-cache --grid-dir work/328-correct-grid --out work/328-correct-output --tile-rings 4 --minutes 270
```

物理入口首先核327真实停止记录和326入口签名，恢复306原63件材料积分。九个旧试步若逐字匹配，继续原未完成试步；若不匹配，保留旧件，从原已接受坐标、完整正权8阶梯度和能量生成新的同空间下降方向。新方向与试步在`return105_direction_history/`写入完整坐标、亲本、payload和实际势差，之后的恢复不能仅凭试步编号替代这些身份。原7行、657壳坐标／650允许方向、固定零指移、2×10⁻⁵驻定门及2%相邻门均未改变。大数组留官方存档，重放脚本与哈希留仓库。


### 第329批：五个原材料搜索的续算

三正权案共用[入口](scripts/contact_continue_three_held_fields_from_their_measured_positive_material_trials_4f20805d.py)，15498字节、SHA `aa4f764c518614bbf3b23dcd74af9ef8f0bf8e84a4f1e69c88514c69908e5a6b`；295°与返310°共用[入口](scripts/contact_continue_measured_295_and_return310_material_searches_in_their_held_spaces_4f20805d.py)，24163字节、SHA `ab27f4b180111cee50eedac8d433f72e7fbb514bcb7505b89fbeb3fd784884f4`。从工程目录按下列五个登记job的`script`与`args`运行；`{task}`替换为工程目录，`{cache}`、`{grid}`、`{out}`分别替换为不同工作目录。

- [0.4 mm固定自由75°](parameters/contact_H040_free75_continue_its_measured_positive_material_trial_4f20805d_job.json)：参数1092字节，SHA `5b98c415fa503d9aa32755323180b559dc41e738255713a4836a67fada494bda`。
- [0.8 mm软指同步90°](parameters/contact_H080_soft90_continue_its_measured_positive_material_trial_4f20805d_job.json)：参数1092字节，SHA `171b3f0122d2af8e5956bb0ad60c9bf45385be0ac18df2bdc28a700d82bfb53c`。
- [0.8 mm固定自由50°](parameters/contact_H080_free50_continue_its_measured_positive_material_trial_4f20805d_job.json)：参数1092字节，SHA `bad33e7d0761658da60d448db788672998f15975d1ee11f78240b4d587b82382`。
- [0.2 mm软指自由295°](parameters/contact_H020_soft_free295_from_the_accepted_short_step_and_measured_trial_groups_4f20805d_job.json)：参数648字节，SHA `ab4c16ad2590148d528a7f0083f862186d7443ab2f46e2fc5fb7397d17eefd46`。
- [0.8 mm固定同步返310°](parameters/contact_H080_fixed_sync_return310_from_the_saved_3599_direction_and_1815_tiles_4f20805d_job.json)：参数648字节，SHA `0a50cf4713989b141e941e158bcdf2e9687a93c5d168d6394eae0f0cd6502957`。

各计划绑定328原实件、整ZIP和原生产入口。恢复时逐字段重读实件，核各自x/d、允许方向、原梯度与已受割线；不能重现的旧试步保持原样，不将其部分积分挪给新坐标。三正权案的新坐标和方向存`held_material_search/`；另两案存`material_search_after_measured_trials/`。295°完整组从done=total读取，不重复积分；剩128块若已在实测有效尺度之外，改开有独立身份的更短组。310°恢复原实际方向后补403块。新受理场的独立材料源和面网仍按原接口计算，各量逐项报告精度。大数组只留运行归档并登记哈希。


### 第330批：30°M13同厚双根的接收

[入口](scripts/read_a30_K81_M13_saddle_and_same_thickness_signed_pair_after_the_independent_continuation_4f20805d.py)6910字节，SHA `f37b754239abd701100298f92ac018e1ddea9d464643b4acfa082b964ad40c80`；[参数](parameters/read_a30_K81_M13_saddle_and_same_thickness_signed_pair_after_the_independent_continuation_4f20805d.json)1663字节、SHA `be835ea5fa3f5473a9883c5ec5e827265355e8904f4cb681b817122789b0a158`。按[登记命令](parameters/read_a30_K81_M13_saddle_and_same_thickness_signed_pair_after_the_independent_continuation_4f20805d_job.json)执行。原鞍ZIP绑定#305的head38978f632d3f3aea9152fd4a1dc0b4b10e97012d，原井取316的3303字节小件及其原读档。源、父场、截面、符号均从原登记逐项核对；同源净、膜、弯差和相邻M11→M13使用同一h，近零差列绝对值。输出`a30_K81_M13_same_thickness_saddle_and_signed_pair_at_00365.json`，没有新增材料积分或平衡求解。


### 第331批原规则拉取

继续使用`scripts/rules_pull_private_sparse_index_4f20805d.py`（5128字节，SHA `b815923d1b64a96b2d15e56ee15005c1ae2629fed1610de4f973d5d34cbd52f0`）。其单项原命令为`python scripts/rules_pull_private_sparse_index_4f20805d.py --work work/rules-checkout --out work/rules.json`；凭据仍只经现有工作流的进程环境与git命令传入。新独立运行不重派已启动的科学任务。


### 第332批：30°原鞍支第三截面

[入口](scripts/fold_a30_K81_M13_saddle_from_39_G3_blocks_on_the_third_measured_section_4f20805d.py)8483字节、SHA `34f7bd2fb4024df9907e00f0286999cb35712e28db984275e73194559e6b84f3`；[参数](parameters/fold_a30_K81_M13_saddle_from_39_G3_blocks_on_the_third_measured_section_4f20805d.json)922字节、SHA `81a1bdbea5d5e3c5c39449d0951dc9a5517745ccac398f1309e791f71e2cbdd9`。按[登记job](parameters/fold_a30_K81_M13_saddle_from_39_G3_blocks_on_the_third_measured_section_4f20805d_job.json)运行。完整官方ZIP及330小进度均先验签；恢复共同负母、两已受截面的G3/G5六个来源，再恢复第三G3实际父态与39个原块。原归档核验恢复后释放ZIP。沿原292求根流程仅执行鞍支，已受井由316原件引用；完成后才按各源鞍减井给净、膜和弯差。`restored_third_M13_saddle_section.json`登记此次实际恢复成员集和第三点游标。大数组继续只归档、仓库保生成器与哈希。


### 第333批两项独立入口

[H6原窗纯读](scripts/read_H060_fixed_free_4131_measured_controls_toward_120_after_its_105_degree_field_4f20805d.py)9165字节、SHA `5c85248ce43f141fe43a11138326b55b05ec6d02b8967ec9c729846f27011bff`；[参数](parameters/read_H060_fixed_free_4131_measured_controls_toward_120_after_its_105_degree_field_4f20805d.json)1808字节、SHA `3859f54798e5b0e4e2bdb8bf59ffc8c24dd84f198ceb0f3e5c30e3febcb94938`。按[原命令](parameters/read_H060_fixed_free_4131_measured_controls_toward_120_after_its_105_degree_field_4f20805d_job.json)执行，绑定原314 head `5a939021cd6c4c6e7e87852f369f68798180bff6`及原313的实际105°字段；各新控制及余候选从原指针读回，保留模型中实际JSON数值类型，未重编码已有状态身份。

[M15框架](scripts/fold_a30_K81_M15_native_frame_and_embedded_material_border_4f20805d.py)5573字节、SHA `b8d32063f1f965c6fc65795a2259191cc29f5b294f2c730a4cc372397e36f3c8`；[共母入口](scripts/fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d.py)10996字节、SHA `ac7ec1c28249218bf4197965c283ac7de05818141c990a8aa6926e8a59439792`；[参数](parameters/fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d.json)2713字节、SHA `902037ceb5b91d810f6a1b1437f4b2459ee462861c6a49d0476d45167b6833e7`。按[登记命令](parameters/fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d_job.json)运行。旧M13负母的实际328／556材料块、x、g、H、D/L各自绑定原SHA；新H0沿原30°参考厚度.05，求解物理厚度始终.00365。受理后`a30_K81_M15_measured_common_negative_section.json`登记共母、原天然框索引与已求幅值导数，`common_M15_relaxed_amplitude_derivative.npz`只进归档，后继两角色复用。未完成时按自身实际游标续算。


### 第334批：603控制与同母125°

在工程目录执行`node scripts/receive_sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.mjs .`。[入口](scripts/receive_sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.mjs)8784字节，SHA `5d4ae7614d10e31bbce5d05e790a407fc05b9a4b2e3891b79f4e724666f4ace2`；[参数](parameters/sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.json)1965字节，SHA `2b6c098188ab6a927762a66fdb60152c9178f0dc165f9a19d96405a73e0d4761`。五原件按提交、字节、SHA固定，重放[10484字节结果](results/source_receipts/sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.json)，SHA `4016c839334f7775711b0e702191b4ec297a6853ccee69c40634ee1ccedf84f4`。三源余力和逐量源／面网比较的原件身份分别列出。

[125°入口](scripts/contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d.py)8346字节、SHA `d46e96a166f7177e3b0bffffe17f4ec6fc4bfadea2e86d3c669d86e679fd87f9`；[固定参数](parameters/contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d.json)5180字节、SHA `0305b898ac5223739b1edb00f4b0b7ea6e7bf4ac7ea2f41613bac43aaa9245aa`。按[原作业命令](parameters/contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d_job.json)运行。沿原25节点和4131／4125位移空间、六刚体条件、固定零指移，从实际120°只接至索引25；原G5末梯度和各前驱均验签。先保存`H060_110_115_120_original_material_and_surface_differences.json`，零新材料积分摘录三点原两源、两面网逐量差与异常。125°未受理时只保留其真实候选和游标，不增加正式库存。
