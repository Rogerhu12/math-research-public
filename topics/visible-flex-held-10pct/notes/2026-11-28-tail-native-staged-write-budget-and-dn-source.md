# 原完整 native 请求的实际写盘预算与 full-J DN 来源接线

本条完成五个小源码的资源合同、真实新 owned-source 准备，以及 actual-DN 的明确来源选择。**本次没有执行 native 数值请求、全 H、BVP、8 outer 或新闭图；尚无真正 λ=1 输入。** 不能把源码准备、长度算术或成功编译当作数值接受。

event / lifetime 的上条已由 `14a3c02e735400d291c5435a9f83b9876c013c75` 发布。本条在其上前向选择新的 native I/O provider，保留原历史说明和已登记返回。

## 1. 预算必须包括哪些真实字节

原 kernel 和 wire 维持不变。设一次真正完整输入的字节数为 $I$，共同头部字节数为 $C$，完整模式数为 $M$，完整 stage 数为 $S$，实际 worker 数为 $W=\min(W_{\rm declared},S)$，原是否求完整 Jacobian 的布尔值为 $j\in\{0,1\}$。不固定 $S=1152$，实际来源决定 $S$。

由原 `parallel_native_batch.py` 和 `frozen_flow_production.cpp` 的逐项 ABI，

$$
C=140+8\bigl(20+n_q(2M+1)\bigr),
\qquad
R=72+8(2M+2)(1+2Mj),
\qquad
O=88+SR.
$$

$R$ 包含原完整 state、两个均值、要求时的全部变分列，以及全部原诊断字段；没有去掉这些列来缩预算。原 kernel 的 `char error[4096]` 最多写 4095 个错误消息字节，单个失败行至多 $F=12+4095=4107$ 字节。置

$$
\Delta=\max(0,F-R).
$$

一个完整父输出至多 $O+\Delta$。原 round-robin 划分把全部 stage body 各放一个子进程，故全部子输入准确为 $I+(W-1)C$；全部成功子输出为 $O+(W-1)88$，允许任一原错误位置后的总上界再加 $W\Delta$。因此在原成功清理 shard **之前**，完整父输入、所有子输入、所有子输出和父合并输出的总容量上界是

$$
\boxed{2I+(W-1)C+2O+(W-1)88+(W+1)\Delta.}
$$

成功返回时去掉最后项即为准确总长度。该式是完整原字节清单的容量，不是只计父文件，也不是把未来未知请求数乘一个估计量冒成全历史保证。

原 prepare 设置 `retain_shards=False`；新 source 保留这一原规则。所有原日志字节完整传输后，成功时仍执行原 shard 清理。没有声称已清理的子文件永久留存或被最终读取器重新哈希。

## 2. 每次实际写入的执行合同

新增 schema 为 `original-native-request-staged-exact-write-budget-v1`。五源在 `scripts/resume_20261128/tail/`：

- `native_request_write_budget.py`：完整容量整数式、Python 逐写调度，以及真实 manifest / request / 完整 event inventory 的只读验证。
- `native_request_write_budget.mjs`：Node 父请求的实际 `statfs` 门与完整 Buffer / JSON / event 写入。
- `parallel_native_write_budget.py`：对原 parallel `main` 只替换明确 I/O 调用点；逆变换恢复原完整函数，原 `split_wire`、`output_records` 仍为同一函数对象。
- `prepare_native_request_write_budget.py`：先执行原 installer，再只修改新的 owned adapter；原 kernel、factory、numerical core、partition / merge 和原参数完全保留。新的 manifest 明示新 installer 和新 wrapper，保留原中间 manifest 身份。
- `check_native_request_write_budget.py`：纯整数容量和源码身份检查，不产生 scientific wire 或样例接受场。

Node 在完整输入写入前按实际全部二进制容量、文件尾块开销、至多两个 256 KiB 的 bounded observation 写入和明确 16 MiB spare 检查真实可用空间。每份实际 template、metadata gzip、完整 stdout / stderr buffer、record JSON 和原 event append 均先测实际 Buffer 长度。

Python 对所有原 child input/output 和父 output 建立完整有限清单。每次 write/open/spawn 或真实 64 KiB 日志块落盘前重新测 `statvfs`。已经存在的历史文件已计入真实 free，不再次假设一个固定余量能覆盖全部未来历史。对正在写的二进制文件，只以实际 `st_blocks` 且不超过已写完整块前缀的空间给 disk credit；不拿逻辑数组字节给 RAM 或已分配空间信用。

原 kernel 的内部输出循环没有修改；开始 child 前保留其完整输出上界。stdout / stderr 使用有限内存的完整分块传输，无截断。等待只覆盖一个有限 latest observation，不无限追加资源等待日志；条件等待释放锁，真实 child 返回可及时退去未来写入责任。原 native 算术、轮询/合并的 stage 顺序和原科学门不变。共享盘的其它使用者仍可在任何一次观察后改变 free，本条没有保证未来共享资源稳定。

