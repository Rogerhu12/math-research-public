### 11.6 新增结果的验收与来源

驻点余力门为 $2\times10^{-5}$。位移空间、壳积分、角步、接触积分及罚参数分别核，必要物量按相邻2%，零分母保留绝对量。膜应变、两物理面和全域张压分列；已过轴停止，不加谱端值2%或连续两次通过的新门。[全局缺口](notes/global_4f20805d/GAPS.md)

**H150/.6代表态的局部稳定性。** 在原48材料环、F15试形族中，30°自由幅值井（L3/M11）的C=4.34941028 mm、矩=.06955596 N·m；固定方位、允许改变幅值的7184维截面在G3/128和G5/256均正，最低值约+.01262557。90°零幅场的7183维定幅截面也正，最低约+.02876915。放开两个二阶幅分量后，完整一阶余力为2.666；沿0°、30°可降能，60°、90°在各自可行射线上有局部极小。45°沿射线的松弛反力约−1.28×10⁻¹⁴ N，小于本次余力分辨尺度1.525×10⁻⁶ N；二次模型曲率约1.00527 N/mm，对应幅值分辨尺度1.52×10⁻⁶ mm、能差约1.16×10⁻¹⁵ J。可定位近零局部极小，现有精度不能区分恰在零端与极小正幅。满90°场（L4/M13）在9079维定幅截面最低约+.00862916；放开幅值，正反力+17.14163 N给出减幅降能方向。这些判断限于所列空间和控制。[三态六套完整谱、反力与射线](results/free_shell_measured_spectra_wall_and_path_4f20805d.json)。

经向及周向位移空间相邻比较分别已到30°井/双零L3-M11、满90°L4-M13，中面峰的最后相邻差为1.6432%、1.3853%及1.8627%。这些场同一G5由128增至256角时，能量和完整及保留梯度也已过门。满端M13总能.156187131 J（膜.004758653、弯.151428478 J），反力17.1416 N。六套变形谱均已独立读取，三个场的谱和物量分别归入各自方位与厚度。[M11源角](results/free_shell_H060_actual_M11_low_angular_received_4f20805d.json) · [M13源角](results/free_shell_H060_actual_full90_M13_source_orbit_received_4f20805d.json)。

**同L2五条E(C)。** 125控制点包含解析A和124个双源合格数值态。0°缩幅升能；30°采样谷在i12、U=.03414315161 J，i12/i13反力+.17079/−.24542 N；45°正C采样反力全正，零端2.663e−9 N符号未分辨；60°/90°采样反力全正。公共零U=.04388293051675 J。五个中段及五个末段已从真实父场核接合；不能把采样趋势写成点间严格单调或全空间无垒。[125行能量/应变CSV](results/H060_L2_fixed_125_4f20805d.csv) · [五中段](results/amplitude_H060_L2_five_actual_interior_path_meetings_received_4f20805d.json) · [五末段](results/free_shell_H060_L2_five_actual_terminal_zero_connections_4f20805d.json)

![H150 0.6 mm同L2五方位总能、拉伸能与弯曲能；位移空间尚未逐点收敛](results/runs/47149935428/extension-1-H060-true-L2-phase-release-135-forward-to-180/output/fixed125_figure/H060_L2_five_fixed_amplitude_energies.png)

图为接缝核对前的冻结表，断线不是现已接合路径的能量跳变。作图没有新平衡或积分；PNG/表/脚本SHA见[图回执](results/runs/47149935428/extension-1-H060-true-L2-phase-release-135-forward-to-180/output/fixed125_figure/H060_L2_figure_source.json)。

**真实方位历史。** H150/.6在固定原L2/F15空间，从自然A以5°步长至180°并从实际末场回到0°。去返各37个实际控制，三个材料形状接缝均已核。两向同角的最大幅差1.10×10⁻⁶ mm、最大力矩差4.56×10⁻⁷ N·m；45°至135°的零幅平台仍保留。单向绝对路径功约.0866 J；正向有符号功+1.11861×10⁻⁸ J，返向−5.47371×10⁻⁸ J，全圈−4.35510×10⁻⁸ J，末初势能差约1.66×10⁻¹⁵ J。在同一轨迹隔点取10°，全圈有符号功相对5°差5.365%；该差量尚未达到2%，不据此给出物理耗散。[74点、三接缝与环功](results/free_shell_H060_complete_5deg_actual_phase_cycle_received_4f20805d.json)

![H150壁厚0.6 mm在原L2/F15空间的5°步长去返方位历程](results/runs/47168598134/extension-1-H060-actual-L2-return-135-to-zero-and-three-meetings/output/actual_H060_L2_5deg_phase_cycle.png)

在同一5°控制下，H150/.6原F15加入一个真材料方向后，C=8.81467858 mm、U=.00160340347 J、膜能.00006045620 J、矩.03605985 N·m，相邻变化分别为2.307%、18.599%、498.877%、7.876%，膜峰变化230.67%，弯能差.219%。H150的.2/.4/.8 mm和D150/.6另各有同角双源驻点。[五个真5°试点](results/free_shell_true_F5_five_pilots_received_4f20805d.json)。

原2970个体部方向予以保留，15个富集方向按固定材料极标记重建，再加入24个中间相位方向，合计3009维。G3/G5、肩／帽、南北侧和主／半角网的16组几何实测全部通过，最大归一化列误差2.91×10⁻¹³。已将实际5°场映射为新空间的初值。第64批原计划补39个方向的天然膜、弯矩阵边框，再检验0.6 mm首点在完整及保留空间中的余力并按需校正。首点作业在恢复物理列的身份核对处退出，天然积分与新平衡均为零，第65批的逐项读回已确认五个坐标数组及原源积分规则完全相同；15个原生列的字节散列全异，15条三角映射只有首条相同。尚未量化对应的物理场差。首点力矩、去返历史和稳定性待实测。[首点失败](results/runs/47244827216/extension-1-H060-qualified-canonical-F5-first5-natural-and-equilibrium/output/incomplete.json) · [逐列诊断](results/runs/47247251839/extension-1-H060-canonical-F5-exact-source-replay-diagnostic/output/source_identity_replay.json)。[几何回件与首点参数](notes/canonical_F5_geometry_received_4f20805d.md)。

第67批在同一数值网保存前及重读后分别重建。13个网格数组逐字一致，两次生成的场及其六组几何量差为零，两次仍有全部15个原生列和14条三角行的散列与原存值不同。此次重读排除了缓存排列造成这项差异的解释。新天然积分与新平衡数量均为零；固定材料首点及其去返历程仍待测。[两次实际重放](results/runs/47250893159/extension-1-H060-canonical-F5-exact-native-replay-and-first-physical-point/output/canonical_native_coordinate_replay.json)。

此前的试形收据、已测各空间的适用范围和原图索引见[第63批逐字原段](notes/REPORT_before_batch64_fixed_material_F5_geometry_4f20805d.md)。

