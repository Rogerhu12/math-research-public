# 第11.18–11.28节复现原文

会话 Mech-q151-4f20805d-20261202。原文来自 bcc15473ee37fdda773a26aa1da3c9b73174ed45 的 REPRODUCE；源段UTF-8 SHA256 `2cfc123578d31740d657bc491e9a84d4115b8022fbe7cc6e60666fdd82b97553`。为保持每个Markdown小于100KB，将本会话11节内的完整旧运行说明移至此处；只有Markdown相对链接多一层，代码块内容不变。旧未过门、实际运行号和原准备时状态全部保留。

### 11.18 已返回结果的实际复现、K25余项和工作流修复（4f20805d）

0.2 mm K17的324态来自 run46931697963、源码fa0a95e4、artifact15671016193，完整工件及972个raw-NPY负载哈希已核对；不重新求平衡。`parameters/free_shell_H150_h020_K17_summary_4f20805d.json`固定所有入口和输出SHA。恢复后的Node实际执行与先前V8输出逐字相同。以下读取签名原小表，绘制0.1/0.2/0.6 mm三张总/膜/弯图和方位往返图：

```bash
python scripts/amplitude_returned_plots_4f20805d.py --out /tmp/q151-returned-plots
```

已实际执行，得到972个原生记录和4张PNG；没有新平衡或再积分。`results/amplitude_returned_plots_4f20805d.json`保存源码、加载器、原生/读场小表、Node重放与PNG哈希。合并972行作图CSV只保留生成脚本和哈希，不另提交重复整表。各厚度已有逐态小CSV仍保留，图片标题明确空间门未通过。

固定指距/freebottom的子运行46979218720已完成原缺失129…144及8次释放。`contact_fixed_free_resume_archive_audit_v2_4f20805d.json`区分实际原二进制核验与中断后小回执重建；`contact_fixed_free_resume_curve_4f20805d.{json,csv}`包括完整曲线、逐点门及峰位置。原129个状态、数组及父链逐字不变。`scripts/contact_cycle_work_audit_4f20805d.py`用冻结CSV并执行原生产`work_balance`交叉核对；命令和来源在`notes/CONTACT_COMPLETION_REPRESENTATION_AUDIT_4f20805d.md`。5°表功差不能替代真实2.5°/1.25°加载细化。

相位表示检查已在本地真实执行：`contact_phase_nested_audit_4f20805d.py`和`contact_phase_halfstep_plan_4f20805d.json`的原V2字节保持；实际命令、包版本和来源见`results/contact_phase_nested_execution_4f20805d.json`，完整小结果见`contact_phase_nested_common_n8_t64_4f20805d.json`。原排序F2.5仍不通过；追加主元方案虽保持旧201列且sampler过门，直接几何源门仍失败。没有把它标为可接受的完整F2.5空间，不再派相同云诊断。

K25原64×128下真实新增61个截面清单为`free_shell_fold_K25_local_delta_1273_1333_4f20805d.json`，SHA256 b87c10d1cf1057756684a83b6bf017837b03c144d584b6f0f63fcd3f69e2a653；已保留数组不入Git。`amplitude_fold_delta_inventory_4f20805d.py`从真实缓存重建这份清单，不嵌入数组。两个下侧根及膜/弯抵消见`free_shell_fold_K25_lower_pair_4f20805d.json`。

第十二批只发两项物理余项，原参数归档为`extension_jobs_4f20805d_twelfth.json`。`free_shell_fold_K25_upper_tail_4f20805d.json`的v2入口实际来源预检已通过，回执`free_shell_fold_K25_upper_tail_v2_preflight_4f20805d.json`，但该预检未新增平衡。其15个上侧目标从官方1261场及真实标量锚续做，未声称把本地72数组移到云上；`free_shell_fold_K25_same48_cloud_4f20805d.json`则由真实K21中心在相同48×128积分上进入K25，不冒充恢复旧本地5个中断步骤。两项仍须独立积分和相邻空间2%核对。

