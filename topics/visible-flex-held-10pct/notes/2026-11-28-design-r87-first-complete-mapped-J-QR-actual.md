# 同一完整状态的首个全映射 Jacobian 与 QR 实际返回

2026-11-28 的唯一原求解 TTY `66643` 已真正越过先前的 metadata 参数冲突，返回完整 CSR、完整 QR 及首个线性方向。输入仍为同一份未接受的 $\lambda=.256$、$M=32$ 完整检查点 `97ec9d07c25d18cd7da7dbade7d5f0902fc1c48b3bbad2ee5b22abe432ed4279`。这是一条数值实现返回；最高真正接受的设计仍为 $\lambda=.128$，本条不把线性返回算作 BVP 接受。

## 完整矩阵与来源

实际 `complete_CSR_assembly_return` 在 148.6278018060002 s 返回，包含全部 114977 个未知、25984802 个显式存储项、1184 个区间，以及完整入口、末端、参数行。原 $dP$ 中点更新保留。三个完整 CSR 数组的 SHA-256 与上一 TTY 88776 在 metadata 异常前实际完成的内部矩阵逐一相同：

| 数组 | SHA-256 |
|---|---|
| data | `3e0258a5fa4151a30deae8bbcf0a202c21d467c3aeb37aca65978666ace4465c` |
| indices | `860832b2bdb1a1e105c54a95faa4595e661c6d53ede6d2d0433c02bcb082984a` |
| indptr | `daea67b0285bf1820d88c0641e4f43dde9186bb07bfcc452c009eb91b048ab85` |

这是两次真实计算的完整数组哈希对照，没有重新运行物理列测试或另一套矩阵核验。此前四个完整 partial 数组均已真实释放；进入 factor 前，registry 无活 pair，对应的两个自有 partial backing 目录已消失。完整 CSR 由 QR 直接接管，没有复制第二份完整 CSR。

## 首个完整 QR 与原残差检查

首个 factor 在 162.40467259400066 s 返回，首个 solve 在 163.79663025000082 s 返回。QR 保留 1183 个内部节点消元、11 层递归及全部 32 个参数；统计因子字节为 386940372，完整 mapped factor 文件为 398401536 bytes，共 4738 个数组。全部复制块逐位核对，原完整矩阵残差与两步 refinement 保留。

首个返回的原统计逐字列示如下：normwise backward error 为 $2.317237158375996\times10^{-27}$，componentwise backward error 为 $1.0$，refinement steps 为 2。这些是原实现的后向误差统计，不能改称为绝对残差、BVP 误差或数学证明。相邻 JSON 保留首个原返回整行及其确切 UTF-8 行哈希。

在返回方向之前，完整 CSR 与完整 factor 两个 store 均实际执行页释放，两个 `last_solve_page_release` 均为 `clean_mapped_pages_advised_DONTNEED=true`、`error=null`；未删任何矩阵项。页 advice 成功不等于已证明文件缓存或 cgroup charge 降低。首个方向返回时记录的最大 RSS 为 928860 KiB，仅覆盖至此的实际执行，不是整个后继 BVP 的最终峰。

## 后续数学状态

求解继续原 Newton、线搜索、网格更新以及全部 RMS、物理 BC、域和度量门。新入口只修日志函数的局部形参名，保留 producer 的全部字段和原数值源。原完整矩阵与方向已返回，但本记录没有宣称新的已接受 Newton 步、最终 raw、度量审计或 $\lambda=.256$ 接受。后继实际终态另行记录。
