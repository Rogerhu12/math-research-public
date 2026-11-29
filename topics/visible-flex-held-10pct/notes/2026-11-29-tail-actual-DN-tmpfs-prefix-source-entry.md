# 第六实际 DN 来源：前缀 tmpfs 三阶段门与普通盘原生尾部

日期：2026-11-29。状态：**来源与接口准备；尚无真正 λ=1 输入，未执行新的 DN、BVP、Jacobian、QR、native 或 audit**。

## 此次填补的具体缺口

已发布的第五来源以 `prefix_actual_dn_integral_qr_driver_v2.py`（`87fcbc52…`）真正执行完整原前缀，含 integral rows 64、c56 两个末读后释放、全部 partial/direct CSR、同一个完整 CSR 的原 QR 与全部 postconstructor 因子。它的原前缀输出仍随普通工作目录走，不能仅因为设计计算曾使用 `/tmp` 就声称实际八轮 DN 的前缀也具有那套完整驻留预算。

本条新增独立第六来源。它在一个新的 `/tmp/<owned-root>/actual` 保存完整前缀及三个原存储根，而原生尾部的 source、runtime、全部 native binary 输入/输出、trace 与 typed-COO 证据仍位于原普通文件系统的 DN 工作目录。第五来源文件、执行报告、科学参数与已发布的 source kind 均未改。

新 coordinator schema 为：

`original-lambda-one-native4-chord3-outer8-integral64-prefix-tmpfs-qr-native-memory-v1`

新 reader source kind 为：

`actual_lambda_one_integral64_tmpfs_prefix_qr_native_memory_final_physical_height`

读取接口仍为 `accepted_coupled(source_run, coupling_summary)` 与 `load_coupled_prefix(...)`。它们先核新增的两目录来源合同，然后执行完整第五 reader 的真正 physical-H、完整 state、full height-J、audit、原 finite metric/BC、完整 mean 与 native 来源门。没有用 raw-H 替 physical-H，也没有重贴旧场来源。

## 原科学主体与实际执行链

`continue_original_actual_dn_tmpfs_prefix_qr.py` 对字节绑定的第五 coordinator 只作 8 条明确可逆的路径、来源与执行回执替换。逆变换恢复完整第五原文。λ=1 的原接受门、M≤64、native4、chord3、全部物理参数、全 H、原八轮 outer、原容差和终态验收主体保持原文。

`tmpfs_prefix_qr_actual_coupled_prefix.py` 仅对第五 reader 作 6 条明确可逆身份替换，另加两个实际存储根的校验。旧第五 reader 本来只有 Python API；新 reader 自己提供 `--help` 和 `--describe`，不假定旧文件有 CLI `main`。

`prefix_actual_dn_tmpfs_qr_driver.py` 真正在同一进程委托 `87fcbc52…`，分别保存自己的实际外层 argv、原第五委托 argv、第五原执行回执及新资源回执。它没有把第五入口冒称另一个 OS child。第五来源仍独立检查原 `8011`、b231 event、898f lifetime、c56、eef、全部 partial/CSR/factor 及真实 bounded phase 证据。

这里复用已冻结的 `prefix_tmpfs_post_qr_phase_driver.py`（`f3ebb493…`）及 `tmpfs_post_qr_phase_budget.py`（`7dc36a14…`）。三阶段仍是：完整 pre-J/QR、真正 QR 返回且 CSR discard 后的 mapping、所有原拷贝与字段替换返回后的 ready。下一 pre-J 在原 trim 前恢复完整阶段。所有原预算返回对象和原资源门仍保留；新条件不把已分配文件、logical bytes、DONTNEED 或观察到的 Node RSS 折成可用 RAM。

依赖清单固定为 61 个真正绑定源，来自冻结原依赖闭包与明确新增源。它不采用解释器当时已导入模块的集合。因此 reader 导入额外 provider，不会反向改变生产者的实际来源清单。

## DN 独有的资源责任

原 portable 在每次完整前缀 inner solve 中使用 `AffineTailForInnerBVP`；真正原生请求在其前后同步返回。新增 observer 在真实 portable 加载真实 coupler/client 时安装，只记录标量、进程身份与弱引用，保留原 client 方法的全部返回。它不创建 client、不截留响应科学数组、不增加 solve 或 audit。