工作流改为只由main的active request变化触发push，防止检查点分支重复排队。回写时只把本worker的新receipt提交cherry-pick到当前main，再逐次pull/rebase检查规则差异并非强制push；使用`--no-thin`避免部分克隆为打薄包下载大量旧delta基础。新回写分支尚待第十二批实际运行验证，旧#16两个job是求解/上传/哈希成功而回写失败，不归类为物理求解失败。新的census脚本支持离线完整字段投影回放，当前16run/107job结果已两次实际重现；在线模式尚未执行，仍需实时检查新增job。


### 11.19 K25两轴读场及局部角步、源分片驻点纠正（4f20805d）

K25原两根不重新松弛，完整数值链见`notes/AMPLITUDE_K25_PAIR_QUADRATURE_V2_4f20805d.md`。原native/96/192/384输出、第一次缺失角向计算exit137与恢复结果均保留。新增192×256实际86.145 s，峰RSS520156 KiB；与原192×512比较角向，与原192×512→384×512比较径向。v2汇总明确以细级绝对值为分母，零分母给null/绝对差，旧对称相对差仍列辅助；两次执行JSON/CSV逐字相同。复现：

```bash
python scripts/amplitude_fold_pair_summary_v2_4f20805d.py --parameters parameters/free_shell_fold_K25_lower_pair_readback_v2_4f20805d.json --out /tmp/q151-pair-summary-v2
```

接触相位源采样检查`contact_phase_source_sampling_4f20805d.py`使用冻结halfstep计划的四图、71个2.5°相位和10个独立留出角；每种128/256/512源采样324对。256/512源图误差通过1e-7，但这不单独证明完整新增试形空间稳定或任何新物理循环通过。结果JSON给出六源码、14几何依赖和三个输入场哈希。

第十三批的手持任务`contact_local_angle_paths_4f20805d.py`从完整子artifact15670344876的实际F15/L2场续做：前向25°索引5、返向35°索引137。两种加载步2.5°/1.25°、两方向，共24个新场，保留原壳空间、罚参数、接触积分、冻结优化器和每步稳定性检查；逐态检查点后使用原24×128/48×256读场。四个文件及两个真实anchor的`--verify-only`已执行，回执`contact_local_angle_archive_preflight_4f20805d.json`；这项不冒充新的F2.5空间求解。相邻角步指标用细级分母，膜/弯/总能、幅值、力矩、表面应变及两指力均列出。

同批两项源分片径向任务见`notes/RADIAL_EQUILIBRIUM_CORRECTION_4f20805d.md`，独立于已实际执行但未通过径向驻点的uniform pilot。原v1代码/结果保持；v2支持逐块模式、续存检查点与细级分母。只派zero90/well30；full90本地逐块进行。活动参数在`extension_jobs_4f20805d_thirteenth.json`原样归档，共3个物理任务，前批K25不重发。


### 11.20 四厚度归档与90°源分片平衡（4f20805d）

h040的333成员、324 NPZ、972原始NPY和父链已实际核验。以下只读取官方归档及已保存小表，无新平衡或再积分：

```bash
python scripts/free_paths_h040_returned_figures_4f20805d.py --archive "$Q151_H040_ZIP" --out /tmp/q151-h040-returned
```

已实际生成1296条原生作图记录、h040总/膜/弯图和独立命名的四厚度方位图；旧三张幅值PNG只列哈希，不重复提交。两份h040审计表与原交付SHA逐字相同。输出、软件版本和源脚本见results/free_paths_h040_returned_figures_4f20805d.json；完整来源和原/细分母门见notes/AMPLITUDE_H150_H040_K17_RETURNED_4f20805d.md。

满幅90°新场在源855肩跨度的G3实际纠正、G5独立读回已完成；三能量、三个积分节点应变峰和两级余力通过本项门。恢复完整G5使用amplitude_radial_finish_4f20805d.py（SHA ffc54244…），每8径向点一块，1110块已完；准确命令、原父/新场/16,146字节完整JSON及精简恢复表的不同身份见notes/RADIAL_EQUILIBRIUM_CORRECTION_4f20805d.md。原均匀96→192失败结果不删除。

