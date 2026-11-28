# 同一个真实直接 CSR 与完整即时 QR 记录的独立组合

日期：2026-11-28。范围：独立来源组合、尺寸证明和真实 compile／help／源码身份回执。没有新矩阵求值、没有 QR 数值执行、没有 BVP，也没有改变当前 `97ec9d07…` 科学状态。

## 目的与当前执行路径

当前真实后继默认仍使用已经有完整小矩阵逐字验证的直接 mapped CSR，以及原 QR 全构造返回后的 factor mapper。它不为本准备入口等待，也不自动选择本入口。

原即时 record 准备源已经保持全部 QR 算术，只在完整 `top` 和三块 `remaining` 数组复制完毕后保存该条完整消元记录，并清掉已经消费的旧 `edges` 列表引用。不过，那个独立入口仍会在 QR 前复制一份 CSR。新入口把它与已经付过真实小核的“同一个直接 CSR” adopter 明确组合，避免为了使用即时 record 又新增第二份完整 CSR backing。

新源：`scripts/resume_20261128/analytic/complete_adopted_incremental_factor_mmap.py`。

SHA-256：`5ec33bdc742ea556c081b9a4684d7b5e1aa6e33f24eb58e9f4b2bb6931102aa9`。

两个直接冻结依赖为：

- 原完整即时 record 源 `complete_incremental_factor_mmap.py`，SHA `3ef1a3074b1f1ef92ee606dfae5ad9593246d8c11dd15fe8a54624471a3ea28d`。
- 显式动态磁盘最低余量源 `complete_streamed_csr_disk_policy_v2.py`，SHA `ef3c5344c1ccaebd22e895d7d5ecc2b1303831974648ce0166e019ba90e56576`。其余完整偏导／CSR／QR 依赖仍由这个来源图逐项校验。

所有旧源不变。本条不把即时 record 分支称为已经数值验证；此前真实小矩阵验证支付的是同 CSR adopter 与原全构造后 mapper，范围不能偷换。

## 完整库存与原数学保留

组合类为 `AdoptedIncrementallyMappedBlockQR`，构造参数与既有完整 QR storage 类相同。完整矩阵必须来自显式直接 CSR 分支；adopter 重新核同一矩阵、完整三数组、shape、原始 hash 和尚未压缩一次的状态，不接受替代矩阵。

之后原完整递归构造对象直接复用。每个内部节点保留 `householder`、`tau`、`pivot`、`top` 四个完整数组；只有当原算术已完成下一层三块边数组的全部复制，才映射保存当前 record 并释放其旧 edge 列表引用。下一对和下一层仍执行原数学语句。尾端完整矩阵、缩放和小 LU 依原次序计算；构造返回后再把六个端点数组映射。最终必须核出恰好 $m-2$ 条完整记录、$4(m-2)+6$ 个完整数组，没有丢弃参数、边界行或奇数层的剩余 edge。

原 `solve`、反向代入、LAPACK 应用、完整 CSR 残差、绝对行和与迭代修正方法保持原方法。新源没有把即时存储等同为新的 Jacobian 或数学存在性证明。

明确的组合变化只有：外层容量检查改为当前 CSR 已存在时的新增完整 factor 容量；原复制 CSR 的调用改为真实同 CSR adopter；即时 store 接受显式至少 128 MiB 的动态工程余量；容量按每个原数组逐页计算而不额外累计最坏页尾浪费。原 real free 检查、完整 `fallocate`、逐块字节核验、flush、page advice、完整 inventory 门仍执行。源码替换逐项可逆，撤销声明的存储替换即还原原函数文本。

## 生命周期、身份和预算

此组合只分配一份完整 CSR，以及一份预分配的完整 factor 文件。CSR 的实际 owner／installer 绑定组合来源，CSR 算术及最小余量分支同时保留其实际来源 SHA；不存在把新类贴成旧 mapper 的来源替换。完整 partial registry 和原两套真实终止后的自有目录清理函数继续复用。factor 独有目录仍为原允许的 `complete-qr-incremental-*`，里面只有完整 backing 和 layout；额外 journal 在存储根目录之外。

**即时版本在原 QR 构造返回之前就预分配 factor 文件。文件存在不能用于推出原构造已经返回。** 必须读实际阶段 journal 与 `original_QR_constructor_returned`。此前全构造后 mapper 的文件存在推论不能移用。

完整 factor 容量按已经列明的全部原数组形状推导，pivot 允许 8 字节。在 $n=97,m=1185,k=32$，完整文件仍为 398,401,536 字节上界；manifest 和 journal 各保留 8 MiB。加原完整 CSR、其 16 MiB 清单预算和 128 MiB 外部余量，两个条件阶段仍分别为 700,432,384 和 878,456,832 字节。外层 partial owner 元数据及动态科学输出／有界观察写入继续另付；只有 partial 的真实所有引用和文件都消失后才可使用后一阶段峰。

这些是完整库存和顺序的静态预算。即时映射会减少已完成记录及消费后 edges 的匿名持留，但仍须加当前完整 edges、LAPACK 临时量、原 CSR、模型缓存、文件页和实际基线；没有把逻辑文件大小当作 RSS 或 cgroup 收益。共享资源的瞬时变化仍由真实 gate 和分配错误处理。

## 真实准备回执

工具块 `e974a1` 的 compile、`--help`、`--describe` 返回码均为 0；总 5.341340798 秒，最大子进程 RSS 61,796 KiB。十项代码对象／完整方法／当前默认不被替换的身份检查全部为真。该过程没有构造测试矩阵或实际因子。

配套 JSON 保存完整两阶段静态预算、每项来源替换和真实小回执。实际进入本分支后的完整方向、原残差、工程终态和科学验收，必须由后续真实执行另行登记。
