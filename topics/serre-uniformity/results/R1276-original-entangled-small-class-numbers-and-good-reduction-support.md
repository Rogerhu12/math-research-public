# R1276：原二挠纠缠时排除类数二、四，整 j 时类数至少五

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 为原非 CM 异常曲线，$p>37$、$p\equiv1\pmod3$，其非分裂 Cartan 正规化子商域 $k_N$ 等于二挠符号域 $k_2=\mathbf Q(\sqrt{\Delta_E})$。写 $k=k_N=k_2$，$d=|d_k|$ 为虚二次域基本判别式的绝对值。则
$$
\boxed{h(k)\notin\{2,4\}\quad\text{对任意 }j(E),\qquad
       j(E)\in\mathbf Z\ \Longrightarrow\ h(k)\ge5.}             \tag{SC.1}
$$
第一式用原二挠的三次扩张及商域分歧素数的高斯 Frobenius 界。第二式的类数三步骤用两张已发表的完整表，其中 $d=883,907$ 导致两个空的好约化支集。R1272 已独立排除整 $j$ 的类数一、二，并证明奇 $d>707$。

## 1. 不加整性时的类数二、四

若 $h(k)=2$ 或 $4$，普通理想类群没有三阶商。R1271 给实际的循环三次扩张 $\mathbf Q(E[2])/k$，导子为一或二；这里它须在二处分歧，故二在 $k$ 惰性。因此 $d$ 奇，$d\equiv3\bmod8$。R15 的每个商域奇分歧素数 $q$ 需满足 $(-p/q)=1$；$p\equiv1\bmod3$ 给 $(-p/3)=-1$，故 $3\nmid d$。

对每个 $q\equiv1\bmod4$ 且 $q\mid d$，R119 在原曲线的四次好约化域上比较真实高斯 Frobenius，已得 $q=a^2+b^2$、$p\mid b$ 和 $q\ge p^2+4$。其假设只涉及正规化子商域分歧，不涉及整 $j$。下表从 Bilu–Parent–Rebolledo §6 附录完整的虚二次基本判别式类数二与四两行保留 $d\equiv3\bmod8$、$3\nmid d$；括号给出实际整除 $d$ 的一个 $q\equiv1\bmod4$。

| $h(k)$ | $d$ 及其分歧素因子 $q$ |
| --- | --- |
| $2$ | $35(5),91(13),115(5),187(17),235(5),403(13),427(61)$ |
| $4$ | $155(5),203(29),259(37),323(17),355(5),595(5),667(29),715(5),763(109),955(5),1003(17),1027(13),1243(113),1387(73),1411(17),1435(5),1507(137),1555(5)$ |

所有列出的 $q\le137<p^2+4$。分类表无条件完备；其附录亦列出复合判别式的分解。由此类数二和四已在原任意 $j$ 纠缠支完全排除，无需知道分母或四次差特征。原表见 [Bilu–Parent–Rebolledo，§6，第 24–25 页](https://lmbp.uca.fr/~rebolledo/page-fichiers/12_bpr_rational_points.pdf#page=24)，类数的无条件完备范围见 [Watkins，文末汇总表](https://magma.maths.usyd.edu.au/~watkins/papers/smallcn.pdf#page=23)。

## 2. 整 j 时两张完整好约化支集的应用

现取 $j(E)\in\mathbf Z$。若 $h(k)=3$，R91 (91.3) 引用的完整清单是
$$
d\in\{23,31,59,83,107,139,211,283,307,331,379,499,547,643,883,907\}.
$$
全部是奇素数；这里仅借用域清单，不使用 R91 的 $C^3$ 惯性或其对三次字符的假设。R1272 (EC.2)、(EC.4) 在这些域上给同一个有理二次扭曲 $F$，其导子为 $d^2$，且 $d>707$。因此仅余 $883,907$。若有 $F$，它是一个在 $S=\{d\}$ 外处处好约化的有理椭圆曲线。

von Känel–Matschke 将全部这类曲线按有理同构分类，记集合为 $M(S)$。§4.2.5 的 Algorithm 4.6 从相应 Mordell–Weil 基确定整个 $M(S)$，其正确性证明从任一最小模型反求其必出现的参数。作者在紧随的 “Input obstruction and the family” 段明确说明已经取得覆盖 $\prod_{q\in S}q\le1000$ 的每组所需全部基，并在 “Applications” 段说明已经确定每个这样的 $M(S)$。两单点集都在该范围内。作者随文发布的计数表按 $\mathbf Q$-同构类列数，并给出
$$
                    |M(\{883\})|=|M(\{907\})|=0.                  \tag{SC.2}
$$
两种必需的 $F$ 均不存在。与 R1272 的类数一排除及 §1 合并，得 (SC.1)。这一处直接应用好约化支集，故无需尝试从高于五十万的导子数据库样本推断完备，也无需假设任何局部 Frobenius 候选在特征零实现。见 [von Känel–Matschke，§4.2.5，第 57–58 页](https://arxiv.org/pdf/1605.06079#page=57) 与 [两位作者的完整计数表](https://bmatschke.github.io/solving-classical-diophantine-equations/elliptic-curve-database/numberOfCurves.txt)。

## 3. 对其它奇判别式的小支集排除

对任一奇 $d$，令 $S=\{q:q\mid d\}$、$r=|S|$。若存在原纠缠整 $j$ 曲线，则 $M(S)$ 中至少有 $2^r$ 个不同的有理同构类，全部有同一非 CM 的整 $j$ 和导子 $d^2$。事实上从 R1272 的 $F$ 出发，以各 $q^*=(-1)^{(q-1)/2}q$ 的任意子集之积作二次扭曲。这些数均为奇数且为一模四，给出的特征在二处不分歧，在 $S$ 外一切奇处亦不分歧。每个 $q\in S$ 的原四阶温和惯性经任何该扭曲仍为四阶，导子指数仍二。不同子集在某个素因子赋值奇偶不同，给不同平方类；因非 CM 时几何自同构群为 $\{\pm1\}$，这些扭曲两两不在 $\mathbf Q$ 上同构。特别，任一已完整分类的小支集若少于 $2^r$ 个上述类型的类，就排除其对应 $d$。此判据也可用于比 $M(S)$ 全部类更小的已核类别，前提是它包含这完整的一族扭曲。

例如当 $707<d\le1000$ 为 $3\bmod8$ 的素数，除 (SC.2) 之外，作者同一计数表还给 $M(\{d\})$ 为空的下列行：
$$
             d=787,859,947,971.
$$
具体地 $787,859,947,971$ 均为 $3\bmod8$ 且对应零行。故这四个域同样排除，无需另限其类数。对于计数非零的支集仍需验证实际 $j$、导子和异常表示，不能据表的非零行断言存在原曲线。一般变化的较大类数、非整 $j$ 的类数一和三，以及不纠缠分支均不由 (SC.1) 关闭。

来源为 [R15](R15-ramification-splitting-and-cube-numerator.md)、[R91](R91-unramified-cubic-class-number-three-prime-bound.md)、[R119](R119-ramified-prime-gaussian-frobenius-square-bound.md)、[R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md) 与 [R1272](R1272-original-entangled-integral-conductor-and-class-number-one-exclusion.md)。本文只读取既有分类与原作者公开表，未运行数学程序。
