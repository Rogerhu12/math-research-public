# 实际方位历史的附图

会话 Mech-q151-4f20805d-20261202。绘图器 `scripts/amplitude_actual_phase_history_figures_4f20805d.py` 只读取本次实际计算输出的 `phase_history.csv`、`source.json`、`path_summary.json` 及各实际点的小型 JSON。它核对 CSV 的数值、行序、方位、加载/卸载腿、源驻定标志、每点文档 SHA-256 和实际场身份；不读系数数组，不解平衡，不新增物理验收门槛。

本会话既有 workflow 在物理步骤结束后、上传 artifact 和登记输出哈希之前调用它。未产生这类历史的算例直接跳过；绘图失败会写独立 `phase_history_figure_error.json`，不改物理结果或掩盖求解状态。

输出三个 PNG：材料瓣幅 C(α)，总能/膜能/弯能，以及力矩和膜/内外表面应变峰。加载实线、卸载虚线，整张图保持 0–180° 范围；不连未算出的尾段。标题明确完整源平衡历史还是实际前缀，脚注明确步长、变形空间和稳定性评估另列。应变从无量纲值乘 100 表为百分数。

`phase_history_figures/figures.json` 记录源提交、运行/尝试、参数哈希、绘图器哈希、CSV/摘要/每点文档/PNG 的哈希及小型数值。只在完整往返后积分有符号功，并分别记录两腿绝对功、相对于全周期绝对功的净功、端点壳能差；不把接近零的净功当相对误差分母，也不凭一个小净功宣称无滞回。有限步长的积分仍待相邻步长核对。

直接复现：`python scripts/amplitude_actual_phase_history_figures_4f20805d.py --out /path/to/actual/q151-output`。实际工件中的输出文件均保留同一目录关系。PNG 单件必须小于 5 MB，图元数据小于 100 KB。此提交没有重做任何已接受的物理状态。

## 完整往返曲线

表中各行从本试件的自然态开始，控瓣方位从0°增至180°再退回0°，允许瓣幅自行松弛。每行三张图使用同一组实测节点，实线为去程、虚线为返程。六种试件均有各自的2.5°步完整往返。H150的0.6 mm原图直接列在下表，其余五组的原图与CSV列在下一表。

| 试件 | 壁厚（mm） | 方位步（°） | 实测节点 | 材料瓣幅 | 总能与分能 | 驱动矩与应变峰 | 节点及图来源 |
|---|---:|---:|---:|---|---|---|---|
| H150 | 0.1 | 5 | 73 | [瓣幅](../results/runs/47550075227/extension-1-H010-copy-three-registered-complete-control-plots-from-small-archive/output/phase_history_figures/amplitude_vs_orientation.png) | [能量](../results/runs/47550075227/extension-1-H010-copy-three-registered-complete-control-plots-from-small-archive/output/phase_history_figures/energies_vs_orientation.png) | [矩和应变](../results/runs/47550075227/extension-1-H010-copy-three-registered-complete-control-plots-from-small-archive/output/phase_history_figures/torque_and_strains_vs_orientation.png) | [原绘图记录](../results/runs/47550075227/extension-1-H010-copy-three-registered-complete-control-plots-from-small-archive/output/phase_history_figures/figures.json) |
| H150 | 0.2 | 5 | 73 | [瓣幅](../results/runs/47481123765/extension-1-H020-return155-actual-iteration3-mapped-current-source/output/phase_history_figures/amplitude_vs_orientation.png) | [能量](../results/runs/47481123765/extension-1-H020-return155-actual-iteration3-mapped-current-source/output/phase_history_figures/energies_vs_orientation.png) | [矩和应变](../results/runs/47481123765/extension-1-H020-return155-actual-iteration3-mapped-current-source/output/phase_history_figures/torque_and_strains_vs_orientation.png) | [原绘图记录](../results/runs/47481123765/extension-1-H020-return155-actual-iteration3-mapped-current-source/output/phase_history_figures/figures.json) |
| H150 | 0.4 | 5 | 73 | [瓣幅](../results/runs/47457971285/extension-1-H040-actual-return145-iteration12-zero-face-history-continue/output/phase_history_figures/amplitude_vs_orientation.png) | [能量](../results/runs/47457971285/extension-1-H040-actual-return145-iteration12-zero-face-history-continue/output/phase_history_figures/energies_vs_orientation.png) | [矩和应变](../results/runs/47457971285/extension-1-H040-actual-return145-iteration12-zero-face-history-continue/output/phase_history_figures/torque_and_strains_vs_orientation.png) | [原绘图记录](../results/runs/47457971285/extension-1-H040-actual-return145-iteration12-zero-face-history-continue/output/phase_history_figures/figures.json) |
| H150 | 0.6 | 5 | 73 | [瓣幅](../results/runs/47458606490/extension-1-H060-actual-step5-return20-source-iterate0-to-original-zero/output/phase_history_figures/amplitude_vs_orientation.png) | [能量](../results/runs/47458606490/extension-1-H060-actual-step5-return20-source-iterate0-to-original-zero/output/phase_history_figures/energies_vs_orientation.png) | [矩和应变](../results/runs/47458606490/extension-1-H060-actual-step5-return20-source-iterate0-to-original-zero/output/phase_history_figures/torque_and_strains_vs_orientation.png) | [原绘图记录](../results/runs/47458606490/extension-1-H060-actual-step5-return20-source-iterate0-to-original-zero/output/phase_history_figures/figures.json) |
| H150 | 0.8 | 5 | 73 | [瓣幅](../results/runs/47543295868/extension-1-H080-original-73-control-amplitude-energy-torque-strain-plots/output/phase_history_figures/amplitude_vs_orientation.png) | [能量](../results/runs/47543295868/extension-1-H080-original-73-control-amplitude-energy-torque-strain-plots/output/phase_history_figures/energies_vs_orientation.png) | [矩和应变](../results/runs/47543295868/extension-1-H080-original-73-control-amplitude-energy-torque-strain-plots/output/phase_history_figures/torque_and_strains_vs_orientation.png) | [原绘图记录](../results/runs/47543295868/extension-1-H080-original-73-control-amplitude-energy-torque-strain-plots/output/phase_history_figures/figures.json) |
| D150 | 0.6 | 5 | 73 | [瓣幅](../results/runs/47462810417/extension-1-D150-return150-actual-iteration11-zero-face-history/output/phase_history_figures/amplitude_vs_orientation.png) | [能量](../results/runs/47462810417/extension-1-D150-return150-actual-iteration11-zero-face-history/output/phase_history_figures/energies_vs_orientation.png) | [矩和应变](../results/runs/47462810417/extension-1-D150-return150-actual-iteration11-zero-face-history/output/phase_history_figures/torque_and_strains_vs_orientation.png) | [原绘图记录](../results/runs/47462810417/extension-1-D150-return150-actual-iteration11-zero-face-history/output/phase_history_figures/figures.json) |
| H150 | 0.6 | 2.5 | 145 | [瓣幅](../results/runs/47498768423/extension-1-H060-step2p5-return17p5-actual21-mapped-to-own-terminal-zero/output/phase_history_figures/amplitude_vs_orientation.png) | [能量](../results/runs/47498768423/extension-1-H060-step2p5-return17p5-actual21-mapped-to-own-terminal-zero/output/phase_history_figures/energies_vs_orientation.png) | [矩和应变](../results/runs/47498768423/extension-1-H060-step2p5-return17p5-actual21-mapped-to-own-terminal-zero/output/phase_history_figures/torque_and_strains_vs_orientation.png) | [原绘图记录](../results/runs/47498768423/extension-1-H060-step2p5-return17p5-actual21-mapped-to-own-terminal-zero/output/phase_history_figures/figures.json) |

