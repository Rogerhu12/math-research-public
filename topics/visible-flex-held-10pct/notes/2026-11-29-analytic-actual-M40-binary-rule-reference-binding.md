# 真实 M40 核心的 Gauss12 位形与已付 reference 完整绑定

## 实际结果

原普通盘 M40 恢复进程 TTY72886 自然执行原 `Base.initial`，在该方法真实返回后，于 2026-11-29 02:04:15.856574 UTC 由已经冻结的只读观察器捕获实际 `MaterialFlattenedSupportCore` 对象。捕获包含全部十二个原 `gx/gw`、四十个实际物理系数、原类／源、真实命令和初始状态上下文。记录明确 `quadrature_regenerated=false`，额外核心或积分方法调用数为零。

随后独立入口 [bind_actual_binary_gauss12_reference.py](../scripts/resume_20261128/analytic/bind_actual_binary_gauss12_reference.py) 调用已冻结 `require_literal_actual_match`，逐字验证完整十二个节点和权与先前已付的 standalone reference 相等。工具 `af6738` **实际 exit 0**，内部用时 0.062795944 秒，峰值 14208 KiB。没有重新调用 `leggauss`、核心、积分、数值场、Jacobian、BVP 或理想 Peano 核。

因此，先前 [独立 binary Gauss12 reference](2026-11-29-analytic-independent-binary-Gauss12-reference.md) 的“未来实际捕获须逐位相同”条件，现已对这个真实 M40 对象支付。该对象来自未接受的完整 M40 恢复状态；这里不推断周围求解、metric、物理 H 或完整有限核心误差已经通过。

## 来源与全量身份

实际捕获位于普通临时执行目录的 `actual-binary-core-rule.json`，SHA 为 `fcb02c86cfdf385047b7276ddde2f2543e20e1e267a8e7d364d0fbc1799e5768`。相邻真实 initial 上下文 SHA 为 `82b32590520e4aa5e01b65b8d65e7dbce1fcea06d2a6799815ae718224298ebe`。

捕获／匹配沿原 `read_capture` 执行全部门：

- 原材料源与原 `PlanarSupportCore` 源逐 SHA 相等，实际类名、三重基频、GL12 及完整参数计数符合捕获合同。
- 原 command、完整 raw restart、profile、chart、port、core config 与 actual initial return 的每一项 path/SHA 均实时核对。
- 全部 `gx/gw` 的原 dtype、形状、顺序、逐字 C 数据 SHA 和十二个 binary64 word 一并相等；不是只比较浮点数的近似值或首末点。
- 所有节点严格递增且在原区间内部，全部权严格正，四十个物理系数与实际原支持函数对象的四十个系数完全一致。

实际对象为 `quadrature_order=12`、`integration_cells=64`、`transition_cells=24`、`physical_parameter_count=40`。完整物理系数 C 字节 SHA 为 `2ebd67611f83bd6120094a130994247fbe460883eb690c44dab7b668b6b3b411`。系数内容只在实际捕获及外部报告保存，未写入公开小记录。

已付 reference 的 SHA 固定为 `7f7216d7c76e681b7d452f463424e0f4a988db9942e62c87c1d71eda1e3bfda3`，reference 源与 capture helper 也逐 SHA 固定。本条输出的 `paid_rule_certificate` 是该报告中原证书的字面复制，未重算或改写其中的有理余量。

## 可以移用的结论

对相同完整 literal 规则，精确有理的归一化节点 $u_i=(g_{x,i}+1)/2$ 和权 $w_i=g_{w,i}/2$ 相同，故它们定义的求积泛函、低阶矩缺陷与 Peano 核相同。这是规则身份的直接结论，不要求周围核心或 BVP 已经接受。

对这个实际对象，已有证书给出以下向上有理端点：

| 原已付规则量 | 现在可移用到真实对象的上界 |
|---|---:|
| $\max_{0\le j\le5}|\mu_j|$ | $7.632783294298\times10^{-17}$ |
| 理想 GL12 到实际 binary 规则的 $\|\Delta K_6\|_\infty$ | $1.4722464835247\times10^{-17}$ |
| 实际 binary 规则的 $\|K_6\|_\infty$ | $1.37736007323887604952\times10^{-10}$ |

表中的有限小数是精确有理上端点；完整证书保留原始有理值。这里的 $u_i,w_i$ 是 literal 字段的精确实数归一化，并未冒称原物理面板的浮点仿射计算也已精确。

## 仍须分开支付的范围

移用只涉及规则的矩缺陷及核扰动。实际字段、参数单位、solver 坐标和全部物理系数继续从本次真实捕获继承，不能从 M24／M32 reference 的旧输入继承。

原 physical 面板端点、仿射点舍入、正常角反演、正弦／余弦／复指数原语、weighted 内层、position 外层、权和、累计表和中心误差仍按 R106 分层支付。本条没有把原 supplied jets 认作有限 GL 位置函数的导数，没有重建任何数值场，也没有把捕获成功或规则位同当作 BVP 接受。

完整外部结果为 `/tmp/held10-analytic-7c4e33ee17de-20261129/actual-M40-binary-Gauss12-reference-binding-a/report.json`，SHA `047b79a934de7c638afc470f31f343fc8d2c8729215105a478917a8bae909a15`。小 JSON 保留实际源、捕获、reference、执行及上述三个标量的身份；完整节点／权、参数和科学数组不进入公开记录。
