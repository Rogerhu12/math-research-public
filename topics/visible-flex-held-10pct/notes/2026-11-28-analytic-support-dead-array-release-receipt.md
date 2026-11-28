# 原 material support provider 的两处已死局部数组：实际有限核验回执

本条记录已经真实返回的窄核验。它不登记新的 BVP 接受场，不解释先前的负信号终止，也不把删除局部引用的逻辑字节数当成生产进程 RSS 的实测下降。

## 原算术与唯一变动

原模块为 `scripts/resume_transfer/material_flattened_support_core.py`，SHA256 为 `1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20`。独立适配器只在 `_support_fields` 的两个最后使用点后插入：

```python
co, si = np.cos(angle), np.sin(angle)
del angle
# 中间原语句全部保留。
phi_p = -(weight / m)[:, None] * si / rho[None, :]
del si
```

删除两条插入后必须逐字得到原函数；AST 还检查两个名字在各自删除点后没有原读操作。实际原模块哈希不符时拒绝安装。正弦、余弦、反演、积分、全部物理 support 参数列、返回字段和缓存行为都保留原算术顺序。没有更换径向或角度批分组。

Python 删除局部名字不会销毁仍由其他对象合法持有的值。这里所付的是最后使用后的引用生命周期。对于两个形状为 $M\times N$ 的 binary64 数组，相应后段少重叠的逻辑存储为 $2MN\cdot8$ 字节；该式不保证分配器把页返还内核，也不等于 RSS、cgroup 使用量或实际终止原因。

## 真输入与真返回

核验使用原未接受的 $\lambda=.256/M32$ 全节点状态：

- 完整 nodal SHA256：`97ec9d07c25d18cd7da7dbade7d5f0902fc1c48b3bbad2ee5b22abe432ed4279`。
- 保留其全部 32 个物理 support 参数；从实际 material core 积分网格取 13 个真实 Gauss–Legendre 角度输入。
- 比较原 support 字段及原几何、完整 material evaluate 字段、全部参数列的三组 parameter jets、积分/过渡/位置网格、中心与缓存，以及原标量核心/曲率字段。比较后恢复原 provider。

真实工具回执 `a858fb` 返回 exit 0：完整比较 43 项，全部逐字节/原类型及值相等；耗时 0.8393382630001724 秒，峰值 34216 KiB。没有组装完整 Jacobian，也没有执行 BVP。

原实际 `comparison.json` 的 SHA256 为 `e1de2e9125800b00b1cbb42e99213b384a3ef4c25cb2b36ff74581c6d53fde58`。完整原命令、输入路径、已观察的标准输出和各来源 SHA 保存在相邻 JSON 回执中。该 JSON 是对实际回执的新小记录，**不是**凭摘要重建原 comparison 文件，因而不冒用该原文件哈希。

## 接口与来源

适配器：`scripts/resume_20261128/analytic/material_support_dead_array_release.py`，SHA256 为 `c56e365b163e2e8fe8c0f2ae9aacbee1b9f187cd17796fab1fd42f110458cd3f`。

接口为 `record, restore = install(material_module)`。应在实际 material factory 模块已加载、但新 core 对象尚未构造时安装；模块可由 `sys.modules[factory_module.MaterialFlattenedSupportCore.__module__]` 取得。重复安装、原模块变化或恢复时 provider 已被其他对象更换均拒绝。此接口不改变科学验收门。

实际执行的 checker 为 `scripts/resume_20261128/analytic/check_material_support_dead_array_release.py`，SHA256 为 `9cf195ee63a696bc3500f33bf67767e8a0121b76108b2df163251f533f45b6b9`。写本回执时执行环境无法读取；该 checker 的完整原文本暂不能从本上下文逐字恢复，故没有伪造一个同哈希源。适配器的 5050 字节完整文本已从上下文准确恢复，并实算 SHA256 与真核时完全相同。

可信度范围：源语句恢复和最后使用检查给出本次生命周期改动的代数/程序语义依据；43 项实际有限比较核对该输入下的完整输出身份。它们均不构成原非线性 BVP 收敛证明，也没有支付新场的 metric、全尾或 held 完成条件。
