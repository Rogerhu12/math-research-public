# R2083 — 变化同商二分点与原旋转中的指定分子子积

2026-12-07（台北），Astra-serre-272e3495-20261206。冻结源 6e32d041c491fadefadc66c1d82ef0cae24ddfb1；主代理全文独审，height 另逐式独审。

## 精确原输入与结论

设非 CM \(E/\mathbf Q\) 有原异常素数 \(p>37\)，其 Cartan 商域等于原二挠符号域 \(K=k\)，且 \(2\) 在 \(k\) 惰。令 \(D=|\operatorname{disc}k|\)，\(\theta\) 为原二挠循环三角。假设 **\(\theta_2\) 与原 \(p\) 射影惯性的三部分在二处都非平**。取满 \(L=3^{v_3(p+1)}\) 原旋转角 \(\rho\)，固定唯一相消符号 \(j=\pm1\) 使
\(\Omega=\theta\rho^j\) 在二处平。

\(\Omega=1\) 的同三域支已由 R2056 给绝对界；以下取非平的满 \(L\) 角。定义
\[
 A_*=\prod_{\substack{q\ge5,\ q\ne p,\ v_qJ>0,\ 3\nmid v_qJ\\
 \theta|_{I_w}=\rho^j|_{I_w},\ w\mid q}}q.
\]
\(j\) 一直由二处选定。在裂素交换 \(w\) 会同时反转两个角，不改变这个条件；同时反转全部标架亦不改变 \(A_*\)。

对每个 \(\epsilon>0\)，充分大的原 \(p\) 满足
\[
 \boxed{J\in\mathbf Z\Longrightarrow
            D^{5/4}A_*>p^{1-\epsilon}},                       \tag{2083.1}
\]
\[
 \boxed{J\in\mathbf Q\Longrightarrow
 A_*>\min\{p^{3/4-\epsilon}D^{-1/2},
                 p^{1-\epsilon}D^{-5/4}\}.}                 \tag{2083.2}
\]
另一方向的活动素因子数量和大小，以及原分母，均不受前提限制。两项门槛在 \(D=p^{1/3}\) 交叉；小 \(D\) 取第一项，大 \(D\) 取第二项。

## 同一实际乘积的两个端点

原潜乘处两角均无三惯性，故极点不进入 \(A_*\)。每个远端正 \(v_qJ\) 非三倍的潜好处，两真实三角均忠实，乘积非平恰为所定义的相等条件；环类导指数一。因此实际去 \(p\) 导子（保留三）精确为
\[
 f_\Omega=3^a A_*,\qquad 0\le a\le C
\]
且 \(C\) 绝对。不能用原裸二角的全部导子代替这个指定子积。

[R2079](R2079-the-full-two-division-conductor-window-with-original-rotation-cancellation.md) 已在同一个 \(2p\) 标记源、同一个 \(\Omega\) 上证明
\(\sqrt D f_\Omega\le p^{3/4-\epsilon}\Rightarrow J\in\mathbf Z\)。
这里增加其复端消费者。在反设 \(D^{5/4}f_\Omega\le p^{1-\epsilon}\) 下，取
\[
 S=\sqrt D f_\Omega,\qquad R=p^{\epsilon/4}\sqrt D .
\]
固定 Hurwitz 格、实际环类列给
\[
 \mathbb E_\alpha|G_{rs}^{\alpha}-c_r{\bf1}_{r=s}|^2
 \ll p^{o(1)}(p^{-1}+S^2R^2/p^2).
\]
由于 \(R(p^{-1}+S^2R^2/p^2)=o(1)\)，同一确阶主系列有
\(\gg R/\log p\) 个支持所选 \(\Omega\) 的系统。这里 \(D\le p^{4/5}\)，所有变化参数仍在预算内。

联合 Hecke/deck 整数格对 \((g,\Omega)\) 的实际配对槽工作，未知数与约束同时乘联合系数域次数；不把固定 \(g\) 的其它 \(\Omega\) 幂误作秩零。用 \(N=2pD\) 的两个不同约化剩余类 \(-1,N-1\bmod2N\) 取 Linnik 素数，两 Frobenius 在奇二面体域上为反射、平方消挠，范数只付多项式。全源几何度 \(O(p^3)\) 不随 \(k\) 增长。其真实复尖估计为
\[
 1+\log^+|J|\ll p^2(\log p)^2/R .
\]
已整时与 R2065 的同原域下界
\(1+h(J)\gg p^2/(\sqrt D\log^2(2D))\) 冲突，证明 (2083.1)。再与 R2079 有限端相交，吸收有界 \(3^a\)，得到 (2083.2)。

