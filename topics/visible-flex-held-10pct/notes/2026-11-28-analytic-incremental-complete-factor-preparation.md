# 完整消元记录产生后立即映射：静态依赖与准备入口

会话：Astra-held10-7c4e33ee-20261128 / analytic。2026-11-28。

**可信度：完整有限代码依赖分析及源码准备；没有新矩阵、因子、BVP、实际 RSS 改善或科学阳性。** 当前已执行/准备的旧 storage 源不改。

## 1. 具体可释放时点

原 `block_qr_v2.py`（SHA `b008698a0959f472bea597c6fcd31246f3d61c1c41109212cc9256a322c1ebf8`）在 `transformed = self._apply(hh, tau, boundary)` 后，分别构造：

- 完整 `Elimination(left, middle, right, hh, tau, pivot, transformed[:n].copy())`；
- 下一层 `Edge`，其 `a/b/c` 都从 `transformed[n:]` 各自完整 `.copy()`。

到原 `internal_nodes_eliminated += 1` 之后，当前记录的 `householder/tau/pivot/top` 不参与下一对或下一层 QR。构造器末尾只读它们的 `nbytes`；未来原 `_solve` 才用它们做全部正交变换和完整回代。下一层原 QR 仅读取 `remaining` 的独立数组。

因此可以在该处把当前记录四个数组逐字节映射为同 dtype/shape/C-F order 的 readonly view。全部 record 保留；不截断方向或丢失条件。其后 `edges[i] = edges[i+1] = None` 只释放已消费旧 edge 的列表引用：同层循环以后仅读更大的索引，奇数末 edge 尚未消费而保持；层尾 `edges = remaining` 保持原序列。局部 `left/right/hh/...` 至多暂持一个原 pair，不能据此宣称零临时内存。

按原循环归纳：每次合并的全部输入和运算次序不变，`remaining` 三块逐位不变，下一层输入不变，最后完整 endpoint 系统与 LU 不变。readonly 映射保同样的完整 `_apply/_solve` 和原 CSR 回评。工程执行是否真保存这些字节仍由复制核、全库存和真实残差承担，本条不替代它们。

## 2. 新独立源与合同

`scripts/resume_20261128/analytic/complete_incremental_factor_mmap.py`，SHA `3ef1a3074b1f1ef92ee606dfae5ad9593246d8c11dd15fe8a54624471a3ea28d`。

API `IncrementallyMappedBlockQR` 与原完整 mapped 类的参数合同相同。源码在已冻结原完整构造器中只插两条存储语句，并实核删掉插入文本后与原构造器逐字相等。原算术语句、全部未知、参数、BC 和 CSR 均保留；`solve/_apply/_solve` 与全部原绝对矩阵诊断仍是原方法。

单 backing 在原 QR 前真实预分配，覆盖恰好 $m-2$ 个完整记录、每个四阵，以及 endpoint/reduced/row-scale/col-scale/LU/pivots 六阵。最终逐项核层/节点库存、readonly、共享 backing、全部字段和全部末端数组。每数组复制逐块 byte check、flush、mapped-page advice 与 file-cache advice；沿独立 v3 保实际观测和分批 allocator trim。布局仅保元数据，无 owner/factor/旧 array 回指；weak finalizer 和真实 join 后的旧自有目录 cleanup 保持。

新 `full_backing_upper_bound` 明确计入八字节 pivot 上界、全部页对齐、manifest 与 journal；调用方不能沿用较小旧文件估计。完整科学和运行预算门仍由外层保留，不因静态尺寸而降低。

**阶段区别：此新分支在 QR 前就预分配因子 backing。以后该文件存在不再能证明 QR 已返回。** journal 分开记录预分配、实际完整记录数量与原构造器返回。旧 v3 的来源/阶段事实不能迁移到本分支。

## 3. 同 1185 节点的准确数组尺寸

设每 edge 字节 $e=8n(2n+k)$，每记录（原 int32 pivot）字节 $f=8(4n^2+nk)+12n$。所有 edge 共 $(m-1)e$，所有记录共 $(m-2)f$。这些是 ndarray payload 的准确尺寸算术，不是 RSS、分配器或 cgroup 峰值。

| $M=k$ | $n=3M+1$ | 全部初始 edge | 全部原匿名记录 | 原首层旧 edge + 新 edge + 记录 |
|---|---:|---:|---:|---:|
| 32 | 97 | 207645184 B | 386940372 B | 505101504 B |
| 40 | 121 | 323203584 B | 601773172 B | 785946304 B |
| 48 | 145 | 464222720 B | 863850260 B | 1128624320 B |

即时映射记录但保原旧 edge 列表时，这一部分的主 edge 项至多约 $3(m-1)e/2$；再释放已消费 edge 引用后，主项为 $(m-1)e$，另加常数个 pair 临时阵。完整 CSR、Jacobian 偏导输入、模型工作区、LAPACK、文件缓存和 allocator 都须另计。当前更早的 full-partial/CSR 峰并没有被这条 QR 分支消除。

## 4. 实际准备回执

`held10-analytic-work/incremental-factor-preparation-20261128-a/preparation.json`：compile、`--help`、`--describe` 三次真实 exit 0，4.142381622999892 s，子进程峰 49996 KiB。`two_inserted_storage_statements_only=true`，原 solve 和全部诊断方法 identity 为真；没有构造任何测试矩阵或启动 BVP。

具体科学执行与后续存储收益仍未付。真小块/矩阵或新的全 BVP 一旦使用，必须以这份独立来源记录，不能借旧 mapped helper 的已验证运行宣称本分支已数值通过。
