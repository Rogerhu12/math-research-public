# 实际方位历史的附图

[完整原文](https://github.com/Rogerhu12/math-research-public/blob/f91d6cf659ae4a9324e44042f1c40eb1346d82ce/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/actual_phase_history_figures_4f20805d.md)，10609 字节，SHA-256 `7297477b972f1d6923db39553198342185e280957649a52b414edaaeca31062b`。

[当前报告](../REPORT.md) · [逐项精度](global_4f20805d/GAPS.md) · [604个受理控制](../results/source_receipts/sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.json)

输出三个 PNG：材料瓣幅 C(α)，总能/膜能/弯能，以及力矩和膜/内外表面应变峰。加载实线、卸载虚线，整张图保持 0–180° 范围；不连未算出的尾段。标题明确完整源平衡历史还是实际前缀，脚注明确步长、变形空间和稳定性评估另列。应变从无量纲值乘 100 表为百分数。

## 完整往返曲线

各试件从自然态开始，控瓣方位从0°增至180°再退回0°，允许瓣幅自行松弛。每组的三张图使用同一组实测节点，实线为去程、虚线为返程。六种试件均有各自的2.5°步完整往返；逐组的原图与CSV链接见页首完整原文和当前报告。


### 六组同轴对照

下图直接使用六份完整原CSV，每组145个控制点，共870个控制点。蓝实线为去程，橙虚线为返程；纵轴为原CSV中的C/C₀，没有补点或重新归一化。C₀采用各自原表首行的毫米值。所有原材料源驻定标记为真，角步及空间加密的逐项限定仍以[REPORT](../REPORT.md)为准。

![六种试件只规定方位时的完整瓣幅往返曲线](../results/runs/48357331095/extension-1-plot-six-complete-Q3-C-alpha-histories/output/six_complete_C_alpha.png)

[绘图来源和逐件哈希](../results/runs/48357331095/extension-1-plot-six-complete-Q3-C-alpha-histories/output/six_complete_C_alpha_sources.json) · [实际运行](https://github.com/Rogerhu12/math-research-public/actions/runs/48357331095)。PNG为238729 B，SHA-256 `7224494aa1bd4f9de3d4444acd5f4bfadc345a347dbbd815a077aecbecc9153c`；源码为9fdb7e90…、参数为10384d48…，来源提交39705b0648ab17787ec0a16c040f4354faf7e513。

五列小表：[H150/.1 mm](../results/runs/48357331095/extension-1-plot-six-complete-Q3-C-alpha-histories/output/C_alpha_H010.csv) · [H150/.2 mm](../results/runs/48357331095/extension-1-plot-six-complete-Q3-C-alpha-histories/output/C_alpha_H020.csv) · [H150/.4 mm](../results/runs/48357331095/extension-1-plot-six-complete-Q3-C-alpha-histories/output/C_alpha_H040.csv) · [H150/.6 mm](../results/runs/48357331095/extension-1-plot-six-complete-Q3-C-alpha-histories/output/C_alpha_H060.csv) · [H150/.8 mm](../results/runs/48357331095/extension-1-plot-six-complete-Q3-C-alpha-histories/output/C_alpha_H080.csv) · [D150/.6 mm](../results/runs/48357331095/extension-1-plot-six-complete-Q3-C-alpha-histories/output/C_alpha_D150.csv)。

## 五组2.5°步完整原图

每个试件各有三张原图，分别给出材料瓣幅、壳能与分能、力矩与应变峰。原绘图记录的145个方位节点逐行对应本试件的CSV。15个PNG以原始字节保存，逐图SHA-256与工件清单中对应NumPy数组的数据SHA-256一致。[下载五组原图包（约1.78 MB）](https://github.com/Rogerhu12/math-research-public/actions/runs/47600992866/artifacts/15968131369) · [逐图字节数和SHA-256](../results/source_receipts/five_complete_fine_phase_original_plot_arrays_4f20805d.json) · [五份原绘图登记](../results/runs/47600992866/extension-1-read-five-complete-fine-phase-original-plot-members/output/original_five_fine_phase_plot_sources.json)

解开原图工件后，可逐图按长度和SHA-256还原。

```sh
python scripts/read_five_complete_fine_phase_original_plot_members_4f20805d.py --extract-from /path/to/downloaded-output --out fine-phase-png
```