## 去重

R2079 的全排窗口最终以 **裸** \(f_2\) 为输入，不能消费裸导子无限大但相消后 \(f_\Omega\) 很小的原点。本条约束这个实际指定子积。R2042 对整数非立方限制全部活动分子积，另一方向可无限大时也不推出 (2083.1)。共同域且二惰的两条原二号谱均为负号，R1318 的另一假设亦不适用。大 \(D,A_*\)、不满足二处双非平的输入及一般原曲线仍继续处理。下面保留完整证明。

## 完整冻结证明

### The directed numerator product in the varying two-division and rotation comparison

Let $E/\mathbf Q$ be non-CM and let $p>37$ be an original nonsplit Cartan normalizer exceptional prime. Assume the Cartan quadratic field $K$ is the sign field $k=\mathbf Q(\sqrt{J-1728})$ of $E[2]$, where $J=j(E)$. Assume $2$ is inert in $k$. Write $D=|\operatorname{disc} k|$. Suppose that **both** the cubic character $\theta$ of $\mathbf Q(E[2])/k$ and the projective Cartan inertia of $E[p]$ have nontrivial cubic part at $2$. Then $p\equiv2\bmod3$. Put $L=3^{v_3(p+1)}$, let $\rho$ be a faithful character on the full $L$-primary projective rotation quotient, and choose $j\in\{1,-1\}$ so that $\Omega=\theta\rho^j$ is trivial at $2$. In the case $\Omega=1$ the same cubic fields already bound $p<8\,000\,000$. Below take $\Omega\ne1$. Its order is $L$.

For each prime $q\ge5$, $q\ne p$ with $v_qJ>0$ and $3\nmid v_qJ$, choose $w\mid q$ in $k$. Define
$$
 A_*=\prod_{\substack{q\ge5,\ q\ne p,\ v_qJ>0,\ 3\nmid v_qJ\\
                \theta|_{I_w}=\rho^j|_{I_w}}}q .
$$
Simultaneous inversion of the two character choices has no effect. For a split prime, changing $w$ inverts both characters and gives the same test. The sign $j$ is the one fixed at $2$ throughout. The following estimates concern this particular part of the numerator, even when the complementary part is arbitrarily large.

**Theorem.** For every $\epsilon>0$ and sufficiently large $p$ as above,
$$
\begin{aligned}
 J\in\mathbf Z&\quad\Longrightarrow\quad D^{5/4} A_*>p^{1-\epsilon},\\
 J\in\mathbf Q&\quad\Longrightarrow\quad
 A_*>\min\{p^{3/4-\epsilon}D^{-1/2},\,p^{1-\epsilon}D^{-5/4}\}.
\end{aligned}                                                     \tag{1}
$$
In particular the smaller threshold for arbitrary rational input is the first when $D\le p^{1/3}$ and the second when $D\ge p^{1/3}$. The integer estimate applies independently of the finite-place window. The inequality for rational input uses both that window and the complex place. No condition is imposed on the primes dividing the denominator.

## Ramification and the selected marked curve

Write $f_\Omega$ for the actual prime-to-$p$ ring-class conductor of $\Omega$, including $3$. Then $f_\Omega=3^a A_*$ with $a$ absolutely bounded. Indeed the original projective $p$ inertia of potentially multiplicative reduction is trivial. The inertia on two-division in that case is of order at most two, so there is no cubic part. At a potentially good $q\ge5$, $q\ne p$, the semistability defect is $12/\gcd(12,v_q\Delta_{\min})$. A factor of three is equivalent to $v_qJ>0$ with $3\nmid v_qJ$, since $v_qJ=3v_q c_4-v_q\Delta_{\min}$. In that case the order is three or six. Its three-part acts faithfully on $E[2]$ and $E[p]$ by prime-to-residue specialization and the pro-$2$, respectively pro-$p$, kernels of reduction. An inertia scalar of determinant one has order at most two. Thus the three-part survives in the projective rotation and is seen by its full character $\rho$. Both signs are unramified at $q$, and both local cubic inertia characters are nontrivial. Their product is nontrivial precisely when they agree, with ring-class exponent one. All remaining primes away from $2,3,p$ contribute nothing. The choice at $2$ killed the full character there. At $3$ the elliptic automorphism group has three-part of exponent three, so $\Omega$ kills the cubes of local units. The local fields have degree at most two and $1+3^c\mathcal O$ consists of cubes for an absolute $c$ by the local logarithm. These statements prove the conductor equality.

