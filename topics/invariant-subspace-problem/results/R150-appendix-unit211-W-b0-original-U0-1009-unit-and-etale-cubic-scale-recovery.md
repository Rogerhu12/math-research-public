# R150：W/b0 上原 U0 尺度的 1009 单位性及三次 étale 恢复

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 当前原图上的结论

在当前 $p+q=2$ 的同一次原 Gram/$U$ 齐次规范下，考虑已登记的 W/b0 完整原必要点以及一个延伸 1009 赋值 $v$。
[整个一般 mu 极点排除](R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)和
[整个 P02 正阶排除](R150-appendix-unit211-W-b0-entire-P02-positive-mu-integral-exclusion-and-conditional-unit.md)
已经分别给出 $\mu$ 整与 $P_{02}$ 单位。本篇直接由原定义补上
$$
\boxed{P_{02}=-2U_0^3,\qquad v(U_0)=0.}                         \tag{1}
$$
所以已付的归一值 $V=U/U_0$ 的所有明列坐标整性，确实提升为同一规范中原 $U$ 坐标的整性。

更精确地，记原二次尺度参数为 $d_Z$，避免与当前权差 $m=u-\ell$ 混淆；原定义 $\lambda=d_Z/U_0$ 给
$$
d_Z=U_0\lambda,\qquad v(d_Z)=v(\lambda)\ge0.                     \tag{2}
$$
因此余下 $\bar\lambda=0$ 边界就是同一规范内 $\bar d_Z=0$ 边界。
本篇没有证明这条边界为空；它是下一独立原条件必须处理的范围。

## 2. 原 P 的因子二与齐次规范

[原 U 值坐标层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)
§1 明确采用
$$
P(v)=\frac12\tau\bigl((v-\tau(v)\mathbf1)^3\bigr),
\qquad P_0=P(g_0)=-U_0^3.                                      \tag{3}
$$
其 §4 的 $P_0$ 是同一原基点行 $g_0$ 的最高值。
该来源的 Git blob 为
`bb166f1adf08d13bf28ce9badaf4ed7d16123a21`。
原文在 $p=1$ 图说明 $p$ 与 $U_0$ 是同一次齐次缩放，未分别任意归一。

后来[自由 f、t 的完整原低次 weighted N/P 恒等式](R150-appendix-unit211-unrestricted-f-and-t-original-low-weighted-NP-identities.md)
§3 采用
$$
P_{02}=P_2(g_0),\qquad
P_2(v)=\tau\bigl((v-\tau(v)\mathbf1)^3\bigr)=2P(v).              \tag{4}
$$
正文 Git blob 为
`a85a6c1466db10535bc8fe6611f5a14eed45fab9`；
其自含[原八变量源](../notes/2026-11-28-unit211-unrestricted-f-and-t-original-low-weighted-NP-identities-8542.js)
固定了同一 $P_2$ 定义，源码 SHA256 为
`933df4a9dd085bc26d415c3220ab7273ed2392ffb22f048f684e6dfe51ffd0e8`。
这些定义没有使用已撤回的 compact mean1。

由 (3)、(4) 得 $P_{02}=2P_0=-2U_0^3$。
换到当前 $p+q=2$ 图时，若同一次齐次缩放为 $g_j\mapsto c g_j$、$U\mapsto cU$，
则
$$
P_2(cg_0)=c^3P_2(g_0),\qquad (cU_0)^3=c^3U_0^3.
$$
故 (1) 的精确常数 $-2$ 保持不变。并未把 $P_{02}$ 错认成 $P_0$，
也没有额外把 $U_0$ 设成 $1$。

这里的整性始终属于上述已固定的同一次规范；若另对整个原系统作任意带赋值的齐次缩放，
尺度的赋值会相应改变，本文没有断言它在所有未规范化代表中均为零。

## 3. 赋值证明与同点原坐标

1009 为剩余特征，$2$ 是赋值单位。已付 $v(P_{02})=0$，由 (1) 得
$$
0=v(P_{02})=v(-2)+3v(U_0)=3v(U_0).
$$
赋值群无挠，故 $v(U_0)=0$。这个论证允许任意代数延伸赋值，
不选择 $U_0$ 的某个复立方根，也不要求剩余域代数闭。

[mu 整与完整原 Gram 整的等价](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)
已经给出当前全部明列归一 Gram 及值坐标整。其原坐标中
$$
\mu=2\lambda-3,\qquad V=(1,w,h_B,h_C),\qquad U=U_0V.
$$
因 $2$ 是单位，$\mu$ 整使 $\lambda$ 整；四个 $V$ 坐标均整，与单位 $U_0$ 相乘便给四个原 $U$ 坐标整。
(2) 同样只用原定义，没有新增分母。

特别地，$U_0\ne0$ 的原几何条件现在在剩余特征中也被保留。
原 $\lambda\ne0$ 或 $d_Z\ne0$ 的特征零条件本身仍不足以支付其 1009 单位性；
由 (2) 可把两者的正阶零面准确视为同一个待处理边界。

## 4. 完整三次代数，不删除任何尺度选择

令 $A$ 是当前已付 $P_{02}\in A^\times$ 的任何 $\mathbb Z_{(1009)}$ 系数模型，
保留需要的其他原坐标及条件。定义
$$
B=A[X]/(X^3+P_{02}/2).                                         \tag{5}
$$
首一性使 $B$ 在 $A$ 上自由秩三，基为 $1,X,X^2$。由 (5)，
$$
X^{-1}=-\frac{2X^2}{P_{02}}.                                  \tag{6}
$$
因此 $X$ 是单位，且形式导数 $3X^2$ 为单位。$B/A$ 是有限 étale 三次代数。

这在整个原尺度恢复中保留全部立方根选择。它可以在某些基变换后分裂，
没有把它当成指定的单个域或只取一个嵌入。对于任意剩余特征 1009 的域纤维，
$X^3+\bar P_{02}/2$ 没有重根，所有根非零。

如果其余原条件还要在 $B$ 中取商，实际原尺度代数是该三次环境的相应商；
不能因此把整个物理解空间断言为自由秩三。既有 W/b0 长度上界另乘三的尺度记账仍保留，
本文新增的是完整尺度的单位性及该三次恢复环境的 étale 性，
并未增添未列物理矩阵轨道的点数或长度结论。

## 5. 证明来源与后续范围

本篇是已经支付的 $P_{02}$ 单位与两份原定义的直接纸面推论。
没有重新运行原 U-atlas、大展开、mu 极点、P02、D 正阶或任何冻结门，
没有新的计算执行身份。

[整个 D 正阶排除](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)
已经补齐 $D,\sigma,K_3$ 的单位性，本篇补齐原 $U_0$；
后继仍须处理 $\bar\lambda=0$ 及有限 $\mu$ 上的全部同点原方程。
所有这些结论仅在当前 W/b0 规范图内使用。
普通复可分无限维 Hilbert 不变子空间问题尚未完成，研究继续。

