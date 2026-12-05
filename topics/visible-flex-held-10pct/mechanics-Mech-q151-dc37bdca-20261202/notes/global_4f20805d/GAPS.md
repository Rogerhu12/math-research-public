# q151 薄壳工程验收缺口

2026-12-05 06:54 UTC。H150固定高度150 mm，D150固定直径150 mm；PA12壳取 $E=1300$ MPa、$\nu=0.38$。本表分别说明原六个问题在哪个边界条件、离散空间和角度范围内得到实算支持。[工程报告](../../REPORT.md#11-瓣幅路径与厚度依赖) · [此前逐工况结果与未通过项原文](GAPS_before_batch152_measured_paths_4f20805d.md)

## 0 捏端手的整圈、两种松手与手力

捏端手保持上极片的平均质心及倾角并改变平均绕轴角。两腰指对称作用，固定指距与含两根独立弹簧的软指各自求解。原K12/M8、15°材料相位、5°加载步在16个工况得到2320个加载状态和146个去重释放。0.2 mm四种握法首圈末对起点的材料位置RMS相差1.641–1.696 mm，其余12圈小于1.33×10⁻⁶ mm。给出反复玩法、整圈最大手力和局部应变，仍需高阶空间的同一条加载、返程与两种释放历史。[16圈端态](../../results/contact_16_native_endpoint_closure_received_4f20805d.json) · [主要手持边界](../HAND_BOUNDARY_STATUS_0615_4f20805d.md) · [只控轴角的可行零能解](../HAND_YAW_ONLY_BOUNDARY_4f20805d.md)

**从自然 A 出发的高阶手持历史。** 四种壁厚与四种握法的16项均已分别从自然A启动或派算。最初只到去10°的两项（.6 mm固定／同步、软指／自由）现从各自的实测状态续向360°再返0°。下表按已发布的逐点物理结果填写。16项均有真实的5°与10°去程驻点，目前已收完整高阶首圈0/16。各工况单独校正过的受持场列于下一表。[.6 mm两条首圈的逐节点结果](../../results/contact_H060_fixed_sync_and_soft_free_actual_natural_A_prefixes_4f20805d.json)

| 壁厚/mm | 固定指距／下极自由 | 固定指距／两极同步 | 软指／下极自由 | 软指／两极同步 |
|---:|---|---|---|---|
| 0.2 | 633维，去15°每指.05756 N；20°保留未驻迭代场。[前四点](../../results/contact_H020_fixed_free_actual_first_return_measured_prefix_4f20805d.json) | 632维，已驻至去10°并通过两独立源；去15°保留实际迭代场。[首三点](../../results/contact_H020_fixed_sync_actual_first_return_measured_prefix_4f20805d.json) | 635维，去15°每指.05265 N；20°保留未驻迭代场。[前四点](../../results/contact_H020_soft_free_actual_first_return_measured_prefix_4f20805d.json) | 634维，去10°已驻，去15°存有本场位形、指程和壳梯度。[实测前缀](../../results/contact_H020_soft_sync_actual_first_return_measured_prefix_4f20805d.json) |
| 0.4 | 633维，已驻至去30°，每指1.10709 N；最近独立源读数在20°，去35°保留实际迭代场。[首七点](../../results/contact_H040_fixed_free_actual_first_return_measured_prefix_4f20805d.json) | 632维，去15°已驻，独立求积尚未读完，下一控制20°尚未起算。[实测前缀](../../results/contact_H040_fixed_sync_actual_first_return_measured_prefix_4f20805d.json) | 635维，去25°每指.52714 N、上矩+.009469 N·m；20°两独立源均通过，30°已保存未驻迭代场。[首六点](../../results/contact_H040_soft_free_actual_first_return_measured_prefix_4f20805d.json) | 634维，从A已驻至去10°，每指.08065 N、合矩+.000619 N·m；15°保存了本工况的未驻位形和两指行程。[首三点](../../results/contact_H040_soft_sync_actual_first_return_measured_prefix_4f20805d.json) |
| 0.6 | 4125维（K24/M28），0°–去30°七点已驻。30°已收G3×512，独立G5×256待补，下一控制35°。[首七点](../../results/H060_fixed_free_actual_first_30_and_independent_pressure_80_4f20805d.json) | 632维，去25°每指2.09276 N，合矩+.037837 N·m；30°存有未驻迭代场。[六个已驻节点](../../results/contact_H060_fixed_sync_and_soft_free_measured_prefix_25_35_4f20805d.json) | 635维，去35°每指1.90976 N、退让1.90976 mm，上矩+.047956 N·m；40°存有未驻迭代场。[八个已驻节点](../../results/contact_H060_fixed_sync_and_soft_free_measured_prefix_25_35_4f20805d.json) | 634维，0°、5°、10°已驻，去15°保存真实迭代场 [首三点与续点](../../results/contact_H060_soft_sync_natural_A_actual10_unfinished15_4f20805d.json) |
| 0.8 | 633维，0°–去25°六点已驻，30°保存了本场位形和639分量壳余力。[逐点来源](../../results/contact_H080_fixed_free_natural_A_actual25_unfinished30_4f20805d.json) | 632维，去25°每指4.46593 N；30°保留未驻迭代场。[前六点](../../results/contact_H080_fixed_sync_actual_first_return_measured_prefix_4f20805d.json) | 635维，去20°已驻，去25°存有本场位形、指程和壳梯度。[实测前缀](../../results/contact_H080_soft_free_actual_first_return_measured_prefix_4f20805d.json) | 634维，去30°已驻，去35°存有本场位形、指程和壳梯度。[实测前缀](../../results/contact_H080_soft_sync_actual_first_return_measured_prefix_4f20805d.json) |

0.6 mm固定指距／下极自由从自身20°真前驱接至25°、30°。30°在本级谱上为正，独立低侧G5×256仍待补读。

| 已测工况 | 该工况现能支持的判断 |
|---|---|
| 0.2 mm固定指距，去90°自由／去270°同步 | 自由去90°每指开口.336814 N、幅比.996254、规定族RMS .028047 mm。同步去270°细垫罚256分别为.336253 N、.998804、.004843 mm，合矩7.07×10⁻¹⁶ N·m；原F15场合矩.040150 N·m。罚128→256的上／下／合矩与横向幅分量在近零处的相对差超过2%，接触罚能、面积及穿透也未收敛。两实场的最低曲率均在原±.0002带内。[自由去90°](../../results/contact_H020_fixed_90_and_sync270_H040_soft_sync115_actual_4f20805d.json) · [同步去270°的两级罚参数](../../results/contact_H020_fixed_sync_out270_actual632_penalty256_received_4f20805d.json) |
| 0.2 mm软指、同步，去65° | 细垫罚256开口.380560 N、合矩.00680968 N·m，二维幅比1.134121，有符号投影 $C/C_0=.05443$。双源驻定、634维谱正。罚128→256开口与三个面峰的变化均<.1%；接触面积与数值穿透分别变化24.15%、42.95%。[罚参数的本点实测](../../results/contact_H020_soft_sync65_fine_pads_penalty256_actual_4f20805d.json) |
| 0.2 mm软指、下极自由，去／返295° | 839维的去、返两条独立历史在此角几乎重合。去程K36的1859维场通过两独立积分，最低曲率+.000820271；每指开口.301630 N。K32→36的开口相邻差.826%，中／外／内面绝峰差11.990%／.052%／.418%。[K32→36](../../results/contact_H020_actual_out295_K36_adjacent_fine_pads_4f20805d.json) · [K28→32](../../results/contact_H020_actual_out295_K32_adjacent_fine_pads_4f20805d.json) · [K24→28](../../results/contact_H020_out295_actual_K28_phase_finer_pad_reception_4f20805d.json) · [K16去返](../../results/contact_H020_soft_return295_actual839_phase_received_4f20805d.json) |
| 0.4 mm固定指距，返105°同步／去75°下极自由 | 返105°增12材料相位后，单指开口由5.05659降至2.84618 N，合矩由−.128115变为−.047975 N·m。同场细垫各为2.84591 N、−.047773 N·m，三面峰的指垫差均<.068%，接触面积仍差3.61%。相同细垫把罚参数再加倍后，开口2.84857 N，三面峰的罚差均<.276%；本点开口、力矩和三面峰通过2%比较，面积与数值穿透仍各差40.2%、41.6%。[罚128→256](../../results/contact_H040_fixed_sync_return105_actual632_penalty256_received_4f20805d.json) [细指垫](../../results/contact_H040_fixed_sync_return105_actual632_fine_pad_received_4f20805d.json) 去75°由M8增至M12，开口与上端矩差.454%与.083%，膜能、中面及内面峰差6.28%、17.22%、3.41%；M12中面峰的经向读点仍差5.55%。[两个真实场](../../results/contact_H040_actual_fixed_105_sync_and_75_free_4f20805d.json) |
| 0.4 mm软指、同步，去115° | 634维细垫罚256每指开口2.157502 N、合力模2.201715 N、法向压力积分2.202920 N，上／下矩−.030923／−.025403 N·m，幅比1.142158。两独立源余力均达标；罚128→256的开口、分矩、三面峰相邻差<2%。最弱方向跨活动集，本场稳定分类未定。[两级实测](../../results/contact_H040_soft_sync_out115_actual634_penalty256_received_4f20805d.json) |
| 0.4 mm软指、下极自由，去270° | 在M16加36个局部压区方向的2435维场，G5×512余力6.76×10⁻⁶，G3×512通过，G5×256余力0.01730。开口分力2.20128 N、合力模2.20134 N、压力积分2.20347 N。中、外、内面峰空间差41.46%、45.25%、36.83%。同空间的2048周向积分已驻，1024→2048三面绝峰差.01024%、.03929%、.01067%；G3×2048通过，G5×4096余力3.79006×10⁻⁵仍超门。本点完整谱待收。[2048端点及独立源](../../results/contact_H040_soft270_2048_and_separate_fixed75_faces_4f20805d.json) [两处新实测](../../results/contact_H040_out75_M8_M12_and_out270_source1024_4f20805d.json) [2435维终态](../../results/contact_H040_pressure2435_stationary_received_4f20805d.json) |
| 0.6 mm固定指距、下极自由 | 从自然A出发的K24/M28高阶历史在增12相位后逐点到30°，25°、30°开口1.56111、2.28721 N。[逐点实际历史](../../results/H060_fixed_free_actual_first_30_and_independent_pressure_80_4f20805d.json) 去80°的双压区场在G5×4096、G3×4096驻定，开口分力8.33614 N；低侧G5×2048同场余力1.0041×10⁻⁴。单压区至双压区的中、外、内面峰差8.63%、14.16%、12.01%。再加12材料方向，同场4197维余力.18637 N·mm，校正后仍为.015515 N·mm。[去80°逐源核对](../../results/contact_H060_80_two_radii_G5_4096_terminal_4f20805d.json) |
| 0.6 mm其余三种握法 | 固定指距／同步去300°，细垫罚256时每指开口8.79210 N，合矩−.215618 N·m。罚128→256的开口、分矩与三面峰均差<2%，面积及数值穿透仍差42.3%和41.2%。[632维罚参数实场](../../results/contact_H060_fixed_sync_out300_actual632_penalty256_received_4f20805d.json) 软指／自由去270°及软指／同步返90°各自驻定，每指开口均约5.96283 N；后一工况的单指合力模5.96291 N，压力法向积分5.97070 N。软指／自由在635维加密指垫后，三面峰差均≤.00556%，接触面积仍差5.66%。[细垫原场](../../results/contact_H060_soft_free270_phase635_fingertips_received_4f20805d.json) [返90°的力向量](../../results/contact_H060_soft_sync_return90_actual634_received_4f20805d.json) 同步返90°松极：沿已测负向的两个末场，在同步接触算子下回放均脱指、恢复A形；本点新算了两步长的负曲率，本工况的641维完整谱未重算。[三态实读](../../results/contact_H060_soft_sync_return90_mapped_polar_641_release_4f20805d.json) |
| 0.8 mm软指／同步及软指／自由 | 同步去45°从622增至634维后，开口分力4.25050 N、总势0.02830275 J，较旧场差6.95%、8.81%。受持场最弱方向半步校准未通过。从该634维场松腰后，632维末场在两独立源驻定，余力7.79×10⁻⁸、最低曲率+.98925，幅比.999999998，回到自然A附近。松极留腰的641维末场已双源驻定，幅比1.000014、每指开口.000248 N、拟合RMS 5.80×10⁻⁵ mm，最低曲率−.000154处于分辨带。该局部释放单独取自去45°的实测父场。[两种释放](../../results/contact_H080_soft_sync45_actual_634_waist_and_polar_release_received_4f20805d.json) 下极自由去270°的原2999维场在G5×4096余力6.83×10⁻⁷；新增12相位后，第8归一方向的虚功为+0.371547 N·mm。经一次G5×4096真实下降步，3011维的完整余力从.371547降至.004735 N·mm；G5×512只提供搜索矩阵。该末步尚未驻定，本点独立源、面峰与谱留到平衡后读。原开口力9.65021 N和幅比0.08896限于2999维。[实测4096余力](../../results/contact_H080_soft270_3011_4096_search_budget_47450905019_4f20805d.json) [同步受持45°](../../results/contact_H080_soft_sync_held45_phase634_received_4f20805d.json) · [去270°的新增方向虚功](../../results/runs/47401285247/extension-1-contact-H080-soft-free270-actual-4096-pressure2999-plus-12-material-works/output/initial.json) |

0.8 mm固定指距、下极自由去50°。相同细指垫及罚256，从K16的837维场加密到K20的1041维场，每指开口15.87297→14.92032 N，仍差6.385%；同48×512上的中／外／内绝峰差4.839%／1.115%／1.917%。K20的两个独立源余力均过，最低曲率+.007869。[同角实际K20与K16](../../results/contact_H080_fixed_free_out50_true_K20_fine_kp256_4f20805d.json) 固定／同步返310°加入36个压区方向后，三面绝峰变化23.58%／35.08%／41.10%。在该3584维空间把角积分从512加到1024，同96×512上的三绝峰相邻差均<.014%；G5×1024本场驻定，G5×2048余力 $1.4153\times10^{-4}$ 仍超过 $2\times10^{-5}$。[同位移空间的两级角积分](../../results/contact_H080_fixed_sync_return310_pressure36_1024_actual_4f20805d.json)

五个实际受持场已在同材料、同自然面积权重下直接比较规定相位 −θ 与最接近的等距相位。用解析位置代替原256角插值，原RMS变化至多2.23×10⁻¹⁵ mm。捏端旋转量与最接近的瓣相位可分别查表。[实际位置与相位](../../results/contact_five_actual_material_positions_direct_isometry_4f20805d.json)

H150/.6 mm软指、下极自由去270°，从独立635维受持场分别松腰和松极。松腰的633维终态与近零最佳方位参考族位置RMS相差7.80×10⁻⁷ mm。松极后受压驻点含两个负方向；沿最低曲率的正负扰动均脱离双指，开口与压力积分归零，幅比恢复至1附近。受持峰的完整顺序履历仍按上表记录。[两个真实释放分支](../../results/H060_soft_free_270_actual635_waist_and_polar_releases_4f20805d.json) 同厚软指／同步返90°单独松腰也回到自然幅比.999999973，632维本点谱正；同一同步受持点松极后，实测受压负方向的正负两支均脱指，幅比回到1附近。[同步松极三态](../../results/contact_H060_soft_sync_return90_mapped_polar_641_release_4f20805d.json)[同步松腰](../../results/H060_soft_sync_return90_actual634_waist_release_4f20805d.json)

## 1 自然A的固定方位缩瓣

H150五厚及D150/0.6 mm各有五条已接合的25点定幅曲线。原48环F15空间内，H150/0.6 mm在0°缩瓣升能，30°约半幅出现0.03414315 J采样谷，45°、60°、90°正幅处随减幅降能，五支零端能均为0.04388293 J。增加独立材料方向后，H150/0.6 mm的五个半幅场，以及另四厚H150、D150/0.6 mm的25个半幅场，均有超门的允许方向虚功。H150/.2五角半幅也已各走69–70步，按0°、30°、45°、60°、90°，G3余力分别为.0018500／.0007765／.0014656／.0008596／.0008937；尚无本级最终G5或相邻能量比较。[原五个试场](../../results/source_receipts/H020_five_half_fields_actual_G3_search_budget_167_4f20805d.json) D150/.6的45°半幅在第190步通过G3，完整G5已累计531/556块。0°、30°、60°、90°分别在189/190/190/190步保留了本场位形、梯度、数值逆；四场G3余力仍高于2×10⁻⁵。本空间五场的独立能量和表面峰比较仍待完成。[D件四个未驻场与45°积分进度](../../parameters/D150_half_fields_actual_189_190_and_45_source_531_4f20805d.json) [五幅图与原能量](../../REPORT.md) · [25个原场的双源虚功](../../results/source_receipts/H150_D150_25_actual_fixed_half_material_fields_4f20805d.json)

在六份原F15定幅表的750条记录中，0°的六种壳各在零幅达到最高能，另24条曲线的最高采样能均位于满幅。各30°曲线在半幅内部出现谷值。[每条25点的最大增量](../section11_measured_comparisons_4f20805d.md#从满幅减至零幅的最大采样升能)

在固定30°、放松幅值的六个低幅驻点，F15与F5所得低幅到双零端的势增长全部相差<.159%；低幅场的九项响应有52/54项差<2%。两项超差均在H150/.1 mm，膜能4.889%、中面绝峰7.000%。六个差值限定任何连接对应端点的路径必须达到的能量，内部鞍的位置与能量另由相连平衡支确定。[六场同控数据](../../results/source_receipts/six_actual_30deg_low_fields_to_zero_4f20805d.json)

45°近零幅时，六个真实场与同尺寸参考形B经刚体配准后仍有4.94–45.30 µm的面积加权RMS形差，为相应壁厚的4.94%–5.81%。六个端点的三项能量、四项应变峰在原F15与固定F5两空间间均相差小于2%。中段能量及相邻位移空间仍按各自实场判断。[六场配准与能量](../section11_measured_comparisons_4f20805d.md#近零幅场与参考形b的距离)

多个90°满／零幅锚点已经闭合经向位移加密这一轴，包括H150/0.1和0.2 mm两态及D150/0.6 mm满态。H150/0.8 mm满态外峰在4107→4239维由0.01243501变为0.01242781，相邻差0.05796%。近零力矩、反力及其他空间方向另行核对。[三处先前锚点](../../results/source_receipts/H150_three_actual_4371_and_4173_peak_fields_4f20805d.json) · [五场相邻比较](../../results/source_receipts/five_actual_same_control_4503_4107_3975_meridian_fields_4f20805d.json) · [0.8 mm外峰](../../results/source_receipts/H080_measured_full_4107_4239_exterior_4f20805d.json)

## 2 各方位的临界厚度与尺寸

自由壳尺寸按 $c$ 同比缩放时，保持 $h/L$、$C/C_0$ 与方位不变，膜能、弯能及对应井鞍能差均乘 $c^3$。已存在的相应折点壁厚按 $c$ 缩放，归一势垒保持不变。D/H尺寸比.82680014，D件.6 mm相当于H件.725689 mm。[模型推导与实际缩放读数](../section11_measured_comparisons_4f20805d.md#几何尺寸与壁厚的相似律)

0°自然A对任意正厚度都是零能全局极小，按满瓣谷消失的定义没有有限临界厚度。30°、45°、60°、90°的F15近满幅折点在M7→M9时厚度仍分别相差35.50%、34.80%、36.01%、34.65%。30°和45°的旧M9中心在新增24个可分辨材料方向上皆有真实虚功。60°原场的实弦系数完整保留后，增加共同材料方向，两源同一方向的虚功均为−9.47756×10⁻⁵，G5实步降能。随后在厚.00817852 mm、幅8.44416 mm处松弛至3736个可分辨方向的双源驻点，幅反力+35.0805 µN；膜能、中面峰及矩较原单弦场仍差10.47%、17.40%和2.29%。[增广固定幅实场](../../results/source_receipts/a60_actual_3745_section_and_single_chord_comparison_4f20805d.json) [60°同场增广读数](../../results/source_receipts/fold_a60_true_chord_common_material_descent_4f20805d.json) 增广空间里，已测若干定C截面的松弛反力、刚度随厚度减小；90°薄侧已在同一分支接得实井和鞍；各方位的有限临界厚度和相邻位移加密仍待核。[30°实截面](../../results/source_receipts/a30_actual_material_G3_sections_and_partial_tangent_4f20805d.json) · [45°固定厚度的13处截面](../../results/source_receipts/a45_joint_fixed_wall_thirteen_measured_G3_sections_4f20805d.json) · [90°五个截面](../../results/source_receipts/a90_joint_actual_five_positive_G3_sections_4f20805d.json)

同一冻结位形的膜能正比于厚度，弯能正比于厚度三次方。旧F15的45°半幅在各厚度分别松弛后，相邻膜能对数斜率3.48–3.85，弯能斜率2.91–2.97。625个控制下的2500次冻结场交叉试值仍属于原场与原积分，尚未给出增广模型的全局下界。[五厚度的系数与试值](../relaxed_fixed_path_thickness_readback_4f20805d.md)

## 3 只控方位的去返

**位移空间。** .6 mm去程首5°在增36个半步材料方向后，经3038维校正达到双源门。两种积分下，固定控制的九项响应相邻差均<2%，最大0.03089%。去程10°、15°、20°也已各自核对相邻空间九项响应，两种积分下均相差<2%。整圈角步对照沿用原F5空间。[三处实际控制](../../results/runs/47498768423/extension-1-H060-outgoing-10-15-20-measured-F2p5-material-responses/output/material_near_A_summary.json) [新增方向的原场测量](../../results/source_receipts/H060_first5_F2p5_actual_material_work_4f20805d.json) · [独立双源与九量](../../results/source_receipts/H060_first5_measured_F2p5_stationary_response_4f20805d.json)

H150/0.6 mm的5°步已完成73点。末场59,392个材料点相对自然A刚体配准RMS差4.62×10⁻⁹ mm、最大差1.07×10⁻⁸ mm。2.5°步已完成145点。零参考取绝对差，73个同程控制的657项中有562项相对差≤2%、81项相对超2%、14项细级分母为零。超差项的幅、矩、总能及应变最大绝对差分别为1.07×10⁻¹⁴ mm、1.42×10⁻¹⁶ N·m、2.13×10⁻¹⁷ J及1.82×10⁻¹⁰。细步72对同角去返中，71个去程非零参考的三项能量、四项应变峰均通过2%。粗、细闭圈功分别为+2.866×10⁻⁸／−1.370×10⁻⁸ J，九个全圈峰值的角步差均<.000042%。[材料位置](../../results/runs/47466863228/extension-1-H060-actual-canonical-step5-closed-cycle-natural-A-material-distance/output/closed_cycle_geometric_distance_to_A.json) · [5°完整圈](../../results/source_receipts/H060_actual_step5_complete_return_to_zero_4f20805d.json) · [2.5°完整圈](../../results/source_receipts/H060_actual_fine_return_to_zero_and_full_angle_step_comparison_4f20805d.json) · [F15完整圈](../../results/free_shell_H060_complete_5deg_actual_phase_cycle_received_4f20805d.json)

H150/.1 mm已从自然A去至160°，33点，末幅6.69583 mm、总能.099380 mJ；去165°第65步的两源余力3.97×10⁻⁵。[末场与原前驱](../../results/source_receipts/H010_outgoing160_and_actual_165_iteration65_4f20805d.json)

H150/.2 mm现有完整73点。返0°幅比.9999999251、壳能8.9463×10⁻¹⁷ J；35对非零参考的三能和四面量均相差<2%。同角幅、矩最大绝对差5.34×10⁻⁶ mm、5.66×10⁻⁷ N·m。在5°角步上，离散圈功相当于峰壳能.00617%。45°零面的3002维固定S截面最低曲率+.00108702。[完整去返](../../results/source_receipts/H020_actual_step5_complete_return_to_zero_4f20805d.json)

H150/.8 mm已从0°至180°、返140°，45点。新回的六对同角九量最大相对差为.0001371%。返135°第33步余力2.1010×10⁻⁵，尚未过2×10⁻⁵。[末六角及断点](../../results/source_receipts/H080_actual_six_return_fields_through140_and_135_stop_4f20805d.json)

D150/0.6 mm的5°步45°两源单边余力1.5153×10⁻⁶，3002维截面最低值+0.01402988；由D件自己的40°改走细步，42.5°得0.624919 mm、0.04302226 J，细步45°经边界校正后两源单边余力均为1.212×10⁻⁶。粗细两场在同材料位置的RMS差1.324×10⁻⁸ mm，每种源积分的十项同角比较均为八项通过，近零幅和矩的相对差超门，绝对差为2.106×10⁻¹⁶ mm、4.412×10⁻¹⁸ N·m。细步场未另作谱。D150/.6 mm的5°步已经180°返回0°，73个状态均双源驻定。36对同角九量中278/324的相对差≤2%，46个例外集中于零平台与返0°。全圈最大的同角幅、能、矩绝对差分别为1.25×10⁻⁶ mm、3.10×10⁻¹⁴ J、1.48×10⁻⁷ N·m，圈功−8.69×10⁻⁹ J。[逐角对照](../../results/source_receipts/D150_actual_step5_complete_return_to_zero_4f20805d.csv) H150/.4的5°步已走完73点。36对同角九量共324项，281项相差≤2%，43项的相对例外集中在零幅平台和返0°近自然态，幅／矩／应变绝对差分别≤3.56×10⁻¹⁵ mm／2.84×10⁻¹⁴ N·m／7.37×10⁻⁹。离散圈功3.28×10⁻⁸ J。返0°两源外面及跨面峰仍有2.179%相对差，对应绝对应变差1.61×10⁻¹⁰。[.4 mm完整原圈](../../results/source_receipts/H040_actual_step5_complete_return_to_zero_4f20805d.json) [D/H同控及D去返](../../results/source_receipts/H_D_actual_phase5_same_thickness_shared_out180_return155_4f20805d.json) · [H150/.4去返](../../results/source_receipts/H040_actual_outgoing180_return150_and_boundary_lifts_4f20805d.json) [0.1 mm逐点记录](../../results/runs/47404844908/extension-1-H010-actual-35deg-iteration65-cached-G3-inverse-continue/output/path_summary.json) · [0.4 mm边界](../../results/source_receipts/H040_actual_outgoing45_zero_face_4f20805d.json) · [0.2 mm去程至145°](../../results/source_receipts/H020_actual_phase_prefix_to_145_and_150_iteration49_4f20805d.json) · [0.8 mm边界](../../results/source_receipts/H080_actual_outgoing45_zero_face_and_positive_phase_section_4f20805d.json) · [D150同角实场比较](../../results/source_receipts/D150_measured_fine45_vs_coarse45_4f20805d.json)

## 4 高幅逃逸垒

H150规定等距族的参考弯垒为 $B=0.168745121242193(h/0.6\,{\rm mm})^3$ J。90°、0.005 mm、原64环K65的M5实鞍减井相当于参考弯垒的85.00380%，M7为27.01198%。将旧井、鞍嵌入M9并增加材料相位后，两场均有可行下降方向。0.6 mm位于原F15四个非零方位近满幅折点的厚侧，增广临界厚度仍待第2项核验。[原M7同厚两根](../../results/fold_a90_actual_K65_M7_common_h005_received_4f20805d.json)

同一0.005 mm、M9加24个材料方向，$C=6.75935793$ mm处的局部松弛反力极小为+7.53033×10⁻⁶ N。左右实际测点的反力也为正，G5径向刚度分别为−1.29704×10⁻⁷和+2.22367×10⁻⁷ N/mm，两个独立积分规则的六个3736维定幅截面全部正定。此厚度的三个点未夹住反力根。[同厚度极小及两翼的实际两源结果](../../results/runs/47422392463/extension-1-fold-a90-h005-joint-24-measured-reaction-minimum-and-flanks/output/fixed_wall_force_profile.json)

90°、.00218 mm的三个定幅截面双源反力依次为正、负、正。从共同中间场沿幅值连续往两侧校正，G5实鞍／井位于6.992494／8.052866 mm。定幅3736维切面均为正，径向刚度分别−.204736／+.297511 µN/mm。两根分能差为膜+.901925 nJ、弯−.857439 nJ，势垒.0444863 nJ，等于同厚规定族弯垒的.549642%。G3与G5的能差相对差2.41×10⁻⁸；该处归一势垒对 $\ln h$ 的局部斜率−.22287。相同增广空间的两源局部折点为.0022636134 mm，待核厚侧与相邻位移空间，薄极限仍开放。[双源折点中心](../../results/runs/47510675329/extension-1-a90-read-original-G3-G5-coupled-fold-centers-and-resolution/output/measured_90deg_coupled_fold.json) [同支局部厚度导数](../../results/source_receipts/a90_h00218_local_thickness_derivative_of_normalized_barrier_4f20805d.json) · [同支井鞍及三项能量](../../results/source_receipts/a90_h00218_connected_internal_well_saddle_and_barrier_4f20805d.json)

30°、厚.00365 mm的三个4648维截面在幅5.41537、6.76198、8.10860 mm处分别得G5反力+0.10203、−0.16219、+0.19133 µN。两源反力与各场线性余力传播区间均保留三个符号。各点分别从其同幅原场降厚，左鞍和右井仍待沿同一支分别接出实际反力根。[实测三截面](../../results/runs/47464102611/extension-1-fold-a30-K81-M9-plus24-h00365-two-real-sections-and-conditional-third/output/fixed_sections.json)

45°、厚.00285 mm时，三个正定截面在幅5.03293、7.45684、8.26481 mm的G5放松反力为+.68560、−.13847、+.11976 µN。两源及余力传播估计均保留符号。各点从自己的同幅场降厚。从同一中间场，左支实接鞍6.60627 mm，右支实接井8.07642 mm，G5径向刚度分别为−.31214、+.49876 µN/mm。鞍减井1.35542×10⁻¹⁰ J，占本厚规定族弯垒1.33434%。定厚两根已收，折点厚度及空间比较待测。[实鞍、井与势垒](../../results/source_receipts/a45_h00285_connected_well_saddle_and_barrier_4f20805d.json) · [左支双源反力括区](../../results/source_receipts/a45_h00285_continued_saddle_bracket_4f20805d.json) · [连接右井](../../results/source_receipts/a45_h00285_connected_near_full_minimum_4f20805d.json) [实截面与余力估计](../../results/source_receipts/a45_h00285_joint_three_measured_sections_and_reaction_brackets_4f20805d.json)

60°、.001908991 mm自同一中间场向两侧续至8.01998、8.75837 mm，三个固定截面的径向刚度均正。8.44416至8.75837 mm夹住由负转正的反力；已测左侧仍为负，鞍、井两根的能差待测。[三个实际截面](../../results/source_receipts/a60_actual_3745_wall_reaction_and_three_positive_thickness_sections_4f20805d.json)

## 5 原报告的边界名称

第3节为整条规定材料相位族；第4.1节逐点零位移对应硬夹具或胶接固定；第11节手持按极片的平均姿态或软支撑施控。原受控数值已按各自边界注明，本项已完成。[工程报告](../../REPORT.md)

## 哪些误差关系到用户所问量

补算前的第9.1节与本轮第11.1、11.6节分别说明了旧硬夹具和新增手持、自由幅值的验收对象。下表把工程结论绑定到实际报告的量。原脚本的严格全局、区域及联合通过数继续按原定义保存。[补算前第9.1节](https://github.com/Rogerhu12/math-research-public/blob/e023679fe0d13b2f7a155187a7b48a8e156fba46/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPORT.md#91-验收口径) · [新增手持输出量](../../REPORT.md#111-手持的边界条件与输出量) · [新增结果的验收](../../REPORT.md#116-新增结果的验收与来源) · [手持数值量和必要核对](../HAND_CONTACT_4f20805d.md)

| 对象 | 核验哪一个量 | 如何解释超差 |
|---|---|---|
| 旧硬夹具、胶接固定以及原规定路径 | 保留原门。非线性受控态投影驻点2×10⁻⁵、能量/力矩1%；跨面全域最拉、最压主应变及VM峰2%。另核内外两面在全域及实际夹圈的绝对主应变/VM共八项；有C¹夹缘才有相应非零单侧迹。 | 六个旧工况保持原验收。原9.1已明确较小的有符号面峰另存作辅助，并保留H150/45°内夹圈较小拉峰差2.02426%的实例。 |
| 新手持及自由壳路径 | 对明确要给数的总能及膜、弯分项、力矩、瓣幅、手力，按相应物理分支、角度及相邻级直接核对2%。全域最大膜应变按中面主应变最大绝对值；内、外表面各取该物理面最大绝对主应变，同时保存控制的拉压符号、全域拉峰和压峰。 | 三个绝对峰任一超过2%就不能把该峰作收敛结果；一面的已过峰不能掩盖另一面。若结论分别引用某一拉峰、压峰、手指分力、能垒或反力等，须对实际引用量直接验收。即便总能已过，用户所问的膜能未过仍要明列。 |
| 区域分解及独立峰搜 | 保留六个全域带符号中/外/内面极值、所有帽/肩/赤道/接触区小项的粗值、细值、绝对差及原相对门。若区域控制所报全域峰、可能漏掉决定性热点，或用来判断局部压痕、接触、失稳和跳变，则须核相应区域或事件的观测。 | 在远离控制热点的区域，一个很小的反号极值自身变化较大，须以失败诊断保留。已经以独立网格定位并核过的必要全域峰、力矩等可各自判定；严格全区域联合门仍记原结果。若声称该区域本身已达2%，其失败不能略过。 |
| 零量、循环与稳态分类 | 非零必要量用细级绝对值作分母；近零另列绝对误差与物理尺度，用预先约定的分辨率或确切对称性说明。对释放、滞回或跳变须核相应两支、事件角段、接触状态及步长；本征惯性和余力用于稳定与驻点。 | 不把数值近零硬记为相对通过，也不单据一个小分母判定材料不稳。局部积分已通过只封该轴。任何特定面的疲劳/屈服、应力或位置若要另作数值断言，须有对应量和材料依据。 |

H150/.2的30°、60°、90°半幅场均已达到两源余力门。与原材料空间相比，中面峰依角仍差2.05%、4.27%、6.15%，30°的幅反力还差3.27%。0°和45°各自接原场继续。[三个驻定截面与两个断点](../../results/runs/47491015309/extension-1-H020-five-half-fields-short-G3-search-from-measured-force-and-inverse/output/joint_results.json)
