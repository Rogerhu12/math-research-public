# 四个非零方位的经向折点及两侧记录（4f20805d）

以下连续原文 6296 B，SHA256 `3d2f7fa08d96291c49d8594e7114ff4378845c5f8fabbbda81ab2d9b66a36352`。原始链接相对[第57批REPORT.md](https://github.com/Rogerhu12/math-research-public/blob/1d04e3512033eeb205d267273d7afd656bdd9c51/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPORT.md)。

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

各中心均过本级两源方程和完整固定幅截面。只在同角、同环、同支比较h本身；不同h的能量差不作hc新门，48/64环间差也不全归因于角度。四个非零角的hc经向轴现各有一对通过，停止为此扩K；必要独立周向及源角积分仍待验。30°实际K81的C=8.299791926 mm、G5余力1.92920e−10、完整2680截面最低谱+.00491238739；同场G3/G5通过。其跨中心厚度的总能差4.6064%单列，不另设为hc门；已准备从该中心分别续至0.02490795671、0.02541114775 mm，以G3/G5核薄侧两根和厚侧反力符号，结果待返。[30°两侧参数](parameters/fold_actual_a30_original48_K81_two_sides_4f20805d.json)。45°K65的C=8.340756009 mm、2152截面最低谱+.00422805，保原中心不重算。90°原±1%两侧已核：下h=.01459487970664 mm的鞍/井C=8.252656827/8.468374184 mm，径向Schur为−8.99531714e−5/+1.07543783e−4 N/mm，反力极小−5.30622776e−6 N；上h=.01488972576132 mm的反力极小+5.4676142e−6 N。两侧各三个实际状态的G3/G5定幅截面均正，两源反力差约8e−13 N。这闭合本经向局部折叠链，不排除其他支。[原中心与真实两侧](results/free_shell_fold_a90_K65_actual_two_sides_and_local_hc_4f20805d.json)

45°实际K65的±1%也已返回：下h=.01897876467373 mm的反力极小约−6.87050e−6 N，上h=.01936217406107 mm约+7.07843e−6 N，原符号、完整固定幅截面和两源门均过。下侧真实鞍减井为1.01193298348e−9 J，G3/G5相对差1.95831e−8；此差量的位移空间门未自动通过，独立M与源角轴仍开。[下侧实际场](results/free_shell_fold_a45_K65_actual_lower_side_received_4f20805d.json) · [上侧实际场](results/free_shell_fold_a45_K65_actual_upper_side_received_4f20805d.json)

60°原K65中心的±1%现也闭合：下h=.01613696734373 mm有真鞍/井C=8.244292886/8.461850616 mm，反力极小−5.81368761e−6 N；上h=.01646296668401 mm极小+5.99030294e−6 N，两侧原源及完整固定幅截面通过。下侧ΔU=8.41251070e−10 J，两源相对差2.04430e−8；此厚度的空间势垒门未过。60°hc的经向K门保持。原48环M5→7首轮保存真实G3外迭代场，定幅截面投影余力8.72×10⁻¹³，但幅反力3.3263×10⁻⁶ N仍超过1×10⁻⁷ N门；G5尚未开始。后继从该实际断点继续，45°和30°分别从自己的真实折点起步，只共用相同原48环的天然膜、弯材料分量。[首轮断点](results/fold_a60_original48_K65_M7_actual_first_budget_received_4f20805d.json)。[下侧](results/free_shell_fold_a60_K65_actual_lower_side_received_4f20805d.json) · [上侧](results/free_shell_fold_a60_K65_actual_upper_side_received_4f20805d.json)

![冻结17个临界中心的原生与源积分空间序列](results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/fold_figure/free_fold_original_and_source_ring_resolution_4f20805d.png)

图按48/64环分标记，仅同角同环同规则连线；上表较新的中心未写入此冻结图。图不新求平衡。[图与CSV哈希](results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/fold_figure/fold_figure_receipt.json)。早期五厚度K17表/图仍是空间未收敛结果，见[原表](notes/AMPLITUDE_K17_NATIVE_TABLES_0717_4f20805d.md)与[原图历史](notes/AMPLITUDE_NATIVE_FIGURES_HISTORY_before_batch47_4f20805d.md)；H060真实125源曲线见11.6。

