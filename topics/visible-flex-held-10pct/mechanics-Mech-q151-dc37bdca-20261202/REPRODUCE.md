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

## 228. 原载荷读回及H6半幅接续

[各作业的准确入口及原数组身份](notes/reproduction_batch228_4f20805d.md)：只读十个真实连续档中的49个新增载荷，复用已完成的884块当前场材料积分，修正自身自然态矩阵的实际不一致行。原始历史全文与第227批Git blob一致；[来源收据](results/source_receipts/public_batch_228_sources_4f20805d.json)记录输入、规则和本批范围。

同批还含[159点载荷接收与625原场保存](notes/reproduction_batch228_4f20805d.md)、原细方位圈和本场手持接续。各job入口及其源哈希均列在本批记录，旧接受数值直接复用。

### 第230批

[八个软指新增实控、原弦响应与五个接续命令](notes/reproduction_batch230_4f20805d.md)。第228批入口失败已由名称更正解决；其八任务实际运行号47584571911，与本批五项分开。每条原作业JSON是稳定复现入口，当前总请求文件仅表示最近一次调度。

### 第231批

[49旧握持实控读回与H150/.2 mm、30°原定幅曲线材料细化](notes/reproduction_batch231_4f20805d.md)。前者只修原JSON数值类型对应的归属签名，后者复用原25场与已受理半幅，逐量核两级结果；本批不预先宣告新增数值收敛。

### 第232批

[两条真实手持接续、30°两邻厚及90°完成工件的纯读](notes/reproduction_batch232_4f20805d.md)。三个接收结果均逐字重放核验；每个新任务的稳定作业JSON、原ZIP、当前场、允许空间及未通过量见本批记录。

### 第233批

[219个首圈真实加载控制、六个半幅材料空间、两条实际手持接续与两个非数值作业](notes/reproduction_batch233_4f20805d.md)。三原接收器逐字复核通过；39份输入均为独立原短文件。图和传输探针分别由稳定作业JSON绑定脚本与参数，新运行实际输出回件后再登记，不提前计为结果。

### 第234批

[224点真实加载、90°薄侧/M13原积分进度及四个作业](notes/reproduction_batch234_4f20805d.md)。三个原接收器按20个输入文件使用逐字重放；重复引用按输入次数列出。每个真实后继使用原归属、原前驱及保存的源进度，旧已接受平衡不重算；新增映射模块本批仅登记，实际节时待下一必要续算测得。

### 第235批

