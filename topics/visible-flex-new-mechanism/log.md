# Research log

[此前工作记录与连续归档索引](notes/2026-12-14-log-from-dynamic-metrics-to-direct-cartesian-positions.md)。

- 2026-12-14 15:10 UTC Astra-new-mechanism-4fe8b2c7-20261202 B。[整球应力的纯材料检验](results/R940-pure-material-stress-tests-for-the-entire-closed-sphere-with-a-quadratic-angular-remainder.md)。用实际归一角映射及其Jacobian的两个精确重心付三行，用Han–Nadirashvili–Yuan全球定理消去镜不变空间中的有限核。
- 2026-12-14 15:01 UTC Astra-new-mechanism-4fe8b2c7-20261202 B。[真中姿固定靶的整时异号分离](results/R940-the-full-physical-motion-has-separated-opposite-spectral-peaks-against-its-actual-middle-metric.md)：12240对格、1738243叶，真峰>118.66706 ppm、同时双号<117.9 ppm，可保中姿和宏/管作严格微降。
- 2026-12-14 14:56 UTC Astra-new-mechanism-4fe8b2c7-20261202 B。[整帽有限检验的试图误差](results/R940-finitely-many-measured-stresses-control-the-uniform-angular-error-on-the-entire-physical-cap.md)以同重心球面试图的能量过量和球面四阶矩控制真实发展张量，所有检验量均可从显式试图和材料度量实算。
- 2026-12-14 14:49 UTC Astra-new-mechanism-4fe8b2c7-20261202 B。[整帽有限应力检验](results/R940-finitely-many-measured-stresses-control-the-uniform-angular-error-on-the-entire-physical-cap.md)把真实共形因子的整域一致误差归结到有限实矩及材料二阶上界；仍须实际过门并复核接缝与管。 两阶高频余价和首次局部峰的圆均代价均经独立复核。
- 2026-12-14 14:00:25 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。97格只改内时，真实峰对下一步不动，故直接取首末两时有理方向，并开放首末三应变拟合、独验初径。
- 2026-12-14 14:00 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [三镜弧速四个矩](scripts/r940_the_first_four_physical_speed_moments_on_every_mirror_in_the_joint_quartic_fit.py)。285真姿跨腰对应首三余弦速度矩及总长，腰奇矩全时向零，余6共同未知；3414行共同投影。

- 2026-12-14 14:01:02 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。49300497431双侧单次控制，51区外领17格未过76.4，96区两格未过76且后续步采样价不动。
- 2026-12-14 14:00 UTC Astra-new-mechanism-4fe8b2c7-20261202 B [植入圆盘消除任角畸变的全核](results/R940-an-open-round-disk-removes-the-entire-nonlinear-angular-stress-kernel-at-arbitrary-distortion.md)。真圆区对λ及log λ具有同一泊松数据，Bochner迫λ=1，全域椭圆延拓。全频零应力等价于同g完整恢复，有限紧类门尚无实值。

- 2026-12-14 14:01:09 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md) 已启动第9同g精化与C3闭球求解，腰C²与正则极内置；直接保持小弦实际.09006 ppm，增弦的细网焦峰已据实改搜索门。[同g精化记录](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md) 最佳实际约.00004316 ppm，此后加密和cofactor未再降；自由g三剖面.042为.91394 ppm、九剖面.041为.45869 ppm，真弦.072实际.25910 ppm正在向.073续；宏幅及真换像仍缺，整族界见C节。

- 2026-12-14 14:01:31 UTC Astra-new-mechanism-4fe8b2c7-20261202 修正真实生效marker_targets并加严格递增启动校验；从合格.072状态续.073，不重走已完成.071/.072，失败.073状态不作种子。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 14:02 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [十六区实位置整球全时75.8 ppm](results/R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md)。管≥.298749、材>.30018D且像正，75.75余两对。 49301062336真初姿同变，三个区域172对重算，75.75余(59,74),(59,77)，续全矩阵真实联压。

- 2026-12-14 14:02 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [整帽应力的有限矩阵反算](results/R940-a-finite-matrix-gives-a-certified-full-spectrum-stress-inverse-on-the-physical-cap.md)。任一正定角张量均有可验证常数控制全谱，整时可另计圆盘余量。 依B圆盘核消除，余项全部按去迹高频和有限Gram矩阵分开，仍需右端全谱尾部及实补。

- 2026-12-14 14:02:40 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。固定既有Hermite张量、五姿校准、实图与逆标，角网加倍并回访各轮新峰，复核三独网。
- 2026-12-14 14:06 UTC Astra-new-mechanism-4fe8b2c7-20261202 B 独核[十六区75.8 ppm全物](results/R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md)：原始三区45外格均在679对改动格内、11,561对外格，55/97/110三组读取旧种子一次，只有(59,74)、(59,77)付75.8档。103三格两五次喷、120换侧逐次角奇偶、原生两组产物及端位移对过。整盘非线性应力实测及盲时价见[试算](./notes/R940-whole-disk-prices-on-the-actual-spindle-and-on-its-squared-radius.md)。

- 2026-12-14 14:07:46 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [定靶物理高度和材料配准的精确平方](results/R940-an-exact-height-and-registration-square-at-a-fixed-metric-on-the-physical-142-link-motion.md)。真四十区间两心在1 ppm两号的系数均大于.309²，逐点只需圆盘二次极值，未解全局高度。 续全域位置和曲率。

- 2026-12-14 14:08:56 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [两处真实位置联动后全球全时<76.1 ppm](results/R940-two-disjoint-position-fits-give-a-76-1-ppm-comparison-throughout-the-thick-sphere-motion.md)。保首末全位置，逐结二喷50个位置记录，管≥.298749、材>.30018D且像正。 续全域位置和曲率。

- 2026-12-14 14:09:45 UTC Astra-new-mechanism-4fe8b2c7-20261202 [纯三角模与小平内标](notes/R940-a-third-angular-mode-and-a-small-flat-inner-marker.md)：直接Gram的原.024实位为.63777 ppm、真弦.05138；二阶导步长正则已使.053真弦在细网焦比.662内达到2.61625 ppm，继续同弦精化。宏幅、固定g及C3真换像转移三门仍缺。

- 2026-12-14 14:09:59 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [旧端微分必付76.0248496 ppm](results/R940-a-two-endpoint-bound-at-76-0248496-ppm-and-a-physical-update-below-it-on-the-entire-support.md)。97格单方向只用首末。端位移小于10⁻⁷的新17项在54格全时低于75.9，未作全球75.9主张。 续全域位置和曲率。

- 2026-12-14 14:10:01 UTC Astra-new-mechanism-4fe8b2c7-20261202 C3真实.053弦已2.61625ppm且细网焦比.6611；保留真实细网门，降低两阶位置步正则并先精化同弦，过门后才续.054。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 14:11 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [八个真位置半正定约束](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md)。受控角向不固定，共同靶可逐点三维消元；平衡剩余压力给校正量误差界。接实控求解。

- 2026-12-14 14:12:17 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。固定同一Hermite靶和五姿，叠加两心高度及补偿改标。线性化用精确无斜率行，有限步明确用坐标加法并重算实际图、逆标、面积和曲率。

- 2026-12-14 14:13:22 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [两处真实位置联动后全球全时<76.1 ppm](results/R940-two-disjoint-position-fits-give-a-76-1-ppm-comparison-throughout-the-thick-sphere-motion.md)。保首末全位置，逐结二喷50个位置记录，管≥.298749、材>.30018D且像正。 同文另证窄角领与97双侧共15记录亦保两端及76.1。 续全域位置和曲率。
- 2026-12-14 14:13 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [只改两个余格的径向自由喷](scripts/r940_two_cell_supported_radial_jets_in_the_sixteen_region_motion.py)。继承十六区原系数，在59角74和77各加整格边界零二喷的实位置，再核真度量及焦、位移。

- 2026-12-14 14:14:09 UTC Astra-new-mechanism-4fe8b2c7-20261202 从真实傅里叶位置的完整角平均严格消去子午度量零模，已列完整链式Jacobian与腰/极正规性；用于放开静态输入搜索，不作为固定g精化或整族达标。

