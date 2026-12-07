# R2111：原二次同源的三次域秩增长与三阶中心零

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（台北）。令 \(E/\mathbf Q\) 无 CM，\(p>37\) 是其真实非裂 Cartan 正规化子异常素数，\(J=j(E)>1728\) 非整，且原三枚非零二挠点的作用为 \(S_3\)。设 \(H=\mathbf Q(E[2])\)，\(F\) 是其中任一二挠点的三次定义域，\(W\) 是这个真实 \(S_3\) 的标准表示。\(H\) 和 \(F\) 均全实。允许原 \(K\)、\(\operatorname{disc}F\)、\(p\) 在 \(F\) 中的分歧全部变化。

对充分大的 \(p\)，存在 \(\gg p^{1/3}\) 个不同的非有序偶主系列型 \(\{\alpha,\alpha^{-1}\}\)，\(\operatorname{ord}\alpha>4\)，使该型**每个**准确级 \(p^2\)、平凡中心、归一化权二系统 \(g\) 都满足
\[
 \operatorname{rank}A_g(F)>\operatorname{rank}A_g(\mathbf Q),
 \qquad \operatorname{ord}_{s=1}L(g/F,s)\ge3 .
\]
每型另有 \(\gg p^{1/3}/\log p\) 个复系统满足
\[
 L'(g,1)\ne0,\qquad
 \operatorname{ord}_{s=1}L(g\otimes W,s)\ge2.
\]
不同系数嵌入按不同复系统计；全部活型的三阶零系统数 \(\gg p^{4/3}\)，上述导数非零系统的总数 \(\gg p^{2/3}/\log p\)。这里使用既有的型维数与单奇偶支撑引理，不另登记为新结果。

写 \(\delta=\operatorname{sgn}(H/\mathbf Q)\)，这是实二次角色。对上面每个活系统，仍在同一原 \(F,H\) 上有
\[
 L(g\otimes W,1)\ne0
 \ \Longrightarrow\
 L'(g,1)=L'(g\otimes\delta,1)=0,
 \qquad
 \operatorname{ord}_{s=1}L(g/H,s)\ge6 .
\]
这些是同一原异常点迫出的必要零性。正文不给任意原 \(F,p\) 上所需的指定共同非零，也不把秩或零阶下界当作全题绝对排除。

## 原点、主源与根审

初始冻结源 `3268a8accd6c16026862db5c2eae36f22db19057` / blob `25d51450b3a20ac9974f2651d7de1b92c387ecd0`；同一原稿增补实二次互通后，最终 `60cad2ba708eb794b62e1dee1353934ac6b3ba07` / blob `25e5f8a0fe2026c475b9f4a183d21d7c4ff23512`，见[原三次域完整稿](../notes/2026-12-07-rank-three-over-the-original-totally-real-cubic-two-division-field.md)。root 全文读取并独核；正式文本把原秩一长链替换为已直接核验的 Zhang ThA，并澄清三次基变换引用的好 Euler 因子定义，数学结论不加强假设。

原三点不是另外假定的有理点：对每个真实二核 \(L\)，取 \(E/L\) 并由原二次同源运输同一个 \(p\) 标记，得到 \(X_{\rm ns}^+(p)(H)\) 上的点。原极点的两条横向核在相同尖点和相同标架下有参数 \(t,-t\)。因此同型任何归一化 \(g\) 的差点对数首项，都是同一个有限 Bessel 和乘 \(2t\)，高阶项严格较深。按原 \(q\) 的同一剩余域应用 R2074 的偶支撑界，产生实际非零差点；没有把一个型的非零分配给另一个 \(g\)，也没有除可能带 \(q\)-分母的 Hecke congruence ideal。

