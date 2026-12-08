# q151 工程分析复现说明

## 完整历史与当前来源

[截至440的完整命令、失败与恢复说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)，19908 B，SHA-256 `6e6144b978d56d693db26d764f4896c8be637f8e42fe1762e45664df88654907`。旧命令及更早固定版本索引均保留于该版本。复现某个已发表结果时，先从其 `run.json` 取实际 `source_sha`、程序和参数SHA，检出该提交；本页的441作业只用于本批登记的真实断点。

[报告](REPORT.md) · [当前精度与剩余检查](notes/global_4f20805d/GAPS.md) · [运行记录](RUN_LOG.md) · [当前作业清单](parameters/extension_jobs_4f20805d.json)

## 检出和恢复

以下在独立目录执行。先读公开根README全部规则和授权段；进行中至少每小时pull main，逐次核根README，有变化则读差异并依新规矩执行。工程文件均在本目录；课题README、QUEUE和研究会话文件不改。复现固定来源时可另建detached检出，保留用于规则检查的main检出。

```sh
git clone --filter=blob:none --sparse https://github.com/Rogerhu12/math-research-public.git
cd math-research-public
git sparse-checkout set topics/visible-flex-held-10pct/scripts topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
git pull --ff-only origin main
cat README.md
cd topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export Q151_CACHE=/tmp/q151-inputs Q151_OUT=/tmp/q151-mechanics-output
mkdir -p "$Q151_CACHE" "$Q151_OUT"
python scripts/recover_inputs.py --cache "$Q151_CACHE" --archived-basis
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
```

恢复器对来源正文、已归档run清单及成员逐件核字节、SHA-256和Git blob。307–310与313的新小登记为 `results/source_receipts/archived_completed_launch_sources_307_to_310_and_313_4f20805d.json`，SHA-256 `b7e1e90ae204adfd009152bd7d8d813213f71daf2d891a8818337fcb5c1c3db1`。原正文固定在1256228ff0ef0bd5dffff5566b4d5afb287d76b3。八份较早的操作／运输目录以固定原件指针保留；同一恢复器在读取目录记录前，按嵌入的八份原件和指针大小、SHA-256、Git blob白名单恢复并重验，原目录正文及原记录校验不改。恢复步骤的输出列restored_bookkeeping_catalogs；未知内容或符号链接直接失败。禁止拿外层搬运ZIP替代登记的原物理ZIP，也不把不同试点的积分游标拼接。

## 441四项稳定入口

| 作用 | 脚本／参数 SHA-256 | 具体作业 |
| --- | --- | --- |
| H2四步后的4096材料搜索 | 3867619f6faa00c34432fa9c00d5593217248a6e8088d895fd00849830c1d6d6／4e108fd117f18510f148eb2540cd92b668f1e369a6fee93ce564871724e0ab06 | [H2作业](parameters/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d_job.json) |
| H4三十二步后的正权材料搜索 | 07b6eb000596955cbe75b01ab166043334eeaad6378658a3aa90cf79e369fdb0／01df70e5ef832e9cef3b3a18b5038da5ccd36ea1b50b85499125a2fe02b1e99d | [H4作业](parameters/contact_H040_fixed_free75_positive_steps_from_measured_projected_residual_secants_4f20805d_job.json) |
| H8十三步后的正权材料搜索 | 同上／08900b6e63cc7f8a3ed5ba2dc6d421dce65ae41d6fe83e1b340df04e4430f2c1 | [H8作业](parameters/contact_H080_fixed_free50_positive_steps_from_measured_projected_residual_secants_4f20805d_job.json) |
| 411两个原始邻角档的纯读取 | 55e67135a81a932f789f2d9945abf26c97d336ce301909d64051d0b6ff639b01／3f756f760f126bf2553c9c2444a4c7d9f7a75bf184bbf7226af814b137d38b07 | [邻角作业](parameters/read_H080_soft_free_two_local_neighbour_fields_after_the_411_continuations_4f20805d_job.json) |

所有CLI参数以各job JSON为准，包含脚本、参数路径、参数SHA和270分钟墙钟等原设置。每个独立作业使用独立out/grid目录；原档恢复由签名参数控制。以下从工程目录执行一个具体作业，其余仅替换job_path：

```sh
job_path=parameters/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d_job.json
python - "$job_path" <<'PY'
import json, os, subprocess, sys
from pathlib import Path
task = Path.cwd().resolve()
job = json.loads(Path(sys.argv[1]).read_text())
out = Path(os.environ["Q151_OUT"]).resolve() / job["name"]
grid = out / "grid"
out.mkdir(parents=True, exist_ok=True)
grid.mkdir(parents=True, exist_ok=True)
paths = dict(task=str(task), cache=str(Path(os.environ["Q151_CACHE"]).resolve()), grid=str(grid), out=str(out))
args = [value.format(**paths) for value in job["args"]]
subprocess.run([sys.executable, str(task / "scripts" / job["script"]), *args], check=True)
PY
```

## 必须保留的恢复身份与验收

H2参数的measured绑定440接收的438原JSON，paired_archive=null；400经该原JSON取得395物理ZIP，并先完成i4两短步192/2218的原搜索。paired_archive只可用于以后真正由400自身生成且带对应来源标记的档案。H4/H8的407参数measured同样固定绑定438，archive固定绑定395；以后同适配器接续只改continued_archive，不能把measured替换为另一回执而改变原来源标记。

