# 批次227：真实松手、受持终谱和半幅材料检验

会话Mech-q151-4f20805d-20261202；前批提交 `8b59e5ab6b625f4a11c24f0ffa8aa427e4202ca8`，run47577725236。继续Q0—Q4，Q5已有改写及原接受数值保持。[物理结果与范围](held_release_stability_and_material_space_checks_4f20805d.md)；[各原件、哈希与实际容量](../results/source_receipts/public_batch_227_sources_4f20805d.json)。

## 从同一真实45°受持场单独释放

H150/.6 mm、固定指距、下极自由，真实首圈第9点。松腰后回到天然A形，随仍被捏住的上极保持整体45°姿态：幅比1.000000103984，壳能1.2301914293e-15 J，投影余力9.5441459769e-7；4125允许方向最低特征值+.962818774615，两差分步与独立积分及共同面峰检查均已登记。

另一次松极保留两腰球，实际驻点幅比1.000018433585，总势2.6450253819e-11 J，每指开口分力.000129723409/.000126954430 N。仍未完成稳定性分类：4131维全步已4131列，半步已480列，剩3651列。后继保留原驻点和所有已有差分列，只补未保存的同场材料切线与缺列，不重求已受理平衡。[两释放正式数值](../results/contact_H060_actual_out45_released_waist_and_polar_candidate_4f20805d.json)

只读接收run47574088671/job145843383589，原文提交85b960222af159b15d11f174c80934457faa13a4；ZIP15956181247、14679字节、SHA256 f7bfd81f09a23c2350c703ef15df2858c41a74d90ae20fe0a768ae0fdffcac7c。两原物理释放档和同一母场签名详见正式数值，不与另一个静态45°形状混用。

## H150/.8 mm固定指距、两极同步的返310°独立场

原2048场及同场G3/2048、G5/4096和96×512共同面峰直接复用。原七行控制的实际表示给3584允许方向，完整终谱最低值+.00622867885359，分辨带.0002，分类resolved_positive。这个结果限于该空间和该独立受持场，不增加真实首圈151点或完整圈计数。原位移空间增加压区方向曾使三面峰差23.58%—41.10%，该误差仍须继续检验。

run47550075227/job145767533787，源提交f7927a16266e27a72a383c3d15c2a167c4c09de7，发布64f400df5933be11775bd106e919d6251b7fa2dd；ZIP15953569350、361914字节、SHA256 7a0158becfb39c56d82b5b53c31f5aae574acfa6ba9c84923fa4b116ca47a26f。完整谱105589字节仅由原运行计算，原清单给其SHA；本次读整个6909字节原摘要及其余小原件，不切开读取谱正文。[完整来源与实际控制](../results/contact_H080_fixed_sync_return310_measured_seven_row_3584_spectrum_4f20805d.json)

## D150及H150/.8 mm半幅，45°M9减薄侧

三个实际结果在同一接收器中逐项重放，7份完整原件合169739字节，各自小于100000字节；物理计算不重跑。[正式表](../results/source_receipts/D150_five_half_fields_H080_midpoint_fields_and_a45_thin_M9_wall_4f20805d.json)

D150/.6 mm五半幅两源60/60项通过，位移空间49/60；0°外面峰差2.14466%、90°中面峰差2.43817%。本批只补这两个角的36个材料方向，使用D150自己的自然矩阵、直接旧块和原15×24交叉块，按自身两材料环及37个相位种子核几何。旧3009方向不改，新物理3045/固定3037；只新增相应交叉作用，必要时按真实余力校正。

H150/.8 mm这两个半幅已完成新增36方向：原场不需迭代，独立积分24/24，空间22/24；仅两项固定近零S分量相对值失真，原绝对差2.205e-16/1.761e-16 mm照列，不把近零分母说成有限物理峰不收敛。

45°M9在原中心厚度的.99倍(.00301701482593 mm)，同一支上的中间最小反力为负、两侧为正且幅方向曲率相反。M11自己的±1%仍由226实际作业检验，不能用M9替代。

三个源读数均来自run47553641714，实际档为D150的15955852773、H080的15955083839和45°薄侧的15955882687；提交、SHA、原路径、场和力身份逐件在参数与正式表中。

## 接收与作业复现

在工程目录执行。接收器仅按固定来源读取原数值，缺失的已归档Git原件按原提交取回。

