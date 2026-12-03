# 同一完整角盒上的实际肩曲率后验消费

本入口继续消费 R250 已付原六分子和 R286 的无指数四误差传播。
原场、原物理剖面、原试场、原分割及原度量均不改变；新计算只收紧
同一实际曲面的可证明曲率上界，不计作新的几何精化层。

## 同盒取商，再作全角传播

使用 [完整角盒](signed-polynomial-angular-boxes.md) 的严格闭分区。
每盒覆盖本径格整个 $0\le t\le1$，角频步长准确为 2。
记第 $j$ 盒的正下界为 $J\ge j_j>0$、$-N\ge n_j>0$，
真实径函数下界为 $r\ge r_*>0$。原有号组合
$C=M^2-rr''$ 和 $H=2MM_\xi N-CN_\xi$ 先合并再包围。于是

$$
 |L|\le \frac{\sup_j|C|}{n_j},\qquad
 |L_u|\le\frac{\sup_j|H|}{j_jn_j^2},\qquad
 |p_u|\le\frac{\sup_j|M_\xi|}{r_*j_j}.
$$

同一个盒内先组成 $\sqrt{|L_u|^2+|p_u|^2}$，
再对全部盒取最大作为 R286 的 $T$。状态 $A,B,A_u,B_u$ 始终
按完整角圆的全局常数传播；代码没有假设变图特征线停在某一角盒。

### 角残差导数所用的归一化不能偷换

本消费者只接受原
`certify_signed_polynomial_trial.cjs`
SHA `30c0aac1a7d0ec263975df0a7d4bcfee64347c714475058cba959d7924609410`
产生的已付行。该源记录的 $\epsilon$ 是同一组完整分子绝对界的
Euclidean 范数除以**原全角分母下界** $D_*$，其中
$D=Jr^2N^2$。它并非未经证明的局部残差样本或局部商界。

固定径点，由有限角多项式 Bernstein 不等式，
$\|\mathcal P_\xi\|\le\nu\sqrt{\sum_i U_i^2}
=\nu\epsilon D_*$
（若整数取整，则右端只增大）。
任一盒内 $D\ge D_*$，故

$$
 \left\|J^{-1}\partial_\xi(\mathcal P/D)\right\|
 \le \frac{\epsilon}{j_j}
 \left(\nu+\frac{\sup_j|J_\xi|}{j_j}
              +\frac{2\sup_j|N_\xi|}{n_j}\right).
$$

再对盒取最大得到 $\epsilon_{eu},\epsilon_{vu}$。
若以后另一个程序直接用分盒商改小 $\epsilon$，它不能自动套用本式；
必须保留原分子范数归一化，或实际支付各分子角导。
本入口的明确源 SHA 守卫防止这种无声替换。

## 实际第二基本形式的同盒相关性

每盒分别包围 R286 的
$r+\widetilde Q,\widetilde S,\widetilde P,M-\widetilde b,
r'+\widetilde c,N+r\widetilde a,\widetilde Q_\xi,\widetilde S_\xi$，
加入全圆后验 $A,B,B_u$ 后付真实
$h=\sqrt{(r+Q)^2+S^2}$ 的下界。所有乘除仍用原 $2^{-240}$
有向整数，不采用浮点半径或分母。

每盒应用 R286 已证明的完整三项曲率界，保留
$P b_{\ell u}$ 的准确抵消和原 $J^{-1}$ 物理角因子。
记同盒三项非负上界为 $a=k_{11,j},b=k_{12,j},c=k_{22,j}$，
使用准确对称谱公式
$
 U_j=\frac{a+c+\sqrt{(a-c)^2+4b^2}}2
$
再取全角最大。对该盒任一单位向量 $x$ 和实际有号对称矩阵 $K$，
$|x^TKx|\le a x_1^2+2b|x_1x_2|+c x_2^2\le U_j$，
所以两个实际主曲率的绝对值都被包围。
240位整数实现为
$(a+c+\operatorname{normUp}(a-c,2b)+1)\mathbin{/}2$ 的整数商；
根号和最终半除都向上舍入。该整数界不会超过原
$\max(a,c)+b$ 行和界。
程序同时返回分量全局界供诊断，主曲率只按同盒谱界取最大，
不把不同角盒的最坏分量混合。

本入口没有对一般函数球的 `p.error` 作角导。
$M_\xi,N_\xi$ 从准确原输入系数单独构造；$J_\xi$ 使用其已知
有限频带和原有限多项式构造。所有真实子午线余量继续在函数球内。

## 源与真实核验

| 源 | SHA256 |
|---|---|
| `certified_angular_shoulder_curvature.cjs` | `381bcfd35b17cf4e3af119531a58805f72385d02c04721576a3302d6005e8cd4` |
| `certify_angular_shoulder_geometry.cjs` | `2aa168f7339655d7dd948135ac517ab881ce0dacb575d31d62df51648e917f36` |
| `verify_angular_shoulder_curvature.cjs` | `217588ed04bf76efc88e89d5b24a095d177cd8112f3aac65228c67f918db507f` |

冻结原多项式核 4461444a 不改；角盒源为 ffdbde1a，
后验传播核仍为 b2dfa661。

新消费者在实际可用的 code-mode V8 中通过512项独立精确法向
收缩/上下界检查，单位球系数的上界仍准确为1。
新增1155个完整有理对称矩阵的双侧半正定检查：128项来自上述
实际法向收缩模型，1027项覆盖一般异号有理矩阵及零/对角情况。
逐例以准确有理数检查 $UI-K$ 与 $UI+K$ 的两主对角元和行列式
均非负，同时新界不超过旧行和界。
另取 $P=2+2\cos(2\xi)+\cos(4\xi)$，
$N=-P,J=1+P$，其原全角系数绝对和不能证明 $N<0$ 或 $J>0$；
64/128闭盒均证明两者严格离零。该准确系数模型的真实曲率
矩阵绝对谱最大为5，新程序也准确返回5；在 $\xi=\pi/4$
还独立检查 $|L_u|=2$ 被包含。
这是代数系数模型的核验，不冒充一个满足全部输运的真实肩实例。

实际调用沿用已有 trial、field、partition 和 metric-prefix，
但用新的输出前缀：

~~~sh
node certify_angular_shoulder_geometry.cjs \
  --trial original.trial --field original-field.json \
  --partition true-partition.jsonl.gz --support equator-support.json \
  --metric-prefix metric.json --out angular-geometry.json \
  --angular-boxes 64 --limit 32
~~~

后续批次必须加 `--resume yes` 且保持同一角盒数、源及完整已付
metric前缀。新旧消费者输出身份独立；不会修改旧已付状态或重复
求解原非线性场。本次仅完成数学消费器与独立核验，
尚未返回原肩新全域数值，也不更新 R222 完整闭族界。

2026-12-03 05:45 UTC：在原角盒作业47042830611仍明确queued且steps=null时，加入同盒对称谱界；只更新新角盒消费者与核验，冻结原六分子和原曲率证源不变。本条不把代数核验计为实际原肩返回。