[四个原#223握持档的实际接续、H6真45°松极实测分类及五体620个同场G5来源](notes/reproduction_batch235_4f20805d.md)。两个未修改接收函数按15份完整原短件重放一致；Python续算保持自身模型、源规则和实际前驱。四个后续短读/修复入口本批保存、下一独立批次调度，具体运行号以实际Actions回件为准。

### 第236批

[H6余100原控的逐字接收与四个原档/材料方向任务](notes/reproduction_batch236_4f20805d.md)。原接收函数9件输入、393350字节整体复放一致；不把来源齐备当材料空间收敛。新增调度直接引用第235批稳定job文件，原235四握持继续，不重发或修改。

### 第237批

[六组实际方位细步、90°同支邻厚、松极谱分辨和两个Q0原游标续算](notes/reproduction_batch237_4f20805d.md)。五个纯接收函数53次完整原件输入逐字复放一致；原接受的平衡不重算。新增搜索矩阵与接触下界仅在指定H8细角工况使用，最终物理门槛不变，效率待实际日志核。两条稳定job JSON保留全部原argv。

### 第238批

[60°实际新增虚功、两项Q0原终场接续、共有零场第2迭代和原PNG取回](notes/reproduction_batch238_4f20805d.md)。接收器16份完整原短件重放一致；新增执行均绑定原物理参数和实际源工件。Git对象预取仅加速传输，原逐文件全部校验不变；是否加速以实际日志为准。R51使用新的真实双仓pull作业，旧第50次之后未成功的重跑不计为pull。

### 第240批

[0.1 mm的0°与30°原25控制、45°M11薄侧工件读取及15张细步原图](notes/reproduction_batch240_4f20805d.md)。原自然A、半幅和材料参考按本壳来源复用；三个稳定job保留准确argv。PNG通过已签NPZ逐字恢复，图索引给出每张SHA-256。R51/R52真实双仓pull及短Git对象预取均用原输出登记，不把作业成功当数值收敛。

### 第241批

[H6固定自由去80°实际终场、16握法角窗、750原定幅点及10个job](notes/reproduction_batch241_4f20805d.md)。H6正式接收器9份原件，曲线采样接收器6份原CSV，均整件验SHA后纯函数逐字复放。只对所选25控补材料轴比较；未测控制不外推通过。8192续算逐tile存游标，原已驻G3/G5×4096复用。所有稳定参数及job文件按本批收据定位。

### 第242–256批的稳定入口与原数复放

逐批说明记录了运行、原工件和脚本参数。第242–247批涵盖出处整理、折点与自由方位来源。[242](notes/reproduction_batch242_4f20805d.md) · [243](notes/reproduction_batch243_4f20805d.md) · [244](notes/reproduction_batch244_4f20805d.md) · [245](notes/reproduction_batch245_4f20805d.md) · [246](notes/reproduction_batch246_4f20805d.md) · [247](notes/reproduction_batch247_4f20805d.md)

第248–256批涵盖同支井鞍、定幅窗口、首圈实场、两种松手和材料空间对照。[248](notes/batch248_measured_M13_barrier_thinner_wall_and_actual_hand_archives_4f20805d.md) · [249](notes/batch249_original_grip_stops_H060_zero82_and_thirty_degree_walls_4f20805d.md) · [250](notes/batch250_actual_fold_centers_M15_endpoint_work_and_retained_upper_source_4f20805d.md) · [251](notes/batch251_measured_grip_archives_local_strain_directions_and_figures_4f20805d.md) · [252](notes/batch252_four_actual_235_held_parents_and_unchanged_first_returns_4f20805d.md) · [253](notes/batch253_selected_material_fields_and_original_grip_outputs_4f20805d.md) · [254](notes/batch254_six_local_membrane_directions_and_accepted_phase5_4f20805d.md) · [255](notes/batch255_actual_archives_and_two_remaining_field_corrections_4f20805d.md) · [256](notes/batch256_measured_hand_windows_and_original_branch_recovery_4f20805d.md) · [第253a批的源文件恢复修正](notes/batch253a_registered_publication_snapshot_restore_4f20805d.md)

复现第256批时检出 `619a39a7a85f8d5353211b3bf17d5f34f06b9ed8`，进入本工程目录，并按本页“检出和恢复”设置缓存、输出目录及原文件。Actions 实际运行号为 47628505251（工作流编号257）。三份稳定作业文件分别给出原 Python 文件、参数数组及计划的 SHA-256。[H8短历史与H6原4131档](parameters/read_H080_actual_held_path_short_archive_and_H060_high_order_continuation_4f20805d_job.json) · [30°薄侧上翼原档](parameters/read_a30_K81_upper_flank_from_the_completed_thin_wall_continuation_4f20805d_job.json) · [60°鞍侧第108块后续算](parameters/fold_a60_M11_saddle_from_the_second_108_block_source_and_original_minimum_4f20805d_job.json)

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

四项正式读数可从已发布的小原件直接复放，命令在同一工程目录执行。两项手持接收器以标准输出写JSON，60°接收器的第二个参数指定输出文件，H150/.4 mm可同时产JSON与CSV。原数分别来自H8细步 `996f25e9a06d87f0147e4d32d44f875bac0cb2ce`、H2的4096积分 `defd8cc361f6be02e2c8d8052f8a26e9845119c3`、60°井及鞍侧截面 `c37b955f6958298fdb333b86093ec96639ffc1e6`、H4自由方位峰 `8a1ed1c5da7239ea63918a4c1864132afbfa8e07`。[固定版本的来源、运行号与整档SHA](https://github.com/Rogerhu12/math-research-public/blob/619a39a7a85f8d5353211b3bf17d5f34f06b9ed8/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/source_receipts/public_batch_256_sources_4f20805d.json)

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

### 第257–261批：原场续算、完整握持首返和定点材料核对

第257、258、259、260批提交依次为 `750e74b4e5dbf36703d163022539a9afca8475a7`、`d935c370b850c47eda7994f116cd0b26075f3b56`、`c19402d15808d61214b04e4561312ed516f8e82a`、`61f96f63686914464fbe6ba0177334e9c2bed934`。实际Actions运行依次为 [47629205235](https://github.com/Rogerhu12/math-research-public/actions/runs/47629205235)、[47630955029](https://github.com/Rogerhu12/math-research-public/actions/runs/47630955029)、[47632287468](https://github.com/Rogerhu12/math-research-public/actions/runs/47632287468)、[47634156030](https://github.com/Rogerhu12/math-research-public/actions/runs/47634156030)。运行存在只说明工作已提交；完成点、源块数、驻点与各项2%比较以各原件为准。

第260批六项稳定参数如下。使用上面的单项Python启动命令，将 `job_path` 改成相应路径；`{task}`、`{cache}`、`{grid}`、`{out}`仍按同一规则展开。第三项从原8192积分的保存块继续，第四项只加两组三方向局部窗口；前两项只读取、汇总和绘制已有场，第五项只诊断原步，第六项才求实际中间位移空间。

| 序号 | 作业 | 稳定参数 |
|---|---|---|
| 1 | read-H080-soft-free-actual-244-first-return-and-hand-loads | [parameters/read_H080_soft_free_measured_244_full_chronological_grip_path_4f20805d_job.json](parameters/read_H080_soft_free_measured_244_full_chronological_grip_path_4f20805d_job.json) |
| 2 | plot-H080-soft-sync-first-measured-complete-held-cycle | [parameters/plot_H080_soft_sync_actual_complete_first_held_cycle_4f20805d_job.json](parameters/plot_H080_soft_sync_actual_complete_first_held_cycle_4f20805d_job.json) |
| 3 | H060-fixed-free80-4197-face-and-signed-8192-source-tiles | [parameters/contact_H060_fixed_free80_4197_measured_face_and_existing_8192_tiles_4f20805d_job.json](parameters/contact_H060_fixed_free80_4197_measured_face_and_existing_8192_tiles_4f20805d_job.json) |
| 4 | contact-H080-fixed-free50-K36-two-measured-membrane-windows | [parameters/contact_H080_fixed_free50_from_measured_K36_membrane_peak_and_opposite_pad_4f20805d_job.json](parameters/contact_H080_fixed_free50_from_measured_K36_membrane_peak_and_opposite_pad_4f20805d_job.json) |
| 5 | read-H010-fixed45-four-measured-iteration80-forces-and-accepted-line-searches | [parameters/read_H010_fixed45_four_actual_iteration80_residuals_4f20805d_job.json](parameters/read_H010_fixed45_four_actual_iteration80_residuals_4f20805d_job.json) |
| 6 | H010-fixed-zero-ten-actual-intermediate-material-responses | [parameters/H010_fixed0_ten_actual_intermediate_material_comparisons_4f20805d_job.json](parameters/H010_fixed0_ten_actual_intermediate_material_comparisons_4f20805d_job.json) |

[第258批来源](results/source_receipts/public_batch_258_sources_4f20805d.json) · [第259批来源](results/source_receipts/public_batch_259_sources_4f20805d.json) · [第260批来源](results/source_receipts/public_batch_260_sources_4f20805d.json) · [第261批来源](results/source_receipts/public_batch_261_sources_4f20805d.json)

0.1 mm的0°与45°正式读数按方位分别生成，避免一个JSON过大。以下命令只回放登记的已存原件，输出写到所设目录；运行前仍按“检出和恢复”恢复原小文件及Git对象。

```sh
mkdir -p "$Q151_OUT/receive-260"
stem=H010_measured_fixed_zero_and_45_degree_controls_4f20805d
node "scripts/receive_$stem.mjs" "parameters/$stem.json" > "$Q151_OUT/receive-260/$stem.json"
cmp "$Q151_OUT/receive-260/$stem.json" "results/source_receipts/$stem.json"
for degree in 0 45
do
  name=H010_fixed${degree}_actual_material_controls_4f20805d
  node "scripts/receive_$stem.mjs" "parameters/$stem.json" --degree "$degree" > "$Q151_OUT/receive-260/$name.json"
  cmp "$Q151_OUT/receive-260/$name.json" "results/source_receipts/$name.json"
done
node "scripts/receive_$stem.mjs" "parameters/$stem.json" --csv > "$Q151_OUT/receive-260/$stem.csv"
cmp "$Q151_OUT/receive-260/$stem.csv" "results/$stem.csv"
```

30°两个谷邻控制的3009中间层与原3045层比较，原运行与文件签名另见其计划。这个接收器用第二个参数指定文件，不将输出送到标准输出：

```sh
mkdir -p "$Q151_OUT/receive-261"
stem=H010_fixed30_actual_intermediate_i11_i13_material_comparisons_4f20805d
node "scripts/receive_$stem.mjs" "parameters/$stem.json" "$Q151_OUT/receive-261/$stem.json"
cmp "$Q151_OUT/receive-261/$stem.json" "results/source_receipts/$stem.json"
```

完整145点手持曲线与独立局部场分别引用自己的网格和控制。后者的面峰不能替换前者某个未计算控制的应变。接收器保留源积分、位移空间、角步及近零辅助量的原分项；不重算已通过量，也不把一项通过外推成整条曲线全部通过。


### 第262–271批：按原场和稳定作业文件复现

第262–270批的准确提交与真实运行见[运行记录](RUN_LOG.md)。第270批已推提交为 `de93b23f7f6e682a9d90e107b46b5ca49d917120`，运行号为[47644373007](https://github.com/Rogerhu12/math-research-public/actions/runs/47644373007)。第271批每个源文件的原提交、SHA-256、字节数及全部作业argv列在[来源表](results/source_receipts/public_batch_271_sources_4f20805d.json)。当前总入口会随下一批更新；复现单项应使用下表所指的稳定job文件，以及来源表对应的提交。

| 物理问题 | 稳定单项入口 |
|---|---|
| 0.2 mm固定指距、下极自由，从85°实场及90°保存候选继续 | [原候选续算](parameters/contact_H020_fixed_free_from_actual_85_and_saved_90_4f20805d_job.json) |
| 0.2 mm软指、下极自由，从85°实场及90°保存候选继续 | [软指原候选续算](parameters/contact_H020_soft_free_from_actual_85_and_saved_90_4f20805d_job.json) |
| 0.4 mm固定指距、两极同步，在返程105°补两个实际压力峰窗口 | [六个局部材料方向](parameters/contact_H040_fixed_sync_return105_two_actual_pressure_windows_4f20805d_job.json) |
| 60° M11真实鞍侧原档与已接受同支井配对 | [只读原数](parameters/read_a60_M11_saddle_after_restoring_the_original_affine_natural_matrix_4f20805d_job.json) |
| 0.1 mm、30°满幅从真实第19步后的原结果读取 | [只读实际满幅](parameters/read_H010_fixed30_actual_full_endpoint_after_its_saved_nineteenth_iterate_4f20805d_job.json) |

沿用上面的通用Python启动器，只改 `job_path` 即可。纯读作业不新增积分或平衡；需要原大数组时按计划里的官方档案ID、整档SHA及成员签名读取。若原数组不可用，应按该原运行的源提交和稳定生成脚本重建，并核生成身份。新文件只保存小数表、脚本、参数和大数组签名。

十个零角幅值场、四个D150满幅场和两个临界/邻厚读数均有对应的 `receive_*.mjs` 与同名参数；其命令行是否取输出参数，以脚本末尾实际入口为准。可直接检查已发布JSON中的各级响应及相对差，不要求为了接受这些已核数值而再做一次全部读回。来源链接同时保留旧级未过项与新级通过项；驻定、源积分、位移空间和角步的核对各自使用原2%标准。


### 第272–276批：按实际端点和局部峰复现

准确的提交与运行见[运行记录](RUN_LOG.md)。第275、276批的脚本、参数、正式数表的逐文件字节数和SHA分别见[275来源](results/source_receipts/public_batch_275_sources_4f20805d.json)、[276来源](results/source_receipts/public_batch_276_sources_4f20805d.json)。原2%相邻门、驻点残差门及已受理的旧场保持原值。以下均从本工程目录运行；沿用上文检出、原小文件恢复及Q151_OUT设置。

两个根接收器使用显式输出参数：

```sh
mkdir -p "$Q151_OUT/receive-276"
for Q151_CASE in \
  H010_fixed30_full_amplitude_at_its_measured_fifty_third_iterate_4f20805d \
  H060_fixed30_full_amplitude_three_measured_material_spaces_4f20805d
do
  node "scripts/receive_$Q151_CASE.mjs" "parameters/$Q151_CASE.json" "$Q151_OUT/receive-276/$Q151_CASE.json"
  cmp "$Q151_OUT/receive-276/$Q151_CASE.json" "results/source_receipts/$Q151_CASE.json"
done
```

下列两个接收器将JSON写到标准输出：

```sh
for Q151_CASE in \
  H020_fixed60_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d \
  a60_M9_measured_neighbor_walls_and_connected_thinner_flanks_4f20805d
do
  node "scripts/receive_$Q151_CASE.mjs" "parameters/$Q151_CASE.json" > "$Q151_OUT/receive-276/$Q151_CASE.json"
  cmp "$Q151_OUT/receive-276/$Q151_CASE.json" "results/source_receipts/$Q151_CASE.json"
done
```

上述接收只重算原数表的比较和来源核验，不作物理积分。原源文件若已移入Git历史，按计划内的不可变提交及SHA读取。0.1 mm满幅的矩/S反力4.59186%与0.6 mm旧层中面2.81317%均保留，未用新主量的通过覆盖辅助量或旧层差。

| 本批必要作业 | 稳定作业参数 |
|---|---|
| 从四个#253a握持档读取真实控制和未成候选 | [四原档纯读](parameters/read_four_held_paths_from_their_253a_archived_equilibria_4f20805d_job.json) |
| 读取0.1 mm低幅30°的4035坐标真实末场、328块源和原PCG记录 | [4035原场纯读](parameters/read_H010_low30_4035_saved_material_state_and_radial_residual_4f20805d_job.json) |
| 0.8 mm固定同步返310°，保留3596方向再补同面峰的3个窄方向 | [半径减半的局部窗口](parameters/contact_H080_fixed_sync_return310_half_radius_at_common_surface_extremum_4f20805d_job.json) |
| 第275批0.2 mm、60°满幅，从原G3第80步继续 | [真实第80步接续](parameters/amplitude_H020_fixed60_full_endpoint_from_its_measured_80th_field_4f20805d_job.json) |

沿用前面的单项Python启动器，设置相应job_path。最后一项直接复用本厚度已受理的i12和i24；局部窗口任务直接复用自己的原参考矩阵与已存材料场。当前根入口可能已改为后一批，不能据其内容反推早期运行。原始大数组只在签名工件中，生产脚本与参数继续保留；任务成功结束、或纯读成功，并不自动代表每一个物理量通过2%。


### 第277–278批：已签名原件及局部中间层

第277批只修复原规则检查运行的17条精确重跑路径，仍逐项校验原SHA、Git内容、文件模式与目录边界；第278批5项作业的完整argv、脚本SHA和参数SHA见[278来源](results/source_receipts/public_batch_278_sources_4f20805d.json)。可沿用单项Python启动器，将job_path分别设为：

| 对应原量 | 稳定作业文件 |
|---|---|
| .4 mm固定同步返105°原638允许方向结果 | [原力和面峰纯读](parameters/read_H040_fixed_sync_return105_actual_638_coordinate_forces_and_peaks_4f20805d_job.json) |
| .2 mm、45°原源两行与满幅第80步 | [原两控纯读](parameters/read_H020_fixed45_two_actual_selected_controls_and_saved_full_amplitude_field_4f20805d_job.json) |
| .8 mm软指自由270°原3017候选和已成积分块 | [原游标继续](parameters/contact_H080_soft_free270_continue_original_3017_material_trial_group_4f20805d_job.json) |
| 30°M13在原M11真实井和鞍的新增材料功 | [原井鞍同场新增功](parameters/fold_a30_K81_M13_new_material_work_at_the_measured_M11_well_and_saddle_4f20805d_job.json) |
| .1 mm零角第8瓣幅点的3009中间空间 | [单点中间层](parameters/H010_fixed0_eighth_control_between_measured_material_fields_4f20805d_job.json) |

本批三个正式接收器从工程目录执行：

```sh
mkdir -p "$Q151_OUT/receive-278"
for Q151_CASE in \
  H020_fixed45_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d \
  D150_full_amplitude_at_30_and_60_degrees_in_three_measured_material_spaces_4f20805d
do
  node "scripts/receive_$Q151_CASE.mjs" "parameters/$Q151_CASE.json" > "$Q151_OUT/receive-278/$Q151_CASE.json"
  cmp "$Q151_OUT/receive-278/$Q151_CASE.json" "results/source_receipts/$Q151_CASE.json"
done
Q151_CASE=H010_fixed0_eighth_actual_membrane_control_and_remaining_spatial_errors_4f20805d
node "scripts/receive_$Q151_CASE.mjs" "parameters/$Q151_CASE.json" "$Q151_OUT/receive-278/$Q151_CASE.json"
cmp "$Q151_OUT/receive-278/$Q151_CASE.json" "results/source_receipts/$Q151_CASE.json"
```

这三个接收器仅读原小文件并核已有数值、完整源与数组身份，不作新的物理积分。D150原四个3045满幅场保持不变；.1 mm零角只新增第8控3009空间，尚不能用已通过的源积分代替未通过的空间比较。原17条恢复路径复核记录明确区分离线路径核对与第277批实际第6步。


### 第279批：真实568点表与未完成源游标

从本工程目录运行以下两个只读正式接收器；输出仍按各原文件SHA读取，不重新计算物理场：

```sh
mkdir -p "$Q151_OUT/receive-279"
Q151_CASE=four_measured_253a_held_branches_and_29_additional_loads_4f20805d
node "scripts/receive_$Q151_CASE.mjs" "parameters/$Q151_CASE.json" > "$Q151_OUT/receive-279/$Q151_CASE.json"
cmp "$Q151_OUT/receive-279/$Q151_CASE.json" "results/source_receipts/$Q151_CASE.json"
Q151_CASE=sixteen_grip_load_bounds_with_actual_568_controls_4f20805d
node "scripts/receive_$Q151_CASE.mjs" . > "$Q151_OUT/receive-279/$Q151_CASE.json"
cmp "$Q151_OUT/receive-279/$Q151_CASE.json" "results/source_receipts/$Q151_CASE.json"
```

稳定单项作业入口如下，完整脚本与参数签名见[279来源](results/source_receipts/public_batch_279_sources_4f20805d.json)：

| 原物理问题 | 单项作业文件 |
|---|---|
| H4/H8选定正瓣幅的原源、驻点及未完游标 | [两个原档纯读](parameters/read_H040_H080_actual_selected_positive_fields_and_source_cursors_4f20805d_job.json) |
| .6 mm固定指距同步的115°、120°、125°三控 | [真实负矩竞争窗](parameters/contact_H060_fixed_sync_from_actual_110_through_competing_120_degree_window_4f20805d_job.json) |
| .2 mm、45°满幅的第80步原场 | [只续满幅](parameters/amplitude_H020_fixed45_full_endpoint_from_its_measured_80th_field_4f20805d_job.json) |
| .1 mm、30°低井4035坐标的第120步 | [原低井24方向校正](parameters/H010_low30_4035_from_its_120th_measured_G3_iterate_4f20805d_job.json) |

厚壳纯读先核原29 MB的625场保存档，再核两个自己的实际档案。每个当前场的G3/G5游标均先读实际done和数组签名，再判断是否已有驻点响应；缺测或未满块不算通过。其curve_sources银行能量为N·mm，当前独立source银行能量已为J，保存的energy_N_mm仍为N·mm，三者按各自产生程序分别转换。原小文件读入可复现全部状态和来源，不提交大数组。


### 第280批：四个原定幅场与局部握持场

两个接收器的实际入口不同，从本工程目录执行：

```sh
mkdir -p "$Q151_OUT/receive-280"
Q151_CASE=contact_H040_fixed_sync_return105_two_pad_windows_measured_638_forces_and_peaks_4f20805d
node "scripts/receive_$Q151_CASE.mjs" "parameters/$Q151_CASE.json" > "$Q151_OUT/receive-280/$Q151_CASE.json"
cmp "$Q151_OUT/receive-280/$Q151_CASE.json" "results/$Q151_CASE.json"
Q151_CASE=H040_H080_four_measured_fixed_amplitude_fields_and_their_spatial_comparisons_4f20805d
node "scripts/receive_$Q151_CASE.mjs" . > "$Q151_OUT/receive-280/$Q151_CASE.json"
cmp "$Q151_OUT/receive-280/$Q151_CASE.json" "results/source_receipts/$Q151_CASE.json"
```

第279批568点表接收器也取工程根目录参数 `.`，前节示例已按实际接口修正。四个正瓣幅响应逐量核原签名档案，未成的45°/60°当前G3场不计为平衡。旧差与近零分母均保留。

| 本批必要作业 | 稳定单项入口 |
|---|---|
| H8固定自由50°中面实峰的3个窄方向 | [单个中面窗口](parameters/contact_H080_fixed_free50_half_radius_at_measured_membrane_peak_4f20805d_job.json) |
| H4固定同步返105°两表面实峰的6个方向 | [两个表面窗口](parameters/contact_H040_fixed_sync_return105_half_radius_at_both_measured_surface_extrema_4f20805d_job.json) |
| H8固定同步返310°同一新窗口的构造器作用域修正 | [原3599目标](parameters/contact_H080_return310_use_physical_constructor_at_the_new_half_radius_peak_4f20805d_job.json) |
| H4/30°第3控、H8/30°满幅各自3009中间空间 | [两个中间场](parameters/amplitude_H040_H080_thirtieth_degree_two_measured_middle_surface_controls_at_3009_4f20805d_job.json) |

沿用前文单项Python启动器。两个中间场从各自原2985场加24个零及同x的真实3045梯度前3009项开始，已受3045终场只供比较。局部接触任务保留自己的积分、应变网、约束和已受原框。完整argv及SHA见[280来源](results/source_receipts/public_batch_280_sources_4f20805d.json)。


### 第281批：实际满幅场、原同场虚功与定点续算

正式接收器都在本工程目录中执行；H020/60接收器输出JSON到标准输出，K81/M13同场虚功接收器使用明确的参数文件与输出文件。原件字节数与SHA-256在同名参数文件中：

```sh
node scripts/receive_H020_fixed60_full_amplitude_at_the_measured_eighty_first_material_field_4f20805d.mjs .
node scripts/receive_a30_K81_M13_measured_added_work_at_the_two_connected_M11_endpoints_4f20805d.mjs parameters/a30_K81_M13_measured_added_work_at_the_two_connected_M11_endpoints_4f20805d.json /tmp/q151-a30-M13-same-fields.json
```

本批四个计算入口和逐项参数、计划SHA-256列于 `results/source_receipts/public_batch_281_sources_4f20805d.json` 的 `jobs`；工作流入口为 `parameters/extension_jobs_4f20805d.json`。H4/H8两个任务共用 `amplitude_H040_H080_saved_positive_controls_with_their_original_source_rows_4f20805d.py`，分别使用各自厚度参数文件。只能从原有完整材料源与已保存的x/g继续；恢复文件必须与原归档逐项相符。H2/60中间离散只计算i0，原3045第81步仅作比较。H2返295°调用原物理计划与独立试探注册；完成的积分块保留完整梯度和N·mm分项能量，在整源完成后才转换为J。不要将部分积分和、未完成控制或M13同场虚功当作新的收敛平衡场。


### 第282批：H010零方位i8三层原数据接收

在本工程目录中，按实际参数文件读取原件并指定输出文件：

```sh
node scripts/receive_H010_fixed0_eighth_control_at_the_three_measured_material_levels_4f20805d.mjs parameters/H010_fixed0_eighth_control_at_the_three_measured_material_levels_4f20805d.json /tmp/q151-H010-zero-i8-three-levels.json
```

接收器核对10份整原件及其字节、SHA-256，并分别给出双源、2985→3009、3009→3045的原比较。膜能的i8−i24列保持膜能含义。H020/60 i0入口修复只改动态模块绑定，原参数文件及计划SHA-256继续使用；修复前的不可执行入口与对应运行记录保留在原提交中。

H010/45两个实际3045场的接收器以工程目录为参数，输出标准JSON：

```sh
node scripts/receive_H010_fixed45_full_amplitude_and_fourth_control_at_the_measured_3045_fields_4f20805d.mjs .
```

六个作业的入口、参数与计划SHA-256见 `results/source_receipts/public_batch_282_sources_4f20805d.json`。两个纯读入口不调用新平衡求解或材料积分；H4返105°入口直接恢复原有压力窗定义并继续原两表面峰细化；H2返295°缺失的诊断日志不用于跳过候选计算。此前#281对诊断日志保存状态的描述以本批实际归档检查为准。


### 第283批：0.6 mm固定指距自由端的原档接收

入口 `scripts/read_H060_fixed_free_4131_measured_259_archive_after_80_degrees_4f20805d.py` 使用同名参数文件，完整命令见 `results/source_receipts/public_batch_283_sources_4f20805d.json` 的 `jobs`。它只下载、逐签核对并读取#259已保存数值档；同原17个已发布控制重合的历史不重新输出为新增计算，且仅在实际有145节点并返0°时才标记完成首圈。


### 第284批：同角步长与单个定幅场的正式接收

在本工程目录执行；两个接收器均输出JSON到标准输出，但第一个接收参数文件、第二个接收工程目录：

```sh
node scripts/receive_contact_H060_soft_sync_90_two_actual_half_steps_and_common_control_response_4f20805d.mjs parameters/receive_contact_H060_soft_sync_90_two_actual_half_steps_and_common_control_response_4f20805d.json
node scripts/receive_H020_fixed30_fourth_control_measured_membrane_energy_and_middle_surface_peak_4f20805d.mjs .
```

四项任务的完整入口与SHA-256列于 `results/source_receipts/public_batch_284_sources_4f20805d.json`。H080返310°恢复原四峰窗定义后，旧块owner与数组仍逐项相等才可续；H020/30只取原i4、本厚自然矩阵、原24行完整源和同一C/S约束。两个接收器不新增平衡或源积分。

两个新增接收器的入口如下。原小文件先按参数中的不可变提交与哈希恢复；两者只读原输出，均向标准输出写正式JSON：

```sh
node scripts/receive_contact_H060_fixed_free_actual_85_and_90_from_4131_held_path_4f20805d.mjs parameters/receive_contact_H060_fixed_free_actual_85_and_90_from_4131_held_path_4f20805d.json
node scripts/receive_sixteen_grip_load_bounds_with_actual_570_controls_4f20805d.mjs .
```

H060固定自由续算取 `parameters/contact_H060_fixed_free_4131_from_measured_95_candidate_through_120_4f20805d_job.json`。它首先核#259原19节点、实际95°候选的x及同场G5梯度与两个已签参考矩阵索引；仅i19至i24继续求解。H020/90纯读沿用第282批完全相同的参数和入口，若该批排队项稍后也完成，不重复计数。各次源、空间和角步比较分别记录；近零矩只保留实测绝差与原相对差，不改写为2%通过。


### 第285批：两个实际场与三个局部补算

从工程目录执行两个正式接收器。第一个接显式参数文件，第二个接工程根目录；它们都向标准输出写JSON，并按参数中的原件提交、字节数与SHA读取：

```sh
node scripts/receive_contact_H080_fixed_free_out50_half_radius_membrane_field_after_K36_4f20805d.mjs parameters/receive_contact_H080_fixed_free_out50_half_radius_membrane_field_after_K36_4f20805d.json
node scripts/receive_H020_fixed45_full_amplitude_at_the_measured_eighty_first_material_field_4f20805d.mjs .
```

三个稳定单项入口如下；沿用前文单项启动器，完整argv及SHA-256见 `results/source_receipts/public_batch_285_sources_4f20805d.json`。

| 具体剩余量 | 作业参数 |
|---|---|
| H080固定自由50°实负肩中面峰及原／新场独立源 | [三个窄方向与独立源](parameters/contact_H080_fixed_free50_measured_membrane_quarter_radius_and_independent_sources_4f20805d_job.json) |
| H020、45°满幅i0中面空间差 | [仅i0的3009场](parameters/amplitude_H020_fixed45_full_endpoint_at_the_intermediate_3009_material_level_4f20805d_job.json) |
| H020、30°i11原谷邻中面空间差 | [仅i11的3009场](parameters/amplitude_H020_fixed30_eleventh_control_in_its_original_intermediate_material_space_4f20805d_job.json) |

两个3009任务都从同控制的原2985场加24个零开始，并使用同x的完整3045梯度前3009项；末级3045驻点只用于相邻比较，保持本厚度自然参考和本角C/S约束。H080的独立源分别改积分阶数与角向点数；保存每项全梯度、能量与峰值，不把原场源比较转移给发生位移变化的新场。新任务没有增加整圈、整曲线或全谱验收门。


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