新增amplitude_nested_equilibria_4f20805d.py保持材料环、体架、M=5及积分规则。原K17新载荷丢失后，--native-start明确从官方旧native父场独立求K21，只复用已通过K17的数表比较；K21→K25才沿实际新场连续，二者与原K17分支是否对应另核；amplitude_nested_spectrum_4f20805d.py只供其真实系数工件返回后核完整切线。本地原载荷恢复遇磁盘满，独立K21启动又以137退出，尚无K21驻点；小中断表保留。第十四批只派native-start模式，原字节恢复模式不重复发云。物理完成与否另看该入口的实际receipt。

h020固定指距自由端的真实父包为artifact15675139739（run46926975423），内部300分钟预算退出124；保留88态至返程285°，只续88号280°至144号0°，再按完整曲线选择释放事件及独立读场。新薄入口contact_resume_h020_4f20805d.py单独固定原清单，不改已验h060恢复器的身份。最新接触空间的512角独立读场及实际状态传递见该批参数与回执，不能用纯表示检查替代新的平衡。

### 11.21 四厚度同场换权与实际第十四批（4f20805d）

四厚度比较仅读取原运行46931697963下H150的h=0.1/0.2/0.4/0.6 mm小结果，先核对源码、材料环、幅值/方位控制及两条历史完全相同，再按固定场的h、h³系数换权；不重新积分或松弛。

```bash
python scripts/amplitude_four_thickness_competitors_4f20805d.py --out /tmp/q151-four-thickness-check
```

生成96行CSV和JSON，SHA分别为 `a870134ffcc367da87a5a484bb7c912a84ca32a714ce1f227681f27182682a1c`、`3df268502829ad264d536fee23ec93a6e7f2aab5064e0ba1f539048b521152b9`；脚本SHA为 `d7b91d1e2687f5e4b3525f2244643a842a0d190ec80101a44cc518251f9219d8`。两次实际后处理逐字相同。未发现已存异厚度竞争者只针对有限样本，不宣称全局极小。30°低幅谷至零幅的差值不是高幅逃逸垒；八个细积分端点余力均未过门。详细数值和解释见 [四厚度说明](../notes/AMPLITUDE_FOUR_THICKNESS_COMPETITORS_4f20805d.md)。

第十四批已通过普通PR#7合入 `61d215769cadac16357d101d06b05bf7d8a561ed`，真实运行47024586442（#19）。三项请求为共同网格接触空间实际平衡、h020 fixed/free L2余57态及释放、native父种K21→K25；活动参数仍为同一第十四批请求，不因纯后处理提交重复触发。

### 11.22 实际接触切空间与30°保存场连接（4f20805d）

新增只读核对不改变第十四批物理请求：

```bash
python scripts/contact_dense_seed_residual_4f20805d.py --cache CACHE --grid-dir GRID --archive PARENT_F5.zip --out /tmp/contact_dense_seed_residual.json
python scripts/contact_whitener_subspace_4f20805d.py --cache CACHE --grid-dir GRID --out /tmp/contact_whitener_subspace.json
python scripts/contact_saved_branch_chord_4f20805d.py --cache CACHE --grid-dir GRID --archive COMPLETE_F15.zip --frozen-model-dir ORIGINAL_F15_SCRIPTS --out /tmp/contact_saved_branch_chord.json
```

PARENT_F5.zip为运行46935118573的正式工件15659181387；其整包和保存态SHA在JSON中。W维数201×195与290×284均满列秩；24个数值只设预条件分母下限，未删方向。原195维切空间嵌入新空间的最大主角正弦2.64e−15。30°旧场8×256原/增广空间余力均未过门，∞范数坐标不同，不按其大小比较优劣。[实际余力](../notes/CONTACT_DENSE_SEED_RESIDUAL_4f20805d.md) · [完整候选切空间](../notes/CONTACT_WHITENER_SUBSPACE_4f20805d.md)

弦路径用已完成F15/L2固定间距自由端的去/返30°场，源8107bf2058b0a19ba98825ade2fe11a7da122696，完成工件15670344876、运行46979218720。它保持六项上极片整体控制；16/32/64区间的方向导数括根峰一致至2.1e−17 J，但不是独立壳积分或空间收敛。其最大势能0.01795661607 J，高于两端3.87071/4.73417 mJ；只给这条允许路径的离散模型能垒估计，不给最小逃逸垒、完整空间鞍点或实物滞回。[方法及限制](../notes/CONTACT_SAVED_BRANCH_CHORD_4f20805d.md)

