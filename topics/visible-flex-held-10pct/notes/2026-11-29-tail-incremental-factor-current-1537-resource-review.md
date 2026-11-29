# 完整即时 factor 分支对当前 1537 节点恢复的只读评估

范围：只读既有源码／notes，并对真实 command 中的标量预算做整数算术。没有改任一冻结源，没有矩阵、QR、BVP、原 audit 或旧算例重跑；没有启动第二个数值进程。

## 不重复登记的已付范围

`2026-11-28-analytic-incremental-complete-factor-preparation.md` 已登记 `complete_incremental_factor_mmap.py`（`3ef1a307…`）的两条存储插入、完整库存与静态依赖证明；实际执行只有 compile/help/describe，明确没有矩阵或 QR 数值运行。

`2026-11-28-analytic-adopted-incremental-factor-preparation.md` 已登记 `complete_adopted_incremental_factor_mmap.py`（`5ec33bdc…`）将同一真实直接 CSR adopter 与即时 record 存储组合；其十项源码身份和 compile/help/describe 已付，也明确没有实际矩阵／因子。旧 postconstructor mapper 的完整小线性问题核验不能迁移为此分支的数值核验。

本条新增的是它与当前 `ee65` retained-postprune、`f3ebb` phase-v2 及真实 $n=121,m=1537,k=40$ 预算的接线和成本判断。

## 真实匿名对象收益

原 `block_qr_v2.py` 中，每对先执行完整 QR、`_apply`、完整 top 复制及下一层三块 edge 复制。两条已发表插入仅在这些算术后保存当前四阵，并令消费完的两个旧 edge 列表项为 `None`。所有后来需要的 record 和下一层输入仍在；奇数末 edge 保持。原 solve、完整 CSR 残差及迭代修正都没有替换。

在当前完整维数，edge payload 为 272,976 字节，record payload（原 int32 pivot）为 508,684 字节。因此：

| 纯 ndarray payload 项 | 字节 |
|---|---:|
| 全部 1536 个初始 edge | 419,291,136 |
| 全部 1535 个消元 record | 780,829,940 |
| 原首层主要 old-edge + new-edge + record | 1,019,606,016 |
| 即时保存并清已消费引用后的主要 edge 项 | 419,291,136 |
| 上述主要项的差 | 600,314,880 |

差值不含常数个当前/前一 pair 的局部阵、LAPACK 工作区、CSR、模型、文件页与 allocator，因此不是实际 RSS 节省。即时分支仍保 1535 个完整 record、共 $4(1535)+6=6146$ 个完整持久数组。容量上界仍覆盖八字节 pivot、逐数组页对齐、manifest 和 journal。

## 为什么只换类不能穿过当前首门

真实 prepared command `819ce559ab3fd9c7a49ec1cc361746e7d2d39402e593784dc7d9d6c294775131` 中，当前 `65046973…` 预算最大的变量项是 `post_factor_mapping_copy_overlap=1436221364`，其次为 `complete_streaming_diagnostics=1424932796`。前者来自完整 warm CSR/factor 加 24 MiB，后者也继续支付完整 warm CSR/factor 和诊断块。

保持当前全部预算规则，仅删掉已不适用的旧 mapping 项，原无观测 baseline 信用的 3,859,300,276 字节首 RAM 门只会降到 3,848,011,708 字节。不能把 600,314,880 字节主要匿名对象差直接从该门中扣掉。

要真实用这条结构，需独立明确的阶段预算：完整 tmpfs $B$ 继续全付；当前 construction 中的剩余匿名 edge／pair／工作区另付；原构造和完整库存返回后再进 ready，而不是继续收取已经结束的 constructor 匿名峰。仍须保原动态写入 $W$、joint 元数据 $J$、misc、external margin 及原 nonlinear allowance。当前 $B=1464983552$、$W=156237824$、$J=8388608$ 均不因即时 mapping 减少。

按当前原 nonlinear allowance 为 1 GiB、misc 为 64 MiB、external 为 512 MiB 的规则，即使 constructor 已结束，ready 阈值仍为 3,307,331,584 字节加未获原观测信用的 baseline；本次初始 baseline 完全不抵时为 3,496,820,736 字节。这是该保守预算模型的条件阈值，不是算法所需 RAM 的数学下界。它说明：即时 factor 单独不能保证约 2 GB 的共享窗口可运行，也不降低首借用磁盘门 999,378,944 字节。

## 三个实际接线缺口

1. `prefix_complete_jacobian_qr_driver.py` 的真实 factor 选择仍硬指向 `ef3` 的 postconstructor 类。新分支需要独立、如实的 class/owner/installer 身份；不能把 `5ec` 贴为旧 `ef3` 的执行。
2. 当前 `f3ebb` phase-v2 在唯一 factor-init caller 上要求原 constructor 已返回且 CSR discard 已返回。即时分支在 QR 前就预分配 factor；该原判据不适用。应另设真实 construction、records、完整 constructor+inventory 返回、ready 的相位，所有 trim、原 residual/refinement 和未来 nonlinear 边界按此核算。文件存在不能证明构造返回。
3. 当前 `ee65` borrowed adapter 明确要求旧 constructor code object，以及透明 `CompleteCSRBeforeQRStore` 闭包内的 `old_adopt` cell。`5ec` 构造器通过 `disk_policy.adopt_store_for_before_qr` 调用，与该合同不同。若复用当前旧 630 MB CSR，必须独立接入严格同点／全三数组哈希／zero-free 已压缩恒等协议，不能跳过该入口或重贴旧 code identity。

原直接 CSR／完整偏导责任、旧 temporary backing 的归属、完整新 factor 容量、真实释放后再建下个 J、所有科学门均继续保留。若采用此备用方向，缺的是以上最小来源/相位/预算接线及本分支第一次真正完整方向与残差检查，不是重做 11-28 的静态准备结论。

当前唯一 design 资源 waiter 不因本只读评估改变；真实资源窗口满足已冻结入口时继续原恢复，不为备用实现另启竞争进程。
