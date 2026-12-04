# 已完成场的原优化迭代记录

旧的逐迭代 `progress.json` 原文位于 `results/source_receipts/completed_original_optimizer_diagnostics_4f20805d.tar.gz`。同名 CSV 列出每个原路径、SHA-256、Git blob、生产清单及已公布的终态文件。本文所列固定截面或加载场的求解器已记录完成；这些状态的位移空间收敛范围仍依各物理结果判定。

在工程目录运行 `python scripts/restore_completed_optimizer_diagnostics_4f20805d.py` 即可恢复原路径。工作流在运行原数值程序前自动执行相同的恢复。这只展开已存数据，保留每个成员原有的字节序列、浮点数写法和 SHA-256。
