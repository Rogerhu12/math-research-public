# R2072：Brau–Jones 六级模曲线整个有理参数族的绝对异常素数界

日期：2026-12-07（台北）。会话：Astra-serre-272e3495-20261206。

## 定理

存在绝对常数 $P_0$，对每个 $t\in\mathbf Q$、每个非 CM 的 $E/\mathbf Q$，
\[
 j(E)=2^{10}3^3t^3(1-4t^3),\qquad p>P_0
       \quad\Longrightarrow\quad
       \rho_{E,p}(G_{\mathbf Q})=\operatorname{GL}_2(\mathbf F_p).
                                                               \tag{A}
\]
阈值与 $t$、其分母、$j(E)$ 的正负及二次扭均无关。$P_0$ 是存在性绝对常数，本文未给数值。这是 $X'(6)$ 的整个有理 $j$ 像，未将其说成全部非 CM 有理椭圆曲线。

令 $H_2=\mathbf Q(E[2])$、$M=\mathbf Q(\sqrt{-3})$、
$H_J=M(\sqrt[3]{j(E)})$。新增的实际输入为
\[
             K=k(E[2])=M,\qquad H_2=H_J,
\]
而原 $p$ 的旋转三商 **可以独立于** 此共同小域。本证的源群只匹配两个小 $S_3$，高处整个 Cartan 自由，没有补上一个原点未满足的旋转方程。

Brau–Jones 的 (8)–(11) 将 $X'(6)$ 定义为两个小 $S_3$ 的图，Theorem 1.4 给 (A) 的 $j$ 公式；root 直接读了原稿第3–4页的这几个式子和定理。[原文](https://arxiv.org/pdf/1406.1262#page=3)。对非 CM 的同 $j$ 曲线，二挠置换和三挠射影配对都在二次扭下保持，故图条件适用于给定的原 $E$。非满大素数像按 R1 化为完整非裂正规化子；root 同时直接核 Furio–Lombardo Theorem 1.5 的全 $p>37$ 量词。[原文](https://arxiv.org/pdf/2305.17780v2#page=3)。

## 原图上的两个步骤

首先，对任一原分母素数 $q>p+1$，两个小角色的图关系给 $6p\mid v_q\operatorname{den}J$。实际群
\[
 G=\{(g_2,g_3,g_p):s_2(g_2)=s_3(g_3),\
          g_p\in N(C),\ \varepsilon_p(g_p)=\operatorname{sgn}s_2(g_2)\}
\]
使原点在 $X_G(\mathbf Q)$。其不变线在每个非二次主系列型上均存在。两小角相反，原三频选择其中唯一一项，高处物理角是 $1$。固定该真实尖，全体非二次角色的首槽消失后，乘法 Fourier 反演只余平凡与二次角色；两类各有空纤维，而 $x=0$ 的纤维等于一，故矛盾。于是原 $J$ 整。

其次，R2062 在固定 $-11$ 最优嵌入上取得的 $k\gg p^{1/5}/\log p$ 个秩零系统是每个固定 $\alpha$ 的谱结论，不预设本次源群。本文重新验证它们在实际 $X_G$ 上的不变线、同一物理尖首项、短整对应和尖域挠，得到
\[
               h(J)\ll p^{9/5}\log^2p.                           \tag{B}
\]
与该同一整数点的 $K=M$ 主类 CM 下界 $h(J)+1\gg p^2$ 矛盾。其它原 $K$ 先由真实二号为 $M$、R1318 及 R1947/R2065 排除，详见正文。

## 完整证明

源冻结于 7aa66ae4ac8a14ac0d9458837554ed2b06c8cc17，blob 3b2b08228c1408096cba7d1398cc6199f5f3f97e，[研究稿](../notes/2026-12-07-an-absolute-exceptional-prime-bound-on-the-brau-jones-level-six-curve.md)。root 全文独核，height 另核小图张量、不变首槽和谱迁移。以下保留全部证明；所引 R2062 的固定谱输入并未代替本次对新源群的算术和整格检查。

### Original curve and full-family assertion

Let $J=j(E)$ for a non-CM elliptic curve over $\mathbf Q$. There is an absolute $P_0$ such that
$$
 J=2^{10}3^3 t^3(1-4t^3),\quad t\in\mathbf Q,\quad p>P_0
 \quad\Longrightarrow\quad
 \rho_{E,p}(G_{\mathbf Q})=\mathrm{GL}_2(\mathbf F_p).
