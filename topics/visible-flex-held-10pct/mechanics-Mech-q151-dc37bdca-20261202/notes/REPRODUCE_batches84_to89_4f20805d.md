[第89批复现说明](https://github.com/Rogerhu12/math-research-public/blob/ca4a6f3813828663e9d7f92f3e84183d75e25095/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)

### 11.97 第八十四批，H150/.4五条定幅曲线和受控源比较

从原始材料控制、实际场及其前驱复现下图和逐点CSV。此处的独立零幅点未接入任一末段。

~~~sh
python scripts/compile_H150_measured_positive_fixed_paths_4f20805d.py --base . --plan parameters/H150_h040_original48_five_measured_positive_paths_4f20805d.json --plan-sha 4b0b1a09f7d3759bc18aad23eaa764cbe9e29c0f94b612e3985ea4c99ab537ce --out /tmp/q151-h040-curves
cmp /tmp/q151-h040-curves/H150_h040_L2_120_positive_fixed_amplitudes.csv results/H150_h040_L2_120_positive_fixed_amplitudes.csv
~~~

H150/.4图的数据含每个方位24个正幅态，图中的零幅参考单独记录。下列命令复核十五个实际L3场的角积分变化。软指M20的压力窗口读取原坐标和材料度量，固定同步返310°的后继保持原七个约束和两指零行程。

~~~sh
python scripts/receive_actual_L3_anchor_material_orbits_4f20805d.py --base . --plan parameters/receive_actual_L3_anchor_material_orbits_4f20805d.json --out /tmp/q151-L3-orbits84.json
cmp /tmp/q151-L3-orbits84.json results/actual_L3_anchor_source_angles_received_4f20805d.json
~~~

[压区读场参数和命令](contact_H080_M20_pressure_support_coverage_4f20805d.md) · [全部求解参数](../parameters/extension_jobs_4f20805d_batch84.json)。

### 11.98 第85批，四种握法完整第二圈与两厚度沿程角积分

从各握法独立签名的两份实际ZIP及原登记还原首圈145个控制、次圈144个真实转移。文件名采用原工件号加.zip。脚本核四种首圈端场、次圈真实前驱、终态材料RMS和两圈沿程总驱动矩积分。

~~~sh
python scripts/plot_H020_held_two_turns_across_fixtures_4f20805d.py --base . --archives /tmp/q151-signed-contact-archives --plan parameters/contact_H020_two_native_turns_four_fixtures_4f20805d.json --output /tmp/q151-H020-four-turns.png
cmp /tmp/q151-H020-four-turns.png figures/contact_H020_two_native_turns_four_fixtures_4f20805d.png
~~~

[四种握法的签名输入](../parameters/contact_H020_two_native_turns_four_fixtures_4f20805d.json) · [0.1毫米末端断点](../results/H150_h010_actual_terminal_budget_4f20805d.json) · [实际程序与参数](../parameters/extension_jobs_4f20805d_batch85.json)。

### 11.99 第86批，首个5°实场的完整切线谱与薄壳原材料网格

工件15820922454来自运行47289328048。读取器核两源各3002个特征值、最低模残差、接受场与材料坐标身份。四张原材料表及其经向节点由历史载体交叉核对。保留原归档即可比对所测谱及材料网格。

~~~sh
python scripts/receive_canonical_first5_complete_tangent_4f20805d.py --plan parameters/receive_H060_canonical_first5_complete_tangent_4f20805d.json --plan-sha256 427bba19409c23104616196e77ba9367989286f3f3785e7b4df22dc9056c002a --base . --archive /tmp/q151-signed-archives/15820922454.zip --out /tmp/q151-canonical-first5
~~~

[W1材料网格与已有矩阵](../parameters/amplitude_H010_W1_true_native_grid_metric_resume_4f20805d.json) · [四对实场经向比较](../parameters/amplitude_H150_factual_L2_L3_meridian_four_4f20805d.json)。

### 11.100 第87批，三种原握法的沿程极值与同厚末端续算

力峰、跨面峰、最低二维幅均按每个握法自己的去返场列出。原始数组和载荷表内的x、d、角度及方向可逐态复核。[三种握法原始来源](../parameters/contact_three_remaining_native_controls_4f20805d.json) · [32个实控制](../results/contact_three_remaining_native_controls_4f20805d.csv)。0.2 mm零幅续算沿原参数60774e8f的G3迭代接续，复用已通过的两个G3末场。[原父及停止原因](../results/H150_h020_actual_terminal_budget_received_4f20805d.json) · [恢复请求](../parameters/extension_jobs_4f20805d_batch87.json)。

### 11.101 第88批，实际握持源的相位虚功与正幅实场的角采样

两种同步握法共享0.4 mm的壳源几何，0.8 mm固定指距、自由下端单列；每个原场按其受控行数及实际弹簧数恢复。第91次运行的135个正幅场由原偶角和新增奇角组成。第92次运行另保留W1四张材料原表和当代公式重算的停因。[三种握法的原场](../results/contact_three_remaining_native_controls_4f20805d.json) · [两次实际回执](../results/W1_archived_table_stop_and_135_source_fields_received_4f20805d.json) · [四项请求](../parameters/extension_jobs_4f20805d_batch88.json)。

### 11.102 第89批，同一返程的M16实场与极薄井鞍的材料变分

0.8 mm固定指距、同步下端的返310°沿原七行约束读取2391个壳坐标及2384个容许方向，两个指行程均为零。同一个96×512面网比较M12与M16的壳体应变。极薄井鞍各自沿用0.005 mm、90°、原64材料环的M7实场与梯度，复用M9天然矩阵作为方向度量，并在G3和G5分别测量35个新材料方向。H150的四对L2、L3实场另由原半格与奇半格的面积权重逐区累加。下列结果文件列出各原始工件和SHA。[受控返程参数](../parameters/contact_H080_sync_return310_kp256_M16_M20_4f20805d.json) · [薄井鞍参数](../parameters/fold_actual_h005_a90_M7_M9_all_F5_material_work_4f20805d.json) · [四对经向分布](../results/four_outer_anchor_distributions_received_4f20805d.json)。
