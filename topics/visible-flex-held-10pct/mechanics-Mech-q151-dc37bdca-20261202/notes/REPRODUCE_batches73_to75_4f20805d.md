### 11.86 第七十三批的返零两种松手、五条D150定幅曲线与零端连接（4f20805d）

从工程根执行下面的命令，第一条用原生产目录内的五份签名文本重建K12/K16释放及材料滑动。其余命令从五个满幅、115个正幅后继和两个独立参考场生成CSV、汇总和图，保留原方位及前驱关系。

```sh
node scripts/contact_H020_released_actual_phase_reception_4f20805d.mjs results/runs/47228614340/extension-1-contact-H020-actual-return-zero-K16-two-releases-and-material-slide parameters/contact_H020_released_actual_phase_run66_4f20805d.json /tmp/q151-73-release.json
cmp /tmp/q151-73-release.json results/contact_H020_released_actual_phase_run66_4f20805d.json
node scripts/compile_D150_original48_five_fixed_C_curves_4f20805d.mjs . parameters/D150_original48_120_positive_fixed_amplitudes_4f20805d.json /tmp/q151-73-D.csv /tmp/q151-73-D.json
node scripts/plot_D150_original48_fixed_amplitudes_svg_4f20805d.mjs /tmp/q151-73-D.csv /tmp/q151-73-D.json /tmp/q151-73-D.svg
cmp /tmp/q151-73-D.csv results/D150_original48_120_positive_fixed_amplitudes_4f20805d.csv
cmp /tmp/q151-73-D.json results/D150_original48_120_positive_fixed_amplitudes_4f20805d.json
cmp /tmp/q151-73-D.svg results/D150_original48_120_positive_fixed_amplitudes_4f20805d.svg
```

[本批两项请求](parameters/extension_jobs_4f20805d_batch73.json)。第一项从K16真实松极原场恢复831个壳坐标、6个刚体姿态量和两腰指球心，沿负材料位移寻找首次势能上升前的最低采样点。先回放已归档七个位移，再以原Koiter积分、两套径向规则和两指独立距离在候选及相邻处复核；输出512个材料位移的实际总势、能量分项、二维幅比及两指活动节点数。两材料环的有符号分量与二维幅值按mm、能量按J、相移按度保存。留下位移量与补偿位姿供自由松弛起步。[一维种子参数](parameters/contact_H020_K16_actual_polar_release_downhill_slide_4f20805d.json)。

第二项沿用原五角末端计划及266分钟预算。0°、30°各38步实际G3驻点直接恢复，45°从第13步实场继续；60°、90°按各自末个实正幅场起步。末段需过原G3/G5和同材料零幅接缝核对。独立附读仅根据已签正幅表绘制PNG；上传后的图文件大小和SHA以图件收据为准。[原预算及三个恢复场](results/D150_five_terminal_connections_first_budget_received_4f20805d.json)。

另保存H150不同厚度的相位历程候选源码。由同几何的单位膜、弯矩阵构成目标厚度的天然参考，满空间与保留空间分别核度量和六个刚体规范；各厚从本身的自然A起步。该入口的生产者和请求须待合格首点实收后登记。[厚度坐标与归档范围](notes/canonical_F5_other_thickness_history_candidate_4f20805d.md)。

### 11.87 第七十四批，四条原生第二圈、薄壁鞍谷源角和两个厚度的定幅曲线（4f20805d）

[五项冻结请求](parameters/extension_jobs_4f20805d_batch74.json)。前四项分别恢复软指／自由、软指／同步、固定／自由、固定／同步的第二圈。原59个状态逐个校验位形、指程和前驱，随后沿相同5°控制继续。每个新松弛场可用该场完整解析原生切线作正谱判断；若余力、原阈值、原扰动步半或接触活动集检验有一项未过，从同一步原始输入执行原双侧扰动与分支判定。仅位形、指程及控制逐字相同才可引用原确定性后段。原局部近似相合仍逐步测量。[四个实前缀](results/contact_H020_measured_second_turn_first_59_4f20805d.json)。

第五项只读H150/.1的60°、i03–09。七场共用512格中新增的奇256角，并补南北赤道及原两材料环的迹。原150场记录由完整档的Git对象及实际文件SHA验证。七个实场的峰与两厚各120个正幅态的CSV、PNG分别登记状态；两张图继续用空心点表示尚未接入的独立零幅。[七个实场与原源归档](parameters/amplitude_actual_h010_a60_seven_membrane_peaks_and_curves_4f20805d.json)。

由工程根重建四份回件可运行以下命令，分别核对对应的results文件。两个薄壁回件分别采用M7的K65与M5的K81。