### 11.23 完整切线的等价块组装与手持覆盖表（4f20805d）

`amplitude_nested_spectrum_4f20805d.py --kernel separable` 在相同节点、权重、预应力和全部700/832个容许方向上计算完整切线；仅改变矩阵组装。原解析HVP在每个真实块作独立核对，原两个中心差分、skew、完整广义谱和G3/G5比较仍保留。只有新的K21/K25实际平衡工件返回后才生成谱任务；本次没有提交生产谱或重复平衡请求。

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/tangent_kernel_microbench_4f20805d.py --K 21 --full
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/tangent_kernel_microbench_4f20805d.py --K 25 --full
```

合成预应力块的708²/840²完整矩阵与原HVP逐列法相对差3.38e−16/3.34e−16，8个中心差分各不超过6.56e−12；软件过程RSS约97–98 MiB。纯组装时基预测缩短，不含真实几何、自然参考或I/O，不承诺云墙钟；这些数值不是壳平衡或物理特征值。[方法与适用范围](../notes/AMPLITUDE_COMPLETE_TANGENT_ASSEMBLY_4f20805d.md) · [时基和原始检查](../results/software_tangent_4f20805d/spectrum_kernel_budget_4f20805d.json)

手持覆盖表冻结03:04:58 UTC的16工况查询，并将03:06/03:07的h020及旧重复批次补充另记时间。`scripts/held_contact_matrix_4f20805d.py`只读保存小表，输出 [JSON](../results/held_contact_matrix_4f20805d.json) 和 [CSV](../results/held_contact_matrix_4f20805d.csv)；已两次逐字复现。L1为16完整、L2为3完整+2前缀，16个工程工况均未通过完整验收。旧零量绝对容差与严格细级相对口径分列，零初态不伪造相对通过；未发布工件不计新平衡。

### 11.24 固定指距两端条件的完整实际往返（4f20805d）

`scripts/contact_fixed_free_sync_completed_4f20805d.cjs` 只读取已完成的运行46979218720自由/同步实际曲线及原46926975423同步87态，按冻结参数逐个核run.json、文本成员SHA、原87记录、58新父边与10释放父边，再输出两条145点、8/10释放及共同控制差额。准备检查点382d258190233ade299dce0380afc59a31264743；脚本SHA与各ZIP身份见参数和主JSON。新同步NPZ的额外独立二进制复核尚未完成，摘要明记false。

在工程目录运行（先取得原文本回执，不重新运行求解器）：

```bash
node scripts/contact_fixed_free_sync_completed_4f20805d.cjs . /tmp/q151-fixed-end-comparison
```

所有六CSV和主JSON须逐字匹配提交版；脚本可在标准Node或纯JS运行器调用其两段纯函数，先前云端V8实执行已一致。root另独立从小CSV核145+145和8+10、41/145两组门、8个谱未决、三项峰值和弧度圈功，与主JSON一致。文件不替代新NPZ核验、位移空间/角步收敛，也不触发新物理作业。详见[完整范围与原值](../notes/CONTACT_FIXED_ENDS_COMPLETED_4f20805d.md)。

### 11.25 第十五批：接触算子核验与源分片折点（4f20805d）

活动请求与 `parameters/extension_jobs_4f20805d_fifteenth.json` 同字节，只有两个作业。原第十二至十四批、各厚度循环和30/45/60°原生折点保持各自运行身份，本批不重新请求它们。

1. `contact-sync-binary-and-compact-F5-no-solve` 顺序重读两个原同步ZIP和核对紧凑接触算子；总计零次平衡求解。入口冻结原计划和所有新脚本，分别记录子阶段真实退出码、实测时长和通过回执。紧凑核验强核旧F5父场与稠密参考，包含完整接触节点、全部新增列、两组实际/试探形及姿态变化。软件等价性不替代物理收敛。详见[接触算子说明](../notes/CONTACT_COMPACT_BACKEND_4f20805d.md)。
2. `fold-source-a90-K25-G3-center` 只取原run46931697963/artifact15667028418的order1260中心，核原64×128材料环、C0和h_seed=0.024的冻结白化，再作新G3源跨度的固定幅截面纠正及(r,k)=0解。h、h³分别作用于膜、弯，完整物理切线保留。G5、K33/K49、双侧实际极值与其他角尚未激活；源细积分和更高空间须续自真实返回场，不能把原生h_c当作已收敛值。

本地或同源CI可按下列两条入口运行；云端由冻结请求给出同一argv：

```bash
python scripts/contact_verify_sync_compact_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/contact-verification"
python scripts/fold_source_center_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/fold-source" --K 25 --order 3 --angle 90 --mode fold --fetch-original --minutes 255
```

折点入口对原生保存场只读回放，不重求原折点。先核固定截面正定性与驻点，再核有限截面余力对径向反力的影响、两种Schur式、两步导数和带量纲缩放的局部Jacobian；未分辨就保存原始值，不冠以非退化折点。不可变状态NPZ及每32块积分检查点只留Actions工件，Git保留哈希和小回执；同一目标恢复不改已存x的单个ULP。正常超时可接续，硬中断的阶段索引可重建bank。完整命令和恢复合同见[源折点说明](../notes/AMPLITUDE_SOURCE_FOLD_ENTRY_4f20805d.md)。

本次提交前已完成两名执行者的静态复核与逐文件SHA核对；Python完整运行和真实源折点尚未执行，首次CI回件才据实记录，不能写成提前通过。源码检查点为77ebddcd（折点）、bd16ae45（紧凑算子）、2894a98e（同步数组读回）及45107a5a（顺序入口）。

### 11.26 可恢复F90固定路径读场和K25单位差分布（4f20805d）

[源跨度读场入口](../scripts/amplitude_feasible_source_spans_4f20805d.py) 复用run46931697963的H150 h=0.6、K17/M5、25个实际场，先接真实F90，再连接原相邻控制。原Frame.segment已经返回J，新的分块累加不再换算单位。每块数值和每8块累计量只放NPZ；小JSON保留源/规则/25场/父链与各摘要。换runner须给独立读场工件的ID及整ZIP SHA，旧物理父工件15645460880的作用和读场进度工件区分。恢复只复用严格匹配的级别和完成块。

```bash
python scripts/amplitude_feasible_source_spans_4f20805d.py --self-test
python scripts/amplitude_feasible_source_spans_4f20805d.py --levels G3-n128,G5-n128 --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --work "$Q151_OUT/f90-source"
```

此处只提交准备代码，未激活云请求、未执行Python自测，也没有新的源积分结果。四个预定积分规则及后续256角节点的独立比较、实际恢复命令见[说明](../notes/F90_source_span_path_4f20805d.md)。现有近零膜量和首连接未决仍保留；给定连续路径的有限积分上界不能替代Emin(C)或逃逸垒。

另收录已完成的K25单位幅值差自然态二次量：48×128、96×128、96×256、192×256四级；只是同两个真实场的分布读场，无新平衡。两个原局部NPZ的严格摘要、自然控制回放、12行小表及限制见[说明](../notes/FOLD_K25_SECANT_SUPPORT_4f20805d.md)和[参数](../parameters/fold_K25_secant_source_4f20805d.json)。384×256部分未完成，不据此改临界厚度验收。

### 11.27 H150 0.8 mm的已返回原生路径（4f20805d）

原run46931697963、job143649483014、工件15686826846，物理源为fa0a95e4e175de96e00964c071820d20b799863f。新增250+74态只读汇总；[冻结参数](../parameters/free_shell_H150_h080_K17_summary_4f20805d.json)列正式ZIP大小、SHA、九个非状态成员、全部状态清单位置与三个预期输出SHA。该参数同时如实记录此前超出API小文件限制的读取，后续只接收小文本；大源件应由终端或CI取得。

```bash
python scripts/free_paths_recover_returned_case_4f20805d.py \
  --archive "$Q151_CACHE/official_artifact_15686826846.zip" \
  --receipt results/runs/46931697963/extension-1-free-all-H150-h080-K17/run.json \
  --parameters parameters/free_shell_H150_h080_K17_summary_4f20805d.json \
  --out "$Q151_OUT/h080-audit"
