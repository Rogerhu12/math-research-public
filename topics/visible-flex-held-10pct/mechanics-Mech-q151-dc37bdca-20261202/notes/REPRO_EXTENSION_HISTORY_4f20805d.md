# 自由幅值与手持补算的早期复现记录

会话 Mech-q151-4f20805d-20261202。本页从 REPRODUCE.md 的第11.6节至第11.18节之前完整移入；原段 SHA-256 为 `c019805a823d5d354b2321b08e164227906e35e3871c94cc53e2a1233524867a`。命令仍从工程目录运行，所有原有失败和未收敛说明保留。文件内路径以工程目录为基准。

### 11.6 保存场的独立复核与严格轴角控制

新增脚本均保留实际生产场与源码身份。下载的 NPZ 只留在临时目录及保留期内的 Actions 工件；本目录只保存小回执和数组哈希。原生驻点、固定场积分收敛、试形空间收敛分别判断。

- `scripts/contact_archive_audit_4f20805d.py` 的 `readback` 模式从官方 `run.json`、整个 ZIP 与各 NPY 原始载荷逐项校验后，对原 L2 系数分批读场；没有重新求解壳。冻结命令在 `parameters/contact_observed_archive_jobs_4f20805d.json`。该轮使用48×256与96×512、G4、两轮局部峰值细化，每12态保存一次小回执。
- 同一入口的 `yaw` 模式调用 `contact_yaw_pose_audit_4f20805d.py`，检查原加载态在放开上片平均平移和倾斜之后的实际反力与可行虚变形。三平移解析接触 Hessian 和两个步长的五方向差分均保存；五方向中没找到负曲率，不等同于全形变–位姿耦合空间稳定。
- `scripts/contact_yaw_relax_4f20805d.py` 才会在严格仅给轴角的条件下实际重新松弛，含三项平移和两项倾斜。单点程序检查采用 `parameters/contact_yaw_relax_smoke_4f20805d.json`；它关闭全谱，仅用于先核真实场上的梯度和接口。完整物理判断必须启用耦合稳定性并完成连续加载、卸载与加密。制造场检验入口为 `scripts/contact_yaw_formula_check_4f20805d.py`；已有V8制造例回执明确与待执行的Python程序核验分开。
- `scripts/amplitude_grid_correct_4f20805d.py` 从实际保存的H150/0.6 mm K17状态精确转入较密积分空间，再对选定状态重新松弛。冻结参数与已经逐态核对的序号见 `parameters/free_shell_H150_h060_quadrature_correct_4f20805d.json`。固定幅度组的序号为50、100、112、124、200、212、224；方位组为4、6、8、9。两段幅度历史是按方位成组保存，不能按单段25态误算序号。转场必须先核同一材料点的六组jet和控制量，不能靠任意系数投影消除登记误差。
- `scripts/amplitude_fold_archive_readback_4f20805d.py` 对已签名的K17M7实际折叠场作独立积分，不重新求折叠点。`--audit-grids '96,256;192,512'` 重建两均匀级；`--native-order 4` 对肩部855个原始源区间作G4积分，帽部仍按指定的独立径向分段作G4；这一规则不等于其他读取器的全部原始材料积分轴。有限输出观察保存在 `results/free_shell_fold_K17M7_readback_observed_4f20805d.json`，其中第二级只有已读到的8位有效数字stdout，未冒称完整原始JSON已归档。
- `scripts/contact_material_archive_4f20805d.py --cache "$CACHE" --grid-dir "$GRID" --out "$OUT"` 从已签名的L1真实释放场重建两均匀积分级和原源分段积分，并调用 `contact_material_phase_summary_4f20805d.py` 生成汇总JSON/CSV。对原观察、实际父状态、原模块、几何输入和新脚本分别记录哈希。该过程是材料滑移方向的给定场积分，不求新的释放终态。