```sh
node scripts/contact_H020_measured_second_turn_prefix_reception_4f20805d.mjs results/runs/47228614340/extension-1-contact-H020-four-actual-return-zero-second-cycle-branches parameters/contact_H020_measured_second_turn_first_59_4f20805d.json /tmp/q151-74-hand.json
cmp /tmp/q151-74-hand.json results/contact_H020_measured_second_turn_first_59_4f20805d.json
node scripts/receive_registered_material_source_angular_comparisons_4f20805d.mjs . parameters/receive_H150_actual_two_thicknesses_remaining_150_source_angles_4f20805d.json /tmp/q151-74-source.json
cmp /tmp/q151-74-source.json results/H150_actual_150_h010_h020_G5_source_angles_received_4f20805d.json
node scripts/receive_fixed_wall_pair_material_angle_4f20805d.mjs . parameters/receive_a90_original64_K65_M7_h005_source_angles_4f20805d.json /tmp/q151-74-wall.json
cmp /tmp/q151-74-wall.json results/fold_a90_actual_K65_M7_common_h005_angular_received_4f20805d.json
node scripts/receive_fixed_saddle_material_peak_512_4f20805d.mjs . parameters/receive_K81_M5_h005_actual_saddle_peaks_512_4f20805d.json /tmp/q151-74-saddle.json
cmp /tmp/q151-74-saddle.json results/fold_a90_actual_K81_M5_h005_saddle_material_peaks_512_received_4f20805d.json
```

### 11.88 第七十五批，同一材料相位字典的真实方位历程、松极后的联合松弛与三个M9中心（4f20805d）

[冻结请求](parameters/extension_jobs_4f20805d_batch75.json)。0.8 mm软指去270°从K24/M16真实细指垫场开始，在相同96×3072、kp128和两根独立弹簧下，保留2387个允许坐标，加至2963。0.2 mm松极留腰从实测材料相移−12.65625°开始，保持原825个形状坐标、加一个以实际六组几何量表示的位移方向，连同6个世界位姿自由度共同松弛；两固定腰指球心与原接触规则48×1536保持。沿当前位形至自然A的预测分16段取17个实点，核下降功和两指接触；预测未过时按原联合梯度松弛。真实832维驻点的材料相移若仍能降能则记录该方向，否则计算本场完整释放截面。[软指](parameters/contact_H080_soft_270_M16_M20_on_fine_pads_4f20805d.json) · [松极留腰](parameters/contact_H020_actual_downhill_secant_relax_4f20805d.json)。

H150/.6的两条历史沿同一套3009维固定材料F5字典，由0°到180°再返回。5°步长复用该厚度已经双源验收的真实首5°；2.5°步长从自然A另算2.5°再到5°。H150/.1、.2、.4、.8 mm各按5°步长从自己的A起步。每条路径保留相邻真实前驱、能量、幅和力矩。每次历史输出按实际CSV、逐态检查点和回件SHA绘制瓣幅、能量及力矩／应变三张PNG，未完部分留空。[绘图和逐点核验](notes/actual_phase_history_figures_4f20805d.md)。六条历史读取同组已验单位膜、弯矩阵；.6 mm直接恢复两套天然参考，其余厚度用 $hC_m+h^3C_b$ 重建本厚度度量和预条件，不重复天然积分。[源场、固定字典和六个计划](notes/actual_canonical_F5_first_point_and_histories_4f20805d.md)。

60°K65/M9从已经签名的G5首阶段第433块续算；30°K81/M9、45°K65/M9各用本角的真实M7两规则父场及原48环组成M9初始空间。可复用同一参考几何已完成的K65/M9膜、弯分量；30°另核K81/M7与K65/M9的2940维交叠并补缺失矩阵项。变形态或厚度改变后重新计算物理切线。[两个相邻中心](parameters/fold_two_actual_original48_centers_M7_to_shared_M9_jobs_4f20805d.json) · [60°真实G5断点](results/fold_a60_original48_K65_M9_G3_and_G5_prefix_received_4f20805d.json)。

下列命令从工程根逐份重建小回件，运行日志和各算子对应的真实文件SHA均在各自登记中。

```sh
node scripts/reduce_actual_canonical_F5_first_point_4f20805d.mjs . > /tmp/q151-75-first5.json
cmp /tmp/q151-75-first5.json results/amplitude_actual_canonical_F5_first_point_run76_4f20805d.json
node scripts/contact_held_fine_pad_partial_and_M16_reception_4f20805d.mjs results/runs/47232027285/extension-1-contact-H080-soft-270-M12-to-M16-on-actual-fine-pads parameters/contact_H080_soft_out270_fine_pad_actual_K24_M16_4f20805d.json /tmp/q151-75-soft-M16.json
cmp /tmp/q151-75-soft-M16.json results/contact_H080_soft_out270_fine_pad_actual_K24_M16_4f20805d.json
node scripts/contact_held_fine_pad_partial_and_M16_reception_4f20805d.mjs results/runs/47227661233/extension-1-contact-H020-soft-out295-K16-to-K20-on-fine-pads parameters/contact_H020_soft_out295_fine_pad_K20_G3_prefix_4f20805d.json /tmp/q151-75-K20-prefix.json
cmp /tmp/q151-75-K20-prefix.json results/contact_H020_soft_out295_fine_pad_K20_G3_prefix_4f20805d.json
node scripts/contact_H020_true_material_slide_received_4f20805d.mjs parameters/contact_H020_true_material_slide_received_4f20805d.json /tmp/q151-75-material-slip.json
cmp /tmp/q151-75-material-slip.json results/contact_H020_true_material_slide_received_4f20805d.json
node scripts/receive_fold_a60_M9_solved_G3_and_G5_prefix_4f20805d.mjs . parameters/receive_fold_a60_K65_M9_G3_and_G5_prefix_4f20805d.json /tmp/q151-75-fold60.json
cmp /tmp/q151-75-fold60.json results/fold_a60_original48_K65_M9_G3_and_G5_prefix_received_4f20805d.json
```