```

入口先核整ZIP、333成员、324 NPZ、972数值载荷及父链，再调用冻结的两份JS汇总器重建JSON/CSV与严格门小回执。现有三小结果通过同一实际输入的JS内存重放；正式Python/Node/ZIP全程尚未运行，独立数组复核计数仍为零。非零有限量用细级分母；零分母为未定义并列绝对尺度。九个指标名称和残量有限性强校验，区域门仅沿用原压缩读场标记，不能冒充区域数值重新判门。

新表分别列原生驻点、细积分驻点及严格全局/原区域组合；自然形舍入能量的相对门失败不改变其零能极小性质。物理空间、相位角步及平衡余力仍待收敛。[数值及限制](../notes/AMPLITUDE_H150_H080_K17_RETURNED_4f20805d.md) · [root小表一致性](../results/free_shell_H150_h080_K17_root_consistency_4f20805d.json)。没有重复求解已保存状态。

### 11.28 第十六计算批：实际接触前缀与源积分路径（4f20805d）

本批[冻结请求](../parameters/extension_jobs_4f20805d_sixteenth.json)共三个作业，SHA 4c34b86e801d11cf88f33d9b56eeea5bfeb1e21f7748ebd24999db85d372fea7。

1. `resume-contact-h020-compliant-free-L2`从原run46926975423工件15687678613接续，完整原94态逐字保留，从下降250°的index94开始补51加载态，然后由原求解器选择释放并独立读场。原脚本、几何、627壳自由度、h=0.2、双指kf=1 N/mm、kp=128、壳16×128/K12/M8、接触48×1536和5°角步均不变。原任务的300分钟上限只说明未做完，不是物理失败。新版通用恢复将双指位移、弹簧能及双指余力纳入回放，fixed分支仍要求d=0；具体原件摘要与物理参数见[父记录](../parameters/contact_resume_h020_parent_4f20805d.json)。
2. `source-K17-H060-a90-23-interior`从原H150/h0.6/K17的201–223真实父场各做G3源跨度纠正，共用几何；G5按32块同时累计这些新场的第一变分、三能量和三节点峰。满幅200与零幅224的已过径向结果只引用；不重算其平衡。每态存恢复字段，资源中断或14步未达门限时按真实迭代续接，完整采样与物理验收分列。[原父计划](../parameters/F90_source_span_path_4f20805d.json) · [唯一内部作业](../parameters/amplitude_radial_profile_4f20805d.json) · [两个实际端点](../notes/AMPLITUDE_SOURCE_ENDPOINTS_4f20805d.md)
3. `F90-source-span-g3g5-H150-five-figures`先执行已准备的F90数值自测，独立生成0.8 mm新E(C)分项图与五厚度C(α)图，再以245分钟预算读原25场和真F90连接的G3/G5源积分。只读给定场，没有新平衡；自测失败不执行生产积分，已封存的部分进度可恢复。两个规则及其匹配比较齐备才报读场完成；仍不冒称连续壳物理路径已收敛。原四厚单独图不重新发布，D150不预造数据。[绘图小表清单](../parameters/free_paths_small_plot_sources_4f20805d.json)

```bash
python scripts/contact_resume_h020_4f20805d.py --case contact-h020-compliant-free-L2 --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/contact-h020-compliant-free"
python scripts/amplitude_radial_profile_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/profile90" --minutes 250
python scripts/free_paths_F90_source_span_figures_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/F90-readback-figures"
```

脚本准备时本地执行器仍不可用，未声称已编译或产新PNG；实际CI返回后记录真实数值/图/退出状态。源幅值内部读取和F90入口均支持独立进度工件ID或本地ZIP与完整SHA的恢复，未完成点不补零。既有h020固定指距、其他厚度/端部及源折点作业继续运行，不重复派发。

本批同时补齐发布阶段的来源清单登记：每次普通push尝试先fetch最新main，只恢复本run唯一的数值回执目录，再由 `merge_source_manifest_4f20805d.py` 在runner本地读取完整清单。它只插入本会话16–21六件固定SHA回执所列的新键，原清单字节保留；已有不同值不覆盖，写独立 `source_manifest_merge_4f20805d.json` 状态。16本身没有patch对象，只加指向其原回执的条目。manifest错误不阻断数值回执发布；源清单实际合入状态须等真实CI返回，不提前称已完成。

