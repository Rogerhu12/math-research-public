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

### 第286批：H010/60两个实际驻点及剩余完整源

正式接收器从本工程目录读参数及逐签原件，向标准输出写JSON：

```sh
node scripts/receive_H010_fixed60_two_measured_peak_fields_and_third_control_partial_source_4f20805d.mjs .
```

原六控制只将i0/i4列为本次实际双源驻点；i3当前468/556块G5与原i2/i5/i24状态逐项保留，原i12直接沿用。复现脚本还对done数组的小端int64完整序列哈希核验，部分积分不是完整结果。

| 本批必要动作 | 稳定单项参数 |
|---|---|
| 仅读已完成的H040/H080两中间场原档 | [两个原场的小表接收](parameters/read_H040_H080_actual_3009_intermediate_responses_on_30_degree_peak_fields_4f20805d_job.json) |
| H010、60°i3只补原81步场剩余88块G5 | [原块游标接续](parameters/amplitude_H010_fixed60_third_control_from_its_468_measured_G5_blocks_4f20805d_job.json) |
| H010、60°已驻i0/i4各自3009中间层 | [两实际端点的中间层](parameters/amplitude_H010_fixed60_full_and_fourth_controls_at_the_intermediate_material_level_4f20805d_job.json) |

完整argv、最终脚本SHA、原参数SHA及所有原件见 `results/source_receipts/public_batch_286_sources_4f20805d.json`。两个中间场只取原六行中的行0与行3，即控制i0和i4。固定角是60°，材料终场与梯度的物理维数仍是3045，新的位移空间为3009；两种数字含义分别校验。原档纯读不产生新积分、平衡或握持主路径节点。


### 第287批：受持表面峰、90°零端及两个原档

两个正式接收器均接显式参数文件，向标准输出写JSON。在工程目录执行：

```sh
node scripts/receive_contact_H040_fixed_sync_return105_measured_644_field_and_two_surface_peaks_4f20805d.mjs parameters/receive_contact_H040_fixed_sync_return105_measured_644_field_and_two_surface_peaks_4f20805d.json
node scripts/receive_H020_fixed90_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d.mjs parameters/H020_fixed90_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d.json
```

四个单项入口如下，完整argv及脚本、参数、原件SHA见 `results/source_receipts/public_batch_287_sources_4f20805d.json`。

| 必要动作 | 稳定作业参数 |
|---|---|
| 只读H060的45/60/90满幅原当前场与源 | [三原场接收](parameters/read_H060_actual_full_amplitude_material_fields_at_45_60_and_90_degrees_4f20805d_job.json) |
| 只读H020/60已完成的3009满幅 | [同控原中间场](parameters/read_H020_fixed60_actual_full_endpoint_at_3009_material_coordinates_4f20805d_job.json) |
| H080去50°原窄窗与独立源，改正模块载入顺序 | [冻结原物理后再建窗口](parameters/contact_H080_fixed_free50_quarter_radius_sources_after_freezing_the_actual_shell_4f20805d_job.json) |
| H020/90只续原满幅第80步 | [原满幅当前场接续](parameters/amplitude_H020_fixed90_full_endpoint_from_its_measured_80th_field_4f20805d_job.json) |

H020/60纯读核signature([intermediate_identity,0])、两个原源银行行0、3009当前x/g与完整源逐块计数，并把六个末级比较值绑定到已受3045第81步正式表。H060三个满幅按各自原45/60/90键读取完整或未完状态。纯读不补算材料源，不将部分游标改记为驻点。H080仍由原冻结模型的强实现检查决定身份是否一致，未放宽旧窗口或自然矩阵的恢复校验。


### 第288批：实际中间场、薄壁分量峰与三个原档

在工程目录执行以下两个正式接收器。均接显式参数文件，按不可变提交、字节数和SHA读取原件，再向标准输出写JSON；两者不新增平衡或材料积分。

```sh
node scripts/receive_H040_H080_two_measured_30_degree_intermediate_surface_peaks_4f20805d.mjs parameters/H040_H080_two_measured_30_degree_intermediate_surface_peaks_4f20805d.json
node scripts/receive_H010_fixed30_two_measured_interior_component_peaks_at_controls_four_and_five_4f20805d.mjs parameters/H010_fixed30_two_measured_interior_component_peaks_at_controls_four_and_five_4f20805d.json
```