$$
Equivalently this excludes the entire rational $j$-image of $X'(6)$ for sufficiently large exceptional $p$. The new case has equal nonabelian two-division and three-partition fields. The actual $p$-rotation cubic can be independent of this common field. Throughout, constants in $\ll,\gg$ are absolute.

## The two small representations and the original curve

Write $M=\mathbf Q(\sqrt{-3})$, $H_2=\mathbf Q(E[2])$, and $H_J=M(\sqrt[3]J)$. Let $s_2$ act on the nonzero two-torsion and let $s_3$ act on the three decompositions of the four projective three-torsion lines into unordered pairs. Its splitting field is $H_J$ by the resolvent calculation in [R2003 §2](R2003-fixed-five-adic-trace-excludes-the-entire-original-Eisenstein-cubic-five-mod-twelve-branch.md). Its sign is the mod-three determinant. Brau–Jones (8)–(12) define $X'(6)$ by the graph of this quotient $\mathrm{GL}_2(\mathbf F_3)\to S_3$, and their Theorem 1.4 gives the displayed $j$-map. Quadratic twists have the same $s_2,s_3$ since the latter factors through the projective group. A change of either three-letter labeling is harmless because all automorphisms of $S_3$ are inner. [Brau–Jones](https://arxiv.org/pdf/1406.1262#page=3).

By [R2065, final section](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md), an exceptional $p$ sufficiently large has full $S_3$ on $E[2]$. Thus the graph condition gives $s_2=s_3$ onto $S_3$, $H_2=H_J$ and $k(E[2])=M$. If the original Cartan field $K$ is neither $M$ nor $\mathbf Q(i)$, it is a third imaginary quadratic field, so $K\not\subset M(i)$. Then [R1318 (AS.1)](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) gives $3\gg p^2/\log^4p$. For $K=\mathbf Q(i)$ the product of the two actual quadratic signs is the positive character of conductor $12$. Its even-conductor/even-character row gives integrality and $h(J)\ll p\log^3(2p)$, while R2065 (2) at $D=4$ gives $h(J)+1\gg p^2$ for integral $J$. [R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md).

It remains to treat $K=M$. Write $N=6p$ and let $C$ be the nonsplit Cartan at $p$, with normalizer sign $\varepsilon$. The following full-determinant group contains the actual combined image:
$$
 G=\{(g_2,g_3,g_p):s_2(g_2)=s_3(g_3),\
       g_p\in N(C),\ \varepsilon(g_p)=\operatorname{sgn}s_2(g_2)\}.
$$
It contains the scalar matrices; determinant is onto because the actual determinant is cyclotomic. Thus the original $P\in X_G(\mathbf Q)$ is available. The subgroup with both small labels trivial contains the full $C$ at $p$. In contrast, the independent small fields in [R2062](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md) impose a nontrivial cubic equation on the $p$-rotation. We use the spectral estimates proved there on the present source. Each cusp has width $N$: a conjugate unipotent must become trivial modulo $p$ to lie in $N(C)$, and its two small images, of respective orders two and three, can coincide only when both are trivial.

## The fixed vector and the original finite cusp

For every character $\alpha$ of $\mathbf F_p^\times$ with $\alpha^2\ne1$, let $V_\alpha=\operatorname{Ind}(\alpha,\alpha^{-1})$. The actual finite types at $2,3$ are the standard two-dimensional representations $V_2,V_3$ of our two $S_3$'s. [R2058, proof A §I](R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md) constructs a newform of level $18p^2$ of type $V_2\otimes V_3\otimes V_\alpha$ with $L(g,1)L(g\chi_{-11},1)\ne0$, for $p>500$. R2062 §VI supplies at least $k\gg p^{1/5}/\log(2p)$ distinct such Hecke eigensystems **at each fixed** $\alpha$, for sufficiently large $p$. The Riesz vector and its Hecke translates involve only the fixed optimal embedding of $\mathbf Q(\sqrt{-11})$ in the Hurwitz order and the local types. Its period is taken before passing to invariants under the source group. Each rational coefficient orbit of these newforms has Mordell–Weil rank zero by the same Kato theorem used in R2058.

