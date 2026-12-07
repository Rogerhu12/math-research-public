# 手持与自由瓣幅的逐场对照

这些表保留各自控制角、空间和原场来源。面积加权位置误差、每指开口分力、上下极分矩、两谐波幅比及有符号幅值沿用各表的定义。 已被后一级具体读数替代的各级场、迭代与完整旧值可按原表定位。[逐场原表](https://github.com/Rogerhu12/math-research-public/blob/c2aeb111d4d30e2543271ddccdebeb938b121e21/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/held_and_free_shell_measurement_tables_4f20805d.md)

## 受持形与规定方位

**极片转角与瓣方位。** 九个驻点按自然材料面积求手框架位置RMS。256角FFT参考族在180°内先扫36角再局部拟合最优方位，规定值为 $\alpha=-\theta$。

| 壁厚/mm、握法 | 极片角与方向 | 规定方位RMS/mm | 最优方位/° | 最小RMS/mm |
|---|---|---:|---:|---:|
| .6 固定／自由 | 去5° | .6336 | −.0294 | .0355 |
| .4 软指／自由 | 去295° | 4.0645 | 33.9006 | .6191 |
| .8 软指／同步 | 去45° | 4.8182 | −6.3402 | .4997 |
| .6 软指／同步 | 返90° | 2.5407 | 90.0000 | 2.5407 |
| .6 软指／自由 | 去270° | 2.5407 | 90.0000 | 2.5407 |
| .4 固定／同步，细指垫 | 返105° | 2.7335 | 55.1192 | 0.6461 |
| .2 固定／同步，细垫罚256 | 去270° | .0048428 | 90.000000 | .0048428 |
| .2 固定／自由，K24 | 去90° | .0280475 | 89.999991 | .0280475 |
| .4 软指／同步，细垫罚256 | 去115° | 4.0625 | 33.9215 | .6199 |

前五场用标准几何复核FFT，十个RMS之差均≤6.10×10⁻¹⁴ mm，最优角差≤1.42×10⁻¹⁰°。[逐场位置与角度](../notes/section11_measured_comparisons_4f20805d.md#受持位置与反力)

## 四种壁厚在去程60°的手力与分矩

各格依次列每只腰指的开口力（N）和上极／下极／合驱动矩（N·m）。两指原始读数分列于各来源，在表中所示精度相同。软指刚度为每指1 N/mm。下极自由时腰指仍在接触，下极驱动矩为零。

| 厚度（mm） | 固定指距、下极自由 | 固定指距、下极同步 | 软指、下极自由 | 软指、下极同步 |
|---|---|---|---|---|
| 0.2 | 0.415 · 0.00731/0/0.00731 | 0.414 · 0.00529/0.00200/0.00730 | 0.379 · 0.00714/0/0.00714 | 0.379 · 0.00504/0.00210/0.00714 |
| 0.4 | 2.780 · 0.06099/0/0.06099 | 2.777 · 0.03604/0.02499/0.06103 | 2.051 · 0.05540/0/0.05540 | 2.051 · 0.03080/0.02461/0.05541 |
| 0.6 | 7.365 · 0.21096/0/0.21096 | 8.777 · 0.11778/0.09773/0.21551 | 4.576 · 0.15049/0/0.15049 | 4.576 · 0.07768/0.07284/0.15052 |
| 0.8 | 19.863 · 0.51812/0/0.51812 | 19.865 · 0.27383/0.24430/0.51813 | 6.879 · 0.24740/0/0.24740 | 6.880 · 0.12501/0.12241/0.24742 |

16格均取各握法从自然A出发的第12控制（去60°）。0.2和0.4 mm固定指距、两极同步两格的原端点SHA分别以3b600867、a46e11d5开头。[最早13格两指、状态与梯度](../results/source_receipts/held_60_degree_loads_from_the_256_measured_controls_4f20805d.csv) · [0.8 mm固定／自由](../results/source_receipts/contact_H020_H060_H080_three_measured_grip_paths_and_13_load_extensions_4f20805d.json) · [0.2及0.4 mm固定／同步的双指与三矩](../results/source_receipts/four_measured_253a_held_branches_and_29_additional_loads_4f20805d.json)

## 薄壁第二圈

**第二圈。** 原K12/M8/F15、5°步长，四种握法各从首圈仍持住的返零场续144个驻点。下表RMS按手框架材料面积加权，驱动功按总矩与角步梯形积分。

| 握法 | 两次返零材料RMS差（mm） | 次圈返零每指力（N） | 二维瓣幅比 | 首／次圈驱动功（J） | 次圈谱未定态数 |
|---|---:|---:|---:|---:|---:|
| 固定／自由 | 4.019×10⁻⁶ | .13871 | 1.060678 | .111593／.107511 | 1 |
| 固定／同步 | 3.389×10⁻⁶ | .13872 | 1.060684 | .111667／.107581 | 1 |
| 软指／自由 | 3.038×10⁻⁶ | .12445 | 1.044672 | .093274／.087704 | 0 |
| 软指／同步 | 1.011×10⁻⁵ | .12446／.12445 | 1.044677 | .093623／.088357 | 3 |

四种握法两次返零的活动集各自相同。软指／自由的部分中间角仍有1.67 mm同角差，离散圈功受角步影响。

## 各握法的松手去向

**.2 mm固定／自由返零后释放。** 松腰使K12、K16均回到A附近；K16至A的RMS为1.38×10⁻⁵ mm，825维谱正。

松极留腰时，K16/F15先停在每指.07327 N。加入材料滑移与刚体位姿后连续降能至A；膜能、弯能、接触势、两指力和至A的RMS均为零。此为静力去向。[释放路径](../notes/section11_sources_4f20805d.md#双圈与释放)

.6 mm软指去270°（下极自由）与返90°（同步）的受持幅比均为.34033。两实场松腰后都在极片随体框架内回到A形。松极留腰先停在每指仍承5.963 N的失稳场，最低曲率为−.129529；沿该模态两侧下降，两支均脱指回A形。[两工况的释放场](../notes/section11_measured_comparisons_4f20805d.md#受持与定幅实场补充读数)

[0.8 mm软指同步整圈图](../results/runs/47634156030/extension-1-plot-H080-soft-sync-first-measured-complete-held-cycle/output/H080_soft_sync_145_actual_held_cycle.png) · [145个实际控制及状态标识](../results/runs/47634156030/extension-1-plot-H080-soft-sync-first-measured-complete-held-cycle/output/H080_soft_sync_145_actual_held_controls.csv) · [图与原归档的对应记录](../results/runs/47634156030/extension-1-plot-H080-soft-sync-first-measured-complete-held-cycle/output/actual_held_cycle_figure.json)。图内的壳弹性能取同场膜、弯能之和，总势另含指簧等受持项。三面为求积源上的绝对峰，独立面网仍按各代表点单列。

[两种握法的实际往返图](../results/runs/47639361083/extension-1-plot-H080-both-measured-soft-finger-cycles/output/H080_two_soft_finger_cycles.png) · [下极自由145点数表](../results/runs/47639361083/extension-1-plot-H080-both-measured-soft-finger-cycles/output/H080_soft_free_145_actual_held_controls.csv) · [图、数表及原档对应记录](../results/runs/47639361083/extension-1-plot-H080-both-measured-soft-finger-cycles/output/actual_two_held_cycles_figure.json)。两案各有145个从自然A起步并返回的控制。同一去70°的每指开口力为8.448375 N（同步）和8.447520 N（下极自由）。

**.8 mm软指。** 同步去45°独立场增12相位后每指4.25050 N，弱模态未定。松腰在极片随体框架内距A形1.07×10⁻⁸ mm（RMS），632维谱正；松极留腰幅比1.000014、每指约.000248 N，641维谱有四模态在分辨带内。从A去45°的另一场每指4.25053 N，60°为6.88004 N。70°的合矩为+.28218 N·m，完整往返的合矩绝对峰在去110°，为−.282178625 N·m；90°降至1.10×10⁻⁷ N·m，每指仍承9.98628 N，二维幅比由.92514降至.11041。下极自由去80°至100°每隔5°的上矩依次为+.21082、+.11775、+8.66×10⁻⁸、−.11775、−.21082 N·m，90°每指9.98628 N。同步支完成自己145个控制，返零位置RMS差1.82×10⁻¹⁴ mm，双指力与极片矩归零。两指开口峰约9.98628 N，分别在90°、270°。原5°历史72组去返同角的幅比相同、合矩最大差5.95×10⁻¹⁴ N·m。70°至90°的八个2.5°步也已实核；下极自由支在同一角段的步长比较仍待。[首圈实际载荷与返零](../results/source_receipts/contact_H080_soft_sync_and_H060_fixed_free_measured_held_path_extensions_4f20805d.json) [去100°的方位与载荷](../notes/held_release_stability_and_material_space_checks_4f20805d.md#软指去程跨过直角) [去程至90°](../results/contact_H080_soft_sync_206_accepted_first_return_prefix_4f20805d.json) [受持与释放原读数](../notes/section11_sources_4f20805d.md#三面应变与局部稳定性的原读数)

从A连续去45°和90°的两场分别松手。松腰后两末态幅比.999999998及1.000000169，632向全正。松极后两末态幅比1.00001633及1.000000119，最佳族材料RMS分别6.933×10⁻⁵及2.756×10⁻⁶ mm。45°松极后两指各承.000295／.000299 N，639向在零带、2向为正；90°松极后双指均脱开，整体平移模47.524 mm，6个刚体零模、635向为正。[两母场和四个松手终态](../results/source_receipts/contact_H080_soft_sync_out45_and_out90_measured_destinations_after_two_releases_4f20805d.json)

## 双源受持代表点

下表为两套壳积分核过的受持场。

| 厚度/mm、握法与所在行程 | 允许维数 | 每指开口分力/N | 总矩/N·m | 总势/J | 二维幅比 | 中／外／内峰值应变/% |
|---|---:|---:|---:|---:|---:|---:|
| .2，固定／同步，去270°，细垫罚256 | 632 | .33625 | +7.07×10⁻¹⁶ | .0062426 | .998804 | .00653 / .31553 / .31393 |
| .2，固定／自由，去90°，K24 | 1245 | .33681 | −2.63×10⁻⁹ | .0061873 | .996254 | .03045 / .31197 / .30937 |
| .2，软指／同步，去65°，细垫罚256 | 634 | .38056 | .006810 | .0041843 | 1.134121 | .04178 / .25513 / .27825 |
| .2，软指／自由，去295°，K36加72个局部方向、G5×1024 | 1931 | 0.30097 | −0.007863 | 0.00383753 | 1.272753 | 0.06432 / 0.46988 / 0.43897 |
| .4，固定／同步，返105°，[细指垫、罚256](../results/contact_H040_fixed_sync_return105_actual632_penalty256_received_4f20805d.json) | 632 | 2.84857 | −0.047773 | 0.0426996 | 1.148334 | 0.06450 / 0.58857 / 0.63898 |
| .4，固定／同步，返105°，[632→638同角实场](../results/contact_H040_fixed_sync_return105_two_pad_windows_measured_638_forces_and_peaks_4f20805d.json) | 638 | 2.84567 | −.047257 | .0426753 | 1.147584 | .0647795 / .889224 / .863334 |
| .4，固定／同步，返105°，[638→644同角实场](../results/contact_H040_fixed_sync_return105_measured_644_field_and_two_surface_peaks_4f20805d.json) | 644 | 2.84488 | −.0472055 | .0426680 | 1.147468 | .0647385 / 1.02350 / 1.02115 |
| .4，固定／同步，返105°，[644→650同角实场与独立源](../results/contact_H040_fixed_sync_return105_actual_650_field_two_surface_peaks_and_independent_sources_4f20805d.json) | 650 | 2.84462 / 2.84506 | −.0472006 | .0426674 | 1.147463 | .0647387 / 1.22726 / 1.20597 |
| .4，固定／自由，去75°，M12 | 1821 | 2.58219 | 0.050258 | 0.0408874 | 1.178963 | 0.09964 / 0.58634 / 0.61330 |
| .4，固定／自由，去75°，内面曲率补充 | 1824 | 2.58218724 / 2.58218676 | 0.0502574631 | 0.0408874163 | 1.178962525 | 0.09962468 / 0.58637917 / 0.61523099 |
| .4，软指／同步，去115°，细垫罚256 | 634 | 2.15750 | −.056326 | .0270618 | 1.142158 | .05455 / .42290 / .44869 |
| .4，软指／自由，去270°，G5×2048 | 2435 | 2.20133 | 8.07e−15 | .0423994 | .740303 | .16449 / 1.03882 / 1.03151 |
| .4，软指／自由，返275°，细指垫 | 635 | 2.24061 | −0.021570 | 0.0429103 | 0.818076 | 0.03086 / 0.56544 / 0.55993 |
| .6，固定／自由，[独立去80°](../results/contact_H060_fixed_free_out80_4197_stationary_on_actual_4096_sources_4f20805d.json)，G5×4096 | 4197 | 8.33378 | +.129003 | .1456044 | 1.089456 | .31888 / 1.83397 / 2.12978（源节点） |
| .6，固定／同步，去300°，细指垫、罚256 | 632 | 8.79210 | −0.21562 | 0.0904233 | 1.291988 | 0.15271 / 0.73810 / 0.83911 |
| .6，软指／自由，去270°，细指垫 | 635 | 5.96282 | 7.86e-12 | 0.1153120 | 0.340328 | 0.04089 / 0.68526 / 0.66879 |
| .6，软指／同步，返90°，细指垫 | 634 | 5.96282 | 7.86e-12 | 0.1153120 | 0.340328 | 0.04089 / 0.68526 / 0.66879 |
| .8，固定／自由，去50°，K36细指垫、罚256 | 1857 | 13.06713 | +0.40356 | 0.1016546 | 1.404499 | 0.16769 / 0.82130 / 1.07233 |
| .8，软指／同步，去90° | 634 | 9.98630 | 7.9e-14 | 0.1908203 | 0.110404 | 0.0510 / 0.6515 / 0.6429 |
| .8，固定／同步，返310°，[增36压区方向，G5×2048](../notes/section11_sources_4f20805d.md#固定指距与同步极片返310度的角积分) | 3584 | 13.27162 | −0.40477 | 0.1027337 | 1.396042 | 0.27579 / 1.17418 / 1.62987 |
| .8，固定／同步，返310°，[增12方向，G5×2048](../results/contact_H080_fixed_sync_return310_four_actual_peak_windows_and_face_response_4f20805d.json) | 3596 | 13.27074 / 13.26558 | −0.404365 | 0.1026996 | 1.395924 | 0.26581 / 1.46444 / 1.92632 |
| .8，固定／同步，返310°，[半径窗再加3方向，G5×2048](../results/runs/47698475120/extension-1-publish-original-numerical-documents-of-three-completed-298-readers/output/H080_sync310/return310_common_face_peak_half_radius_comparison.json) | 3599 | 13.270741 / 13.265592 | −0.404364 | 0.102699590 | 1.395924 | 0.265810 / 1.467139 / 1.928997 |

0.8 mm软指／自由去270°。3011维场的两独立源余力为5.13、5.16×10⁻⁶，峰网加密两轴各11/11通过。3017维场每指开力9.64947 N，中面峰.185794%，相对3011分别差.004790%和.16811%。外／内峰为1.59690%／1.43681%，相邻差9.67090%／8.19421%。639维整圈同角开力9.98628 N，至3017局部差3.49%。 [两积分、面网及相邻空间](../results/contact_H080_soft_free_out270_completed_8192_source_and_membrane_space_comparison_4f20805d.json) · [新增六方向后的场与峰](../results/contact_H080_soft_free_out270_3017_membrane_and_two_surface_peak_comparisons_4f20805d.json)

## 首圈角窗与分矩

0.8 mm软指、上下极同步，去70°至90°。5°和2.5°步长的区间峰位置相同。细步在70°的上、下、合矩分别为.140682、.141497、.282178 N·m；90°每指开口力9.98627944 N，合矩4.495×10⁻¹¹ N·m。中面绝峰.062671%在75°，外、内绝峰.651595%／.645481%在90°。幅比在85°至87.5°下降.138581，87.5°场最低曲率+.008692，高于.0002的谱分辨门槛。[细步实场、同角误差及区间峰值](../results/contact_H080_soft_sync_measured_half_steps_on_70_to_90_4f20805d.json)

0.4 mm软指、下极自由从A去至95°的20个受理角点中，65°合矩为+.056342 N·m，90°每指开口2.24737 N、合矩+3.33×10⁻¹⁰ N·m，95°合矩为−.021570 N·m。80°的两独立源余力为5.188×10⁻¹⁰和1.802×10⁻⁹；中、外、内面绝对应变峰为.02985%、.54282%、.54290%。最合适的规定族方位为−57.0638°（模180°），距离.25006 mm；直接取−80°时为2.75094 mm。[本支七个新实场](../results/source_receipts/contact_H040_soft_free_235_measured_first_return_through95_4f20805d.json)

0.6 mm固定／自由从A走到100°。去80°每指8.36691 N、上矩+.12879 N·m；85°开力峰8.38531 N；90°每指8.38329 N。上矩峰仍在去60°，为+.210955 N·m。独立去80°细场与主圈在同角比较，开力、上矩差.3975%、.1645%，另见下节共同网逐量差。 [两点原场与前驱](../results/runs/47658602810/extension-1-read-H060-fixed-free-actual-4131-archive-from-80-degrees/output/H060_fixed_free_4131_from_80_actual_prefix_and_stop.json) · [80°两场及单轴比较](../results/source_receipts/contact_H060_fixed_free_out80_chronological_and_local_source_responses_4f20805d.json) · [17个连续节点](../results/source_receipts/contact_H080_soft_sync_and_H060_fixed_free_measured_held_path_extensions_4f20805d.json) · [三个新增实控](../results/source_receipts/contact_H040_fixed_free_221_original_measured_load_extension_4f20805d.json) · [.6 mm两种卸载](../notes/held_release_stability_and_material_space_checks_4f20805d.md) · [逐角载荷、形状与独立源](../notes/section11_sources_4f20805d.md#真实首圈与固定方位低井的分项读数) 新增95°、100°在同一连续支上，前者每指8.385308924／8.385308932 N、上／合矩−.0710792946 N·m；后者每指8.366907784 N、上／合矩−.1287911352 N·m。100°的膜能.0061000453 J、弯能.1398631674 J、接触势.0001665571 J，合势.1461297698 J，余力7.84005×10⁻¹⁰。105°仍为未受候选。[两节点的真实原场](../results/source_receipts/contact_H060_fixed_free_actual_95_and_100_from_4131_held_path_4f20805d.json)

0.8 mm固定指距去5°–50°，两种极控的开口力与合矩最大差仅.02732%与.04416%。去50°自由下极的上／下矩为+.44773／0 N·m，同步为+.23634／+.21142 N·m；本点仅自由下极已测正谱。软指同步去40°时，.2／.6 mm壳分别最接近−17.49°／−7.17°的参考瓣形。[两极受力分配与形状误差](../notes/section11_sources_4f20805d.md#真实首圈与固定方位低井的分项读数)

**5°至10°。** 16条高阶去程的每指开口力增至4.086–4.184倍，合矩8.041–8.378倍，总势16.027–16.695倍。同角对照F15，5°有4/16种、10°有2/16种三量同时差≤2%。位移空间、指垫积分及罚参数亦有变化。

去10°、两极同步、罚128，.2／.4／.6 mm由固定指距改用每指1 N/mm软簧，开口降7.53／25.08／47.47%，合矩降7.23／24.77／47.02%。.8 mm的罚参数也有变化。[分矩对照](../notes/section11_sources_4f20805d.md#手持力矩与局部应变的离散误差)

## 原F15折点的空间序列

原F15空间的近满幅折点厚度如下，单位为mm，相邻差以细一级为分母。M9已核源积分，厚度仍随周向空间改变。

| 方位 | 材料环及K | M5 | M5的K相邻差 | M7 | M5→M7差 | M9 | M7→M9差 |
|---|---|---:|---:|---:|---:|---:|---:|
| 0° | 自然A | +∞ | — | +∞ | — | +∞ | — |
| 30° | 48环，K81 | .02515955223 | 1.505% | .01693325151 | 48.581% | .01249681751 | 35.501% |
| 45° | 48环，K65 | .01917046937 | 1.398% | .01292159767 | 48.360% | .00958569190 | 34.801% |
| 60° | 48环，K65 | .01629996701 | 1.605% | .01112344817 | 46.537% | .00817852025 | 36.008% |
| 90° | 64环，K65 | .01474230273 | 1.352% | .01006068230 | 46.534% | .00747157455 | 34.653% |

M7→M9的30°、45°折点幅值差<.08%，折点厚度却差约35%。增广24个材料方向后仍有下降方向。

K65/M9增广空间内，90°、.005 mm的局部幅反力极小仍为+7.53033 µN。更薄时，30°、45°、90°在各自厚度的三个定幅截面上均依次测得正、负、正的幅反力。30°、.00365 mm从同一中间场实接鞍、井。K81/M11有5628个物理坐标和5620个定幅截面允许方向。G5的鞍减井膜能为+1.74132753×10⁻⁹ J，弯能为−1.43354677×10⁻⁹ J，净垒3.07780766×10⁻¹⁰ J，占同厚规定族峰值弯能.810187%。两积分源的净垒差.0000223%，M9→M11差30.4091%。[两根实场与有符号分能](../results/source_receipts/a30_K81_M11_connected_well_saddle_and_signed_barrier_4f20805d.json) [三个方位的原幅值、两源反力及60°对照](../notes/section11_sources_4f20805d.md#定幅截面与位移空间的对照)

## 自由方位循环与空间比较

五个峰矩实场的G5瓣幅依次为H150／.1、.2、.4、.8 mm的6.69605、6.70191、6.69514、6.68476 mm，以及D150／.6 mm的5.52809 mm。各场从3009至3045坐标均在原系数下双源驻定。[H150／.1与.8 mm实峰](../results/source_receipts/H010_H080_actual_free_phase_peak_material_comparisons_4f20805d.json)

D150／.6 mm返20°的G5驱动矩+.08599815 N·m，总能.01970391 J（膜.0007617632 J、弯.01894214 J），中、外、内面绝峰.0746483%、.451174%、.423049%。积分源与位移空间各九项均过2%，最大相对差分别为.0051381%与1.686×10⁻⁷%。[同场来源与九项误差](../results/source_receipts/D150_actual_free_phase_torque_peak_material_comparison_4f20805d.json)

H150/.2 mm的2.5°去程第64点（160°）在放开幅值、固定方位下达到本圈驱动矩绝峰。G5实值为幅6.701910 mm、矩−.00338150143 N·m、总能.000778707296 J（膜.0000118479942 J，弯.000766859302 J）；中／外／内绝峰为.0237569%／.1251032%／.1168869%。加入36个材料方向后，3038个允许方向已双源驻定，原系数保持；两源与空间九项各过2%。[原场及全部误差](../results/source_receipts/H020_actual_free_phase_torque_peak_material_comparison_4f20805d.json)

H150/.4 mm同为去160°峰，接自157.5°实场。G5幅6.69514439 mm，驱动矩−.02640734 N·m，总能.00606496960 J（膜.00015287740 J，弯.00591209220 J），中／外／内绝峰.0442740%／.252006%／.235802%。3009→3045坐标的九项空间及同场两源比较都过，最大相对差分别为3.06×10⁻⁷%与.0070974%。[同角逐项误差与前驱](../results/source_receipts/H040_actual_free_phase_torque_peak_material_comparison_4f20805d.json)

H150/.1去程5°，K57→W1的膜能、中面及外面峰仍差25.67%、57.12%、4.44%。[经向与相位细节](../notes/section11_measured_comparisons_4f20805d.md#逐场读数补充)

H150各厚度由自己的自然A按5°步顺序加载，材料相位字典也是5°。表中物量均取该行最后一个双源驻点。

| 壁厚/mm | 实测历程 | 瓣幅/mm（初始幅比） | 总能/mJ | 驱动矩/mN·m | 两面绝对峰/% | 下一控制的实测情况 |
|---:|---:|---:|---:|---:|---:|---|
| .1 | 0°→180°→0°，73点 | 8.97743（100.000040%） | 1.21×10⁻¹³ | −8.75×10⁻¹³ | 8.29×10⁻⁸ | 返0°两源余力均3.75×10⁻⁷ |
| .2 | 0°→180°→0°，73点 | 8.97742（99.99999%） | 8.95×10⁻¹⁴ | 4.39×10⁻¹³ | 6.55×10⁻⁸ | 返0°两源余力1.7395×10⁻⁷ |
| .4 | 0°→180°→0°，73点 | 8.97742（99.99998%） | 8.11×10⁻¹² | −2.83×10⁻¹¹ | 7.36×10⁻⁷ | 返0°两源余力均1.027×10⁻⁶ |
| .8 | 0°→180°→0°，73点 | 8.97742（99.99999995%） | 1.03×10⁻¹⁴ | −5.01×10⁻¹⁴ | 1.31×10⁻⁷ | 返0°两源余力均4.27×10⁻⁸ |

同一H150几何、F5材料空间与5°方位步下，五个壁厚均已完成0°→180°→0°。从.1增至.8 mm，峰值壳能由.00021565增至.101908 J（472.56倍），峰值驱动矩由.00042815增至.202390 N·m（472.70倍）。同角同程的归一瓣幅 $C/C_0$ 最多相差1.1167个百分点（去170°）；仅取.2–.8 mm，峰能和峰矩增至59.84／59.85倍，幅比最多差.3330个百分点（去15°）。[五厚度73个同角截面](../results/source_receipts/H150_five_completed_thickness_cycles_4f20805d.json) · [六种试件的完整瓣幅、能量、矩与应变曲线](../notes/actual_phase_history_figures_4f20805d.md#完整往返曲线)

六组各有73个同程粗细角步对照。H150/.1、.2、.4、.8 mm及D150/.6 mm的三项能量和四项应变峰，在72个非零参照下均满足2%；H150/.6 mm的近零平台例外与绝对差另列。细步六组的净圈功绝对值为7.46×10⁻¹⁰至1.21×10⁻⁷ J；D150在135°仍有可量的去返差。[角步与去返逐量比较](../notes/free_phase_loading_step_and_return_comparisons_4f20805d.md)

.1和.2 mm各自45°的3002维固定S截面正定。五厚度共同测过的5°–25°内，驱动矩均在20°最大，25°的幅比61.79%–62.29%。[各厚度与前驱](../notes/section11_measured_comparisons_4f20805d.md#自由方位加载与返回)

H150/.1去5°的两原场连线扩维后，双源驻点九项响应较W2差<.469%，与原F5的膜能差4.627%。在30°联合场固定方位、放松幅值，3728维全谱两源均正，最低约.000374072；撤去方位约束时相位反力为+.03892787 N。原3009至联合场的膜能、内峰差5.764%、4.110%；后文3999→4035六主量已过。[完整切线与两空间原值](../notes/section11_sources_4f20805d.md#真实首圈与固定方位低井的分项读数)

## 受持角窗的分项读数

0.2、0.6和0.8 mm松手的母场与归宿见[各握法的松手去向](#各握法的松手去向)。0.8 mm软指／同步的完整圈有37对相隔180°的实测点，幅比、分能和三面源点峰逐值相等。两指互换后的开口力与合矩最大绝差为5.34×10⁻¹² N与1.30×10⁻¹³ N·m。独立三场的接触活动集也一致。 [两步长的逐角对照](../results/contact_H080_soft_sync_measured_half_steps_on_70_to_90_4f20805d.json) · [四个实测释放终态](../results/source_receipts/contact_H080_soft_sync_out45_and_out90_measured_destinations_after_two_releases_4f20805d.json) · [半转及换指的原场核对](../results/source_receipts/contact_H080_soft_sync_three_measured_half_turn_contact_comparisons_4f20805d.json) · [各次卸载的母场与谱](held_and_free_shell_measurement_tables_4f20805d.md#各握法的松手去向)

0.2 mm软指／自由去295°，1931维、2048角点驻场每指.300971 N、上矩−.00786272 N·m。48×512中／外／内峰为.064303%／.469494%／.438758%。同一场G5×4096余力2.05890×10⁻⁵，超过2×10⁻⁵。 [同场4096积分及三面峰](../results/contact_H020_soft_free295_completed_4096_gradient_and_measured_face_peaks_4f20805d.json)

0.4 mm固定／同步返105°，632→638的三峰差.426%、33.811%、25.986%，接触罚能差15.921%。638→644后每指力差.02790%，上／下／合矩差.10551%／.11205%／.10838%，中面差.06330%，总势与接触罚能差.0171%／.8341%。外、内新峰跨过1%筛线，各差13.12%、15.45%。各级原值和力矩见上方双源代表点表。 [固定同步同角增六方向的场和峰位](../results/contact_H040_fixed_sync_return105_two_pad_windows_measured_638_forces_and_peaks_4f20805d.json) · [644方向同网峰位与分项变化](../results/contact_H040_fixed_sync_return105_measured_644_field_and_two_surface_peaks_4f20805d.json) 644→650的中面相邻差.000437%，两表面各16.6024%／15.3250%。同一650场G3/512、G5/256实际余力3.71788×10⁻⁴／1.66226，各自越过2×10⁻⁵。

0.8 mm固定／自由去50°，K32→36的开力与上矩差.364%／.247%。中面绝峰在1857→1863→1866个允许方向间为.16769%／.17339%／.178806%，两次差3.29105%／3.02684%。随后同一实际控制的1869场，两指13.062996／13.062651 N，上／下／合矩+.40698465／0／+.40698465 N·m，载荷最后一差≤.00492%。G5/512的膜能.0083068593 J、弯能.0929884101 J、壳能.1012952693 J；该场同48×512及局部重搜的中／外／内峰为.35148594%／.82233105%／1.07271088%，空间差49.12856%／.014098%／.000239%。中面峰尚未过门。G5/512和G3/512投影余力为2.41255×10⁻⁷和3.80290×10⁻⁶；G5/256余力.0531742仍失败，其源点中面峰差7.63264%。原积分点中面绝峰.184017%也不能替代独立面网及热点重搜的.351486%。第297批实际1024源已重驻并由第306批取回：旧场与新源仍不共同驻定，源差及新中面详见本页后文。[原半径窗](../results/contact_H080_fixed_free_out50_half_radius_membrane_field_after_K36_4f20805d.json) · [原四分之一窗与同网比较](../results/runs/47664098992/extension-2-contact-H080-fixed-free50-quarter-radius-after-source-freeze/output/out50_quarter_radius_membrane_comparison.json) · [同场两独立源](../results/runs/47664098992/extension-2-contact-H080-fixed-free50-quarter-radius-after-source-freeze/output/peak_field/terminal.json)

0.6 mm固定／自由去80°，同4096角点空间加密后，开力、上矩差.0283%、.5610%；中／外／内峰差2.049%／1.738%／1.166%。4197允许方向的同场G5/4096与G5/8192的24项工程量最大相对差.0021731%，余力分别为1.868394×10⁻⁵、2.001394×10⁻⁵。96×512网格的中面绝峰.31886288%、外面压峰1.83389116%、内面拉峰2.12986181%；外／内面von Mises应力34.9424／38.7663 MPa。[去80°两源与两面读数](../results/contact_H060_fixed_free_out80_completed_4197_source8192_and_actual_face_peaks_4f20805d.json) 0.8 mm固定／同步返310°的旧3584→3596三面峰差为3.75527%／19.82055%／15.38944%。新增3599场在同G5/2048及96×512面网与3596实比，三面差降到.000106724%／.18412185%／.13882377%，接触罚能差.00493287%，均过2%。新场余力4.44178×10⁻⁸；源积分点与独立面网取峰最大差.005781%。旧合格双源梯度属于3584场。现3599场的G5/4096完整梯度已测，三能三峰源差均过，但余力2.7901276×10⁻⁴未过；原流程止于此，G3/2048尚未在该场积分。[新完整源](../results/source_receipts/H080_same_field_material_sources_after_301_and_306_and_308_stop_4f20805d.json)。[新场和同网相邻量](../results/runs/47698475120/extension-1-publish-original-numerical-documents-of-three-completed-298-readers/output/H080_sync310/return310_common_face_peak_half_radius_comparison.json) · [新旧梯度的实际归属](../results/runs/47698475120/extension-1-publish-original-numerical-documents-of-three-completed-298-readers/output/H080_sync310/actual_3599_field_and_source_members.json)。 [同角两场](../results/source_receipts/contact_H060_fixed_free_out80_chronological_and_local_source_responses_4f20805d.json) · [同场终谱](../results/contact_H080_fixed_sync_return310_measured_seven_row_3584_spectrum_4f20805d.json) · [各工况的网格、接触与罚参数](section11_sources_4f20805d.md#手持力矩与局部应变的离散误差)

0.8 mm软指／自由去270°的3011维场在2999→3011时，中／外／内面峰差3.868%／1.936%／.543%；3017维的实测值和不同空间的整圈比较见[双源受持代表点](#双源受持代表点)。 [同场独立角源与面峰](../results/contact_H080_soft_free_out270_completed_8192_source_and_membrane_space_comparison_4f20805d.json)

## 近满瓣折点与固定弦

向正幅扰动，双零端在0°、30°降能，在60°、90°升能；H150/.6 mm在45°有局部极小邻域；保持方位、放开幅值时的极小位置与严格零幅的偏移尚未分清。撤去两谐波约束后六场均可降能。固定30°的低幅驻点 $C/C_0=.481010$–$.484018$，到各自零端须升.047490–22.6777 mJ。六种试件均已在各自实算空间测得受控局部极小：四个F5场（H150/.2、.4、.8及D150/.6），另有H150/.1的3735坐标联合场、H150/.6的M11/L3场。固定方位的正切线与撤去方位后的相位反力分列。[逐场控制、维数和端点反力](section11_sources_4f20805d.md#零幅与固定方位低幅)

原F15空间中，M5→M7的四个非零角折点厚度差46.5%–48.6%，M7→M9仍差34.7%–36.0%。30°、45°两级折点幅值差虽小于.08%，厚度仍差约35%。增广24个材料方向后原场仍有下降方向。[原折点序列及定幅反力](held_and_free_shell_measurement_tables_4f20805d.md#原f15折点的空间序列)

30° K81/M9、45°与90° M11，三个薄侧截面均测得正／负／正幅反力，厚侧局部反力谷均为正。30° M9的两翼C=6.208585／7.061624 mm，刚度为负／正；45° M11两翼C=6.86058／7.49635 mm，薄侧三截面18项、厚侧六项跨源通过。30°折点M9→M11的厚度／幅相邻差为3.69249%／.86427%；总／膜／弯能差9.1446%／2.4177%／10.3032%，中／外／内峰差4.9257%／6.1990%／5.1838%。工程厚.1–.8 mm为90° M11折点厚的43.9–350.9倍。 [两侧双源实测](../results/source_receipts/a45_M11_both_measured_neighbor_walls_and_three_thin_sections_4f20805d.json) · [两侧实测](../results/source_receipts/a90_M11_measured_two_neighbor_walls_and_local_fold_4f20805d.json) · [两积分中心及原切线](../results/source_receipts/a30_M11_measured_fold_and_a90_M13_second_thickness_minimum_and_saddle_source_4f20805d.json) · [同支两翼与厚侧原场](../results/source_receipts/a30_K81_measured_thin_upper_flank_and_both_neighbor_walls_4f20805d.json) · [30°折点与45°厚侧](../results/source_receipts/a30_K81_first_measured_fold_and_a45_M11_positive_neighbor_wall_4f20805d.json) · [两侧反力、分辨区间与原据](held_release_stability_and_material_space_checks_4f20805d.md#有限空间折点与同厚能垒)

30° K81/M13的G3及G5完整实场给出 $h_c=.004234334517$ mm、$C=6.551601060$ mm，分别328/328、556/556块。M11→M13的厚度／幅差为.5934148%／.01767435%；G5总／膜／弯能差1.527878%／.153152%／1.760846%，中／外／内峰差1.146097%／1.199412%／.714159%。八量在两个规则下均过。G5幅反力9.90373×10⁻¹¹ N、松弛径向刚度5.01251×10⁻¹¹ N/mm，固定截面最小特征值4.33448×10⁻⁵，折点横截条件按原有限精度分辨。两源同(h,C)的三能三面真实差最大为中面.0346713%；厚度局部分辨区间.004233642773–.004235026261 mm。[完整双源中心、切线与相邻八量](../results/runs/47698475120/extension-1-read-a30-K81-M13-actual-fold-after-continuing-its-G5-material-source/output/actual_K81_M13_fold_after_G5_continuation.json)

60°固定原弦系数.1682177821，M9→M11双源折点厚.002537559→.002562895348 mm，幅7.496610→7.334679 mm，厚度差.98859%，幅差2.20774%。M11线性厚度分辨区间为.00256242719–.00256336351 mm。总／膜／弯能相邻差1.8014%／6.9327%／1.0531%，中／外／内峰差6.9171%／4.1929%／.2512%。减厚1%两翼见下文。M11同支井鞍能垒见[分能与归一化表](#60m11同支能垒的分能与归一化)。旧大矩阵相消法的两场曲率未分辨；后继原方向直接积分已在折点／井／鞍分辨正曲率，有限放弦折点与同厚井鞍已受理，见后续对照。90° M13双厚实井鞍结果见后文。 [M9两侧实场](../results/source_receipts/a60_M9_measured_neighbor_walls_and_connected_thinner_flanks_4f20805d.json) · [60°两套折点场与逐量比较](../results/source_receipts/a60_M11_measured_affine_fold_and_a30_M11_two_saddle_sections_4f20805d.json) · [厚侧原值与两套积分](../results/source_receipts/a60_M9_actual_positive_reaction_at_101_wall_4f20805d.json) · [固定弦中心及源区间](../results/source_receipts/a60_M9_first_two_source_fold_and_a30_M11_measured_connected_sections_4f20805d.json) · [真实井鞍及源链](../results/source_receipts/a60_M11_connected_affine_well_saddle_and_measured_barrier_4f20805d.json) · [已重驻的井及鞍侧原场](../results/source_receipts/a60_M11_measured_affine_minimum_and_current_saddle_section_4f20805d.json) · [原井鞍的新增方向虚功](../results/source_receipts/a60_M11_measured_virtual_work_at_the_two_affine_M9_roots_4f20805d.json) · [同场几何与消元误差](../results/source_receipts/a60_actual_high_precision_polar_and_positive_weight_chord_response_4f20805d.json) · [同场八约束消元](../results/source_receipts/a60_filtered_chord_response_at_actual_middle_well_and_saddle_4f20805d.json) · [弦的分辨范围与实截面](section11_sources_4f20805d.md#三面应变与局部稳定性的原读数) · [完成的薄侧井鞍与两厚对比](../results/source_receipts/a90_M13_two_positive_thicknesses_actual_connected_barriers_and_normalized_change_4f20805d.json) · [原母场到第二厚度的连接及完成量](../results/source_receipts/a30_M11_measured_fold_and_a90_M13_second_thickness_minimum_and_saddle_source_4f20805d.json)

## 定幅端点及半幅窗

相邻空间从2985到3045坐标，固定每个原场自己的方位与幅值。下表三面应变均为细级G5积分点绝对峰，占比单位为%。两积分源比较的24项三能三峰全部通过，每个积分源单独比较两位移空间均通过22/24项。

| H150厚度/mm | 方位、第几控制 | 实际幅值/mm | 总能 / 膜能 / 弯能（J） | 中 / 外 / 内面峰（%） | 中面相邻差 |
|---:|---|---:|---|---|---:|
| .4 | 30°，0 | 8.97742 | .01448884 / .000357258 / .01413158 | .064001 / .346294 / .338419 | .68546% |
| .4 | 30°，3 | 7.85524 | .01263555 / .000301284 / .01233427 | .062179 / .326781 / .320039 | 8.19476% |
| .8 | 30°，0 | 8.97742 | .11084301 / .00435789 / .10648512 | .125429 / .669139 / .701709 | 5.12492% |
| .8 | 45°，0 | 8.97742 | .20469492 / .00750617 / .19718875 | .172654 / .920712 / .980417 | .10043% |

上表的中面相邻差均取2985→3045。在.4 mm、30°第3控制和.8 mm、30°满幅另补3009坐标，分别校正18、19步；3009→3045的两场三能三峰12/12通过，中面峰分别差.0013494%、.0059167%。[三个空间同角比较](../results/source_receipts/H040_H080_two_measured_30_degree_intermediate_surface_peaks_4f20805d.json) [原同场受力与两空间十二量](../results/source_receipts/H040_H080_four_measured_fixed_amplitude_fields_and_their_spatial_comparisons_4f20805d.json)

H150/.6 mm的45°固定双零面，规范F5实场 $C=4.86×10^{-18}$、$S=5.33×10^{-15}$ mm，G3/G5固定面投影余力二范数均约8.154×10⁻⁶。G5沿可行正幅方向的反力在0°、30°、45°、60°、90°分别为−8.75737、−4.37869、−1.391×10⁻⁶、+4.37868、+8.75737 N。45°保持方位的3002维切线最低曲率+.00964795，放松后幅刚度+1.008449 N/mm；G3、G5的放松反力约−1.6×10⁻¹⁴与−2.27×10⁻¹⁴ N。F15→F5总能、膜能、弯能及中／外／内／跨面峰差为.0003711%、.0036249%、.0005059%、.491404%、.286306%、.0012555%、.286306%。[双源、反力及约束](../results/source_receipts/four_actual_zero_amplitude_faces_legacy_and_canonical_45deg_4f20805d.json)

**H150定幅实场。** 各厚度五条原25点路径都接至各自零端，材料配准RMS最大1.70×10⁻⁷ mm。0.1 mm去0°早段膜能峰由粗级第5控移到精化已测第6控；第8控3009→3045的三能三峰6/6过，膜能1.174741 µJ，低于零端1.456572 µJ。30°第4／5控的3045场膜能2.189146／2.249196 µJ，中面峰.01748467%／.01745177%；跨源12/12过，2985→3045两点各仅3/6过，膜能／中面／外面差36.825%／38.179%／2.596%和34.605%／37.353%／2.539%。第11／13控中间级3009→3045的六主量12/12过，最大差.0014673%／.0004878%；第11控近零S绝差4.441×10⁻¹⁵ mm。满幅第53步两轴各6/6过。45°满幅、第四控2985→3045两场共9/12过，60°同两控亦9/12过；前者中面差7.80009%／28.58359%、第四控膜能差27.60560%；其两个3009场原第80步仅G3完整，该记录为历史，[原步与81步细场](../results/source_receipts/H010_fixed45_two_actual_intermediate_iterates_and_the_stationary_fine_fields_4f20805d.json)。后者中面差6.95239%／32.44829%、第四控膜能差21.04598%，两个3009中间场原第80步完成G3，记录的旧停点保留。[60°两处原80步中间场](../results/source_receipts/H010_fixed60_two_actual_intermediate_iterates_and_the_stationary_fine_fields_4f20805d.json)。实际续后，45°第81／81步、60°第82／81步均双源驻定，四场24个主量的源与3009→3045空间比较全部通过，最大空间差依次为.0154083%／.00183772%／.00196146%／.02288155%。[四个续后实场及逐量比较](../results/source_receipts/H010_fixed45_and_fixed60_four_measured_intermediate_controls_4f20805d.json)。0.2 mm 30°满幅U=.00185705114 J，三能三峰过，相位反力／矩各差2.898918%；第4／11控三层结果见[关键窗口](#全圈与关键窗口的逐级比较)。 [两个实场与分项峰值](../results/source_receipts/H010_fixed30_two_measured_interior_component_peaks_at_controls_four_and_five_4f20805d.json) · [两点中间级与全部比较](../results/source_receipts/H010_fixed30_actual_intermediate_i11_i13_material_comparisons_4f20805d.json) · [满幅原场、双源和真实迭代](../results/source_receipts/H010_fixed30_full_amplitude_at_its_measured_fifty_third_iterate_4f20805d.json) · [原场、分能及16项相邻对照](../results/source_receipts/H020_fixed0_two_actual_terminal_material_comparisons_4f20805d.json) · [两邻点原读数](../results/runs/47588027423/extension-1-H020-30-fixed-curve-actual-fields-own-3045-material-space/output/H020_30_actual_fixed_curve_material_comparison.json) · [实际满幅与空间差](../results/source_receipts/H020_fixed30_full_amplitude_at_the_stationary_3045_field_4f20805d.json) · [满幅和半幅能量、相邻幅反力](section11_sources_4f20805d.md#原定幅曲线的能量和反力) · [十点三层及逐量差](../results/source_receipts/H010_fixed_zero_ten_measured_material_controls_at_three_displacement_levels_4f20805d.json) · [第8控制的同场量与原空间差](../results/source_receipts/H010_fixed0_eighth_actual_membrane_control_and_remaining_spatial_errors_4f20805d.json) · [第8控制三层对照](../results/source_receipts/H010_fixed0_eighth_control_at_the_three_measured_material_levels_4f20805d.json) · [两处双源驻点](../results/source_receipts/H010_fixed45_full_amplitude_and_fourth_control_at_the_measured_3045_fields_4f20805d.json) · [0°和45°的13点与两源](../results/source_receipts/H010_measured_fixed_zero_and_45_degree_controls_4f20805d.json) · [逐项差值CSV](../results/H010_measured_fixed_zero_and_45_degree_controls_4f20805d.csv) · [两个实场与第3控制源进度](../results/source_receipts/H010_fixed60_two_measured_peak_fields_and_third_control_partial_source_4f20805d.json) · [六个原场、已存状态与半幅来源](../results/source_receipts/H010_fixed60_six_measured_material_inputs_and_saved_corrector_fields_4f20805d.json)

.1 mm、45°的第0、3、4、5控制和60°的第0、2、3、4控制共记录579个接受步，每步保留三个Hessian向量积、步长均为1。能量逐步下降，其中203步投影余力二范数上升；这次原搜索结束时，八场G3最大分量均高于2×10⁻⁵。[八场原始力与搜索记录](../results/source_receipts/H010_fixed45_and_60_eight_measured_saved_forces_and_accepted_search_steps_4f20805d.json)

0.1 mm、90°零端3045坐标双源驻定，余力均1.8190×10⁻⁵。G5总／膜／弯能.000215648223／.00000145655537／.000214191668 J，三能三峰两轴各6/6过。60°与90°两支的第23控制各自接到同一零端；60°末场和该90°细场的六主量最大差为中面.215322%。这个交叉比较保留60°自身的空间归属。 [两处实场与第3控制原游标](../results/source_receipts/H010_fixed90_full_and_fourth_actual_fields_and_third_partial_source_4f20805d.json) · [原零端、起始五个选控及半幅](../results/source_receipts/H010_fixed90_actual_zero_endpoint_and_five_saved_material_fields_4f20805d.json)

### 两处新接收的定幅端点

两场均为各自H150自然壳、3045个坐标及3037个允许方向的实际驻点；G3/G5完整积分分别含328/556块。能量单位J，应变以百分数列出。三能与三面峰各自通过双源6/6及原2985→3045空间6/6的2%比较。

| 试件与控制 | C (mm) | 总能 | 膜能 | 弯能 | 中面峰 (%) | 外面峰 (%) | 内面峰 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| [.1 mm，30°满幅](../results/source_receipts/H010_fixed30_full_amplitude_at_its_measured_fifty_third_iterate_4f20805d.json) | 8.97742221 | .0002351128574 | .000001511370421 | .0002336014870 | .0152399988 | .0860283408 | .0836970128 |
| [.2 mm，60°零幅](../results/source_receipts/H020_fixed60_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d.json) | 0 | .001702985420 | .00002117129976 | .001681814120 | .0267587922 | .1818334676 | .1674484766 |
| [.2 mm，90°零幅](../results/source_receipts/H020_fixed90_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d.json) | 0 | .001702985420 | .00002117135769 | .001681814062 | .0267587191 | .1818334998 | .1674482620 |
| [.2 mm，60°满幅](../results/source_receipts/H020_fixed60_full_amplitude_at_the_measured_eighty_first_material_field_4f20805d.json) | 8.97742221 | .004815172742 | .00006217861116 | .004752994131 | .0490253805 | .296700364 | .279793061 |
| [.2 mm，30°第4控制](../results/source_receipts/H020_fixed30_fourth_control_measured_membrane_energy_and_middle_surface_peak_4f20805d.json) | 7.48118517 | .001557097289 | .00002063731493 | .001536459974 | .0318167519 | .160950307 | .156858631 |

第一场沿实际第19步续至第53步，两个源余力∞为1.97954016×10⁻⁵、1.97954052×10⁻⁵；幅反力+.0319931575 N，矩+.000735005704 N·m。三能三峰最大空间差为中面1.47767%，相位反力及矩各有4.59186%空间差。第二场校正6步，幅反力+.168389656 N，最大空间差为中面.219876%；接近零的S及矩空间绝差为8.88×10⁻¹⁶ mm、2.99×10⁻¹⁹ N·m。第三场由保存的第80步续到第81步，G3、G5余力∞为1.91774×10⁻⁵、1.91773×10⁻⁵。两源12项全过。2985→3045的G5主量5/6过，中面峰差7.24254%。其余空间超项为相位反力／矩各3.34079%和近零S的8.88×10⁻¹⁵ mm绝差。第四场校正22步。两源余力∞为1.95517×10⁻⁵、1.95514×10⁻⁵，十二项积分量均过。2985→3045的六主量中，膜能差7.65109%、中面峰差20.51288%，总能、弯能、内外面峰已过。

**.2 mm、45°零幅。** 本角原第23控制通至自己的零端，增到3045坐标后校正6步。G3/G5余力∞为1.44836×10⁻⁵／1.44851×10⁻⁵。G5总／膜／弯能为.001702985420／.00002117130245／.001681814118 J，中／外／内绝峰为.02675875%／.18183371%／.16744845%。三能三峰双源与空间各6/6通过，最大差分别.15349%、.22002%。幅反力由−1.92327×10⁻⁶变为−3.79534×10⁻⁷ N，空间相对差406.74%。满幅由第80步续至第81步，G5总／膜／弯能为.003422243164／.000043740216／.003378502948 J，中／外／内绝峰为.0420650%／.2449360%／.2306864%。六项双源均过，2985→3045空间五项过，中面峰差8.18358%；相位反力与矩各差3.43540%，近零S绝差3.55×10⁻¹⁵ mm。半幅沿用已受理场。[满幅第81步与两个积分源](../results/source_receipts/H020_fixed45_full_amplitude_at_the_measured_eighty_first_material_field_4f20805d.json) · [零端、原母场与满幅游标](../results/source_receipts/H020_fixed45_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d.json)

0.1 mm、60°与90°的第23控制各接到同一零幅场，登记位移RMS分别为1.61510×10⁻⁷、1.69061×10⁻⁷ mm。60°原零幅端与90°细场的六主量最大差.215322%（中面峰），沿用这些工程量；60°未另求3045坐标的零幅驻点。[两条实路径及六量逐项核对](../results/source_receipts/H010_fixed60_zero_endpoint_from_measured_terminal_connections_and_the_90_degree_fine_field_4f20805d.json)

**H150、0.6 mm，第244批旧状态。** 45°满幅第61步驻定，G5总／膜／弯能.08808689／.00282779／.08525910 J，中／外／内峰.131250%／.717115%／.697795%。跨源6/6过，空间5/6过，中面差2.60717%。60°满幅保存第80步G3场，90°保存两规则初场。五条原定幅支各25控，零端能.04388293 J。30°固定幅第11／12／13控制的G5幅反力为+.596547／+.170219／−.245807 N，两区间能量割线斜率为+.382484／−.0386123 N。满幅的粗相邻中面峰曾差2.81317%，下一空间见下。联合双零端第162步G3余力2.213×10⁻⁵；同控已驻的规范场另有双源读数。 [三个满幅逐项原值与终态](../results/source_receipts/H060_fixed45_measured_full_amplitude_and_60_90_original_source_states_4f20805d.json) · [第162步实际系数和余力](../results/runs/47618942986/extension-1-H060-common-zero-from-actual-iteration82-signed-source-and-BFGS/output/fields/i24/progress.json) · [共同零端原迭代](../results/runs/47615756103/extension-1-read-H060-common-zero-and-a30-K81-two-actual-neighbor-walls/output/H060_zero/H060_common_zero_original_measured_state_and_source_progress.json) · [原场及谷邻起点](../results/source_receipts/H060_fixed30_twenty_three_actual_embedded_sources_and_two_valley_iterates_4f20805d.json) · [第11控制完整源](../results/source_receipts/H060_fixed30_completed_upper_valley_neighbor_and_three_measured_energy_samples_4f20805d.json) · [满幅、谷邻实场与源进度](../results/source_receipts/H060_fixed30_full_amplitude_and_two_measured_valley_flanks_4f20805d.json)

同一30°满幅从3009增至3045坐标后校正一步，双源余力均为1.57104×10⁻⁵。G5的总／膜／弯能为.04775636／.00160750／.04614886 J，中／外／内绝峰为.09708588%／.50552764%／.50512020%，力矩.14987627 N·m。三能三峰的双源及相邻空间均为6/6，中面峰相邻差.00871154%。近零S的相对差16.67%，绝差8.88×10⁻¹⁶ mm。[三层满幅实测](../results/source_receipts/H060_fixed30_full_amplitude_three_measured_material_spaces_4f20805d.json)

H150五厚的25个半幅场均已在同场两源驻定。.1 mm由2985增至3009坐标时仅37/60项过2%，五角膜能差2.98%–11.64%、中面峰差9.30%–32.15%；再增36方向，五角的相邻60项全过。.2 mm五个角及.4、.6 mm的0°在这一级的分面峰均过；.2 mm四个非零角的48项、.6 mm零角的12项相邻响应全过。.8 mm原一级超门的0°外面、90°中面在新增36方向后均过，近零约束量按绝对差另列。[新增36方向的逐厚实测](held_release_stability_and_material_space_checks_4f20805d.md#固定半幅增加材料方向) · [逐角两级数值、近零量与原件](section11_sources_4f20805d.md#五个半幅截面的材料加密)

**D150、0.6 mm。** 原L2/M5/F15的五支各25点，$C_0=7.422534$ mm。末态均接至独立零端.04330798 J，RMS<2.08×10⁻⁸ mm。0°升能；30°从满幅.04712176 J降至半幅.03368850 J，邻段幅反力+.20935→−.28803 N，自由低井至零端升能.00963299 J。45°、60°、90°随减幅降能；五个半幅场的两源60项均过，2985→3009坐标时49/60项过，0°外面／跨面峰与90°中面峰差2.145%、2.438%。这两个控制各再加36方向，原场无须位移校正。3009→3045的24个G5工程量及同场两源的24项均过；0°外面绝峰.402315%、90°中面绝峰.157897%。[各角场和逐量误差](../results/source_receipts/D150_zero_and_ninety_half_fields_in_the_measured_3045_material_space_4f20805d.json) .00963299 J为本厚度30°低井至受控零端升能；125个定幅场未单独给出井鞍逃逸垒。[五个半幅与相邻误差](held_release_stability_and_material_space_checks_4f20805d.md#固定半幅增加材料方向) · [定幅能量](section11_sources_4f20805d.md#定幅能量) D150的四个非零方位满幅场（各C=7.422534 mm）在3045坐标分别校正19／42／56／40步，G5总能.04711358／.08696372／.12246555／.15492324 J。三项能量与三面峰在两源比较24/24过，在原2985→3045材料空间22/24过；30°、60°中面峰分别差5.28495%、2.68251%。[每场两源、原场与逐项误差](../results/source_receipts/D150_four_measured_full_amplitude_material_fields_at_30_45_60_90_degrees_4f20805d.json)

## 0.8 mm两种软指握法的完整往返

下极自由与两极同步各有145个从自然A起步的实测5°控制。下极自由时，上极独自承担驱动矩，去70°达到+.28220655 N·m；同步时去70°上、下极分别承担+.140682、+.141497 N·m，全圈合矩绝对峰在去110°，为−.28217862 N·m。两种握法的开口力峰均约每指9.98628 N。下极自由的主圈去105°中面源点绝峰为.06268984%，去90°外／内源点峰为.65159491%／.64548094%。其72对去返同角的幅比、膜弯分能和三层源点峰逐项相同，开口力、合矩最大绝差为5.04×10⁻¹² N、1.20×10⁻¹³ N·m。返零时场系数和两指位移回到起点。[下极自由实圈及峰位](../results/source_receipts/contact_H080_soft_free_measured_chronological_path_extension_4f20805d.json) · [16种握法五项载荷](../results/source_receipts/sixteen_grip_load_bounds_with_actual_525_controls_4f20805d.json)

同为下极自由、去270°，主圈与独立局部细场分别测得幅比.110408与.089391、每指9.98628与9.64993 N，开口力差为细场的3.48548%。用同一48×512面网读两场，中／外／内绝峰从.051026%／.651537%／.642923%变为.185481%／1.442462%／1.319076%。局部2999→3011个允许方向的三峰相邻差为3.868%／1.936%／.543%。[两场的原读数和比较口径](../results/source_receipts/contact_H080_soft_free_measured_chronological_path_extension_4f20805d.json)

三条首程新增13个控制。.6 mm软指同步去至110°，在90°每指5.962824 N，合矩绝对峰仍在70°，为+.160957 N·m。.8 mm固定指距、下极自由去至65°，每指20.71916 N，合矩绝对峰在60°，为+.518117 N·m。.2 mm软指同步去至80°，开口力峰在65°，为每指.380374 N，合矩峰仍在55°，为+.007202 N·m。[三个前缀及未受理的下一控制](../results/source_receipts/contact_H020_H060_H080_three_measured_grip_paths_and_13_load_extensions_4f20805d.json)

.6 mm软指同步去90°的二阶投影幅比为.340328，赤道半径的二阶幅比为.340473。最优方位为−89.999814°（模180°），最佳族和规定−90°族的位置RMS均为2.540613 mm。48×512网格的中／外／内应变绝峰为.040892%／.685261%／.668794%。从同一85°场经87.5°到90°，幅比.340327558，同角粗步为.340327555。细步每指5.962824137 N，三层峰与粗步的最大相对差8.49×10⁻⁶%。细步上／下／合矩为7.57×10⁻⁹／1.08×10⁻⁸／1.84×10⁻⁸ N·m，对粗步绝差分别1.56×10⁻⁷／2.22×10⁻⁷／3.79×10⁻⁷ N·m。[同一85°父场的两步与90°源](../results/source_receipts/contact_H060_soft_sync_90_two_actual_half_steps_and_common_control_response_4f20805d.json) [90°受持实场与双源读数](../results/source_receipts/contact_H020_H060_H080_three_measured_grip_paths_and_13_load_extensions_4f20805d.json)


## 全圈与关键窗口的逐级比较

释放后形状、余力及谱见[各握法的松手去向](#各握法的松手去向)；0.8 mm软指同步细角步的区间峰及近零矩绝差见[首圈角窗与分矩](#首圈角窗与分矩)。 [松手终态、细步与半转原场](held_and_free_shell_measurement_tables_4f20805d.md#受持角窗的分项读数)

0.6 mm固定／自由至90°及0.4 mm固定／自由至95°的每指力、上下矩与峰位见[首圈角窗与分矩](#首圈角窗与分矩)。 [三点原场](../results/source_receipts/contact_H040_fixed_free_three_actual_controls_through_95_4f20805d.json)

60°原弦M9薄侧的低翼、谷底、高翼C=7.116936／7.501399／7.885862 mm，反力区间为[+.011594,+.013482]／[−.020263,−.019328]／[+.020598,+.022826] µN，低、高翼刚度分别为负、正。三截面三能三峰两规则18/18过。厚侧反力谷+.01992至+.02088 µN。固定弦折点精度、放开弦后的曲率分辨见[近满瓣折点与固定弦](#近满瓣折点与固定弦)。 [原弦两侧、各截面双源值和连续前驱](../results/source_receipts/a60_M9_measured_neighbor_walls_and_connected_thinner_flanks_4f20805d.json) · [60°相邻折点及30°鞍侧两截面](../results/source_receipts/a60_M11_measured_affine_fold_and_a30_M11_two_saddle_sections_4f20805d.json) · [实井与未完鞍](../results/source_receipts/a60_M11_measured_affine_minimum_and_current_saddle_section_4f20805d.json) · [固定弦的适用范围](held_and_free_shell_measurement_tables_4f20805d.md#近满瓣折点与固定弦)

0.1 mm去0°十个控制：3009→3045三能三峰60/60过，最大差.1973%；粗一级17/60过。0.2 mm、30°第4／11控3009→3045三能三峰及双源均12/12过。两场最大空间差为中面.00130471%／外面.00102829%，第11控中面差.00005099%；前一空间中面差20.51446%／5.59616%。第13控非零工程量在原比较中已过。 [零角十点三层比较](../results/source_receipts/H010_fixed_zero_ten_measured_material_controls_at_three_displacement_levels_4f20805d.json) · [90°零端及五选控](../results/source_receipts/H010_fixed90_actual_zero_endpoint_and_five_saved_material_fields_4f20805d.json) · [第4、11控制的三个位移空间](../results/source_receipts/H020_fixed30_fourth_and_eleventh_controls_at_three_measured_material_levels_4f20805d.json) · [各控制的原值与误差](held_and_free_shell_measurement_tables_4f20805d.md#定幅端点及半幅窗)

D150、0.6 mm五支各25点，原零端能.04330798 J。四个非零方位满幅三能三峰跨源24/24过，2985→3045空间22/24过。30°／60°中面峰在2985→3009相差5.29123%／2.67939%，3009→3045降为.006631%／.003034%；两个新增中间场的六主量跨源、空间分别12/12过。 [两角逐量对照](../results/source_receipts/D150_zero_and_ninety_half_fields_in_the_measured_3045_material_space_4f20805d.json) · [两角三层与真实场](../results/source_receipts/D150_full_amplitude_at_30_and_60_degrees_in_three_measured_material_spaces_4f20805d.json) · [四个满幅场](../results/source_receipts/D150_four_measured_full_amplitude_material_fields_at_30_45_60_90_degrees_4f20805d.json)

90°、.00218 mm的M13实井鞍净垒5.87552448×10⁻¹¹ J，垒比.007259383、局部斜率−.232285。第305批原文读回已接得同h的M15井、鞍；原共同负中场及每端完整G3/G5源身份保持，详见后面的逐量表。M13→M15净垒2.159283%、井中面峰7.487%未过，其余端点三能、两面峰、位置、刚度均过；局部根分辨不足解释净垒超门。M13再减薄3%至.0021146 mm，已从同支中场接到井（幅8.028446 mm），实测鞍减井的膜／弯能为+1.12985113×10⁻⁹／−1.01548582×10⁻⁹ J，净垒1.14365305×10⁻¹⁰ J。同厚规定族弯垒从8.09369725×10⁻⁹降至7.38689895×10⁻⁹ J，归一比从.007259383升至.015482181；两厚区间的 $\Delta R/\Delta\ln h=-.269961$。[同一M13空间的两厚四实根](../results/source_receipts/a90_M13_two_positive_thicknesses_actual_connected_barriers_and_normalized_change_4f20805d.json) · [第二厚度的实井与鞍侧原场](../results/source_receipts/a30_M11_measured_fold_and_a90_M13_second_thickness_minimum_and_saddle_source_4f20805d.json) [新增方向的实测功](../results/source_receipts/a90_M15_measured_780_directions_at_the_two_actual_M13_roots_4f20805d.json) [有限厚度的分能与归一化](../results/source_receipts/a90_M13_connected_well_saddle_barrier_and_adjacent_M11_response_4f20805d.json)

在2.5°原路径的力矩峰，H150／.1、.2、.4、.8 mm依次为去20°、去160°、去160°、返20°，D150／.6 mm为返20°。五场增36方向后无需校正，两源与位移空间九量各45/45过2%。 .1 mm去5°的W2场与3010坐标加弦场九项均过，膜能、中面峰差.4682%、.00832%；从原F5至加弦场膜能曾差4.627%。去30°固定方位的3728维切线谱正，撤去方位时相位反力+.03892787 N；原3009至联合场膜能、内峰差5.764%、4.110%；后文3999→4035六主量已过。[五个峰矩、去5°及30°逐量比较](held_and_free_shell_measurement_tables_4f20805d.md#自由方位循环与空间比较)

将材料相位间距从5°减至2.5°，去程5°、10°、15°、20°各点的九项同控响应在两种积分下都相差<2%，最大.03089%。[首点](../results/source_receipts/H060_first5_measured_F2p5_stationary_response_4f20805d.json) · [另三点](../results/source_receipts/H060_outgoing_10_15_20_resolved_material_responses_4f20805d.json)

0.4 mm软指同步、0.6 mm软指自由、0.8 mm固定同步的实测前缀与峰位由各自前驱相连。当前0.6 mm软指自由的负峰回落已实测至120°。 [原三条路径、前驱与终场](../results/source_receipts/contact_H040_H060_H080_three_actual_249_chronological_extensions_4f20805d.json) · [16工况539个实控及各自峰位](../results/source_receipts/sixteen_grip_load_bounds_with_actual_539_controls_4f20805d.json)

四案共新增29个实场后，0.2／0.4／0.6 mm固定指距同步三案的合矩绝对峰均在去60°，为.00729728／.06103080／.21550887 N·m。从568个已受控至572个，0.6 mm固定／自由增加85°及90°，软指／自由增加115°及120°。软指自由110°合矩−.16095459736 N·m，115°／120°回落至−.16071570／−.15048808 N·m；70°正矩+.16095462887 N·m仍为这段绝对峰，90°每指5.962824 N为开力峰。 [四案原场](../results/source_receipts/four_measured_253a_held_branches_and_29_additional_loads_4f20805d.json) · [当时568个控制的载荷峰与位置](../results/source_receipts/sixteen_grip_load_bounds_with_actual_568_controls_4f20805d.json) · [570个控制时的汇总](../results/source_receipts/sixteen_grip_load_bounds_with_actual_570_controls_4f20805d.json) · [115°和120°两实控](../results/source_receipts/contact_H060_soft_free_actual_115_and_120_and_competing_negative_torque_4f20805d.json) · [572个控制的汇总](../results/source_receipts/sixteen_grip_load_bounds_with_actual_572_controls_4f20805d.json) 第291批在四案原末端上新收六点。0.4 mm两案均走至105°，0.2 mm软指／自由走至95°，固定／自由仍至85°。新增点未提高各案已测的两指力、上下矩或合矩绝峰。[四案载荷及前驱](../results/source_receipts/contact_H020_H040_four_actual_269_271_274_held_path_extensions_4f20805d.json) · [578个控制的汇总](../results/source_receipts/sixteen_grip_load_bounds_with_actual_578_controls_4f20805d.json) 新收十点中，0.8 mm固定／自由去70°两指为21.20730617和21.20730617 N，0.6 mm软指同步去150°仍以90°每指5.962824 N和70°合矩+.160956901 N·m为峰，上极绝对峰在115°（−.082213365 N·m）；0.2 mm软指同步去85°的载荷仍在此前峰内。同一软指同步支在90°和110°分别显示明显减幅及材料相位偏移。90°的规定形／最佳形RMS均为2.54061 mm；110°的幅比1.00079，最佳形RMS .011874 mm、规定形4.66853 mm。[十个实测控制和各自配准](../results/source_receipts/contact_three_266_actual_held_path_extensions_from_published_numerical_members_4f20805d.json) · [从578逐案复现588及590](../scripts/receive_sixteen_grip_load_bounds_with_actual_590_controls_4f20805d.mjs) 0.6 mm固定指距同步随后实测至120°，该点每指8.776904 N，上／下／合矩−.11777913／−.09772972／−.21550884 N·m；合矩绝对值仍以60°的+.21550887 N·m略大。[115°、120°原受理点](../results/source_receipts/contact_H060_fixed_sync_actual_negative_torques_at_115_and_120_4f20805d.json) · [590个控制的五分量峰值](../results/source_receipts/sixteen_grip_load_bounds_with_actual_590_controls_4f20805d.json) 再收0.6 mm固定／自由95°与100°后共592点，该案五个分量的绝峰不变；零下矩的同值观测从19增到21。再接固定同步125°一实点共593点：该点每指8.194461945 N，上／下／合矩−.113059144／−.093502572／−.206561716 N·m，余力1.67016×10⁻⁵。其合矩绝对值比120°低4.1516%，本段采样负峰已由115°、125°两侧限定；保持60°正矩+.215508869 N·m为该段绝对峰。[125°原节点](../results/source_receipts/contact_H060_fixed_sync_actual_125_and_negative_torque_peak_at_120_4f20805d.json) · [当前593个控制](../results/source_receipts/sixteen_grip_load_bounds_with_actual_593_controls_4f20805d.json)


### 60°M11同支能垒的分能与归一化

原固定弦系数0.16821778205495375，壁厚0.0019089911941051888 mm。井／鞍幅值为8.491879337786616／5.962733221715059 mm，G5径向刚度为+7.40332494172×10⁻⁷／−3.75689101111×10⁻⁷ N/mm。两端定幅截面正，从同一负反力中场按原父链接得。

| G5鞍减井量 | 固定弦M9/J | 固定弦M11/J | 相邻差 |
|---|---:|---:|---:|
| 总能 | +5.611657811693938×10⁻¹⁰ | +5.626901393679129×10⁻¹⁰ | .270905%，过 |
| 膜能 | +1.6366999817370146×10⁻⁹ | +1.615236171248515×10⁻⁹ | 1.328834%，过 |
| 弯能 | −1.0755342005676213×10⁻⁹ | −1.0525460318806025×10⁻⁹ | 2.184054%，未过 |

| M11归一量 | 数值 |
|---|---:|
| 除同厚全族峰值弯能 | 0.10353329960827626 |
| 除本角规定弯能 | 0.13093397849850033 |
| 全族归一的局部dR/dlnh | −0.5943972312855986 |
| 本角归一的局部dR/dlnh | −0.7517078524028358 |

相邻差为|M11−M9|/|M11|，负弯能差也用绝对分母。G3的膜／弯／净差为1.328834%／2.184054%／.270906%，判定相同；净垒G3→G5源差2.6185331×10⁻⁸。井自身膜能、刚度、外峰18.7630%／19.5364%／2.49865%，鞍刚度6.77963%，仍未过。井、鞍幅值及净垒通过不代表全部响应通过。释放后并列M9固定、M11固定、M11放弦；前两项是同约束空间差，后两项是同空间释放效应，首尾是合成变化。[原两源量](../results/source_receipts/a60_M11_connected_affine_well_saddle_and_measured_barrier_4f20805d.json) · [signed分能核算](../results/source_receipts/positive_material_stationarity_and_signed_a60_component_comparisons_4f20805d.json)


## 固定瓣幅新增实际空间比较

同一控制的总能、膜能、弯能及中／外／内面绝对应变峰共六量；空间差取G3、G5两套材料源中较大者，分母为细级量。以下13个控制的78个主量均通过2%，各自六量的独立积分比较也全部通过。原粗级大差仍保留在原表，细级结果不重新求解。

| 控制 | 实际相邻位移空间 | 六量最大空间差 | 六量最大源差 |
|---|---:|---:|---:|
| H150 .1 mm，30°，i4 | 3009→3045 | 0.082410% | 0.018406% |
| H150 .1 mm，30°，i5 | 3009→3045 | 0.120790% | 0.018240% |
| H150 .2 mm，45°，满幅 | 3009→3045 | 0.017027% | 0.123088% |
| H150 .2 mm，60°，满幅 | 3009→3045 | 0.014580% | 0.125490% |
| H150 .4 mm，60°，满幅 | 2985→3045 | 0.847625% | 0.150311% |
| H150 .4 mm，90°，满幅 | 2985→3045 | 1.698188% | 0.139716% |
| H150 .8 mm，60°，满幅 | 2985→3045 | 1.797189% | 0.052689% |
| H150 .6 mm，60°，满幅 | 2985→3045 | 0.322623% | 0.071070% |
| H150 .1 mm，45°，满幅 | 3009→3045 | 0.015408% | 0.021689% |
| H150 .1 mm，45°，i4 | 3009→3045 | 0.001838% | 0.028730% |
| H150 .1 mm，60°，满幅 | 3009→3045 | 0.001961% | 0.024577% |
| H150 .1 mm，60°，i4 | 3009→3045 | 0.022882% | 0.045115% |
| H150 .6 mm，45°，满幅 | 3009→3045 | 0.008739% | 0.056320% |

后五行来源：[四个0.1 mm中间场及原Git全文身份](../results/source_receipts/H010_fixed45_and_fixed60_four_measured_intermediate_controls_4f20805d.json)；[0.6 mm／45°第5步中间场](../results/runs/47698475120/extension-1-publish-original-numerical-documents-of-three-completed-298-readers/output/H060_45/H060_45_actual_full_intermediate_field_and_comparisons.json)。这五个控制再增30个通过主量，连同上表前八个控制共78/78。四个0.1 mm旧80步状态保留于Git原件；当前81、81、82、81步均已驻定。

前八行来源：[完整十六场原件](../results/runs/47694304106/extension-1-receive-measured-source-and-space-comparisons-for-sixteen-material-fields/output/measured_material_response_at_the_296_controls.json)，84916字节，SHA256 `e2346fb6ec8bbf4536c42a8a3a4815f1bb4fe6e6c12791d21d0223fb1c53d933`；来源提交 `b4ae1bb1411b4ffef31b3571f4e8c6581f1e3864`，运行47694304106／作业146223703478。原件含逐场归档身份、当前位移及源梯度指纹、实际迭代次数和未通过量。第298批当时13个定幅驻场的源比较78/78过，另5场空间超差、两个.1 mm/90°场停80步；当前21控制的126个主量已过，见REPORT。该原件当时的自由30°低井虽双源驻定，3735→4035膜能2.001722%、内面2.690858%尚超门；第306批读回的3999→4035实际六量已全过，见本页后文，旧失败不删。

### 0.4 mm固定自由75°内面峰的相邻实场

原1821方向场在实际内面拉峰增加三方向后，G5/512余力4.76517329×10⁻⁸、约束残差2.32453×10⁻¹⁶。新位移SHA为`158c447b61e47c6b6671f102f2939497db3cefb2ab95bd5571bd6d77afa8a93c`。同96×512面网的内面拉峰由.6152309252%至.6152309887%，相邻差.0000103182%；新场48→96面网差.314046%。G5/512积分点内面峰.6156357831%，与96面网差约.0658%。三能与两指反力、上／合矩的空间差均<.00015%，下矩为零。旧1821场G3/512和G5/256驻定，不当作新场的源证明；本次两规则继续在新x完整积分。[第299批真实两场、六面峰及分项差](../results/runs/47695599067/extension-1-contact-H040-fixed-free75-three-directions-at-real-inner-tensile-peak/output/out75_inner_face_adjacent_material.json)

### 0.1 mm固定90°第三控制的实际中间空间

已有3045场向本案3009空间作天然投影，另行完成G3、G5真实梯度后即满足驻定门，未增加校正步。两源余力分别1.2402612940×10⁻⁵、1.2402612946×10⁻⁵；C为7.8552444302 mm。六主量双源差最大为内面.0707845152%；3009→3045按两套源中较大者取值，最大为中面.0006043298%，六项全部过2%。S的空间绝差2.7233×10⁻¹⁶ mm单列，不把它的近零相对差当作主量失败。本控制与先前13个合计14个新增闭合控制。[真实中间场、两源和细场比较](../results/runs/47698475120/extension-1-H010-fixed90-i03-from-its-measured-3045-field-to-the-3009-section/output/actual_projected_middle_material_response.json)

### 0.6 mm固定90°满幅端的原科学响应

实际3045场第5步的G3／G5投影余力为1.94573857×10⁻⁵／1.94578096×10⁻⁵。G5的总／膜／弯能为.1568164102534／.0047967365866／.152019673667 J，中／外／内面绝对应变峰为.184176072%／1.007177566%／.966296440%。六主量双源最大差.08216986%；2985→3045按两套规则中较大差判断，最大为中面1.28071655%，全部过2%。C反力17.3699902 N；接近零的相位矩细值−4.02710×10⁻⁷ N·m、空间绝差4.01347×10⁻⁷ N·m，未掩去其较大相对差。计至该端新增闭合为15个控制、90个主量。[原20370字节响应、当前力与六量比较](../results/runs/47704104686/extension-1-publish-measured-H060-full90-material-response-and-source-comparison/output/a90_i00_material_midpoint_responses.json)

### 0.4 mm固定同步返105°的1024角源实场

同650空间从旧512角驻点续到新的1024角驻点，x为`a44888b642cdfae7260abea1f587314e2c1e38be4f6c2d7c9480906776963662`，余力4.81150421×10⁻⁷。相同新x的512角余力3.23348206，原512点在1024角的余力2.65425987，材料角积分仍未闭合。新场每指开力2.84543406／2.84551460 N，上／下／合矩−.0265341999／−.0206957379／−.0472299379 N·m，膜／弯能.000443605390／.042198444984 J。48×512及48×1024面网同得中／外／内绝峰.06476649%／.85174595%／.82620986%，外面压峰与内面拉峰在负肩q=.004790525714、u=2.847068342。两个各自驻定源场在同网的外／内峰差44.08732%／45.96374%，不能用手力、矩或同场面网通过来代替。下一核对只针对现650场的全部窄窗作正权角分区。[实际两场、各源全梯度和面峰](../results/runs/47704104686/extension-1-read-H040-return105-650-actual-1024-material-and-face-comparisons/output/H040_return105_measured_650_at_512_and_1024.json)


### 0.2 mm固定90°满幅端的实际中间空间

沿用原3045空间第82步实场，去掉原36个H0正交补充系数后，3009空间本场位移SHA为 `26cae00479987da2f9c59476b225961c9a0dfa6078e7952f0fe53187f7b18269`。新做G3的328块和G5的556块原材料积分后，投影余力为1.8535535410×10⁻⁵／1.8535960707×10⁻⁵，无需额外校正。实际约束误差1.06092367×10⁻¹³ mm；并未把投影或作业成功本身当作驻定证据。

| 主量 | 较细3045场G5值 | 本3009场两源差 | 3009→3045两源中较大差 |
|---|---:|---:|---:|
| 总能 / J | 0.006087202986399 | 4.6746745e-8% | 6.8471843e-10% |
| 膜能 / J | 0.00007907876814048 | 6.9223689e-7% | 2.2821334e-8% |
| 弯能 / J | 0.006008124218259 | 3.8250829e-8% | 3.9336525e-10% |
| 中面绝峰 / 无量纲 | 0.0005678977110547 | 0.0084698178% | 0.0011519993% |
| 外面绝峰 / 无量纲 | 0.003346516590207 | 0.098586249% | 0.0000062169365% |
| 内面绝峰 / 无量纲 | 0.003130053796997 | 0.11682375% | 0.0000041766925% |

六主量源、空间各6/6通过；近零S的空间绝差7.79020166×10⁻¹⁸ mm、相对差12.1394%照实保留，不新增近零相对门。细场相位矩为−2.33771054×10⁻⁸ N·m。该点使上述附加闭合控制达到16处、96个主量。[两级位移、真实梯度与逐量比较](../results/runs/47698475120/extension-1-H020-fixed90-i00-from-its-measured-3045-field-to-the-3009-section/output/actual_projected_middle_material_response.json) · [3009实际响应及逐源材料覆盖](../results/runs/47698475120/extension-1-H020-fixed90-i00-from-its-measured-3045-field-to-the-3009-section/output/fields/i00/material_midpoint_responses.json)。原科学文件在提交 `c4482fd825f6f7bbc1c88e431dedfb2260da4f49` 可读，运行47698475120／作业146236851680；20204字节、SHA256 `c38cb7e3d026191d480e8d72363d67b0452bcaeb798f53a313277e45775e1bbe`，以及16165字节、SHA256 `258a00e69d3b73bd0cea812379de7e00ee2267b737e8586db9e89491e6caf6e2`。


### 0.1 mm固定90°满幅和第4控制的实际接续

两3009场分别从自己的第80步接到第86、82步，原3045细场第87、82步复用。中间场的G3／G5投影余力：满幅1.9095238271×10⁻⁵／1.9095699827×10⁻⁵；第4控制1.6033620393×10⁻⁵／1.6033832984×10⁻⁵。各规则分别完成328／556个原材料块。C为8.9774222059／7.4811851716 mm，两处源六主量12/12、相邻空间六主量12/12均过2%。

| 控制 | 较细3045的总能 / J | 膜能 / J | 弯能 / J | 中面峰 / % | 外面峰 / % | 内面峰 / % | 本3009场六量源差最大 / % | 六量空间差最大 / % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 满幅 | 0.000771103916453 | 0.00000526361806699 | 0.000765840298386 | 0.02753667146 | 0.1587239727 | 0.1583315113 | 0.01520637448 | 0.01061972353 |
| 第4控制 | 0.000649646979993 | 0.00000526919959258 | 0.000644377780401 | 0.02457723320 | 0.1462437609 | 0.1421644046 | 0.07576381390 | 0.0004680314223 |

满幅相位矩细值3.07848×10⁻¹¹ N·m、空间绝差3.11816×10⁻¹⁰ N·m，近零相对差仍保留；两场S的空间绝差4.69717×10⁻¹⁷／1.55017×10⁻¹⁶ mm。不得将六主量通过写成每个近零辅助量也过相对门。本轮附加闭合累计18控制／108主量。

来源为原运行47698475120／作业146236851788的官方档16010806186（219225858字节，SHA256 `d716de94f3f189d40ea2cfc6df49e7c3b2e2e00c65a5734cf6cc002b9d868904`）。运行47707167941／作业146264319522只读该档，已在提交 `8e0318d38da8de10e44f4894b843b503de29f87c` 发布[满幅原文](https://github.com/Rogerhu12/math-research-public/blob/8e0318d38da8de10e44f4894b843b503de29f87c/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/47707167941/extension-1-read-H010-fixed90-resumed-full-and-fourth-actual-3009-fields/output/H010_fixed90_i00_resumed_3009_and_measured_3045.json)（53543字节／`25255b5d3f65083e56851885ea47a05f5273fd2d13db91c6c8034010fd701a9f`）与[第4控制原文](https://github.com/Rogerhu12/math-research-public/blob/8e0318d38da8de10e44f4894b843b503de29f87c/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/47707167941/extension-1-read-H010-fixed90-resumed-full-and-fourth-actual-3009-fields/output/H010_fixed90_i04_resumed_3009_and_measured_3045.json)（49014字节／`8157c9c4c4022650dd9afd2fe01e3240bd2c18926d2376eccb2170b19cb85ced`）。两件含原80步、实际本场x/g、独立材料覆盖、原细场身份以及所有分项差；读者脚本和参数在第302批原登记中。


### 0.4 mm软指同步去110°、115°的原接续

原105°同一受理节点后，新收110°与115°两点，所有握法共595个实测控制。其上／下／合矩（N·m）为110°的−.029151446425／−.025141371810／−.054292818235，以及115°的−.030923990255／−.025413654005／−.056337644260；每指开力分别约2.217571658／2.156104052 N。膜／弯能110°为.000224337929／.026712028902 J，115°为.000377344297／.021980589551 J；115°还含指簧.004648784684 J、法向罚能.000034731486 J，总势.027041450017 J。两点的原G5/512余力9.19577×10⁻⁷／2.66058×10⁻⁶，独立G3/512与G5/256也都驻定。

115°的幅比1.142000634、最佳形RMS .619108510 mm、目标等距形RMS4.064315042 mm，最佳相位33.902128640°相对目标65°差−31.097871360°。这次新增点仍低于原65°三种正矩绝峰（合矩+.056337667262 N·m）和90°每指2.247365611 N开力峰。当时115°负矩仍增；后续120°已回落，负峰有括，见后续对照。

[105°前驱及110°、115°原数](../results/runs/47707167941/extension-1-read-H040-soft-sync-actual-110-and-115-after-measured-105/output/actual_H040_soft_sync_105_110_115_response.json)（7460字节，SHA256 `07b7e7e1de5c0362a7a1e280b40e5f511931f1e7fb613c9524ca58260f6fc693`）；[24个真实控制的签名路径及两源配准](../results/runs/47707167941/extension-1-read-H040-soft-sync-actual-110-and-115-after-measured-105/output/H040_soft_sync_signed_path.json)（17449字节，`930e4b9036bf9d25580c982ab87ff9960920a05ca75284cc9ae93191cd6ef859`）。固定原文提交 `bbc45b4b122294b3c0d7e400eeb124a19e337edc`，读出运行47707167941／作业146264319546；原平衡运行47682467608／作业146186523937，官方档16010467497／856247字节／SHA256 `98e080c670fe1897995b67f7ee4ceeec13284f107a03503d8dc3ad6ed2190160`。历史`prior_launch`停因留存，但不作为这两个新驻点的失败。


### 0.4 mm、45°满幅的实际3009空间

H150／.4 mm、C=8.977422205948898 mm。原3045坐标的第22步实场复用，天然投影场x为`59dba79bf85ce5dc9a41a07afea0f634cfa90f929d99f65f4823c5412a832316`；两规则各作完整328／556块积分，最大余力8.72229048×10⁻⁶，未需新增校正步。3009与3045各自的六主量源、空间比较均通过2%，空间差取两源较大者。

| 量 | 实3009 G5 | 既有3045 G5 | 空间相对差（%） | 3009源相对差（%） |
|---|---:|---:|---:|---:|
| 总能（J） | 0.0267034836929 | 0.0267034836844 | 3.17985561e-8 | 3.36705787e-8 |
| 膜能（J） | 0.000645166459549 | 0.000645166448087 | 0.00000177656712 | 1.59395012e-7 |
| 弯能（J） | 0.0260583172333 | 0.0260583172363 | 1.13995468e-8 | 3.05578292e-8 |
| 中面绝峰（比例） | 0.000858513872144 | 0.000858460489623 | 0.00621879200 | 0.00703810424 |
| 外面绝峰（比例） | 0.00494089687232 | 0.00494089697492 | 0.00000207646945 | 0.0677169252 |
| 内面绝峰（比例） | 0.00446429519702 | 0.00446429679418 | 0.0000360856535 | 0.147971690 |

空间最大差.006218792%为中面峰，源最大差.147971690%为内面峰；相位矩细值.0457939334405 N·m，空间差.0000143498684%，两场S相同，绝差为零。本轮附加闭合累计19控制／114主量。

[投影、原场及逐项比较](../results/runs/47710016076/extension-1-publish-H040-45-full-original-3009-material-summary-and-response/output/actual_projected_middle_material_response.json)（19976字节，SHA256 `9de23018dd323d92a14129e5c5fef2c1a43560a5cdd3f6cec8235dbeb8119efe`）与[实际材料响应](../results/runs/47710016076/extension-1-publish-H040-45-full-original-3009-material-summary-and-response/output/fields/i00/material_midpoint_responses.json)（16065字节，`8c58e35859b8d505375a97da00e654556e9f36dfdf033609cc3c2053a1479f9b`）由运行47710016076／作业146273342310读出，于2026-12-06 22:34:10 UTC成功发布。固定原文提交`e6e6398340449289cf0f4240ba36d2a2f15f261c`。原物理运行47698475120／作业146236851665，官方档16012236377／215014074字节／SHA256 `6877e1a3fbe6d0cf50e51471b3f4239f9c6eb105003b20164a361fb22d83e9d6`。未将旧粗层中面5.83593%改写成通过。


### 第304批两处固定瓣幅控制的实际源与空间比较

两处都在原3009天然投影场完成328／556块G3／G5积分，无新增校正步；原3045场第81／5步直接复用。原本未过的粗级差保持为历史观测。相邻差取两套源中较大者；应变栏是无量纲比例。

| 控制 | 量 | 实3009 G5 | 原3045 G5 | 材料源相对差 / % | 空间相对差 / % |
|---|---|---:|---:|---:|---:|
| 0.1 mm、60°第3控制 | 总能 / J | 0.000534721141357 | 0.000534721141285 | 4.68227054e-8 | 1.34963134e-8 |
| 0.1 mm、60°第3控制 | 膜能 / J | 0.00000425179744090 | 0.00000425179740486 | 0.00000105845227 | 8.47661478e-7 |
| 0.1 mm、60°第3控制 | 弯能 / J | 0.000530469343916 | 0.000530469343880 | 3.87143246e-8 | 6.81034813e-9 |
| 0.1 mm、60°第3控制 | 中面绝峰 / 比例 | 0.000225864784824 | 0.000225873965095 | 0.0158858360 | 0.00406497599 |
| 0.1 mm、60°第3控制 | 外面绝峰 / 比例 | 0.00134622467063 | 0.00134622428080 | 0.0433972373 | 0.0000292326928 |
| 0.1 mm、60°第3控制 | 内面绝峰 / 比例 | 0.00130590909236 | 0.00130590850017 | 0.00533165193 | 0.0000453467519 |
| 0.8 mm、90°满幅 | 总能 / J | 0.364818925607 | 0.364818925604 | 2.76716189e-8 | 7.74802957e-10 |
| 0.8 mm、90°满幅 | 膜能 / J | 0.0124917599775 | 0.0124917599776 | 2.60578609e-8 | 1.37805681e-9 |
| 0.8 mm、90°满幅 | 弯能 / J | 0.352327165630 | 0.352327165627 | 2.77288411e-8 | 8.51115861e-10 |
| 0.8 mm、90°满幅 | 中面绝峰 / 比例 | 0.00222284640697 | 0.00222279053767 | 0.00273892100 | 0.00251354450 |
| 0.8 mm、90°满幅 | 外面绝峰 / 比例 | 0.0129300479545 | 0.0129300491403 | 0.0601568566 | 0.00000928884035 |
| 0.8 mm、90°满幅 | 内面绝峰 / 比例 | 0.0134739183544 | 0.0134739125476 | 0.000498872304 | 0.0000430972486 |

0.1 mm第三控制C=7.8552444302052855 mm，两源余力1.95308924×10⁻⁵／1.95308841×10⁻⁵；0.8 mm满幅C=8.977422205948898 mm，两源余力6.89710697×10⁻⁶／6.89922515×10⁻⁶。六主量共12/12源与空间均过原2%门，新增闭合累计21控制／126主量。近零S的两项空间绝差8.88178420×10⁻¹⁶／2.70000147×10⁻¹⁶ mm，相对差14.2857%／47.5260%仍保留；它们不代替主量的比较。

0.1 mm、60°第3控制：[投影原场](../results/runs/47712100813/extension-1-publish-H010-fixed60-actual-projected-third-3009-field-and-response/output/actual_projected_middle_material_response.json)（20206字节，SHA256 `bf3030888090e6a9709138a6b0838f968ed2f8e43984d9b960c18bc4aaf32371`，固定提交`a429ecb7c19f309e908cc52c945af3df85af3db6`）。[实际响应](../results/runs/47712100813/extension-1-publish-H010-fixed60-actual-projected-third-3009-field-and-response/output/fields/i03/material_midpoint_responses.json)（16166字节，SHA256 `ff6bdd7c1430e1e7ad194b5eb4b565cd92bc59a70c3050cb562551d9f72a9548`，固定提交`a429ecb7c19f309e908cc52c945af3df85af3db6`）。

0.8 mm、90°满幅：[投影原场](../results/runs/47712100813/extension-1-publish-H080-fixed90-actual-projected-full-3009-field-and-response/output/actual_projected_middle_material_response.json)（20138字节，SHA256 `a6bdabcb85879fbb62dfb8a54d985dc86f61183ca734582204404d8405ddf78b`，固定提交`407adbb4ae200070cd49fa5eb1c26c9b65f3da0b`）。[实际响应](../results/runs/47712100813/extension-1-publish-H080-fixed90-actual-projected-full-3009-field-and-response/output/fields/i00/material_midpoint_responses.json)（16072字节，SHA256 `0c61c9ae870d5fb0773f706fc29c8bd5a209939f058358a865db14f48afbb87c`，固定提交`407adbb4ae200070cd49fa5eb1c26c9b65f3da0b`）。

### 第304批握持原场的真实材料源差

| 实际工况与场 | 已分辨的量 | 仍影响验收的差异 |
|---|---|---|
| H4固定自由75°，1830系数／1824允许方向 | 内面拉峰.615230989%，自身空间差.0000103182%、读网差.314046%；正权G3／G5各4→8阶梯度差5.10579×10⁻⁸，分能和手力稳定。 | 新四源余力.00124233–.00124238均未过2×10⁻⁵；在原x无新更新，均匀源驻点不能直接作为正权源驻点。须仅校正原空间。[全部实际四源](../results/source_receipts/positive_material_stationarity_and_signed_a60_component_comparisons_4f20805d.json) |
| H4固定同步返105°，657系数／650方向 | G5正权角8阶膜.0004436060114、弯.042198327443、总势.042673440351 J；上／下／合矩−.026534198050／−.020695739830／−.047229937880 N·m。 | G5正权4／8阶余力.055826474／.055854301；8阶G3/G5全投影差.000371060575。能量接近不能认证该实场驻定。 |
| H8软同步90°，651系数／644壳方向与2簧 | 每指9.981416143 N、幅比.110765279，639→651空间差.0487235%／.322501%过；同x正权G5/8膜.00104367005649、弯.0897225055001、指簧.0996286682293、接触.000313907149630 J。 | 三面同网空间差3.22066%／47.65058%／44.64039%未过；原均匀G3/G5驻点在新四套正权源下余力约.00330569，须先同空间实场校正。[全部源](../results/source_receipts/H080_same_field_material_sources_after_301_and_306_and_308_stop_4f20805d.json) |

H8软同步90°原均匀G5壳能.0907684353484 J、总势.190711010727 J；同x正权G5/8壳能.0907661755566 J、总势.190708750936 J，尚无新位移更新。四套正权源的余力依G3/4、G3/8、G5/4、G5/8为.003306113377／.003305693710／.003306113617／.003305693949，均未过。两源各4→8梯度差4.1966759×10⁻⁷；能量接近不替代驻点。危险外压、内拉峰都在+肩q=.010805997591381046、u=0，原空间误差仍保留。105°中面峰、110°矩峰分别处理；90°近零合矩的原空间绝差1.10320504×10⁻⁷ N·m保留。

[H4自由75°完整两源](../results/runs/47712100813/extension-1-read-completed-302-303-contact-and-a60-original-numerical-documents/output/H040_fixed_free75/outgoing75_1824_independent_sources_at_same_field.json)（16312字节，`45591aacab8f193384642334fcabf0b6f76d51af4ec7ac8c93e258602a40b363`）；[H4同步105°完整正权源](../results/runs/47712100813/extension-1-read-completed-302-303-contact-and-a60-original-numerical-documents/output/H040_fixed_sync_return105/return105_six_window_positive_quadratures_at_actual_650_field.json)（43489字节，`cecf91f261603c333b1152c2756bbfc7e5ce94a4f2de9c398980dfbf1c2a0c09`）；[H8同步90°实际含簧场](../results/runs/47712100813/extension-1-read-H080-soft-sync-90-measured-springs-peaks-and-source-rules/output/measured_H080_soft_sync_90_spring_loads_surface_strains_and_material_sources.json)（28090字节，`a48bd380a08f55c500fedb192bdcade6c4e5076bd9c496469081efb594293e05`）。固定原文提交均可用`3ddc1cb43af683c6ab23eb624eebe3d89153f733`，原脚本、参数和各档案身份在各完整JSON内。

### 60° M11原弦的直接局部作用与有限释放范围

在原仿射折点／井的同一实际位移上，G5直接原弦虚功为−2.05444020145×10⁻¹⁷／−5.16249094045×10⁻¹⁸ N·mm，固定截面松弛后的曲率为9.78857541355×10⁻²⁵／7.30183021541×10⁻²⁵ N·mm；两源曲率实差约9.96×10⁻²⁹／9.27×10⁻²⁹。该原单位系数方向的物理位移RMS为6.31637550×10⁻¹⁴／6.32937776×10⁻¹⁴ mm，归一后曲率245.3486／182.2677 N/mm。按此未校正方向的局部Newton预测位移RMS仅1.32569×10⁻⁶／4.47495×10⁻⁷ mm，能量校正预测−2.15594×10⁻¹³／−1.82497×10⁻¹⁴ J；这些是局部预测，尚非真实松弛结果。

折点的原幅耦合9.08626011×10⁻¹⁸ N，Schur项约8.43433×10⁻¹¹ N/mm，是该原折点残余刚度的3.73倍，故不能因能量预测变化小就跳过实际放弦。随后已在有限物理位移上重测六姿态与C/S、壳能、力和切线，放弦折点见本页末节；同厚放弦井鞍已受理，见后续对照。[折点直接作用](../results/runs/47712100813/extension-1-read-completed-302-303-contact-and-a60-original-numerical-documents/output/a60_fold/measured_original_chord_at_M11_affine_field.json)（12509字节，`9912c72c585feb828dba544a2b50ac02f271abf8b3a9df0737a7750aced96781`）· [井处直接作用](../results/runs/47712100813/extension-1-read-completed-302-303-contact-and-a60-original-numerical-documents/output/a60_minimum/measured_original_chord_at_M11_affine_field.json)（12218字节，`c4842877e1f7b67361e55e0004d2184b7ccce3f2074d4f6a3a41c8d8f485f05a`），同固定原文提交`3ddc1cb43af683c6ab23eb624eebe3d89153f733`。


### 90°同厚M15井鞍的实际空间比较

h=.00218 mm、K65，M13的5304个物理坐标增至M15的6084，固定六姿态及C/S后6076自由方向。两支共同负反力场SHA为`e7f00c0e3cc6fb70b453e737f5dac2838fb84608e71db70640d559b6f02f19af`。各端均已完成原328／556块积分；下面列G5实测值，百分数以M15该量为分母。

| 量 | M15井 | M15鞍 | M13→M15井差 | M13→M15鞍差 |
|---|---:|---:|---:|---:|
| 总能 / J | 7.70803157847e-9 | 7.76808351465e-9 | 0.036862004% | 0.019884486% |
| 膜能 / J | 5.62855758399e-10 | 1.50416475683e-9 | 0.50248545% | 0.10236278% |
| 弯能 / J | 7.14517582007e-9 | 6.26391875782e-9 | 0.00018287358% | 0.000078843822% |
| 最大膜应变 | 0.0000115303524701 | 0.0000159525007146 | 7.4866316% | 0.61577345% |
| 外表面绝对应变峰 | 0.0000348145669267 | 0.0000347730431213 | 0.55720383% | 0.35454077% |
| 内表面绝对应变峰 | 0.0000415099396258 | 0.0000450376849312 | 0.19106711% | 0.056814112% |
| C / mm | 7.89642429946 | 6.78962107630 | 0.0000000% | 0.0000000% |
| 径向刚度 / N·mm⁻¹ | 3.33523842768e-7 | -2.52448620810e-7 | 1.6001115% | 0.24975025% |

鞍减井：总能6.00519361776×10⁻¹¹ J，膜能+9.41308998427×10⁻¹⁰ J，弯能−8.81257062249×10⁻¹⁰ J。M13→M15净垒相对差2.15928329%，高于2%门；G3同差2.15928326%。两端膜／弯能单独通过不替代其相消后净垒的门。G5绝差1.29669142316×10⁻¹² J，2%允许量1.20103872355×10⁻¹² J；实际两根局部二次能量分辨合计9.08770989×10⁻¹⁵ J，比超门量小约10.5倍，故不靠继续磨根解除空间超差。井中面峰两源空间差7.487506%／7.486632%亦未过。能垒比R=.007419592599，局部dR/dlnh=−.2326029675；这是有限厚度、尚未通过净垒空间门的结果。

[M15两角色、同厚净垒及逐量误差](../results/runs/47714984157/extension-1-read-completed-M15-pair-and-a60-saddle-original-numerical-documents/output/a90_M15/actual_M15_roles_and_net_barrier.json)（13411字节，SHA256 `0570b5824dacb90bd8131f52411026112d6cd18a367042b2c574e5b9df8f6a46`）；[井的完整原支](../results/runs/47714984157/extension-1-read-completed-M15-pair-and-a60-saddle-original-numerical-documents/output/a90_M15/minimum/actual_independent_branch.json)（16941字节，`b17c5b2ac60fa169fb253a402f7168ee34b2e32b755293914c8218007bc200af`）；[鞍的完整原支](../results/runs/47714984157/extension-1-read-completed-M15-pair-and-a60-saddle-original-numerical-documents/output/a90_M15/saddle/actual_independent_branch.json)（16954字节，`fe5d99495cda52401bbca6be4389dca32b5154090ed97fefc9c52ca9e07c2c1b`）。固定原文提交`a834da3ab8a1a0b9db8424df1d28037d3adea095`，原物理为#296运行47687488868，两份原ZIP及源码／参数在原数内。单支自身的`accepted_pair:null`仅表示该支不冒充另一端；合读文件已经以同一h和共同中场对成真实井鞍。

60°鞍的直接原弦虚功−2.06867298185×10⁻¹⁷ N·mm，松弛曲率7.27773176101×10⁻²⁵ N·mm，源差5.17188023405×10⁻²⁹；位移RMS6.32885131313×10⁻¹⁴ mm，归一曲率181.69637345 N/mm。该局部正曲率同样不是有限释放的结果。[鞍的完整直接原数](../results/runs/47714984157/extension-1-read-completed-M15-pair-and-a60-saddle-original-numerical-documents/output/a60_saddle/measured_original_chord_at_M11_affine_field.json)（12227字节，`f0716e7c5e36128f4e70a5ea517bcb8a1279300a54f8717435fd1b73ede22eb3`），固定提交同上；第306批与折点、井共用同一有限实场入口，重测原六姿态及C/S后才给自由弦结果。


### 自由30°的3999中间场完成原空间核对

H150／.1 mm、30°，3999物理坐标／3992固定方位自由方向的实际第14步，C=4.315242147389873 mm；四规则G3、G5偶、G5奇、G5合成256的余力∞范数分别为1.25775171259×10⁻⁵、1.25776065847×10⁻⁵、1.25776065840×10⁻⁵、1.25776065844×10⁻⁵，均过2×10⁻⁵。实际x=`d2cfc62077e175b6b53fb37a8d64926400592b77ab27ef8f3061b3873d999961`，原4035细场x=`1b62e78d54c1543be7482810c8cdc044aa1458c4182d7e63a21939c957965a57`未重算。

| 主量 | 实际3999（含赤道／环迹） | 原4035相同定义 | 相邻差 |
|---|---:|---:|---:|
| 总能 / J | 0.000167581345816 | 0.000167581348252 | 0.00000145345998% |
| 膜能 / J | 0.00000148634779029 | 0.00000148670927282 | 0.0243142721% |
| 弯能 / J | 0.000166094998026 | 0.000166094638979 | 0.000216170017% |
| 最大膜应变 | 0.000139339700299 | 0.000139324881499 | 0.0106361474% |
| 外表面绝峰 | 0.000780984405657 | 0.000780989213226 | 0.000615574286% |
| 内表面绝峰 | 0.000768696894933 | 0.000768671674809 | 0.00328100075% |

六量同规则及含迹比较均过2%。G3→G5偶规则最大差为内面.208506163%，G5偶→合成256最大差为外面.842705552%，同一实际场均驻定。此前3735→4035膜／内面2.001722%／2.690858%为旧级超差，现由原定3999→4035相邻空间核对关闭，不另加空间或谱门。[完整原数](../results/runs/47717105722/extension-1-read-completed-H010-free30-3999-and-H080-fixed-free50-originals/output/H010_free30_3999/actual_H010_free30_intermediate_3999_and_fine_4035.json)（25432字节，SHA256 `9ac405c8847e5965be41bb08a9f7ae8178e4d86cdae934e08763a27dc59745e4`），[原来源身份](../results/runs/47717105722/extension-1-read-completed-H010-free30-3999-and-H080-fixed-free50-originals/output/H010_free30_3999/combined_identity.json)（4947字节，`e4bac2b44a5546c1e247f9d8d0cf87625eac772b3c86a60eeb9b66658298095c`）；固定提交`4470bf148d4586c3c9fa57c9d9d79f77ecc4c66b`，原物理运行47698475120／146236851687，入口与参数在原索引中。

### 0.8 mm固定自由50°的实际换源驻场

原1875坐标／1869方向、固定指距、同一50°控制。G5/512受理场`7813127c…`在G5/1024回代余力.02818190868，实际重驻为`9cc0bb3e6d5fccc0bfbe19ae2b86cb4e0da9685c21c442d9282c15ea6e38f7bf`后，1024余力1.91683081339×10⁻⁷，回代512余力.02891125338；故两规则仍不同时满足2×10⁻⁵。

新1024场膜／弯／壳能.00830670413271／.0929899409703／.101296645103 J，总势.101635936167 J；开力13.0629704109／13.0630415165 N、上与合矩+.406936194383 N·m，下矩0，幅比1.40483361522。相对原512驻场，手力最大差.0029897143%、矩差.0119072483%，三能均过2%。同48×512热点面网下，中面绝峰由.00351485940841变为.00182102201215（相对新值差93.0157563%）；外／内峰差.0170809204%／.0009190404%。这是同一空间换材料源后的实场差，不等于原1866→1869的49.12856%空间差。

新场48×512→48×1024面网的中／外／内绝峰为.00182137643021／.00822190608844／.0107270102454，面网差.0194588039%／0／约0；中面压峰位于负肩q=.00476965717080、u=.795553684354。保持该实场核正权4/8局部材料源，尚不报膜峰收敛；两表面及手力的通过继续保留。[实际完整源与面网](../results/runs/47717105722/extension-1-read-completed-H010-free30-3999-and-H080-fixed-free50-originals/output/H080_fixed_free50/actual_H080_fixed_free50_1869_source_and_faces.json)（27268字节，SHA256 `c8d8fac86e29f5efe30e6a913776f54eb82cd2e8723ec175be1a0d0406663c96`）；[实际终态及五梯度身份](../results/runs/47717105722/extension-1-read-completed-H010-free30-3999-and-H080-fixed-free50-originals/output/H080_fixed_free50/peak_field/terminal.json)（15061字节，`d689a7f9a1a34c953a7a2fd09f40d5c65382fc10bcb801d4c3a5a3b74599bd9f`），固定提交同上，原物理运行47692785762／146218903548。


### 返310°同场材料源的完整读数

0.8 mm固定同步返310°，原x为`e8f02862fcae450032435d687302888d224ef31071c7a3260081944619c43410`。下表为同场积分比较，不是新驻点。

| 量 | G5/2048 | G5/4096 |
|---|---:|---:|
| 膜能/J | .009940260290730507 | .009940260292481821 |
| 弯能/J | .09246684672480347 | .0924668585270206 |
| 壳能/J | .10240710701553399 | .10240711881950243 |
| 投影余力 | 4.4417819334×10⁻⁸ | 2.7901275957×10⁻⁴ |

三能三峰最大相对差.0000127637%，上／下矩各变6.36686×10⁻¹¹ N·m，合矩不变；后者的驻定仍未过2×10⁻⁵，故原入口未进入G3/2048。同场两指13.2707410397／13.2655921318 N，合矩−.404364416697 N·m。[原数、全梯度身份及全部差值](../results/source_receipts/H080_same_field_material_sources_after_301_and_306_and_308_stop_4f20805d.json)


### 60°实际有限放弦的临界折点

G3／G5各完成328／556个材料块、第4个有限场受理，六姿态与C/S最大误差4.66×10⁻¹⁵。折点厚度约.0025626 mm，H150／.6 mm为其234.14倍。

| 比较 | 前值→后值/mm | 相对后值差 |
|---|---|---:|
| M9固定弦→M11固定弦 | .00253755880998→.00256289534815 | .988590% |
| M11固定弦→M11放弦G5 | .00256289534815→.00256258684232 | .0120388% |
| M9固定弦→M11放弦G5 | .00253755880998→.00256258684232 | .976671% |
| 放弦G3→G5 | .00256258222950→.00256258684232 | .000180006% |

前两行分别是固定弦空间加密、同空间释放效应，第三行是两项合计。G5的C=7.33464190914 mm，局部厚度分辨±4.68282×10⁻⁷ mm，区间[.00256211856,.00256305512]；释放改变量加分辨为.0303127%。原固定弦幅值空间差2.207744%仍保留。两源各472个实标记保持正面积与方向；近极原参数二阶导数仍有大变化，不由标记结果外推未测极区应变或全域曲率收敛。此处接收折点；同厚放弦井鞍见后续对照。[原数、原代码和全部分项核对](../results/source_receipts/a60_M11_actual_finite_release_fold_and_separated_convergence_checks_4f20805d.json)

### 0.2 mm固定腰距、自由下极的实际90°

第312批读回原304档，原85°前驱`6904ca6a…`接到90°端点`446fada9…`；全表由595增至596，原五载荷峰和其余15案不变。两候选均驻定，能差4.39405×10⁻¹⁵ J；选取`source_predecessor`。连续633场G5的膜／弯／总壳能为4.220896861×10⁻⁶／.006236900210／.006241121107 J，每指.336252881 N，幅比.998804375，最佳族RMS .00484283 mm。G3、G5/256的九量最大源差.826330%，面网最大差.280435%。下表是同角同48×512面网的位移空间对照，以1245方向场为分母。

| 量 | 连续633 | 独立1245 | 相对差 |
|---|---:|---:|---:|
| 每指开力 N | .336252881 | .336813744 | .166520% |
| 幅比 | .998804375 | .996254168 | .255980% |
| 中面绝峰 % | .0065251682 | .0304474188 | 78.5691%，未过 |
| 外面绝峰 % | .315527474 | .311969249 | 1.14057% |
| 内面绝峰 % | .313925548 | .309371522 | 1.47203% |

总能／弯能差.89397%／1.70726%通过，膜能差92.1273%未过。近零合矩绝差2.05971×10⁻⁸ N·m，谱未分辨。中面粗圈控制峰在返165°；此90°非其控制点，不以该失败另加95°。外面等效应力5.13201→5.40715 MPa差5.0884%单列，不作强度许可。[六原输入、双源和同控候选](../results/source_receipts/sixteen_grip_load_bounds_with_actual_596_controls_4f20805d.json) · [逐字重放脚本](../scripts/receive_sixteen_grip_load_bounds_with_actual_596_controls_4f20805d.mjs)

### 60°有限放弦井的实际受理

h=.0019089911941051888 mm，G3／G5各4场、每场328／556块。G5的C=8.490201582 mm、径向刚度+7.384194603×10⁻⁷ N/mm；总／膜／弯能4.186541183×10⁻⁹／1.304881886×10⁻¹⁰／4.056052995×10⁻⁹ J，双源差.00001021%／.00051635%／.00002715%。八行误差≤5.3291×10⁻¹⁵，G5局部能量尺度1.51529×10⁻²¹ J。同厚固定弦井到放弦井的总／膜／弯能变化−1.92925×10⁻¹⁴／+7.87995×10⁻¹³／−8.07287×10⁻¹³ J；同厚井鞍见[后续对照](held_and_free_shell_final_comparisons_4f20805d.md#60实际有限放弦的同厚井鞍)，不由几何标记推应变。[原场链、判据与可重放来源](../results/source_receipts/a60_M11_actual_finite_release_minimum_and_source_comparisons_4f20805d.json)

当前第313批三新增控制、599载荷及更新临界厚度图见[后续实测对照](held_and_free_shell_final_comparisons_4f20805d.md)。