第六与第七批分别冻结在 `parameters/extension_jobs_4f20805d_sixth_rules.json`、`parameters/extension_jobs_4f20805d_seventh.json`；已观察到运行46952928086和46953509948，仍需按各自实际输出判断是否完成。源码存在、请求已提交、作业排队以及程序退出成功，均不能替代2%或驻点验收。原平均位置及倾角受控的L1/L2数值保留，严格轴角模型另记来源和结果，见 `notes/HAND_YAW_ONLY_BOUNDARY_4f20805d.md`。


#### 已提交的第八、九批与接触姿态读回

第八批 `parameters/extension_jobs_4f20805d_eighth.json` 对应源码 `9128d0484613d67251596bd28d8040bcc888f9ef`、运行46957360340。其八项分别核验Python轴角导数、四厚度自然场的水平刚体逃逸间隙、实际90°保存场的严格轴角松弛接口、嵌套小空间传场、七个固定幅值及四个方位态的细积分平衡修正、原材料滑移读回的恢复，以及真实H150/0.6 mm K17路径的五张临时判定图。渲染入口读取实际JSON和哈希；图标记PROVISIONAL，并不增加收敛证据。严格轴角单点接口关闭全谱，它不是完整循环或耦合稳定性验收。

第九批 `parameters/extension_jobs_4f20805d_ninth.json` 的实际生产源码是 `d8fce4dce6a9a3093fc83fe2d9fc30ba77ff7826`，运行46960928130。冻结参数的独立命名副本在后续提交 `92c8288b871929289dfa548880109ce42dca375c` 中保存；生产运行以自身活动参数的SHA-256为准。两项均只读真实保存场：

- `scripts/amplitude_quadrature_axes_4f20805d.py` 保持原系数、原材料环、原登记和预条件映射不变，对48×128、96×128、48×256、96×256四套积分比较投影残余力，分别定位经向、角向及二者的相互作用。
- `scripts/free_fixed_thickness_4f20805d.py` 从实际30°与90°半幅态读取同一材料场，在同一96×256/G4积分上独立重算五个厚度的本构权重；它验证固定场的 $h$、$h^3$ 关系，不把重加权当成另一个厚度的松弛解。

`scripts/contact_yaw_endpoints_4f20805d.py` 是后续严格轴角输出的只读终态检查：使用实际保存的刚体矩阵Q、平移、材料场和父状态，分别报告回到自然A的配准误差、倾角、两种轴角、精确赤道谐波与其近零相位不确定性，以及双球接触的力矩平衡恒等式。该脚本后于第八批源码提交，不能把其存在算成第八批已执行它。旧 `contact_geometry_4f20805d.py` 的实验室接触斑读取假定Q=Rzθ、平移为零；倾斜或横移的严格轴角场必须先按实际Q和位移转换球心、法向、剖面及手指合力，再用对应读回。详见 `notes/HAND_YAW_ONLY_BOUNDARY_4f20805d.md`。

截至2026-12-03 04:25（Asia/Taipei），上述两批仍在排队，没有把请求参数、初值或预计输出登记成数值结果。


#### 已返回小表与实际检查点的续算入口

`scripts/contact_observed_tables_4f20805d.py --out "$Q151_OUT/observed" --verify-directory results` 只读取四条官方L1/L2循环和两份独立读回，核验原回执及成员SHA，再复现相邻级比较、同级另一端自由/同步对照，以及18个松手态的实际旋转、平移、接触状态与应变。可用 `--mode levels`、`ends`、`releases` 单独运行。新Python入口提交 `1b2cc15add4bff1ac24ee5cb9229a42d4f3672a6`；现有表由对原始字节的独立V8处理得到，不能把该入口存在写成已经执行通过。原表继续保存每一数值的原生产运行和完整SHA。

严格轴角单点实际返回后，用 `scripts/contact_yaw_checkpoint_stability_4f20805d.py` 读它的 `yaw-cycle.json`、`yaw-states.npz` 及带完整SHA的父 `run.json`，并传入原L2生产 `cycle.json`。入口先逐项回放真实材料场、Q、上片位置、指位移和能量；已经驻点的状态直接进入全耦合谱，未驻定者才从该终点继续下降。分辨到负模时保留正、负两次实际松弛和所选终点。新输出为 `yaw-stability.json/npz`，不能覆盖原父目录，也不能将这些独立探针伪装成从自然态起步的循环。

