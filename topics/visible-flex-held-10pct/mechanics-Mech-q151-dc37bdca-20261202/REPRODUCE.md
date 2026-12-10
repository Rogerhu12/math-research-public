# q151 工程计算复现

## 第 11 节的数值复核

在本工程目录运行下列命令。需要 Python 3.10 以上标准库和 Node.js（已用 24 验算）。只读已发表的小表及几何参数，不需要运行优化器或恢复所有历史中间量。

```sh
python -B scripts/section11_readout_4f20805d.py
```

依次读出四厚双切横移、另加腕支撑的 16 组载荷、四个非零角的折点表及尺寸换算、六条 0° 压缩路径与六件方位往返、零幅相对 B 的节能。程序还调用各原脚本校验表值。结果相同表示这些测量可以复现。2% 判据按原比较项分别报告，见[第 11 节](REPORT.md#11-瓣幅路径与厚度依赖)及[分项表](notes/global_4f20805d/GAPS.md)。

折点换算表保留60°原固定弦的邻级差。要核对两级均放开原弦的实际结果，运行下列命令。它分别读取 M9 两份折点历史和 M11 原表，按 G3、G5 分列临界厚度、瓣幅、膜能、弯能、总能及各自通过 2% 与否。局部厚度分辨尺度另列。详见[放弦比较](notes/section11_measured_comparisons_4f20805d.md#两级均放开原弦的六十度折点)。

```sh
node scripts/released_60_two_levels_4f20805d.cjs
```

只给端角时，以下命令导出 16 案各 145 点的[双侧切触零压支](notes/yaw_cycle_material_distance_4f20805d.md)，含位姿、相对目标的材料点距离、分能、应变、力和力矩。另加腕支撑的[有载历程](notes/grip_two_levels_4f20805d.md)单列。

```sh
python -B scripts/yaw_cycle_material_distance_4f20805d.py --cycle > /tmp/q151-yaw.csv
```

若还要逐场核对 750 个减幅控制的两套积分，按[固定场附注](notes/fixed_C_same_field_checks_4f20805d.md)末尾的 `git show` 命令只取缺少的 55 件原文所在的压缩包，再运行

```sh
python -B scripts/section11_readout_4f20805d.py --original-tar /tmp/q151-c575.tar.gz
```

各级形状和能量的生成过程可从[两指接触](notes/HAND_YAW_ONLY_BOUNDARY_4f20805d.md)、[定幅路径](notes/amplitude_six_free_paths_4f20805d.md)、[方位往返](notes/actual_phase_history_figures_4f20805d.md)和[厚度比较](notes/phase_thickness_envelope_4f20805d.md)追到对应脚本、参数及原始运行。以下复原命令供需要读取旧求解过程时使用。

## 历史迭代输入

[此前完整原文](https://github.com/Rogerhu12/math-research-public/blob/7dd31db61df872d86b1e2a289563ea642f754c8d/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)。

从工程目录按原参数运行。读取旧迭代中间量前，先执行 `python scripts/restore_inactive_terminal_and_iteration_records_4f20805d.py`。它按固定提交取回完整原件、核对登记的69个路径和内容、再原位还原；已有本地更改时拒绝覆盖。用 `python scripts/restore_completed_optimizer_diagnostics_4f20805d.py` 恢复既有中间量；用 `node scripts/H060_compare_84_original_projections_across_three_force_sources_4f20805d.mjs` 生成固定间距、下端自由80°的84列比较。

离线读取已合并的重复作业文件前，在本目录运行 `python scripts/restore_exact_historical_material_body_aliases_4f20805d.py` 和 `python scripts/restore_repeated_job_outputs_from_identical_originals_4f20805d.py`。每组保留首份完整原文，脚本检查所有来源后仅在工作区还原相同副本。

读取跨批次的同名重复数值输出前先执行 `python scripts/restore_equal_name_numerical_outputs_of_earlier_runs_4f20805d.py`。恢复器先核 80 份保留原件，再恢复 95 份逐字节相同的副本；只读已检出的本目录文件。
