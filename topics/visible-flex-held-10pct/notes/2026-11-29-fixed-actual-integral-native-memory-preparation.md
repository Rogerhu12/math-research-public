# 固定度量完整 own 求解的显式 integral64 与 native-memory 接线

本条完成后继固定度量入口的来源接线及有限 source-only 检查。尚无新 own 场，没有运行 core、积分、BVP、完整 J、native 尾或审计，也没有将设计中的未接受初猜登记为固定度量锚。完整来源与实际回执哈希见[小记录](2026-11-29-fixed-actual-integral-native-memory-preparation.json)。

## 同一个问题与明确的新来源

模型显式注册已发布的第四 native-memory 来源和[第五 integral64/native-memory 来源](2026-11-28-tail-integral64-memory-dn-v2-preparation.md)，两者的 source kind/schema 各自准确保留。模型全部 22 个函数 AST 与原保存版本相同；第一未知、物理支持系数、冻结 gauge、原 source mean、完整参数列与原问题定义均未改。

完整 Jacobian 资源入口在真实 material factory 返回后、原模型准备前，先安装已发布的 eef 两积分独立 64 行 adapter，再安装原 c56 生命周期 adapter；收尾按 c56、eef 逆序恢复。原完整偏导张量、全部 CSR、同一完整 CSR 的 QR、全部求解函数、残差、边界条件、线搜和接受门正文不变。独立回执核真实行上限、完整原节点和参数列、原外层累计和与中心，没有增添额外求积或模型调用。

step 与独占 owner 新增显式 `--native-memory-manifest`；只有真实 staged provider 才可用其同目录的独立 sidecar。旧 staged-write manifest 与其准备记录不改。仅发现 sidecar 而命令未显式选择它时拒绝运行，不能把旧执行隐式贴成新来源。八项 parent packet 名称和科学门保持原样；兼容旧 parent 的路径明确核原完整来源字节与所声明的可逆存储变化，不取消来源检查。

原环境设置完成后再用真实 memory profile 明确选 typed-COO helper，避免后设旧默认值把它覆盖。实际 source bindings 包含 sidecar、完整 preparation 和全部 memory source files。原 anchor coordinator 从已接受 inner summary 的真实声明推导 sidecar，再通过显式参数传给下一次 own；不靠相邻文件或标签猜测。

## 正常关闭后再验完整回执

新 memory 分支在全部原科学步骤与保存完成、资源钩子已恢复后，先停止并 join monitor；若两秒 join 后仍活就拒绝。随后调用原 tail close，并要求真实 worker `poll()==0`、真实 exit 文件、调用数和最后 `reason=close` 一致，再读取 staged-write 与 memory 两份完整执行回执，最后调用原 acceptance。原 close 自身可能在异常情形 terminate 进程，因此不能只把“调用过 close”当作正常退出。

acceptance 的旧完整正文作为原样前缀保留，只在原 return 前增加新分支的 sidecar/argv/source/parent/close/readback 核验；legacy 不能声明不存在的 memory 回执。原完整 native request、全部 H、fresh J、八轮 outer、真实物理 PPoly 和 metric 接受标准没有减少。

## 已执行检查及范围

首次 source checker（TTY59549）真实 exit 1，是导入 harness 缺少原 `fixed_metric_mode3_core` 所在目录；发生在 field factory、core 或积分调用之前，原钩子已恢复。随后给 checker 增加显式且哈希绑定的 `--support-source`，六个生产源未因这次 harness 修复再改。

修正后 TTY50509 真实 exit 0，耗时 **2.3070992849970935 秒**，self 峰 **68272 KiB**、help 子进程峰 **64256 KiB**。六个生产源内存编译、三个真实 CLI help 返回 0；完整 22 个模型函数、旧 acceptance 前缀、完整 packet gate、全部原 tail/outer/physical/metric 正文，以及九个完整资源函数 AST 均与保存原件一致。实际导入真实原 factory 模块、安装和恢复 eef/c56，但 factory 函数、core 和两个积分调用计数均为零。真实 M40 native preparation 与显式环境字段也已解析验证，不运行 worker 请求。

七个下游完整空间、时间、prefix/tail 证书入口仅同步受影响的 SHA 常量；逐份归一化整个 AST 与保存原件相同，七份内存编译实际通过。该 pin 同步不改变任何证书公式或数值范围。六源检查报告 SHA 为 `5ea55d0be169743f8cbc5d199591f8c68ac1d4420f386c1bdf6d8c4f14b42085`；七 pin 报告 SHA 为 `430c78d54eca181cb843ad295aaaece9486a3089c774b38d7b8b22c5ef43ff7b`。完整报告留在 scratch，公共小记录只保存源码身份、检查计数和标量范围。

后继仍必须从真实通过全部门的 λ=1 DN 场开始，依次支付同 g 的 own1、own2、完整曲面、空间/频率/时间精化及 README 的全部完成标准。本条未支付这些数值或存在性结论。
