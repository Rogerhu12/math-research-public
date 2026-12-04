# 自由壳位移空间、源角及相位验收原文（4f20805d）

以下内容逐字摘自[第61批原文](https://github.com/Rogerhu12/math-research-public/blob/6ee2424e1bf78d15f15675a4e36fe894f51f9c21/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPORT.md)，共6821 B，SHA256 `742bc3918124b6f967c5b63df188f15f398eb0e7e68a500b96e4502e09c5c4fe`。相对链接以原文目录为基准。

### 11.6 新增结果的验收与来源

驻点余力门为 $2\times10^{-5}$。位移空间、壳积分、角步、接触积分及罚参数分别核，必要物量按相邻2%，零分母保留绝对量。膜应变、两物理面和全域张压分列；已过轴停止，不加谱端值2%或连续两次通过的新门。[全局缺口](notes/global_4f20805d/GAPS.md)

**H150/.6的稳定性和位移空间。** 在M7的零幅、满幅及30°井三个实际场上，G5补角128→256后，完整与保留空间的一阶余力均≤3.14×10⁻⁶。M7/128的零幅和满幅固定截面两规则均已实算全正，G5最低特征值分别为+.02974435和+.01458253；零幅解除两个谐波后的余力4.60540，沿0°/30°射线降能，沿60°/90°在本截面单边局部最小，45°一阶符号未分辨。满幅正C反力17.19886 N意味着减幅可降能。30°井固定方位、允许幅值自由，在M7的4688个容许方向上两谱均正，最低值均为.01267299，源投影余力均为1.15×10⁻⁶。因此在该离散空间为局部极小，C=4.34811141 mm（.48433852 C₀），扭矩.06953379 N·m。两套旧全谱完整回读。[真实双源井与原四切片](results/amplitude_M7_saved_spectra_JSON_recovery_received_4f20805d.json)。各分类限于对应场及规则。[M7角积分](results/free_shell_H060_three_M7_angular_received_4f20805d.json) · [原谱与核验范围](results/amplitude_M7_four_complete_sections_and_two_JSON_failures_received_4f20805d.json) · [第56批原表及全部能量分项](notes/REPORT_before_batch57_M7_to_M13_4f20805d.md) M11的真实30°井及零场在G5的128→256角比较中，两场的能量、力、双面及完整/保留余力均过，256角g∞分别1.94×10⁻⁶、1.96×10⁻⁶。M11固定场变形谱另在相同实际场计算。满90°M13实场的256角完整g∞=1.87854×10⁻⁶，C反力17.14162525 N；该点源角能量、力和应变均通过。9079维定幅变形谱另核。[满端真实角积分](results/free_shell_H060_actual_full90_M13_source_orbit_received_4f20805d.json)。[M11两源场角积分](results/free_shell_H060_actual_M11_low_angular_received_4f20805d.json)。

30°井和零幅在M9→11的全部必要位移空间量均通过，最大膜应变分别差1.6432%、1.3853%。90°满幅在M11→13也通过全部必要量。M13双源驻点的G5余力1.88×10⁻⁶，膜能.004758653 J、弯能.151428478 J、总能.156187131 J，定幅反力17.141625 N。中、外、内面应变绝对峰分别为.001852327、.009753797、.009578969，相邻差1.86267%、.32926%、.01653%。这三个代表点的周向位移加密到此收束；M13同场的源角一阶余力另核，M7变形谱的结论只适用原M7场。[M11两低锚](results/free_shell_H060_three_actual_M11_source_peaks_received_4f20805d.json) · [M13满幅、独立峰与父场来源](results/free_shell_H060_signed_full90_M13_M11_received_4f20805d.json)

**同L2五条E(C)。** 125控制点包含解析A和124个双源合格数值态。0°缩幅升能；30°采样谷在i12、U=.03414315161 J，i12/i13反力+.17079/−.24542 N；45°正C采样反力全正，零端2.663e−9 N符号未分辨；60°/90°采样反力全正。公共零U=.04388293051675 J。五个中段及五个末段已从真实父场核接合；不能把采样趋势写成点间严格单调或全空间无垒。[125行能量/应变CSV](results/H060_L2_fixed_125_4f20805d.csv) · [五中段](results/amplitude_H060_L2_five_actual_interior_path_meetings_received_4f20805d.json) · [五末段](results/free_shell_H060_L2_five_actual_terminal_zero_connections_4f20805d.json)

![H150 0.6 mm同L2五方位总能、拉伸能与弯曲能；位移空间尚未逐点收敛](results/runs/47149935428/extension-1-H060-true-L2-phase-release-135-forward-to-180/output/fixed125_figure/H060_L2_five_fixed_amplitude_energies.png)

图为接缝核对前的冻结表，断线不是现已接合路径的能量跳变。作图没有新平衡或积分；PNG/表/脚本SHA见[图回执](results/runs/47149935428/extension-1-H060-true-L2-phase-release-135-forward-to-180/output/fixed125_figure/H060_L2_figure_source.json)。

**真实方位历史。** H150/.6在固定原L2/F15空间，从自然A以5°步长至180°并从实际末场回到0°。去返各37个实际控制，三个材料形状接缝均已核。两向同角的最大幅差1.10×10⁻⁶ mm、最大力矩差4.56×10⁻⁷ N·m；45°至135°的零幅平台仍保留。单向绝对路径功约.0866 J；正向有符号功+1.11861×10⁻⁸ J，返向−5.47371×10⁻⁸ J，全圈−4.35510×10⁻⁸ J，末初势能差约1.66×10⁻¹⁵ J。在同一轨迹隔点取10°，全圈有符号功相对5°差5.365%；该差量尚未达到2%，不据此给出物理耗散。[74点、三接缝与环功](results/free_shell_H060_complete_5deg_actual_phase_cycle_received_4f20805d.json)

![H150壁厚0.6 mm在原L2/F15空间的5°步长去返方位历程](results/runs/47168598134/extension-1-H060-actual-L2-return-135-to-zero-and-three-meetings/output/actual_H060_L2_5deg_phase_cycle.png)

在同一5°控制将一个真材料F5方向加入原F15空间，H150/.6的新驻点C=8.81467858 mm、U=.00160340347 J、膜能.00006045620 J、力矩.03605985 N·m。相对原去程分别改变2.307%、18.599%、498.877%、7.876%；最大膜应变改变230.67%，弯能差.219%。H150的.2/.4/.8 mm与D150/.6首个真实5°控制也有各自松弛场；五点均过各自两条源积分规则，尚无整圈固定相位空间的相邻验收。为核全圈共用的5°材料相位字典，原15°标签改按固定极帽材料标记直接生成，再加入24个中间真相位。实际旧5°场系数只提供新字典的候选，两者在原材料点比较；G3/G5的主格及半格逐列核查。该步只涉及几何与有界极帽读回，完整能量驻点、相邻响应与稳定性另验。[几何输入](parameters/amplitude_H060_actual_canonical_F5_geometry_4f20805d.json)。原74态是可复算的F15分支，不能据它定最终幅、矩和滞回。[五个5°实场](results/free_shell_true_F5_five_pilots_received_4f20805d.json)

壳积分角节点数、峰搜索角节点数、位移周向阶数M、相位试形间隔F及加载角步分别核对。M11两低锚与M13满幅已过的M轴保留；三场的源角一阶读回按各自实际场登记。[全局缺口](notes/global_4f20805d/GAPS.md)

第55批替换的手持及相位原段见[完整原文](notes/REPORT_before_batch55_held_and_phase_4f20805d.md)。更早数值见[第54批前原文](notes/REPORT_hand_and_phase_status_before_batch54_4f20805d.md)，另见[第48批前源状态](notes/AMPLITUDE_SOURCE_STATUS_before_batch48_4f20805d.md)。全部脚本、参数、输出SHA与运行号见[SOURCE_MANIFEST](SOURCE_MANIFEST.json)及[复现说明](REPRODUCE.md)；有限精度证据不写成证明。