[Zhang 原刊 ThA p.28](https://arxiv.org/pdf/math/0101269#page=2) 已由 root 直接读，其“任意具有这些好 Euler 因子的阿贝尔簇”版本正可作用于 \(A_g/\mathbf Q\) 与 \(A_g/F\)。[Mao–Rallis Th1 p.172](https://doi.org/10.4153/CJM-2000-008-9) 也已根直接读：其三次基变换定义在几乎所有有限处匹配，不把原刊说成全处定义。这里的有限坏因子在中心不为零或无穷，不改变中心零阶；Tate 系统与好处 Chebotarev 给所需同一个 \(A_g/F\)。三次域阶数奇，无需额外 Steinberg 处。

系数域相等是秩比较的必要条件，不能省略。两系统在 \(G_F\) 同构时，限制到正规 \(G_H\) 的 intertwiner 是一条线，给一个在 \(G_F\) 上平凡的全局角色；三阶非正规域的各共轭稳定群在 \(S_3\) 中生成全群，所以角色平凡。\(G_H\) 上绝对不可约可由非 CM 新形式的开像定理，或 Clifford 理论直接看出：否则给二次诱导，或有限射影像；前者是被本地高阶主系列排除的 CM，后者与权二的不同 Hodge–Tate 权矛盾。

根审还逐项核了单位规范下有限处 \(\mu\oplus\mu^{-1}\) 与 \(W\) 的张量号，包括 \(p\mid\operatorname{disc}F\)；原 \(W\) 的实二次行列式使张量总号为正。对 \(g\delta\) 同样全处按逆角色对计算，不能套要求导子互素的简化公式。\(W\delta=W\) 把同一真实秩增长传给二次扭；六次正规域的分解 \(1+\delta+2W\) 随即给 \(\ge6\)，不要求另一个物理首槽。

前置[八线稿](../notes/2026-12-07-the-first-octahedral-escape-at-eight-and-positive-central-values-at-a-genuine-pole.md)冻结 bf0e41d7/blob5ace0aa2、[单因子稿](../notes/2026-12-07-a-single-octahedral-central-zero-and-order-three-over-the-original-quartic-field.md)冻结666bdc8a/blobe648aa2b均已根全文读取，固定首槽与 prime-power Petersson 计算直接核。其另一个八线 \(S_4\) 的 BSV 秩桥不用于本三次域的 Zhang 证明；相应八线独立正式登记待准确主源继续审，不与这里的 \(S_3\) 混合。

## The two transverse two-isogenies and analytic rank three over the original totally real cubic field

Let $E/\mathbf Q$ be a non-CM elliptic curve with a nonsurjective prime $p>37$, let $J=j(E)>1728$ be nonintegral, and suppose that the Galois action on its three nonzero two-torsion points is $S_3$. Let $H=\mathbf Q(E[2])$, $F$ the field of any one of these points and $W$ the standard representation of $\operatorname{Gal}(H/\mathbf Q)$. The positive sign of $J-1728$ makes $H$ totally real. The Cartan field at $p$ can be arbitrary. No upper bound or local coprimality hypothesis on $\operatorname{disc}F$ is used here.

For all sufficiently large $p$ there are $\gg p^{1/3}$ distinct unordered even pairs $\{\alpha,\alpha^{-1}\}$ of characters of $\mathbf F_p^\times$ of order greater than four with the following properties.

* For every normalized weight-two newform $g$ of level $p^2$, trivial nebentypus and principal-series inertia $\{\alpha,\alpha^{-1}\}$, the modular abelian variety $A_g$ has strictly larger Mordell–Weil rank over $F$ than over $\mathbf Q$. Every one of these $g$ has $\operatorname{ord}_{s=1}L(g/F,s)\ge3$. The number of distinct complex systems with this cubic-field third-order zero is $\gg p^{4/3}$, by the dimension formula $\dim S_2(\Gamma_0(p),\alpha^2)=p/12+O(1)$ for an even primitive character at prime level (the cusp and elliptic corrections are bounded).
* In each such pair there are $\gg p^{1/3}/\log p$ distinct normalized complex eigenforms $g$ satisfying
$$
 L'(g,1)\ne0,\qquad
 \operatorname{ord}_{s=1} L(g\otimes W,s)\ge2,\qquad
 \operatorname{ord}_{s=1} L(g/F,s)\ge3.
$$
The constants are absolute. Conjugate eigenforms count as distinct complex systems. The field $F$ in every formula is the original cubic field, including when it ramifies at $p$.

### The three points on the Cartan curve

For each of the three cyclic two-kernels $L$, take the point $P_L$ of $X_{\rm ns}^+(p)$ corresponding to $E/L$ with its $p$-mark transported by the isogeny. This gives a Galois-equivariant map on formal sums of the three kernels, with degree-zero sums landing in the Jacobian over $H$. On the full arithmetic $p$-level the Cartan-fixed line of the genuine principal series $V_\alpha$ has normalizer-reflection eigenvalue $\alpha(-1)$. Even $\alpha$ therefore give the actual factor on the plus curve. The factor belongs, over $\mathbf Q$ up to isogeny, to the normalized $p^2$ new system $g$, using the same arithmetic Cartan correspondence as in R1932 and R2071. No choice of $p$-orientation over $H$ is required on this quotient.

Fix any denominator prime $q$ of $J$. Its true Tate parameter $Q$ satisfies $q\ge2p-1>p+1$ and $p\mid v_q(Q)$. In a fixed completion choose the Tate frame and a $2p$th root of $Q$. The two transverse two-kernels give target Tate parameters $Q_b=(-1)^b Q^{1/2}$, $b=0,1$. Their full $p$-cusp parameters can be taken as $t_b=(-1)^b Q^{1/(2p)}$, since $t_b^p=Q_b$ and $t_b^2=Q^{1/p}$. Thus they have the same cusp and the same transported $p$-frame, with the fixed diagonal change by $2$. The leading term for the difference $P_{L_0}-P_{L_1}$ has multiplier $2$.

For precision, on the differential corresponding to $g$ take the full-level normalized form with $a_1(g)=1$ and the actual Cartan-fixed vector of $V_\alpha$. In a common frame the first Whittaker coefficient, up to a $q$-unit, is
$$
 S_\alpha=\sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d)\,\zeta_p^{a x},\qquad
 (d/p)=-1,\quad a\in\mathbf F_p^\times .
$$
The same $d,a,\zeta_p$, with the same residue algebraic closure at $q$, work for all forms and types. This is the untwisted Cartan vector of R2071 and the eight-line computation, with the two-kernel factor $2$ just calculated. The finite representation denominators divide the finite group order and the primitive Gauss normalization has only $p$ in its norm. These are all $q$-units. Each later integral term has absolute valuation at least $n v_q(t_0)-v_q(n)$, larger than $v_q(t_0)$ for $n\ge2$ because $v_q(t_0)\ge1/2$. A nonzero reduction of $S_\alpha$ therefore gives a nonzero logarithm after projection to $A_g$. This uses the differential in the characteristic-zero eigenspace with its normalized expansion, without dividing by a congruence ideal in a reduction of the Hecke algebra. The restriction-to-even-characters support bound in R2074, applied to $v\mapsto\sum_{x^2=d+v}\zeta_p^{ax}$ in this very residue field, gives $\gg p^{1/3}$ such characters. Discarding orders at most four and identifying inverse pairs preserves the lower bound. The rational augmentation representation on the three kernels is $W$. A nonzero Galois-equivariant map from this irreducible representation into $A_g(H)\otimes\mathbf Q$ is injective. Its fixed line under the stabilizer of one kernel is an $F$-rational direction independent of $A_g(\mathbf Q)$. Equivalently extend coefficients by the Hecke field $K_g$ and use absolute irreducibility of $W$.

### A derivative moment in every even principal type

Fix an even $\alpha$ of order greater than four. Twisting the forms $h$ in $S_2(\Gamma_0(p),\alpha^2)$ by $\bar\alpha$ gives the desired forms $g$. At level $p$ the primitive nebentypus makes the whole space new. At $p$ the unitary Weil representation for $g$ is a direct sum $\mu\oplus\mu^{-1}$ of conductor-one characters, so the local sign is $\mu(-1)=\alpha(-1)=1$ and the Euler factor is one. The archimedean sign is $-1$. Mellin splitting of the weight-two newform at $1/p$ gives the exact identity for sign $-1$
$$
 L'(g,1)=2\sum_{n\ge1}\frac{\bar\alpha(n)a_n(h)}n E_1(2\pi n/p),\qquad
 E_1(x)=\int_x^\infty e^{-u}\frac{du}{u}.
