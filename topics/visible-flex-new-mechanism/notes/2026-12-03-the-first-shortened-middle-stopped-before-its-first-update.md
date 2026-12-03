# 缩短中桥的首次计算在第一次更新前停止

[公开运行 47025970179，任务 143978844792](https://github.com/Rogerhu12/math-research-public/actions/runs/47025970179/job/143978844792) 成功还原三份归档和六个指定物理状态。第一次目标函数计算在拼接点云时出现 NumPy 维度错误。**接受的拟合步数为 0，完成的物理验证层数为 0。** 本次没有产生共同截面的位置差、Gauss 误差、闭面直径或厚度读数。

## 当次固定输入

主提交 `283cc9928984f6d732d64d29fe085d7fe4c459e5`。入口 [缩短中桥程序](../scripts/r938_two_sided_strong_gauss_on_the_actual_shortened_middle_cap.py) 的当次 Git blob 为 `93b22d3311e06123f5b5511ba70a88a4c353c908`，文件 SHA256 为 `94db737321f9e43f909d8b93c5898d890acaa87514daaf545f4d76c0d65302ee`。配置 blob 为 `df182532de3a427bc6969254f11d2477fc876d17`，工作流 blob 为 `d96cfc503cc065de48c80e56544855f86973cba2`。目标是把原腰侧 $t=.1$ 与同一固定材料中真正极帽侧 $t=1.471508820159193$ 的圆周在中段对接，保持原腰及 $\sigma=.19,H=1.17$ 的单一极盘。

| 父运行 / 归档编号 | ZIP 字节及 SHA256 | summary.json 字节及 SHA256 |
|---|---|---|
| 47002297778 / 15676225836 | 21,459,593 · `e4166adc5104fc89e3b3ba226ea78b21254f80af1bbb998cb34b712e3da1cfec` | 70,805 · `90de27a2954046c6139ff49edc1382615427904b79d1073b2c2d82498379bfb6` |
| 47019727451 / 15680636170 | 20,239,882 · `d65a3b0f2eb7ea95b9d3ac446eadce95ccf4eb7c492ae979006817217c426ad7` | 40,809 · `b32eeaed15ab9c7b73f0bdd58af3cfd8bfed566758bbf3fc153fdacc767eb17c` |
| 47023562656 / 15681495004 | 5,835,305 · `6030affddf379405391ebab5592ec860fda4baf241165db7eb3fd088004a0bce` | 11,099 · `783229d9b39573edde5054f626c057f51ab910ddab68a4193b4554a44a569526` |

| 成功读取的字段文件 | 字节 | SHA256 |
|---|---:|---|
| physical-shoulder-2.npz | 1,874,830 | `900a18cbc68050572ecd7605ebdd2c69a1d50ae06ff7c22500ac4e3496f9559b` |
| matched-bridge-disk-2.npz | 146,483 | `e0983a7df108f5d66edc9a04553b6728c436d430bba236b0eaa863bb4e1f97a7` |
| compact-material-field-2.npz | 15,150 | `0fd96f5ab74fb9e4fc150bfc03f658e7dd466485c9a75f03a300e9c0f837bc32` |
| one-rigid-polar-disk-with-both-rim-limits-2.npz | 3,591,176 | `72ed34983139c2e9498f1440e0b778189889179b9022a1660e148b0e9ef92a55` |
| positive-ramp-256.npz | 3,357,158 | `988b90308f9091515897a1b6dc228c87ce33065f9d13a08f162757156718f64a` |
| true-outer-rim-256.npz | 70,812 | `95945586be660eec4e4ec7cd258a2ae3e4d96d88915df8f0e53119ced66caac9` |

## 停止位置与归档

调用栈为当次源码第 566 行的入口、第 540 行的 `main`、第 339 行的 `optimize` 和第 310 行的 `Objective.evaluate`。左右行进帧选取四个径向站、八个方位标签。表达式 `frame[:, self.ids, :3, 3]` 混合了整数数组、切片和整数列，NumPy 将八个标签移至首维，返回形状 $(8,4,3)$。固定点云的第二维是八个材料标签，于是沿首维拼接时报错，原文包含 “the array at index 0 has size 8 and the array at index 1 has size 4”。实际物理位置和其导数均可先用普通切片取第 3 列，再用 `np.take(..., self.ids, axis=1)` 明确选方位轴，保留 $(4,8,3)$ 以及导数最后的控制维。该修正可供后续新材料的双侧输送复用。

外层测得 **2,284,620,464 ns**，含导入和 I/O；程序内部 **1,314,411,940 ns** 已计入该数。旧负肩与极帽末端各自重新积分次数均为 0。摘要 2,800 字节，SHA256 `d4c7d8639d0f74cad05a7501dc38dba32cd7f6df7a5f391f7338ea7facee9da9`；[输出归档 15682952860](https://github.com/Rogerhu12/math-research-public/actions/runs/47025970179/artifacts/15682952860) 为 1,973 字节，ZIP SHA256 `7ff12305282125af8bca1a97979fe948468ba9226b5a4736142ef5b85baf3cd0`。该归档只有部分摘要与回执，后继计算没有可恢复的已拟合控制。

原指定腰、长负曲率区和指定单盘已有独立的[镜面对称经线厚度排除证明](../results/R938-the-true-compact-mirror-waist-cannot-reach-its-small-spindle-with-the-original-long-negative-turn.md)。本次代码错误没有提供新的几何排除；同一固定材料的厚闭面拟合不再重投。