| 必要动作 | 稳定作业参数 |
|---|---|
| 只读H060软指自由110°后的原115°、120°实际状态 | [原两实控接收](parameters/read_H060_soft_free_two_measured_controls_after_110_degrees_4f20805d_job.json) |
| 只读H010/90原续算三场及完整或部分源 | [原场与源游标](parameters/read_H010_fixed90_resumed_peak_fields_and_source_cursors_4f20805d_job.json) |
| 只读H020/30 i4与i11两个已成3009场 | [两份原中间场](parameters/read_H020_fixed30_two_measured_3009_fields_at_fourth_and_eleventh_controls_4f20805d_job.json) |
| H040固定同步返105°实际两面峰的六曲率方向及独立源 | [原半径的主曲率方向](parameters/contact_H040_fixed_sync_return105_curvature_directions_at_two_measured_faces_4f20805d_job.json) |
| H010/30仅i4、i5的3009中间位移空间 | [两个原控制的中间层](parameters/amplitude_H010_fixed30_fourth_and_fifth_controls_on_the_intermediate_material_space_4f20805d_job.json) |

完整argv、脚本SHA、计划SHA与原归档身份见 `results/source_receipts/public_batch_288_sources_4f20805d.json`。H020的两个纯读各自保留原工作脚本、原signature([identity,index])、本厚自然矩阵、当前3009系数/梯度和328/556块源；两例不得互换行或自然参考。H010/30的两个中间场使用原2985场加24个零，同点完整3045梯度只截取前3009项，旧3045驻点只作末级相邻比较。

H040两面峰分别从外面最压及内面最拉应变张量提取主方向，经原度量白化矩阵及负肩坐标符号变换到窗口坐标。二次项系数为(nx²,2nxny,ny²)，不依赖特征向量正负号。每个原窗口半径保持.76781 mm，不缩至小于当前角向采样尺度；原模型冻结后才载入扩展窗口。六新增初系数均为零，保持原651物理/644允许坐标场，扩展后为657/650；各自源与空间轴分别核验。


90°第二个正厚度原档的单项入口为 [原M13井与实际鞍](parameters/read_a90_M13_second_wall_saddle_after_its_measured_537_G5_sources_4f20805d_job.json)。它保留原井、原537/556块接续身份和同一母场，只有实际鞍根及其全部数值验收成立才输出两厚度净垒。外层状态字尚未来得及写入时，读取已存在的完整受理根；括区、切线正负、截面维数、源父场和分能仍按原规则检查。此项只读原3.28 GB归档，主树只接收小结果及其来源。


### 第289批：已测端点、两正厚度井鞍与原场续算

在本工程目录执行五个正式接收器，均向标准输出写小JSON，原件按计划给出的提交、字节数与SHA校验。第二、第五项接工程目录，其余接显式参数文件：

```sh
node scripts/receive_H010_fixed60_zero_endpoint_from_measured_terminal_connections_and_the_90_degree_fine_field_4f20805d.mjs parameters/H010_fixed60_zero_endpoint_from_measured_terminal_connections_and_the_90_degree_fine_field_4f20805d.json
node scripts/receive_H060_fixed45_measured_full_amplitude_and_60_90_original_source_states_4f20805d.mjs .
node scripts/receive_a90_M13_two_positive_thicknesses_actual_connected_barriers_and_normalized_change_4f20805d.mjs parameters/a90_M13_two_positive_thicknesses_actual_connected_barriers_and_normalized_change_4f20805d.json
node scripts/receive_contact_H060_soft_free_actual_115_and_120_and_competing_negative_torque_4f20805d.mjs parameters/contact_H060_soft_free_actual_115_and_120_and_competing_negative_torque_4f20805d.json
node scripts/receive_sixteen_grip_load_bounds_with_actual_572_controls_4f20805d.mjs .
```

| 必要动作 | 稳定作业参数 |
|---|---|
| 只读#266三条原握持路径及#265 H060/80的4197场、8192源游标 | [四个原档](parameters/read_three_266_held_paths_and_H060_4197_independent_source_state_4f20805d_job.json) |
| 只读H010/45原满幅与i4两个3009场 | [两原中间场](parameters/read_H010_fixed45_full_and_fourth_controls_in_the_measured_intermediate_material_space_4f20805d_job.json) |
| 只读H010/60 i3完整接续源及H020/45原3009满幅 | [两独立原档](parameters/read_H010_fixed60_third_resumed_source_and_H020_fixed45_full_intermediate_field_4f20805d_job.json) |
| H020/60只续满幅3009实际第80步 | [原80步中间场](parameters/amplitude_H020_fixed60_full_intermediate_field_after_its_eightieth_measured_iterate_4f20805d_job.json) |
| H060/60只续满幅3045实际第80步 | [原80步满幅场](parameters/amplitude_H060_fixed60_full_endpoint_from_actual_80th_material_field_4f20805d_job.json) |
| H060/90从自己的完整原初场双源开始 | [原90°完整源场](parameters/amplitude_H060_fixed90_full_endpoint_from_original_complete_material_sources_4f20805d_job.json) |