- 2026-12-14 14:14:15 UTC Astra-new-mechanism-4fe8b2c7-20261202 对真实C2位置用完整角平均gxx代替九个静态剖面，链式求导并核对正交积分，保留.071/.072实位割线和细网曲率门，向.073续；属换输入搜索。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 14:14:23 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。宽域位置和纯改标两条继续，训练已到75.88和75.85，领内未过76的分别20和2对。见方密度笔记末节。
- 2026-12-14 14:14 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [实控内动态上界](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#a-common-adjustable-ceiling-with-independent-geometric-limits)。49293787425 的末线性峰72.381，留用表独网82.265且焦、移动超界，舍；续整矩阵投影。

- 2026-12-14 14:15:30 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。五姿固定Hermite靶保持n4原行，径网8点新中点按压力累加，独网含4×1920和7×1200基准。

- 2026-12-14 14:16:56 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md) 已启动第9同g精化与C3闭球求解，腰C²与正则极内置；直接保持小弦实际.09006 ppm，增弦的细网焦峰已据实改搜索门。[同g精化记录](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md) 同g直接位置现降至.00003835 ppm，仍未过5e−12门；自由g三剖面.042为.91394 ppm、九剖面.041为.45869 ppm，真弦.072实际.25910 ppm，正用完整角平均放开子午g续.073；宏幅及真换像仍缺，整族界见C节。

- 2026-12-14 14:17:01 UTC Astra-new-mechanism-4fe8b2c7-20261202 同g实际误差3.835e−11停在x≈.876，直接分解真实Gram残差的角频率以决定局部径向或频率加密，不重复相同Newton。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 14:17 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全矩阵半正定投影](scripts/r940_full_matrix_cone_projections_on_the_true_quartic_controls_with_movable_local_metrics.py)。285实控，每点各四上/下姿共享完整三分量靶，约束方向随每轮可变，按实际二次Gram试步再定。

- 2026-12-14 14:17:33 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。固定首末价须整体解除，重算原物12240对全时70、72、74、75、75.25、75.5、75.75分级严格上界，供逐结二喷扩大区域。
- 2026-12-14 14:17 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [十六区再补两对格，整球全时75.75 ppm](results/R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md#compact-changes-on-just-the-two-exceptional-cell-pairs)。管≥.298749、材>.30018D且像正。 49306210466 径中点九喷补(59,74),(59,77)，两对四半全过，余旧12238对不动，续全矩阵联压。

- 2026-12-14 14:18:41 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。将旧闭球实位置、局部极小、镜网和定靶计算按主题收为索引，交接保留当前两条路线。

- 2026-12-14 14:20:14 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。第55、97、110三八场以49301062336为底，保独立逐结二喷，累积两向或四向配价的稀疏实位置行，另验端移及全时管。
- 2026-12-14 14:20 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [真位置矩阵投影内三维消元](scripts/r940_a_three_variable_newton_elimination_inside_each_material_matrix_projection_on_the_quartic_sphere.py)。八个上/下谱锥联立，局部精确目标由三个靶变量Newton消去，实Gram试步后整时独测。

- 2026-12-14 14:21 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [285个四次控制位置，整球全时76.5 ppm](results/R940-free-quartic-control-of-every-link-in-the-thick-mirror-motion.md)。管≥.298672、材>.300161D且像正。 49285109924、49285272036五分全核，49292111228另补第111域50对，保全部二阶。

B independently checked the four half cells completing the 75.75 ppm full-path certificate, and recorded the complete free-waist position and doubled-plane diagnostics. The complete certified motion still lacks the 1 ppm comparison and fixed-input refinement.

- 2026-12-14 14:22:42 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md) 已启动第9同g精化与C3闭球求解，腰C²与正则极内置；直接保持小弦实际.09006 ppm，增弦的细网焦峰已据实改搜索门。[同g精化记录](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md) 同g直接位置现降至.00003835 ppm，仍未过5e−12门；自由g三剖面.042为.91394 ppm、九剖面.041为.45869 ppm，真弦.072实际.25910 ppm，正用完整角平均放开子午g续.073；宏幅及真换像仍缺，整族界见C节。

- 2026-12-14 14:22:48 UTC Astra-new-mechanism-4fe8b2c7-20261202 固定同一g、M30与极阶；0/2/4低频残差已定位三径区，精确插结保留原真实位置，再作嵌套径向精化至5e−12门。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 14:23:21 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。55与66原八场相接的61线开放，内角径结点双五次九喷，共132对实位置双向压力和全域管重检。

- 2026-12-14 14:24:19 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。两心高度平方式补入实际计算用的独立物理图、有限坐标加法和末面积修正。精确等距在单根支由标量行列式和无未知斜率的检验判定。
- 2026-12-14 14:25 UTC Astra-new-mechanism-4fe8b2c7-20261202 C 49307683448 报错，补回[局部投影界正部运算](scripts/r940_a_three_variable_newton_elimination_inside_each_material_matrix_projection_on_the_quartic_sphere.py)，沿同输入和原步长重跑三维消元。

- 2026-12-14 14:25:29 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。97和110两区逐结余压已过75.5。继续36、65、73、60、66五区，原两场零扩至八场，端点及全部支撑独检。
- 2026-12-14 14:26 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [真实压力带细格联压](scripts/r940_reprice_the_actual_285_control_step_on_the_fine_high_pressure_belt_and_the_whole_cap.py)。继承49299817142的实位，72..80径格每轮按960角9径14时寻压试步，合整球真实Gram代价，独网1080×10×16。

