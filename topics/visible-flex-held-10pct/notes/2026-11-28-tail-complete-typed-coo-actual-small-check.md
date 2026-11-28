# 完整 shooting typed-COO 独立入口与一次实际小问题对照

新增 `scripts/resume_20261128/tail/sparse_shooting_linear_typed_coo.py`，保留原 `sparse_shooting_linear.py`（SHA `a52567b2bfaded2fa9271a08f3cd969dc0291261f22cf2847c83234d93462fa5`）不变。新入口逐字读取并核原源，只替换 COO 容器及两个最后使用引用，附独立执行来源；反向应用已声明变换能恢复原完整字节。

全部节点、完整段 J、原 scale、两个边界族和全部右端保留。原 `mode` 分支、SuperLU 参数、两次 refinement、长双精度残差和两个 backward-error 诊断的整个源码块逐字相同。插入次序仍是各段 identity、全部 next-node J 条目，然后全部端点条目。COO 转 CSC 与删零仍执行原函数。索引在 `max(n,完整条目数) <= int32.max` 时取 int32，否则取 int64；M40/1152 段的 7,465,080 条不会溢出，也没有把此尺寸硬编码为未来上限。

`Js` 转成完整数值数组后释放旧 `x['Js']` 列表引用；完整 CSC 返回后释放已消费的 COO data/row/col 引用。新线性资源 schema 是 `original-all-node-shooting-typed-coo-storage-v1`。本条不改变数学场、固定度量或接受阈值。

## 一次必要实际对照

真实 session **5855，exit 0**，墙钟 **1.7735374809999485 s**。独立 checker 使用一个明确构造的完整小线性问题：M=4、7 段、64 个未知、原 COO 共 516 条，删零后 nnz=493。包含显式正零与负零，实际覆盖原删零路径；这不是原物理场或已有完整 native J。

原／新 CSC 的 `data`、`indices`、`indptr` 类型、形状和完整字节全同。原 JSON J 及三个 COO 列表确实仍在旧命名空间中，新命名空间中的对应死引用确实已经释放。随后在同一完整矩阵上分别执行原 correction 和全 M 列 tangent 协议，两个实现除实际计时与新版来源记录外，所有原返回字段逐字一致：

| 原完整协议 | 右端列数 | normwise backward error | componentwise 诊断 | residual linf |
| --- | ---: | ---: | ---: | ---: |
| correction | 1 | 9.023100797218132e-18 | 7.068190362969733e-17 | 3.1956859034010243e-17 |
| tangent | 4 | 3.0105543642790955e-17 | 1.0 | 5.898059818321144e-15 |

原消费方采用的门是 `normwise_backward_error < 1e-11`，两者均通过。componentwise 的 1.0 是原版和新版相同的实际诊断，没有删去或改成另一数字，也未增加、降低或替换原门。

完整 scratch 回执 SHA：`a940c5e479dbe526ae6918e9109f8a2fb91bdb79a3aa2d26e34a5f813151ac30`。输入与完整结果数组仅留 scratch，不进入 Git。当前没有把现成真实 full-J 用作本次对照；未来第一次真正 native 仍必须支付原 full-J、height-J、完整 H、域、shooting residual 和 audit。这里没有运行新的 BVP、native 或场审计，也没有生产接受结论。
