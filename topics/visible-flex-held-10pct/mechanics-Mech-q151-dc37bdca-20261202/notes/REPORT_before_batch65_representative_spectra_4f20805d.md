# 第64批代表态与有限空间适用范围（4f20805d）

逐字摘自[第64批原报告](https://github.com/Rogerhu12/math-research-public/blob/75686cc730f001ac23a671a5f14904c22b1c4734/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPORT.md)，4719 B，SHA256 `252f04143c5f188deed0526ae9090229c07cc16be92eb66441d491d90ba8ee29`。此段相对链接以原报告所在目录为基准。

### 11.6 新增结果的验收与来源

驻点余力门为 $2\times10^{-5}$。位移空间、壳积分、角步、接触积分及罚参数分别核，必要物量按相邻2%，零分母保留绝对量。膜应变、两物理面和全域张压分列；已过轴停止，不加谱端值2%或连续两次通过的新门。[全局缺口](notes/global_4f20805d/GAPS.md)

**H150/.6的三个实场。** M7的零幅、30°低谷、满90°各有两套源规则的完整正截面。G5最低特征值依次+.02974435、+.01267299、+.01458253。固定方位而放开幅值时，30°低谷C=4.3481114 mm（.4843385 C₀）。双零场上C、S全释放余力4.6054，正幅射线0°/30°可降、60°/90°在本空间单侧极小，45°一阶未分辨。满90°的正反力+17.19886 N允许减幅降能。[原六完整谱](results/amplitude_M7_saved_spectra_JSON_recovery_received_4f20805d.json)。

经向及周向位移空间相邻比较分别已到30°井/双零L3-M11、满90°L4-M13，中面峰的最后相邻差为1.6432%、1.3853%及1.8627%。这些场同一G5由128增至256角时，能量和完整及保留梯度也已过门。满端M13总能.156187131 J（膜.004758653、弯.151428478 J），反力17.1416 N。各最高级的变形谱单独计算。[M11源角](results/free_shell_H060_actual_M11_low_angular_received_4f20805d.json) · [M13源角](results/free_shell_H060_actual_full90_M13_source_orbit_received_4f20805d.json)。

**同L2五条E(C)。** 125控制点包含解析A和124个双源合格数值态。0°缩幅升能；30°采样谷在i12、U=.03414315161 J，i12/i13反力+.17079/−.24542 N；45°正C采样反力全正，零端2.663e−9 N符号未分辨；60°/90°采样反力全正。公共零U=.04388293051675 J。五个中段及五个末段已从真实父场核接合；不能把采样趋势写成点间严格单调或全空间无垒。[125行能量/应变CSV](results/H060_L2_fixed_125_4f20805d.csv) · [五中段](results/amplitude_H060_L2_five_actual_interior_path_meetings_received_4f20805d.json) · [五末段](results/free_shell_H060_L2_five_actual_terminal_zero_connections_4f20805d.json)

![H150 0.6 mm同L2五方位总能、拉伸能与弯曲能；位移空间尚未逐点收敛](results/runs/47149935428/extension-1-H060-true-L2-phase-release-135-forward-to-180/output/fixed125_figure/H060_L2_five_fixed_amplitude_energies.png)

图为接缝核对前的冻结表，断线不是现已接合路径的能量跳变。作图没有新平衡或积分；PNG/表/脚本SHA见[图回执](results/runs/47149935428/extension-1-H060-true-L2-phase-release-135-forward-to-180/output/fixed125_figure/H060_L2_figure_source.json)。

**真实方位历史。** H150/.6在固定原L2/F15空间，从自然A以5°步长至180°并从实际末场回到0°。去返各37个实际控制，三个材料形状接缝均已核。两向同角的最大幅差1.10×10⁻⁶ mm、最大力矩差4.56×10⁻⁷ N·m；45°至135°的零幅平台仍保留。单向绝对路径功约.0866 J；正向有符号功+1.11861×10⁻⁸ J，返向−5.47371×10⁻⁸ J，全圈−4.35510×10⁻⁸ J，末初势能差约1.66×10⁻¹⁵ J。在同一轨迹隔点取10°，全圈有符号功相对5°差5.365%；该差量尚未达到2%，不据此给出物理耗散。[74点、三接缝与环功](results/free_shell_H060_complete_5deg_actual_phase_cycle_received_4f20805d.json)

![H150壁厚0.6 mm在原L2/F15空间的5°步长去返方位历程](results/runs/47168598134/extension-1-H060-actual-L2-return-135-to-zero-and-three-meetings/output/actual_H060_L2_5deg_phase_cycle.png)

在同一5°控制下，H150/.6原F15加入一个真材料方向后，C=8.81467858 mm、U=.00160340347 J、膜能.00006045620 J、矩.03605985 N·m，相邻变化分别为2.307%、18.599%、498.877%、7.876%，膜峰变化230.67%，弯能差.219%。H150的.2/.4/.8 mm和D150/.6另各有同角双源驻点。[五个真5°试点](results/free_shell_true_F5_five_pilots_received_4f20805d.json)。

原2970个体部方向予以保留，15个富集方向按固定材料极标记重建，再加入24个中间相位方向，合计3009维。G3/G5、肩／帽、南北侧和主／半角网的16组几何实测全部通过，最大归一化列误差2.91×10⁻¹³。已将实际5°场映射为新空间的初值。第64批补39个方向的天然膜、弯矩阵边框，再检验0.6 mm首点在完整及保留空间中的余力并按需校正。新空间的首点力矩、去返历史和稳定性仍待实测。[几何回件与首点参数](notes/canonical_F5_geometry_received_4f20805d.md)。

此前的试形收据、已测各空间的适用范围和原图索引见[第63批逐字原段](notes/REPORT_before_batch64_fixed_material_F5_geometry_4f20805d.md)。

