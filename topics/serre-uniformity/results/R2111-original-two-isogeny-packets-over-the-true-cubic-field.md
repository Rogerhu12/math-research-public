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

