# q151 工程计算复现

[此前完整原文](https://github.com/Rogerhu12/math-research-public/blob/7dd31db61df872d86b1e2a289563ea642f754c8d/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)。

从工程目录按原参数运行。读取旧迭代中间量前，先执行 `python scripts/restore_inactive_terminal_and_iteration_records_4f20805d.py`。它按固定提交取回完整原件、核对登记的69个路径和内容、再原位还原；已有本地更改时拒绝覆盖。用 `python scripts/restore_completed_optimizer_diagnostics_4f20805d.py` 恢复既有中间量；用 `node scripts/H060_compare_84_original_projections_across_three_force_sources_4f20805d.mjs` 生成固定间距、下端自由80°的84列比较。

离线读取已合并的重复作业文件前，在本目录运行 `python scripts/restore_exact_historical_material_body_aliases_4f20805d.py` 和 `python scripts/restore_repeated_job_outputs_from_identical_originals_4f20805d.py`。每组保留首份完整原文，脚本检查所有来源后仅在工作区还原相同副本。

读取跨批次的同名重复数值输出前先执行 `python scripts/restore_equal_name_numerical_outputs_of_earlier_runs_4f20805d.py`。恢复器先核 80 份保留原件，再恢复 95 份逐字节相同的副本；只读已检出的本目录文件。