$$
Indeed the integrand over the upper half has derivative weight $2\log(py)$ at the center. Integration by parts gives $E_1(2\pi n/p)/(2\pi n)$ for the $n$th exponential with this logarithm before the factor two. The derivatives of the completion prefactors multiply $L(g,1)=0$.

Write $\lambda_m(g)=a_m(g)/\sqrt m$ and $w_h=(4\pi\langle h,h\rangle)^{-1}$. For $m=1,rs,r^2$ where $r,s$ are distinct primes away from $p$,
$$
 D_m=\sum_h w_h\lambda_m(g)L'(g,1)
     =\frac{2}{\sqrt m}E_1(2\pi m/p)+O(\sqrt{m/p}).
$$
The diagonal phases cancel since $\lambda_m(g)$ is real. The primitive squarefree-nebentypus Petersson bound is $|S_{\alpha^2}(m,n;c)|\ll\tau(c)c^{1/2}(m,c)^{1/2}$, including $p^v\parallel c$ and $(m,p)=1$. At $v=1$ the Kummer–Kloosterman sum has bounded conductor. At $v\ge2$ the primitive-mod-$p$ character is constant on principal units and the two simple stationary points give the usual bound, with no solutions when $p\mid n$. See the full prime-power calculation in the eight-line moment reference below. With $|J_1(x)|\ll x$ the error is
$$
 \ll\sqrt m\sum_{n\ge1}E_1(2\pi n/p)
           \sum_{p\mid c}\frac{\tau(c)(m,c)^{1/2}}{c^{3/2}}.
$$
The first sum is at most $p/(2\pi)$ from $\int_0^\infty E_1(x)dx=1$ and monotonicity. The second is $\ll p^{-3/2}\sum_{d\mid m}\tau(d)/d\ll p^{-3/2}$ for the indicated $m$.

Put $R=p^{1/3}$ and take the $k\asymp R/\log p$ primes in $[R/2,R]$. The real symmetric matrix $M_{rs}=\sum_h w_hL'(g,1)\lambda_r(g)\lambda_s(g)$ is $D_{rs}+\mathbf1_{r=s}D_1$ by the Hecke relation. Every diagonal is $2\log p+O(1+\log(p)/R+R/\sqrt p)$; each off-diagonal is $O(\log(p)/R+R/\sqrt p)$. Hence $|\operatorname{tr}M|\gg k\log p$ and $\|M\|_{\rm HS}^2\ll k\log^2p$. The trace/rank inequality gives $\operatorname{rank}M\gg k$. Since each form contributes at most a rank-one matrix, this yields the claimed nonvanishing for $L'(g,1)$, independently of $F$.

### Exact signs and the cubic-field rank comparison

At every finite place $v$ the local parameter of $g$ is $\mu_v\oplus\mu_v^{-1}$ in unitary normalization. Away from $p$ the two characters are unramified. Using the orthogonality of $W$, the tensor has the form $U\oplus U^\vee$ with $U=\mu_v\otimes W_v$. Its local sign is $\det U(-1)=\det W_v(-1)$ since $\mu_v(-1)^2=1$. This computation also holds when $v=p$ ramifies in $F$. The real place has $W(c)=1$ as a matrix, so its factor is the product of two signs $-1$. The determinant of $W$ is the character of the real quadratic resolvent, whose product on $-1$ at the finite places is one. The global tensor sign is therefore $+1$. Its $L$-function is entire by dihedral Artin automorphy and Rankin–Selberg theory: a finite-image dihedral representation cannot be dual to the weight-two holomorphic representation.

Consider any form in an active type. If $L'(g,1)=0$, then $L(g,s)$ has order at least three by its negative sign and the tensor factor is entire. Artin formalism immediately gives the claimed cubic order in this case. It remains to consider $L'(g,1)\ne0$. Suppose also that $L(g\otimes W,1)\ne0$. Let $g_F$ be its cubic base change. The automorphy for a nonnormal cubic extension is Mao–Rallis, Theorem 1. In Galois terms the compatible system is the restriction to $G_F$, by unramified local compatibility and Chebotarev. The definition in Mao–Rallis matches almost all finite Euler factors. At the omitted finite places the weight-two factors are nonzero and finite at the center, so they do not change any order used below; one may equivalently use the compatible Galois systems and their local factors. Artin formalism gives
$$
 L(g_F,s)=L(g,s)L(g\otimes W,s).
$$
In particular $g_F$ has a simple central zero. The forms under discussion are non-CM: the only possible quadratic CM field is unramified outside $p$ and must be ramified at $p$ (there is no quadratic field unramified at every finite place). For an induced parameter from this ramified quadratic to be reducible at $p$, its two characters differ by the inducing quadratic character. Therefore $\alpha^2$ would have order at most two. Our order restriction excludes this. The non-CM compatible representations remain absolutely irreducible on the Galois closure $H$, by the open-image theorem for newforms. Thus the base change is cuspidal. Its weight is parallel two and its central character is trivial.

For completeness, the Hecke fields before and after this nonnormal cubic base change are the same. If an embedding fixes the restricted Hecke eigenvalues, the two corresponding $\ell$-adic systems are isomorphic on $G_F$. Their intertwining space on the normal subgroup $G_H$ is a line by absolute irreducibility. Conjugation on this line gives a character of $G_{\mathbf Q}$ trivial on $G_F$ because a $G_F$-intertwiner exists. The normal closure of $G_F$ in $G_{\mathbf Q}$ is the whole group: the conjugates of a transposition generate $S_3$. The systems agree globally. Conversely the restricted traces at all good places belong to $K_g$ by the usual recurrence at unramified primes and strong multiplicity one. This proves $K_{g_F}=K_g$. The GL2-type variety furnished by the rank-one Hilbert argument below is consequently $F$-isogenous to $A_g\otimes F$ by Faltings and equality of their full Tate modules after summing all coefficient embeddings.

