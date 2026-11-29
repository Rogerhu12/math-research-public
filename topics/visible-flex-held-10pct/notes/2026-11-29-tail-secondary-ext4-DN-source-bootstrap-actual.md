# 普通 ext4 上的第五 DN 完整源码准备：实际返回

可信度：**工程执行事实；不是新的数学或数值接受结论。** 本记录接续 [第五 DN 与 own fixed 普通盘路径核对](2026-11-29-tail-fifth-DN-and-own-fixed-secondary-ext4-path-review.md)，记录此前尚未执行的原源码安装和原生程序复制。实际时刻为 2026-11-29 01:56:40 UTC。

## 实际完成的范围

在已声明的独占 ext4 执行根下，新建了普通目录

```text
/workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a
```

这里是本地临时执行空间。它与设计进程的 CSR 迁移和计算目录分开。新脚本 [prepare_secondary_ext4_dn_work.py](../scripts/resume_20261128/tail/prepare_secondary_ext4_dn_work.py) 的 SHA-256 为 `d8928fe483713fa3038e2bc477363892808e1a15b5153c66cdb0d176a1d01588`。本次真实执行已返回 0，脚本内部墙钟为 4.517397579998942 秒；没有测量进程峰值内存。

脚本先核根 owner、设备及原编译资料，流式复制原生程序和三份原 provenance JSON，再顺序执行下面两条已有安装器。每条实际 argv、源文件哈希、stdout、stderr、返回码和用时均保存于本地完整回执。

| 实际操作 | 返回码 | 内部墙钟（秒） |
|---|---:|---:|
| 原 `resume_m3/install_bounded_chord_tail.py`：从原 `periodic-source` 生成新 `chord-source` | 0 | 0.4185918839975784 |
| 原 `prepare_native_complete_memory.py`：新内存来源树及逐请求写入预算 native 安装 | 0 | 3.6057827479999105 |

本次 bootstrap 明示 $M=24$、spacing $=3$、quadrature $=512$、steps $=16$、workers $=4$。它只为第五协调器准备可用的真实源码与可执行文件身份。后继实际尾场的模式数和物理参数仍必须取自真正接受的 $\lambda=1$ 输入，按该输入另建 final-M runtime；本次没有把 M24 当作最终模式数。

## 原编译与新复制的区别

复制后的 `frozen_flow_batch` 为 125248 字节，完整 SHA-256 是
`1b47ed47e70e35a08f11173b1f17a5d1c2ee046f59f54f235ee5fa56de07af94`。原文件和复制文件的字节长度、完整哈希相同，原文件仍保留。

这份程序的编译来源仍是 2026-11-28 17:24:17 UTC 的真实 `native-recovery-build-20261128/summary.json`，SHA-256 为 `78ae784db1b4936b2de58e15dce81d6353da153e6ce303362b2981c43a10e4b9`。本次将其逐字复制到 `original-provenance/original-native-compile.json`，没有改写原时刻、原命令或原返回码，也没有宣称发生新编译。原 recovery setup 和 chord install 同样原字节保存在 `original-provenance/`；新目录的 setup、install 和 manifests 是此次实际准备的新记录。

源树清单实际覆盖：原 periodic 74 个文件、新 chord 74 个文件、memory-input 76 个文件、新 native 84 个文件。安装前后重新核了原树全部文件身份；原科学输入及原 setup、manifest 均未修改。

## 实际来源门与范围

对新目录实际执行并通过了第五 literal bridge 的 `check_bootstrap`、`native_request_write_budget.verify_prepared_manifest` 和 `native_complete_memory.verify_prepared_native`。这三项读入真正生成的新 manifests，保留原 complete-memory、typed COO、bounded point cache、响应后 last 生命周期与 native 逐请求写入预算的来源合同。

新目录的主要回执如下；完整库存、编译材料和安装 stdout 留在本地，仓库只保存脚本、参数及哈希。

| 新文件（相对上述 work） | 字节数 | SHA-256 |
|---|---:|---|
| `source-preparation.json` | 130236 | `2ba6e1ed1ae5dec7d05ab1f2bdb63d05083f3cbceda0fa9a0268a8a89ad4790d` |
| `recovery-setup.json` | 12185 | `84cc69a93b872cc08084aaa153b87cbe267f6cc33144a5db04e882148ce59799` |
| `chord-install.json` | 1706 | `29135857350d1c29ed52e02b4c982e0c742af56ee42a12da2aed686888e83370` |
| `native-tail24/native-manifest.json` | 23872 | `c6fc010c200e77597a623b64fb14fef004a332c6630c984f2e7b81e722801d34` |
| `native-tail24/native-complete-memory.json` | 41701 | `1eb6cb926b375b98fe6ff4874a9e2ff9ed0220d795d8468e2589f1b762f914ed` |

实际准备前同设备可用空间为 19236536320 字节，完成后的观察值为 19233861632 字节。它们是两个真实共享文件系统观察值，不将其差值解释为本操作独占磁盘用量。此准备采用 64 MiB 来源复制余量；它不替代今后原 prefix RAM/磁盘门、完整 native 每请求门及后继真实输出预算。

本次没有执行 native binary、启动 tail client、构造 core、导出 port，也没有运行任何 BVP、J、RMS、metric 或 audit。没有导入未接受的 $\lambda=.256$ 场，仍没有真正 $\lambda=1$ 输入。完整 full-H、全 J、原 native4/chord3/8outer、最终物理 H、同一 mean 和全图完成门都尚待真实主线输入后照原合同支付。本记录不能作为这些门的阳性证据。

## 复现命令

目标必须是新的独占目录；原件和原编译资料必须存在并通过完整哈希核对。下面是本次实际使用的参数，已存在的成功目录不应重跑。

```sh
python topics/visible-flex-held-10pct/scripts/resume_20261128/tail/prepare_secondary_ext4_dn_work.py \
  --repo /workspace/scratch/7c4e33ee17de/math-research-public \
  --source-work /workspace/scratch/7c4e33ee17de/held10-design-work \
  --execution-root /workspace/library-files/held10-execution-7c4e33ee17de-20261129 \
  --root-receipt /workspace/scratch/7c4e33ee17de/held10-root-preparation/secondary-ext4-execution-root-20261129.json \
  --outdir /workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a
```

同行 [小标量回执](2026-11-29-tail-secondary-ext4-DN-source-bootstrap-actual.json) 绑定上述源、参数和真实本地回执，不保存可再生库存或科学数组。