每个前缀资源边界检查原 client 没有正在执行的实际调用；对仍存活的真正 Node 核 PID/starttime，并要求该 Node 当前没有仍存活的 native/helper child。原 Node 可以继续保持待命。其实际 RSS 只作观察，原共享 `MemAvailable` 仍由原 budget 读取；这里不给 Node RSS 信用。

这套额外前缀门**没有证明 native/typed-COO/SuperLU 活动阶段的峰值 RAM**。完整原生输入/输出逐请求写入门、全部原生请求回执和原科学验收仍由已冻结的独立 native provider 支付。普通盘的原生 trial 历史也没有被前缀的 spare 冒充为总容量保证。

前缀仍保原 actual-DN 的 **512 MiB 最低剩余写入预算**，没有搬用设计任务的 128 MiB。额外为原 gzip packet 付账：原 source 的 warm 请求、一次 initial、至多八次 candidate、至多八次 actual-BC、一次最终 audit terminal 与一次 seam 共至多 `warm + 19`；代码再多付一个 packet 槽。每包保原 `<5,000,000 B` 门并向上到页，加 2 MiB 退出元数据 allowance。原四个 warm 因子时该附加容量为 **122,126,336 B**，在每个前缀相位同时计入完整 tmpfs RAM 与剩余盘需求，已写 packet 不获逻辑抵扣。

2 MiB 是额外工程 allowance，连同原有日志 reserve 保留；不是对任意 stderr 的数学上界，也不是 native 活动 RAM 保证。共享外部占用仍可能变化。这条准备没有声称当前共享资源允许运行。

## 实际检查与首个异常

首轮真实 source-only checker 在 reader 的 `--help` 遇到 `KeyError: 'main'`，tool session `79699`、真实 exit `1`。原因是新 draft 误委托不存在的第五 reader CLI。之前的源码、固定依赖及真实元数据钩子检查已走过，前四个 CLI 返回；第五个 reader help 失败。没有构造 client/core/矩阵或运行模型。小失败观察保存在 scratch，SHA `5f1ed9e6bdf050ae118d7ab583fb82674fbdaa7d2c404ba03f25947e778dcb0b`。

只修尚未冻结的新 reader CLI 后，完整来源检查实际返回 `0`：

- 5 个新源码内存编译；3 个入口各 `--help`、`--describe`，共 6 项返回 `0`。
- producer/reader/真实 shared Python 源导入前后，61 项依赖清单相同。
- 8 项原受保护 code identity 全部保持；真实资源钩子安装后恢复。
- 实际 portable → coupler → client 类的 3 个方法绑定被观察并恢复；未实例化 client、未调用其方法。
- actual checker body **15.558291624998674 s**，该父进程峰 RSS **65,940 KiB**。CLI 子进程另有自身内存，此数字没有冒充所有同时存活进程的总峰。

完整小检查报告：

`held10-tail-preparation/actual-DN-tmpfs-prefix-source-check-20261129.json`

SHA `c369e454452433b22aed89b73e221ab546bc6591cd6e725d5e4833f670d29401`，29,471 B。无生产 tmpfs owner、无资源正向放行、无实际 phase 转换、无科学原件改变。报告留 scratch；仓库只保存源与本条小摘要。

## 真 λ=1 返回后的直接入口

普通 work 中的真正已接受 source-run、与真实 port 完整 SHA 对应的 baseline、原 bootstrap/chord/native 输入须先齐备。若设计 source 在 `/tmp`，可先用已发表的字面输入复制桥把原 run/raw/physical 与 baseline 精确复制到普通 owned work；其原绝对依赖仍须存在，原终态 summary 只作证据，不重写来冒充另一运行。

随后由唯一 numeric owner 直接执行新 coordinator，并显式传 `--prefix-tmpfs-root /tmp/<new-owned-root>`。其余 `--repo --work --source-run --tail-config --outdir --streamed-rhs-block 8 --tail-warmup ...` 保原意义。实际 prefix output 是该 root 的 `actual`；coupling summary、native binary 和 trace 在普通 `--outdir`。没有修改第五 frontier launcher，也没有新建一个重复 controller。

本条仅交付可审的独立来源入口。own-fixed provider registry 尚未在本条中修改；若最终选这第六真实返回作首锚，须由 registry 明确登记上述新 schema/kind/reader。后继完整几何、metric、同 g 精化与时间证书仍须消费真正返回，不能借本条源码准备宣称已付。