## 3. 来源与真实回执的闭合

新的 manifest 必须明确选择该 staged-write schema、Node helper、Python helper、原 kernel、原 parallel source、新 provider 和完整 plan。读取器检查新 owned-source 全库存；只准增加 Node helper 和上述明确 adapter I/O 修改。由逆变换和去掉 plan 的 storage policy 准确恢复原已记录 adapter / plan SHA，其余原 mathematical owned files 逐项核同。

真实 request 校验读取原整数 layout，跳过全部浮点状态和系数块，核全 stage 字节边界和实际文件 SHA；它不重新算 stage、root、RHS 或 Jacobian。每条实际原 native record 绑定开始前的 Node admission、完整 binary capacity、真正 parallel terminal、逐写完成清单和无截断日志回执。另逐项核实际父命令、所有已记录 child 命令、原 round-robin stage 数、完整子输入长度、实际子返回及完整父合并输出的身份；已按原规则清理的 child 文件只核其原终态 metadata，不冒称重新读取了不存在的字节。完整 evaluator 的 start / terminal 事件与 record 库存一一对应。成功、原 domain failure、engineering failure 分开保存；后两者没有被改成数学障碍或数值接受。

读入这些资源回执不代替原全 H、全部未知、fresh-J、height-Jacobian、audit、残差和 outer 接受门；实际维数始终来自真正新场，不固定旧 M24 数字。新的全部请求回执门尚未有真实请求的正向终态，本条如实保留该待付范围。

## 4. 已实际执行的检查

纯长度检查已经真实返回 0：360 组完整长度清单、21,900 个原有序失败位置/消息长度组合、360 组真实 Node BigInt 与 Python 整数对照、5 个非法 ABI 长度参数拒绝。实际报告墙钟约 0.16348 秒。这里没有把任何长度组合序列化成 native 输入，也没有执行 C++ kernel。报告仅含摘要与源码身份；case、系数、证书数组没有进入 Git。

其后只读 receipt verifier 的增加没有改变 `output_capacity`、`binary_capacity` 或 `RequestWriteBudget` 的 AST；原已检查 helper `226a80c6…` 留有准确字节备份，旧长度检查未重跑。

2026-11-28 21:42:09 UTC，新 installer 在 scratch 的 fresh 目录实际返回 0，使用真正恢复的 chord source 和已编译原 executable，声明 M24 / spacing3 / N512 / steps16 / native4。它完成原来源准备、3 个 Node syntax 检查和 Python compile；随后新的 prepared-manifest 正向校验通过，并实际拒绝没有新 schema 的原 `native-tail24/native-manifest.json`。合计观察墙钟约 0.71461 秒，子进程最大 RSS 38,588 KiB。**这些参数仅为源码准备；没有用它们计算旧低 λ 尾。**

最终集成再实核 8 个 Python 源 compile、两个已变 CLI `--help` 返回 0，以及 reader import / 当前 coordinator SHA；观察墙钟约 0.83206 秒。真实 SHA、命令、原报告和准确状态均见同名小 JSON；没有复制其任何科学数组。

补齐上述父/子命令消费门时，首次源码 compile 因列表少一个右括号真实返回 1，发生在任何 installer child 启动之前；该工程记录保留。修正后，21:53:28 UTC 当前八源 compile 全过，fresh 新 source prepare 和严格 manifest 正向/旧真实 manifest 负向均再次真实返回 0，墙钟约 0.72595 秒、子进程最大 RSS 38,460 KiB。原容量公式和完整 write class AST 仍与已付长度检查相同，360 / 21,900 检查与任何 native 数学均未重跑。这次也没有完整 native 请求回执的正向执行。

## 5. actual-DN 的实际选择

`continue_original_actual_dn_full_jacobian_qr.py` 现在直接选择新 staged-write installer，source group 显式绑定五源。前缀保持 b231 event → lifetime → 14c full-partial/direct-CSR/postconstructor-QR，native 保持原 native4 / chord3 / 至多 8 outer。原完整 finite gate 先按真实返回登记；另保存严格 native source/request resource receipt。读取器 `full_jacobian_qr_actual_coupled_prefix.py` 重核该来源与完整实际请求库存，CHORD_SHA 已同步当前真实协调器。

原外层 schema/kind 保持，且新增 `native_execution_resource_profile` 和 `original_native_staged_exact_writes_selected` 必须成立；旧执行不能贴成新 provider。frontier 仍从真正 design terminal 的 `result.run` 取完整 λ=1、M≤64 输入，保持原完整 mean 和 final physical-H 绑定。没有借旧 raw-H、旧 M24 或原 static 源准备结果冒充该输入。

原 512 MiB prefix reserve 继续只说明 prefix 的资源范围；新 native 门按各次真实完整请求与实际 text bytes 另付容量。本条既不声称当前高 M 求解已完成，也不声称一般未来 8 outer 的未知次数能被某个固定磁盘数字保证。