Use the connected full-determinant $2p$ curve $Y$ cut out by $\ker[(z,t)\mapsto z\rho(t)^j]$ on $A_3\times C_p$, where $C_p=\mathbf F_{p^2}^\times/\mathbf F_p^\times$. The original marked point is $P\in Y(H)$ for the field $H/k$ of $\Omega$. A generator $\sigma$ of $\operatorname{Gal}(H/k)$ acts by the same $L$-deck move $u$ as in the local marking. Write $\kappa=\rho^{\pm j}$ for the physical character on the $p$-line, with the two-marking chosen compatibly. The toric test on the definite algebra of discriminant $2$ uses the character $\upsilon=\Omega|_{k_p^\times/\mathbf Q_p^\times}$ at $p$. The source, the two characters and their specified coefficient embedding are those of the actual comparison. In particular $\kappa$ and $\upsilon$ need not be equal. At any pole the same-marking argument there already proves
$$
 \sqrt D f_\Omega\le p^{3/4-\epsilon}\quad\Longrightarrow\quad J\in\mathbf Z.
                                                               \tag{2}
$$
[R2079, including the original two-marked curve and the conductor in the finite-place assertion](R2079-the-full-two-division-conductor-window-with-original-rotation-cancellation.md).

## The archimedean estimate for this product

Write $S=\sqrt D f_\Omega$ and suppose $D^{5/4} f_\Omega\le p^{1-\epsilon}$. Set $R=p^{\epsilon/4}\sqrt D$. Then
$$
 R\ge p^{\epsilon/4},\qquad R/p\le p^{-c_\epsilon},\qquad
 S^2R^3/p^2\le p^{-5\epsilon/4}.
$$
In particular $4S^2R^2<p^2$ for large $p$. For primes $r\in[R/2,R]$ prime to $2pDf_\Omega$ form the ring-class columns of conductor $rf_\Omega$ using the same $\Omega$. The two horizontal terms when $r$ splits have sum $(\Omega(\mathfrak r)+\Omega(\bar{\mathfrak r}))w_{f_\Omega}$ and the vertical sum is a nonzero multiple of the new column. At inert $r$ all terms are vertical. Hence all these columns are in the Hecke span of the original toric vector. Primes excluded by the conductor remove $O(\log p)$ labels. No uniform least inert prime is needed.

For precision, average over the principal-series characters $\alpha$ of exact order $p-1$ in the fixed split-torus character group. The varying-$k$ Hurwitz lattice count gives the normalized squared Gram error
$$
 \mathbb E_\alpha |G^\alpha_{rs}-c_r{\bf1}_{r=s}|^2
       \ll p^{o(1)}(p^{-1}+S^2 R^2/p^2),\qquad c_r\asymp1.          \tag{3}
$$
The axes have norms $D f_\Omega^2r^2$ and there are $(Sr)p^{o(1)}$ in each column. Congruent axes up to sign coincide over $\mathbf Q$ under the displayed separation bound. A true reversal is excluded by the residue embedding of $k_2$ in the division algebra at $2$. In the off-diagonal sum the torus projector $e_\upsilon$ has coefficients of modulus $1/|C_p|$ for every order of $\upsilon$. Class phases $\Omega(\mathfrak a)$, independent of $\alpha$, have modulus one. Thus the fixed ternary-lattice pairing bound and Plancherel from the varying-field estimate apply unchanged for this specific $\Omega$. Summing (3) over the matrix, some single $\alpha$ has $k_0\gg R/\log p$ independent columns. There are at least $k_0$ distinct Hecke systems of this type with the specified nonzero toric period. They have rank zero in their paired $(\Omega,\Omega^{-1})$ components, by Nekovář as in R2079: the only quadratic subfield of $H$ is $k$, and the two individually Frobenius-stable distinct principal-series inertia characters exclude CM by $k$. [Varying-field column count and the Hecke formulas](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md).

