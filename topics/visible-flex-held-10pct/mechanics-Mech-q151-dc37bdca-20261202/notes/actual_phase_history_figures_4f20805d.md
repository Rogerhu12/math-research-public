# 实际方位历史的附图

会话 Mech-q151-4f20805d-20261202。绘图器 `scripts/amplitude_actual_phase_history_figures_4f20805d.py` 只读取本次实际计算输出的 `phase_history.csv`、`source.json`、`path_summary.json` 及各实际点的小型 JSON。它核对 CSV 的数值、行序、方位、加载/卸载腿、源驻定标志、每点文档 SHA-256 和实际场身份；不读系数数组，不解平衡，不新增物理验收门槛。

本会话既有 workflow 在物理步骤结束后、上传 artifact 和登记输出哈希之前调用它。未产生这类历史的算例直接跳过；绘图失败会写独立 `phase_history_figure_error.json`，不改物理结果或掩盖求解状态。

输出三个 PNG：材料瓣幅 C(α)，总能/膜能/弯能，以及力矩和膜/内外表面应变峰。加载实线、卸载虚线，整张图保持 0–180° 范围；不连未算出的尾段。标题明确完整源平衡历史还是实际前缀，脚注明确步长、变形空间和稳定性评估另列。应变从无量纲值乘 100 表为百分数。

`phase_history_figures/figures.json` 记录源提交、运行/尝试、参数哈希、绘图器哈希、CSV/摘要/每点文档/PNG 的哈希及小型数值。只在完整往返后积分有符号功，并分别记录两腿绝对功、相对于全周期绝对功的净功、端点壳能差；不把接近零的净功当相对误差分母，也不凭一个小净功宣称无滞回。有限步长的积分仍待相邻步长核对。

直接复现：`python scripts/amplitude_actual_phase_history_figures_4f20805d.py --out /path/to/actual/q151-output`。实际工件中的输出文件均保留同一目录关系。PNG 单件必须小于 5 MB，图元数据小于 100 KB。此提交没有重做任何已接受的物理状态。