`scripts/amplitude_source_section_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --ordinal 200 --order 4 --nt 256 --max-steps 1 --hvp-count 0 --out "$Q151_OUT/original-section"` 是备用的原源跨度单截面修正。它保持原K17场、材料环、整体登记和变换矩阵，使用原源积分的真实能量与梯度验收下降；原紧凑积分Hessian仅决定试探方向。一次步长或少数HVP试探不构成平衡/全空间稳定性验收。冻结的最小参数为 `parameters/free_shell_H060_source_section_4f20805d.json`，当前只备好入口，先等已提交的四格积分诊断及96级修正结果决定是否执行。

高阶折叠若到时限，原作业的求解step上限为310分钟、整job上限350分钟，随后始终执行数组工件与小回执保存；这与接触/联合路径入口自带的300分钟预算不同。`scripts/amplitude_fold_resume_4f20805d.py` 先核实际部分工件的ZIP、每个成员、原始数组载荷、截面键及原缓存签名，只有明确加 `--resume-solve` 才用原 `fa0a95e4e175de96e00964c071820d20b799863f` 源码和完整原argv续算。工件号及两个SHA必须取实际回执，不能预填；成功的原fold拒绝被这一路径重复求解。K21的实际签名是 `84a3fa9443b49c7cb64c`，K25的原设置签名复算为 `e16c6686387666b29c45`；后者只是恢复目录身份，不是已经返回的K25物理结果。

#### 两条固定指距L2的实际超时检查点

第十批冻结于 `parameters/extension_jobs_4f20805d_tenth.json`（`dc34910e9422632014180239bddc613ca41d575f`），活动请求提交 `adc76289a94a96450ba356c700ade0ec2e60caf8` 对应运行46978155586。它接续原运行46926975423的两条固定指距循环，并独立读取已完成的K21折叠场；提交请求不表示计算已完成。

原自由下端已保存129/145个加载态，最后为回程80°；同步端已保存87/145个，最后为回程290°。两者都是原300分钟预算耗尽，尚无松手态和独立读场。各自真实ZIP、NPZ、11个原始数组摘要、冻结源码和未决谱索引列在 `parameters/contact_resume_parents_4f20805d.json`。只对已完整保存的两条去程作比较，可执行 `python scripts/contact_partial_outward_4f20805d.py --out "$Q151_OUT/fixed-outward" --verify-directory results`；其结果不能冒称完整循环。

```bash
python scripts/contact_resume_4f20805d.py \
  --case contact-h060-fixed-free-L2 \
  --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" \
  --out "$Q151_OUT/fixed-free-resumed"
python scripts/contact_resume_4f20805d.py \
  --case contact-h060-fixed-sync-L2 \
  --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" \
  --out "$Q151_OUT/fixed-sync-resumed"
```

加 `--verify-only` 只恢复实际父包并回放末态，不作新优化。入口 `d8b8e19184211003a8082413bf1436c8fdc5e513` 按原目录恢复8107bf的8份工程Python和14份必要上游模块，保持原物理参数、源码、角度顺序和既有稳定性标记。旧生产程序本身支持从保存历史长度接续；新入口不使用只读的 `--replay-from` 代替续算。原来的路径参数在历史metadata中保留，执行所用临时目录可迁移。完成后逐位核对全部旧位移/指位移前缀，并要求145个加载态加全部实际释放态的独立读回逐项匹配。此前未收敛的谱不会因续算结束自动变为稳定。

同批的K21只读参数来自 `parameters/free_shell_fold_K21_readback_4f20805d.json`：恢复原774截面中的唯一实际中心场，在96×256和192×512重新积分，并核验原始系数、约束及预条件身份。它不再次求解已完成的K21折叠。第八批材料滑移回执返回后，应再用当前 `contact_material_phase_summary_4f20805d.py` 做一次小汇总，以应用 `d7da6fde` 新增的直接原几何SHA检查；只重做汇总，不重复原物理积分。

