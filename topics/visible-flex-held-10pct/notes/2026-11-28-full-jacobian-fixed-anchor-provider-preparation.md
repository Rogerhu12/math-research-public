# 完整 Jacobian 来源进入同一固定度量求解器的显式分支

日期：2026-11-28。**这是来源接线与实际加载准备，没有新的 λ=1、own-fixed 接受解或收敛证书。** 原 design 续算不依赖本文件，也不为此更换正在使用的科学输入。

## 接受哪一种真实来源

`analytic/qr_fixed_support_actual_model.py` 的 `ANCHOR_VARIANTS` 新增唯一第三项：

| 字段 | 精确值 |
| --- | --- |
| source kind | `actual_lambda_one_full_jacobian_qr_chord_final_physical_height` |
| 原 inner schema | `original-lambda-one-native4-chord3-outer8-prefix-full-jacobian-qr-v1` |
| 独立原来源 reader | `full_jacobian_qr_actual_coupled_prefix.py` |

原 QR、mapped-QR 两项保留。新项由原 `anchor_kind_from_summary` 根据真实 summary 的 schema 明确选择，再由原 `original_gate` 加载原仓库对应 reader。这个 reader 继续使用自己的真实完整接受门，核完整 prefix Jacobian、原 QR/资源回执、全部 raw/physical/H/packet/mean/native 身份及原数值容差；它的 coordinator pin 仍是 `5b991b520a0aa59761cf3d87b5a7729e9fa58ca2d7c2c351a9076f9d96fc373b`。

没有修改原 summary、run 或 source kind，也没有让新完整 Jacobian 来源经过旧 QR/mapped 标签。登记新来源不代表该来源已经有正向数值返回：当时真实主线仍未到 λ=1，且新 DN 准备路径还须接主线发现的 metadata 回调修复和完整 native 写入预算。

## 固定问题的定义保持

模型全部 22 个原函数／类的 AST 逐项与改前完全相同。变化仅为一个新 source-kind 常量和来源表中的一项。原最终实际 δ、完整 profile、字面径向及角向 chart、gauge、warp reference、原有限 mean 定义、原全部状态和参数角色均由原函数冻结。

第一次真实 own-fixed 返回仍须把原 design 参数零转换成原 `log(q_actual/q_seed)` 固定问题角色；不是把 design 的接受记录当成 own-fixed 记录。后续仍须实际执行原完整 nonlinear-DN 求解及验收，没有仅改 model kind 的途径。

本次没有扩大 C² pair 的“原 anchor 作左端”分支。对于 mapped/full-J anchor，完整比较仍采用同一个真正固定问题的 **own-fixed 1 → own-fixed 2**；不把新 anchor 放进仅处理旧 QR 的左端定义。空间有限差仍不是 Cauchy 证明。

## 完整来源 pin 的传递更新

两个原完整 tail 消费者显式 pin 模型源码；它们的 source SHA 改变又传递到 prefix C²、R98 与 R99 消费链。下表列本次准确身份，配套 JSON 另保改前身份；原历史准备 notes 没有回写。

| 文件（相对 `scripts/resume_20261128`） | 本次 SHA256 |
| --- | --- |
| `analytic/qr_fixed_support_actual_model.py` | `09e3beec5ab82426103a1d6873c60dd02db8d294b69edcf36628031c41519d1c` |
| `tail/qr_fixed_complete_tail_geometry_chunks.py` | `17df56284fa4d59dea897189ddeeb5a1bfcd0860ccba36027b55fade8812c7ea` |
| `tail/qr_fixed_complete_tail_c2.py` | `f989fc8f69c6ead590e1185582c0b1219ac8a100c54f804c00e6a0a97a501b43` |
| `analytic/qr_fixed_complete_prefix_c2.py` | `ccecab4065ad6abe90d764acd02786ecd37dd3e9560b221467c9f9742b5f5ed2` |
| `tail/qr_fixed_prefix_time_bounds.py` | `3031630fc5b8f3617157d40dc90aff738fd79d1b40b79e556502841e5e89a176` |
| `tail/qr_fixed_complete_time_bounds.py` | `85f34df9807b7f74d58fa53fc9fc1fe0545d1b076e8c210ddfbd467abd3553f5` |
| `tail/qr_fixed_complete_spatial_hessian.py` | `919eea7e9b18018cef330c78c2c52adf1738cc4a191d1e62dd54926dfa373147` |
| `analytic/qr_fixed_actual_linear_time_certificate.py` | `71646a8fa17a1d6a5ac2d20b1745b44a7d493b11dd1299c8a4b9c862e6cd556e` |

除第一行的显式注册外，其余七文件只有完整依赖 SHA 字符串更新。没有改变比较公式、全组件覆盖、Fraction 运算、误差常数、域门、schema、原数学接受条件或输出含义。配套 JSON 保存全部八个改前 SHA、改后 SHA 与字节数；原字节另有 scratch 备份，Git 也保留完整修改历史。

这是当前源码来源图的明确更新，不把新字节说成早前准备回执已经执行过的版本。此前已付 R97/R98/R99 代数、旧场完整证书和数值积分没有重跑。

## 真正执行的准备核验

工具块 `0c281f` 于 2026-11-28 21:16:24 UTC 真正返回 0。八份当前文件均实际 `compile` 成功；原三个 schema 的选择结果分别保持各自 source kind。新 full-J gate 在原仓库路径实际加载，真实 `SOURCE_KIND`、`SCHEMA`、coordinator 文件 SHA 与两个 reader API 一致。合计 0.563901635 秒，进程最大 RSS 66,220 KiB。

没有提供真实或伪造接受包，没有构造数值场、有限 prefix mean、BVP、native 请求、Cartesian 模型或完整证书。这个检查仅消除了“真实新来源返回后无显式 provider”以及“来源 pin 断链”的具体接线问题；不能由此推出 λ=1、固定 g 精化或 README 完成标准已经满足。
