# R1283：原商域类数二的完全排除及类数四的唯一剩余对

日期：2026-11-29。状态：**已证明（中间进展）**。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$，$p\equiv1\bmod3$，其原模 $p$ 像为非分裂 Cartan 正规化子；记商二次域为 $K$，$D=|d_K|$ 为其基本判别式的绝对值。则
$$
  \boxed{h(K)\ne2,\qquad h(K)=4\ \Longrightarrow\
                 (D,p)=(1012,43).}                               \tag{CF.1}
$$
这里 $K=\mathbf Q(\sqrt{-253})$ 对应 $D=1012$。没有二挠纠缠或整 $j$ 的假设。若另有二挠纠缠，则 R1276 独立排除了所有类数四域，因而 (CF.1) 中的唯一剩余候选必不纠缠。本篇未证明该对由某条实际曲线实现。

## 1. 原商域分歧条件只留下六个域

R5 给 $K$ 虚二次、$p$ 在 $K$ 惰性。由 R15，每个在 $K$ 分歧的奇素数 $r$ 均满足 $(-p/r)=1$，故 $3\nmid D$。由 R119，每个 $r\equiv1\bmod4$ 且 $r\mid D$ 的奇素数满足 $r\ge p^2+4$。基本判别式类数二、四的全部绝对值至多 $1555$，而 $p\ge43$，故这样的 $r$ 一个也不可能出现。

在 Bilu–Parent–Rebolledo §6 完整的两个基本判别式表中去除 $3\mid D$ 及有奇素因子 $1\bmod4$ 者后，精确剩余为
$$
\begin{array}{c|l}
 h(K)&D\\\hline
 2&88=8\cdot11\\
 4&56=8\cdot7,\quad184=8\cdot23,\quad532=4\cdot7\cdot19,
       \quad568=8\cdot71,\quad1012=4\cdot11\cdot23 .