407先恢复当前direction和trial，不重标32／13行历史；后续选向才由两端同规则实测projected_total构成割线。395恢复范围含accepted_material_field.npz、material_fields及held_material_search中的登记JSON/NPZ。最新物理ZIP若已有独立源或面网，先直接提取并核验这些成员；不可假定再次续跑会自动回拷全部顶层面网。

纯读先确认真实run/job/source、ZIP与成员SHA、最新受理x/d、历史前缀、方向、试点与游标。主残差门2×10⁻⁵；独立积分源、公共表面网及相邻空间各用原2%相对差，零分母列绝对差。只通过其中一项就只报告这一项。411的265°是局部卸载，270°已接受母场不重算。

## 已完成结果的使用

604个高阶受控点的16握法载荷图已在435生成并逐项核对；本批不重画。750条幅值数据、六规格只控方位往返、临界厚度及30°M15／90°M17同厚净垒，按REPORT中的原结果和来源使用。大数组不提交，保存生成程序与原档／成员哈希；不把有限精度的驻点、峰值或无分辨能垒写成证明。

### 6.1 自然 A 的初始释放与实际候选加密

原命令见[固定完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#61-自然-a-的初始释放与实际候选加密)，其历史索引保留K8候选和K24/K32实际候选加密。

### 6.2 自由自然 B 的候选与加密

原命令见[固定完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#62-自由自然-b-的候选与加密)。

### 10.5 跨运行器的实际积分坐标与续段身份

原身份核对及更早命令见[固定完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#105-跨运行器的实际积分坐标与续段身份)。

## 规则拉取记录

[R132原始规则回执](results/runs/47761635857/extension-29-rules-refresh/output/rules.json)记公开／私有仓库的实际只读稀疏检出、pull时间和三份README blob。2026-12-07 22:38 UTC两仓完成，均未变。自动计算工作流只写本工程目录，令牌不写入文件或提交。

## 442两邻角恢复入口与未绑定纯读

[265°原游标续算](parameters/contact_H080_soft_free265_resume_five_joint_trials_after_3616_of_4436_tiles_4f20805d_job.json)及[275°原游标续算](parameters/contact_H080_soft_free275_resume_five_joint_trials_after_1184_of_4436_tiles_4f20805d_job.json)保留原411脚本与原plan路径/SHA，只追加`--resume`和`--resume-sha256`。265°恢复回执599 B／`271203da11479f6654d8d789400f7c696987169a31d72bb5e34f9d7730b6ece2`；275°591 B／`28c365ff7634263ac77b9d23c01f383e2977b37d3a1e20fd66f6e2eaed39f95e`。恢复器会核实际run、source、case、停止状态、ZIP字节与SHA，再核场、梯度、候选和积分游标。原plan路径属于恢复身份，不另起同文参数名。265°是由270°母场局部卸载。

[H020成对功纯读](scripts/read_H020_soft_free295_accepted_field_and_paired_work_4f20805d.py)、[固定指距总梯度纯读](scripts/read_fixed_free_total_gradient_material_fields_and_searches_from_their_signed_archives_4f20805d.py)、[细自然Gram纯读](scripts/read_held_surface_curvature_field_and_saved_fine_gram_search_4f20805d.py)只验证并整理实际归档，不积分或求新平衡。同名`_template.json`保留null归档；待真实任务结束，核run/job/source、归档id/name/bytes/SHA及数值步状态后再绑定。前两脚本本次仅做静态来源契约核对，未报告运行通过。400此版专用于441首次成对功；407未来续算保留原438测量和395档身份，只更换continued_archive；425检查自己的原点标记及当前细Gram来源。

[R133实际规则回执](results/runs/47761635857/extension-30-rules-refresh/output/rules.json)记23:37 UTC两仓真实pull及README未变；下次须早于2026-12-08 00:37:47 UTC。

[返105°实场纯读](scripts/read_H040_fixed_sync_return105_current_650_field_and_progress_from_the_measured_1135_tile_trial_4f20805d.py)承接437读取的13已受步与1135块原候选。同名参数模板的source/run/job/archive待实际439归档绑定；不把原390的6步/954块断言直接用于新场。

## 443扩展固定原文恢复

恢复器的固定名单由8份扩为16份，新增的8份目录原文均按同一不可变提交1256228ff0ef0bd5dffff5566b4d5afb287d76b3恢复；每个入口同时登记原路径、字节数、SHA256和Git blob。先完成目录恢复，再运行原记录校验器。下一次纯读准备步骤将实际检验新增名单；当前只记录静态核验。工作流发布仅暂存本次results/runs目录及所属manifest，在最新main树上重建，恢复的目录原文不作为新输出发布。

[六份纯读源码编译入口](parameters/compile_the_six_registered_pure_archive_readers_without_numerical_execution_4f20805d_job.json)只调用Python编译器核固定源码语法；不导入模块或执行物理／读档函数，数值计算数为零。

## 444实际执行核验

443的恢复步骤与六源码编译已实际成功（run47950665660／job147087679309），[编译报告](results/runs/47950665660/extension-1-compile-six-pure-archive-readers-after-sixteen-catalog-recovery/output/pure_archive_reader_source_compilation.json)列每个源码的字节、SHA256和编译状态。实际恢复计数为16目录／7807登记原文／516所需固定来源／5本次取回，数值重算0。16个主线目录入口在较早规则作业及443发布后均按实际树元数据核对，未被恢复原文覆盖。编译只验证语法；各物理归档的运行验证仍由已登记的纯读脚本完成。

[R134两仓实际pull](results/runs/47761635857/extension-31-rules-refresh/output/rules.json)于2026-12-08 00:07:33／00:09:27 UTC完成，根与课题规则未变；下次真实pull须早于01:07:33 UTC。

## 445：真实432归档入口

[软指同步90°纯读参数](parameters/read_H080_soft_sync90_actual_field_and_fine_gram_search_after_the_432_continuation_4f20805d.json)绑定run47907403362／job146935583633／源b7c76a2eb4d9e24f40982cadca655e49e7c7d980及实际ZIP16119479621（1003497 B，SHA256 a854aac7b304da49935e22c0f0d09054bb9b4d1ca0f5ff793109a2c686f3235d）。原物理步骤到时，保存及发布成功。读取器校验425标记、九份冻结场／工作成员、原受理前缀与当前材料游标，然后给出实际场及恢复登记。驻定与独立源、面网是否完成由输出决定。

R135在00:39 UTC完成双仓真实pull，三README未变；[实际规则原件](results/runs/47761635857/extension-32-rules-refresh/output/rules.json)。下一次真实pull须早于2026-12-08 01:39:30 UTC。

### 446：恢复432的十二步受理场

用 `parameters/H080_soft_sync90_continue_twelve_accepted_curvature_updates_and_the_1979_tile_trial_4f20805d_job.json` 登记的原425入口执行；`--request` 指向同名物理参数，SHA256为 `faa9e3307ad5fbb972096c14ab0bd5e6d12d45b2c973b95c6c3fa920ce4c500a`。相对432原参数仅三个continued字段更新，原frame A/W/H0、两簧、端点、主源g5t512_rect8和4/8矩形源保持精确身份。445实际接收JSON与恢复清单分别为 `5561a715e7f67ac2542d857c2e2679eff75945c3eb08c058955b8320694a3ed5`、`862d40e9792f7a04dfc8f613501c564386a2799b2e79cfc84c2509b6374742bb`，见 [当前场](results/runs/47956759518/extension-1-read-H080-soft-sync90-432-field-and-fine-Gram-material-search/output/actual_held_curvature_field_and_fine_gram_search_registration.json)。续算先复用i12同一alpha、x/d与1979/2218累加器，不重选或丢弃旧试步；原主场尚未驻定，不能走后处理早退路线。旧646允许方向的四源三面结论保留，654物理／649允许方向的新面读数仍待求。

### 447：两份已完成物理归档的纯读取

`parameters/read_H060_fixed_free80_paired_work_and_8192_field_after_the_434_continuation_4f20805d_job.json` 使用379纯读器（17814 B/3ae5216f44caeabc663c881692be7b8b93d1042fee22343bdef11387db525ff0），绑定434实际成对功ZIP；参数SHA256 `4c0e5e1d9f944e66933dfa34dc1e075fb821ba314097b97981f4efa06ccc21f4`。

`parameters/read_H080_fixed_sync_return310_field_and_three_column_search_after_the_435_continuation_4f20805d_job.json` 使用435专用纯读器（9809 B/c7e9204cb5017f2cbe7659d45734ec93d52448e5e91b5d05e05703ac72b6b363），绑定435真实三列方向ZIP；参数SHA256 `d25aaa79eafe70064c148252e69d20ab61675f1a318b354c8b5d1f51fc6d7c30`。后者同时读取原方向与fine-Gram方向的身份，不能用只识别旧381的读取器。

两者只下载并验证原归档、读取实测JSON/NPZ，均不产生新物理积分或平衡。H6后续若step>0，`contact_H060_fixed_free80_restore_the_committed_8192_pointer_with_its_paired_archive_4f20805d.py` 的`--request`为物理模式、`--plan`为相应新外层ZIP纯读模式；参数须有`paired_archive`及`paired_field_receipt`，两者与实际379输出严格一致。细节见 [当前checkpoint](notes/batch447_root_runtime_incremental_checkpoint_4f20805d.json)。

447恢复器更新为85744 B/3644bc491114403ad4e05fdc0f9952b8226234b6b173558c27fe5becbfb06a56，增加四个来自固定1256228ff0ef0bd5dffff5566b4d5afb287d76b3的旧目录位置签件。原件bytes/SHA256/Git blob及指针对应签件均在当前checkpoint内；启动阶段先恢复精确目录，再执行原schema、owner和逐记录校验。实际恢复20目录的证据需读本批准备步骤，不能把静态源检查当作运行成功。


### 448：主场已驻后的源恢复与四步细方向接续

[H6源与面接续](parameters/contact_H060_fixed_free80_continue_independent_sources_at_the_accepted_8192_field_4f20805d_job.json)用6524入口的`--request`模式，参数4925 B/8a16b74bb58de0cd6d339eb9104f8332fcf60aa8bec607a682e16f6b511a20ba。`paired_archive`指434，`paired_field_receipt`指447纯读；原成对功marker不变。包装器先让原378恢复NPZ和源游标，再逐字节补同ZIP的accepted.json，验证step=1及x/d/g/field；沿原执行入口补G5/4096余1396块、G3/4096和原面网。后续纯读必须用同包装器`--plan`模式并把producer登记为6524源码，不能冒充原378外层job。

[H8返310°续算](parameters/contact_H080_fixed_sync_return310_continue_four_accepted_steps_and_1997_trial_tiles_with_registered_three_column_gram_4f20805d_job.json)只替换原435参数的continued_archive，SHA256 2c1dc942e59412f39649633fb8caaa7187e73dadecb2553e26583d9925672efa，原marker及381 baseline保留。原435纯读已经支持previous_receipt；下一实际归档用447四步回执作为前缀。当前源与面未通过，不据小载荷变化判定驻定。

[H4完成档纯读](parameters/read_H040_fixed_free75_total_gradient_field_from_the_completed_441_archive_4f20805d_job.json)参数2009 B/8707b67c16ff4bb50579350b4467dd080d307e54bb3329f100d899d7290ab7ef；既有407 reader单案例直接验证ZIP和原395/407 origin，当前441的发布失败不要求构造未发布run.json或重算。输出current_H040_free75_total_gradient_field_and_search.json由实际执行确定。

447的20目录恢复已实测成功：7817原登记，526固定来源、15本次取回、0数值重算。446初始方向模型恢复失败另列在RUN_LOG和checkpoint，未修改检查条件。R137两仓实际pull时间及规则哈希沿用447，下次真实pull须早于02:40:18.254 UTC。


### 449：二十八目录固定原文恢复

另八份已完成bookkeeping目录共475788 B、1148条原记录，均在固定1256228ff0ef0bd5dffff5566b4d5afb287d76b3逐字核验，并对当前主线字节数/Git blob复核。以4606 B位置指针替代，恢复器仅追加2790 B八个静态tuple及20→28说明；原schema、owner、记录、大小、SHA256与Git blob校验不改。新恢复器88540 B/caaf87da1450844f08b4c9bcb5869126fed038c7678f663debb94d31de53443e。确切清单与指针摘要见449 checkpoint，实际28目录运行核验留给下一准备步骤；不把静态签名核对当作执行成功。


### 450：原i12与投影模型的有限诊断

[预检入口](parameters/read_H080_soft_sync90_saved_i12_direction_and_rebuild_the_signed_shell_projection_4f20805d_job.json)绑定原432、446参数与446实测模型。脚本SHA256 4f40e89041674a4abec1bb4ff12e7895b5afe2aaaffd3a3d21b621ef5c3fcbb8；参数70b564f7e6645bb04b5e1d30f8c98b95412fa5bd5b3feea9cb9e8cf8de3b41fa。输出H080_signed_i12_direction_and_projected_shell_model_preflight.json先保存A段原档验真，再分别记432/446入口captured或blocked及真实堆栈。只存真实数组到归档，不提交数组；没有新物理试点或平衡。返回成功也不表示旧模型已恢复，须读exact_old_projection_recovered及各项原哈希。

命中数组同时保存P、已核对称H和原425返回的native_H_before_symmetry；前两局部块hash仍按原未对称H计算，第四模型hash按(H+Hᵀ)/2计算，原425数值过程不变。没有threadpoolctl时，仅以/proc/self/maps确认已加载OpenBLAS后允许有界Zen候选，库版本/实际线程若不可读即不声称已核。模型没命中时不能续算旧方向，仍用原432/445记录。


### 451：三项无新积分的复现

[H4三比较作业](parameters/compare_H040_fixed_free75_final34_positive_sources_and_adjacent_inner_face_4f20805d_job.json)只用标准库逐字核验当前29217 B回执、原1821的49863 B接受汇总、原7231 B参数和17778 B空间源码；后者只读文本不导入。逐量重算后与[独立预期JSON](results/source_receipts/H040_fixed_free75_final34_three_existing_comparisons_expected_4f20805d.json)解析对象严格比较。相对差统一为abs(fine−parent)/abs(fine)；分母零时比值null，只有差也精确零才通过。原21537 B面网成员没有另取，来源明确为已验49863 B汇总。当前回执对32→34的声明和34步历史均核验，不冒称重新打开旧32步原归档。实际输出current_H040_fixed_free75_final34_three_existing_comparisons_4f20805d.json的大小/SHA取执行后回执，不能套用预期JSON摘要。

[H6三归档清点](parameters/read_H060_native_145_state_members_in_three_signed_paired_work_archives_4f20805d_job.json)先核整个ZIP，再检查候选NPZ的11个原始数组哈希及原cycle；精确容器、同数组不同容器分开列。三个档全核完才可报其中都未找到。大数组仅留归档，JSON必要时分页小于100000 B；没有新积分或求解。

[返105°读档](parameters/read_H040_fixed_sync_return105_current_field_after_the_439_continuation_4f20805d_job.json)沿用已编译4783 B原纯读程序，参数只绑定真实439执行和ZIP16128219213。已受步、原未完试点到达位置、source_read_complete均以真实新输出为准。

450预检实际只完成原i12与游标的完整性核对，frame_runs两个入口均blocked，profiles=[]。read_level保护不予放行；修复旧后处理依赖或临时模块隔离后仍须实测四个原矩阵hash。450实际28目录恢复为7822件、531来源、本次取回20，0数值重算。R138真实pull和README回执见RUN_LOG，R139已提前触发。


### 452：当前4197场后处理与21步搜索

[H6独立后处理参数](parameters/contact_H060_fixed_free80_finish_the_independent_rules_on_the_committed_8192_field_4f20805d.json)以448请求/作业及447真实回执为固定输入，另签原cycle、434 accepted.npz/accepted.json/response.json/4096游标/原origin五成员。入口先遵守原378的数值环境，再建原物理模型；明确old_native_145_states_npz_reread=false，不用129步父档。旧145 x/d对本M28 endpoint无用途；保留原固定工况、原角点、模型/源/允许空间等值检查，原完整恢复入口不修改。原G5游标group/root/accepted/check及源/kernel/材料块排程都原样保留，3040块不重算。两独立源或原96×512面网若在本入口后续归档中已完成且签名/owner匹配，直接继承。后续继续只追加continued={archive,request,job}，不能沿用378包装的producer身份。输出H060_fixed_free80_independent_material_sources_and_original_face.json；大数组只在CI归档，主8192积分和新平衡均须0。脚本本批静态核验后首次实际执行，不能由文件存在推断结果。

[返105°接续](parameters/contact_H040_fixed_sync_return105_resume_21_accepted_material_steps_and_2009_uniform_tiles_4f20805d_job.json)仍使用43df6036…原14586 B源码，仅later_archive更新到439的ZIP16128219213。原21步、i21方向和已积2009块按原marker恢复。新2009基线纯读取器4783 B/2bf41eedcd978ad32f587f18b69274b9545e5862d7934ffcb8ad9339c41d35d2只改原三条基线断言；未绑定下一归档，未派发。

451三项真实输出均已读，H4三门比较14754 B/64ad195d…与静态预期仅JSON数值文本格式不同；对象完全一致。H6三档清点9245 B/512b0b01…没有找到旧145数组；返105已受21步但未驻。来源、数值及失败边界见RUN_LOG/GAPS。

新增八目录固定原件恢复将28扩到36，旧二十八tuple及所有校验器原样保留。91305 B恢复源码可逆删除新增八tuple并将说明改回28后，字节精确恢复88540 B/caaf87da…原件。36目录的执行证据以本批真实准备日志为准。R139实际pull已完成，R140下一实际截止03:50:47.972 UTC。

### 453：恢复原639面峰、隔离两个原入口

新包装器只接收四个签名输入：450原源码18091 B、450参数1001 B、原上游20833 B和原639报告28090 B。原face两行替换的源码锚必须唯一；原p.received、producer、四sites和原origin均须匹配。替换函数绑定live globals，不能用复制字典导致op.correct后续补丁失效。两个role子进程各自配置环境、恢复原输入；主进程核小回执及input/hit字节后复制至原try_profiles预期目录。旧对称H及P保存核对不改。

主输出H080_signed_i12_direction_and_isolated_projected_shell_model_preflight.json，另存432_isolated_frame_capture.json与446_isolated_frame_capture.json。矩阵NPZ只留CI归档；读者须检查frame_runs.status、signed_original_face_replay、profiles及exact_old_projection_recovered，作业成功不等于旧模型恢复。失败或超时保留原已验i12方向报告，不运行新材料块、面网或平衡。代码与参数摘要见RUN_LOG；新算法入口本次首次实际执行。


### 454：恢复目录位置指针

八件新增指针均含原ref/path/bytes/SHA256/Git blob，原件固定1256228ff0ef0bd5dffff5566b4d5afb287d76b3。恢复器保留原校验器，先恢复精确原目录，再依原成员规则读取；禁止把指针JSON当作原目录。新恢复器94062 B/b159c0073b3364070b5a924db2ff25c9d11eb3b6c54e34f097b3880ec37e5a3c，八项清单与反向补丁核对见本批checkpoint。原数值、已完成的604图与数值作业清单均未改；44目录为静态登记，实际恢复须引用新的准备日志。


### 455：当前440归档与活动发布目录

运行[纯读取器](parameters/read_H040_soft_free270_original_trial_and_fine_gram_field_after_the_440_continuation_4f20805d_job.json)，主输出actual_held_curvature_field_and_fine_gram_search_registration.json与restore_2453_measured_field_and_material_sources.json；以真实输出的restorable、current_sources.g5t4096和compared_to_previous为准。440的Git发布失败不能代替数值结果，读取绑定已成功上传的真实ZIP，0新积分/求解。

archived_prior_phase_summaries_4f20805d.json仍为旧发布器的活动输入，因此恢复其25603 B完整签名原件；该目录不再采用位置指针。44tuple版本仅有静态证据，未宣称实际恢复；当前43tuple版本93736 B/519ee53a…在下一准备日志核实。归档器自身没有改写或绕过旧schema检查。


### 456：接续1630块、逐项检查原主源

[H040软指270°参数](parameters/H040_soft_free270_curvature_direction_continue_two_accepted_steps_and_1630_trial_tiles_4f20805d.json)只替换三个continued字段为实际440 ZIP及455纯读回执，原425脚本21840 B/184a1ac6…不改。当前两步、i2原direction、alpha1的1630块由原verify_current逐项核验；完成当前试点后才作原Armijo判定。当前未驻响应不可充作新的静态手力或面峰。

[H060诊断源](scripts/read_H060_fixed_free80_primary_8192_replay_checks_before_independent_tiles_4f20805d.py)6937 B/SHA256 `66308a72a850e71dda74da489cae924bfe86ff7bb7c246ba23b57789606625f7`，仍传原452参数1772 B/f294eda6…；逐字签名原20236 B入口并只在唯一的原主源检查锚前插入记录。首次实际cp.value的state[1]保存为压缩NPZ，不再求第二遍。原高阶stream、总投影／能量／允许性检查和失败行为保留，成功也抛受控停止以避免开始独立源；输出H060_primary_8192_signed_replay_comparison.json。它是诊断，不是放宽接受门的后处理续算。

[原件接收脚本](scripts/receive_R140_and_H060_stopped_postprocessing_original_receipts_4f20805d.py)与[参数](parameters/receive_R140_and_H060_stopped_postprocessing_original_receipts_4f20805d.json)已在本地对整ZIP验证后实际执行；`--archives`目录须含R140.zip及H6_452.zip，`--plan-sha256 745826e5f328c6cd7dafcb1fbadea5278f755db5b1f12f34790039fedac77b0b`。逐件记录见results/received_452_and_R140_actual_receipts_4f20805d/import.json；既有目标若字节不同即停。0新积分/平衡。

453命中四原矩阵，具体原始数组哈希和真实环境见其17918 B实际JSON。exact_432_projection_Zen_1.npz只取签名ZIP16132088882；后续包装须以P_exact传原Continuation.model_matrix，保留原模型检查及未对称返回，再由原求解器对称。真实外层script/request/job应另行登记，不能伪装成旧425生产者。本批尚未启动这项续算。


### 457：原四矩阵约束下的H8续算

运行[已绑定的真实外层job](parameters/H080_soft_sync90_continue_i12_with_the_453_exact_projection_4f20805d_job.json)。脚本先逐字签名453原report/run/job、原425、446内请求与639面缓存合同；整ZIP及命中NPZ大小/SHA通过后读取P、H和native_H_before_symmetry。P_exact只替换原投影乘积输入，原model_matrix确实执行，原verify_current确实执行，不改其hash或容差。输出exact_projection_wrapper_source_origin.json、exact_projection_wrapper_verified_model_and_original_checkpoint.json及原物理数值成员；失败时验证标记保留false并记录真实阶段。

未来[纯读模板](parameters/read_H080_soft_sync90_material_field_after_the_exact_432_projection_4f20805d_template.json)须填真实run/job/source_commit和归档元数据，不能直接运行空模板。来源分成真实外层和原inner marker两层；读器保留原物理数组、前缀、源、面与试点游标校验。验证未达到原checkpoint时只报停止状态，不给restorable=true。它不调用材料积分或平衡。矩阵与场数组只保存于原GitHub Actions归档，Git只保留脚本、参数、小回执和哈希。


### 458：原主检查的两条实际接触序列

[顺序诊断源码](scripts/read_H060_fixed_free80_original_contact_anchor_sequence_and_projected_force_4f20805d.py)保留452请求f294eda6…及原four-condition check，并签读456实际d236ebf7…结果。z以原keep索引、原4191维材料系数、零12新增列和固定d校验；x0来自原progress、原端点NPZ和proof，x1及shell g来自434真实accepted。两序列每次从原Band锚引用复位，未插桩ctrl.read先测，随后同顺序再追踪候选；顺序索引hash保留原返回次序。布局试验只改同一数组的存储，不改任何系数或目标hash；即使命中，原生产调用没过也仍报原check失败。输出H060_original_contact_anchor_sequence_and_exact_8192_projected_force.json及小候选摘要、归档NPZ。无新高阶或独立源材料块、无新平衡/面；保留原框架参考HVP检查。

H2原[400读器](scripts/read_H020_soft_free295_accepted_field_and_paired_work_4f20805d.py)19773 B/be99bb0b…绑定真实441档；solver_step取实际failure，original_manifest=null，不伪造run正文。H8原[407读器](scripts/read_fixed_free_total_gradient_material_fields_and_searches_from_their_signed_archives_4f20805d.py)13816 B/4e844319…只选H080_free50，原check_job/check_archive已静态实际调用；H4已闭案不在矩阵。两个读器完整核ZIP后才给restorable和当前试点到达位置，本批不作这两案的新物理积分。


### 459：实测接触顺序与原场独立源续算

[H6真实生产job](parameters/contact_H060_fixed_free80_continue_the_signed_8192_replay_and_current_4096_tiles_4f20805d_job.json)使用新同名参数，额外replay_458登记真实已发布7834 B诊断。脚本保持同一Band的z→x0→x1路径，不替换返回梯度、不改原投影哈希和容差。原452的ctrl.read与复合check实际运行，通过后留下H060_original_primary_check_after_measured_replay.json，随后才调用原独立材料积分和面读数。原434的3040/4436 G5块原样恢复，已有主场与8192材料不重算。

未来[H6纯读模板](parameters/read_H060_fixed_free80_committed_field_replay_and_independent_source_cursors_4f20805d_template.json)必须绑定实际生产run/job/source及ZIP，核实际job名称、脚本、参数、内外来源、原434所有成员、每个积分游标和96×512面owner。complete只表示所需输出到齐，all_required_sources_stationary另报两源驻定；2%源/读网/空间门仍须按同量对照，不能由到齐推定通过。

[265/275两邻角纯读](parameters/read_H080_soft_free_265_and_275_fields_after_the_442_resumed_joint_trials_4f20805d_job.json)使用原411读器；参数3814 B/SHA-256 d9d4059d55accead8a5770a5bba15c8c7d249654a44a9bd9771415c9389c914b、job447 B/a48027572d1f6c6038817c8691c7b702d0f9e9c0dbb0cb38a3829ad1e2e73c8b。保留真实442生产job的resume参数；275原run清单有签名，265允许null而不伪造。该纯读不做新平衡或积分。

### 已完成接收脚本的精确取回

151个旧receive_*.mjs以固定a6ec49e98c0d408bab791b1a4f1370a95ee2ca2a保留，现文件会给出恢复命令。要重放某旧接收程序，先在工程目录执行`python scripts/restore_completed_reception_programs_4f20805d.py --only scripts/原文件名.mjs`；省略--only可取回表中全部。恢复器逐件核当前内容只能为精确定位记录或精确原件，再从固定提交还原并核bytes/SHA256/Gitblob；不执行接收程序，也不改旧catalog恢复流程。位置表48719 B/dccf7e97…，恢复器5003 B/a26d577c…，151件实际恢复及幂等已通过。[审查和保留清单](notes/completed_reception_program_location_audit_459_4f20805d.json)


### 460：沿原验收条件继续实际已接受场

H6仍运行459的同一job/参数。物理脚本仅将四处回调after更名record_verified_primary，避免原run的局部字符串遮蔽。反向替换精确恢复原8226 B/SHA256 45781cc48904935a06bacd7aaac0d24d12bafd80e7ecd7655bcd1f7ec56a7e63；修后8298 B/62d2436ff3eee7166d261ccaffd5fb4e999f8324b5fd3a7a413eaab5eb7e8617。真正的原四检查后回执与独立材料块仍须查看新run；459只到回执调用处退出。原434 G5的3040块与8192完整主场全部复用。

[H2新阶段job](parameters/contact_H020_soft_free295_scaled_gradient_epoch_from_the_six_accepted_material_steps_4f20805d_job.json)及[H8新阶段job](parameters/contact_H080_fixed_free50_restart_the_scaled_total_gradient_search_at_accepted_step_17_4f20805d_job.json)分别绑定441实际六步／十七步场。原接受历史与未完试点按原签名保存，新搜索目录独立；H2标准材料组80–92、旧64–76，读器按真实epoch解析，H8材料源仍按x/d/rule哈希共享。原物理阈值不变。H2源码15087 B/b4b839d94d4adb7ac513a8110b0389c1a2b4fa0c589ecbc8b7c44a887e8babdd，参数1825 B/d41e02916cea3993bb0a8d4bbf420bdd5ff7f1393e5d965ab5d2ec46e32f17c2；H8源码14202 B/4158c88fd465d6c77c02266737caf363ea918d09cb9d5cba5b0800c3d958c6fb，参数3874 B/a1caf954dcfdba440a491763d766da5abe2f528d8f1275ef73bad097fdba2f51。各futurepure模板archive/execution为空，只能在真实作业归档后填入对应ID、字节和SHA再运行。

两邻角使用原411 worker，原265/275物理参数保持28f7103f…／b5e86d79…。--resume改为459纯读目录中的restore_H080_soft_free_265_current_field_and_trials.json（596 B/4dc56eba1750f137b80967123cd1d7b3ff70e01f1d4200692c5fde776335287c）或275对应件（596 B/ec1e96e7dcbf0e660b6cc0a3ae941e1d700af5f8a73a26cdc08292b093bc5bac），原270分钟、每块2环和14 GB内核缓存参数不变。游标是新场的2592／544块，不能再用旧3616／1184。新产物是否驻定、是否有独立源/面网由真实纯读判断。

[459真实停止及两邻角小汇总](results/source_receipts/actual_459_replay_stop_and_current_two_neighbour_fields_4f20805d.json)逐数引用原JSON/ZIP/script/run。R145规则双pull仍由原5128 B脚本实际完成，readme unchanged依据原rules.json；本地终端失效时，小文本发布先核最新main、README及200 MB容量，再做非强制条件更新和读回。大数组只留原归档。


### 461：原字段下载的真实限流等待

Step5仍调用recover_inputs.py，其两处官方下载子进程改经[限流等待包装器](scripts/recover_artifacts_with_official_rate_limit_wait_4f20805d.py)。它先核原topic下载器4056 B/e00dc492…，以原argv运行同一文件，只包装GET/HEAD网络等待。源ID、ZIP/成员SHA和所有数值路径仍由原程序验证。恢复阶段共享60分钟截止；API明确要求的等待超过预算就失败，不能提前请求。非限流403不获得新权限，302与存储下载不变。

包装器每次启动先运行14条无网络策略断言，实际成功标记为verified_recovery_rate_wait_policy；真正的限流等待另报github_rate_limit_wait，未经证实的403为github_403_without_rate_limit_evidence。仅日志中的实际响应头能区分原因，460日志没有这些头。[原五项停止](results/source_receipts/actual_460_five_input_recovery_failures_before_numerical_work_4f20805d.json)。当前修改静态核对并可逆复现旧recover_inputs源，完整Python路径以461真实准备日志为准。

H6及rules-refresh先运行；四个其余460物理job暂不再次启动。材料、几何、2×10⁻⁵驻定及2%相邻比较均不改。后续读取448/452/456/457归档时使用461检查点中已核实际producer的prebound计划，填真ZIP后重算plan/job SHA，不执行archive=null模板。


### 462：准备成功后的同参数续算

461的原四字段与既有归档恢复已实际成功；H6在原作业继续。当前extension_jobs仅接续460的另外四个job，完整CLI逐项相同，不换接受场、不换材料模型或门槛。原H2 search不读取choice中的LP字段，new pure也只核实际缩放梯度来源，不补假诊断字段。运行事实和R146的真实双pull来源见[小登记](results/source_receipts/actual_461_input_recovery_and_462_deferred_jobs_4f20805d.json)。各新run与归档仍须实际完成后绑定futurepure。


### 463：条件F51登记与已有报告数值

[条件几何模块](scripts/contact_H060_fixed_free80_register_F51_geometry_and_natural_border_after_common_G5_failure_4f20805d.py)只提供原同场门、24新几何列、自然矩阵边块和新方向材料功登记；[模板](parameters/contact_H060_fixed_free80_register_F51_geometry_and_natural_border_after_common_G5_failure_4f20805d_template.json)三项真实来源为null，不能运行。以后必须绑定完整当前G5/4096及原8192验证，直接计算原4185→4197共同中面差。只在仍>2%时可在已验证旧控制器内调用register；旧分量复用，新分量实算。source review不等于数值通过，当前矩阵拉取规则并纯读448真实归档。

REPORT的配准权重与反力分类根据已签六场原表修正；原图、已接受数字、原章节以及七项待核状态均保留。[逐字更改及源身份](notes/report_actual_area_weight_and_phase_only_scope_463_4f20805d.json)。462四个job和461 H6的实际执行号已列RUN_LOG，未来纯读只绑定各自真实ZIP。

448的参数1975 B/8794d20c25e4531e46df9f50782ecc73d163ebe5944904c2835083112758e993绑定16141913140；SHA取实际GitHub artifact.digest，脚本还会核ZIP字节并解析原场、受理历史和材料游标。未在本机下载或验证ZIP。原381/447场身份及11c966f9…生产脚本保持，纯读不积分。


### 464：六步310°续算及条件F51入口

[310°续算job](parameters/contact_H080_fixed_sync_return310_continue_six_accepted_steps_and_277_trial_tiles_with_registered_three_column_gram_4f20805d_job.json)恢复448真实ZIP。物理worker与381 current_receipt仍是原已签版本；新463纯读只作为实际六步和i6游标的证据，后续pure才以它作previous_receipt。原接受场完整材料、s/y、已完成三列提议不重算。G5/4096 r仍未驻，后续2%比较尚未到齐。

[F51 V2模板](parameters/contact_H060_fixed_free80_correct_the_F51_field_from_the_verified_common_G5_parent_4f20805d_template.json)不得空跑。待H6纯读确认同一434 step1的原primary重放和完整G5：令p=max(abs(middle_min),abs(middle_max))，只在abs(p−.0031234546695618997)/p>.02时启用。将实际物理ZIP、actual_H060_replayed_8192_field_independent_sources_and_original_face.json及其pure输入参数三项绑定stage1新参数；V2新参数填同一三项，并把registration_request改为该stage1参数路径/SHA。registration_template保留空模板签名、首次continued=null。一个V2 job会调用stage1几何与新24个功分量，不另跑一次stage1。旧4203壳梯度保留，扩展后的4221投影必须实际检查。

V2沿原13档Armijo和2e−5驻定条件；实际完成源与面按owner核验复用。exit0表示主驻定与所需输出存在，all_three_source_residuals_within_gate及adjacent_common_middle.threshold_satisfied分别判读，不能由成功退出推定两者通过。三处修正及所有源签名详见[审查](notes/H060_F51_conditional_driver_v2_source_review_4f20805d.json)。当前无F51 job，未发生新几何积分或平衡。


### 465：452实场读回与F51后续归档

[105°纯读job](parameters/read_H040_fixed_sync_return105_after_the_452_material_continuation_4f20805d_job.json)读取真实452 ZIP16145967520。生产脚本、物理plan/job与451实场引用原样，填真实archive后重签2220 B参数。该纯读不求新平衡或积分；新接受步数、当前材料游标、残差和停止原因为实际输出，不能从物理job failure或时间预期推断。大run.json仅有元数据，未读取原文。

[F51纯读模板](parameters/read_H060_fixed_free80_F51_measured_field_search_and_common_G5_middle_4f20805d_template.json)首次填实际V2的archive、producer_request、producer_job，previous_readback=null；continued物理job则必须绑定上一份已核主回执。读器只核已保存4227物理场、4221允许搜索、24新方向功、源游标与面owner；全A/W/H0及完整投影未持久化，分别记录生产者签名与直接核过的数组，不宣称重建。

输出actual_H060_F51_field_search_and_common_middle.json，以及各<100000 B的记录页和saved-work页。只有新档覆盖旧F51成员、受理链匹配且游标不倒退，才输出restore_H060_F51_measured_search_and_field.json。其{archive,request,job}直接给V2 continued；覆盖不足或异常会保留previous_archive_to_retain与previous_readback_to_retain。旧清单页缺失时只读取同一签名旧ZIP。此处没有F51实际job，三源驻定与共同中面2%仍须从未来实测分别判断。 [源码审查及边界](notes/H060_F51_pure_reader_recovery_contract_review_465_4f20805d.json)
