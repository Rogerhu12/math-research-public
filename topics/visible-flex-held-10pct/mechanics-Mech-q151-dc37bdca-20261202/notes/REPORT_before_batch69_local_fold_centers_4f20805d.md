### 11.3 自由瓣幅路径、极值和“临界厚度”的定义

沿第4.2节材料环径向投影的二次谐波，定幅路径约束 $S_\alpha=0,C_\alpha=C$；只规定方位时仅约束 $S_\alpha=0,C_\alpha\ge0$。其余Cartesian、两半壳及所选Fourier奇偶方向均自由，只除六刚体运动，不加逐点支撑或人工镜面对称。配准用旋转参考B的参考面积；每级实际控制环、$C_0$与精确赤道读数分别保存。H150原参考幅为8.977427636 mm，$C=0$时瓣方位本身未定义。[自由壳](scripts/free_shell_4f20805d.py) · [真实路径](scripts/amplitude_paths_4f20805d.py)

记录从满幅下降和从低幅上升的实际支路，区别“相对满幅端的最高能增量”与“高幅局部谷到相邻鞍点的逃逸能垒”。极值须满足真实约束平衡及 $dE/dC=0$，不由插值峰冒充。端点反力和采样割线只能支持有限采样结论。[极值入口](scripts/amplitude_extrema_4f20805d.py)

有限厚度的严格等距 $F_\alpha$ 通常不是自由幅驻点：膜能一阶导为零，弯曲能仍可沿减幅下降。因此 $h_c(\alpha)$ 定义为**近满瓣幅亚稳井与相邻鞍点合并的折叠厚度**，不能虚构严格 $C=C_0$ 的有限厚度自由幅极小。计算同时令径向反力和消去其余方向的径向切线为零，核固定幅完整截面，并实算原中心上下侧。0°自然A能为零，在该模型记 $h_c=+\infty$。0.6 mm四个非零角实际满幅端的C反力皆正，允许小幅减小C降能，排除这些端场的局部极小必要条件；不排除较低C的谷。[折点入口](scripts/amplitude_folds_4f20805d.py) · [原四端与定义详情](notes/FOLD_AND_AMPLITUDE_STATUS_before_batch49_4f20805d.md)

零幅不自动是B或自由稳定态，须同时看完整场至B距离、膜能及两个谐波反力。固定射线端点、只定方位与完全自由壳的极小性分开；30°失去近满幅后仍可落在非零低幅谷。

| 方位 | 原材料环／最新空间 | h_c候选 / mm | 同环相邻h差 | 固定幅截面 | 实际来源 |
|---|---|---:|---:|---:|---|
| 0° | 自然A | +∞ | 不适用 | 零能自然态 | 非负Koiter能量 |
| 30° | 48环，K81/M5 | .02515955223 | 1.505478%，K轴通过 | 2680 | [实收](results/free_shell_fold_a30_original48_K81_actual_center_received_4f20805d.json) |
| 45° | 48环，K65/M5 | .01917046937 | 1.397698%，K轴通过 | 2152 | [实收](results/free_shell_fold_a45_original48_actual_K65_received_4f20805d.json) |
| 60° | 48环，K65/M5 | .01629996701 | 1.605242%，K轴通过 | 2152 | [实收](results/free_shell_fold_a60_original48_actual_K65_received_4f20805d.json) |
| 90° | 64环，K65/M5 | .01474230273 | 1.352442%，K轴通过 | 2152 | [实收](results/free_shell_fold_a90_source64_actual_K65_center_received_4f20805d.json) |

在各自材料环和M5位移空间，30°、45°、60°、90°四个中心的源折点方程、完整定幅截面、经向K相邻h及0.99、1.01倍临界厚度的双侧实测均已完成。30°的K81低侧h=.02490795671 mm，最小负反力裕量8.28900×10⁻⁶ N，G5的井鞍能差1.27659×10⁻⁹ J；高侧h=.02541114775 mm，最小正反力裕量8.53536×10⁻⁶ N。两侧各三个状态在G3/G5分别核过。四角M5的经向临界厚度不再加密；周向位移空间按各角实际中心另验。[30°两侧的真实谷、鞍和反力](results/fold_a30_K81_actual_both_sides_received_4f20805d.json)。

在60°的同一48环、K65材料控制上，M7两套源规则实际给出h=.01112344817 mm，C=8.43793987 mm；定幅2932维谱正，最低值.00148753。M5中心.01629996701 mm与其相对差46.54%，C相对差仅.956%。经向网格通过后，周向位移基仍会显著移动临界厚度；.6 mm位于两种有限空间所追踪中心的厚侧。下一次只在同一真父上改M。[60°实测M7折点](results/fold_a60_original48_K65_actual_M7_center_received_4f20805d.json)。

![冻结17个临界中心的原生与源积分空间序列](results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/fold_figure/free_fold_original_and_source_ring_resolution_4f20805d.png)

图按48/64环分标记，仅同角同环同规则连线；上表较新的中心未写入此冻结图。图不新求平衡。[图与CSV哈希](results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/fold_figure/fold_figure_receipt.json)。早期五厚度K17表/图仍是空间未收敛结果，见[原表](notes/AMPLITUDE_K17_NATIVE_TABLES_0717_4f20805d.md)与[原图历史](notes/AMPLITUDE_NATIVE_FIGURES_HISTORY_before_batch47_4f20805d.md)；H060真实125源曲线见11.6。

90°在原64环、K65上从M5升至M7，两套源规则的折点均为 $h_c=0.01006068230$ mm、$C=8.442831606$ mm。G5幅反力为7.3221×10⁻⁸ N，定幅2932维截面最低值+.00112464。与M5相比，C只差.925%，临界厚度却差46.534%；后续在同一64环检验M9。H150/0.1 mm在0°、30°的i13–23共22个定幅实态全部通过双源驻定、能量反力和逐面峰；其余三角从各自i11/i12续算。D150/.6在0°、i4/5/6三个实态的G5中面峰由256角点补至512角点，包含材料迹线后相邻差均为零。[真实折点、定幅22态和D三峰](results/measured_90_M7_center_H010_paths_D_peaks_4f20805d.json) · [前批折点与路径原段](notes/REPORT_before_batch66_fold_centers_4f20805d.md)。

