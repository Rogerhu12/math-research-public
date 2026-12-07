# q151 工程分析复现说明

第369批固定版本共41,176字节、409行，SHA-256 为 `211a5f5e581bad07aa4e352d5b7d7a2fa3e2f3aabdf9a75c406bd4e6100fcb31`。各标题下的 L 行号对应固定版本。可在下表打开相应行段，查看原命令、参数、数值和失败记录。[完整原文][through-369]

第1至227批的完整命令、环境、输入身份与恢复记录共99,539字节，SHA-256 为 `2c646247e18913ff5fa0fc6424ef657a732927e67044f9709c390cc29ed3e3dc`。原提交为 `2263f74c1bd13ad645905155b733be204de394b2`。复现单次运行时用该运行的 `run.json` 中的 `source_sha` 和登记参数。[原位置浏览全部命令](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md) · [完整逐字归档](notes/REPRODUCE_through_227_4f20805d.md)

| 固定版本的原文行号 | 原始字节的 SHA-256（含换行） |
|---|---|
| [L1–106](https://github.com/Rogerhu12/math-research-public/blob/9e7d5080dc83d50426348b603593de00e0696fd8/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L1-L106) | `817fe1befda9718a418541cfbdd205acd95d59adffc365cc7af0560948826a08` |
| [L107–165](https://github.com/Rogerhu12/math-research-public/blob/9e7d5080dc83d50426348b603593de00e0696fd8/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L107-L165) | `f0b551f77e0d0dec83a795e33475b1d217f57f0a1cba8b01ef380f12ba26d8f5` |
| [L166–273](https://github.com/Rogerhu12/math-research-public/blob/9e7d5080dc83d50426348b603593de00e0696fd8/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L166-L273) | `7f23d2dfe9c4dfefd1250e5c7cc4c2ddd02382e4f3a7262da5e39941d4bd1f13` |
| [L274–329](https://github.com/Rogerhu12/math-research-public/blob/9e7d5080dc83d50426348b603593de00e0696fd8/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L274-L329) | `f0742733d26ce01316ba9736e47578a73ad77bcdd844b49dbc44e07394e91e33` |
| [L330–390](https://github.com/Rogerhu12/math-research-public/blob/9e7d5080dc83d50426348b603593de00e0696fd8/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L330-L390) | `92c4478a459ee76655fe97b58d8873586a2d87e7b3df381a3f49b3d35ae51eda` |
| [L391–409](https://github.com/Rogerhu12/math-research-public/blob/9e7d5080dc83d50426348b603593de00e0696fd8/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#L391-L409) | `3c8cb89254dc1f748498551992ec58464b7785974433928736fef86b3fd9b469` |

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

L61–64

### 6.1 自然 A 的初始释放与实际候选加密

L65–70

### 6.2 自由自然 B 的候选与加密

L71–76

### 10.5 跨运行器的实际积分坐标与续段身份

L77–82

## 11. 自由瓣幅与腰部滑动接触补算

L83–88

### 11.5 相位试函数采样与加载步长分开

L89–94

### 11.53 第四十计算批：实际L4、相位轴与原厚度后继（4f20805d）

L95–100

### 11.69 第五十六计算批的手力、真实折点与固定相位几何（4f20805d）

L101–106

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

16案载荷的604个实际控制及五种载荷峰见[正式库存](results/source_receipts/sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.json)。各批生成记录见下方第349批与[完整复现原文][through-369]。

## 第228–285批的历史命令

L145–148

## 第286–315批的稳定命令与来源

L149–152

### 最新受理的载荷表和同厚净垒

L153–165

### 第316批

L166–169

### 第317批原件与单井对照

L170–173

### 第318批当前2447场

L174–177

### 第319批原任务修复

L178–181

### 第320批

L182–185

### 第321批原模型身份修复

L186–189

### 第322批原270°停点

L190–193

### 600控制载荷库存

L194–197

### 第323批两邻角

L198–201

### 第324批当前2752游标

L202–205

### 第325批两份原档

L206–209

### 第326批最小续算与原档读取

L210–213

### 0.2 mm固定同步三点确定性小表

L214–217

### 第327批

L218–221

### 延续328：五个实际停止档和同650空间的材料校正

L222–225

### 第329批：五个原材料搜索的续算

L226–229

### 第330批：30°M13同厚双根的接收

L230–233

### 第331批原规则拉取

L234–237

### 第332批：30°原鞍支第三截面

L238–241

### 第333批两项独立入口

L242–245

### 第334批：603控制与同母125°

L246–249

### 第335批：只取三个已完成的源与面网原件

L250–253

### 第336批：原332同厚M13鞍点小表

L254–257

### 第337批：2447允许方向下的原源与表面小表

L258–261

### 第338批：从已签1443块接至完整G5/8192

L262–265

### 第339批：3023场原末点与独立源游标

L266–269

### 第340批：受理终场的两个独立积分及两项面网比较

L270–273

## 341. 读取90° M17续鞍与同厚有符号能垒

L274–279

## 342. 读取30° M15共母及已存幅值导数

L280–283

## 343. 同厚90° M17第三截面从108块恢复

L284–293

## 344. 读取0.6 mm固定指距／下极自由80°的实际材料搜索

L294–297

## 345：30°同厚M15井、鞍两支

L298–301

## 346：125°实际归档读取

L302–305

## 347：复用原8192校正入口与实际部分积分

L306–309

## 348：返105°方向与材料实场读取

L310–313

## 349：由固定原件生成604控制表

L314–317

### 350：四个材料校正归档的纯读取

L318–321

### 351：两个实测表面峰的六分量曲率核对

L322–325

### 352：已完成270°材料源的原件恢复

L326–329

### 353：返105°第三方向的真实材料尾部

L330–340

### 354–355：独立角源及已生成四案回执

L341–347

### 357：恢复原数值库顺序后执行351原命令

L348–351

### 358：四个保存场按实际游标继续

L352–362

### 359：一次接收各物理档案的当前场

L363–366

### 360：续用已完成的六曲率材料功与自然矩阵

L367–372

### 361：正文去重后的出处

L373–376

### 362：0.8 mm软指同步90°的原档小表

L377–380

## 第363批：重放90°软指同步末场的材料与面网比较

L381–390

## 第364批：三曲率分量与两份原档的复现入口

L391–400

## 第365批：已成井鞍差分与三列停点原件

90°与30°的原364读取入口、参数、原官方归档均沿用。M17当前结果[32297 B](results/runs/47829089007/extension-1-read-a90-M17-third-saddle-section-and-measured-same-thickness-barrier/output/a90_M17_actual_third_saddle_section_and_same_thickness_signed_pair.json)的SHA-256为`4bc478a43ae04e40e3c2149aefa4ad9a958be134490a9b9c2d7d25023ff31f99`；M15[9168 B](results/runs/47829089007/extension-1-read-a30-K81-M15-measured-minimum-and-its-two-material-sources/output/actual_a30_M15_connected_roles_and_same_thickness_signed_barrier.json)为`a250d6dd5375f28186ee424718618c04120ce3aa92607d0ce1ba210e48d0cf58`。同G3或G5内分别取saddle.source_observables减minimum.source_observables；M15→M17用M17作相对差分母，三分能均保留符号。M15单井仍不形成净垒。

[H8三列停点纯读参数](parameters/read_H080_soft_sync90_three_column_stop_and_saved_material_work_4f20805d.json)为1526 B／`17cd41264bbe754d1c9eae2ff0b46fb0913253e59a6b873a0b55631d535ea937`；[具体作业](parameters/read_H080_soft_sync90_three_column_stop_and_saved_material_work_4f20805d_job.json)调用[4325 B脚本](scripts/read_H080_soft_sync90_three_column_stop_and_saved_material_work_4f20805d.py)，SHA `12dfdc872acb1523599c860efcb698e702592312715d082b22a028ca5e4b0224`。整档验57131 B及原SHA，原两JSON与三处identity按实际存在复制；指定NPZ只报字节、SHA和原登记吻合性，大数组不提交。当前仅接收，不修改原物理数值或重新积分。

## 第367批：恢复已成三列正权源并进入原校正器

[续参](parameters/contact_H080_soft_sync90_from_the_measured_three_column_field_and_saved_positive_sources_4f20805d.json)2722 B／SHA `d6d50e53ef114c2857ae4aaabfb5ae3d281a14c6e707dad9310ee8577739bbf2`，[作业](parameters/contact_H080_soft_sync90_from_the_measured_three_column_field_and_saved_positive_sources_4f20805d_job.json)849 B／`7454a7cf32d29db0f68bc1663d04121e1f22051482c77b14889c8b5a85919021`。同名物理入口改为32873 B／`ad748fbb13686d94be844b0dbd61d1f8bd60a9422ecbef3633db544539f5ef9b`，原物理plan6253 B／fe2500dd…沿用，预算270分钟。先验原ZIP16064697167及57131 B／8053ff…，再逐验两identity、七NPZ；初场记录依据[5252 B原报告](results/runs/47833389363/extension-1-read-H080-soft-sync90-original-three-column-stop-and-material-work/output/actual_H080_soft_sync90_curvature_at_both_signed_surface_extrema.json)和[5358 B成员清单](results/runs/47833389363/extension-1-read-H080-soft-sync90-original-three-column-stop-and-material-work/output/original_H080_soft_sync90_three_column_stop_and_saved_work.json)，完整SHA在续参。恢复目录按原实x/d限定，每件记录新恢复SHA，再由原measure读取已成4／8阶响应。原临时回调在solve结束后由上下文恢复；四项源码锚与Armijo条件未改。

第369批首答采用604个实收控制。偏航约束、腰指开力与端部切力的口径见[运行记录](RUN_LOG.md)及[工程报告](REPORT.md)。

[through-369]: https://github.com/Rogerhu12/math-research-public/blob/9e7d5080dc83d50426348b603593de00e0696fd8/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md

## 第371批：只读取新鞍、复用已验井

[入口](scripts/read_a30_K81_M15_saddle_and_signed_pair_with_the_received_minimum_4f20805d.py)3104 B／SHA `9851fdf463fea5096063831276e74f3bec2d2e0e7ab992bb3e7d1e84ddd2433c`；[参数](parameters/read_a30_K81_M15_saddle_and_signed_pair_with_the_received_minimum_4f20805d.json)3326 B／`1a17e27c34740f91be627e162c04f4b455705c156f7f6bc8407a738cbf94342f`；[具体作业](parameters/read_a30_K81_M15_saddle_and_signed_pair_with_the_received_minimum_4f20805d_job.json)。原15778 B配对读取器、同母场与M13基准的SHA均不变。只下载16066719727鞍档。minimum角色先走原空档身份校验，再逐字段复用364的实际井；写出时返回其原commit/path/bytes/SHA，原井文件不复制到新目录。鞍追踪与主结果仍完整保存。两源分别取鞍减井，空间分母用新M15同一量，源分母用G5同一量；不把井的全负反力区间改写为严格零根。

## 第372批：使用已登记的三列曲率基

[续参](parameters/contact_H080_soft_sync90_resume_the_signed_three_column_basis_and_its_two_initial_material_rules_4f20805d.json)3266 B／SHA `3d4c4b10cd31f5d7a023b6b2416a38107f8437616cf651021e7ed2773005ae2a`，[具体作业](parameters/contact_H080_soft_sync90_resume_the_signed_three_column_basis_and_its_two_initial_material_rules_4f20805d_job.json)843 B／`bd96bd04f181508af5c994dd00e696aefa47bdfa01b2133f227003eff629996a`。同名入口35097 B／`bee0a6fa856b6272e9814ba774e2d5bf23f79cb04574217b5833a6eaeb302ef0`；原plan6253 B／fe2500dd…、270分钟、七极控两指簧不变。读取原364归档57131 B／8053ff…，使用其中实际三列系数、两identity七数组及G5的两阶源，完整95跨另核18062 B／`57a57e37ad4ba57c73b02bd9190e1e50a1b742202bc38ea8299e37e66adfd5f9`。当前张量须先验证旧本征对及材料jets；数学owner和重建frame／operator仍全SHA匹配。源、面网和空间2%比较照旧，新校正实际结果另收。

## 第373批：M15实际配对的分项复核

第371批读取器与参数原样复用，输出[同厚配对](results/runs/47840257641/extension-1-read-a30-K81-M15-measured-saddle-and-signed-barrier-with-the-received-well/output/actual_a30_M15_connected_roles_and_same_thickness_signed_barrier.json)及[鞍原追踪](results/runs/47840257641/extension-1-read-a30-K81-M15-measured-saddle-and-signed-barrier-with-the-received-well/output/saddle_M15_source_and_trace.json)。两规则各自对accepted_saddle、accepted_minimum的source_observables作差，空间分母取M15同量绝值；源比较分母取G5同量绝值。井的旧固定提交／路径／字节／SHA原引用保留，无重复井文件。根复算与独立复核相同；逐项数据、原档签名及局部根误差说明见[最新对照](notes/held_and_free_shell_final_comparisons_4f20805d.md#30m15同厚井鞍的净垒与分能通过)。

## 第374批：0.6 mm／80°原档纯读

[参数](parameters/read_H060_fixed_free80_after_the_resumed_measured_8192_projected_gradient_trial_4f20805d.json)1348 B／SHA `8b4a83838eb5eeaa0e78194b612e5045a35127f944df3a3372f16e9a5ddf2583`，[具体作业](parameters/read_H060_fixed_free80_after_the_resumed_measured_8192_projected_gradient_trial_4f20805d_job.json)507 B／`ee323108cc8e6ca23ce1887ca8d3ad8835d0f4065fdc4e84a60aa06c7136d9b9`。入口read_H060_fixed_free80_actual_8192_searches_and_material_cursors_after_the_retained_half_step_4f20805d.py沿用13954 B／`9cd009878143b31244bba3f6a7d145132a39302d73be41d0210156ec590ba650`。整档验16070311013的字节及SHA，复核原恢复marker；仅当前原archive变化，已有field、source、Armijo、secant及面网判据保持。实际停因与受理结果以输出原小表为准。

## 第377批：复查80°三次实拒绝

[当前原表](results/runs/47845257523/extension-1-read-H060-fixed-free80-after-the-resumed-measured-8192-gradient-trial/output/actual_H060_fixed_free80_8192_searches_and_material_cursors_after_the_half_step.json)与同目录measured_8192_decisions_0.json分别为13387 B／`199774ec2ed89715e75772fdfe2ead5df978c11200a5fc91f2a66b84452f0708`、2745 B／`6481b717301ecafa94076c3aabb302b4e890ea2627379d504808d70e0b9cddea`。按第374批原入口读取官方16070311013 ZIP；检验current.accepted_step=0、三份4436/4436、三actual accepted=false、unresolved_search.exhausted_measured_directions=true，以及独立源空、face=null。无待接材料块；拟议alpha不计实算。

[完成规则拉取索引](results/source_receipts/completed_rules_pull_history_4f20805d.json)每行含原相对路径、bytes、SHA-256、Git blob及两库完成时间；完整原文按source_commit与project_path定位，逐字节可重取。只从主树移去48份已完成非科学重复记录，原提交保留。

## 第378批：80°成对势差续算

[入口](scripts/contact_H060_fixed_free80_paired_material_differences_after_three_measured_8192_trials_4f20805d.py)、[参数](parameters/contact_H060_fixed_free80_paired_material_differences_after_three_measured_8192_trials_4f20805d.json)、[具体作业](parameters/contact_H060_fixed_free80_paired_material_differences_after_three_measured_8192_trials_4f20805d_job.json)分别为21146、4233、567 B；完整SHA见提交内容和执行manifest。原347档、374两收据及2140 B原manifest逐字校验。每新试点同一遍历以中间应力与实际Δ应变计算二次型能差；两端构形的法向差由叉积增量直接得到，接触由两端宽相并集内真实单边罚平方差给出。成对功游标与梯度游标只允许相同或前者领先一块，逐块原子保存。paired_archive可绑定以后本入口的实际归档；核entry、母场、两原收据、旧恢复marker后叠加paired/accepted/source，三个旧拒绝试点保持原签。原值与稳定差同时输出，旧拒绝状态不改。

## 第380批：返310°实际材料游标

[参数](parameters/read_H080_fixed_sync_return310_after_the_first_measured_4096_step_and_next_trial_4f20805d.json)与[具体作业](parameters/read_H080_fixed_sync_return310_after_the_first_measured_4096_step_and_next_trial_4f20805d_job.json)只绑定官方16075395115 ZIP。原read_current_held_fields_material_searches_and_source_cursors_directly_from_their_physical_archives_4f20805d.py为7965 B／`3d5c53893fc6f9c57c7641a77c7d687ef31261594c2e80997875e3ed3133831e`，输入限H080_sync310；核worker ab27f4b1…、原参数0a50cf47…及实际run/job/commit。当前7099 B原表和4167 B停止原文在02679219…的results/runs/47761076997对应case下；实际剩余材料块由本次NPZ纯读报告，不能沿用旧1815/2218。

[预取摘要原文索引](results/source_receipts/completed_registered_blob_prefetch_summary_locations_4f20805d.json)按source_commit、公共路径前后缀和各行run_and_case恢复；全部178份完整原文分别核bytes、SHA-256及Git blob。索引仅替代旧成功运维副本。

## 第381批：复用3599场的第二方向

[具体作业](parameters/contact_H080_fixed_sync_return310_resume_the_second_3599_direction_after_254_tiles_4f20805d_job.json)907 B／SHA `04830b7bbf27e768f700a377da156de8ed3bfe6c62d61c35c055167bd1f055ce`。原第329批参数及求解器不变，仅追加--later与--later-sha256，输入为[8109 B实际归档登记](results/runs/47855400582/extension-1-read-H080-sync-return310-after-one-measured-material-step-and-next-trial/output/current_H080_sync310_material_state_and_search.json)。原接续入口核extension_material_restart的同entry／原archive／原参数标记，再恢复accepted_material_field、proposals、fields和material_search_after_measured_trials；现i1试点部分积分为50736 B／1c94c27a…，起点254，不能用先前1815或403代替。完整本次原档SHA为a94d8650…，实际块数和受理链由380纯读复核。最终独立源、同场面网继续沿原门执行。

## 第383–386批：105°实场摘要与270°实际积分游标

383参数[read_H040_fixed_sync_return105_measured_fields_and_directions_after_397_tiles_4f20805d.json](parameters/read_H040_fixed_sync_return105_measured_fields_and_directions_after_397_tiles_4f20805d.json)为1789 B／d043474e…，沿用07ba59eb…原读取器。纯读档用于386的[参数](parameters/receive_H040_fixed_sync_return105_current_field_and_measured_material_search_after_397_tiles_4f20805d.json)843 B／b1f94018…及[作业](parameters/receive_H040_fixed_sync_return105_current_field_and_measured_material_search_after_397_tiles_4f20805d_job.json)515 B／11bb6966…。[摘要入口](scripts/receive_H040_fixed_sync_return105_current_field_and_measured_material_search_after_397_tiles_4f20805d.py)6418 B／SHA `1e20393309d5b9aa881a6fc2601382eb852b1fc0e99133301c78c7b861e0aa60`整档核SHA，取实际持久接受链、每步真实势差／Armijo和最新方向游标。只输出一个小JSON，原主件与侧表各留bytes／SHA，数值求解接续须取353物理归档。

384的[读取器](scripts/read_H080_soft_free270_8192_material_cursor_at_the_accepted_3023_field_4f20805d.py)8678 B／26325614…与[参数](parameters/read_H080_soft_free270_8192_material_cursor_at_the_accepted_3023_field_4f20805d.json)1310 B／19e658c5…整验354物理档：当前3023允许方向场x/d、算子、原终场均不变，8192部分源的sums／gradient／peaks逐数组核原签，完成时另核两真力数组、响应与驻定条件。只有实际存在的五个原允许成员列入恢复登记，可直接供原354的--resume使用。原G5/2048未驻记录保留。

[50份空capture索引](results/source_receipts/empty_completed_native_grid_capture_locations_4f20805d.json)以固定source_commit和公共路径前后缀还原每份原文，包含完整bytes／SHA-256／Git blob；不代替任何材料场或科学响应。

## 第388–389批：从3630块与六受理步直接接续

388[具体作业](parameters/contact_H080_soft_free270_complete_the_remaining_806_angular_source_tiles_4f20805d_job.json)920 B／0832ac2d…保原354脚本47b6e1c9…、参数b282443b…、270分钟、每块两环和14000 MiB缓存，新增--resume指向384实收13246 B／b446456d…。只恢复原五叶白名单内实际存在的36716 B部分源，继续余806块，原G3及三面网复用。

389[参数](parameters/contact_H040_fixed_sync_return105_continue_the_measured_field_and_material_search_from_353_4f20805d.json)943 B／SHA `54b1bc5a9cd9a92cb2c718fbacfd06cfa4e8a5451dce5a37b66b8f0346e62a77`及[具体作业](parameters/contact_H040_fixed_sync_return105_continue_the_measured_field_and_material_search_from_353_4f20805d_job.json)599 B／dfe2e56f…保原650允许方向与43df6036…求解器。唯一数值输入改变是later_archive指向353真实物理ZIP；按原marker恢复accepted_material_field、return105_direction_history、material_fields。386的[语义摘要](results/runs/47863845997/extension-1-receive-H040-return105-measured-current-field-and-material-search/output/actual_H040_fixed_sync_return105_current_field_and_measured_search.json)记录当前六步及各决策，纯读原完整60188 B主件eba66b3b…和七张方向记录留官方小档及逐件SHA，不再重算旧试点。

## 第395批：从三场实际当前试点恢复

[H2具体作业](parameters/contact_H020_soft_free295_continue_the_current_short_step_after_672_tiles_4f20805d_job.json)906 B／bdb66583…沿原ab27f4b1…与ab4c16ad…参数，--later签393的18862 B实表。H4的[计划](parameters/contact_H040_fixed_free75_after_20_accepted_material_steps_and_813_uniform_tiles_4f20805d.json)1505 B／231a6c86…和H8的[计划](parameters/contact_H080_fixed_free50_after_9_accepted_material_steps_and_360_uniform_tiles_4f20805d.json)1506 B／c4aa566c…只更新restart_archive为358的7115881／3337496 B原物理ZIP，原aa4f764c…程序、初始签名与270分钟／每块四环不变。仅复用各自当前点的材料和矩形；较旧不同试场独立保留。

360的[纯读入口](scripts/read_H040_soft_free270_2453_accepted_field_and_current_material_tiles_4f20805d.py)12051 B／SHA `972769f39ec4028802e2cf3a766ceb3eb32a2fd28804a0d994c53bc5e3413059`及[参数](parameters/read_H040_soft_free270_2453_accepted_field_and_current_material_tiles_4f20805d.json)1176 B／517d9965…核官方整ZIP、真实accepted_material_field、接受前缀、方向／试场、原积分块。接受NPZ先于主表落盘，两者分别核对。原割线每行2451壳分量，投影梯度2453含两簧。完成时才核终场五种力、独立源和两面网；恢复登记仅列原restore允许的实际成员。

## 第399批：直接接首个2453方向试场

[具体作业](parameters/contact_H040_soft_free270_resume_the_current_2453_curvature_trial_after_1826_tiles_4f20805d_job.json)沿用97b83d6d…原程序及e27ad274…原计划，--resume为[4444 B原档登记](results/runs/47872223732/extension-1-read-H040-soft-free270-last-accepted-curvature-field-and-material-progress/output/restore_2453_measured_field_and_material_sources.json)，SHA `ab3ebb9c1ba111789a828360cf36434a44a03baf65aef3a3cffc9cdfb7fe2ea2`。登记整ZIP为352238 B／7ac99645…，20成员逐签：原自然矩阵／材料功、初场和全步已测力数组、保存方向、两个试点、全步与缩步积分。当前37264 B部分源db1f5e60…的next_tile=1826；原measure直接读已有observed，原步长规则重现缩步后只接392块。原二簧与2451壳方向不变。
