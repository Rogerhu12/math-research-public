[本段原报告](https://github.com/Rogerhu12/math-research-public/blob/cf3d90ec3e9965621020002fb0f316d52f2ca229/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPORT.md#116-新增结果的验收与来源)

**真实方位历史。** H150/.6在固定原L2/F15空间，从自然A以5°步长至180°并从实际末场回到0°。去返各37个实际控制，三个材料形状接缝均已核。两向同角的最大幅差1.10×10⁻⁶ mm、最大力矩差4.56×10⁻⁷ N·m；45°至135°的零幅平台仍保留。单向绝对路径功约.0866 J；正向有符号功+1.11861×10⁻⁸ J，返向−5.47371×10⁻⁸ J，全圈−4.35510×10⁻⁸ J，末初势能差约1.66×10⁻¹⁵ J。在同一轨迹隔点取10°，全圈有符号功相对5°差5.365%；该差量尚未达到2%，不据此给出物理耗散。[74点、三接缝与环功](results/free_shell_H060_complete_5deg_actual_phase_cycle_received_4f20805d.json)

![H150壁厚0.6 mm在原L2/F15空间的5°步长去返方位历程](results/runs/47168598134/extension-1-H060-actual-L2-return-135-to-zero-and-three-meetings/output/actual_H060_L2_5deg_phase_cycle.png)

在同一5°控制下，H150/.6原F15加入一个真材料方向后，C=8.81467858 mm、U=.00160340347 J、膜能.00006045620 J、矩.03605985 N·m，相邻变化分别为2.307%、18.599%、498.877%、7.876%，膜峰变化230.67%，弯能差.219%。H150的.2/.4/.8 mm和D150/.6另各有同角双源驻点。[五个真5°试点](results/free_shell_true_F5_five_pilots_received_4f20805d.json)。

**固定材料相位空间的首个实际平衡。** 保留2970个体部方向，以固定材料极标记构造15个富集方向和24个中间相位方向，共3009维。两规则、两半壳、肩帽、主角网及半格的16组原几何检查均通过。实际首点固化120个三角系数和质心，在328个天然积分块中分别核39个当前归一方向及体部矩阵的作用。去除六个刚体方向后，全3003维和保留2979维的天然度量均正。[几何检查](notes/canonical_F5_geometry_received_4f20805d.md) · [实际天然参考](results/runs/47256585748/extension-1-H060-explicit-native-canonical-F5-natural-and-first5/output/natural_references.json)。

H150/.6从自然A开始，在固定材料方位5°、允许瓣幅松弛的条件下，经七次迭代，G3/G5最大投影余力均为1.13×10⁻⁶以内。G5给出 $C=8.814426$ mm，$C/C_0=.9818438$，总能.00160334410 J（膜.00006040058 J、弯.00154294352 J），外驱矩+.0360438231 N·m。相对只加入一个真实5°方向的旧驻点，C、总能、矩分别差.00287%、.00370%、.04447%，所测最大物量差为外面峰.47721%。这是两个相位空间在首点的实测；当前字典上的完整去返、步长敏感性和变形稳定谱仍待核对。其余四厚的5°历程均止于准备阶段，已存参考属于0.6 mm。新入口核对完整坐标后按各自厚度组合膜、弯矩阵，从各自自然A出发。D150/.6按明确缩尺构造自己的参考与5°历程；系数随长度同比缩放。[四个原停止点](results/canonical_four_history_preparation_stops_4f20805d.json) · [D150物理坐标](notes/canonical_D150_homothety_coordinates_4f20805d.md)。[两源余力、物量与相邻空间比较](results/runs/47256585748/extension-1-H060-explicit-native-canonical-F5-natural-and-first5/output/points/H150_h060_first5_canonical_F5/point_result.json)。