Choose opposite eigenvectors $v_i^\pm$ of the three-cycles in $V_i$, interchanged by the same labeled reflection. On $V_\alpha$ denote the $C$-fixed line by $w_{\alpha,1}$. The normalizer reflection acts on it by $\alpha(-1)$: the nonsplit norm form in the principal-series model is preserved by conjugation, whose determinant is $-1$. The $G$-fixed line is generated by
$$
 w_G=(v_2^+\otimes v_3^-+
       \alpha(-1)v_2^-\otimes v_3^+)\otimes w_{\alpha,1}.
$$
Indeed independent $C$-invariance is forced, diagonal three-rotation invariance leaves exactly the displayed small tensors, and a simultaneous reflection exchanges them. This proves visibility on $X_G$ for both parities of $\alpha$. At any full cusp the primitive additive Whittaker functional at $3$ picks exactly one small summand. The nontrivial functional of the transposition at $2$ is nonzero on both rotation eigenlines. These two small factors are units away from $6$. Thus the selected summand is unique; both have the same $p$ vector.

At that cusp fix the projective nonsplit coordinate, a nonsquare $d\in\mathbf F_p^\times$ and the primitive additive character $\zeta^x$. For all $\alpha$ the original first coefficient is, up to the common newvector comparison and units,
$$
 S_\alpha=\sum_{v\in\mathbf F_p^\times}\alpha(v)^{-1}F(v),
 \qquad F(v)=\sum_{x^2=d+v}\zeta^x.
$$
This follows by taking the finite coordinates $\alpha(x^2-d)^{-1}$ of $w_{\alpha,1}$ in the induced model. The denominator in the comparison with the split-fixed newvector is a Gauss sum with norm a power of $p$. The fixed cusp is used for all characters.

Suppose $q\mid\operatorname{den}(J)$. The Tate criterion of R2 gives $q>p+1$, $q\equiv\pm1\bmod p$ and $p\mid v_q(\operatorname{den}J)$. The two-torsion inertia is trivial since it is at worst a transposition and its sign field $M$ is unramified at $q$. The Tate exponent is even. Also $H_J=H_2$ is unramified there, which yields $3\mid v_q(\operatorname{den}J)$. Thus in a common unramified extension $P$ approaches its genuine cusp $c$ with parameter $T=q_E^{1/(6p)}$ of valuation at least one. For each indicated $g$, the projection of $P-c$ is torsion: compare a rational cusp divisor with $c$ using Manin–Drinfeld and use rank zero over $\mathbf Q$. The good-reduction unramified formal kernel at $q$ has no torsion. The integral comparison in R2058 proof A §II applies here since $q$ does not divide any finite group order; only the selected $p$ line has changed, to the trivial Cartan character. The normalized newvector has unit reference coefficient. Its full-level translations span the same lattice at $q$ by the prime-to-$q$ finite group argument, and $w_G$ is primitive there. Terms of the integral beyond the first, after dividing by $T$, have valuation at least $(n-1)v_q(T)-v_q(n)>0$. Consequently $S_\alpha=0$ in the same residue field for every $\alpha^2\ne1$.

Multiplicative Fourier inversion there leaves $F(v)=a+b(\frac vp)$. For each Legendre sign there is a $v\ne0$ of that sign for which $d+v$ is nonsquare: expansion of the two indicators and the quadratic Jacobi sum give at least $(p-1)/4-2$ choices. Hence $a=b=0$. But $F(-d)=1$. We have proved $J\in\mathbf Z$ throughout the indicated $p>500$, $K=M$ branch.

## A short integral correspondence on the same source

Work at the actual complex cusp nearest $P$ in the standard fundamental domain. Comparing $F(-d)=1$ and one empty fiber of the same Legendre sign, Fourier inversion over $\mathbf C$ gives $\max_{\alpha^2\ne1}|S_\alpha|\ge1/2$. Fix such an $\alpha$. For each of the good $g$ of that type the source differential has Petersson norm $p^{O(1)}$ and normalized first coefficient at the chosen cusp at least $p^{-O(1)}$. Specifically, the split newvector has norm $\sqrt{p-1}$ and first Gauss sum of modulus $\sqrt p$, the $C$-fixed vector has norm $\sqrt{p+1}$, and the selected small Whittaker factor is bounded below. Schur orthogonality transfers the norm by at most a polynomial, as in R2062 §IV. The integral of each of these differentials from the cusp therefore has nonzero first term dominating its tail for $0<|q_N|<p^{-C}$, by the fixed-radius cusp disk and Cauchy's estimate.