```sh
node scripts/receive_contact_release45_and_return310_spectra_4f20805d.mjs parameters/contact_H060_actual_out45_released_waist_and_polar_candidate_4f20805d.json results/contact_H060_actual_out45_released_waist_and_polar_candidate_4f20805d.json
node scripts/receive_contact_release45_and_return310_spectra_4f20805d.mjs parameters/contact_H080_fixed_sync_return310_measured_seven_row_3584_spectrum_4f20805d.json results/contact_H080_fixed_sync_return310_measured_seven_row_3584_spectrum_4f20805d.json
node scripts/receive_D150_five_half_fields_H080_midpoint_fields_and_a45_thin_M9_wall_4f20805d.mjs . > results/source_receipts/D150_five_half_fields_H080_midpoint_fields_and_a45_thin_M9_wall_4f20805d.json
```

|后继任务|入口|
|---|---|
|contact-H060-fixed-free-out45-polar-actual-stationary-halfstep480-of4131|[准确CLI](../parameters/contact_H060_out45_polar_actual_stationary_halfstep480_of4131_4f20805d_job.json)|
|D150-own-zero-and-ninety-fixed-half-material-midpoints|[准确CLI](../parameters/D150_actual_half_fields_at_zero_and_ninety_native_phase_midpoints_4f20805d_job.json)|
|plot-measured-45-and-90-degree-fold-spaces-and-151-accepted-grip-load-bounds|[准确CLI](../parameters/plot_measured_fold_spaces_and_grip_prefix_bounds_4f20805d_job.json)|
|a60-released-chord-two-true-sources-with-eight-constraint-rank|[准确CLI](../parameters/a60_released_chord_existing_cartesian_rows_and_eight_control_rank_4f20805d_job.json)|
|H060-read-original-fixed30-source-cursors-and-stopping-control|[准确CLI](../parameters/H060_first_full_fixed_curve_source_stop_and_actual_arrays_4f20805d_job.json)|
|contact-H060-fixed-free80-4197-actual-4096-source-cursor-before-any-continuation|[准确CLI](../parameters/contact_H060_4197_original_4096_trial_cursor_then_physical_continuation_4f20805d_job.json)|

绘图仅渲染已登记的45°/90°相邻折点和16种握法151个已测控制点。载荷峰是各自已走角度上的观测下界，未外推整圈；原20张报告图片和已有E(C)图保持。

## 三个原停止点

60°只读原3745系数的完整H/g及八个物理控制行。原失败为零H行的数值缩放假设；先实际检查约束对零行组合的秩和余功。秩可支撑时只把零行坐标尺度设为1，保持完整KKT方程；不能分辨时输出空响应与原证，不补刚度。原故障见run47574088671的2592字节failure.json及本批参数。

H060/30°定幅首批从214905877字节实档读取真正中断、G3/G5累计NPZ的done/contract和逐数值数组SHA；没有发布正文时不能猜测错误原因，更不重算原完整场。

H060独立80°的4197方向原档5508754字节先读取实际失败和4096场/梯度/试场累加。只有原Timeout且存在实际可恢复进展才调用原求解器；其他情形只给原证，完整已有源和候选次序保留。本点不增加真实首圈计数。

## 可恢复的旧迭代记录

本批普通归档251个旧迭代history及其517条完整相对链接，共1975570字节；各自已受理点、系数场、梯度、CSV和原生产档保留。原字节、Git模式、SHA和原相对链接可从[登记](../results/source_receipts/archived_free_phase_iteration_alias_groups_4f20805d.json)精确恢复；[至226的入链核对](closed_free_phase_iteration_alias_review_through_226_4f20805d.json)及提交前的新增边核对均登记。

同时交付运行发布时的普通归档后备：仅对参数列明的32个旧压缩读回及475个已闭合搜索记录/591链接，逐当前模式、原Git、保留物理点和入链检查后方可实际归档。未执行的后备量不计入本批释放空间。压缩读回与CSV不视为相同数据，原Git完整字节和哈希用于恢复。

R42公开22:24:45.499489 UTC、私库22:24:52.437418 UTC真实pull已核，三README对象未变。规则每小时内继续刷新；终端22:21:22 UTC仍不可用，GitHub22:24:17 UTC恢复后已普通提交226。旧Actions连续运行，新提交按最新main重放并保留并行输出。
