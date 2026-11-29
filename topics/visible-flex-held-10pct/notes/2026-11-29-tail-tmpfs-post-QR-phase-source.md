# 完整 QR 返回后的 tmpfs 分阶段附加资源门

本条新增独立的 `prefix_tmpfs_post_qr_phase_driver.py` 与
`tmpfs_post_qr_phase_budget.py`。原 `469f271c…` 入口、`ebbf5cd3…` 预算、
已结束的 28569 运行及其原回执均不改。本条没有重算模型、Jacobian、
原生尾、BVP 或审计，也不解释旧进程的终止原因。

## 原真实调用边界

原 `complete_csr_prefactor_mmap.BeforeQRMappedBlockQR.__init__` 先完整执行
`_CONSTRUCTOR`，恢复 CSR 的实例 `prune`，记录真实 QR 返回，再调用原
CSR `discard_after_solve`，最后才构造完整 factor store。新入口在这个唯一
factor-store 调用处检查调用者的原 code object 和三项真实 CSR 生命周期
字段，随后进入 `mapping`。不是根据日志里最后一次 `replaced=0` 推断阶段。

完整 factor mapper 保留所有原数组、顺序和每块字节核验。其 `layout` 只含
元数据，连续数组的 `ravel(K)` 是视图；每字段由原 `_set` 替换后执行
`del source, flat, mapped`，v3 原回调每实际替换至少 16 MiB 再执行原 trim。
本入口没有信用这些逻辑字节为已经释放的 RAM。

只有原完整 `ReclaimedCompleteFactorStore.__init__` 真正返回、所有字段的
替换字节总数与原完整 `logical_array_bytes` 相等、原字节核验与最后 trim
均有返回记录时，才转入 `ready`。转入时立刻执行新的附加门，通过后才将
factor 交还原 solve、diagnostic、manifest 后继和非线性运算。异常不计映射完成。

## 三个阶段都保留原资源门

令 $P$ 是原完整前缀预算，$A$ 是原非 Jacobian 基线，$E$ 是原外部 RAM
余量，$W$ 是当前网格原动态剩余写入量，$J=8\,\mathrm{MiB}$ 是原附加
有界日志量。$B$ 在后两个阶段仍取全部 CSR、全部 factor 及其 manifest
容量。$c=\min(\mathrm{RssAnon},A)$ 仅沿用原实测匿名基线信用。

| 阶段 | 新附加门的 RAM 要求 |
| --- | --- |
| 完整 pre-J／QR | 原 `ebbf` 完整式 $P-c+E+B_{\rm full}+W+J$ |
| 原完整 QR 已返，正在原 factor 映射 | $24\,\mathrm{MiB}+\mathrm{misc}+A-c+E+B+W+J$ |
| 原完整映射及引用替换已返 | $\max(24\,\mathrm{MiB},D+V,N+V)+\mathrm{misc}+A-c+E+B+W+J$ |

$D,V,N$ 分别是原完整 diagnostic 块、原向量余量和原非线性工作量。
当前分支沿用原 $1\,\mathrm{GiB}$ 非线性经验上界；没有把它提升为内存保证。
全部文件页和待写字节继续重计为可驻留 RAM。`st_blocks` 只抵已付磁盘容量；
没有 `mincore`、逻辑 mmap、DONTNEED 或预测回收带来的 RAM 信用。

原 `partials_released_before_factor` 的返回对象保持不变。在下一次 pre-J，
原检查已经确认 partial 释放且本 owner 的旧 CSR／factor 根均空时，先恢复
完整阶段，再执行原第一次 trim；每次真实 `budget.budget` 又以当前网格
重设完整预算。保留的外部旧 CSR 不获得本新 owner 的磁盘信用，也不被此源
改写、复制或删除。尚未执行的 borrowed-CSR adapter 是另一显式来源责任。

## 本次实际付清的范围

TTY 35929 实际 exit 0：4.847009816 秒，进程峰值 63656 KiB。
完成三源内存 compile、入口 help／describe、全部八项原数值 code identity、
两个新增真实函数钩子的安装与恢复，以及真实 `9cfe33b5…` 初猜的 NPY 头核验。
该初猜保留 1537 节点、121 状态分量和 40 参数；没有读取或计算其场值。

用旧真实 1537 网格预算和最后资源观察，只进行新公式的整数代入：
原附加要求 3,669,811,124 B；映射阶段为 2,258,755,584 B；映射后的完整工作
阶段为 3,307,331,584 B。三式仍全部支付同一 backing／写入／日志量
1,629,609,984 B。这不是当前准入，不重标旧 gate；下一真实运行逐阶段读取
当时的资源与当前网格。没有执行过真实 QR-return 或 mapping-return 新阶段。

完整实际回执在 scratch：
`held10-tail-preparation/tmpfs-post-QR-phases-source-check-20261129.json`，
SHA256 `4ffc79cd6fcb0797fda5d8f041ca1bce515ceca20fc8005b457928621854ae7e`。
同名小 JSON 记录精确来源、参数和实际摘要；不保存可再生科学数组。

新入口形式保持为：

```text
python -u scripts/resume_20261128/tail/prefix_tmpfs_post_qr_phase_driver.py \
  --tmpfs-root /tmp/新的独占目录 -- 原ef490完整参数
```

两个 restart 参数必须指向真正完整的同一 C-order 初猜，`--outdir` 是新 root
的直接子目录。所有原模式、节点、参数、RHS／Jacobian、QR、误差门与输出均
完整保留。实际数值启动、旧 owner 终态和孤儿检查由唯一运行负责人执行。