#### 第十一批：既有场的连续路径上界与折叠导数

冻结请求 `parameters/extension_jobs_4f20805d_eleventh.json`（归档提交 `1871d38048694c4926ccb7a168b2df7f7c5ff3df`）对应活动源码 `bbace8f92bd9bd7523cf9f1bff3203117b667051`、运行46979793964。两项均读取实际已保存场，不重求已有平衡；尚须等真实回执才判断检查通过。

`amplitude_feasible_path_4f20805d.py` 按 `parameters/free_shell_H060_F90_feasible_path_4f20805d.json` 核验H150/0.6 mm K17的90°原始from-full路径，连接真几何F90与松弛满幅端点，再连接24个实际相邻系数段。每段按二次法向多项式及面积四次多项式寻找连续参数上的面积最小值，并以能量二阶导上界和细分端点建立有限正权积分下的连续参数能量上界。48×128→96×256积分、8→16段内细分、原参考F90能量、积分导数恒等式分别保存。能量门与导数门分列；接近零的导数保留绝对差和曲线峰值归一差，不删掉相对失败。若报告“未分辨到正抬升”，还必须每一级的全路径上界均不超过该级自身起点的数值容差，不能仅因低于外部参考能量便宣称零能垒。该检查不证明连续空间嵌入性、全局最小能路径或新平衡。

`amplitude_fold_sensitivity_4f20805d.py` 按 `parameters/free_shell_K21_fold_sensitivity_4f20805d.json` 恢复实际K21中心及原固定幅截面，先回放能量、反力、切线和谱，再比较消元切线导数的解析Schur表达与两个差分步长。固定场的h/h³本构导数、两种幅值抬升向量和混合导数置换分别核对。它只检查新Newton加速所需导数，不把预测点当成新折叠。后续 `amplitude_fold_newton_4f20805d.py` 尚未激活；必须使用真实已签名父场、通过传场检查，在新空间实际重新平衡并完成厚度两侧括区。


第十一批冻结后，静态复核发现原 `verdict` 将两层字典迭代成键、再按字典读取的确定性错误。当前修复为 `138eeaf032edf2a3df0d4a00c82d9fbaf544917d`，不会反写冻结的 `bbace8` 运行。原程序在每一空间级积分结束后已保存 `feasible_path.json`；若实际回执显示两级完整而仅末尾判定失败，可用 `amplitude_feasible_finalize_4f20805d.py`（`a640caa7d054609104391a91a8dc6d7a5d7219c2`）核官方run、JSON及原面积分块元数据SHA，只补做分级比较：

```bash
python scripts/amplitude_feasible_finalize_4f20805d.py \
  --run 46979793964 \
  --receipt-sha256 "$Q151_RECEIPT_SHA" \
  --document-sha256 "$Q151_PATH_SHA" \
  --out "$Q151_OUT/feasible_finalized.json"
```

两个摘要必须从该实际完成回执读取，不能预填。若大JSON只留工件，另给实际 `--artifact-id` 和 `--archive-sha256`。finalizer拒绝缺级/缺段/父场身份不符，输出另文件并同时记录原积分源码与新判定源码，不重新积分或优化，也不把原失败状态改写为成功。当前尚无该批实际积分结果。

#### 返回小表的独立软件核验

两厚度K17的原始路径、系数与父链身份，以及独立积分驻点门，可分别复核：

```bash
python scripts/free_paths_verify_observed_4f20805d.py \
  results/free_paths_H150_h060_K17_readback_audit_4f20805d.json
python scripts/free_paths_verify_observed_4f20805d.py \
  results/free_paths_H150_h010_K17_readback_audit_4f20805d.json
python scripts/contact_phase_controls_summary_4f20805d.py \
  --out "$Q151_OUT/phase-controls" --verify-directory results
```