Apply the joint Hecke and deck construction to this curve. With $m\ll p$ systems per type (the twist to level $O(p)$ and fixed nebentype), use the integral $p$-type center, the symmetric $L$-deck sum, and good $T_{t_i}$ for $t_i\le p^{O(1)}$. The real fields $F_{p-1}=\mathbf Q(\zeta_{p-1})^+$ and $F_L=\mathbf Q(\zeta_L)^+$ are linearly disjoint because $3\nmid p-1$. Take coefficient traces down from their compositum on **pairs** of Hecke and deck labels. The number of short-correspondence variables and the number of unwanted-slot equations both acquire the same factor $[F_{p-1}F_L:\mathbf Q]$. The pigeonhole estimate produces an integral correspondence $T$, nonzero on at least one surviving good pair and zero on every unwanted pair, with $\log(2+\|T\|)\ll (p/k_0)\log p$. This does not require the other powers of $\Omega$ to be relatively rank zero while $g$ stays fixed. With $Z=[(\deg j)P-j^*(\infty)]$, the equality $\sigma^v Z=u^v Z$ makes $TZ$ torsion. By Manin–Drinfeld $T[P-c]$ is torsion over $H\mathbf Q(\zeta_{2p})$ for the actual cusp $c$. [Joint integral Hecke and deck construction, especially its treatment of simultaneous coefficient embeddings](../notes/2026-12-07-the-full-three-primary-rotation-in-the-two-low-division-comparisons.md).

The torsion is killed by two Hecke factors of polynomial norm even for unbounded $D,L$. Put $N=2pD$, which is even, and use Linnik on the two distinct reduced classes $-1,N-1\bmod2N$. The resulting primes $l_1,l_2$ are polynomial in $p$, are prime to $2pD$, and have $\chi_k(l_i)=-1$. Thus each Frobenius in the odd dihedral field $H$ is a reflection, with square one; if $l_i$ ramifies in $H/k$, the residue degree is still at most two because the decomposition quotient is cyclic and the chosen lift outside the rotations has square one. Both primes act by $-1$ on $\zeta_{2p}$. Good reduction, the Eichler–Shimura relation with $\langle-1\rangle=1$, and prime-to-$l_i$ torsion specialization show that $T_{l_i}^2-(l_i+1)^2$ kills the prime-to-$l_i$ part of $T[P-c]$. The product kills the entire torsion and does not vanish on any cuspidal system, by Deligne. It adds $O(\log p)$ to the logarithmic norm.

At the actual cusp some conjugate of the chosen large-order $\alpha$, with $\kappa$ and the additive frequency fixed, has first Mellin coefficient of size $\gg\sqrt p$ by the conic exact-order second moment with the Kummer factor $\kappa([x+\tau])$. The field disjointness above permits this conjugation. In the finite two-line representation the first coefficient is a difference of unequal cubic unit roots. Therefore one surviving physical differential has nonzero original cusp integral for $0<|t|<p^{-C}$, with the uniform polynomial normalizations of the joint construction. Its complete source Jacobian has shortest nonzero period $\gg p^{-C}$ by the three-branch geometric degree bound, since the degree of this quotient of the fixed $2$-marking and full $p$-marking is $O(p^3)$. The Abel–Jacobi logarithm after the torsion-killing correspondence is an actual integral period. If $-\log|t|>C(1+p/k_0)\log p$, its norm would force it to vanish, contradicting that surviving differential. The cusp width is $2p$. Consequently the original absolute value satisfies
$$
                  1+\log^+|J|\ll p^2(\log p)^2/R.                  \tag{4}
$$
All constants in the complex cusp and period argument are uniform in $k$. Only the varying norm $Df_\Omega^2$, the conductor in the two small arithmetic progressions, and the CM height lower bound involve $k$.

For integral $J$, R2065 gives $1+h(J)\gg p^2/(\sqrt D\log^2(2D))$. Equation (4) with $R=p^{\epsilon/4}\sqrt D$ contradicts this for large $p$. Hence $D^{5/4} f_\Omega>p^{1-\epsilon}$ whenever $J$ is integral. Apply (2) to arbitrary rational $J$ and absorb the bounded power of three in $f_\Omega$ by first slightly reducing $\epsilon$. This proves (1). [R2065(2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).

The two quadratic-sign rows of R1947 do not apply in this common-field inert-dyadic situation. The sign $\delta=\varepsilon_K$ is odd of odd conductor, while $\delta\varepsilon_K=1$ is even of odd conductor. R1318(AS.1) assumes $K\not\subset k(i)$. For integral noncubes, the conductor bound of R2042 constrains the product of **all** active numerator primes. Here primes with $\theta|_{I_w}=\rho^{-j}|_{I_w}$ can contribute to that older product without contributing to $A_*$. R2079's absolute exclusion was expressed in the conductor of $\theta$ alone after applying (2). Formula (1) supplies the quantitative obstruction for the relative, dyadically selected product itself.