# q151 工程分析复现说明

批次、命令、错误和改正均可从固定提交还原。以下 L 行段对应原页，共 406 行、29312 字节，SHA-256 为 `c2b6dd3e77d162f4157d38e59d6227255e3e61060d2e7bda5ca5b3550374b76b`。原页保留逐批命令、签名与历史索引。[第399批完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/30989d6390e4c03db82c4d04f11ac9c64d2ab5f9/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md) · [第1–227批完整原页](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)

[报告](REPORT.md) · [当前缺口和验收量](notes/global_4f20805d/GAPS.md) · [运行记录](RUN_LOG.md)

L1–15

## 检出和恢复

复现已发表结果时，先从对应 `run.json` 取 `source_sha` 与 `request_sha256`，检出该提交，再按登记的参数、物理前驱与整档／成员签恢复输入。工作目录是 `topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202`；示例中提交对应399。

```sh
git clone --filter=blob:none --sparse https://github.com/Rogerhu12/math-research-public.git
cd math-research-public
git sparse-checkout set topics/visible-flex-held-10pct/scripts topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
git checkout --detach 30989d6390e4c03db82c4d04f11ac9c64d2ab5f9
cd topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export Q151_CACHE=/tmp/q151-inputs Q151_OUT=/tmp/q151-mechanics-output
mkdir -p "$Q151_CACHE" "$Q151_OUT"
python scripts/recover_inputs.py --cache "$Q151_CACHE" --archived-basis
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
```

L16–40

## 当前数值作业入口

当前作业清单按 `job.name` 取稳定的 `script` 和 `args`，把 `{task}`、`{cache}`、`{grid}`、`{out}` 替换为本次工程目录和独立工作目录。399使用原360物理算法，`--resume` 指向352238 B物理ZIP的20个实际成员；395纯读登记本身4444 B，SHA-256 `ab3ebb9c1ba111789a828360cf36434a44a03baf65aef3a3cffc9cdfb7fe2ea2`。395三项物理续算分别从672、813、360块恢复。[当前作业清单](parameters/extension_jobs_4f20805d.json) · [399作业](parameters/contact_H040_soft_free270_resume_the_current_2453_curvature_trial_after_1826_tiles_4f20805d_job.json) · [399实际恢复登记](results/runs/47872223732/extension-1-read-H040-soft-free270-last-accepted-curvature-field-and-material-progress/output/restore_2453_measured_field_and_material_sources.json)

L41–50

## 按物理问题复现

L51–59

## 既有报告与专题引用的命令

L60–63

### 6.1 自然 A 的初始释放与实际候选加密

L64–67

### 6.2 自由自然 B 的候选与加密

L68–71

### 10.5 跨运行器的实际积分坐标与续段身份

L72–75

## 11. 自由瓣幅与腰部滑动接触补算

L76–79

### 11.5 相位试函数采样与加载步长分开

L80–83

### 11.53 第四十计算批：实际L4、相位轴与原厚度后继（4f20805d）

L84–87

### 11.69 第五十六计算批的手力、真实折点与固定相位几何（4f20805d）

L88–91

## 稳定单项作业与数值验收

以399为例。复现其他作业时改用其稳定参数文件。