前两项核官方小回执、压缩独立读场及原始成员摘要，不重新下载大工件或积分壳；后一项再现两条H150/0.6 mm手持5°相位试形对照与Q2接触半格释放表。H010的原始结果在运行46931697963、工件15660233200，完整SHA见 `SOURCE_MANIFEST.json` 和相应汇总。这些Python入口随后已由本地九项套件实际执行；初次失败与修复后回执均保留，见下段。

`software_receipt_checks_4f20805d.py --out "$Q151_OUT/software"` 把上述及原L1/L2、固定指距前缀后处理组成五项闭集软件核验。参数清单 `parameters/software_receipt_checks_4f20805d.json` 按SHA冻结55个小源文件/输入；各项复制到独立临时目录，单线程、低优先级，整个入口限23秒并逐项保存退出码。没有网络、物理求解或新场积分，源输入缺失/内存不足/超时与真实失败分别记录。它已在下列本地套件中实际通过五个内部检查；未挂入其他会话的活动发布器。

#### 2026-12-03 07:38 恢复后的实际本地核验

执行环境于23:20:42 UTC恢复后，使用Python3.12.16、NumPy2.3.5、SciPy1.17.0及单线程BLAS，在独立临时目录执行现存读取器。没有重新求已经保存的平衡场。公开库实际pull恢复到最新main，私库丢失的临时git元数据也以部分克隆重建；三份README的blob均未变。实际拉取与失败重试分列在 `results/rules_refresh_events_4f20805d.json`，API观察不冒称pull。

```bash
python scripts/software_suite_4f20805d.py --out /tmp/q151-software-suite
python scripts/contact_zero_yaw_4f20805d.py --check
```

套件由原五项小表、严格yaw零能16组合、0.2mm完整加载/释放覆盖、324个双厚度比较以及F90制造例组成，共九项。原35d255e源码首跑为8/9：Q2旧哈希表使用完整运行路径，读取器却查裸文件名。修正为按唯一basename查找、更新签名清单后，九项实际全部通过，耗时8.7534秒；物理数值和父状态未改。[环境与补丁身份](../results/software_local_4f20805d/environment.json) · [首轮回执](../results/software_local_4f20805d/first/software_suite_4f20805d.json) · [修复后回执](../results/software_local_4f20805d/corrected/software_suite_4f20805d.json)。双厚度324×23列数值逐项差为零；制造例故意保留一个近零导数100%点相对失败，能量主门通过、过低参考被拒，积分导数缺陷约2.776e−16。

零能表由原几何界和刚体不变性解析计算，`--check`先核三份原始来源Git blob，再逐字再现16行CSV及JSON；不把它计为16次数值循环。源码与参数见 `scripts/contact_zero_yaw_4f20805d.py`、`parameters/contact_zero_yaw_4f20805d.json`。第八冻结源码9128d048的轴角制造例也实际通过：自由/同步势能梯度绝对缺陷至多2.27e−9，轴角至多1.31e−16rad，三平移接触Hessian缺陷4.53e−10。[真实回执](../results/software_local_4f20805d/source8_yaw_formula.json)与[29份冻结模块](../results/software_local_4f20805d/source8_yaw_closure.json)只检查软件，不替代原场几何或壳稳定性。

独立软件工作流 `.github/workflows/mechanics-q151-software-4f20805d.yml` 于25a395736d18a65e0110ca4cfd3cf3ff9fc6c3f2备好，触发路径是本工程的 `parameters/software_checks_request_4f20805d.json`。本地已经完成所需检查，故未创建此请求、未触发额外软件作业。发布器只允许本会话小回执，保持pull/rebase和规则检查；没有修改另一会话的活动发布器。

**中断前的材料滑移积分完整保留。** 两份原始JSON的全部3452、88/180个积分块已经完成。恢复它们只校验原字节、原工件与读取器身份，并从原总能重建二阶差；没有重复积分。当前正式汇总带d7da几何身份门，实际命令为：