Here is a direct rank-one input in precisely the fields used. [S.-W. Zhang, *Heights of Heegner points on Shimura curves*, Annals of Mathematics 153 (2001), Theorem A, p. 28](https://arxiv.org/pdf/math/0101269#page=2) applies to a parallel-weight-two Hilbert newform with trivial central character when the base field has odd degree. Under central order at most one, it gives rank equal to that order times the degree of its Hecke field, for any abelian variety with the prescribed good Euler factors. Both $\mathbf Q$ and the original totally real cubic $F$ have odd degree. Thus, if $L'(g,1)\ne0$ and $L(g\otimes W,1)\ne0$, this theorem applies directly to $A_g/\mathbf Q$ and $(A_g)_F/F$. The equality $K_{g_F}=K_g$ just proved makes both ranks equal to $[K_g:\mathbf Q]$, contradicting the rank growth from the same two-kernel difference. Therefore $L(g\otimes W,1)=0$. Its positive sign gives order at least two, and the cubic factorization gives order at least three. This direct use does not require a separate additional quadratic-twist nonvanishing hypothesis.

This is a necessary condition on a single exceptional prime and its own totally real two-division cubic field. A single simultaneous nonzero $L'(g,1)L(g\otimes W,1)$ in an active type would exclude the original point. The first moment proves nonvanishing of its derivative factor and leaves the specified Rankin factor to be detected.

[The eight-line finite-type differential and its Tate normalization](../notes/2026-12-07-the-first-octahedral-escape-at-eight-and-positive-central-values-at-a-genuine-pole.md) · [The weight-two Petersson normalization and the prime-power bounds](../notes/2026-12-07-a-single-octahedral-central-zero-and-order-three-over-the-original-quartic-field.md) · [Mao and Rallis, Cubic Base Change for GL(2), Theorem 1](https://doi.org/10.4153/CJM-2000-008-9) · [Nekovář, Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two, §§2.10.2–2.10.4](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=38) · [Friedberg and Hoffstein, Nonvanishing theorems for automorphic L-functions on GL(2), Theorem B](https://annals.math.princeton.edu/1995/142-2/p04).

### The real quadratic resolvent and the full splitting field

Retain the same original curve, its cubic field $F$, its sextic splitting field $H$, an active even type, and an individual system $g$ of that type. Put $k=\mathbf Q(\sqrt{\operatorname{disc} F})$ and let $\delta$ be the nontrivial character of $k/\mathbf Q$. Write $g^*=g\otimes\delta$ for the primitive quadratic twist. Then
$$
 L(g\otimes W,1)\ne0
 \quad\Longrightarrow\quad
 L'(g,1)=L'(g^*,1)=0.
$$
Every such $g$ satisfies
$$
 \operatorname{ord}_{s=1}L(g/H,s)\ge6.
$$

Indeed, $\operatorname{Gal}(H/\mathbf Q)=S_3$ and $W\otimes\delta\simeq W$ by the character table. Over $H$, the quadratic twist $A_g^\delta$ identifies with $A_g$ and its Mordell–Weil space carries the original action multiplied by $\delta$. The rational augmentation from the three original points therefore supplies a copy of $W$ also in $A_g^\delta(H)\otimes\mathbf Q$. Its subspace fixed by the transposition defining $F$ is one-dimensional, and its subspace fixed by $S_3$ is zero. Consequently
$$
 \operatorname{rank} A_g^\delta(F)>\operatorname{rank} A_g^\delta(\mathbf Q).
$$
The primitive twist has the same Hecke field as $g$, since $\delta$ takes rational values and twisting back recovers $g$. Away from their bad primes the Euler factors of $A_g^\delta$ are the products for the coefficient conjugates of $g^*$. In particular Zhang's Theorem A applies directly to this variety over $\mathbf Q$ and its base change to $F$ under its analytic hypothesis. The argument for coefficient fields over $F$ in the preceding section applies to the twist as well.

At every finite place in unitary normalization the two characters for $g^*$ are $\mu_v\delta_v$ and $(\mu_v\delta_v)^{-1}$. Relative to $g$ the sign of this pair is multiplied by $\delta_v(-1)$, even when both characters ramify. Their product over the finite places is one since $k$ is real. At infinity the twist is trivial. Thus $w(g^*)=w(g)=-1$, independently of $p\mid\operatorname{disc}k$. The shared Rankin factor has root number $+1$. If its value is nonzero and $L'(g^*,1)\ne0$, Artin factorization gives a simple zero for $L(g^*/F,s)$. Zhang's Theorem A gives equal ranks over $\mathbf Q$ and $F$, contrary to the strict inequality just proved. The preceding cubic argument gives the same implication for $g$.

Finally the regular representation of $S_3$ is $1\oplus\delta\oplus W^{\oplus2}$. Write $r,r^*,s_W$ for the three central orders of $g,g^*,g\otimes W$. Here $r$ and $r^*$ are positive odd integers, and $s_W$ is a nonnegative even integer. If $s_W=0$, then $r,r^*\ge3$. If $s_W\ge2$, then $r+r^*+2s_W\ge 1+1+4$. This proves the unconditional bound for $L(g/H,s)$ in both cases. It supplies two derivative tests for the same Rankin factor. The existence of an active $g$ for which that factor and one derivative are simultaneously nonzero remains open.

[Mao and Rallis, *Cubic Base Change for GL(2)*, Theorem 1, p. 172](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5049F4E78E15635E58E158F1CF1C93FC/S0008414X00008798a.pdf) · [S.-W. Zhang, *Heights of Heegner points on Shimura curves*, Theorem A, p. 28](https://arxiv.org/pdf/math/0101269#page=2).



## 4. 应用补充：完整分母、全高度与所有原型的反向二择

本节允许原 \(J\) 的任意实符号、任意分母，保留原三非零二挠点构成 \(S_3\) 集；不再要求 \(J>1728\)。仍用同一原 \(F=\mathbf Q(P[2])\) 和每个偶主系列 \(\alpha\)，\(d=\operatorname{ord}\alpha>4\)。

存在**只由 \(p,d\) 算出的正整数** \(C_{p,d}\)。若该型哪怕一个真实有理因子 \(A_g\) 在 \(F\) 上不增秩，或更弱地它的三个原二次同源邻点之差全为挠，则
\[
 n^{1/p}\mid C_{p,d},\qquad C_{p,d}\le p^{(p-1)/4},
 \qquad h(J)\ll p^2\log p.
\]
最后的常数绝对有效，原二挠域判别式、Cartan 域、分母集合均不入。整数明确定义为
\[
 C_{p,d}=\operatorname{content}_{\mathcal O_{\mathbf Q(\mu_d)}}
 \left(N_{\mathbf Q(\mu_d)\mathbf Q(\zeta_p)^+/\mathbf Q(\mu_d)}
 \sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d_0)\zeta_p^x\right),
 \qquad (d_0/p)=-1;
\]
这里 content 是最大正有理整数公因子，可在整基中算出；更换 \(d_0\) 或同阶 \(\alpha\) 不变。

反之 \(n>p^{p(p-1)/4}\)，或 \(h(J)>Cp^2\log p\)，使**全部**偶高阶 PS 型的每个系统在同一真实 \(F\) 增秩。特别非整点若该 \(p\) 真达到深度二，或另有一个更大的异常素数，已满足显式分母阈值。当 \(J>1728\) 时，前文同一秩桥遂给 \(\gg p^2\) 个三次基变换三阶零；其中 \(\gg p^{4/3}/\log p\) 个有导数非零及指定 \(W\) 因子双零。一般有理点仍可能处于全增秩一侧，不能反过来假定有缺失系统。

### 4.1 根审与同一位置的精度

初版源 `99fce0524b1a6e911600cb9b7e30322712fef1b2` / blob `5c21699a5ce63ec71501e0b5619482138ee95ae3`；加固定频率二阶均值后，最终 `ff7fb6be21544261244f1cc6cbbf9687a34598b8` / blob `52436c56ab541f37888cfb7315f799f3d256a723`，见[完整分母与高度原稿](../notes/2026-12-07-the-entire-denominator-and-height-from-one-original-two-neighbor-packet.md)。root 两版全文直接读取、独核；height 全文独核，global 独核真实二核及完整局地深度。

有限处的关键是同一 \(t,-t\) 的偶次项全部消去，尾从三次开始，所以零对数迫
\[
 v_q S_\alpha(a)\ge v_q(n)/p,
\]
而非只在 \(q\) 处有一阶零。对**同一个有理 \(A_g\)** 的所有系数嵌入 \(\alpha^u\)，固定相同物理 \(a\)、相同 \(q\) 位。先作 \(\zeta_p\) 范数，再以这些 \(u\) 检查 \(\mathbf Q(\mu_d)\) 在 \(q\) 上所有位，才得到整 \(n^{1/p}\) 的 content 整除。未选有利的剩余域共轭来代替原点。

精确 Parseval 中 \(S_\alpha(0)\) 是一个绝对值 \(\sqrt p\) 的 Jacobi 和。因此非零频率的均方恰 \(p\)，按 \(a,-a\) 成对后的几何均值给 \(p^{(p-1)/4}\)。该界无需原曲线的任何额外数据。

复处 root 直接重读并核对 [R1928](R1928-one-torsion-projection-full-j-height.md)（blob bdc9e05c3f3a55f1d9c1d401b31de243c8479f68）和 [R1947 §3](R1947-short-integral-hecke-operators-and-near-linear-original-height.md)（blob a270ccd8c2acbbded80f0fb6da1834583db72e45）的整对应/全 Jacobian 周期论证。这里只将原有限表示换为三二核的增广表示 \(W\)。挠点在 \(H\) 上，不能沿用只对二次域的平方 Frobenius 消子：此处实用 \(D_6(T_\ell;\ell)-1-\ell^6\)，取 \(\ell=5,7\) 的乘积同时杀全部挠，再在**整个** Jacobian 周期格中用同一短路径。这不为单个全纯微分假设离散周期群。

R1947 式(2)已对原始最大阶型证明同一固定频率的 conic/Kloosterman 二阶矩；本节不重复登记该计算。新增的是每个大阶 \(d\) 的归一 Ramanujan 误差、真实三核的 \(b_\alpha\) 计数以及原 \(D_K\) 的消费者。末节均值补充固定实际复频率 \(a\)，精确化二次 Gauss 展开为两个参数皆非零的 Kloosterman 和。若 \(d\ge8\sqrt p\,2^{\omega(d)}\)，令 \(b_\alpha\) 为该型中原三邻差全挠的复系统数，则
\[
 b_\alpha(1+\log^+|J|)\ll p^2\log(2p).
\]
它仍只计同一原增广映射。原 \(J\) 整（或复高占全高固定正比例）时，已登主 CM 周期界给 \(b_\alpha\ll\sqrt D\log^2(2D)\log(2p)\)，\(D=|\operatorname{disc}K|\)。故 \(D\le p^{2-\delta}\) 时全部约 \(p^2\) 系统只有 \(o_\delta(p^2)\) 个不增秩；在 \(J>1728,\ D\le p^{2/3-\delta}\) 的同一范围内还有 \(\gg p^{4/3}/\log p\) 个指定 \(W\) 因子双零。这使用原 \(K\) 的既有高度下界，不能把 \(D\) 换成真实二挠符号域的判别式，也不能删除整性/复高占比条件。

### A full-height bound or rank growth in every even principal series over the original cubic field

Let \(E/\mathbf Q\) be non-CM with an exceptional nonsplit normalizer at \(p>37\). Write \(J=j(E)=m/n\) in lowest terms with \(n>0\), \(H=\mathbf Q(E[2])\), and let \(F\) be the field of a nonzero point of \(E[2]\). Assume the three nonzero points form a transitive \(S_3\)-set. The quadratic Cartan field at \(p\), the signature of \(F\), all its ramified primes and the denominator of \(J\) may vary. For every even character \(\alpha\) of \(\mathbf F_p^\times\) of order \(d>4\), take any normalized weight-two new system \(g\) of conductor \(p^2\), trivial character, and principal-series inertial pair \(\{\alpha,\alpha^{-1}\}\). Denote its modular quotient by \(A_g\).

**Theorem.** There is a positive integer \(C_{p,d}\) computable from \(p,d\) alone. If even one such \(g\) satisfies \(\operatorname{rank}A_g(F)=\operatorname{rank}A_g(\mathbf Q)\), then
\[
 n^{1/p}\mid C_{p,d},\qquad C_{p,d}\le p^{(p-1)/4},\qquad
 \log^+|J|\ll p^2\log p,\qquad h(J)\ll p^2\log p .                 \tag{1}
\]
The constants are absolute and effective. The same implication holds under the weaker hypothesis that the three transported two-isogeny neighbors have pairwise torsion difference in \(A_g\).

Consequently if \(h(J)>Cp^2\log p\) for an absolute \(C\), **every** even principal system as above has new Mordell–Weil rank over this one \(F\). The same conclusion holds under the explicit finite-place inequality \(n>p^{p(p-1)/4}\). For \(J>1728\) these alternatives imply \(\operatorname{ord}_{s=1}L(g/F,s)\ge3\) for each of the \(\gg p^2\) complex systems in all these types, for sufficiently large \(p\). At least \(\gg p^{4/3}/\log p\) of them have \(L'(g,1)\ne0\) and \(\operatorname{ord}_{s=1}L(g\otimes{\rm Std}_H,s)\ge2\). All statements use one original curve. A nonintegral original point of true depth at least two at \(p\), or with a second exceptional prime greater than \(p\), satisfies the explicit finite-place inequality.

#### The same two neighbors and one integral differential

Write \(Y=X_{\rm ns}^+(p)\). For each two-kernel \(L\subset E\), put \(P_L=(E/L,\text{transported }p\text{-mark})\in Y(H)\). The differences define a rational Galois-equivariant map from the augmentation representation of the three letters to \(A_g(H)_{\mathbf Q}\). This irreducible representation has a one-dimensional fixed space under the subgroup fixing \(F\) and no fixed space under \(S_3\). A rank equality in (1) therefore makes every difference torsion. This applies to all embeddings of the coefficient field of the same rational quotient.

At each \(q\mid n\), Zywina's denominator theorem gives \(p\mid v_q(n)\), \(q\equiv\pm1\bmod p\), and \(q\ge2p-1\). Let \(Q\) be the local Tate parameter for \(J\). The two transverse neighbors at this place have the same marked cusp and coordinates \(t,-t\) on \(Y\), with \(t^{2p}=Q\) and \(s=v_q(t)=v_q(n)/(2p)\ge1/2\). Indeed their Tate parameters are \(Q^{1/2},-Q^{1/2}\); taking the indicated \(p\)-th roots keeps the transported diagonal two-isogeny frame. The identical choice works in the complex Tate uniformization at any sufficiently large \(|J|\). The pair can vary from place to place, and torsion holds for all three differences. [Two transverse neighbors and their full marking](../notes/2026-12-07-rank-three-over-the-original-totally-real-cubic-two-division-field.md).

Fix a nonsquare \(d_0\in\mathbf F_p^\times\) and a primitive \(\zeta_p\). Set
\[
 S_\alpha(a)=\sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d_0)\zeta_p^{a x},\qquad a\ne0 .
\]
In each common cusp frame the normalized Cartan differential has first coefficient \(S_\alpha(a)\) up to a \(q\)-unit. A different nonsquare is \(c^2d_0\); changing \(x\) by \(c\) only changes \(a\) and a root of unity. For clarity, in the finite induced model the Cartan vector has affine entries \(\alpha^{-1}(x^2-d_0)\). Its pairing with the integral nontrivial unipotent vector \(w_\psi=\sum_x\psi(-x)e_x\) is the displayed sum up to orientation. Identify this vector with the unipotent projection of the full-level form normalized at that cusp with first coefficient one. The unipotent eigenspace has dimension one, so the resulting invariant form has first coefficient \(S_\alpha(a)/p\) up to the unit marking phases. Integrality of this choice follows also by reconstructing the Cartan vector \(v\) as
\[
 \frac{\dim V_\alpha}{|G|\|w_\psi\|^2}\sum_{b\in G}
    \langle v,bw_\psi\rangle\,bw_\psi,\qquad G=\mathrm{PGL}_2(\mathbf F_p).
\]
The pairings are algebraic integers, \(\|w_\psi\|^2=p\), and these denominators are prime to \(q\). The full-level slash translates have integral expansions away from \(p\), allowing the standard determinant transport between components. Thus higher coefficients are \(q\)-integral, and all complex coefficient embeddings on the circle of radius \(1/2\) satisfy the \(p^{O(1)}\) bound of R1928 §6. These statements concern a characteristic-zero differential in one new summand; there is no division by a Hecke congruence ideal at \(q\).

#### A single integer for the entire denominator

For a torsion difference the local Abelian logarithm vanishes. Subtract the two primitives in the same cusp disk. The term of degree \(k\) has multiplier \(1-(-1)^k\), so after the linear term only odd \(k\ge3\) remain. For \(q\mid k\) one has \((k-3)s\ge v_q(k)\), since \(s\ge1/2\) and \(q\ge2p-1\); for \(q\nmid k\) this is automatic. Every term of the remaining integral has valuation at least \(3s\). Hence
\[
 v_q(S_\alpha(a))\ge 2s=v_q(n)/p .                                  \tag{2}
\]
For the same \(q\), the same \(a\) and the same extension of its valuation, (2) holds for every \(\alpha^u\), \(u\in(\mathbf Z/d)^\times\). Indeed the rational quotient is the full Hecke orbit. One can extend \(u\) on \(\mu_d\) fixing \(\zeta_p\), because \(p\nmid d\), and apply the differential calculation to the conjugate system on the original marked points.

Let \(L_d=\mathbf Q(\mu_d)\), \(L=L_d\mathbf Q(\zeta_p)^+\). Reflection \(x\mapsto-x\) gives \(S_\alpha(-a)=S_\alpha(a)\), so \(S_\alpha(1)\in\mathcal O_L\). It is nonzero: \(\Phi_p\) is irreducible over \(L_d\), and the coefficients of \(\sum_x\alpha^{-1}(x^2-d_0)X^x\) (using \(0\le x<p\)) are not constant. The \((p+1)/2\) distinct nonzero values of \(x^2-d_0\) cannot lie in a single coset of the kernel of \(\alpha\). Define
\[
 B_{p,\alpha}=N_{L/L_d}S_\alpha(1)
   =\prod_{a\in\mathbf F_p^\times/\{\pm1\}}S_\alpha(a),\qquad
 C_{p,d}=\max\{c\in\mathbf Z_{>0}: B_{p,\alpha}\in c\mathcal O_{L_d}\}.
\]
Changing \(\alpha\) among characters of order \(d\) gives conjugate integers; changing the nonsquare multiplies the norm by a unit. Each factor is integral. For \(q\mid n\), (2) for the actual \(a\) gives \(v_q(B_{p,\alpha^u})\ge v_q(n)/p\) for every \(u\), at one chosen extension of the valuation. The conjugates test every prime of \(L_d\) above \(q\), which is unramified there. This proves the divisibility in (1), with all pole exponents retained.

At any complex embedding put \(w(x)=\alpha^{-1}(x^2-d_0)\). Parseval gives \(\sum_a|S_\alpha(a)|^2=p^2\). Also \(|S_\alpha(0)|^2=p\): counting square roots gives, up to a unit, a Jacobi sum of the quadratic character and \(\alpha^{-1}\); both and their product are nontrivial. The constant term from the root count sums to zero. Hence the mean square over \(a\ne0\) is exactly \(p\). Pair \(a,-a\) and apply the arithmetic–geometric mean inequality to obtain \(|B_{p,\alpha}|\le p^{(p-1)/4}\) at every embedding. The nonzero algebraic integer \(B_{p,\alpha}/C_{p,d}\) has norm of absolute value at least one. This proves the numerical bound.

#### The complex place of the same rational point

Assume the differences in one rational packet are torsion. Write \(s_0\) for the number of complex systems in the fixed (unordered) principal type. Twisting from \(S_2(\Gamma_0(p),\alpha^2)\) gives \(s_0\ll p\). Apply the rational finite-type trace and the integral Hecke construction of [R1928 §§3–6](R1928-one-torsion-projection-full-j-height.md) and [R1947 §3](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) on \(Y\), with the ordinary \(N_{\rm ns}\)-fixed line and all embeddings of this type. The central character is trivial; evenness gives the plus line and its dimension is one. The fixed-type trace of the full arithmetic group-ring projector, cleared by \(|\mathrm{PGL}_2(\mathbf F_p)|\) and pull-push to \(Y\), isolates its orbit with operator norm \(p^{O(1)}\). All systems in that orbit have Euler factor one at \(p\); the good \(T_j\), \(j\le Cp^2\), separate their coefficient columns by the weight-two Sturm bound at level \(p^2\). If there are \(D'\) complex systems in the type orbit, the number in the packet(s) known to be torsion is at least \(D'/s_0\) by coefficient conjugacy. Integral operators formed from a basis of these \(T_j\) and the trace projector have the following pigeonhole property. Distinct vectors of complementary eigenvalues are separated by at least one in sup norm, since they are algebraic integers with every conjugate in the same vector. Integer coefficients of size \(\exp(C s_0\log p)\) therefore suffice to kill the complementary components while retaining at least one torsion packet, as in R1947. This gives a nonzero rational integral correspondence \(V\) with \(\log(2+\|V\|)\ll p\log p\) and torsion image of every difference.

At both 5 and 7, \(Y\) has good reduction. The residue degree in \(H\) divides 6. Put \(D_0(X;\ell)=2,\ D_1(X;\ell)=X,\ D_{i+1}=XD_i-\ell D_{i-1}\). Eichler–Shimura and reduction injectivity on prime-to-\(\ell\) torsion show that \(D_6(T_\ell;\ell)-1-\ell^6\) kills the prime-to-\(\ell\) part of the resulting torsion point. The equality used here is \(D_6(\mathrm{Fr}+\ell/\mathrm{Fr};\ell)=\mathrm{Fr}^6+\ell^6/\mathrm{Fr}^6\); the scalar diamond is trivial. The product at 5,7 kills the full torsion. By Deligne, on each surviving system \(|D_6(a_\ell;\ell)|\le2\ell^3<1+\ell^6\). Denote the composite with \(V\) by \(T\); it has the same logarithmic norm bound and retains a whole rational packet.

In the complex Tate chart of the original point use the short Abel path from \(-t\) to \(t\). Its dual Hodge norm is \(O(|t|)\) on the embedded cusp disk, by the disk mean-value estimate of R1928 §4. Its image under \(T\) is an integral period of the *whole* Jacobian of \(Y\). R1928 §5 bounds the shortest such nonzero period below by a constant times the reciprocal of the degree of the modular covering; here the degree is \(p(p-1)/2\). Thus for \(0<|t|<\exp(-C'p\log p)\) that image vanishes as a vector. Every differential in a surviving summand integrates to zero on this path.

For the actual archimedean \(a\), the product \(\prod_u S_{\alpha^u}(a)\) is a nonzero algebraic integer in \(\mathbf Q(\zeta_p)^+\). Its norm is a nonzero integer, and each of its other conjugates has absolute value at most \(p^{\varphi(d)}\). There is therefore a coefficient embedding \(u\) of the surviving packet with \(|S_{\alpha^u}(a)|\ge p^{-(p-3)/2}\), on this very cusp. The selected differential has first coefficient of that size divided by at most \(p^{O(1)}\). Its uniform Cauchy bound on the circle of radius \(1/2\) makes its linear integral on \([-t,t]\) strictly larger in absolute value than the remaining terms when \(|t|<\exp(-C''p\log p)\). This contradicts vanishing of the path integral. As \(J=t^{-2p}+O(1)\), (1) follows. In particular the fixed-\(p\) possible rational invariants under (1) can be enumerated effectively without specifying a denominator set or a cubic field.

For the final claims, if a pole occurs at true depth two then \(v_q(n)\ge p^2\); with a second larger exceptional prime \(r\), \(pr\mid v_q(n)\). In either case \(\log n\ge p^2\log(2p-1)\). Over a totally real \(F\) apply the cubic base change and the derivative moment of the two-neighbor reference to each type that now has new rank in every system. R1928 uses a quadratic sign difference; [R1932](R1932-original-four-isogeny-monomial-full-height.md) uses the three-dimensional representation from the four-kernels. The present bound applies to the augmentation representation of the three actual *two*-kernels. Uniform nonvanishing of the two required central data for an arbitrary varying \(F,p\) is still open.


#### How many systems can lose the original cubic rank

Write \(L_\infty=1+\log^+|J|\). For an unordered even type \(\{\alpha,\alpha^{-1}\}\), let \(b_\alpha\) count the complex systems for which all three actual neighbor differences have torsion image. This includes every system with no new rank over \(F\). With \(d=\operatorname{ord}\alpha>4\), whenever
\[
                  d\ge 8\sqrt p\,2^{\omega(d)}
\]
one has, with an absolute constant,
\[
                    b_\alpha L_\infty\ll p^2\log(2p).                 \tag{3}
\]
In particular the bound varies with the number of systems that fail to detect these particular two-kernels. It applies for all rational \(J\), and makes no assumption on \(k=\mathbf Q(\sqrt{J-1728})\).

The physical cusp fixes a single complex additive frequency \(a\ne0\). Put \(e_p(x)=e^{2\pi i x/p}\) and average \(|S_{\alpha^u}(a)|^2\) over the invertible exponents \(u\bmod d\), keeping \(a\) fixed. If \(b=(x^2-d_0)/(y^2-d_0)\) has order \(e\) modulo the common kernel of the characters, its normalized weight is \(\mu(e)/\varphi(e)\). The total absolute weight summed over \(b\in\mathbf F_p^\times\) is \((p-1)2^{\omega(d)}/d\), by counting the \(\varphi(e)\) elements of each order in the quotient. At \(b=1\) the sum along \(x=y\) and \(x=-y\), with their common origin counted once, is \(p-1\).

For \(b\ne1\), write \(s=x-y\). The number of pairs over \(s\) is \(1+\eta(bs^2+c)\), where \(\eta\) is the Legendre symbol and \(c=d_0(1-b)^2\ne0\). The constant contributes zero. Expanding \(\eta\) with its quadratic Gauss sum and completing the square gives the remaining sum exactly as
\[
                 \eta(b)\sum_{z\ne0} e_p(cz-a^2/(4bz)).
\]
Both coefficients are nonzero, hence its absolute value is at most \(2\sqrt p\). Thus, at this same \(a\),
\[
 \left|\frac1{\varphi(d)}\sum_u|S_{\alpha^u}(a)|^2-(p-1)\right|
             \le 2\sqrt p\,(p-1)\frac{2^{\omega(d)}}d .              \tag{4}
\]
In the stated range some embedding of every surviving rational packet has \(|S_{\alpha^u}(a)|\ge\sqrt{p/2}\). This use of (4) is archimedean. [Weil, *On some exponential sums*, PNAS 34 (1948), 204–207](https://doi.org/10.1073/pnas.34.5.204).

When \(b_\alpha>0\), the union of the torsion packets occupies exactly the fraction \(b_\alpha/s_0\) of the entire type orbit. Indeed scalar conjugacy bijects the systems above any two conjugate unordered types and preserves the condition on the rational quotients. The pigeonhole construction above therefore produces the integral correspondence with
\[
             \log(2+\|T\|)\ll (s_0/b_\alpha)\log(2p).
\]
Its image of each difference is zero. As \(b_\alpha\le s_0\ll p\), a Tate path of length \(\exp[-C(s_0/b_\alpha)\log(2p)]\) beats both the period lower bound and the polynomial Cauchy constants. Equation (4) supplies the first coefficient on the very same surviving system orbit and cusp. Comparison with \(J=t^{-2p}+O(1)\) proves (3). For bounded \(|J|\), (3) follows from \(b_\alpha\ll p\).

Across all even types of order \(>4\), the number of complex systems for which the two-neighbor augmentation is zero over \(\mathbf Q\) is consequently at most
\[
              p^{3/2+o(1)}+O\!\left(\frac{p^3\log(2p)}{L_\infty}\right).       \tag{5}
\]
Indeed the orders omitted by (3) have \(d\le p^{1/2+o(1)}\), and their types number at most \(\sum_{d\mid p-1,\ d\le p^{1/2+o(1)}}\varphi(d)\le p^{1/2+o(1)}\). Each has \(O(p)\) systems. There are \(\asymp p^2\) systems in total. For integral \(J\), write \(D=|\operatorname{disc}K|\). The [principal CM period bound, (2)](../notes/2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md) substitutes into (3) to give
\[
 b_\alpha \ll \sqrt D\,\log^2(2D)\log(2p),\qquad
 b_\alpha\ll h_K^2\log(2p)/\sqrt D\quad(D\le p^2).                   \tag{6}
\]
The same holds if \(L_\infty\) is a fixed positive proportion of \(1+h(J)\), with the corresponding dependence in the constant. Thus for \(D\le p^{2-\delta}\) and any fixed \(\delta>0\), all but \(o_\delta(p^2)\) systems have actual new rank over \(F\) in this archimedean range. For \(J>1728\) each of these has analytic order at least three over the same totally real cubic field, by the two-neighbor base change theorem. For \(D\le p^{2/3-\delta}\), (6) also gives \(b_\alpha=o_\delta(p^{1/3}/\log p)\) separately in every type satisfying (3). Subtracting from the \(\gg p^{1/3}/\log p\) systems with \(L'(g,1)\ne0\) in that type leaves \(\gg p^{4/3}/\log p\) systems in total with a zero of order at least two in the individual factor \(L(g\otimes{\rm Std}_H,s)\). The denominators covered independently by (1) still have their explicit integer obstruction even when \(L_\infty\) is small.