```sh
job_path=parameters/contact_H040_soft_free270_resume_the_current_2453_curvature_trial_after_1826_tiles_4f20805d_job.json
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

L92–121

## 从已保存的原件生成正式小表

L122–125

## 第228–285批的历史命令

L126–129

## 第286–315批的稳定命令与来源

L130–133

### 最新受理的载荷表和同厚净垒

L134–137

### 第316批

L138–141

### 第317批原件与单井对照

L142–145

### 第318批当前2447场

L146–149

### 第319批原任务修复

L150–153

### 第320批

L154–157

### 第321批原模型身份修复

L158–161

### 第322批原270°停点

L162–165

### 600控制载荷库存

L166–169

### 第323批两邻角

L170–173

### 第324批当前2752游标

L174–177

### 第325批两份原档

L178–181

### 第326批最小续算与原档读取

L182–185

### 0.2 mm固定同步三点确定性小表

L186–189

### 第327批

L190–193

### 延续328：五个实际停止档和同650空间的材料校正

L194–197

### 第329批：五个原材料搜索的续算

L198–201

### 第330批：30°M13同厚双根的接收

L202–205

### 第331批原规则拉取

L206–209

### 第332批：30°原鞍支第三截面

L210–213

### 第333批两项独立入口

L214–217

### 第334批：603控制与同母125°

L218–221

### 第335批：只取三个已完成的源与面网原件

L222–225

### 第336批：原332同厚M13鞍点小表

L226–229

### 第337批：2447允许方向下的原源与表面小表

L230–233

### 第338批：从已签1443块接至完整G5/8192

L234–237

### 第339批：3023场原末点与独立源游标

L238–241

### 第340批：受理终场的两个独立积分及两项面网比较

L242–245

## 341. 读取90° M17续鞍与同厚有符号能垒

L246–249

## 342. 读取30° M15共母及已存幅值导数

L250–253

## 343. 同厚90° M17第三截面从108块恢复

L254–257

## 344. 读取0.6 mm固定指距／下极自由80°的实际材料搜索

L258–261

## 345：30°同厚M15井、鞍两支

L262–265

## 346：125°实际归档读取

L266–269

## 347：复用原8192校正入口与实际部分积分

L270–273

## 348：返105°方向与材料实场读取

L274–277

## 349：由固定原件生成604控制表

L278–281

### 350：四个材料校正归档的纯读取

L282–285

### 351：两个实测表面峰的六分量曲率核对

L286–289

### 352：已完成270°材料源的原件恢复

L290–293

### 353：返105°第三方向的真实材料尾部

L294–297

### 354–355：独立角源及已生成四案回执

L298–301

### 357：恢复原数值库顺序后执行351原命令

L302–305

### 358：四个保存场按实际游标继续

L306–309

### 359：一次接收各物理档案的当前场

L310–313

### 360：续用已完成的六曲率材料功与自然矩阵

L314–317

### 361：正文去重后的出处

L318–321

### 362：0.8 mm软指同步90°的原档小表

L322–325

## 第363批：重放90°软指同步末场的材料与面网比较

L326–329

## 第364批：三曲率分量与两份原档的复现入口

L330–333

## 第365批：已成井鞍差分与三列停点原件

L334–339

## 第367批：恢复已成三列正权源并进入原校正器

L340–347

## 第371批：只读取新鞍、复用已验井

L348–351

## 第372批：使用已登记的三列曲率基

L352–355

## 第373批：M15实际配对的分项复核

L356–359

## 第374批：0.6 mm／80°原档纯读

L360–363

## 第377批：复查80°三次实拒绝

L364–369

## 第378批：80°成对势差续算

L370–373

## 第380批：返310°实际材料游标

L374–379

## 第381批：复用3599场的第二方向

L380–383

## 第383–386批：105°实场摘要与270°实际积分游标

L384–391

## 第388–389批：从3630块与六受理步直接接续

L392–397

## 第395批：从三场实际当前试点恢复

L398–403

## 第399批：直接接首个2453方向试场

L404–406

## 第408批：复用完整3023场的8192材料源

物理入口与388参数保持原签；使用[806块接续作业](parameters/contact_H080_soft_free270_complete_the_remaining_806_angular_source_tiles_4f20805d_job.json)的全部参数，已有3630块不重算。实际[运行清单](results/runs/47865030423/extension-1-H080-soft-free270-complete-the-remaining-806-angular-source-tiles/run.json)列原worker `47b6e1c9…`、参数 `b282443b…`、恢复登记 `b446456d…`及完整输出签。原物理ZIP为16086099962／135414 B／`f01b96f292376874cbb70b0c5ccaa797bb463c3516273cfd775ea5583dfc720d`。后续邻角要取此物理档，原270°末场及五个主力分量仍按339／324的原登记恢复；此档另存G3与8192两组壳／投影力和两张原面网。

411的两邻角分别使用[275°加载参数](parameters/contact_H080_soft_free_loading275_from_the_3023_field_after_the_388_material_source_check_4f20805d.json)及[265°局部卸载参数](parameters/contact_H080_soft_free_local_unloading265_from_the_3023_field_after_the_388_material_source_check_4f20805d.json)。两者只在目标角上不同，均从已核同一270°场出发。原worker SHA-256 `2d16026663cf343eb88b81f3fd59ac8bedd7e1a2a5dd4f3a5ee75fe6e7afe74b`；各job完整列--plan、270分钟、两环及14000 MiB缓存。265°是该去程270°的局卸，不能等同整圈返程265°。

416的[四块作业](parameters/benchmark_H040_fixed_free75_four_original_material_tiles_after_the_813_tile_cursor_4f20805d_job.json)设置60分钟。程序从原395参数恢复已保存的i20/α1试点，在新完整积分前拦截；取同一813游标后的4块，对实际串行程序与两独立exec进程逐项核全能、弯能、1830梯度、面积与三面有号峰，另比较原序累计哈希及原partial整文件SHA。结果适用范围仅这四块；源码与参数SHA列在作业和运行清单。

416的实际结果按上述命令和源提交a91efd8ae93aac81692d1789ddff022ab0936d88生成；[运行清单](results/runs/47887003423/extension-1-benchmark-four-original-H040-free75-unaccepted-trial-material-tiles/run.json)给出程序69783985…、参数d6924789…和9849 B结果2025140f…的完整SHA。执行比较归档为16090668614／7828 B／`a584d2e8a7f174a348b95ecb7021316f5f58fd1fa5a2d9e575b8ec51e3499408`。四块局部窗均未活动；同算法的新区域应先核该区域原块输出，不能以这四块替代原物理收敛检查。

## 第428批：接收372的当前材料场与未完试点

使用[具体作业](parameters/read_H080_soft_sync90_654_accepted_field_and_positive_material_cursors_4f20805d_job.json)。入口 `read_H080_soft_sync90_654_accepted_field_and_positive_material_cursors_4f20805d.py` 的SHA-256为 `580ae0e06a51f3d70eec99cac77ef2c401e16334f473dfa5c918de4313849390`，绑定参数为 `bb82de1e27c9393c0421fa6180ee0926a87f131bc21a9c59cd7e1fb75b6d8322`。它用 `--plan`、`--plan-sha256`、`--grid-dir`、`--out` 读取原档；不做新材料积分。物理归档16094144953为1164613 B，SHA-256 `fd67b0baa66b3405a04d5cc0e3dc8310326ae9f891d69f1ac2a2d37af4b8dda5`，绑定run47841377866／job146705763014及源提交48543ac9bb6c158f83c57cd318d532c8d0aec2d5。先认最新受理NPZ及两簧状态，再核其原力、当前方向与未完试点；接受步数或工作流成功本身不表示驻定。

原372输出清单现在可由其路径中的固定Git链接整件取得；`restore_archived_run_manifests_4f20805d.py` 也能按[独立小登记](results/source_receipts/archived_completed_held_material_search_manifests_428_4f20805d.json)复原。该变动不影响读取官方ZIP内的原清单和数组。18份较早已完成发布事务的指针、原字节与完整摘要同样由[登记](results/source_receipts/archived_completed_publication_sources_271_to_293_4f20805d.json)复原；未重新计算原结果。

## 第432批：保持原试点，改进下一方向的矩阵表示

[H080同步续算作业](parameters/contact_H080_soft_sync90_continue_the_1915_tile_trial_then_registered_fine_gram_4f20805d_job.json)使用入口SHA-256 `184a1ac6161fd9bc39219b08fdd496f4e2269482cf46dccfe111ab4040f40f75`、参数SHA-256 `327bea3aae4af22bdb0f0cb4de5c59e43aee01568b433ed251150a81ed61cdf8`，保留654物理分量、647壳方向及两簧。实际恢复登记为7032 B／`aa9b41895d354736b6695392d5b85e1416f11f7f6d3af6eb29a6b677bc868702`；先完成原i7缩步的303剩余均匀块和95跨，再作原Armijo判断。新提方向才用已有细材料自然Gram；W、A、H0、物理算子、真实正权能量／梯度和验收门均不变。该参数只改变校正算法的初始方向模型。

[H060成对功纯读作业](parameters/read_H060_fixed_free80_actual_8192_paired_material_work_and_accepted_fields_4f20805d_job.json)的入口SHA-256 `3ae5216f44caeabc663c881692be7b8b93d1042fee22343bdef11387db525ff0`、参数SHA-256 `f9a59a69dbdd809ff468cc8095e6c5c3ea976c40fc89032b99431e2cfc943b0e`；直接核验378官方ZIP，不依赖本次失败的main结果发布。只有实际受理指针与系数场一致时才列为已接受场；未提交的Armijo候选单列。


### 434：同一个3333块试点与381档案

H060/free80沿用378原worker（21146 B，SHA-256 9012c6ed0871d467670c2100ae6b7cf89d668409588bd79196f0e4d63300f2b8）。新参数[parameters/contact_H060_fixed_free80_resume_the_paired_8192_trial_after_3333_material_tiles_4f20805d.json](parameters/contact_H060_fixed_free80_resume_the_paired_8192_trial_after_3333_material_tiles_4f20805d.json)为4625 B／8bba37b7c508db856c83953c69821e2a80d778ba4f010822e10a9169d13ffa09；只改paired_archive为实际378档16098041805。原current、decisions、基底、方向和判据不变。新job为565 B／b6a04df6fc9156e4f9b250bfec2db7bf702dbd4a2744185cbdd6d487b06acd20。原accepted step0保持；未判试场d83ef1e8…与方向3fe3bb03…、α=1保持，梯度和成对势差从零基块3333接至4435，各余1103。已算块不再积分。432纯读回执为13662 B／e64b7811b0c714a0c175c3427d29660eb6f8af680b1cb8b98e7a6c0404712cf8，读取新增积分0。

H080固定同步返310°以382原只读worker（3782 B／4f65d3cd1ff7e6c06a66b7bbe5226782d72292d953277b5f326c2192e0f2682c）读取实际381档。参数[parameters/read_H080_fixed_sync_return310_material_sources_and_search_after_the_381_measured_restart_4f20805d.json](parameters/read_H080_fixed_sync_return310_material_sources_and_search_after_the_381_measured_restart_4f20805d.json)为2778 B／d1234688dc3de980e449c0d0ab312a67a58bdb50e403c5290c16b58cc87a95d9；只把模板expected_execution及archive绑定381的真实run/job/source与ZIP签名。job506 B／e5339de5212b988436a9620fee07fd6d05b5f9887ea8c16a9065323fdc40e6ab。先检查archive_read_complete、当前受理指针、方向与源游标，再决定是否用已核426细Gram方案；原254块游标不再重启。


### 435：真实207块续算与604峰值图

返310°[参数](parameters/contact_H080_fixed_sync_return310_finish_the_2011_tile_original_trial_then_registered_three_column_gram_4f20805d.json)（2667 B／91e5c05c046457d9c5b6684c602fcaf7299ce65e24c0f34835cd9de74a53e391）只把426模板archive绑定381档16098319470、current_receipt绑定434实读8914 B／7659157e31d378fa691a1a6d33a831c7ae1456d7bc94f0ccacc4ec754da6ce8d，continued_archive保持null。脚本14979 B／11c966f9b37e7aab13749e50cca52866da9d2963a8beccd2466b410c208e190b恢复原i2的δ、α1试点和零基2011至2217共207块。原方向接受或耗尽前不换新Gram。以后该适配器归档由9809 B／c7e9204cb5017f2cbe7659d45734ec93d52448e5e91b5d05e05703ac72b6b363的专用纯读入口接收，模板只供绑定真实run/job/source/ZIP。

从本工程目录执行以下命令，只绘已有604数据；四份输入的提交号、字节和SHA均在参数内：

```bash
python scripts/plot_measured_opening_loads_and_upper_pole_torque_on_sixteen_grip_paths_4f20805d.py --registration parameters/plot_measured_opening_loads_and_upper_pole_torque_on_sixteen_grip_paths_4f20805d.json --sha256 5aee8fc2091093d4eade13f07075cfd6f902b3c67fbf6c44ec18c5feea0a5e5b --out results/held_loads_604_4f20805d
```

脚本10223 B／f5b08fce5c1ca5e579dd7d1e9e8d240767031946362947ecb32a34c6f362b342未改，参数1168 B／5aee8fc2091093d4eade13f07075cfd6f902b3c67fbf6c44ec18c5feea0a5e5b。输出与[图源登记](results/source_receipts/measured_604_grip_load_figure_sources_4f20805d.json)对应，图是16案采样峰比较；完整圈／前缀、腰指／端部及去返按图注和CSV分列，未添解点。

H060若后来从非零accepted step继续，可用[scripts/contact_H060_fixed_free80_restore_the_committed_8192_pointer_with_its_paired_archive_4f20805d.py](scripts/contact_H060_fixed_free80_restore_the_committed_8192_pointer_with_its_paired_archive_4f20805d.py)。参数另绑定同档paired_field_receipt，逐字节验证accepted.json与accepted.npz，仍调用冻结378；纯读入口在同脚本，以实际wrapper身份和冻结方向身份分别核验。该条件入口本次未投入物理运行。

### 439：13步原场续算与399实际材料档

H040固定／同步返105°用[续算参数](parameters/contact_H040_fixed_sync_return105_resume_13_accepted_material_steps_and_1135_uniform_tiles_4f20805d.json)（939 B／97bff06a0316e58e62d19abbee956a60dea4f64538e699a01cb9d48e6a883960）及同名job，仍调用43df6036e512a8caae16ee80115024f6333529a6c0e916ad04428e6fa74e8132的原物理程序，270分钟、每块4环。只换later_archive至389真档；父场、657物理分量、650方向、7约束行、自然矩阵和能量门均原样。从第1135个已存积分块之后继续，不重积已受点。

H040软指／自由270°用[实际399纯读参数](parameters/read_H040_soft_free270_actual_399_curvature_field_and_saved_material_search_4f20805d.json)（1174 B／d20e396264027e92e0d9b6642fcb7726375ed8be5979e89cf5524f6d3053dade）。入口394为12051 B／972769f39ec4028802e2cf3a766ceb3eb32a2fd28804a0d994c53bc5e3413059，参数仅绑定真实399工件。用--plan、--plan-sha256、--grid-dir、--out；读取accepted指针及原成员，产出实际JSON和逐件恢复登记，不做物理积分。

## 第440批：原JSON搬运与H040软指270°的已存搜索

先运行现有 `scripts/restore_archived_run_manifests_4f20805d.py`，恢复300–306批七份启动来源原文并校验字节、SHA-256与Git blob。新登记 `results/source_receipts/archived_completed_launch_sources_300_to_306_4f20805d.json` 的SHA-256为 `ea0050a1fe66d2054443ae71be9326109597b1f7ea41af5fdf9af9af2cf28566`。旧原文固定在1256228ff0ef0bd5dffff5566b4d5afb287d76b3。

438四JSON通过 `parameters/receive_the_four_original_438_held_field_json_members_4f20805d_job.json` 运行，参数SHA-256 `a4498244c8107bc704cec9a4072313da414c5936c0079c2d004d0f79603814be`，脚本4306 B／`525b38715c6cd76638176fea31f583ffc45c3630f08fcfed7ab15db3076f31b8`。只下载核对25340 B原ZIP与四个JSON成员，输出原字节及来源索引。无新积分或平衡。归档七字段、三项395物理来源及两个既有下载模块的SHA均在参数内。

H040续算见 `parameters/H040_soft_free270_curvature_direction_model_after_the_original_material_search_4f20805d_job.json`，参数2736 B／`312d14728a120ed6818eac5ab7ab3277dc05d423b0c0cb771919118a4f9e6455`，程序沿用21840 B／`184a1ac6161fd9bc39219b08fdd496f4e2269482cf46dccfe111ab4040f40f75`。从399的723465 B物理ZIP、439实场和37成员恢复登记读回。保留1个已受步、i1方向及其759/2218积分游标；不从初嵌入场重新启动。细自然Gram仅用于后续新方向，原材料功、允许空间、真实余力、源比较和面网门槛保持原值。每个job文件给出完整CLI参数，`{cache}`、`{grid}`、`{out}`使用独立临时目录。
