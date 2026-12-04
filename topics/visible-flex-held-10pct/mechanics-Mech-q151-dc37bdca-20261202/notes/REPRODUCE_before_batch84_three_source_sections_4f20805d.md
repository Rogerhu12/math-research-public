[上一版复现入口](https://github.com/Rogerhu12/math-research-public/blob/38d7711485f948b7836353b7e193af361e4132a4/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)

### 11.94 第八十一批，两种厚度的实测曲线、十五个端态及两项握持校正

以下命令从原始公开文件接收两张图和240个正幅点、七个中面材料峰，并分别复现H150四厚十二态和D150三态的L2→L3对照。两个PNG均可从证据目录直接打开。

~~~sh
python scripts/receive_H150_positive_curves_and_measured_membrane_peaks_4f20805d.py --base . --out /tmp/q151-H150-positive-curves.json
cmp /tmp/q151-H150-positive-curves.json results/H150_two_actual_positive_curves_and_seven_peaks_4f20805d.json
python scripts/receive_two_sizes_actual_L3_anchors_4f20805d.py --family H150 --base . --out /tmp/q151-h150-L3
python scripts/receive_two_sizes_actual_L3_anchors_4f20805d.py --family D150 --base . --out /tmp/q151-d150-L3
~~~

原F15手持的两个作业分别在0.6 mm去80°保持4149方向而提高G5源角分辨率、在0.8 mm固定同步返310°保持1808方向及两指网不变而把罚系数从128加到256。输入登记保留实际末点、原完整梯度、两端分矩及峰网。W1的辅助步骤只检查已有原生网格缓存，逐项吻合原始四份材料数组及节点才保留供重放。[两项物理请求](../parameters/extension_jobs_4f20805d_batch81.json) · [手持三个实收](../results/contact_H060_source2048_H080_sync_pad_H020_second_turn_4f20805d.json)。

### 11.95 第八十二批，已接合的主尺寸五条定幅曲线及真实断点续算

下列命令按原125点CSV及十个实际接合逐一核对场身份，重画五条实线；0°、30°、60°、90°的中段缺口原在i11→12，45°在i22→23，五条零端原在i23→24。所有其余边均有原表登记的直接前驱。图的横轴为实际定幅比，纵轴为总能、膜能、弯能，单位mJ。

~~~sh
python scripts/plot_H060_L2_joined_fixed_paths_4f20805d.py --base . --plan parameters/H060_L2_five_joined_fixed_paths_4f20805d.json --output /tmp/H060-joined.png
cmp /tmp/H060-joined.png figures/H060_L2_five_fixed_paths_with_actual_connections_4f20805d.png
~~~

H150/.4五个零端任务各从自己的i23实场出发；90°原64环M9继续原G3断点，尚无M9双源折点。手持0.6 mm去程读取已存5°实场和4113谱，0.2 mm去90°使用原M12迭代与两条固定指程。

~~~sh
python scripts/contact_measured_G3_and_stable5_reception_4f20805d.py --archives /tmp/q151-signed-contact-archives --out /tmp/q151-contact-handoffs.json
cmp /tmp/q151-contact-handoffs.json results/contact_H020_actual_G3_and_H060_positive5_received_4f20805d.json
python scripts/receive_a90_actual_K65_M9_G3_partial_4f20805d.py --base . --plan parameters/receive_a90_actual_K65_M9_G3_partial_4f20805d.json --out /tmp/q151-a90-partial.json
cmp /tmp/q151-a90-partial.json results/a90_actual_K65_M9_G3_partial_received_4f20805d.json
~~~

[原参数、恢复工件与四条命令行](../parameters/extension_jobs_4f20805d_batch82.json) · [H150/.4最后两角实收](../results/H150_h040_a60_a90_actual_i09_i23_received_4f20805d.json)。

### 11.96 第八十三批，原生第二圈、同厚同幅相位校正和首点变形谱

下列接收命令逐项恢复固定指距／自由下端144步及60°实际新相位场。手持程序需两个已签ZIP，编号15702469732及15817700790。

~~~sh
python scripts/contact_native_second_turn_received_4f20805d.py --plan parameters/contact_H020_fixed_free_second_turn_received_4f20805d.json --archives /tmp/q151-signed-contact-archives --out /tmp/q151-H020-fixed-free-turn2.json
cmp /tmp/q151-H020-fixed-free-turn2.json results/contact_H020_fixed_free_second_turn_received_4f20805d.json
python scripts/receive_a60_M9_actual_material_chord_4f20805d.py --base . --plan parameters/receive_a60_M9_actual_material_chord_4f20805d.json --out /tmp/q151-fold-chord60.json
cmp /tmp/q151-fold-chord60.json results/a60_M9_actual_material_chord_received_4f20805d.json
~~~

5°谱请求在已接受的3009物理系数字典中固定方位、放开正瓣幅，使用原G3/G5两套力及天然参照，计算两个3002维变形截面。两个L3角积分请求复用各自原556块偶格，读取真实十二个H150场和三个D150场的奇格，合成256角的能量、反力、各表面峰和驻定余力。[完整参数及命令行](../parameters/extension_jobs_4f20805d_batch83.json) · [首点固定截面与缓存恢复](../notes/amplitude_canonical_first5_complete_phase_tangent_4f20805d.md) · [60°双源实收](../results/a60_M9_actual_material_chord_received_4f20805d.json)。