\end{array}                                                       \tag{CF.2}
$$
例如奇数 $483=3\cdot7\cdot23$ 虽然没有 $1\bmod4$ 素因子，却为三所整除。这里直接使用原 $K$ 的条件，未把只对奇二挠判别式成立的 R1277 套在这六个偶商域判别式上。类数与因子原表见 [Bilu–Parent–Rebolledo，§6，第 24–25 页](https://lmbp.uca.fr/~rebolledo/page-fichiers/12_bpr_rational_points.pdf#page=24)。

## 2. 二次和四次纯主化的整数迹

R58 已给 $p\equiv1\bmod12$ 时 $\lambda^2$ 的主理想公式，R1282 §1 给 $p\equiv7\bmod12$ 时 $\lambda^4$ 的主理想公式。两者都在选定的一次嵌入 $\mathcal O_K/p\simeq\mathbf F_{p^2}$ 下，分别将 $(\alpha)$ 送至 $\widetilde\alpha^2,\widetilde\alpha^4$。取一个分裂有理素数 $q$ 及上方理想 $\mathfrak q$，若
$$
 \mathfrak q^r=(\alpha),\qquad
 \alpha=(T+Y\sqrt{-D})/2,\qquad T^2+D Y^2=4q^r ,
$$
则对 $q\ne p$、$q\not\equiv1\bmod p$，本篇用到的确为剩余域 $\mathbf F_q$ 的整数 Frobenius 迹 $a$，$|a|\le2\sqrt q$：分裂性排除潜在乘法，或准确地说潜在乘法只容许 $q\equiv1\bmod p$；潜在好时沿 R63 §3.2、R1282 §2 用整个分解群在 Cartan 中及有限惯性忠实性构造全分歧好约化扩张。若 $q=p$ 或 $q\equiv1\bmod p$，不据此删候选。以下各次实际比较均核对这两个例外。

对 $r=2,4$ 写
$$
 S_2(a,q)=a^2-2q,\qquad S_4(a,q)=a^4-4qa^2+2q^2 .
$$
这是两个共轭 Frobenius 根 $r$ 次幂之和。与 R1282 (QT.3)–(QT.4) 同理，平方主理想公式给 $S_r\equiv\pm T$；四次公式则还准许 $S_r^2\equiv D Y^2\pmod p$，来自 $\zeta=\pm i$。这是对纯幂 $\mathfrak q^r$ 的直接关系，不需要所有理想类的阶都等于 $r$。

首个辅助素数及生成元如下。写 $K=\mathbf Q(\sqrt{-m})$，下表 $\alpha=x+y\sqrt{-m}$，$D=4m$，所以 $T=2x,Y=y$。每行 $x^2+m y^2=q^r$，且 $q$ 不同时整除 $x,y$，故 $(\alpha)$ 为纯幂而非混合的两支乘积；这些奇 $q$ 均不整除 $D$。

| $D$ | $m$ | $q$ | $r$ | $x,y$ | $T,DY^2$ | 各 $|S_r|$，按非负 $a$ 的顺序 |
|---:|---:|---:|---:|---|---|---|
|88|22|13|2|9,2|18,352|26,25,22,17,10,1,10,23|
|56|14|3|4|5,2|10,224|18,7,14,9|
|184|46|5|4|21,2|42,736|50,31,14,49,14|
|532|133|13|2|6,1|12,532|26,25,22,17,10,1,10,23|
|568|142|11|4|21,10|42,56800|242,199,82,73,206,233,46|
|1012|253|17|2|6,1|12,1012|34,33,30,25,18,9,2,15,30|

所有首 $q<p$。完整 Hasse 区间的负数给相同迹。逐一保留 $p>37$、$p\equiv1\bmod3$ 对 $|S_r|\pm T$ 的素因子；对 $|S_r^2-DY^2|$ 仅保留 $p\equiv7\bmod12$ 的素因子。结果为

| $D$ | 平方相位 $\pm T$ | 新增四次相位 |
|---:|---|---|
|88|43|无|
|56|无|无|
|184|73|无|
|532|无|无|
|568|157、241|43|
|1012|无|43、787|

例如 $D=568$ 行的七个新增相位差绝对值依次为 $42^2,27\cdot7^2\cdot13,36\cdot13\cdot107,9\cdot7\cdot19\cdot43,4\cdot27\cdot7\cdot19,81\cdot31,36\cdot49\cdot31$；新增的 $107\equiv11\bmod12$ 不合要求。$D=1012$ 行的不同差绝对值为 $144,77,112,387,688,931,1008,787$，其中 $387=9\cdot43$、$688=16\cdot43$、$931=49\cdot19$。其他各行由所列整数直接整除。

## 3. 各余对的实际排除与保留

R15 的二进表输入为写成 $K=\mathbf Q(\sqrt{-m})$ 的**平方自由正整数 $m$**。它规定 $p\equiv3\bmod8$ 时 $m$ 必奇；当 $p\equiv5\bmod8$ 且 $m=2m_0$ 偶时，$m_0$ 必为一模四。

* $D=88,p=43$ 时 $m=22$ 偶而 $43\equiv3\bmod8$，已排。这证明 $h(K)=2$ 整支不可能。
* $D=184,p=73$ 时 $-46\equiv27\equiv10^2\bmod73$，违反 $p$ 惰性。
* $D=568$ 时 $m=2\cdot71$。由 R15，$p=43$ 被 $m$ 偶排除，$p=157\equiv5\bmod8$ 被 $71\equiv3\bmod4$ 排除。对 $p=241\equiv1\bmod12$ 用 $q=13,r=4$，取 $\alpha=27+14\sqrt{-142}$，其范数 $13^4$，$T=54$。当 $a=0,\ldots,7$，$S_4(a,13)\bmod241$ 依次为 $97,46,146,192,3,145,3,191$，没有 $\pm54=54,187\bmod241$。
* $D=1012,p=787$ 时取 $q=61,r=2$，$\alpha=38+3\sqrt{-253}$，其范数 $61^2$。此处 $T=76$，且 $D\equiv225=15^2\bmod787$，额外目标为 $\pm45$。$a=0,\ldots,15$ 时 $S_2(a,61)=a^2-122$ 在 $[-122,103]$，故余式相等意味着整数上 $a^2\in\{46,198,77,167\}$；四数均非平方。

剩下 $D=1012,p=43$ 时 $-253\equiv5\bmod43$ 非平方，且 $(-43/11)=(-43/23)=1$。同一 $q=17$ 首行的 $a=3$ 给 $S_2=-25$，其平方模 $43$ 等于 $D\bmod43$。$q=61$ 虽大于 $43$，却既不等于 $p$ 也不为一模 $p$，而 $a=2$ 给 $S_2=-118\equiv11\bmod43$，其平方等于 $9D\bmod43$。故这两个实际局部必要式都容许该对，不能把该域也据此划除。其余对已全排，由此得 (CF.1)。

来源为 [R5](R5-quadratic-self-twist-and-inertness.md)、[R15](R15-ramification-splitting-and-cube-numerator.md)、[R58](R58-ring-class-splitting-and-small-split-primes.md)、[R63](R63-all-prime-classes-and-quotient-discriminant-growth.md)、[R119](R119-ramified-prime-gaussian-frobenius-square-bound.md)、[R1276](R1276-original-entangled-small-class-numbers-and-good-reduction-support.md)、[R1281](R1281-original-square-Cartan-character-and-class-three-exclusion.md) 与 [R1282](R1282-original-quartic-Cartan-character-and-all-class-three-quotients.md)。本篇为小整数恒等式及公开分类表的直接核验，未运行任何数学程序。
