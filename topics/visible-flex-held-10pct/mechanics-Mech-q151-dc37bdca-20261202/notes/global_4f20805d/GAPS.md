# q151 薄壳工程验收缺口

## 仍须完成的原七项和两邻点

[报告 §11](../../REPORT.md#11-瓣幅路径与厚度依赖)中各场依原驻定及相邻两级核对，力矩单位 N·m，手指开合反力单位 N。短步积分比例只表示已保存的材料工作。

| 工况 | 最新实际接收 | 尚未通过的原门 |
|---|---|---|
| H020软/自由295° | 15步，r=.000217243224，i15双短步1856/2218 | 驻定、源、原中面空间11.99% |
| H040固定/同步返105° | 79步，四正权源r≤.000019381；17量面网差≤.000365% | 旧512同源644→650外/内差16.6024%/15.3250%；待核同正权源644 |
| H040软/自由270° | 16步，r=.249359294；尚有一个1689/2218试点 | 驻定、源/面、原外/内空间17.75%/17.48% |
| H060固定/自由80° | 4197三源已驻，4221接受1步，r=.07661728，下一组643/4436 | 原4221列实测完成；4221驻定与4197→4221共同中面待核；[旧中面2.0489539%](../H6_80.md) |
| H080固定/自由50° | 67步；四源余力≤5.02247e−6；48×512→1024同场17量最大差.001401% | 旧1866与新1869混合积分中面差3.14514%；同规则1866受理1步，r=.000987873未驻 |
| H080固定/同步返310° | 15步，G3、G5/4096原3599列r≤1.406377e−5，48→96同场11包络量与6有号量差≤.078% | G5/8192余力2.09961×10⁻⁵超限，G3、G5/2048余力.000287988、.000281199均未驻 |
| H080软/同步90°，657 | 61→67步，r32=8222.284，末18列的峰值交替变化 | 新场驻定、原654→657共同中面，旧源与外内峰沿用 |
| H080软/自由265° | 八步，原3023列r=.00249426781，双试点4291/4436 | 驻定、源/面、270°峰两侧原核对 |
| H080软/自由275° | 六步，原3023列r=.06438224177，双试点1238/4436 | 驻定、源/面、270°峰两侧原核对 |

上述 80°、265° 与返310° 的新增小表来自[原计算输出](../../parameters/held_original_field_tables_735_744_4f20805d.json)。在工程目录运行 [脚本](../../scripts/held_original_field_tables_4f20805d.py) `python scripts/held_original_field_tables_4f20805d.py parameters/held_original_field_tables_735_744_4f20805d.json DIR` 可从 DIR 中以编号命名的原始 ZIP 取出。

## 0.8 mm 软指自由两邻点的原方向

[原七级控制与刚度](../../results/runs/48606231236/extension-1-H080-free-keep-K16-and-recover-K20-from-48601438220/output/actual_H080_free_seven_dispatches.json)已恢复至M20。用2961个基列、24个增补列、36个压力方向和两个开合自由度[重投影保留的十个状态](../../results/runs/48611271784/extension-1-H080-soft-free-measured-3023-columns-at-265-and-275-after-5-3-accepted-steps/output/actual_H080_free_original_3023_directions_on_both_held_neighbours.json)，分组投影与整矩阵乘积最大绝差1.90×10⁻¹⁵以内。265°第5步、275°第3步原投影峰分别在从零计的5、1249列，约为驻定门槛的79、4092倍。265°第3步曾低至.000680760，但仍未驻定；即使势能下降，余力也不必单调减小。表中已改用原投影实测值。

[从K12开始核对原矩阵](../../results/runs/48588144007/extension-1-H080-free-M20-recover-original-directions-for-the-265-and-275-fields/output/original_H080_free_base_seven_stages.json)。首级自然刚度逐字节相同，控制行不同，未签收K12的允许方向。沿用五个已核刚度块，独立核对各级控制行与原列；这是坐标恢复，不能替代受载驻定。

[原K12与K16](../../results/runs/48594991472/extension-1-H080-free-resume-M20-directions-after-0-complete-restrictions/output/actual_H080_free_seven_dispatches.json)的控制、刚度和方向均已恢复。K20在同一无AVX512F的环境中控制、刚度均未命中，对这一级未签收。

## 0.8 mm 软指同步90°

[第61至67步](../../results/H080_sync657_projected_force_and_accepted_work_61_to_67_4f20805d.json)。第64至67步原652个方向中，绝对峰都在第649列（从0计），有号值分别为+131.17、−8222.87、+131.15、−8222.28。第67步前632列峰.02339008，两指行程方向峰.00275920，均高于原门槛。第66→67步成对功−1.01535×10⁻¹⁰ N·mm，降能不保证余力逐步下降。来自运行48569400177的16446002698.zip。执行 `python scripts/H080_sync657_projected_force_and_accepted_work_61_to_67_4f20805d.py --archives DIR`，使用[原运行参数及归档](../../parameters/read_H080_sync657_after_61_steps_and_the_first_unassigned_ray_4f20805d.json)。

[新方向的二次型核对](../../results/runs/48620487444/extension-1-H080-sync657-original-652-form-and-radius-round-trip-on-three-matrices/output/H080_s657_measured_quadratic_forms_for_future_directions.json)。取原半径候选10⁻⁴，第52、56、61步的原652维矩阵预测降能分别为2.380832、2.381058、2.380933 ×10⁻⁶ N·mm。按原双精度条目作精确乘加，三次回代相对模型降能的误差均低于2.27×10⁻¹⁴。此处没有新材料试点，不能据此认定新步已受理。

[旋转末18个方向后回代](../../results/runs/48609275551/extension-1-H080-sync657-rotate-18-with-exact-small-products-and-original-step-check/output/H080_s657_three_models_rotated18.json)，保留两个指行程交叉项。第52、56、61步在原范数半径10⁻⁴下预测原余力峰.011988、.011994、.011995；原坐标与旋转坐标的模型降能相对差最大1.12×10⁻⁵。半径10⁻³时该差1.34%–2.45%，三次均拒用。第61步候选预测降能2.381×10⁻⁶ N·mm，尚不能用作真实受理步。


[第48至52步原局部模型](../../results/runs/48508920872/extension-1-inspect-H080-sync657-saved-652-models-and-W-step-scale/output/H080_sync657_actual_622_saved_models_and_same_ray_comparison.json)中，52步的652维矩阵最大/最小对角元为 3.436282e+17/0.967012，最大者是增列末项（从0起649）；对应 W 列范数 7.974278e+7。这个比值随坐标选取而变，不是材料刚度比。原移位步范数只占搜索半径 0.988289%，移位项占负斜率 99.999876%。因此另用最近三个实际受理对的方向与曲率核对首次未存步的搜索半径；模型预测本身不决定受理。

[第61步](../../results/runs/48568366750/extension-1-read-H080-sync657-measured-search-and-original-dot-product-checks/output/actual_H080_sync657_saved_basis_positive32_epoch.json)：32阶正权积分，膜1.043483、弯89.727983、总势190.705039 mJ；两指9.983076、9.983291 N。相对第52步，最大投影余力从0.02402166降到0.02402145，仍远超门槛。该场不能替换较低阶已驻定解。

[第52步方向斜率](../../results/runs/48568366750/extension-1-read-H080-sync657-measured-search-and-original-dot-product-checks/output/H080_657_saved_basis32_readback_arithmetic_001.json)在构造时与恢复后试步时都由相同652个分量求点积，两次结果差4.04×10⁻²⁸，按各项绝对值估出的复算容差为3.90×10⁻²⁴；两次斜率代入都给出同一降能判定和搜索半径分支。容差只用于点积复算，不放宽降能或余力要求。

[三个局部矩阵的原半径比较](../../results/runs/48606761925/extension-1-H080-sync657-compare-the-three-signed-models-from-the-original-direction-pages/output/H080_s657_three_saved_equilibrated_models.json)：在第52、56、61步，对称缩放仅用于方程求解，步长、模型和余力均在原坐标计。在半径10⁻⁸内，重选方向与沿原方向延长预测降能同为约3.396×10⁻¹⁰ N·mm。半径10⁻⁴时，三场预测余力峰约.012，线性系统的原坐标余差仍为.000105–.000165。半径10⁻³时，三组正移位解均未到半径，未通过可信度检查。原近似壳矩阵的最大对角元2.5445，经原48个更新后达3.4364×10¹⁷。这些是局部二次模型比较，无新平衡。

[61个已存壳割线对](../../results/runs/48608058666/extension-1-H080-sync657-measure-the-48-plus-13-SHELL-update-scales/output/H080_657_signed_shell_secants.json)：原提案矩阵最大对角元在第一次更新从2.54450变为1.13071×10¹⁷，第二次变为3.43641×10¹⁷；第48步矩阵逐位复现。每一次壳投影变化绝峰都在原下标649。若更新前矩阵正定，BFGS中扣掉旧方向后余项半正定，故新矩阵最大特征值至少为 ‖y‖²/(sᵀy)。第一次和第二次由此项得到的数值分别为1.18229×10¹⁷和3.59317×10¹⁷。它们是原坐标下提案的尺度，不是壳屈曲谱。

## 0.8 mm 固定指距同步回程310°

[G5/8192](../../results/runs/48618118933/extension-1-H080-return310-same-step-15-supplemental-rule-g5t8192/output/H080_return310_step15_supplemental_material_rule.json)在同一第15步的3599列上，最大余力为 $2.09960985\times10^{-5}$，在第3599列，正号。超过 $2\times10^{-5}$ 约4.98%。原36列的峰为 $4.66150505\times10^{-6}$。在此场上只加密周向材料积分，三能、三应变绝对峰和上、下、合矩均过2%，最大差为中面峰的.006006%（分母取8192级）。两侧开力13.2707488和13.2656122 N。该结果未过驻定门槛，不能当成8192级的新平衡解。复算见[运行48618118933](https://github.com/Rogerhu12/math-research-public/actions/runs/48618118933)、[积分脚本](../../scripts/H080_return310_hold_step15_and_refine_only_material_quadrature_4f20805d.py)和[参数](../../parameters/H080_return310_supplementary_3599_g5t8192_4f20805d.json)。

[G3/4096](../../results/runs/48618118933/extension-1-H080-return310-same-step-15-supplemental-rule-g3t4096/output/H080_return310_step15_supplemental_material_rule.json)在第15步原3599列余力 $1.40630621\times10^{-5}$。与 G5/4096 同点相较，三能、三峰与三矩最大差 .012095%，在内面。高斯阶数与极帽分片同时改变。此前2048角点两级的驻定失败仍保留。

[第15步在原指令环境的接触重放](../../results/runs/48610810184/extension-1-H080-return310-replay-the-current-contact-only-in-AVX2/output/actual_H080_return310_step15_original_contact_and_columns.json)已逐位一致，主源原3599列峰1.40637695×10⁻⁵，原36列峰4.61329337×10⁻⁶，过本源。[同一位移的G3/2048](../../results/runs/48602904283/extension-1-H080-return310-load-accepted-endpoint-before-original-g3t2048/output/actual_H080_return310_step15_same_field_in_original_directions.json)三能三应变相对差最多.012095%，三矩相对差不足4×10⁻¹⁰，但完整余力峰2.87988209×10⁻⁴（从0计3598），压力36列2.36097408×10⁻⁵，均超2×10⁻⁵。故能、矩和表面量接近不等于在此积分源下平衡。

[保持G5只改角点](../../results/runs/48602904283/extension-1-H080-return310-load-accepted-endpoint-before-original-g5t2048/output/actual_H080_return310_step15_same_field_in_original_directions.json)。第15步同一场在2048点的原3599列最大余力为2.81199348×10⁻⁴，仍在从0计第3598列。原压力36列的峰为2.35539307×10⁻⁵。两个峰都超过2×10⁻⁵。与4096点相比，膜、弯、壳能及中外内绝对应变六量相对差至多.000012658%，上、下、合矩相对差不超过3.188×10⁻¹⁰。对照G3/2048可知，仅把径向阶数升到5仍不能让2048角点通过驻定门槛。


[共同面网的三场比较](../../results/H080_return310_three_fields_on_common_face_4f20805d.json)（在本工程目录运行 `node scripts/H080_return310_three_fields_on_common_face_4f20805d.cjs`）。表中A、B为原G5/2048的3596、3599场，C为新G5/4096第15步3599场，仅在本表用这三个代号。统一取11个包络量和三面六个有号极值，分母为右端场绝对值。各场按各自峰位取值。后三行均用96×512面网，只有第二行能隔离位移空间效应。

| 比较 | 中面绝峰差% | 外面绝峰差% | 内面绝峰差% | 17量最大差% | 含义 |
|---|---:|---:|---:|---:|---|
| C 48×512→96×512 | 0.000214 | 0.017532 | 0.001400 | 0.077967 | 同场读面 |
| A→B | 0.000107 | 0.184122 | 0.138824 | 0.187877 | 同源位移空间 |
| B→C | 0.000451 | 0.071207 | 0.053967 | 0.073137 | 同维数，独立场 |
| A→C | 0.000558 | 0.255198 | 0.192716 | 0.260877 | 空间与源同时改变 |


[第15步原3599列](../../results/runs/48602904283/extension-1-H080-return310-load-accepted-endpoint-before-original-g5t4096/output/actual_H080_return310_step15_same_field_in_original_directions.json)：G5/4096全列峰1.40637686×10⁻⁵，原压力36列峰4.61328992×10⁻⁶。控制误差1.94×10⁻¹⁶。同场48×512→96×512的11量最大差.0779672%（弯能），细网中面/外/内绝对应变峰.265809%/1.468184%/1.930039%，外/内等效应力30.2592/33.7380 MPa。接触重放的提案投影差1.426×10⁻¹¹、能差−1.111×10⁻¹⁵ J，故该次驻定为真而逐位重放未过。读面网、独立积分源和相邻位移空间分开判断。

[原续算场](../../results/runs/48566008330/extension-1-H080-return310-physical-trial1172-and-measured-pressure-coordinates/output/return310_current_measured_physical_field.json)：第15个受理场，步长因子 .04736715524。G5/4096膜9.940268、弯92.466854、接触.292480 mJ，幅比1.395924。两指13.270749/13.265612 N；上/下/合矩−.198919098/−.205445311/−.404364410 N·m。积分点中面、外压、内拉绝峰.265794%/1.468174%/1.930048%。提案最大余力1.406377×10⁻⁵（原3563列中），另36提案列4.613293×10⁻⁶。[独立读回](../../results/runs/48603409137/extension-1-read-H080-return310-after-14-physical-steps-and-962-material-blocks/output/actual_H080_return310_measured_trial_and_new_pressure_coordinates.json)核对15步和实存梯度，未据提案判定原空间已驻。 [原验收规则](../../scripts/contact_H080_fixed_sync_return310_correct_the_actual_4096_material_residual_4f20805d.py)。

[按原M24矩阵重建36列](../../results/runs/48578184113/extension-1-H080-return310-check-missing-36-at-the-original-material-border/output/actual_H080_return310_original_pressure_border.json)：两片压力窗不变，在原生向量指令环境生成的3555×36交叉块、36×36自身块及两块增列矩阵均与原件逐字节相同。由此恢复了原36方向。现场重新组成的七行控制与原控制有2.22×10⁻¹⁶的最大绝差，后续仍用原实存控制。此步未积分受载壳或推进平衡。第14步原3563个方向的余力已超门。[原矩阵与投影重放](../../results/runs/48585297015/extension-1-H080-return310-all-3599-original-columns-at-accepted-step-14/output/actual_H080_return310_original_3599_directions.json)：原七行、3599列和自然矩阵均已核回原哈希。同点接触重算后的余力投影与原保存值最大差1.4331×10⁻¹¹以内，接触能差1.121×10⁻¹⁵ J；用同一合力把36列换回去，其他3563列的投影变化为零。未逐位重现保存的接触投影，故不作为原全向量受理读数。

[第14步全列投影重放](../../results/runs/48595400720/extension-1-H080-return310-contact-replay-and-original-pressure-change-at-step-14/output/actual_H080_return310_original_3599_directions.json)：另一向量指令环境下原提案余力与保存值逐位相同。装回原36列，原3563项全部不变。原36列最大绝值5.52275618×10⁻⁶，原3599列最大绝值3.779423986×10⁻⁵（第2列，负），未驻。两次数值重放的全列峰值绝差6.713×10⁻¹³，36个压力投影最大绝差3.462×10⁻¹²。

[原试点及续算](../../results/runs/48561422063/extension-1-read-H080-return310-after-the-held-trial-and-fresh-pressure-directions/output/actual_H080_return310_measured_trial_and_new_pressure_coordinates.json)：步长因子0.313178352321的试点获接受；新场膜9.940269、弯92.466853、接触罚能0.292480 mJ，幅比1.395924。原3563个已知方向中最大余力3.77942×10⁻⁵，单独已超过2×10⁻⁵；新算36个压力方向最大5.52276×10⁻⁶，不能据此填写原36方向。同步上、下极片力矩分读，两者相加为驱动矩。下一试点完成962/2218块，未作受理判断。

## 0.6 mm 固定指距 80° 的余力尺度

[4221方向第1步](../../results/runs/48632220464/extension-1-read-H060-free80-F51-after-the-128-short-pair-tiles-with-all-48-angles/output/actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json)采用 $10^{-7}$ 的[短步](../../results/runs/48632220464/extension-1-read-H060-free80-F51-after-the-128-short-pair-tiles-with-all-48-angles/output/H060_F51_moving_decisions_0000.json)，余力从 .0772180 变为 .07661728，仍未驻定。下一组两个试点在 643/4436，原共同中面差尚未消除。

[原求解器判步](../../results/runs/48562492346/extension-1-H060-free80-F51-continue-the-original-4436-tile-material-pair/output/search/step_0000/group_000/decision.json)：固定80°，在4221方向空间从同一父场沿已存方向试1、1/2步，总势分别增加687.211511、56.609603 J，膜能分别增686.878453、56.445531 J，均拒绝。这两点远离平衡，不是手持路径上的能垒。[原三点对同向试探的约束](../../notes/H060_80_membrane_cost_on_the_rejected_search_ray_4f20805d.md)：按离散Koiter膜应变对仿射步长的二次关系，步长因子.1时单膜能估计下限约.30518 J，已高于初始总势.14560 J；未在.1额外积分。对同一方向，即使用起点总势替代未知膜能的上界，也可[按三个读数排除连续步长区间](../F51_excluded_intervals_4f20805d.md) [0.11,0.67] 与 [0.70,1]；空档不判。[下一对步长](../../results/runs/48579561884/extension-1-read-H060-free80-F51-after-original-4436-ordered-material-input/output/H060_F51_moving_material_0000.json)为10⁻⁷和5×10⁻⁸，已完成128/4436块。[当前场](../../results/runs/48579561884/extension-1-read-H060-free80-F51-after-original-4436-ordered-material-input/output/actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json)仍为原4197方向解嵌入新空间，总势145.604442 mJ。旧求解器所用M28自然矩阵与原件不同，其余力上估不可用。原尺度的独立核对见下。

[原G5角网几何核对](../../results/runs/48583157840/extension-1-compare-H060-8192-geometry-on-all-48-phase-arguments/output/actual_H060_8192_all_48_angular_arguments.json)：8192角点，10组径向样本各取0°至176.25°间隔3.75°的48个相位。原六组位置及导数与两次分组计算全部相同，计时总和分别为143.62、24.50、24.22 s。此为几何抽样，不是平衡或空间收敛试验。正式积分仍逐区域、侧别、角度比对前两次及每512次调用，只在主进程按原序累计。

[完整4113列](../../results/runs/48589437449/extension-1-H060-free80-recover-4113-directions-from-registered-K12-and-natural-blocks/output/H060_measured_recovery_from_K12_to_the_two_angular_parents.json)：从原K12的621个方向开始，对K16/20/24、M12/16/20/24/28逐级核对上极六行、自然刚度、保留的旧列与新增方向。八级均命中各级的原数组摘要。末级4119×4113方向矩阵按128行分成33块保存在运行归档。K16/20/24使用第二套指令分派才重现控制行，M20用第二套分派才重现允许方向。

**[4221列同点实投影](../../results/runs/48596092826/extension-1-H060-free80-saved-gradient-against-the-original-4113-and-108-columns/output/actual_H060_4221_original_residual_on_a_saved_field.json)。** 原4197场嵌入后的初始物理总梯度，取同一档的壳力与接触力相加逐位核对。原4113列最大绝值4.30360864×10⁻⁷；含压力和前一次12列的4197列最大8.12410116×10⁻⁶，均过。放开最后24列，最大变为+0.0772180099723（从0起4204，即新增第8列），未过。双精度与64位有效尾数累加的全向量最大绝差1.207×10⁻¹⁵，已知108列与原值差≤5.56×10⁻¹⁷。由此定位到新增方向，而非先前4113列上估偏大。未重积分壳或重算接触，旧的尺度估计仅作对照。

**原场余力对归一化的敏感性。** 仅考察旧4113列中八次加密依次增添并逐位保留的3492列，K12→16→20→24，M8→12→16→20→24。取原控制分解及误差项，沿用旧列欧氏范数上估675；由控制基逆范数估计<5、原自然矩阵F范数估计<5.1×10⁹和后续限制差，累加列能量长度平方的改变量。在增列当级归一化长度平方≤2这一假设下，八块的投影余力估计均≤2.080 ×10⁻⁶。反解触及2×10⁻⁵的长度平方约299.83–300.86。这不是实测的列范数，也不覆盖最早621列，不改变原4113列上估或赋予新场驻定资格。[脚本](../../scripts/H060_angular_block_sensitivity_at_the_embedded_field_4f20805d.mjs) · [分块表](../../results/H060_angular_block_sensitivity_at_the_embedded_field_4f20805d.csv)。

[六行控制及原自然刚度](../../results/runs/48561860356/extension-1-H060-M28-reference-at-the-registered-natural-six-control-rows/output/H060_original_M28_reference_at_matched_control_rows.json)与登记原件相同，包括全部33个分块。原归一化方向中108列可以直接用于总力投影；4113列的旧基未直接恢复，可用原自然刚度估计其投影上界。[原尺度核对](../../results/runs/48563401793/extension-1-H060-recovered-M28-metric-on-the-embedded-physical-TOTAL/output/actual_H060_original_m28_metric_bounds_on_a_saved_F51_field.json)：仍是4197方向的原场嵌入4221方向。108个直接投影与前次逐一相差至多5.56×10⁻¹⁷；其中新增24方向的第8个为 +0.0772180099723，是门槛2×10⁻⁵的3861倍。单凭这一项就能判此场在新空间未驻定。其余4113列的最大投影绝对值数值上估为3.68278×10⁻⁵；上估超门本身不能判定这些列不合格，也不推翻原4197方向的实测验收。此核对不改变搜索步。

[8192角点几何核对](../../results/runs/48560006543/extension-1-compare-H060-8192-angle-jets-at-original-F51-order/output/H060_8192_angular_shoulder_jets_and_original_spline_comparison.json)：10组单环或双环样本，位置及一、二阶导数的6种求值结果逐组逐字节相同。只核对这些几何样本，未增加平衡场或材料积分。

## 0.8 mm 软指自由端 265° 的局部卸载

[第6–8步](../../results/runs/48632220464/extension-1-read-H080-free265-after-635-step-0005-and-1988-paired-tiles/output/actual_H080_neighbour_new_coordinates_field_and_material_searches.json)沿用原3023个方向，[余力](../../results/H080_free265_3023_after_five_to_eight_4f20805d.json)依次为 .000704816、.001181957、.002494268，下降能量未换来余力单调降低。第8步的双试点已完成4291/4436块。用下节相同的投影脚本，改取[此参数](../../parameters/H080_free265_3023_after_five_to_eight_4f20805d.json)，原基底及场分别来自16435832221.zip和16452235146.zip。

由270°已驻场向265°卸载，在原方向分别计算全步和半步。[第3步之后](../../results/runs/48520144653/extension-1-H080-free265-1937-tiles-at-the-signed-step-0003-finger-pairs/output/search/step_0003/group_000/decision.json)全步升1.864872 nJ，半步降.485188 nJ。[第4步之后](../../results/runs/48520144653/extension-1-H080-free265-1937-tiles-at-the-signed-step-0003-finger-pairs/output/search/step_0004/group_000/decision.json)全步升.298264 nJ，半步降.336072 nJ。后一个半步膜、弯、接触和指簧依次变化+68.264291、+343.932671、−6.234655、−406.298379 nJ。两个半步均通过原降能判断，直接总势差与分项增量之和相差不超过4.40×10⁻⁷ nJ，选择相同。两次的原尺度驻定判定均为否；不能按降能量级认定余力过门。这些是固定265°的求解迭代，不是手上转过5°做的功。

[四试点表](../../results/H080_free265_work_at_parents_3_and_4_4f20805d.csv) · [生成脚本（--check）](../../scripts/H080_free265_work_at_parents_3_and_4_4f20805d.mjs)；运行48520144653。

[第5场](../../results/runs/48572950256/extension-1-read-H080-free265-continued-pair-after-the-two-recorded-finger-values/output/actual_H080_neighbour_new_coordinates_field_and_material_searches.json)，两指开力9.553750、9.553734 N，上极矩+.120791208 N·m，幅比.337974。膜4.054576、弯83.728166、接触罚.301118、指簧91.279139 mJ，合计179.362999 mJ。第3→5场新坐标投影余力从.0507101降至.0363078，而原尺度上估从.0710486升至.0887768；上估并非原方向实测。下一对全步与半步已完成[1988/4436块](../../results/runs/48572950256/extension-1-read-H080-free265-continued-pair-after-the-two-recorded-finger-values/output/H080_new_coordinate_material_0000.json)，未作判步。

## 0.8 mm 软指自由端 275° 的搜索

[新增三场的原3023方向](../../results/H080_free275_original_projection_at_states_4_to_6_4f20805d.json)。第4、5、6步的峰依次为.07774226、.05435064、.06438224。第6步的峰位于从0计第6列，原压力、曲率、指簧各组为.02589779、.00262029、.02796089。幅比.3135152，两指9.53770/9.53768 N，上矩−.1119532 N·m。第5→6步的总势从179.402362降到179.400686 mJ，余力却回升。这个读数只说明局部修正进度。两种原方向投影的绝差均低于3×10⁻¹⁶，不能据此认定平衡。

在工程目录把归档按 ID 命名为 ZIP，目录记为 DIR。运行48568599335的16444638269.zip与基底运行48606231236的16435832221.zip使用原文。执行 `python scripts/H080_free_successors_in_the_original_3023_directions_4f20805d.py --plan parameters/H080_free275_after_three_original_projections_4f20805d.json --archives DIR`。参数沿用[已核基底](../../parameters/H080_free_neighbours_original_3023_projection_on_saved_5_3_4f20805d.json)，仅计算第3场之后的投影。

[第3个受理场之后的原决策](../../results/runs/48511871437/extension-1-H080-free275-resume-step-0003-and-538-paired-tiles/output/search/step_0003/group_000/decision.json)：沿既定方向，全步、半步的总势分别升0.08222216、0.00519675 mJ，两者均拒绝。[接着试0.213815749和0.106907874](../../results/runs/48563401793/extension-1-read-H080-free275-resume-step-0003-and-538-paired-tiles/output/H080_new_coordinate_material_0000.json)，已积3858/4436块，还没有新的受理场。步长是优化变量的比例，不是角度或加载量；这一步不能判断物理跳变。

## 0.2 mm 软指自由端 295°：极短试步中的抵消

[K12原输入恢复](../../results/runs/48566732984/extension-1-read-H020-K12-original-natural-metric-from-the-preserved-F15-geometry/output/actual_H020_K12_reference_from_preserved_material_inputs.json)：复用相同F15几何和基函数，按0.2 mm重新组装自然刚度。6×627的上极控制行、627阶自然刚度和627×621的允许方向都与原登记一致。原同步夹持的7行中，上极6行也给出同一个控制矩阵。此步未使用0.4 mm的刚度、未重算任何已接受场；从[原高阶矩阵](../../results/runs/48567555360/extension-1-read-H020-exact-intermediate-natural-matrices-from-the-K36-archive/output/actual_H020_historical_matrices_in_the_terminal_K36_archive.json)按原列顺序取子块，phase16、bulk20、bulk24的控制行与自然刚度也与登记相同（843、1035、1239坐标）。[三份原归档的上极控制行](../../results/runs/48564203999/extension-1-read-H020-H060-original-upper-control-columns-from-two-measured-frames/output/actual_upper_control_columns_from_preserved_matrices.json)按原材料坐标排列，另有K16、K20、K24、K28、K32与原登记完全相同；该组K36候选均不同。[K16](../../results/runs/48569903776/extension-1-recover-H020-staged-reference-with-exact-K12-controls-and-embedded-blocks/output/original_natural_K16_current.json)：同一保存网格在AVX2下重建，现场控制行与已恢复原行的最大相对差8.88×10⁻¹⁷；代回原控制行后，自然刚度仍非原件，不能沿用后续基底。[K36两种补列](../../results/runs/48569903776/extension-1-recover-H020-staged-reference-with-exact-K12-controls-and-embedded-blocks/output/observed_H020_exact_natural_frame_by_stage.json)也未匹配。

[逐级恢复结果](../../results/runs/48571347196/extension-1-recover-H020-verified-K16-native-configuration-after-the-K12-original/output/observed_H020_exact_natural_frame_by_stage.json)：K12、K16、phase16、bulk20、K20、bulk24、K24、K28、K32、K36十级全部匹配。复用原K12和已保存的两个bulk级，phase16采用原AVX2配置和原控制、刚度，其余在具备AVX512F的机器上按原程序构造。K36最终控制行6×1863、自然刚度1863×1863、允许方向1863×1857，未重算已接受平衡。这些是1931方向计算的输入，不改变第14步的余力。

第14步受理场之后，沿原方向作两次试探。下表以同一受理场为零，单位 J。净功差取逐块补偿和，不能从下表的舍入分项相加还原。

| 步长因子 | 膜 | 弯曲 | 接触罚能 | 指簧 | 总势差 |
|---:|---:|---:|---:|---:|---:|
| 6.537818e-6 | -8.539679e-12 | 6.953237e-11 | -2.596669e-11 | -3.502834e-11 | -2.334555e-15 |
| 3.268909e-6 | -4.269928e-12 | 3.476571e-11 | -1.298339e-11 | -1.751417e-11 | -1.774302e-15 |

两次都满足原降能不等式，但四项绝对值之和各为净差的59569、39189倍。直接减总势所得降幅相对补偿和差0.276%、0.434%。这是同一试步两种算法的差，不能替代网格收敛或原投影核对。这次读数本身未作决策。 [双点实测和原输入](../../results/runs/48560006543/extension-1-read-H020-i14-original-material-pair-after-650/output/actual_H020_free295_two_original_i14_physical_material_sums.json)。

[恢复原方向后的第15步](../../results/runs/48632220464/extension-1-read-H020-free295-after-the-two-short-trials-and-the-original-K36/output/actual_H020_soft_free295_scaled_gradient_epoch_field_and_work.json)选取表中第一行，幅比1.272754，膜/弯能0.0928815/3.6525991 mJ，正侧手力.300999665 N，上矩−.0078635212 N·m。余力从.000243074降至.000217243，仍约为原门的10.86倍。此后全步和半步均拒绝，两个短试点分别取2.8028653×10⁻⁵与其半值，[共用材料积分](../../results/runs/48632220464/extension-1-read-H020-free295-after-the-two-short-trials-and-the-original-K36/output/H020_paired_paired_search_0009.json)已完成1856/2218块。

## 0.4 mm 两种握持

**固定指距同步返105°，第79步。** [四源和三次对照](../../results/H040_return105_four_rules_and_three_comparisons_4f20805d.json)（运行48618051137，在本工程目录运行 `node scripts/H040_return105_four_rules_and_three_comparisons_4f20805d.cjs`）。650个允许方向；G3/1024、G5/1024分别配4和8阶正权矩形，四次姿态均有效，控制误差3.00×10⁻¹⁵以内，余力1.9380717–1.9380789×10⁻⁵。含两指、三矩等11个非零量相对G5/1024矩形8阶的差均小于10⁻⁷%。此源膜/弯/接触/总势依次0.443549/42.198318/0.031536/42.673402 mJ。两腰指2.845280/2.845222 N，上/下/合矩−.02653599/−.02068756/−.04722355 N·m，幅比1.147538。48×512→48×1024同场包络11量与六个有号应变峰最大相对差.000365%以内；细网内面等效峰16.0524 MPa。

统一用48×512读面网，按后者作分母。旧44/46%差是同维数、不同材料积分所得驻点之间的差，不能报告成位移空间误差。

| 比较 | 中面峰差% | 外面峰差% | 内面峰差% |
|---|---:|---:|---:|
| 原G5/512，644→650允许方向 | .000437 | 16.6024 | 15.3250 |
| 原650，G5/512→G5/1024 | .042828 | 44.0873 | 45.9637 |
| 650，G5/1024→正权G5/1024第79步 | .007219 | 1.01096 | .963329 |

**软指自由去270°，第16步。** [已受理的原场](../../results/runs/48618051137/extension-1-read-H040-soft-free270-after-the-13-step-field-and-64-angle-checks/output/actual_held_curvature_field_and_fine_gram_search_registration.json)。膜/弯/接触/指簧/总势为.86045/36.66219/.02662/4.84443/42.39369 mJ，幅比.740157。余力从第13步.052402先到.013878，升至.300062再到.249359。两腰指2.19994/2.20105 N，未驻定。下一试点尚余529块。

**此前的两场。**

H150。[固定/同步返105°](../../results/runs/48549705302/extension-1-read-H040-return105-after-619-preserved-input-continuation/output/actual_H040_fixed_sync_return105_current_field_and_measured_search.json)：70→74步。8阶正权源的壳膜、弯曲和接触罚能分别为0.443548、42.198318、0.031536 mJ；幅比1.147538。两极矩同号，所以合矩为两者相加；单独上极矩绝对值较小。

[软指/自由去270°](../../results/runs/48549705302/extension-1-read-H040-soft-free270-after-619-Fourier-table-continuation/output/actual_held_curvature_field_and_fine_gram_search_registration.json)：10→13步。壳膜0.860438，弯曲36.662451，含指簧和接触的总势42.393697 mJ；两指2.201089/2.199938 N，上矩−1.53524×10⁻⁶ N·m。两案均为续算场，余力仍超过2×10⁻⁵，不能替换已驻的较低级场。

## 固定指距自由端50

[1866同规则初值](../../results/runs/48559669367/extension-1-H080-free50-1866-on-four-matched-positive-material-windows/output/H080_free50_two_actual_starting_fields.json)中，按总势取截断1869起点。[受理1步](../../results/runs/48559669367/extension-1-H080-free50-1866-on-four-matched-positive-material-windows/output/positive_material_rules_and_measured_held_field.json)，G5/1024矩形8阶余力从.000450942升至.000987873。两指13.062914/13.063000 N、合矩.40694229 N·m。第一步后下一方向的1、1/2、1/4均未受理，[1/8试点未算完](../../results/runs/48559669367/extension-1-H080-free50-1866-on-four-matched-positive-material-windows/output/H080_free50_1866_source_stop.json)。

H150，0.8 mm，固定指距、下端自由，50°。由原63步续至67步。相同位移、相同姿态约束下，G3/1024与G5/1024各用4、8阶正权矩形；最大投影余力5.02247×10⁻⁶。固定矩形8阶、G3与G5间的可定义能量、力矩相对差≤5.10×10⁻¹⁰；自由端力矩同为零，只比绝对差。用G5/1024、8阶读膜8.306694、弯92.989853，固定间距的指簧能为零，接触罚能0.339291，合计101.635838 mJ。两指沿开合方向各13.062913、13.063005 N；上极力矩+.406942165 N·m，按每侧力臂10 mm两指对捏换算，每指切向20.3471 N。幅比1.404833。此处为该角度读数。

48×512与48×1024同场读网的11个包络量、6个有符号极值中，最大相对差.001401%，出现在中面压缩峰；细网内外表面绝峰分别1.072701%、.822193%。共同48×512网的1866→1869中面峰从.178806%变为.173354%，按后者作分母差3.14514%，超过2%。前一级为G5/512，后一级为正权分区G5/1024，故此差不能分离位移空间与积分变化。先前同规则空间差49.1286%及换源差93.0158%仍是未通过的既有比较。

[原始末场与逐项来源](../../results/runs/48547156476/extension-1-read-H080-free50-after-63step-170tile-spline-value-reuse/output/current_H080_free50_recent_total_gradient_field_and_preserved_searches.json) · [复核脚本（--check）](../../scripts/H080_free50_material_and_face_comparisons_4f20805d.py) · [53行数表](../../results/H080_free50_material_and_face_comparisons_4f20805d.csv)。

## 已接受的范围

D150自由壳的[折点厚度换算](../../results/free_fold_H150_to_D150_4f20805d.json)由工程目录运行 `node scripts/free_fold_H150_to_D150_4f20805d.cjs`；沿用§1.2尺度比和§11.3厚度表，60°采用放弦中心，换算表的旧邻级差注明固定弦。[两级都放弦](../section11_measured_comparisons_4f20805d.md#两级均放开原弦的六十度折点)后G3、G5的厚度差分别为.98669%、.98673%，瓣幅与膜能超差。0°无有限折点。45°、60°、90°的辅助折点瓣幅差仍超2%；相似换算不提供独立D150求解，固定指垫和给定弹簧不参加缩放。

Q1–5沿用报告的750路径点、选定邻级核对、临界厚度、方位去返和高幅井/鞍数据；不重算、不扩门。已闭的Q0局部场仍闭。45°/90°临界点辅助幅值差、60°弯曲分量空间差和近自然中面差按报告原限定保留，不能把有限精度结论写成证明。没有新增整圈细化、疲劳、45°高幅垒、M19或初始0–2.5°验收门。

手持腕支撑是物理约束；严格仅轴转、其余相对姿态自由且双腰垫无预压时存在自然A脱离支路，甚至可以[双侧一直相切而零力](../HAND_YAW_ONLY_BOUNDARY_4f20805d.md#两垫全程都切触的零能运动)。每指沿开合方向的分力与端部T上/(2R)切力分列。0.6 mm线弹场应变/应力不是可重复次数承诺；0.2 mm受约束末形差不是塑性残余。

## 4 高幅逃逸垒

本项的逐场原数、来源和既有精度限定保存在[截至532的完整固定记录](https://github.com/Rogerhu12/math-research-public/blob/a4460e23d04dd6bca90cb9c297e4860c256e104f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/global_4f20805d/GAPS.md#4-高幅逃逸垒)。本入口恢复REPORT原锚的可达性；当前结论与已接受范围见REPORT §11.3，没有重开或新增验收项。
