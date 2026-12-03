# 第57批前的源角、完整截面与方位历史（4f20805d）

以下为第56批[REPORT.md原文](https://github.com/Rogerhu12/math-research-public/blob/6a83c7c17dbdb3bd7f4db9b058189672e5aace37/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPORT.md)中的连续字节，共 7237 B，SHA256 `6855bde0dfdbe47093b505796bccc0ce045b4ddfcb0218028a67b94d8f7bbb8c`。其中的原始链接可从该版文件打开。

### 11.6 新增结果的验收与来源

驻点余力门为 $2\times10^{-5}$。位移空间、壳积分、角步、接触积分及罚参数分别核，必要物量按相邻2%，零分母保留绝对量。膜应变、两物理面和全域张压分列；已过轴停止，不加谱端值2%或连续两次通过的新门。[全局缺口](notes/global_4f20805d/GAPS.md)

**H150/.6三个实际M7锚。** 对同一真实G5/128场补半格，128→256三场的完整及保留空间余力均≤3.14×10⁻⁶，三能、幅反力及适用力矩和两面峰均过。下表为原M7/G5。六套变形H与完整谱已有保存，四个零端/满端截面已验收；30°井两套首次在JSON布尔标量写入处中止，随后一次只读恢复又在归档临时文件名核对时停止。两套井的终态分类仍待输出，四个已验收截面的数值维持原记录。[三锚源角](results/free_shell_H060_three_M7_angular_received_4f20805d.json) · [完整谱接收范围](results/amplitude_M7_four_complete_sections_and_two_JSON_failures_received_4f20805d.json)

| M7状态 | 总能/J | 膜能/J | 弯能/J | 最大膜应变 | 最大表面应变 |
|---|---:|---:|---:|---:|---:|
| 90°满幅，L4 | .15629564963 | .004732957525 | .1515626921 | .001777076727 | .009738643245 |
| 30°自由幅，L3 | .034019773289 | .001138042691 | .03288173060 | .0008684626214 | .004680358150 |
| 90°零幅，L3 | .043774757475 | .001427819970 | .04234693750 | .0009386571197 | .005187739447 |

满幅C反力17.19886052 N不是手指力。30°C=4.348111406 mm、矩.06953379204 N·m、至B配准RMS1.73365545 mm；零幅至B为.03478160021 mm且C反力8.740423464 N，故不是B或完全自由驻点。[真实场与所有源SHA](results/free_shell_H060_actual_M7_three_anchors_received_4f20805d.json) · [实际变形谱参数](parameters/amplitude_H060_actual_M7_deformed_sections_4f20805d.json)

零幅完整固定双谐波截面4687维、G5最低谱+.02974435006；满幅5047维、最低谱+.01458253074。两源均全正，但满幅仍有约17.19886 N的正C反力，减C会降能，不能把定幅正谱称只定方位的极小。零幅完全释放谐波的余力为4.60540，非自由驻点；在当前M7/128角源下，0°/30°射线向正幅下降，60°/90°射线为单边局部极小。45°松弛一阶导约−5.04e−14 N，但有限截面误差界8.87e−5 N，符号未分辨。松弛Schur对角约.761398/1.005941 N/mm；这些是本有限截面的分类，不是连续壳证明。独立128→256的一阶源读回结果见上，未在256角重算变形谱。[完整低模校验、反力及误差界](results/amplitude_M7_four_complete_sections_and_two_JSON_failures_received_4f20805d.json)

M9→11的满90°、30°井、零端三场分别过两源驻点与独立角峰。井与零端的能、幅、反力及各必要峰均过M轴，中面峰差1.6432%、1.3853%；G5总能分别0.03400347、0.04376114 J。满90°的G5总能0.15619047 J，外、内面及跨面峰通过，唯一超差的中面峰为0.001817824，位于q=0、u=180°，差2.4602%。周向位移只续满90°的M13。上述M7变形谱分类限于原M7态。[M11三锚及真实峰位](results/free_shell_H060_three_actual_M11_source_peaks_received_4f20805d.json)

**同L2五条E(C)。** 125控制点包含解析A和124个双源合格数值态。0°缩幅升能；30°采样谷在i12、U=.03414315161 J，i12/i13反力+.17079/−.24542 N；45°正C采样反力全正，零端2.663e−9 N符号未分辨；60°/90°采样反力全正。公共零U=.04388293051675 J。五个中段及五个末段已从真实父场核接合；不能把采样趋势写成点间严格单调或全空间无垒。[125行能量/应变CSV](results/H060_L2_fixed_125_4f20805d.csv) · [五中段](results/amplitude_H060_L2_five_actual_interior_path_meetings_received_4f20805d.json) · [五末段](results/free_shell_H060_L2_five_actual_terminal_zero_connections_4f20805d.json)

![H150 0.6 mm同L2五方位总能、拉伸能与弯曲能；位移空间尚未逐点收敛](results/runs/47149935428/extension-1-H060-true-L2-phase-release-135-forward-to-180/output/fixed125_figure/H060_L2_five_fixed_amplitude_energies.png)

图为接缝核对前的冻结表，断线不是现已接合路径的能量跳变。作图没有新平衡或积分；PNG/表/脚本SHA见[图回执](results/runs/47149935428/extension-1-H060-true-L2-phase-release-135-forward-to-180/output/fixed125_figure/H060_L2_figure_source.json)。

**真实方位历史。** H150/.6在固定原L2/F15空间，从自然A以5°步长至180°并从实际末场回到0°。去返各37个实际控制，三个材料形状接缝均已核。两向同角的最大幅差1.10×10⁻⁶ mm、最大力矩差4.56×10⁻⁷ N·m；45°至135°的零幅平台仍保留。单向绝对路径功约.0866 J；正向有符号功+1.11861×10⁻⁸ J，返向−5.47371×10⁻⁸ J，全圈−4.35510×10⁻⁸ J，末初势能差约1.66×10⁻¹⁵ J。在同一轨迹隔点取10°，全圈有符号功相对5°差5.365%；该差量尚未达到2%，不据此给出物理耗散。[74点、三接缝与环功](results/free_shell_H060_complete_5deg_actual_phase_cycle_received_4f20805d.json)

![H150壁厚0.6 mm在原L2/F15空间的5°步长去返方位历程](results/runs/47168598134/extension-1-H060-actual-L2-return-135-to-zero-and-three-meetings/output/actual_H060_L2_5deg_phase_cycle.png)

在同一5°控制将一个真材料F5方向加入原F15空间，H150/.6的新驻点C=8.81467858 mm、U=.00160340347 J、膜能.00006045620 J、力矩.03605985 N·m。相对原去程分别改变2.307%、18.599%、498.877%、7.876%；最大膜应变改变230.67%，弯能差.219%。H150的.2/.4/.8 mm与D150/.6首个真实5°控制也有各自松弛场；五点均过各自两条源积分规则，尚无整圈固定相位空间的相邻验收。为核全圈共用的5°材料相位字典，原15°标签改按固定极帽材料标记直接生成，再加入24个中间真相位。实际旧5°场系数只提供新字典的候选，两者在原材料点比较；G3/G5的主格及半格逐列核查。该步只涉及几何与有界极帽读回，完整能量驻点、相邻响应与稳定性另验。[几何输入](parameters/amplitude_H060_actual_canonical_F5_geometry_4f20805d.json)。原74态是可复算的F15分支，不能据它定最终幅、矩和滞回。[五个5°实场](results/free_shell_true_F5_five_pilots_received_4f20805d.json)

壳积分角节点数、峰搜索节点数、位移周向阶数M、相位试形间隔F及加载角步分别核对。同一源场上补角积分，只能验该场的能与完整梯度。已通过的M11两低锚位移轴保留，另验它们的128→256源角；满90°只延续尚未通过的M13中面峰。[本会话全局缺口](notes/global_4f20805d/GAPS.md)

第55批替换的手持及相位原段见[完整原文](notes/REPORT_before_batch55_held_and_phase_4f20805d.md)。更早数值见[第54批前原文](notes/REPORT_hand_and_phase_status_before_batch54_4f20805d.md)，另见[第48批前源状态](notes/AMPLITUDE_SOURCE_STATUS_before_batch48_4f20805d.md)。全部脚本、参数、输出SHA与运行号见[SOURCE_MANIFEST](SOURCE_MANIFEST.json)及[复现说明](REPRODUCE.md)；有限精度证据不写成证明。