0.1 mm的三张图在原工件中已完整绘出，恢复时逐张按原图像长度和SHA-256核对并复制。其73个控制与正式方位历史的CSV逐行对应。[0.1 mm整档接收记录](../results/runs/47550075227/extension-1-H010-copy-three-registered-complete-control-plots-from-small-archive/output/H010_registered_73_control_plot_recovery.json)

## 五组2.5°步完整原图

每个试件各有三张原图，分别给出材料瓣幅、壳能与分能、力矩与应变峰。原绘图记录的145个方位节点逐行对应本试件的CSV。15个PNG以原始字节保存，逐图SHA-256与工件清单中对应NumPy数组的数据SHA-256一致。[下载五组原图包（约1.78 MB）](https://github.com/Rogerhu12/math-research-public/actions/runs/47600992866/artifacts/15968131369) · [逐图字节数和SHA-256](../results/source_receipts/five_complete_fine_phase_original_plot_arrays_4f20805d.json) · [五份原绘图登记](../results/runs/47600992866/extension-1-read-five-complete-fine-phase-original-plot-members/output/original_five_fine_phase_plot_sources.json)

| 试件 | 壁厚（mm） | 解包目录 | 自然态至返0°的实测节点 | 完整原工件 |
|---|---:|---|---|---|
| H150 | 0.1 | H010 | [145点原表](../results/runs/47594197931/extension-1-H010-H080-actual-fine-history-tables-from-completed-short-read/output/H010/original_phase_history.csv) | [物理原工件](https://github.com/Rogerhu12/math-research-public/actions/runs/47546457202/artifacts/15950838890) |
| H150 | 0.2 | H020 | [145点原表](../results/runs/47595795869/extension-1-H020-H040-D150-actual-fine-history-tables-from-own-material-fields/output/H020/original_phase_history.csv) | [物理原工件](https://github.com/Rogerhu12/math-research-public/actions/runs/47571135896/artifacts/15963540848) |
| H150 | 0.4 | H040 | [145点原表](../results/runs/47595795869/extension-1-H020-H040-D150-actual-fine-history-tables-from-own-material-fields/output/H040/original_phase_history.csv) | [物理原工件](https://github.com/Rogerhu12/math-research-public/actions/runs/47571135896/artifacts/15960373966) |
| H150 | 0.8 | H080 | [145点原表](../results/runs/47594197931/extension-1-H010-H080-actual-fine-history-tables-from-completed-short-read/output/H080/original_phase_history.csv) | [物理原工件](https://github.com/Rogerhu12/math-research-public/actions/runs/47544353611/artifacts/15951937194) |
| D150 | 0.6 | D150 | [145点原表](../results/runs/47595795869/extension-1-H020-H040-D150-actual-fine-history-tables-from-own-material-fields/output/D150/original_phase_history.csv) | [物理原工件](https://github.com/Rogerhu12/math-research-public/actions/runs/47571135896/artifacts/15963621804) |

解开下载的工件ZIP后，将含有 `original_five_fine_phase_plot_members.npz` 和 `original_five_fine_phase_plot_sources.json` 的目录作为 `--extract-from`。在工程目录执行下列命令即可还原五个目录下的15个PNG。程序首先核对NPZ的整件散列，再核对每张图的长度和散列。[原字节还原入口](../scripts/read_five_complete_fine_phase_original_plot_members_4f20805d.py)

```sh
python scripts/read_five_complete_fine_phase_original_plot_members_4f20805d.py --extract-from /path/to/downloaded-output --out fine-phase-png
```