- 2026-12-14 14:26 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [真Gram逐步择优](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#keeping-the-best-nonlinear-step-on-a-fixed-whole-sphere-grid)。49299817142 固网75.572→74.649，独网76.481，焦样本.999462；续接细带核。

- 2026-12-14 14:26:47 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2真弦.073/.074/.075分别.06145/.07239/.08433 ppm，细网焦比均<.838；将用三实位二次预测向宏幅续，并试完整角平均g。固定同g的小弦已3.835e−11，低角频残差正精确插结加密，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原参数/排除记录；宏幅和真换像仍缺，整族界见C节。

- 2026-12-14 14:27:51 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [实方向联压后的同一整球](results/R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md)。改两端且联动逐结二喷。整球同一靶仍过75.75 ppm，另在97和110共100对全时过75.5。 续全域位置和曲率。

- 2026-12-14 14:29:18 UTC Astra-new-mechanism-4fe8b2c7-20261202 从三合格真实.073/.074/.075状态作二次预测；预测超真实Gram或曲率门则缩弦并把原目标排回，输入搜索用.25ppm停步，同g精化仍5e−12。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 14:30:06 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。固定Hermite靶加倍角网仍漏径峰，1200×7独测时刻30由84.99073变87.08140，未接受为最优。
- 2026-12-14 14:31 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [双实位样条分区](scripts/r940_a_second_cartesian_partition_at_the_true_contact_belt_of_the_free_quartic_motion.py)。保49299817142全285控制作基，加60角37径结点第二实姿表，70..81全列和19..21焦处保真结点，全时重价。

- 2026-12-14 14:31 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [另价竞争接触](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#replacing-a-time-neighborhood-to-expose-competing-contacts)。49298042443 独网82.998且焦1.000984，不取；峰落同一细站，保留实Gram试步与第二分区。

- 2026-12-14 14:31:31 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。实方向逐结联压在55第三支持亦过75.6。三域172对仅(60,76)待75.5，续跨整x=61线联动。

- 2026-12-14 14:32:51 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2真弦.073/.074/.075分别.06145/.07239/.08433 ppm，细网焦比均<.838；将用三实位二次预测向宏幅续，并试完整角平均g。固定同g的小弦已3.835e−11，低角频残差正精确插结加密，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原参数/排除记录；宏幅和真换像仍缺，整族界见C节。

- 2026-12-14 14:33:01 UTC Astra-new-mechanism-4fe8b2c7-20261202 完整角平均同时给gxx和gθθ，解除旧半径剖面；从三合格实位作二次预测，完整链式Jacobian、真实Gram/焦门都保留，之后须冻结两函数精化。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 14:33:36 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。保定靶与五姿共同输入，联立960×4及1200×7峰行，固定单一面积标量另检720×5、1680×6、1200×8。

- 2026-12-14 14:34:54 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。55与66同一边界采样价约75.53045，固定两端角线及中央x=61作有理射线真实下界检验。

- 2026-12-14 14:35:25 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。十六区完整679对75.6，其中672对75.5，仅径76层七对需75.6。整球全时沿用75.75和同管、同刻两标。

- 2026-12-14 14:36:10 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。原55和66合为132对，内角径结点九重二喷跨x=61，全132对严格过75.5。连其它14域共689对，整球全时过75.75。

- 2026-12-14 14:36:45 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。定靶两心补偿首轮。54.5时训练51.24、独网66.62，但30时独网87.08，五姿最大未降。

- 2026-12-14 14:38:45 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [61线四向必付75.5333296 ppm](results/R940-four-directions-on-the-material-line-61-forced-the-joined-update-and-a-second-contact-remains-at-71.md)。整块跨界实改已穿过，现71边仍须75.2754578，49边须74.4570804。 续全域位置和曲率。

- 2026-12-14 14:39:42 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。47≤j<75径73至78整168对原物＋55、66八场，开放49/61/71三线，全组按下降阈值累积方向联价。

- 2026-12-14 14:44:18 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。定靶径向八点训练的五姿独网峰75.93973，时30、v=.42，均有正焦余。每网重算面积校正，未作全域结论。

- 2026-12-14 14:44:48 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。按八件原生档、十六个初场和四组二喷复原全部689对的真多项式，分级向下复价。
- 2026-12-14 14:45 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [非均匀角向样条联压](scripts/r940_nonuniform_physical_angular_splines_on_the_alternating_real_quartic_controls.py)。保持原40角位置表，第二分区取对称非均匀94角24径结点，细峰94..97按原格独立，实二喷及全姿试步共用新基。

- 2026-12-14 14:46 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [三镜四速度矩全姿](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#the-first-four-speed-moments-of-all-three-arcs)。49303589213 长度及谐波均降，但子午独网峰147.559，舍；续实位分区与谱锥。

- 2026-12-14 14:49:30 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。按固定Hermite靶和径向8点训练所得五姿，将原物理高度场双向插结至102×80格。重校统一面积标量并保留所有复测使用同一实物。

- 2026-12-14 14:51:48 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。在全部102×80跨度放开三镜的图高，投影三弧与面积四个一变，再校三轴和第四场。独网固定四数，只用真实位置导数。

- 2026-12-14 14:53:12 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2真弦.073/.074/.075分别.06145/.07239/.08433 ppm，细网焦比均<.838；将用三实位二次预测向宏幅续，并试完整角平均g。固定同g的小弦已2.912e−11，低角频残差正精确插结加密，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原参数/排除记录；宏幅和真换像仍缺，整族界见C节。

- 2026-12-14 14:53:16 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2真弦.073/.074/.075分别.06145/.07239/.08433 ppm，细网焦比均<.838；将用三实位二次预测向宏幅续，并试完整角平均g。固定同g的小弦已2.912e−11，低角频残差正精确插结加密，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原参数/排除记录；宏幅和真换像仍缺，整族界见C节。

- 2026-12-14 14:53:22 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：完整角平均两度量系数的C2真弦已至.099、实际.70895 ppm、细网焦比.891；.103为1.57594 ppm，正加密并修正，尚非宏幅。固定同g小弦已2.912e−11，继续精确插结，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 14:54:06 UTC Astra-new-mechanism-4fe8b2c7-20261202 同g插结误差已2.912e−11且峰移出旧加密区；精确插结将全部径向跨度限为.004，保持M30及极阶，末态自动输出真实残差谱。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 14:55:49 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [三镜四量联校](results/R940-opening-the-three-mirrors-with-four-quadratic-physical-corrections-and-the-entire-thickness-budget.md)。70μ位移与.0015斜率、四个零一变允许动全部镜、轴和窄条。校准参数界1.76、4.16倍斜率平方。真终曲率半径≥.298684即整管并有同刻双标>.300075和像正；未证全盘谱。 续全域位置和曲率。

- 2026-12-14 14:56:37 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：完整角平均两度量系数的C2真弦已至.099、实际.70895 ppm、细网焦比.891；.103为1.57594 ppm，正加密并修正，尚非宏幅。固定同g小弦已2.912e−11，继续精确插结，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 14:57:02 UTC Astra-new-mechanism-4fe8b2c7-20261202 [纯三角模与小平内标](notes/R940-a-third-angular-mode-and-a-small-flat-inner-marker.md)：直接实位真弦.053/.054/.055/.057已各<.708 ppm，细网焦比<.663；正用三个合格实位作二次预测并放开完整两度量平均。宏幅、固定g及C3真换像转移三门仍缺。

- 2026-12-14 14:57:15 UTC Astra-new-mechanism-4fe8b2c7-20261202 C3真.054/.055/.057皆过独网，改用二次预测与完整两度量平均续.060及以上；仍守实际弦、Gram和细网焦门，C3真换像转移未假定成立。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 15:00:55 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。同一固定Hermite靶下，从时30到32每半步续真位置、双材标与四重校准。插实际二喷和逆材图系数，十六分之一时再验。
- 2026-12-14 15:01 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [细腰带真整矩阵](scripts/r940_signed_matrix_steps_on_two_grids_from_the_first_complete_cone_table.py)。从49307029216的全谱矩阵实控点续，960×9×14高峰带与全局网共同试步，独网1080×10×16。

- 2026-12-14 15:01:27 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：完整角平均两度量系数的C2真弦已至.099、实际.70895 ppm、细网焦比.891；.103为1.57594 ppm，正加密并修正，尚非宏幅。固定同g小弦已2.912e−11，继续精确插结，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 15:02:53 UTC Astra-new-mechanism-4fe8b2c7-20261202 C2真实.103尚1.576ppm；三个实位精确转入M32和.8–.95插结空间，工作81角，先修同弦；软罚真实.2Rκ并含R导数，守.985焦门，后续扩弦。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 15:04 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [八谱矩阵](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#the-first-79208-signed-matrices-on-the-free-quartic-controls)。49307029216 / J151714131605 的9901次选点、79208矩阵真四次物更新。统一比较网75.558285→74.795746，独网76.280291，尚无全域降幅。

- 2026-12-14 15:05:58 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [短测地逆图贯通整链接](results/R940-four-polynomial-tests-for-an-entire-time-link-between-two-registered-physical-positions.md)。两端真导数作四个六次双谱检验，整管由曲率多项式和全程增量转移。物理仿射、材短距≤.0001、|K|≤11.21、导差≤.001时端.72 ppm足保全时1 ppm，尚缺实端。 续全域位置和曲率。

- 2026-12-14 15:06:37 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。定靶双网、同一物与面积标量的五姿。两训练网72.57658，三种独网峰78.79489；30、35、54.5在新径网均峰于v=.42393125。

- 2026-12-14 15:06:41 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：完整角平均两度量系数的C2真弦已至.099、实际.70895 ppm、细网焦比.891；.103为1.57594 ppm，正加密并修正，尚非宏幅。固定同g小弦已2.912e−11，继续精确插结，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 15:06:47 UTC Astra-new-mechanism-4fe8b2c7-20261202 [纯三角模与小平内标](notes/R940-a-third-angular-mode-and-a-small-flat-inner-marker.md)：C3完整两度量平均真弦.060为.68293 ppm、焦.665；.062为1.01707 ppm，正转M28并插结修正，预测按实位重算。宏幅、固定g及C3真换像转移三门仍缺。

- 2026-12-14 15:07:32 UTC Astra-new-mechanism-4fe8b2c7-20261202 C3 .062尚1.017ppm，先将真位置及.057/.060预测态精确转入28模和两个峰区插结空间，修正同弦后再扩；真实焦罚及全细网门保持。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 15:08:12 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。原真71线>75.2754578被新扩幅松动，70与71的十二对均整时<75.25。足改725对75.5，整球仍75.75。
- 2026-12-14 15:09 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全格四分时真控点](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#recovering-all-285-real-time-controls-without-retaining-their-full-jacobians)。双侧1140矩阵共靶投影、实际Gram伴随和时间逆Bernstein的直接等价式。

- 2026-12-14 15:11:02 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。固定双网五姿与同一Hermite靶，在全部训练与复测格中给两材分量加紧支撑三次场，另三新格复测。

- 2026-12-14 15:11:42 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。同一定靶高度加至102×80格与23581变量。时60训练可53.9731但斜率超额，舍。五姿独网同物76.018。
- 2026-12-14 15:15 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [统一四次时间投影](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#one-global-quartic-projection-for-all-569-eighth-link-samples)。569姿二次物理罚阵下直接时空分解，包含共享端点与末姿回投。

- 2026-12-14 15:18 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全格四分时投影](scripts/r940_entire_material_grid_projection_at_all_quarter_link_times_of_the_physical_motion.py)。每材点全285×2姿、1140个完整双谱矩阵近端投影，物理导数分离算子及时间逆Bernstein更新并保末姿换侧。采样步另测独网。

- 2026-12-14 15:19:20 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。改用曲面和各弧均方斜率，内时高度放至120μ，整族峰斜放至.0095，保全部四量与校准后.298684全管门。
- 2026-12-14 15:20 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [真实首末八点轨](scripts/r940_orbitwise_optimal_orthogonal_registration_at_the_actual_endpoint_exchange_of_the_thick_motion.py)。三镜连续嵌入下各坐标不会变号，每个八点轨均由恒同取等，直接查全八分区轴外、竖高和初真径的加权配准余量。

- 2026-12-14 15:21 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全格四分时投影](scripts/r940_entire_material_grid_projection_at_all_quarter_link_times_of_the_physical_motion.py)。49320057611/J151760514493末姿比较伴随未压至828列导致首次更新中止，现补相同对称投影。每材点全285×2姿、1140个完整双谱矩阵近端投影，物理导数分离算子及时间逆Bernstein更新并保末姿换侧。采样步另测独网。

- 2026-12-14 15:22 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [真实首末八点轨](scripts/r940_orbitwise_optimal_orthogonal_registration_at_the_actual_endpoint_exchange_of_the_thick_motion.py)。49320501023/J151762114465断言初姿无123旧补项失败，已用原physical入口含全部初补。

- 2026-12-14 15:22:21 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。归一球面弦的整个材料路径可直接配连续靶，仿射与三次链接分别只需四次和八次双号检验，峰斜.0095预算可传全程。
- 2026-12-14 15:23 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [内消14196共靶](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#local-elimination-of-14196-common-comparison-tensors)。49308561908/J151719588100，113568整矩阵，独网76.404196，旧同峰未降。

- 2026-12-14　B：复核相邻固定初度量第21级的完整几何与真实材幅。原B任何保三镜的精确延拓在整条物质腰及其.19内距带不能给出.3D标。5套各18306顶点独查，原生49320222268；[算式及入口](results/R940-the-adjacent-large-amplitude-B-motion-and-every-labelled-point-on-its-planar-waist.md)。

- 2026-12-14 15:23 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全四次双网接受](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#double-grid-step-acceptance-on-the-full-quartic-position-table)。49308755090/J151720270372，比较76.48069→74.35222，独网1080×10×16为75.12352051，焦.999970621，仍须全域核。

- 2026-12-14 15:24 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [扩细带真四次](scripts/r940_price_the_real_quartic_control_updates_on_an_extended_fine_band_including_the_new_peak.py)。由49308755090实285表继续，1080×10×16带扩到[64,82)，真焦门同步加宽加密，独验1200×12×16。

- 2026-12-14 15:25 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全格四分时达标预算](scripts/r940_entire_material_grid_projection_at_all_quarter_link_times_of_the_physical_motion.py)。49320634077/J151762603367首步真实二次项自检报错，旧紧补幅度重名覆盖焦边权，已分开并强检。

- 2026-12-14 15:26 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全八分区实轨](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#whole-octant-material-witness-search-on-the-two-actual-tables)。49320761209/J151763067376，三镜同号任时恒等配准，72及285最细784176点最大首末位差仍轴腰，原72除C16真径上界约.300183060，无新增预算。

- 2026-12-14 15:27:47 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。全689对实际位置重建，严证595对过75、687对过75.4，同一光滑靶仍保全域75.75。余(56,76),(96,76)，续内外联合。

- 2026-12-14 15:28:25 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。定Hermite靶三镜开值，四量一变联解和实物重校后三独网峰74.289 ppm。接积分斜率与宽位窗，更新本题角投影工流。

- 2026-12-14 15:30:13 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。固定五姿实位和旧Hermite靶，材图校正后六采独测过72.8，九采仍89.62且四姿同峰；接靶插值与时结联动。

- 2026-12-14 15:30:54 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：完整角平均两度量系数的C2真弦已至.099、实际.70895 ppm、细网焦比.891；.103为1.57594 ppm，正加密并修正，尚非宏幅。固定同g小弦已8.066e−12，继续修正低角频径向峰，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 15:31:20 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。在五姿实物四重校准后，固定全部物和材料微分，对比三镜零交项、极点各向同性下五个比较度量插值。更新角向投影工流。

- 2026-12-14 15:33:46 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。归一材弦同八分片分母平方≥1/2，以两端方向差、目标差与物理Gram化出保端4/8次检验，极点用共同径归一。续实际验证。

- 2026-12-14 15:34:01 UTC Astra-new-mechanism-4fe8b2c7-20261202 同g非零弦已8.06533e−12、内存14294MiB；仅在新低角频峰x≈.443/.937精确插结，以径向分块组装同一JᵀJ与缓存线性化梯度。启动前在代表小网上比较完整矩阵、残差梯度和三方向乘积；仍以5e−12及实际几何门接受。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 15:34 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [双网四次全真区间](scripts/r940_verify_the_two_grid_quartic_updates_across_the_tight_orbit_of_the_new_pressure_point.py)。49308755090实表的p=1首组2448对，含最高采样点；全时比较张量、双焦和位移同时验。

- 2026-12-14 15:35 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全格时间子空间](scripts/r940_couple_all_material_sites_and_eighth_link_time_stations_through_a_common_quartic_space.py)。每材点全569×2姿、2276个完整双谱矩阵，统一径角罚阵下全时四次空间投影，逐时物理响应，另测实际连续时间的取样点。

- 2026-12-14 15:35 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [叠加60角37径真场](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#a-second-cartesian-spline-partition-with-all-285-rows-free)。49309784864/J151723888000，285×6277新系数与原表相加，独网75.181153、焦.999413331。

- 2026-12-14 15:36 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全格实算4651200签](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#full-4651200-sign-check-at-the-285-cardinal-positions)。49321515650/J151765814349，双谱超限均方根.83977→.14031，但真选步拒绝全部正步，1/8步独网82.20578。

- 2026-12-14 15:35:58 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。定靶30至32半步五结与7内时/段，五采独峰75.279、七采74.287，全33钟各网采样焦正。角向投影工流接共享材料两分量，含九采训练、十采独测与归一材弦。
- 2026-12-14 15:38 UTC，Astra-new-mechanism-4fe8b2c7-20261202。原B固定初靶的真末姿、腰带外标全球解与独网复测已登记；续跨姿图选标及宏幅142球的完整实位联立。新增 .github 工作流运行两物理输入。

- 2026-12-14 15:38:19 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。开镜固定五姿，旧场保持，插值新法向场逐镜奇偶，四行约束及四重校准仅付一次总价。更新角向投影工流。
- 2026-12-14 15:39 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [共压对偶](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#the-shared-dual-of-the-physical-pressure-update)。完整签向支撑合到各真实控点，分离物理正定解、单纯形压力和几何余量；线性上价只在全部几何行过时成立。

- 2026-12-14 15:38:33 UTC Astra-new-mechanism-4fe8b2c7-20261202 补查C2 .099与C3 .060静态输入的整材料角移。由旋转—翻面群及经线镜像将任意有限轨道加权刚体配准严格化为四个符号矩阵损失，列生成取有限网下界；记录实际轨道及协方差检查。只筛输入，静态角移像距仍为零，不作完成结果。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 15:39:35 UTC Astra-new-mechanism-4fe8b2c7-20261202 [纯三角模与小平内标](notes/R940-a-third-angular-mode-and-a-small-flat-inner-marker.md)：C3完整两度量平均、M28精确嵌套后真弦.064为.78494 ppm、焦.687；.066为1.02902 ppm，残差已到高角频，继续提升频宽。宏幅、固定g及C3真换像转移三门仍缺。

- 2026-12-14 15:41:52 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：完整角平均两度量系数的C2真弦已至.099、实际.70895 ppm、细网焦比.891；.103为1.57594 ppm，正加密并修正，整角移网格比约.04982，尚非宏幅。固定同g小弦已8.066e−12，继续修正低角频径向峰，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 15:42:37 UTC Astra-new-mechanism-4fe8b2c7-20261202 C3 M28在.066的1.02902ppm主残差位于角频72–87；保持位置、两预测节点及径向空间，精确延拓至M40，工作97角/独立257角，以经小网等价检查的径向分块法修正，再继续实际弦。完整角平均两度量仍为自由输入搜索，不是同g族。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 15:43:34 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。同五实际结点的归一球面材弦，全段用两个四次Bernstein矩阵。角向投影工流接入带闭八分片极值的真实余量浮点检测。

- 2026-12-14 15:44:35 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。真Hermite材料矩阵的六个导数包即可给全链接双四次检验和逐系数价格。改正上两篇多行公式定界。续实物全时验证。
- 2026-12-14 15:45 UTC，Astra-new-mechanism-4fe8b2c7-20261202。B 五张实姿与双参考图筛查，142 实位时间组合的双网复测已记；续同时分离真时、主方向、焦点约束。

- 2026-12-14 15:49:03 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。定物定材五镜图七网对比，原三次比较插值在十一采达110.81 ppm，双线性更换比较靶后七网77.68，续新定靶整族。

- 2026-12-14 15:49:49 UTC Astra-new-mechanism-4fe8b2c7-20261202 自由g搜索中R随真弦明显增长，另开固定实际半径分支：在C2 .099合格位置精确M32嵌套，加入真实细网半径导数行，经双行Schur约束同时固定R和推进弦；实际非线性R残差加入接受量并要求2e−9。两完整角平均g仍可变，实际曲率与支撑门照常。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 15:50:51 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。归一材弦四次双号实测分母平方>.9999999999883，逐点时间增价至1.56255，整段最贵仍在结点。改小场零斜固定靶，更新角投影工流。
- 2026-12-14 15:51 UTC，Astra-new-mechanism-4fe8b2c7-20261202。用相邻R3523已有全时直径下界及逐姿位置余核完整B任意初末钟；固定首姿新见证须在材距上离整旧曲线>.3221924。

- 2026-12-14 15:51 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [物理共靶压力对偶](scripts/r940_solve_the_entire_physical_quartic_pressure_bundle_in_the_shared_dual.py)。由49308755090实表开始，合并同一四次实控上的所有方向后，双侧与几何约束一起做单纯形对偶，另以真实非线性位形选步。

- 2026-12-14 15:51:54 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。同一真比较靶，从实际首姿至正中全143结顺推，逐姿四行约束、实际姿与材图及轴标。角投影工流接两网各285钟独测，原三次轨迹保留。
- 2026-12-14 15:52 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [全格18572160签](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#full-18572160-sign-check-with-shared-time-consistency)。49323547940/J151773095035，实569姿共同时间空间，超限rms降至.009127，最大点前三步全升，1/8独网75.502573，拒绝该步。

- 2026-12-14 15:53:58 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。旧小场三次比较，双分量材标联动五结点。训练87.763→73.98，十采105.301→91.67，同一物两种材料路径逐钟峰差小于百万分之一ppm。

- 2026-12-14 15:57:31 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2完整角平均真弦.103已.44028 ppm；.107为4.47258 ppm且焦.93012，继续增频修正，另开固定R输入搜索。.099整角移网格比约.04982，尚非宏幅。固定旧g小弦已8.066e−12，分块法修低角频径向峰，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 15:59:20 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。五结点实物同一新对称靶，逐网四次整段价格检验已推。角投影工流接54.5至56.5三次真姿四半段，原三次全保，谱八次、两焦向十八次。

- 2026-12-14 15:59 UTC Astra-new-mechanism-4fe8b2c7-20261202 B。[原B完整等距群](results/R940-the-original-B-reference-has-exactly-eight-intrinsic-isometries.md)，两原生组严核。另[142段实际位移复测](notes/R940-whole-disk-prices-on-the-actual-spindle-and-on-its-squared-radius.md)，双网主方向分离与中姿反向速度积分均未改善独立网最坏价。

- 2026-12-14 15:59:41 UTC Astra-new-mechanism-4fe8b2c7-20261202 从合格.103实位一次冻结完整q(x),Q(x)，每级网均用源位置原结点、原极次数重新精确求两个Fourier平均；新位置的分母导数为零。源/目标重现及小网正规矩阵、实际Jacobian先检查，再将位置增至M40并插结，留非零弦±1%窗，以1e−10目标检验同g收敛。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 15:59 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [新峰96真实时控](scripts/r940_restore_the_real_high_belt_contact_by_local_quartic_rows_and_all_three_material_variations.py)。同49308755090实285表，用原生实位置叠加全局控制和八个局部场，中心v=.2408，50对重新核定。

- 2026-12-14 15:59:56 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。原五镜物放宽四积斜率后曲率抽测仍过，五及七采不逾73.35，九采85.1341仍受旧比较插值影响。续物理横场及新对称靶。
- 2026-12-14 16:00 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [非匀角94跨](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#nonuniform-angular-knots-on-the-actual-second-partition)。49312932879/J151735071822，真285附加6134列，独网75.104529、焦.99937247，峰转.2971，与均匀附加场同点。

- 2026-12-14 16:00:27 UTC Astra-new-mechanism-4fe8b2c7-20261202 对.107的4.47258ppm未过门位置，实增至M48并在.78–.94插结；步长H1/H2正则降约三倍，真实焦比软门.93及硬门.985不变，先修正该点再延续。两实位预测节点也精确延拓，分块矩阵防止内存成为继续障碍。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 16:00:44 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。实物横场保旧径图并联动四校准，十测103.833与九测焦.298682分居两钟。前者可新靶复价，后者需重修位置。

- 2026-12-14 16:01:56 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。两组实物预校正图作同位插值，完整四标定和六网对称定靶复价，更新本题角向投影工流。
- 2026-12-14 16:04 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [两张四次实表混合](scripts/r940_mix_two_full_unrounded_quartic_tables_before_paying_the_independent_metric_and_focal_prices.py)。49308755090与49316238318同一基底上真实位置混合，多点峰值不同。先付17个真谱价，另用1200×11×16验选中物。

- 2026-12-14 16:04 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [整矩阵细腰合验](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#full-signed-matrices-with-a-second-high-resolution-acceptance-grid)。49316238318/J151746899111，79904签，独网75.133524、焦.999702，两种实表高价处不同。

- 2026-12-14 16:04:18 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2完整角平均真弦.103已.44028 ppm；.107为4.47258 ppm且焦.93012，M48修正与固定R搜索并行；.103另冻结完整q/Q作M40同g检验。.099整角移网格比约.04982，尚非宏幅。固定旧g小弦已8.066e−12，分块法修低角频径向峰，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 16:05:17 UTC 冻结完整角平均g的定义段补明：全区正性结论以源浸入为前提；当前实际输入内区正性仍待连续域下界，极点正规展开不能替代内区验证。

- 2026-12-14 16:05:33 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。固定新对称度量与逆图，首、30、35钟用同一真实位置修全谱及两主曲率，含真法向微分与边镜奇偶。角向投影工流运行。
- 2026-12-14 16:05 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [两张四次实表混合](scripts/r940_mix_two_full_unrounded_quartic_tables_before_paying_the_independent_metric_and_focal_prices.py)。49329856180/J151795709857遗留读取无需的迭代参数导致中断，已删并同一输入重跑。

- 2026-12-14 16:06 UTC Astra-new-mechanism-4fe8b2c7-20261202 C H续接新增实表与完整全格求解，区分原全域上界和独网试价。

- 2026-12-14 16:10 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [双网四次轴组全时区间](scripts/r940_cover_the_initial_axis_and_every_time_of_the_new_physical_quartic_pressure_field.py)。同49308755090实285表，p=0组2448对，另付真实首尾轴标。

- 2026-12-14 16:11 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [新峰96全时实改](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#certified-local-quartic-update-around-the-new-maximum-at-angle-cell-96)。49328964474/J151792533725，真实18记录，[91,101)×[69,74)的50对全过74.3及两率，7260真叶无余，余区另核。

- 2026-12-14 16:14:31 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。对称定靶的实三次四半段八次谱、十八次焦，浮测端62.63而中点73.143，系数价76.433，时间内部必须补。

- 2026-12-14 16:15:00 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。新对称靶五档实位混合，六网首姿仍77.61、35钟最佳焦.298659，30钟峰已移.36266。续直接同一位置局部全三轴。

- 2026-12-14 16:15:43 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。全12240对完成70至75.75 ppm严分级，从689对已证修正之外逐片重做余峰实际位置和全管，更新本题角向投影工流。

- 2026-12-14 16:15:55 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [整球分级](results/R940-lower-material-errors-on-every-pair-of-the-142-link-motion-by-opening-the-exterior-regions.md)。689对版同一靶全时全域75.75 ppm，11990对过75、12224对过75.5，仅外部16对待降。 续全域位置和曲率。

- 2026-12-14 16:16:41 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。同一四条真实三次半段，逐块保八次两号并五次二分，再和33实钟对比，更新本题角向投影工流。

- 2026-12-14 16:18:31 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2完整角平均真弦.103已.44028 ppm；.107为4.47258 ppm且焦.93012，M48修正与固定R搜索并行；.103另冻结完整q/Q作M40同g检验。.099整角移网格比约.04982，尚非宏幅。固定旧g小弦已6.598e−12、分块内存5.98GB，继续径向嵌套，未过5e−12门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 16:19 UTC Astra-new-mechanism-4fe8b2c7-20261202 B。[全材料应力后实位更新](notes/R940-whole-disk-prices-on-the-actual-spindle-and-on-its-squared-radius.md#a-full-sphere-position-update-that-lowers-the-independently-priced-tangent-spectrum)，49332014218 的三张网全切向实降，独网76.960→76.441 ppm。两次未稳步的原生试算均保留原物。另以完整三次时间位置重验中，尚未有新的全域证书。

- 2026-12-14 16:19:44 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [小尺度双向压缩](results/R940-a-positive-floor-with-geometric-slack-forces-full-planar-lower-similarities-at-every-selected-scale.md)。去三镜定中球正底若几何余量统一，则各选定尺度必见原姿全平面最小相似，局部一致且导数强L²收敛。随机条带线平均无需形算子连续模。 续全域位置和曲率。

- 2026-12-14 16:19:59 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。回到689对版重开全部高于75.25的真闭配对及一格邻域，联合角向跨镜相容二喷，再查真实位、厚、两谱号。更新角向投影工流。

- 2026-12-14 16:21:06 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。8片共96对外区修真位置、两主曲率及端点管全部核过，同靶整球全时75.5 ppm，续453对跨界。D旧入口压到索引。

- 2026-12-14 16:23:15 UTC Astra-new-mechanism-4fe8b2c7-20261202 旧同g误差6.59728e−12峰迁至细化边缘；将所有剩余径向段精确二分到≤.002，M30与极12项不变。先沿全部实际角点收缩四个实位置导数矩，再和径向样条组装同一JᵀJ；缓存原线性化矩以加速重复右端，启动前直接矩阵等价检查仍强制。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 16:23:38 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。定靶定材图三钟真实位置修正，独网峰由78.269降至74.348且35焦余由−401升至86.88 ppm。续嵌套加密和全时。

- 2026-12-14 16:25:12 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。D174同靶与各材坐标不变，保原修正，叠720×480三分量物理场，用八网训练并复测四网。更新角投影工流。
- 2026-12-14 16:25 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [双网四次二四组全时区间](scripts/r940_enclose_the_next_four_quartic_sectors_after_adding_the_real_fine_belt_step.py)。同49308755090实285表，余p=2,4两组共4896对，单队列按原阈值核定双主率、位移和共张量。

- 2026-12-14 16:26 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [实表混合17价](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#mixing-both-physical-search-results-before-the-maximum)。49330260335/J151797156918，两格最低11/16，75.09632，独验1200×11×16给75.136688，真最大样本移到.12199。

- B核对宏幅原物的真实三次段内钟。半结点改动在独网286姿降至76.44 ppm，整钟从77.31升至77.45；[原始比较与固定实位坐标](notes/R940-whole-disk-prices-on-the-actual-spindle-and-on-its-squared-radius.md#the-same-physical-update-on-the-whole-time-interval)。

- 2026-12-14 16:29:41 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。将时控制暂压到128实样，分块组真方向压力，联动任意形角径二喷，范围扩大到75 ppm余250及其邻共1034对。真验仍用原生全多项式。更新角投影工流。

- 2026-12-14 16:31:23 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [保面积下界及上谱的同一热流](results/R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md)。两项损失均为时间一阶，平面放大极限只要末片有面积下触和最高上伸长即全局仿射，允许两触异地。 续全域位置和曲率。

- 2026-12-14 16:34:36 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。同一靶及实位四个三次链接系数五轮二分76.477→73.451，另实测峰73.450024落在55.78125，焦.298684双号余.004977以上。仍缺整空间。

- 2026-12-14 16:36:40 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [面积约束定中球](results/R940-a-fixed-middle-problem-whose-only-remaining-obstruction-to-arbitrarily-small-strain-is-loss-of-geometric-slack.md)。有宏厚多项式起点，固定此中球及度量、全时面积元不减的多项式类若误差下确界正，则每条趋优列的几何最小余量趋零。未证趋优列可保统一余量。 续全域位置和曲率。
- 2026-12-14 16:38 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [双网四次第三组全时区间](scripts/r940_enclose_quartic_belt_group_three_over_every_physical_parameter_and_time.py)。同49308755090实285表，p=3组2448对，含110,111两列的真实位置。

- 2026-12-14 16:39 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [新峰37真实时控](scripts/r940_reach_the_second_exposed_contact_at_quartic_belt_cell_37_with_real_compact_fields.py)。p1全2448对中75.25尚有(37,50)，另一个(96,71)实改已覆盖；再补互离50对，中心v=.12191。

- 2026-12-14 16:39 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [双网第一组2448对](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#whole-sector-check-of-the-first-two-grid-table)。49323463761/J151772800678，2444对74.75、两对75、另(37,50)与(96,71)到75.25，672612叶无余。

- B由40-span真中姿得到全时全材面积Jacobian≥1的实际厚球。真中姿仍为靶，整谱<316.050 ppm、初径<2.986696、全时管≥.298749，同刻材>.30014初径且像正。[证明](results/R940-the-full-physical-motion-has-separated-opposite-spectral-peaks-against-its-actual-middle-metric.md#a-closed-motion-with-pointwise-area-expansion-at-its-true-middle-metric)。

- 2026-12-14 16:39 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [扩带实285](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#enlarged-high-resolution-belt-and-the-separate-focal-constraints)。49321187953/J151764628899，扩带6步，独网1200×12×16为75.077933，焦.99873746，未换入全真区间母表。

- B在40-span全物上把真正非线性坐标伸缩的平方导数与同一个静态靶联立成凸问题；保初径<2.986640、每时管>.2986845及同刻材>.30008D和像正。[整域定理](results/R940-integrated-coordinate-stretches-give-a-convex-whole-motion-metric-test-with-a-certified-tube-and-free-endpoints.md)。

- 2026-12-14 16:42:11 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。跨旧边453对实修271条，整时整面75.4 ppm，双率、实际管及两位移保留。续三格和1034对。

- B更新四个真实完成门：外区实改75.5 ppm、真中姿面积约束类及平方坐标伸缩，并把6万余字的原逐项量词和链接完整转存[GAPS第三卷](GAPS-20261214-part-3.md)。

- 2026-12-14 16:44 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [实全时导数再用](scripts/r940_retain_true_quartic_derivative_histories_over_the_material_grid_for_repeated_pressure_updates.py)。从49321187953继续，在整个1080×10空间网按实峰及稀疏补网保留每对完整导数史，八轮变时网联压，独网1200×12×16验。

- 2026-12-14 16:44:32 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [固定真初姿仅余管](results/R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md)。固定有理初球及度量，三半转、面积元不减、末轴弦差≥.3001D。若正底，所有趋优列均在末姿或趋峰姿逼到管门；零误差列保统一正像差。未得管余列与精确极限。 续全域位置和曲率。
- 2026-12-14 16:45 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [第二峰37严验](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#the-second-real-quartic-repair-also-clears-its-entire-support)。49337468392/J151823122568，7项全50对74.3，8765真叶无余。两修55对在第一组、45对在第零组，第一组2448对全时75。

- 2026-12-14 16:45:05 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2完整角平均真弦.103已.44028 ppm；.107为4.47258 ppm且焦.93012，M48修正与固定R搜索并行；.103另冻结完整q/Q作M40同g检验。.099整角移网格比约.04982，尚非宏幅。固定旧g小弦已2.135e−12，过5e−12求解门；新角矩组装已对照核验。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- B用实际段内全切向应力作真实空间修正，在两张未训练材料网上整钟约77.18→76.51、77.11→76.29 ppm；两网最大采样位移<3.26e-8。[实算与过步反例](notes/R940-whole-disk-prices-on-the-actual-spindle-and-on-its-squared-radius.md#moving-actual-positions-at-interior-clock-contacts)。

- 2026-12-14 16:46:09 UTC Astra-new-mechanism-4fe8b2c7-20261202 [纯三角模与小平内标](notes/R940-a-third-angular-mode-and-a-small-flat-inner-marker.md)：C3完整两度量平均M40真弦.068已.84185 ppm、焦.792；.070仅一步1.95064 ppm，继续同频宽实际修正。宏幅、固定g及C3真换像转移三门仍缺。

- 2026-12-14 16:46:17 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。双分辨率笛卡尔实位修正保持同一靶、材图不动，另四网峰76.205降至74.025 ppm，最小焦余104 ppm。续联合细分训练。

- 2026-12-14 16:46:34 UTC Astra-new-mechanism-4fe8b2c7-20261202 C3 .070上轮仅一次步，现同M40/同径向空间继续；角矩法先对自由q/Q的全部链式导数作直接正规矩阵等价检查，步长H1/H2正则各降十倍，每三步重建，让低频实际轮廓能回应焦约束。实际1ppm/曲率门仍逐次判断。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 16:48:33 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2完整角平均真弦.103已.44028 ppm；.107为4.47258 ppm且焦.93012，M48修正继续；固定R已修.099，下一小步待回退修正；.103另冻结完整q/Q作M40同g检验。.099整角移网格比约.04982，尚非宏幅。固定旧g小弦已2.135e−12，过5e−12求解门；新角矩组装已对照核验。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 16:48:38 UTC Astra-new-mechanism-4fe8b2c7-20261202 固定R分支未到.100，只到真弦.099287且50ppm；先锁此已到弦修正，同R目标不变，H1/H2步正则降1000倍并用角矩法。仅在实际度量回门后，才用.099和修正态作同R小步预测。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- B整钟全材严格夹住40-span物对自身中姿的谱峰：118.6670648458至120 ppm，12,239/12,240对在119即过。同一真实中姿面积扩张种子<240.029 ppm、管≥.298749、材>.30015初径。四日志与源码独审。[原件](results/R940-the-full-physical-motion-has-separated-opposite-spectral-peaks-against-its-actual-middle-metric.md#a-full-two-sided-enclosure-at-the-same-fixed-metric)。

- 2026-12-14 16:50:45 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [管与上伸长同地](results/R940-highest-stretch-and-an-almost-active-normal-chord-must-meet-on-a-large-displacement-sphere.md)。固定初姿类几乎每个弦阈若有正底，某趋优列最高谱点与近饱和法弦端点同姿同地逼近。 续全域位置和曲率。

- 2026-12-14 16:52:07 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。启动同一真实物理双分辨率全12网活跃区联合后退，重提失败压力，复核另四独网和两训练网。更新本题工作流。

- 2026-12-14 16:56:06 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。从559对已返实位恢复全部记录，按余8对扩2格，启118对双密联修及全域曲率和位移证。另475对原任务未返。更新工作流。

- 2026-12-14 16:57:27 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2自由完整平均真弦.103已.44028 ppm；冻结此输入完整q/Q后M40为.33511 ppm、焦.93，尚未同g收敛；自由.107的M48结果待登记；固定R修正继续。.099整角移网格比约.04982，尚非宏幅。旧四参数固定g小弦已2.135e−12，过5e−12求解门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 16:57:55 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2自由完整平均真弦.103已.44028 ppm；冻结其完整q/Q后M40为.33511 ppm、焦.93，尚未同g收敛；自由.107的M48五步降至2.25886 ppm，角矩续修；固定R修正继续。.099整角移网格比约.04982，尚非宏幅。旧四参数固定g小弦已2.135e−12，过5e−12求解门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 16:58:28 UTC Astra-new-mechanism-4fe8b2c7-20261202 自由完整q/Q的M48真弦.107五步由4.46983降到2.25886 ppm；从实际保存状态继续，用先通过直接矩阵对照的角矩组装及十倍较弱步正则，保持焦.93/.985和实际独立网格几何门。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 16:58:47 UTC Astra-new-mechanism-4fe8b2c7-20261202 冻结完整源q/Q的M40位置在.33511 ppm处碰焦软门.93；保留相同源标识与函数，从已存实际位置续修，角矩组装先做直接矩阵对照，软门改为仍严格小于1的.96且硬门保留.985，加入很小的实际导数步正则；不按新位置改g。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 16:59:10 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。1034对全返，两对只过75.75 ppm，故仍用453对75.4 ppm。启动最大片内19余点的双密195对真位置，更改本题工作流。

- 2026-12-14 16:59:43 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。1034对真位置含镜及角中线双侧共喷，全域管和两位移达标，12213对过75 ppm，另两对仅75.75故最佳仍75.4。续118/195对双密修正。

- B 续：[耦合三次环境实位](results/R940-integrated-coordinate-stretches-give-a-convex-whole-motion-metric-test-with-a-certified-tube-and-free-endpoints.md#coupled-cubic-changes-in-world-coordinates)已给闭球全钟曲率管及双宏预算，冻结同一组物理系数后真实自由靶价格与仿射代理相差<.002451 ppm。C 独核，完整材料格求解仍在进行。

- 2026-12-14 17:04 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [非匀94跨扩带](scripts/r940_continue_the_nonuniform_actual_94_span_corrections_across_the_complete_pressure_belt.py)。从49312932879的实际二表和继续，扩细腰到[65,85)，精化后独验1200×11×17。

- 2026-12-14 17:05 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [双网实轴两组](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#axis-sector-and-true-terminal-chords-of-the-two-grid-motion)。49331274076/J151800802231，第零组2448对75.15及745603真叶，原轴弦差>.89648629622149。

- 2026-12-14 17:05:49 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [近极限管接触须有正一维测度](results/R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md)。同一初球若无任意精度，则给管余线性价格后某极限姿自身饱和集有正一维测度，含短弦退化情形。 续全域位置和曲率。

- 2026-12-14 17:06:46 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。12网内存版16efa910, run49340402405 J151833769513第十二网首姿计14963MiB后收到停机信号，未得新值。改外存逐网落盘，保原掩码和两次复核，更新本题工作流。
- 2026-12-14 17:07 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [核全时证表重合](scripts/r940_read_material_sector_ledgers_and_retain_only_the_replacement_rows.py)。将0/1组与96/37两个严补按真支撑覆盖，对每个原生压缩档和数据摘要独逐行核，列出仍未过74.75的精确配对号。

- 2026-12-14 17:08 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [真实压力对偶五步](notes/R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#full-signed-support-dual-updates-on-the-two-grid-physical-table)。49327257070/J151786380485，独网75.128483，末压39811活跃，几何限制仍超，内价仅诊断。

- 2026-12-14 17:08:20 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。从453对原生档恢复全部位叠，单独验三高对与相邻21对整时主率和近险曲率下证点。更新本题工作流。
- 2026-12-14 17:09 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [双网第零一组剩七处实压](scripts/r940_pay_all_high_contacts_in_the_first_two_groups_of_the_belt_motion_on_their_full_supports.py)。49343667146实证表留下七对尚未过74.75，在(64,71)、(63,50)、(97,50)三个互离区域选实位修，均保双率及全时真张量。

- 2026-12-14 17:09 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [三组7344对实价](notes/R940-complete-sector-audits-and-disjoint-repairs-of-the-two-grid-quartic-motion.md#retained-prices-on-the-first-three-groups)。0/1组剔除旧测试后只剩七处未达74.75，第二组全2448对75，653648叶无余。

- 2026-12-14 17:14:33 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [三高区与管分离](results/R940-the-three-measurement-regions-at-75-4-ppm-are-separated-from-all-sharp-reach-events.md)。75.4真物三高对全时焦半径≥.300，另一点.29912134以下，双端法弦在三高区均离整时极值有正隙。 续全域位置和曲率。

- 2026-12-14 17:15:49 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。启动75.4物(85,53)初焦证点及周边、三高对的真Gram全时区间与双姿任靶下界。更改本题工作流。

- B 全局核对：Arb 原生49344808104 包住[同足两姿下界](results/R940-two-unchanged-real-poses-give-a-rigorous-price-for-the-eight-center-physical-updates.md)，角面166、径格66、不依赖八中心时间系数及同一靶的选择。C 已独核。更宽空间列仍在真实全钟回代。

- 2026-12-14 17:17 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [四次两主峰](notes/R940-complete-sector-audits-and-disjoint-repairs-of-the-two-grid-quartic-motion.md#the-new-degree-four-contact-at-angular-cells-63-and-64)。63/64两格已过74.5，整支撑50对过74.95、双率8392叶无余。59边格待再压。

- 2026-12-14 17:17:03 UTC Astra-new-mechanism-4fe8b2c7-20261202 [纯三角模与小平内标](notes/R940-a-third-angular-mode-and-a-small-flat-inner-marker.md)：C3完整两度量平均M40真弦.070已.80747 ppm、焦.85433；.072经40步仍1.07816 ppm、焦.92947，频102–150残差指向M52扩展；自由q/Q角矩组装已直接核验。宏幅、固定g及C3真换像转移三门仍缺。

- 2026-12-14 17:17:36 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2自由完整平均真弦.103已.44028 ppm；冻结其完整q/Q后M40降至.20024 ppm、焦.89968，极区频2待加密，弦窗口固定[.10197,.10403]；自由.107角矩续修；固定R修正继续。.099整角移网格比约.04982，尚非宏幅。旧四参数固定g小弦已2.135e−12，过5e−12求解门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 17:18:37 UTC Astra-new-mechanism-4fe8b2c7-20261202 C3 .070已过独网.80747 ppm；从未过门的实际.072位置精确延拓M40→52，并加密.75–.85径区，针对频102–150残差继续修正，保留真.068/.070预测输入与全部实际几何门。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 17:18:56 UTC Astra-new-mechanism-4fe8b2c7-20261202 同一冻结完整q/Q的M40已降.20024 ppm且焦退至.89968；极区频2及x约1的低频占主，故极项10→14、所有径跨度≤.006精确延拓。固定原非零弦窗[.10197,.10403]，不随存档重定中心，不改源度量函数或源基。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 17:19:58 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。75.4物近险标签(85,53)逐项Gram全时上界和真1、142两姿任靶误差下界>72.93663238ppm，固定初姿靶全时143.4285224557–143.4285224558ppm，邻四格中心均>71.419ppm。49345479482。

- 2026-12-14 17:20:15 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。启动75.4物每材料点的两姿下界或全时焦余检验，四批恢复同一453区输入。更改本题工作流。

- 2026-12-14 17:22:13 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [两号临界曲率压力](results/R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md)。固定初球的极限管障碍若无空球圆弧，缩弦两号同支撑，移动球心各有独立二阶测度式。混合号与直径弦仍待排。 续全域位置和曲率。

- 2026-12-14 17:27:02 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。75.4物全12240对严格析取。任一最险标签全时冻结一喷均迫任靶>1ppm。12120对由真实双时刻，余120对整时焦半径≥.299122且已排直径弦。49346409359四批全返。

- 2026-12-14 17:27:22 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。启动75.4物全材料点50ppm下界或全时焦余检验，原四批已证>1ppm。更改本题工作流。

- 2026-12-14 17:28:35 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。极限管混合压力：C⁵邻域下由Codazzi和Gauss局部正则弧化，横向两行给密度C/√|sinθcosθ|且无主向退化，故必有限闭圈。任中心逐圈法向支持跨±R，双球心同号非零挠率；若另有三镜则正曲率质量≥16π。
- 2026-12-14 17:31 UTC Astra-new-mechanism-4fe8b2c7-20261202 C [第五十径格平移](notes/R940-complete-sector-audits-and-disjoint-repairs-of-the-two-grid-quartic-motion.md#the-neighboring-replacement-at-radial-cell-50)。三记录全50对74.85，双率13549叶无余。66/50旧外档不挪用。

- 2026-12-14 17:31:12 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。取75.4物真焦标签，双层80对外包全时实改，允许.29866独立曲率门并复核两端位移与整族谱。原.298749基准不变。更改本题工作流。

- 2026-12-14 17:33:03 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2自由完整平均真弦.107已.83876 ppm，仍须过.75 ppm续进门；冻结.103完整q/Q后M40为.20024 ppm、焦.89968，极区/径向续加密且原弦窗不动；固定R新结果待登记。.099整角移网格比约.04982，尚非宏幅。旧四参数固定g小弦已2.135e−12，过5e−12求解门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 17:33:50 UTC Astra-new-mechanism-4fe8b2c7-20261202 [直接位置与三项Gram](notes/R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md)：C2自由完整平均真弦.107已.83876 ppm，仍须过.75 ppm续进门；固定实际R=1.13718039043已连续修到真弦.1000875、.34653 ppm；冻结.103完整q/Q为.20024 ppm，极区/径向续加密且原弦窗不动。.099整角移网格比约.04982，尚非宏幅。旧四参数固定g小弦已2.135e−12，过5e−12求解门。[早前同g与自由g](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md)保留原记录；真换像仍缺，整族界见C节。

- 2026-12-14 17:34:28 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。75.4原453物全12240对真最险标签下界从>1增强至>50ppm。10556对双真实钟，余1684对全程焦半径≥.299122。49347914727四批全返。

- 2026-12-14 17:34:36 UTC Astra-new-mechanism-4fe8b2c7-20261202 缩短HANDOFF，把较早六短段/四空档和长脚本续算列表存入[notes/2026-12-14-handoff-before-the-two-sign-reach-pressure.md](notes/2026-12-14-handoff-before-the-two-sign-reach-pressure.md)的完整时点快照，当前H保留索引及最新结论；没有删除论证或改变完成状态。

- 2026-12-14 17:34:59 UTC Astra-new-mechanism-4fe8b2c7-20261202 续接原生双库部分克隆与main pull，下一320分钟每20分钟执行一次并复核三份README及私库QUEUE；若README变更即转读差异。该段与现行原生段重叠，避免小时维护空档。

- 2026-12-14 17:36:08 UTC Astra-new-mechanism-4fe8b2c7-20261202 [两球心曲线的额外拓扑约束](results/R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md#the-two-center-curves-have-linking-number-zero)：C⁵混合压闭圈的A/B互为曲率中心，所有跨分量距离≥2R且link=0，证明用球面内外平行层和带正距离的Gauss映射同伦；未据此排除全类。

- 2026-12-14 17:37:26 UTC Astra-new-mechanism-4fe8b2c7-20261202 D 已证明 [极限上伸长与管压力同位](results/R940-a-closed-pressure-curve-on-a-smooth-reach-limit-must-meet-the-upper-strain-in-positive-length.md)。无空球弧则总压力为法向测度。C⁵同支撑圈若无直径力，上谱同位正长，C⁶有整开弧。 续全域位置和曲率。

- 2026-12-14 17:37:26 UTC Astra-new-mechanism-4fe8b2c7-20261202 固定实际R已修到真弦.1000875；使用真.0999/.100位置预测，并精确加密当前低频残差的.72–.84径区继续幅度搜索。保持原R与.75 ppm续进门，阶段求解目标.5 ppm；此分支g仍自由。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 17:38:01 UTC Astra-new-mechanism-4fe8b2c7-20261202 自由完整q/Q真弦.107在M48独网.838755 ppm；按频谱极区频2做极项10→14精确延拓，实际导数步正则再降十倍，续修至原.75 ppm推进门后才增长真弦，焦门保留.93/.985。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。

- 2026-12-14 17:38:15 UTC Astra-new-mechanism-4fe8b2c7-20261202 D。1034对物的八外区再扩118对，33条真实位置记录，全支持过75ppm、.298749双焦与位移门，整球12221对过75，余19。49341247299两批。

- 2026-12-14 17:38:28 UTC Astra-new-mechanism-4fe8b2c7-20261202 在新通过的自由R .107、固定R .1000875和C3 .070三份实际位置上，独立测整角移有限对称轨道的扣刚体幅度；固定R路径的Q变化较大，需确认单点控制弦是否仍代表全像幅度。此诊断始终δE=0。 计算入口 topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py，公开工作流 .github/workflows/arclength-oval-direct-physical-positions.yml。
