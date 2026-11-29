# 真 DN / own 父结果到同模固定 g 执行的具体命令桥

2026-11-29；Astra-held10-7c4e33ee-20261128，tail_closure。

**状态：新的独立命令准备入口已写，真实源码 compile、两项 help 和 describe 均返回0。尚无真 λ1/DN/own 输入，未执行 prepare、未生成假数值命令，也未启动任何数值子进程或候补。**

## 1. 这次落实的具体接口

[原普通盘路径核查](2026-11-29-tail-fifth-DN-and-own-fixed-secondary-ext4-path-review.md)已经定位：第五 DN 可在本会话普通 ext4 工作根运行，但原首个 own 便捷启动器要求祖先 port 位于同一个 work。字面复制的 DN run 保留原绝对输入，故这个 port 仍可能指向 design 工作目录。

原真正数值 step 允许相同完整 port 字节位于新路径；它逐项核 baseline config SHA、全部物理参数/cut、模式和固定定义。因此此前给出的正确操作是完整字节复制 port 后直接调用原 owned step。这次把该已知操作写成可执行的准备入口，未重新登记“原路径门存在”为新发现，也未复制或修改求解器/接受 reader。

新源：

scripts/resume_20261128/tail/prepare_same_mode_fixed_actual_command.py

SHA-256：

e5dc45e8f7fe687f89f072165e61983afc97f0022744d2fd99b6512d4e07e796

支持两种真实父来源：

1. 真正 λ1 的完整 DN 内层结果，经原 accepted_coupled / model.accepted_input 门，准备 own1；
2. 真正已接受的 own fixed 返回，经原递归 accepted_actual_input 门，准备同模 own2 或更后的同模径向精化。

它不会把 current design 的 λ=.256/M40 未接受场或线性 DN 场变成上述任一输入。

## 2. 在任何复制或命令生成前的原完整门

准备函数先读取原真实父源。首锚必须同时给 origin-repo 和真正内层 coupling-summary；own 父源必须使用已经绑定的完整祖先链，禁止另传一个 summary 来替换它。

以下来源仍由原模型/接受 gate 真实检查：

- 全部 raw 节点、参数尺度、保存 cubic PPoly、physical quintic 和其 SHA；
- 真 λ1、完整 final physical-H 与 raw-H 的分别绑定；
- 原全高度 Jacobian、全部 native shooting 状态、原 residual/audit 门；
- 真正原 native worker / staged-write / typed-COO / 响应后 last 资源来源；
- 原固定问题的完整 profile、literal radial chart、核心、gauge、warp、有限 mean 和全部物理尾参数；
- 完整前驱来源和当前 source pin，不修改已接受记录。

新 builder 自身再读取同 M 的真实 baseline/runtime/port。原 runtime 剥掉且只剥掉 model.RUNTIME_CONFIG_KEYS 的三个字段后必须准确等于 baseline；port 的 config SHA 和所有模式必须相同。真正 native manifest 和独立 memory sidecar 必须属于该父结果的同一 work、同一 M/quad/steps/spacing scope，源转换由既有 verify_parent_packet_sources 检查。该准备动作不实例化数学核心，不创建客户端，也不调用 native。

工作目录必须是用户当前授权的独占普通 ext4 根的直接子目录；原 owner JSON 由显式 SHA、目录、设备和实际 statfs 类型共同绑定。这是执行位置合同，不改变数学验收门。

## 3. 字面输入复制和运行时字段

若真实 port 或 baseline 已在同 work，直接复用。若在 work 外，逐块复制完整原字节到新的准备目录，执行原/后源 SHA、目的 SHA、完整长度及非 symlink 核验，保存原→副本的记录。原文件、原父记录和原祖先 reference 一律不改。

只有这些运行时字段新写：

- initialCheckpoint 指向真正父场的最终 physical-H packet；
- traceFile 指向本次新的日志路径；
- chordMaxCorrections 保持3。

剥掉这三项后仍与真实原 baseline 完全相等。原源 mean、背景、RK 参数、quad 和 M 都不变。32 MiB 加待复制字节只是小文件复制余量；该数没有被称作整轮 native、prefix 或完整执行的 RAM/磁盘保证。真正运行时仍逐相位执行原 complete-J prefix 预算，并逐请求执行原 native 写盘门。

所有科学文件和来源在命令准备结束前再次核 SHA。完整原件仍独立存在；复制不是新的 port 生成或科学求解。

## 4. 原 owner 命令和未改变的数值流程

输出的 command.json 内含真实完整 argv，直接调用原：

scripts/resume_20261128/analytic/run_qr_fixed_support_actual_once.py

再由该 owner 调用原 qr_fixed_support_actual_step.py，并显式选择 complete-jacobian 与真正 native-memory sidecar。

builder 本身不包含 Popen、exec、等待循环或候补。它不创建数值 child 输出目录。只有实际准备成功后，调用者才可把 command.json 的原 argv 交给这个既有 owner；owner 的 terminal 与子 run 决定真实返回和接受，准备回执不能代替它们。

目标保持父场全部 M；角求积不得小于原值和32M。容差必须严格小于父场真实 tol，BC 与 physical BC 门只能保持或收紧。radial-refine 显式传入原模型，完整旧节点、physical PPoly 和精确 core lift 都仍由原 prepare 处理；builder 不拟合新的 nodal cubic，也不声称尚未生成的精化网格已经通过。

首锚把原参数0的设计角色转成固定问题的 log(q_actual/q_seed)，依然完全由原 model.prepare / validate_refinement_definition 执行。后继 own2 使用其原固定问题，不重新选择 δ、核心、柱、帽或 mean。

本入口只解决 same-M 的真实命令交接。它不把 same-M 径向精化叫作频率精化；频率升 M 仍需真正新 M 的完整 port/native scope、全状态嵌入和原所有数值门。当前 M≤64 原 ABI 也未改。

## 5. 源准备命令

仅查看实际已绑定执行源：

~~~bash
python -B scripts/resume_20261128/tail/prepare_same_mode_fixed_actual_command.py describe
~~~

真 DN 返回后，prepare 必须提供该实际 run、实际 inner summary、原 repository、同 work、真实 owner SHA 和明确更紧 tol。真 own2 则以自己的实际 parent run 为输入，不再给 origin-repo 或 coupling-summary。具体 argv 只能在这些真实文件通过原 gate 后生成；本记录没有填入不存在的 λ1 路径或参数值。

## 6. 已实际返回的范围

tool chunk07e9f2 实际返回0：

- 新源1份内存 compile；
- 顶层 help、prepare help、describe 三子调用均0；
- describe 仅核冻结来源，不运行 accepted_input 或 prepare；
- 墙钟0.4108802150003612秒，已join子进程核记峰12416KiB。

这不是完整父输入阳性、不是构造器/模型/尾/J 测试，也不把 source-only 返回声称为 ready 数值场。所有原 own/source 文件未编辑，已付模型、代数、旧场或资源 fixture 均未重跑。

完整实际小回执目录：

/workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a/same-mode-own-command-source-check-20261129-a

其中 execution.json 的 SHA-256 为：

416522924c9ca6414829028bf3518e69fbd80d64365023837b6294291c433bf5

command-1.json、command-2.json、command-3.json 保存各次实际命令、返回码和输出。新源码/证明/小摘要可入 Git；回执中来源文件仍由原完整目录保存，不删除任何科学原件。

后继真正执行时仍须满足完整 field metric、公共 C² 接缝、全时间几何、空间/频率/时间精化等门；本文只把原已证明合法的 same-M 路径转换成真实可调用的命令准备。

