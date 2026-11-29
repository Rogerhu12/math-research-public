# 原始 initial 真返回后的可选 Gauss12 字节观察入口

本条只准备独立元数据观察器，没有调用新的核心、积分、完整初值、Jacobian 或 BVP。当前已启动的 M40 进程没有安装它，也不作热替换。

## 精确接入范围

新源为 `scripts/resume_20261128/analytic/observe_actual_core_rule_at_initial.py`，SHA256 为 `a6d53bb2230962708572e997ad7b6494c03bdb32968262dee07be886e691633e`。API 是

```python
record, restore = observer.install_on_original_base(
    Base,
    fresh_scratch_rule_json,
    context_refs=immutable_actual_command_and_input_refs,
)
```

应在实际 `adaptive.build_classes(chart)` 返回原 `Base` 后、原 `install_core_lift` 包装它之前接入。观察器从真实 MRO 查找原 `WarpedBVP.initial(self, p)`，要求其文件 SHA 为 `eb70e36397ea47638e042e7f2ef465ccef30cd853342adf049c2e3718261ac70`，并读取该函数原来闭包中的物理核心工厂。它只在该实际拥有类上包装 `initial`，不更改工厂或流对象。

每次调用首先且仅调用一次原 `initial`，返回同一对象。只有第一次真实成功返回才尝试记录。原调用的异常、取消和系统退出按原样传播；没有先捕获异常再伪造初值。`Base` 的构造器本身不调用 `initial`，因此本接口不为观察器主动创建默认核心。实际首次调用的角色仍由原入口决定，并被真实参数和调用来源记录；不会把首次调用默认为最终解。

## 读取的真实状态

原调用返回后，观察器读取原 `_core`、完整 `p`、完整 `pscale`、`_core_key`、已有初值和全部入口参数导数的形状及字节摘要，以及实际 `q`、`seed_support_amplitude`、`support_amplitude`、`warp_q`。同一 scratch 上下文还保存完整实际 cfg、port、工厂 settings 的规范 JSON 和 SHA。设计参数的 `p[0]` 与固定 g 参数的 `p[0]` 保持各自原角色；此处不重新用 `exp` 或乘法构造物理系数。

原工厂来源必须是实际 material 源 `1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20`，其闭包的原支持核心类必须来自 `a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead`。然后委托已经冻结的 `actual_binary_gauss12_rule.py`（`db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287`），从现成核心读取全部 `_gx`、`_gw` 和实际物理系数的 binary64 字节。该函数再次核对来源、完整 12 节点/权及物理系数身份。

本入口不调用 `factory`、`flow`、`evaluate`、`summary`、任何积分、`leggauss` 或额外 Jacobian。原 Lift 外层随后继续原运行，建立其完整 `exact_lift_*` 状态；观察器不把尚未返回的 Lift 外层或六 jet 检查记作通过。复制、有限性检查、哈希和 JSON 编码只是被记录的小元数据处理。

## 非阻塞错误与所有权

`context_refs` 必须引用实际、不可变的命令和输入快照，不能拿随后会重写的 live `run.json` 当不可变证据。输出是 repo 外已有 scratch 目录中的新 JSON 文件。上下文和规则记录使用已有独占、完整写入后 fsync 的函数；不会覆盖先前科学记录。相邻 observation JSON 只由这个安装更新。

普通安装、来源、记录或存储错误记入 `record`，随后仍返回原求解结果，不新增求解或验收门。原 initial 抛出时不进行规则捕获。若 observation 文件也写不出，错误只保留在返回的 `record` 中；外层应在自身终态 sidecar 持久化该 record，不能把未写出的元数据称为已经保存。

`restore()` 只恢复仍属于本安装的类方法。如果原调用尚活跃或该方法已经被别的 wrapper 替换，则记录冲突并保留现场，不覆盖其他安装。外层应在原执行结束后的 `finally` 调用它，记录实际恢复结果。记录不持有核心或场对象。一个安装最多尝试一次捕获，不在失败后反复增加 I/O。

## 实际准备边界

新源的最终 `py_compile` 已真实 exit0（tool chunk `44827b`）；最终 `--help` 亦真实 exit0。源合同 CLI 曾真实打印所需原 source SHA，但没有安装 Base、构造核心或读取一个实际规则。没有正向捕获，也没有实际矩缺陷、核扰动或有限积分误差数值。因此本条是供后继独立入口消费的准备，不是 R106 已欠实际有限 GL 支付的替代。

后续实际捕获一旦存在，才可由冻结 `actual_binary_gauss12_rule.py` 消费该输出和原理想核回执，精确计算 0 至 5 次矩缺陷及二进制规则核扰动。完整点值、仿射节点、嵌套相位、`einsum`/`cumsum` 与中心归一化的其余误差仍按 R106 分开支付。
