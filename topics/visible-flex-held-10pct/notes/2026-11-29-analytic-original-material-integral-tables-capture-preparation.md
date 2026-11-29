# 原核心已有累计积分表与中心的零求值捕获入口

**可信度：源码准备和真实 compile/describe 检查；尚无本入口的实际对象捕获。** 新 helper 只读已经构造完成的原 `MaterialFlattenedSupportCore`。它为 R106 的后验比较补充实际有限表/中心的字节来源，不计算新核心、积分、反演、Jacobian 或场，也不对原求解增加接受门。

## 1. 最窄调用位置

独立源为 `scripts/resume_20261128/analytic/capture_actual_material_integral_tables.py`，SHA-256 `fa8b5b199549596bf1278c886e455bdbc6e8e8e3134fa9242a0f7e4a7fc9a949`。

API 是：

```python
capture_actual_material_tables(
    obj._core,
    output_path,
    context_refs=immutable_actual_references,
)
```

调用者只在**原 `initial` 或原完整 initial-domain RHS 已经真实成功返回后**读取 `obj._core`。上下文引用至少应含实际命令及其源/状态绑定；已有原规则和 initial-context 捕获时一并绑定。同一对象和同一初始参数的关系由执行外层报告，helper 不反过来发现或猜测活进程。

新入口可作为 design 一次性初域 RHS observer 的独立外层；不修改已经冻结的旧 memo、旧规则观察器 a6、原 factory、任何科学参数或数学方法。普通 metadata 异常由外层记录后继续原求解。原数值异常必须原样透传，不能由捕获包装吞掉。

## 2. 完整保存的已有状态

相邻 NPZ 完整保存下列实际数组的全部 C 字节：

| 数组 | 本次参数数为 $M$ 时的角色 |
|---|---|
| `coefficients` | 全部 $M$ 个实际独立物理参数 |
| `_gx`, `_gw` | 原对象已产生的全部 12 个节点和权 |
| `_kp` | 全部 $M$ 个目标曲率物理参数列 |
| `_transition_grid` | 全部原过渡 panel 端点 |
| `_omega_grid` | 全部过渡端点上的几何列和 $M$ 个物理列 |
| `_omega_end`, `_beta_all` | 原完整末端值和实际归一化列 |
| `_integration_grid` | 原 `unique` 后的完整外层分片网格，包括全部接头 |
| `_position_grid` | 每个网格端点的完整几何及物理参数复数累计表 |
| `_origin` | 原已存的完整复数中心列，保留实际实、虚位形 |

小 manifest 另保存实际 `period`、`halfperiod`、homotopy、窗口参数、`target_curvature`、`k`、`beta`、`q`、`support_amplitude` 和 `reflection_roundoff` 的 binary64 hex。捕获 `period/halfperiod` 是为了后续显式支付数学 $2\pi/3,\pi/3$ 与有限实现字面值的区别。

每个数组记录 dtype、shape、原 strides、完整 C 字节长度和 SHA-256。`complex128` 保存全部两个分量，不能只取 `.real` 后把遗留虚部假称为零。`_position_grid[-1]` 已包含在完整表中，不另造或重算末端积分。

原源码给 `_omega_end` 为最后一行 view；helper 仅核这两个实际字节串相等。它不通过该身份假定任何数学积分误差已小。原支持对象和 material 对象的全物理系数字节也须一致。

## 3. 来源、存储和生命周期

helper 复用既有 `actual_binary_gauss12_rule.py` 的来源读取和独占原子写规则，准确 SHA-256 为 `db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287`。实际 material/source SHA 分别必须为 `1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20` 和 `a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead`。

只把已经存在的有限 `float64/complex128` 数组作独立 C-order 字节复制，完整复制后再核每个实际源数组与复制值的 C 字节 SHA。不会重建 beta、中心、规则、均值或 query cache，也不修改原数组的 writeability。

NPZ 和 JSON 均须为 repo 外现有目录里的新文件。NPZ 写完后 fsync，再以独占 link 提交并 fsync 目录；随后写小 manifest。若后一 metadata 步失败，已经真实捕获的数据保留为未索引输出，不删除它或冒称存在完整回执。helper 不持有核心或阵列的长期引用。

完整科学 NPZ 留外部执行存储；依根规矩 §15 不进入 Git、Release 或其他发布载体。公开只保存 source/参数/执行编号/输出哈希与结论范围。

## 4. 此次实际检查

工具 `ae404d` 真实返回 exit 0，墙钟 0.579064952 秒，执行了源码 `compile` 和 `--describe`。没有创建核心、没有读取真实对象数组、没有积分或 RHS 试跑，没有用假的 core fixture 代替真实捕获。该检查只证明当前准备源可解析并给出其准确接口/来源，不证明未来捕获已发生。

## 5. 后验消费者的责任

将来真实表可与严格点/积分包围直接比较，避免为 libm 假设经验性最大 ulp，也避免仅靠数值构造器摘要重建中心。完整比较仍须绑定同一物理系数、实际规则、实际网格、窗口、归一化和全部物理列；有限位置和独立 supplied jets 的导数一致性仍须独立支付。

本条不声称实际 `_omega_grid`、`_position_grid` 或中心已经有严格误差界，不把捕获作为 surrounding BVP/metric/full-H 的接受证据。原主求解仍按其完整科学门推进。