```bash
python scripts/contact_material_phase_summary_4f20805d.py \
  --uniform results/material_phase_recovered_4f20805d/independent_nr16_nr32.json \
  --source results/material_phase_recovered_4f20805d/full_source_G4_u128.json \
  --observed results/material_phase_observed_4f20805d.json \
  --phase-reference results/runs/46709564962/phase-fine/phase_summary_n512_g4.json \
  --parameters parameters/contact_material_phase_4f20805d.json \
  --producer-receipt results/runs/46921753317/extension-1-contact-h060-compliant-free-L1/run.json \
  --out /tmp/q151-material-summary.json --csv /tmp/q151-material-summary.csv
```

已存原结果是 [JSON](../results/material_phase_recovered_4f20805d/material_phase_summary.json)及[20行CSV](../results/material_phase_recovered_4f20805d/material_phase_summary.csv)，SHA分别bccd2435…与8bdc6ac7…。完整原参数、三个几何输入、源模块、父场与结果摘要见[方向稳定性说明](../notes/MATERIAL_SLIDING_RECOVERY_4f20805d.md)。90°处负曲率的角步及独立积分差均小于2%，排除这一原L1保存场是自由局部极小；不确定实际释放终点，不验收完整手持循环。

**K21原场的两项只读计算已完成。** 第十adc76289的96×256、192×512积分实际读回同一原K21中心：[原JSON](../results/free_shell_fold_K21_frozen_readback_4f20805d.json)、[误差与范围](../notes/AMPLITUDE_K21_INDEPENDENT_4f20805d.md)。没有改变W、材料环或原系数；两级能量与应变差至多0.1470%，径向反力仍比原生根大，不能据此接受新的折叠根。

第十一bbace8f9的Schur导数核验也已实际执行，耗时293.177秒、峰RSS409800KiB，零次截面求解。主要2%导数门通过；近零径向刚度仍保留点相对误差失败。[原JSON](../results/free_shell_fold_K21_schur_readback_4f20805d.json) · [完整解释](../notes/AMPLITUDE_K21_SCHUR_4f20805d.md)。随后用原31436b6a Newton入口开启同一48×128积分及同一材料环的K25/M5真实松弛，区别于原云端64×128 K25任务；新空间须实际平衡、括住谷/峰并作相邻核对，导数测试本身不是新临界厚度。

0.6mm/F90的25个实际保存场另由本地修正版2089b5cb…计算连续分段能量上界，参数仍为原两积分级及16段内细分。它与冻结第十一批的原代码分别记来源，现已完成264.7856秒的实际读取；完整有限积分结果、近零膜能及参考比较失败门见[连续路径说明](../notes/F90_FEASIBLE_PATH_4f20805d.md)。参考规定族能量只复用既有已验值。

#### 原K25实际中断后的原源续算

运行46931697963的64×128、K25/M5任务在310分钟后留下1261个真实截面，后续归档成功。恢复器54a317d9逐核原ZIP、1261个成员和5044个原数组载荷，不重算旧场。首次本地续算增加11态后中断，第二次由同一fa0a95e4求解器实际读入1272态继续；完整身份见 [恢复说明](../notes/AMPLITUDE_K25_RECOVERY_4f20805d.md)。只读 `restore_only=true` 回执与实际启动回执分别保留。

从公开工件开始按 `parameters/free_shell_fold_K25_resume_4f20805d.json` 调用 `scripts/amplitude_fold_resume_4f20805d.py`。若持有实际新增11份NPZ及其原启动文件，按 `parameters/free_shell_fold_K25_delta_resume_4f20805d.json` 调用 `scripts/amplitude_fold_delta_resume_4f20805d.py`；包装字节与已执行的replay_local_delta.py完全一致。没有这些本地数组时使用第一条公开原源路线，不能用空白占位或重命名数组绕过哈希。数组不入Git，其成员、原载荷和元数据SHA均在追加清单；原始退出与实际命令小回执保留。

执行器恢复、部分克隆瘦身、磁盘满后的逐文件校验迁移，以及普通main推送成功的实际记录见 `results/executor_publish_recovery_4f20805d.json`。主分支已在2026-12-03 00:13:27 UTC接收三项恢复提交；临时PR随后关闭而未合并，没有改写公共历史。上述恢复不改变数值验收门。