六项入口的完整argv与源SHA见[第289批来源](results/source_receipts/public_batch_289_launch_sources_4f20805d.json)；本次接入的正式数表、生成器和参数见[第292批来源](results/source_receipts/public_batch_292_sources_4f20805d.json)。三纯读不新增材料积分、平衡或主路径点。三续项保留各自原位移场、梯度、自然矩阵、原8条约束、完整源与历史；每次线性求解最多24次Hessian向量作用，原.25线性残差阈值、非线性余力门和线搜索不改。H060两个任务都保存45/60/90原银行三行，只进入自己的选定角；已受45°第61步不重算。不得用未登记的后续档案覆盖参数指定的原当前场，也不以第二次调用静默从早期场重新开始。

两个正厚度的接收器直接用各自受理井、鞍的G3/G5膜能与弯能计算差，验证各自连到同一原M13截面及括区，按h³计算相应等距族弯曲垒，并报告实际割线与局部包络导数。原M13→M15未通过状态继续保留到真实相邻根被读取；没有增加M11的60°或全部厚度全曲线求解。

### 第289–291批的稳定版本与普通接收

复现第289批六个源任务时，使用[原主提交58d25063](https://github.com/Rogerhu12/math-research-public/commit/58d2506355eabdf61d6a492262601e5396ac098e)和上表的六份稳定参数。第290批两个原档任务见[5d5187bb的作业清单](https://github.com/Rogerhu12/math-research-public/blob/5d5187bbee108e53d94ad1af11b1c2f73f5e0ced/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/parameters/extension_jobs_4f20805d.json)；第291批12项入口见[bd6a67aa的作业清单](https://github.com/Rogerhu12/math-research-public/blob/bd6a67aac107e47c44a49afb82fae3656e6fe849/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/parameters/extension_jobs_4f20805d.json)。按选定稳定作业的脚本、原计划及源SHA恢复。数值接收取官方原档中逐成员验证的结果，保留普通小JSON；第291批尝试的编码日志中继未用于科学数表。[实际运行与两仓刷新](RUN_LOG.md#第289291批的实际启动与规则更新)

### 第293批：六个新增控制与原中级续算

在工程目录执行三份正式小表接收器：

```sh
node scripts/receive_contact_H020_H040_four_actual_269_271_274_held_path_extensions_4f20805d.mjs parameters/receive_contact_H020_H040_four_actual_269_271_274_held_path_extensions_4f20805d.json
node scripts/receive_sixteen_grip_load_bounds_with_actual_578_controls_4f20805d.mjs .
node scripts/receive_H010_fixed60_two_actual_intermediate_iterates_and_the_stationary_fine_fields_4f20805d.mjs .
```

578库存精确引用本次四案原小表和第292批已发布的572紧凑数表；旧115°／120°软指自由源文件保持其原字节，不能另行重排后代入旧签参数。中级3009场与既有3045细端分别读取，缺当前G5时相邻结果为null。

| 任务 | 稳定参数 |
|---|---|
| H040软指同步只续实际105°后两控至115° | [105°原前驱与110°候选](parameters/contact_H040_soft_sync_from_actual_105_and_110_candidate_through_115_4f20805d_job.json) |
| H060固定同步原115°–125°窗口纯读取 | [已成归档](parameters/read_H060_fixed_sync_actual_torque_window_from_110_through_125_4f20805d_job.json) |
| H010低井4035与H080正幅原场纯读取 | [同案原档恢复](parameters/read_H010_4035_and_H080_positive_from_their_measured_material_source_records_4f20805d_job.json) |
| H060固定60°满幅续场纯读取 | [各自原材料源](parameters/read_H060_resumed_full_amplitude_from_its_original_material_source_fields_4f20805d_job.json) |
| H010固定60°两个实际80步中级场续算 | [原场和24次作用](parameters/amplitude_H010_fixed60_two_intermediate_fields_from_their_own_eightieth_iterates_4f20805d_job.json) |

全部argv、生成器、参数和逐文件SHA见[第293批来源](results/source_receipts/public_batch_293_sources_4f20805d.json)。纯读取不重新做材料积分或平衡；求解保留原物理模型、接触与2%门。

### 593个实际握持控制及新增材料空间比较

以下在本工程目录执行，只从已保存原数重建小表。接收器先验证每份原件的字节数与SHA；本地原件缺失时按登记的原提交读取。中间588表只用于恢复原接收链，不另提交一份重复库存。

```sh
node scripts/receive_contact_three_266_actual_held_path_extensions_from_published_numerical_members_4f20805d.mjs parameters/contact_three_266_actual_held_path_extensions_from_published_numerical_members_4f20805d.json > results/source_receipts/contact_three_266_actual_held_path_extensions_from_published_numerical_members_4f20805d.json
node scripts/receive_sixteen_grip_load_bounds_with_actual_590_controls_4f20805d.mjs . 588 > results/source_receipts/sixteen_grip_load_bounds_with_actual_588_controls_4f20805d.json
node scripts/receive_contact_H060_fixed_sync_actual_negative_torques_at_115_and_120_4f20805d.mjs parameters/contact_H060_fixed_sync_actual_negative_torques_at_115_and_120_4f20805d.json > results/source_receipts/contact_H060_fixed_sync_actual_negative_torques_at_115_and_120_4f20805d.json
node scripts/receive_sixteen_grip_load_bounds_with_actual_590_controls_4f20805d.mjs . > results/source_receipts/sixteen_grip_load_bounds_with_actual_590_controls_4f20805d.json
node scripts/receive_contact_H060_fixed_free_actual_95_and_100_from_4131_held_path_4f20805d.mjs parameters/receive_contact_H060_fixed_free_actual_95_and_100_from_4131_held_path_4f20805d.json > results/source_receipts/contact_H060_fixed_free_actual_95_and_100_from_4131_held_path_4f20805d.json
node scripts/receive_contact_H060_fixed_sync_actual_125_and_negative_torque_peak_at_120_4f20805d.mjs parameters/receive_contact_H060_fixed_sync_actual_125_and_negative_torque_peak_at_120_4f20805d.json > results/source_receipts/contact_H060_fixed_sync_actual_125_and_negative_torque_peak_at_120_4f20805d.json
node scripts/receive_sixteen_grip_load_bounds_with_actual_593_controls_4f20805d.mjs .
node scripts/receive_H010_fixed45_and_fixed60_four_measured_intermediate_controls_4f20805d.mjs .
```

593接收器从590、95°／100°两点及125°一点评出593结果，不依赖一份重复的592库存；最后一条重放四个已闭合中间场。588的原输出应为28328字节、SHA256 `19e6106cf52e6a0fb20ae091070e017ba284ace71f30b39e5c4d0b7a97aa62b0`。590应为27173字节、SHA256 `10807c5d0768371ebe0a1d56918717bd644b633b23e6b1470b0239df05d45db2`；593应为27688字节、SHA256 `501c3e4be2e11e1a47ff2eed08cdb28aa5d86a267aab4d95b26286a0eefa0cfa`。

[十六个材料场的原读数](results/runs/47694304106/extension-1-receive-measured-source-and-space-comparisons-for-sixteen-material-fields/output/measured_material_response_at_the_296_controls.json)含所有原归档和原成员签，不重算已受3045场。八个已过空间控制的表取两套材料源中较大的相邻差。五个仍超差控制使用其原3045场在本案3009空间的天然投影作初值；新的位移上重新计算实际G3、G5梯度。自由30°低井使用原3999中间空间及实测天然交叉块，原梯度仅在完全相同的嵌入位移上复用。

第297、299、300批的稳定作业清单以各自主提交为准；当前可执行的逐项脚本、参数、ARGV和SHA见[第300批源](results/source_receipts/public_batch_300_launch_sources_4f20805d.json)与该提交的parameters/extension_jobs_4f20805d.json。0.8 mm固定自由75°仅修复读档适配器的绑定时机，不改变握持模型或已存候选。0.6 mm固定自由只接原105°候选至120°，0.6 mm固定同步125°只读既有归档。

第298批三个普通读数归档的读取任务已执行完毕，失败的是小文件发布；数值是否驻定仍以各原件为准。`publish_original_small_numerical_documents_from_completed_298_readers_4f20805d.py`按三个原小ZIP的完整字节与SHA接收原JSON，不重新做材料积分、平衡或数组求解。大位移及矩阵仍保留生成脚本和官方归档哈希，不进入Git。

四个0.1 mm中间场的接收器从Git主历史57456026f562f0ca5900010522bb98445b4b110d读取完整原JSON，逐件核原Git对象、字节数与SHA，不使用分片或编码副本。输出21827字节，SHA256 `4ca37e4357af60b7bf3aed23104adcf092f74d983699fe69d30053bc7e9c55f3`。每个控制保留3009和3045、G3和G5的六主量实值及相邻差；表中空间最大值取两套规则的较大者。

第301批六个执行作业及所有参数、源码SHA见[第301批来源](results/source_receipts/public_batch_301_launch_sources_4f20805d.json)。0.8 mm返310°的3599实场已通过同源空间及面网比较；先在原位移上读G5/4096，驻定与六主量均满足原门后再读G3/2048，原2048完整梯度不重算。0.4 mm返105°和0.6 mm固定90°原件只接现有归档的普通数值。

0.4 mm固定自由75°的新1824方向位移按原正式归档与完整H0、约束及五个梯度数组复原；原G5/512在同一x上复用，G3/512、G5/256各完整积分。0.1 mm定幅60°第三控制的中级续算使用与已受3045场相同的原八物理赤道行，保留原53数组、天然矩阵及源规则检查。当前原计划中未变的其他三个中级控制继续各自入口。四角临界厚度图仅读取原数，参数及运行argv均在第301批来源中。

0.1 mm定幅90°第三控制的原第300批作业已完成，其天然投影在另实算G3/G5后即驻定，3009→3045三能三面均过；未执行备用重建。实际响应20166字节、SHA256 `e7f2eb5d11a8175a81bc5c67a1e4c06e40b418278641036b965167688dbba7d8`。[原逐量比较](results/runs/47698475120/extension-1-H010-fixed90-i03-from-its-measured-3045-field-to-the-3009-section/output/actual_projected_middle_material_response.json)

已闭合读回的完整双源数可在本工程目录重建；两个程序按其参数登记从固定Git祖先读取原全文，原九份正式程序仍有效：

```sh
node scripts/receive_H010_fixed_zero_ten_controls_two_source_values_at_all_three_measured_material_levels_4f20805d.mjs
node scripts/receive_closed_fixed_amplitude_and_free_phase_peak_measurements_by_source_rule_4f20805d.mjs
```

第301批已完成的四角临界厚度图由已签原数据生成；0.6 mm／90°原响应只接收实际小JSON，不增加3009中间求解。第302批的0.1 mm／90°满幅和第4控制只读取原第300批两续场档案，各自比对已有3045细场，绝不重算已受细场或已受第3控制。

第302批七项作业的脚本、参数、实际ARGV及逐件SHA见[本批来源](results/source_receipts/public_batch_302_launch_sources_4f20805d.json)。60°三个M11角色分别从各自原正式归档读取双源全切线，只新增实际方向的直接积分及局部松弛作用；记录原弦系数、八约束作用、原场及每块源身份。尚无实际释放解时输出自由弦hc／净垒为空。


### 303：H150／.2 mm、90°满幅原场的中间空间

第300批 `H020-fixed90-i00-from-its-measured-3045-field-to-the-3009-section` 的实际结果已在运行47698475120／作业146236851680发布。入口脚本及参数仍用该批登记；3045原场第82步复用，3009场在两套新积分后未再迭代。数值原件位于 `results/runs/47698475120/extension-1-H020-fixed90-i00-from-its-measured-3045-field-to-the-3009-section/output/`，`actual_projected_middle_material_response.json` 为20204字节／SHA256 `c38cb7e3d026191d480e8d72363d67b0452bcaeb798f53a313277e45775e1bbe`，`fields/i00/material_midpoint_responses.json` 为16165字节／`258a00e69d3b73bd0cea812379de7e00ee2267b737e8586db9e89491e6caf6e2`，二者固定Git提交 `c4482fd825f6f7bbc1c88e431dedfb2260da4f49`。前者含原细场官方归档、各场x/g、分项相邻比较；后者含3009场的328／556块真实材料覆盖。按文件中的源值计算三能三面，不以零次校正替代积分。

第302批纯读 `read-H010-fixed90-resumed-full-and-fourth-actual-3009-fields`（运行47707167941／作业146264319522）已发布实际3009第86／82步与原3045第87／82步比较。输出目录 `results/runs/47707167941/extension-1-read-H010-fixed90-resumed-full-and-fourth-actual-3009-fields/output/` 中两科学JSON分别53543／49014字节，SHA256为 `25255b5d3f65083e56851885ea47a05f5273fd2d13db91c6c8034010fd701a9f`／`8157c9c4c4022650dd9afd2fe01e3240bd2c18926d2376eccb2170b19cb85ced`，固定原文提交 `8e0318d38da8de10e44f4894b843b503de29f87c`。读者完整保留原物理参数哈希a7ffbfbc…与接续参数a47717d8…、官方ZIP身份和每个梯度块；其入口及完整哈希用第302批登记。两场实际六主量源、空间均过，不重复求解。


### 303：握持原场、下一峰侧及四个执行作业

新增两份0.4 mm软指同步实测控制及595点载荷汇总均可在本目录直接重放：

```sh
node scripts/receive_contact_H040_soft_sync_110_and_115_from_the_measured_105_torque_window_4f20805d.mjs
node scripts/receive_sixteen_grip_load_bounds_with_actual_595_controls_4f20805d.mjs
```

两读者分别核原三份／四份已发布JSON的完整长度和SHA256，仅接105°→110°→115°真实前驱，不新增平衡或积分。第303批执行注册含四个作业：H4软自由270°原2447场及4096材料试探游标；H8软自由270°原3023场及逐组材料游标；H4软同步从原115°仅接120°；H4固定45°满幅原3009计算的两份科学JSON。H4／H8两270°只读档为16011109440（573495字节／`29ad4ea7e1e5618bb374fd5b02145343612433a57f9e041d8eca209b64ba1251`）及16011986385（399093字节／`70f8028d95a2b85ef104e38029c285e5453d7ef090ffa0908bc5a68344cfa8e8`）。H4／45°原档16012236377（215014074字节／`6877e1a3fbe6d0cf50e51471b3f4239f9c6eb105003b20164a361fb22d83e9d6`）。120°继承原档16010467497的完整24节点、115°两指簧和G5状态，步号仅23→24；保存的原窗口登记不改其旧物理含义。全参数、入口与接收数值身份见第303批来源登记。


### 304：完整原数接收与指定局部续接

本批稳定脚本、参数及SHA逐件列于[第304批来源](results/source_receipts/public_batch_304_launch_sources_4f20805d.json)。`publish_actual_contact_and_fold_numerical_documents_from_completed_302_and_303_runs_4f20805d.py`依登记官方ZIP逐个临时读取，只原样输出每份小于100000字节的完整数值JSON，并记录长度与SHA；没有新平衡或源积分。0.4 mm／45°已发布两科学原文为19976／16065字节，SHA分别`9de23018dd323d92a14129e5c5fef2c1a43560a5cdd3f6cec8235dbeb8119efe`／`8c58e35859b8d505375a97da00e654556e9f36dfdf033609cc3c2053a1479f9b`，固定提交`e6e6398340449289cf0f4240ba36d2a2f15f261c`。

.1 mm／60°与.8 mm／90°共用原投影材料读者；前者先核续算执行计划，再核其原物理投影计划，其他约束和来源判定不变。30°井鞍与90°两M15支分别核各自完整材料源及真实共同前驱，只有两支都符合原驻定与局部精度条件时才给净垒。0.2 mm固定自由90°复用已完成候选，续另一实际候选后才选；同步270°的两个5°邻点从同一已受632方向母场的原两指、五梯度及约束恢复，265°明确记局部卸载。仅收两源与面峰的原验收量，不新增全谱门槛。


### 第305批：保存积分的接续与完整原文回读

入口仍为 `parameters/extension_jobs_4f20805d.json`；本批每个case名先按原workflow的80字符限制核验。每项独立参数JSON及原脚本哈希见[305来源](results/source_receipts/public_batch_305_launch_sources_4f20805d.json)。`publish_completed_M15_and_a60_saddle_original_numerical_documents_4f20805d.py`核官方档ID、字节数、SHA、原生产脚本和参数，只复制完整原JSON；M15分截面另逐个核原branch中的SHA。两270入口 `contact_soft_free270_from_retained_4096_trial_integrals_4f20805d.py`先重放已签原读者，再恢复同位移/梯度/方向及未完材料块；0.8 mm保原CPU数值分派。30°两角色用 `fold_a30_K81_M13_connected_role_from_its_measured_negative_section_and_archived_material_sources_4f20805d.py`，原6600坐标、6592固定C/S自由方向、同h=.00365 mm与同负反力母场不变。H4软同步120°恢复修正仅处理原有界115°窗口已完成的事实，不改原势、约束或验收门。


### 第306批：原场正权材料源、有限放弦与已成原文

运行清单和每个原档、入口、参数的完整身份见[306来源](results/source_receipts/public_batch_306_launch_sources_4f20805d.json)。`contact_positive_two_dimensional_material_quadrature_on_local_shoulder_windows_4f20805d.py`按原肩部支持域构造径向及周向4／8阶正权块；`contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d.py`保原位移、约束和两指条件，仅在返105°按原650方向重驻。H2邻点入口仅修正恢复注册名，原两参数的哈希不变。

60°三项共用`fold_a60_M11_finite_chord_field_and_direct_equilibrium_actions_4f20805d.py`及`fold_a60_M11_equilibrium_after_a_finite_release_of_the_original_chord_4f20805d.py`，从各自原M11双源场及真实原弦直接作用恢复；归一弦的实际几何jet单独评价，避免巨大系数相消。每个有限试探按原六姿态与C/S作实物理校正，真实能量Armijo、原场切线及完整G3／G5作用决定接受；旧极区与离网物理标记只记录实际几何量，不引入新验收门。未完成的驻定、折点及净垒继续留空。

`publish_completed_3999_and_out50_original_material_documents_4f20805d.py`核#300与#297两官方ZIP、原脚本及参数，只逐字输出登记的完整普通JSON；不产生新平衡或材料积分。原3999与50°求解不得再启动作纯回读替代。


### 第307批：原4197材料游标与完整两角阶增量

H6入口`contact_H060_fixed_free80_actual_8192_correction_and_remaining_material_tiles_4f20805d.py`先输出原停止原因和完整受理指针，逐块核原8192源的梯度、能量累积和峰值数组哈希。仅恢复实际未完块，原CPU分派、势能和Armijo条件不变；已完成的源不得重复积分。

90°的`fold_a90_M17_material_frame_and_deformed_angular_border_4f20805d.py`及`fold_a90_M17_connected_roots_at_the_measured_M15_pair_thickness_4f20805d.py`逐一核M15井、鞍和共同负中场的双源state与index，恢复原天然框，再增加完整角阶16、17。原M15保留块及原六姿态、C/S固定行不变，两个实际M17端根接同一实测负中场才计算鞍减井。所有入口、原始文件及参数SHA见[307来源](results/source_receipts/public_batch_307_launch_sources_4f20805d.json)，case名继续遵守原80字符限。


### 第308批：按原运算设置恢复与同场正权源

`contact_H040_fixed_free75_positive_material_sources_on_the_registered_numerical_dispatch_4f20805d.py`在NumPy首次导入前恢复原环境，逐字核原306数学入口及本案参数后执行；若原框架身份仍不同，输出真实异常帧中的owner及A差而继续抛出原错。

`contact_H080_fixed_free50_positive_shoulder_sources_at_its_measured_1024_field_4f20805d.py`逐SHA恢复原1024终态和五梯度，核原四支持窗、1875×1869投影框、六姿态及固定指距；复用同306的正权二维积分核，在实际新场上测4／8阶、按需校正原空间并独立读G3及48×512／1024面网。原512驻场的空间峰差与实际换源驻场差分开保存。完整稳定入口与参数哈希见[308来源](results/source_receipts/public_batch_308_launch_sources_4f20805d.json)。


### 第309批：复用完整正权起始梯度

`contact_H040_fixed_free75_from_complete_positive_source_forces_and_rectangle_integrals_4f20805d.py`在首次NumPy导入前沿第308批已成功的数值设置启动。参数逐SHA绑定原数学入口、原材料请求、完整测量结果及另存的原manifest；官方ZIP逐文件、逐raw数组核身份后恢复12个初始材料成员。相同原x的G3／G5正权4／8积分直接读已完成记录。只有后续实际新试形才积分，并在原1830×1824空间按总势下降校正；通过的终态才读取原两张面网。原历史manifest路径、首发提交和稳定副本在[309来源](results/source_receipts/public_batch_309_launch_sources_4f20805d.json)中并列，三者使用同一原始SHA。


### 第310批：原积分游标、完整窗定义及两簧校正

H2软自由295°的`contact_H020_soft_free295_actual_shorter_step_state_and_remaining_material_tiles_4f20805d.py`先把真实当前场、原已完成两试形、短步历史和每一完整／部分材料组写成小JSON；仅在档案确有相符Timeout及当前余块时，调用原297入口的`--checkpoint`，使用原申请哈希与2218块顺序。

H8固定自由50°的`contact_H080_fixed_free50_positive_sources_with_the_two_signed_K36_windows_4f20805d.py`从同一原档的工作矩阵、自然矩阵与受理场互核两宽窗定义。原位置、两垫、六方向、原owner等式及后续半／四分之一半径窗均保留；末级1875×1869控制不变，并输出实际重建值与存值的差。

H8软同步90°的`contact_H080_soft_sync90_correct_two_springs_from_complete_positive_material_sources_4f20805d.py`逐SHA恢复13个原材料成员，651物理坐标、644壳方向和两条行程共同组成646维投影。原x不重复积分；新试步按原真势与13个Armijo步长判断，终态核四源和原面网。三件均保留2×10⁻⁵驻定与2%相邻门。[参数、源文件和官方档](results/source_receipts/public_batch_310_launch_sources_4f20805d.json)


### 第311批：从返310°的完整4096源续算

`contact_H080_fixed_sync_return310_correct_the_actual_4096_material_residual_4f20805d.py`从原301官方96027字节ZIP读取实10458字节结果、3606壳梯度及3599投影力。原累计器核算子、source、端点、数组与完整游标，初始剩余块为零。校正沿原自然刚度、实时接触切线、BFGS与13个Armijo步长，固定d=0和七物理行；新x的4096积分、试步方向及已受状态分开保存。主源通过2×10⁻⁵后，才在同一终态读两套2048源及原两面网。所有入口、SHA、归档和执行参数见[311来源](results/source_receipts/public_batch_311_launch_sources_4f20805d.json)。

### 第312批：已完成90°选支的原件回读

入口为`scripts/read_H020_fixed_free_actual_90_after_the_two_saved_639_coordinate_searches_4f20805d.py`，参数和作业位于`parameters/`下同名`.json`与`_job.json`。原归档16019511814，3772692字节，SHA-256 `990ffc6b84fa67261f50dd595aa471ab7f2d87c82a7223fc695d9b710a55db64`；原控制空间639／633、两腰指固定、下极自由不变。入口检查原85°前驱、两候选及90°真实源与力学读数，输出逐字小原件和`actual_H020_fixed_free_90_selection_and_field_sources.json`。随后的可选`inspect_completed_free_phase_registration_references_4f20805d.py`只读Git对象，不进行壳计算或修改文件。全部入口、参数和原归档身份见[第312批来源](results/source_receipts/public_batch_312_launch_sources_4f20805d.json)。

### 第313批：实际控制档与有限放弦临界图

`read_two_fixed_free_windows_and_the_soft_synchronous_120_degree_control_4f20805d.py`逐签名读第300和305批的三份官方ZIP，沿原完整639或4131场身份、材料源和前驱记录复核；不重新求解。三案的`actual_held_window.json`保留真实接受点与未完候选，各自原停止文件及逐点小JSON一并导出。仅原三案读取无错后，`audit_completed_runtime_location_files_4f20805d.py`只读五组已登记运维目录，例外写入独立错误记录。

`plot_measured_critical_thicknesses_with_the_released_60_degree_chord_4f20805d.py`复用原四角读图器，按固定字节与SHA读已接受折点；60°使用实放弦G5中心，固定弦空间差、同级放弦变化、源差和局部根分辨分别标注。输出新PNG和`measured_fold_thickness_with_released_chord_sources.json`，不改旧301图。两个入口各有同名参数及`_job.json`，完整SHA见[313来源](results/source_receipts/public_batch_313_launch_sources_4f20805d.json)。

### 两个已完成结果的纯数值接收

在本目录执行 `node scripts/receive_sixteen_grip_load_bounds_with_actual_596_controls_4f20805d.mjs .`，按同名参数逐字校验595表、90°主读数、原节点、原物理场、完整前缀及独立1245场六份SHA，生成596表；除新增90°外不产生控制。近零矩使用绝差，膜能及中面空间失败保留。

`node scripts/receive_a60_M11_accepted_free_chord_minimum_at_the_fixed_pair_thickness_4f20805d.mjs` 从固定Git提交读取原manifest、产者代码／参数、直接原弦记录及三个实际结果，向标准输出写入井端受理JSON。原manifest逐项绑定8个有限场及材料索引；本机运行需保留脚本指定的原Git对象。其输出SHA为7f70bab4e86ab32bdcab46218841ed416e84e299df1694b5e782eb43ec1b80f6。鞍原件另收后按同h、同源相减。

### 第314批：薄侧鞍与原局部窗口

`read_a60_M11_actual_finite_free_chord_saddle_and_same_thickness_pair_4f20805d.py`核官方ZIP16022175141的16192761字节及完整SHA，再核原17862字节产者、参数、作业及六份小原数。两源history在临时目录完整读验；发布主数原文及所有辅助原件的完整来源清单，井鞍对照输出`measured_a60_M11_released_pair_and_fixed_chord_comparison.json`。鞍未受理时留空差值，不用固定弦鞍替代。

两握持作业复用原 `contact_H080_fixed_free_actual_75_candidate_and_80_degree_window_4f20805d.py` 和 `contact_H060_fixed_free_4131_from_measured_95_candidate_through_120_4f20805d.py`。新登记分别绑定第300档的16、22个受理控制和原80°、110°未完场；实际材料梯度、原矩阵及身份逐项校验。原窗口末索引分别16、24。所有参数及SHA见[314登记](results/source_receipts/public_batch_314_launch_sources_4f20805d.json)。

`node scripts/receive_sixteen_grip_load_bounds_with_actual_599_controls_4f20805d.mjs .` 从596表和第313批三案原文逐字复现599表，仅H8固定自由的两开力峰提高；三矩全表峰不变。

### 第315批原件回读

按[315来源](results/source_receipts/public_batch_315_launch_sources_4f20805d.json)的两个作业调用脚本；30°读者验证原档及各截面/积分块，只输出实际井端或原停止游标，同厚井鞍净垒保持空值。R94读者原样保存rules.json，再隔离执行已完成普通票的全文引用审计；任何未核路径均阻止认定可删。两作业不新增物理计算。

### 60°放弦净垒重放

在本目录执行`node scripts/receive_a60_M11_released_signed_barrier_and_separated_checks_4f20805d.mjs .`，脚本读取[注册参数](parameters/a60_M11_released_signed_barrier_and_separated_checks_4f20805d.json)，并逐SHA核验本地井、鞍和旧固定弦原件；各输入的固定提交记录在参数内。输出[8702字节结果](results/source_receipts/a60_M11_released_signed_barrier_and_separated_checks_4f20805d.json)，SHA256 `45495147b6435571fd7862f3459a7ed0123ade64c53f766f9e2888f0a364eba7`。各积分源先独立相减，再比较空间、释放和积分源，不重算任何物理场。

### 第316批

按[固定作业](parameters/receive_a30_K81_M13_measured_minimum_and_signed_material_fields_4f20805d_job.json)运行；参数绑定315档及原读者SHA。工程摘要保留已受根的全部两源量，未成根保留实测截面和游标；完整原文以档、成员、字节与SHA定位。引用审计独立落件，无新积分。
