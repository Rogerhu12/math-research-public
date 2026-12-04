[第80批复现正文](https://github.com/Rogerhu12/math-research-public/blob/c20e2750b4680fd639f66c25c42c95d979553f14/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)

### 11.93 第八十批，两次手持历程的逐角对照与薄壳定幅相位校正（4f20805d）

图中两圈各有145个控制位置。第二圈首点取第一圈实测返零末态，其后144个状态按原始转移排列。以两个实际ZIP的工件ID命名，将其放在同一目录。下面的命令分别核对两个档案、两份CSV、各角状态及上、下端合矩的圈功，然后绘制反力、矩、幅比和手框内的材料位置RMS差。

~~~sh
python scripts/plot_H020_fixed_sync_first_two_turns_4f20805d.py --plan parameters/H020_fixed_sync_first_two_turns_figure_4f20805d.json --archives "$Q151_ARCHIVES" --output /tmp/H020_fixed_sync_two_actual_turns.png
node scripts/contact_H080_M20_and_H040_two_finepad_fields_4f20805d.mjs parameters/contact_H080_M20_and_H040_two_finepad_fields_4f20805d.json "$Q151_ARCHIVES" /tmp/held-source-80.json
cmp /tmp/held-source-80.json results/contact_H080_M20_and_H040_two_finepad_fields_4f20805d.json
python scripts/receive_fold_a60_actual_F15_M9_complete_source_4f20805d.py --base . --out /tmp/fold-source-80.json
cmp /tmp/fold-source-80.json results/fold_actual_a60_original_F15_M9_complete_source_4f20805d.json
~~~

0.6 mm三种握法各使用自身原始145态，按单指力、总驱动矩绝对值、二维幅比极小、总势极大及两面绝对应变峰选点，去重后分别为固定／同步4个、软指／自由4个、软指／同步3个。一次G5/512材料积分分别读取11个实场，只有完整余力超门者才作同控校正。六或七个平均约束、两固定指程或两个独立弹簧随实际夹具保留，终态输出各自的独立源、面网和变形谱。[真实11个父场](parameters/contact_H060_three_fixture_actual_source_states_4f20805d.json)。

薄壳60°另在原F15/M9双源折点固定 $h,C,S$，加入已测得下降虚功的一个材料相位方向。较低规则用完整新梯度松弛，较高规则独立读回同场。新旧两空间的高规则比较使用原存G5环、节点和权；本步不解增广空间的折点厚度。[薄壳参数](parameters/fold_a60_actual_M9_single_chord_fixed_section_4f20805d.json) · [冻结请求](parameters/extension_jobs_4f20805d_batch80.json)。
