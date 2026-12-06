# q151 薄壳工程验收缺口

H150试件固定高度150 mm，D150试件固定直径150 mm，PA12取弹性模量1300 MPa、泊松比0.38。以下按实际要报告的量列出仍影响判断的差异。各级的完整数值、失效或中断的来源、近零例外都保存在[整理前的逐项记录](https://github.com/Rogerhu12/math-research-public/blob/c2aeb111d4d30e2543271ddccdebeb938b121e21/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/global_4f20805d/GAPS.md)和[测量专题表](../held_and_free_shell_measurement_tables_4f20805d.md)。见[报告第11节](../../REPORT.md#11-瓣幅路径与厚度依赖)。

## 0 捏端手的整圈、两种松手与手力

四种厚度各有固定指距／软指与下极自由／两极同步四种握法。开力是每根腰指向外的力，极片另报上矩、下矩和合矩。原K12/M8、15°材料相位、5°加载步的16圈共2320态，另有146个去重的松手终态。高阶路径按每个握法自己的连续前驱计数，现有595个实测控制。0.6 mm固定指距同步已实际到125°，该点合矩较120°绝对值下降4.1516%，120°采样负峰已有两侧支持。另三个原前缀共新受十点，0.8 mm固定／自由到去70°、0.6 mm软指／同步到去150°、0.2 mm软指／同步到去85°。0.2 mm固定／自由仍止于85°。0.8 mm的两个软指工况各自走完145点，其余14案的采样峰仍为全程下界。逐案下界、峰角与符号见[16工况逐行核对](../contact_sixteen_grip_cases_measured_peaks_and_engineering_convergence_4f20805d.md)及[595个有来源的控制](../../results/source_receipts/sixteen_grip_load_bounds_with_actual_595_controls_4f20805d.json)中。

**重复玩法。** 0.8 mm两个软指首圈均回到自然A，返零开力、矩归零。同角去返的幅比及三层源点峰吻合，合矩的最大绝差为同步5.95×10⁻¹⁴、下极自由1.20×10⁻¹³ N·m。0.2 mm粗模型四握法的首圈末对自然起点仍差1.641–1.696 mm，从该末态重复一圈时，两次返零的形差仅3.04×10⁻⁶至1.01×10⁻⁵ mm。软指、下极自由在中途同角可相差1.67 mm。返零形状、同角轨迹和循环寿命是三个不同观测。这里有前两项的弹性计算，实际材料寿命还需材料与循环试验数据。[薄壁第二圈](../held_and_free_shell_measurement_tables_4f20805d.md#薄壁第二圈)

0.4 mm软指同步已实收110°、115°，本案22→24点。合矩为−.054292818／−.056337644 N·m，低于65°正向绝峰+.056337667 N·m；仅续120°右邻，不预先把115°判作已跨峰。[原两点及前驱](../../results/source_receipts/contact_H040_soft_sync_110_and_115_from_the_measured_105_torque_window_4f20805d.json)

**0.6 mm手感与保瓣。** 固定指距、下极自由已连续到100°，85°每指8.38531 N，前缀上矩峰为去60°的+.210955 N·m。95°／100°各新增一个同支实点，每指8.38531／8.36691 N，上／合矩−.0710793／−.1287911 N·m；105°仅候选。[两点的原节点和分能](../../results/source_receipts/contact_H060_fixed_free_actual_95_and_100_from_4131_held_path_4f20805d.json) 固定指距同步已到125°，75°每指9.22758 N，60°上下分矩分别+.117779、+.097730 N·m，合矩+.215509 N·m。软指、下极自由已到120°，90°各5.96282 N，70°合矩+.16095463 N·m，110°为反向峰−.16095460 N·m。115°／120°已回落到−.16071570／−.15048808 N·m。软指同步去90°各5.96282 N，最适相位跟到约90°，投影瓣幅仅自然值的.340328，规定形RMS为2.54061 mm。已实际核同父85°→87.5°→90°的加载细步，90°开力的粗细绝差3.30×10⁻⁸ N，幅及三面峰的角步差均过2%。近零的上／下／合矩粗细绝差为1.56／2.22／3.79×10⁻⁷ N·m，保留绝差。捏端切向力的换算取决于实际力臂，[同角四厚度、四握法](../held_and_free_shell_measurement_tables_4f20805d.md#四种壁厚在去程60的手力与分矩) · [0.6 mm两半步](../../results/source_receipts/contact_H060_soft_sync_90_two_actual_half_steps_and_common_control_response_4f20805d.json) · [115°／120°原场](../../results/source_receipts/contact_H060_soft_free_actual_115_and_120_and_competing_negative_torque_4f20805d.json)

| 工况及控制 | 已核的量 | 当前超差或适用范围 |
|---|---|---|
| 0.2 mm软指／下极自由，去295° | K32→K36开力差.826%。1931维场在G3／2048及G5／2048均驻。48×512网中／外／内面峰.06430%／.46949%／.43876%。 | K32→36中面差11.99%。同场G5／4096余力2.0588997×10⁻⁵，高于2×10⁻⁵。以本场真实4096梯度续算，待该积分源确认新驻场。 |
| 0.4 mm固定指距／下极自由，去75° | 实际1821→1824场在同96×512面网的内面拉峰为.615230925%→.615230989%，空间差.0000103182%；新场48→96读网差.314046%。两指2.58218724／2.58218676 N，上／合矩+.0502574631 N·m，三能、手力与矩的空间差均<.00015%。 | 原M8→M12内面3.477771%已由自身后级比较接续。新场G5/512余力4.76517×10⁻⁸；同一新位移的G3/512、G5/256全梯度仍待核，旧1821场通过的源结果不代替新场。原粗圈中／外峰在返150°／返275°，75°的历史中面差不另作全程峰门。[同场后级与独立面网](../../results/runs/47695599067/extension-1-contact-H040-fixed-free75-three-directions-at-real-inner-tensile-peak/output/out75_inner_face_adjacent_material.json) |
| 0.4 mm固定指距／同步，返105° | 同一650空间在G5/1024校正后驻定，余力4.81150×10⁻⁷。两指2.84543406／2.84551460 N，上／下／合矩−.02653420／−.02069574／−.04722994 N·m。两个各自驻定源场的手力差≤.02848%、矩≤.06324%、三能≤.07946%、罚势.87830%，均过。 | 新x的G5/512余力3.23348未过，旧512驻场在1024下余力2.65426。新场的两套面网同得中／外／内.0647665%／.851746%／.826210%，但两驻场在同网外／内差44.0873%／45.9637%；中面差.04283%过。需先解决窄窗角积分别名，当前不增加位移方向。[真实650场及512/1024对照](../../results/runs/47704104686/extension-1-read-H040-return105-650-actual-1024-material-and-face-comparisons/output/H040_return105_measured_650_at_512_and_1024.json) |
| 0.4 mm软指／下极自由，去270° | 2435维场的两独立积分及两个面网分别通过，G5／8192余力3.57×10⁻⁶，每指2.20133 N。同网中／外／内峰.16448%／1.03888%／1.03149%。 | 位移空间三峰差41.46%／45.25%／36.83%。再加12个局部方向，2447场已有实G5，余力约4.05×10⁻⁴，尚未达2×10⁻⁵。 |
| 0.6 mm固定指距／下极自由，去80° | 共同4096源上4185→4197允许方向，每指和上矩差.02833%、.56105%。膜／弯能及外／内峰分别差.01257%／.02189%、1.7383%／1.1665%。独立4197场每指8.33378 N，上／合矩+.1290033 N·m。 | 同网中面空间差2.04894%。同一场在G5/8192的余力为2.001394×10⁻⁵，略超2×10⁻⁵，24项同场工程量最大差.002173%。96×512面读的中／外／内峰为.318863%／1.833891%／2.129862%，内面等效应力38.7663 MPa。[去80°两源与两面读数](../../results/contact_H060_fixed_free_out80_completed_4197_source8192_and_actual_face_peaks_4f20805d.json) 连续路径的4131系数场与此局部场在同角的开力／矩仅差约.3975%／.1645%，比较同时改了空间与源网，三面峰差24.00%／43.46%／42.60%。 |
| 0.8 mm固定指距／下极自由，去50° | 1866→1869允许方向场，两指13.062996／13.062651 N，上／合矩+.406985 N·m；载荷相邻差≤.00492%。同48×512及热点重搜的外／内绝峰.822331%／1.072711%，相邻差.014098%／.000239%。 | 中面峰.178806%→.351486%，空间差49.12856%，未过。该实际场G5/512与G3/512余力2.41255×10⁻⁷／3.80290×10⁻⁶均过，G5/256为.0531742未过；同场1024源与48×1024面网正在核。50°局部量不替代同案已走至70°前缀的力／矩峰。[原相邻量](../../results/runs/47664098992/extension-2-contact-H080-fixed-free50-quarter-radius-after-source-freeze/output/out50_quarter_radius_membrane_comparison.json) · [同场独立源](../../results/runs/47664098992/extension-2-contact-H080-fixed-free50-quarter-radius-after-source-freeze/output/peak_field/terminal.json) |
| 0.8 mm固定指距／同步，返310° | 3596→3599在同G5/2048、同96×512面网，三面空间差.000106724%／.18412185%／.13882377%均过。新场两指13.270741／13.265592 N，上／下／合矩−.19891952／−.20544490／−.40436442 N·m；余力4.44178×10⁻⁸。三面带符号控制值+.26581007%／−1.46713861%／+1.92899706%。 | 罚势空间差.00493287%；源积分点与独立面网取峰最大差.005781%。新3599场仍缺独立材料规则的完整梯度；原G3/2048与G5/4096已过余力属于旧3584场，不能移作新场证据。[同网相邻量](../../results/runs/47698475120/extension-1-publish-original-numerical-documents-of-three-completed-298-readers/output/H080_sync310/return310_common_face_peak_half_radius_comparison.json) · [实际新场及原梯度归属](../../results/runs/47698475120/extension-1-publish-original-numerical-documents-of-three-completed-298-readers/output/H080_sync310/actual_3599_field_and_source_members.json) |
| 0.8 mm软指／下极自由，去270° | 639系数完整首圈开力绝对峰9.98627945 N，绝对合矩峰.282207 N·m在去70°，下矩为零。3011→3017局部开力9.64993→9.64947 N，差.00479%。中面.185794%，相邻差.16811%。 | 639首圈同角与3017局部开力仍差3.49043%。邻角265°／275°的639场各约9.88270 N。3017同网外／内峰1.59690%／1.43681%，空间差9.67090%／8.19421%，该场独立积分待核。 |
| 0.8 mm软指／同步，70°至90° | 自身145点首圈在去90°／270°的每指力9.98627944 N，外／内源点峰.65159491%／.64548094%，幅比.11040806；这些量共同控制该原层。70°至90°八个同父细点的开力、幅与带符号面峰同角差均过。 | 同角细步不替代相邻位移空间；自身90°场需核其手力和两面峰。原中面峰.06267070%在105°，上下及合矩绝对峰在110°，分别.14068167／.14149696／.28217862 N·m，不能用90°替代后二角。90°近零矩的粗细绝差仍保留。[该握法145个原始控制](../../results/runs/47634156030/extension-1-plot-H080-soft-sync-first-measured-complete-held-cycle/output/H080_soft_sync_145_actual_held_controls.csv) |

松手以同一实际受持母场分“松腰、持极”和“松极、留腰”。0.8 mm软指同步去45°／90°的松腰终态均近自然A且632维谱正，90°松极后两指均脱离、刚体位移约47.52 mm，终态形近A，谱有6个零带模态。45°松极后仍有6个实际接触点，零带639个。0.6 mm固定指距／下极自由去45°，松腰终态4125维谱正，松极终态近A但4131维谱未分辨最低模。0.6 mm软指／下极自由去270°及软指同步返90°另有真实释放，松极后沿压缩不稳方向可脱指，松腰后的回形、位姿及余力见各自记录。正谱、负模、刚体零带按对应场分别判断。[0.8 mm四个释放](../../results/source_receipts/contact_H080_soft_sync_out45_and_out90_measured_destinations_after_two_releases_4f20805d.json) · [0.6 mm固定指距松极谱](../../results/source_receipts/H060_out45_polar_release_complete_tangent_and_mode_resolution_4f20805d.json) · [0.6 mm软指自由的两个释放](../../results/H060_soft_free_270_actual635_waist_and_polar_releases_4f20805d.json)

[0.2 mm去295°源与三面](../../results/contact_H020_soft_free295_completed_4096_gradient_and_measured_face_peaks_4f20805d.json) · [0.4 mm返105°的650场与独立源](../../results/contact_H040_fixed_sync_return105_actual_650_field_two_surface_peaks_and_independent_sources_4f20805d.json) · [前一级644场](../../results/contact_H040_fixed_sync_return105_measured_644_field_and_two_surface_peaks_4f20805d.json) · [0.4 mm去270°的2435场](../../results/contact_H040_soft_free_out270_2435_measured_source8192_and_face_peaks_4f20805d.json) · [0.6 mm去80°同角两场](../../results/source_receipts/contact_H060_fixed_free_out80_chronological_and_local_source_responses_4f20805d.json) · [0.8 mm去50°半径窗](../../results/contact_H080_fixed_free_out50_half_radius_membrane_field_after_K36_4f20805d.json) · [0.8 mm返310°四窗](../../results/contact_H080_fixed_sync_return310_four_actual_peak_windows_and_face_response_4f20805d.json) · [0.8 mm去270°的3017场](../../results/contact_H080_soft_free_out270_3017_membrane_and_two_surface_peak_comparisons_4f20805d.json)

## 1 自然A的固定方位缩瓣

六种试件各五个方位，各取满幅至零幅25点，共750项。六条0°支的总能峰均在零端，其余24条的总能峰均在满幅，各30°支在半幅附近出现采样谷。H150／0.6 mm原30°谷为.03414315 J，五个方位在原空间的零端均为.04388293 J。新增位移方向会改变局部膜能和应变峰的位置。以下的第0、12、24控制依次表示满幅、半幅、零幅。每处六项主量是总能、膜能、弯能及中／外／内面绝对应变峰，双源指同一实场的独立积分规则。[六体原曲线、实测峰和剩余窗口](../free_shell_measured_peak_controls_and_remaining_windows_4f20805d.md) · [原采样升能](../section11_measured_comparisons_4f20805d.md#从满幅减至零幅的最大采样升能)

| 试件／方位 | 已能使用的结果 | 峰值或端点的明确限制 |
|---|---|---|
| H150／.1 mm，0° | 第1至7、11、13、18这十个控制在3009→3045与双源各60/60。第8控制另有六主量两轴各6/6，精化膜能1.174741 µJ，比零端1.456572 µJ低.281831 µJ。第23、24控制也过六主量。 | 早段第5至7控制的精化膜能在第6控制最高。原2985→3009十处共17/60过，不能用原粗峰替代细级曲线上已测控制的峰。 |
| H150／.1 mm，30° | 满幅、谷邻第11和13控制已过六主量的双源及相邻空间。新增第4、5控制的实3009→3045六主量均过，最大差分别.082411%／.120790%。 | 原2985场的膜能、中面和外面大差保留为旧级诊断。满幅辅助相位反力和矩各差4.59186%，不混同六主量。 |
| H150／.1 mm，45° | 满幅及第4控制的3009实场分别在第81、81步驻定；六主量双源及3009→3045各12/12，最大空间差.0154083%／.00183772%。第24控制六主量已过。 | 原空间的满幅中面及第4控制膜能、中面大差保留为旧级诊断，不再列为这两个已闭合控制的当前缺口。[四个中间场](../../results/source_receipts/H010_fixed45_and_fixed60_four_measured_intermediate_controls_4f20805d.json) |
| H150／.1 mm，60° | 满幅及第4控制的3009实场分别在第82、81步驻定；六主量双源及3009→3045各12/12，最大空间差.00196146%／.02288155%。原60°、90°支各从自己的第23控制接到共同零端，原60°端与90°已测3045零端六主量最大差.215322%。 | 第3控制的3045双源已驻，但粗→细膜能／中面差18.78931%／31.14457%，继续其自身3009比较。共享零端沿上述接合结果使用，不另外增加60°重复求解。 |
| H150／.1 mm，90° | 第0、4控制的3045场在第87、82步驻定；自身3009场又于第86、82步驻定，六主量源、空间均12/12，最大空间差.010620%／.000468%。零端双源和空间各6/6。第3控制已在自身3009投影场完成双源驻定，六主量与3045的空间差均过，最大.00060433%。 | 第0、4控制的原80步状态保留为历史，已接到真实双源驻点，不再列作未驻定。第3控制旧级的膜能／中面差14.67463%／29.41128%保留为旧级诊断，不再列为当前缺口。第2、5只保留实测单源候选，不作已验收极值。 |
| H150／.2 mm | 0°第23、24控制、30°满幅及第4、11、13控制、45／60／90°零端已过原述工程量。新增45°、60°和90°满幅的实3009→3045三能三面各6/6，最大差.017027%／.014580%／.001152%。 | 30°满幅相位反力／矩各差2.899%。90°满幅3009天然投影场经两套实际积分均驻定，源六量最大差.116824%；原中面2.44916%保留为旧粗级差。辅助相位反力与矩仍独立报告。 |
| H150／.4、.8 mm | .4 mm 30°满幅和第3控制、.8 mm 30°和45°满幅已有通过结果。新增.4 mm 60°／90°及.8 mm 60°满幅，三能三面两源均过且原2985→3045最大差.847625%／1.698188%／1.797189%。 | .4 mm 45°、.8 mm 90°满幅双源已驻，中面原空间仍差5.83593%／2.31305%，分别求原3009空间的实际比较。旧记录中的第20和第5是迭代次数，均非新瓣幅控制号。 |
| H150／.6 mm | 30°满幅和第11、12、13控制已有同级驻场；满幅3009→3045中面差.00871%，六主量均过。45°新增3009第5步与既有3045场六主量双源和空间均过，最大空间差.0087388%。60°满幅六主量双源及原2985→3045空间均过，最大差.322623%。 | 90°满幅的第5步实际3045场已核入，双源余力1.94574×10⁻⁵／1.94578×10⁻⁵；六主量源、2985→3045空间各6/6，最大空间差1.280717%。近零相位矩的空间绝差4.01347×10⁻⁷ N·m仍单列。第11→12及12→13能量割线+.38248、−.03861 N照原值保留。 |
| D150／.6 mm | 四个非零角满幅六主量双源24/24。原空间22/24，30°／60°中面原差5.285%／2.683%，经实3009场后相邻差.006631%／.003034%，两处六主量12/12。0°和90°半幅的3045／3009十二量与双源各24/24。 | D件用自己的自然参考场与约束。部分相位反力、矩或S接近零，绝对误差和相对门分列。 |

以上新增固定瓣幅结果来自[十六个实际场的完整读数](../../results/runs/47694304106/extension-1-receive-measured-source-and-space-comparisons-for-sixteen-material-fields/output/measured_material_response_at_the_296_controls.json)：13个固定幅值驻场的双源六主量78/78通过，其中8个控制的空间六主量48/48也通过；这里每个量按两套源中较大的空间差判断。该原读数中两个90°的3009场当时未驻定，现均已按原场续接通过；另一个自由幅值低井单列。随后从原档新增上述四个0.1 mm中间场及0.6 mm／45°中间场，五处六主量的双源和空间共30/30均过；随后90°第3控制的自身3009投影场亦驻定，六主量源差最大.0707845%、空间差最大.00060433%；随后0.6 mm／90°满幅六主量也通过，再计入0.2 mm／90°自身3009场，再计入0.1 mm／90°满幅与第4控制的实际3009场，当前新增闭合合计18个控制、108个主量。[0.1 mm／90°满幅](https://github.com/Rogerhu12/math-research-public/blob/8e0318d38da8de10e44f4894b843b503de29f87c/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/47707167941/extension-1-read-H010-fixed90-resumed-full-and-fourth-actual-3009-fields/output/H010_fixed90_i00_resumed_3009_and_measured_3045.json) · [第4控制](https://github.com/Rogerhu12/math-research-public/blob/8e0318d38da8de10e44f4894b843b503de29f87c/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/47707167941/extension-1-read-H010-fixed90-resumed-full-and-fourth-actual-3009-fields/output/H010_fixed90_i04_resumed_3009_and_measured_3045.json)。[0.2 mm／90°两级原场](../../results/runs/47698475120/extension-1-H020-fixed90-i00-from-its-measured-3045-field-to-the-3009-section/output/actual_projected_middle_material_response.json)。[0.6 mm／90°原科学响应](../../results/runs/47704104686/extension-1-publish-measured-H060-full90-material-response-and-source-comparison/output/a90_i00_material_midpoint_responses.json)[90°第3控制的两个实场](../../results/runs/47698475120/extension-1-H010-fixed90-i03-from-its-measured-3045-field-to-the-3009-section/output/actual_projected_middle_material_response.json)

H150／.6 mm的共同零幅面还有逐方位的单边判断。在固定45°，3002维固定方位截面双源最低曲率+.009648，放松幅值的刚度+1.00845 N/mm，幅反力落在8.212×10⁻⁵ N数值带内。零幅与极小正幅的位置未分辨，位于局部极小邻域。保持0°、30°沿可行增幅方向势能下降，60°、90°为单边极小。完全撤去C、S约束后，合反力8.75737 N，存在一阶下降方向。该实际场三能和应变峰的七项比较已过。[同一场的五个方向、谱和约束反力](../../results/source_receipts/four_actual_zero_amplitude_faces_legacy_and_canonical_45deg_4f20805d.json)

[第8控制三层实场](../../results/source_receipts/H010_fixed0_eighth_control_at_the_three_measured_material_levels_4f20805d.json) · [零角十点、近零量及原绝对差](../../results/source_receipts/H010_fixed_zero_ten_measured_material_controls_at_three_displacement_levels_4f20805d.json) · [原两控及分项差](../../results/source_receipts/H010_fixed30_two_measured_interior_component_peaks_at_controls_four_and_five_4f20805d.json) · [中间级两场](../../results/source_receipts/H010_fixed30_actual_intermediate_i11_i13_material_comparisons_4f20805d.json) · [两处实场与逐量差](../../results/source_receipts/H010_fixed45_full_amplitude_and_fourth_control_at_the_measured_3045_fields_4f20805d.json) · [两处双源驻点](../../results/source_receipts/H010_fixed60_two_measured_peak_fields_and_third_control_partial_source_4f20805d.json) · [两处新驻点与保存的第3控制](../../results/source_receipts/H010_fixed90_full_and_fourth_actual_fields_and_third_partial_source_4f20805d.json)  
[两个同控的三层读数](../../results/source_receipts/H020_fixed30_fourth_and_eleventh_controls_at_three_measured_material_levels_4f20805d.json) · [45°真实满幅](../../results/source_receipts/H020_fixed45_full_amplitude_at_the_measured_eighty_first_material_field_4f20805d.json) · [60°满幅的两个实场与逐项误差](../../results/source_receipts/H020_fixed60_full_amplitude_at_the_measured_eighty_first_material_field_4f20805d.json) · [中间级原场及各项相邻差](../../results/source_receipts/H040_H080_two_measured_30_degree_intermediate_surface_peaks_4f20805d.json) · [三个满幅的原场及状态](../../results/source_receipts/H060_fixed45_measured_full_amplitude_and_60_90_original_source_states_4f20805d.json) · [三层空间](../../results/source_receipts/D150_full_amplitude_at_30_and_60_degrees_in_three_measured_material_spaces_4f20805d.json)

## 2 各方位的临界厚度与尺寸

临界厚度是已松弛的近满瓣亚稳井与邻近鞍合并时的厚度。在精确等距形上，非零角的膜能一阶导为零，弯能仍可沿减幅下降。局部折点取同一支上幅反力与消去其他位移后的径向刚度同时为零。0°的自然A对任意正厚度均为零能极小，按此定义没有有限临界厚度。

| 方位及条件 | 相邻级厚度（mm）与相对差 | 相邻级幅值（mm）与相对差 |
|---|---|---|
| 30°，K81，M11→M13 | .004209207→.004234335，.5934148%过 | 6.552759→6.551601，.01767435%过 |
| 45° | .00304749→.00309202，1.4403%过 | 7.36955→7.22034，2.0665%未过 |
| 60°，固定原弦 | .00253756→.00256290，.9886%过 | 7.49661→7.33468，2.2077%未过 |
| 90° | .00226361→.00227999，.7183%过 | 7.55584→7.38644，2.2935%未过 |

四个非零角的M9均实测了增厚1%时的正反力谷、减薄1%时的负谷和两个正翼。45°、90°的M11两壁也已实测。30°M13已完成G3 328块和G5 556块，两源同(h,C)的实际余力和切线满足原分辨门、折点横截条件已分辨；相邻厚度、幅值及三能三面八量均过，局部厚度分辨区间.004233643–.004235026 mm。同参数差为零并非单独精度证据，六主量真实双源差最大.0346713%。45°／90°的厚度可用，原幅值超差及45°部分响应仍单列。60°的弦系数固定为原实际值.1682177821，收敛厚度与能垒均限于该支。这是六刚体行及C/S之外额外固定的一维系数，并非已证冗余坐标；放开后的独立曲率未越过本次数值分辨，完全放弦的折点和净垒尚无独立量值。按最新已验中心，0.6 mm分别是30°／45°／60°／90°折点厚度的141.70／194.05／234.11／263.16倍。30°为M13，其余沿原M11。[30°最新实际双源中心](../../results/runs/47698475120/extension-1-read-a30-K81-M13-actual-fold-after-continuing-its-G5-material-source/output/actual_K81_M13_fold_after_G5_continuation.json) · [各角折点、两壁和反力](../held_and_free_shell_measurement_tables_4f20805d.md#近满瓣折点与固定弦) · [60° M9两壁三截面](../../results/source_receipts/a60_M9_measured_neighbor_walls_and_connected_thinner_flanks_4f20805d.json)

自由壳整体尺寸乘相同系数c时，保持厚度与长度比、归一幅值和方位不变，能量及同支井鞍能差按c³缩放，临界厚度按c缩放。D／H主题尺寸比.82680014，D150的.6 mm对应H150约.725689 mm。此推导限自由壳，手指弹簧与力臂须满足各自的相似条件。

## 3 只控方位的去返

自由壳保持方位，幅值及其他允许位移自行松弛。六个试件各完成5°步的73点和2.5°步的145点，H150／0.6 mm在细步返程135°至45°的37个采样点为近零幅平台，到42.5°回升至.7568 mm，返0°为自然幅的.999999996倍。5°圈末态经刚体配准的自然面积RMS为4.62×10⁻⁹ mm。以自然态开始并在返零回形可以复现，这段路径中间不能保持满瓣。

- 角步误差保留符号和细级分母。0.6 mm共有657个同程九量比较，562项相对差≤2%，81项相对超门，14项细级分母为零。对应幅、矩、总能及应变的超门绝差上限为1.07×10⁻¹⁴ mm、1.42×10⁻¹⁶ N·m、2.13×10⁻¹⁷ J及1.82×10⁻¹⁰。九个全圈峰值的角步差均<.000042%。其他五件在72个非零同控参考下的三能四峰均过。D150的135°有真实去返幅差约1.54×10⁻⁷ mm、矩差3.23×10⁻⁹ N·m，保留该同角差。[0.6 mm的145点及粗细角步](../../results/source_receipts/H060_actual_fine_return_to_zero_and_full_angle_step_comparison_4f20805d.json) · [各自原图与完整角表](../actual_phase_history_figures_4f20805d.md)
- 在自由幅值路径的五个实测驱动矩峰，H150／.1 mm去20°、.2和.4 mm去160°、.8 mm返20°、D150／.6 mm返20°，3009→3045九量及双源各45/45过。0.6 mm去5°、10°、15°、20°也有各自相邻空间的九量实比。定幅路径的相邻空间不能替代自由幅值路径的实场。[.1与.8 mm峰](../../results/source_receipts/H010_H080_actual_free_phase_peak_material_comparisons_4f20805d.json) · [.2 mm峰](../../results/source_receipts/H020_actual_free_phase_torque_peak_material_comparison_4f20805d.json) · [.4 mm峰](../../results/source_receipts/H040_actual_free_phase_torque_peak_material_comparison_4f20805d.json) · [D件峰](../../results/source_receipts/D150_actual_free_phase_torque_peak_material_comparison_4f20805d.json)
- 0.1 mm去5°的加弦真场与独立W2场，膜能、中面峰各差.46816%、.00832%，已有细级对照。去30°低井的4035场已实测双源驻定，G5/256余力8.22344×10⁻⁶，幅值4.31524953 mm。3735→4035同场积分和环迹的总能／弯能／中面／外面差.039894%／.022334%／.053163%／.003172%均过，膜能2.001722%、内面2.690858%未过；接着比较已有3999中间空间。原3735场固定方位的3728维截面双源谱正保留。

## 4 高幅逃逸垒

规定等距族的角向参考弯垒 E_iso(h) = .168745121242193 × (h / .6 mm)³ J。下列实际逃逸垒取同样边界、同一厚度、相同位移空间下由共同中间场连到的鞍能减井能。能量单位J。R为对应净垒除以同厚E_iso。0.6 mm厚于当前实测的四个非零角近满幅折点，规定族的.168745 J不能作为该实物经自由幅值松弛后仍保持满瓣的逃逸垒。

| 分支与厚度 | 已实测的井鞍及净垒 | 当前精度 |
|---|---|---|
| 30° K81，.00365 mm | M11鞍／井幅5.64312／7.71563 mm，净垒3.07781×10⁻¹⁰，膜、弯分项为+1.74133×10⁻⁹、−1.43355×10⁻⁹，R=.00810187。 | M9净垒2.14187×10⁻¹⁰，M9→M11差30.4091%。对应M13新增972方向在原场的虚功已有实测，仍需同一厚度M13真井鞍判净垒。 |
| 45°，.00285 mm | 原相连鞍／井幅6.60627／8.07642 mm，G5净垒1.35542×10⁻¹⁰，R=.0074948。 | 定幅截面、反力和径向刚度均按原级。45° M11的临界厚度及两壁已测，并不同时给这个净垒的相邻空间精度。 |
| 60°固定原弦，.001908991 mm | M11鞍／井幅5.96273／8.49188 mm，净垒5.62690139×10⁻¹⁰，膜、弯分项+1.61523617×10⁻⁹、−1.05254603×10⁻⁹，R=.1035333。 | M9→M11净垒差.270905%，井、鞍位置过。井膜能18.763%、径向刚度19.536%、外峰2.499%，以及鞍的径向刚度仍超2%。 |
| 90°，.00218 mm | M13鞍／井幅6.78962／7.89642 mm，净垒5.87552448×10⁻¹¹，膜、弯分项+9.40020×10⁻¹⁰、−8.81265×10⁻¹⁰，R=.00725938。 | M11→M13净垒差7.603%。井／鞍中面峰差5.133%／2.723%，径向刚度差4.376%／4.012%。M15从负反力中场起走；井侧第二截面G3完成194/328块，鞍侧尚无端场，两根受理后才能比较同厚净垒。 |
| 90° M13，.0021146 mm | 同支净垒1.14365305×10⁻¹⁰，膜、弯分项+1.12985113×10⁻⁹、−1.01548582×10⁻⁹，R=.01548218。 | 从.00218 mm减薄3%，此空间实测净垒增至1.94647倍，归一比增至2.13271倍，区间 ΔR/Δln h = −.269961。 |

同一冻结形上膜、弯能随厚度分别按h和h³变化。同支光滑井鞍的局部导数满足 dR/d ln h = −2ΔU_m/E_iso(h)，其中ΔU_m是鞍减井的膜能。有限厚度的实测值和导数可回答当前趋势。h趋零的比值极限、有限试形以外的全局最小、无夹持原弦的连续空间秩不作为这些数据的结论。[30°实根及能量分项](../../results/source_receipts/a30_K81_M11_connected_well_saddle_and_signed_barrier_4f20805d.json) · [60°实井鞍及两级误差](../../results/source_receipts/a60_M11_connected_affine_well_saddle_and_measured_barrier_4f20805d.json) · [90°同支两正厚](../../results/source_receipts/a90_M13_two_positive_thicknesses_actual_connected_barriers_and_normalized_change_4f20805d.json) · [规定族、尺寸与分能原表](../held_and_free_shell_measurement_tables_4f20805d.md)

## 5 原报告边界与验收量

报告第3节给整条规定材料相位族，第4.1节的逐点零位移是胶接或硬夹具，第11节另施加极片平均姿态、固定腰距或指簧边界。三者的力与边界反力按对应条件使用。[原报告](../../REPORT.md) · [极片仅绕轴时的自由度](../HAND_YAW_ONLY_BOUNDARY_4f20805d.md)

| 观测量 | 验收方式 |
|---|---|
| 原六种硬夹具或胶接工况 | 投影余力2×10⁻⁵，能量／力矩1%，跨面最拉／最压主应变和VM峰2%。内外面全域与实际夹圈的主应变、VM另核，C¹夹缘才有非零单侧迹。H150／45°内夹圈较小拉峰相邻差2.02426%仍保留。 |
| 新手持、自由壳 | 独立源余力与实际位移空间驻定分别核。所报手力、上下及合矩、幅值、三能与三面绝对峰按同量同角相邻级2%判断。中面取最大绝对主应变，外、内各取对应面的绝对主应变峰，并留拉压符号。峰搜同时核经向、环向读网及会竞争的接触／肩／帽窗口。 |
| 循环、松手、近零及区域小量 | 实际前驱和释放母场、同角去返、步长、活动集、驻点曲率按事件核。非零量用细级绝对值作相对分母，零值、近零或谱零带列绝对差和数值分辨。已经通过的一项保留，其他面的超差或另一支结果不能替代它。1%应变是筛查值，静态弹性结果未测疲劳寿命。 |
