# 已完成场的原优化迭代记录

旧的逐迭代 `progress.json` 原文位于 `results/source_receipts/completed_original_optimizer_diagnostics_4f20805d.tar.gz`。同名 CSV 列出每个原路径、SHA-256、Git blob、生产清单及已公布的终态文件。本文所列固定截面或加载场的求解器已记录完成；这些状态的位移空间收敛范围仍依各物理结果判定。

在工程目录运行 `python scripts/restore_completed_optimizer_diagnostics_4f20805d.py` 即可恢复原路径。工作流在运行原数值程序前自动执行相同的恢复。这只展开已存数据，保留每个成员原有的字节序列、浮点数写法和 SHA-256。

## 四个厚度的首级手持行程

16 份 K6/M4、10° 步长的原始整圈 JSON 来自运行 46921753317 和 46923338874。每份保留 73 个控制位置及原有释放记录、外功和模型信息。原报告对各场余力、空间收敛和释放结果的限定继续适用。

[逐文件索引](../results/source_receipts/contact_first_level_original_cycles_4f20805d.csv) 列出各文件的原路径、字节数、SHA-256、Git blob、生成程序及运行清单来源。[原始 JSON 压缩包](../results/source_receipts/contact_first_level_original_cycles_4f20805d.tar.gz) 内使用原路径。可在工程根目录执行上面的恢复命令，随后直接运行已有读表程序。[压缩前的公开 Git 快照](https://github.com/Rogerhu12/math-research-public/tree/8983f0748e78070d8208804c4c1f7da4c2207d9a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs) 也保留各文件原文。