We spell out how the rational correspondence on this $X_G$ is obtained. Its Belyi degree and genus are $O(p^2)$ because the $2,3$ factors have fixed size and $C$ has index $O(p^2)$ at $p$. Thus the shortest nonzero period in the canonically polarized **source** Jacobian is $\gg N^{-6}$ by the Javanpeykar–Autissier estimate of R2062 §I. The exact $p$-type occurs in $m\ll p$ distinct systems: twisting by $\alpha^{-1}$ puts all of them in the fixed-character weight-two space at level $36p$, with its old levels included. Mark as good the entire coefficient orbits through the Riesz support, keeping all other systems in the bad list. At least $k\gg p^{1/5}/\log(2p)$ systems are good at the fixed type.

For $F_\alpha=\mathbf Q(\alpha+\alpha^{-1})$ (the real character field), use the trace of the character center of $\mathrm{GL}_2(\mathbf F_p)$ from the full Weil-pairing level to this $X_G$. Multiply by good $T_n,\ n\ll N^4$, spanning the $m$ evaluations by Sturm after depletion, and by a bounded real cyclotomic basis before taking $\operatorname{Tr}_{F_\alpha/\mathbf Q}$. These give $m[F_\alpha:\mathbf Q]$ independent integral source correspondences of polynomial norm. In the bad evaluation space their integral images have dimension at most $(m-k)[F_\alpha:\mathbf Q]$ and pairwise distinct images have sup-distance at least one (all conjugates of an algebraic integer occur). The integer-box argument of R2062 §§V,VII yields a nonzero integral correspondence supported only on good orbits with
$$
 \log(2+\|T\|)\ll(m/k)\log(2p).
$$
It acts nontrivially on a good member of the selected type: the conjugate types are disjoint and the operator is rational. On the image of $T$ the cusp-field torsion is killed by $6$, by the local $3$-type lemma in R2062 §I. Its hypotheses depend only on this same depth-zero type and $\mathbf Q(\zeta_{6p})$ (inertial $-1$ at $3$ on prime-to-three torsion and the formal-group estimate after tame quartic good reduction). Manin–Drinfeld and rational rank zero then give $6T(P-c)=0$. The vector $6T\int_c^P$ belongs to the source period lattice and its norm is $O(\|T\||q_N|)$. Below $\exp(-C(p/k)\log(2p))$ it must vanish. Pairing with the visible good differential contradicts the first term estimate above. Width $6p$ and the already proved integrality yield
$$
 h(J)\ll p^2\log(2p)/k\ll p^{9/5}\log^2(2p).
$$
Finally [R2061](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) gives $h(J)+1\gg p^2$ on this same integral original point when $K=M$. This proves the absolute bound. Outside $X'(6)$ the small fields can be independent with no relation to the rotation at $p$; the proof does not establish a bound for those original points.


## 大素数时三个小三角的一个直接后果

还有如下关于原输入的精确后果。若大异常素数的原二挠符号为 $k(E[2])=M$，则原 Cartan 商也必须为 $K=M$：正文对 $K\ne M,i$ 的 R1318 论证以及 $K=i$ 的 R1947/R2065 论证只使用 $k(E[2])=M$，不要求 $H_2=H_J$。

此时 R2065 给 $H_2/M$ 为真三次，R2055 给 $H_J/M$ 亦为真三次；完整原 Cartan 的三商给第三个真实循环三次域 $H_R/M$。本文排除 $H_2=H_J$。若 $H_R$ 在其两条 Kummer 线生成的平面内，则该平面只有四条三次线：等于 $H_2$ 或 $H_J$ 的两条分别由 R2056、R2054 排除，其余两条由 R2062 的整个真混合六分平面排除。因此
\[
 \operatorname{Gal}(H_2H_JH_R/M)\simeq(\mathbf Z/3\mathbf Z)^3,\qquad
                         [H_2H_JH_R:\mathbf Q]=54.               \tag{C}
\]
这里仍是必要条件；这个54次合成域的存在不构成矛盾。尤其 (C) 不代替本课题所需的全部原素数绝对界。

所有关于 $X'(6)$ 的历史剩余族，从本条起均按 (A) 结清；图外的任意二号、独立小三商、大原导子和一般变化 $K$ 仍列为开放输入。
