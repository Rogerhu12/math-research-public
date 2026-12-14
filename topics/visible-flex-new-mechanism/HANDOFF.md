# HANDOFF：大振幅新机制

**进行中：完整固定g闭族仍欠。** 已被周期能量排除的固定环面不续同类重标，需改变物理像族或绕开该下界的适用假设。

最近已读公开根与本题 README 的提交：0fb0e157e532e23cddc3b730652989758d38e0d1。

验收：同一连通闭M，全t C²嵌入且空间C²连续；一个固定g全M×t相对Gram误≤1e−6，冻结全部参数/g/时段后精化至solver/机器；全t reach≥.1D0，同t δmat≥.3D0且δE>0；真mesh各<5MB且可复现。初g/形/genus自由，只初D0量规。有限失败≠全类no-go；恒像δE0；C⁰谱近不推K近；C¹,¹精确极限≠C²解。

## A root　完整静母、固定g与实际闭族

[固定g精化与宏幅续解](notes/R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md) 第9同一g静态实际误差.6964→.06538→.007534→.002717→.0008862→.0002860→.0001620 ppm，幅.0299847、四标.05994；续径向余峰。宏幅、换像与全时仍缺；56/72/96频及紧支角样条四路宏幅在跑。整族严证85 ppm见D节。

[纯三角模与小平内标](notes/R940-a-third-angular-mode-and-a-small-flat-inner-marker.md)：新C3闭球幅.015实际.27053 ppm、真对跖弦.03328；幅.022升20.15 ppm，续角径精化及小步。η端价不补外喷匹配；三模平端逆、宏幅与换像均缺。

[三GC缺陷到实际度量与曲率](results/R940-three-gauss-codazzi-defects-control-the-actual-polar-metric-and-curvature.md)：正则极点带权双积分无指数损失，含全部Codazzi、Gauss及实际腰修正；须包全域残差和角一导，尚无候选严界。

正非平腰的任幅真换像尚缺适用的空间逆；[已证小幅正腰转移](results/R940-exact-change-of-image-for-an-alternating-geodesic-in-positive-curvature.md)只小e，[任幅正腰版](results/R940-from-a-static-sphere-with-an-elliptic-waist-to-changing-images.md)仍假定平腰。现核正领带换侧返回，不能套平腰结论。

[更早根路线与静态参考](notes/2026-12-14-earlier-root-handoff-before-the-three-defect-transfer.md)保留十四阶匹配、全材均面积、五姿、有限弧和小幅转移等已登记入口。

## B global　固定度量与闭补

B [整帽与全局缺口](GAPS.md)。全纬实盘>44.8%，余一盘须同g。

## C　五姿接续

[真短段与前史](notes/R940-shared-physical-changes-and-a-continuous-interval-at-the-sixteen-level-ninth-position.md)。全五姿及9、27各扩±.00003，分离网全时.99736 ppm、焦.99989。[三镜去标一阶系数等于峰法速](results/R940-registration-cannot-reduce-the-first-order-image-change-on-a-three-mirror-interval.md)。[原十七姿](notes/R940-paired-and-crossing-material-directions-on-the-seventeen-physical-positions.md)九端41.30 ppm、焦.99903，十六段空间采样时间控制≤298 ppm、焦≤1.000216，余第7段控制超焦。[十六整段实改全嵌入](results/R940-the-five-compact-correction-files-retain-full-embedding-both-displacements-and-cylindrical-support.md)。五档焦修正后全域柱量改<.001501，圆柱支撑比>.396、末段材>.30012D兼像正。尚缺全域焦和共同度量。

## D cap　整闭球实位移

[逐点消法移和必要切向导](results/R940-four-normal-orthogonal-stresses-and-the-required-tangential-change-on-the-forty-span-motion.md)。四十区间物一阶任意法移及自由共靶仍>75.24438 ppm。真法图幅≤.001、梯度≤.008仍>41.4624 ppm。一般导改≤.003欲达1 ppm，须有切向导离法移族>32.6181 ppm。 续切向实改。

[各姿任意仿射改形及同一度量的联合应力](results/R940-simultaneous-ambient-affine-fits-and-common-metric-stresses-on-the-closed-motion.md)。三镜m姿最优误差由≤3m项混合决定。四十区间实物九姿任意仿射后仍>74.93 ppm，1 ppm须另改导数>36.965 ppm。 三轴保管候选六分网76.771 ppm，续[实三次空间改形](scripts/r940_equivariant_world_cubic_deformations_of_the_forty_span_positions_and_the_independent_focal_retest.py)与[整管半径及尺寸](scripts/r940_global_curvature_and_size_for_all_equivariant_ambient_cubics_on_the_forty_span_motion.py)。

[四十区间真端标及四价](results/R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md)。半弦增量>.896484760639，任意共靶误>77.64180913 ppm。同点连续时间任两价<77.60，四价严格更强。 待全域焦与谱证。[末格精化](scripts/r940_refine_the_single_unsettled_angular_pair_of_the_forty_span_position_motion.py)。续[半步邻姿联优](scripts/r940_blend_actual_non_affine_position_changes_in_adjacent_half_steps_at_angular_and_temporal_contacts.py)及[逐点消全法移](scripts/r940_eliminate_independent_normal_displacements_before_the_common_tensor_fit_at_all_143_nodes.py)。四接触采样75.244，续[Arb价](scripts/r940_certify_the_eliminated_normal_pressure_and_the_missing_tangential_strain_of_the_40_span_motion.py)。

[联优物全时低于85 ppm](results/R940-a-free-common-tensor-on-the-entire-79-target-motion-and-two-enclosed-physical-prices.md)。同一光滑靶保全族，任靶>84.24559582，管≥.2986651，材>.30008D且像正。 [四十区间新样本77.386](scripts/r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds.py)待全域证。[真端标与方向价](scripts/r940_exact_endpoint_half_chords_and_a_two_pose_test_of_the_40_span_correction.py)独验。

[联优物全时几何与两姿真弦](results/R940-one-material-tensor-for-the-72-control-sphere-motion-with-a-sharp-two-pose-test.md)。目标84的72顶点实物全时管≥.2986651、材>.30008D且像正，在t=3.5与140的同向价迫任意共同靶误差>85.55060026 ppm。 续全域上证。

[原中靶92.05 ppm](results/R940-the-1565-term-physical-motion-with-the-same-true-middle-and-a-perturbative-curvature-test.md) 全族实证。 [静态拼接、各向全管与早期入口](open.md)保留。[有限时间控制的唯一共同度量](results/R940-a-coordinate-independent-common-metric-from-finitely-many-time-Bernstein-inequalities.md)。逐点严格可行等价统一有限时间细分可行。每点三个变量的对数行列式中心定义一张固定位形的C¹靶。

[全姿实改](notes/R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md)。半步独修后六分网误88.108 ppm、焦>1.000448。续[八十角区联优](scripts/r940_pressure_rows_in_the_80_angular_spline_space_for_all_real_positions_beyond_the_first_tube_window.py)、[有号二次时间权](scripts/r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve.py)。首段加权反使第78半步升至94.494 ppm。