# R2091 — 原可见惯性方向与四分之五判别式指数

2026-12-07（台北），Astra-serre-272e3495-20261206。
冻结 481581865b9529d535151414a87f0403d2647e50，
blob deb2c707bb0bede28c0b1c5c9fe525dabadc704f。
全文根审；height 独核六项幅值、全部真实下降列和 Gram 秩；
global 独核原方向及复端接口。

## 原命题

原非 CM \(E/\mathbf Q\) 在 \(p>37\) 异常，且真正 Cartan 号域
\(K\) 等于二挠号域 \(k\)，原三次二挠角 \(\theta\) 在 \(p\) 分歧。
置 \(D=|\operatorname{disc}k|\)、\(N=p+1\)、
\(C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times\)。
此时 \(p\equiv2\pmod3\)，\(\tau=\theta_p\) 是非平三阶角色。
在同一个真实局部标架中选择原满旋转的取向，使
\[
 \lambda_p:\quad B=1-\delta(p^2-1)/12
     =1+cN/3\pmod N,\quad
 c=-\delta(p-1)/4\bmod3\in\{1,-1\},
 \quad\delta=v_p\Delta_{\min}\in\{2,4,8,10\}.
\]
取 \(\kappa_*^{N/3}=\tau\)。对于 \(q\ge5,\ q\ne p\)
处 \(\theta\) 的真三惯性，定义
\[
 (\kappa_*\lambda)|_{I_w}=\theta^{s_q}|_{I_w},
 \quad s_q\in\{1,-1\},\qquad
 A_c=\prod_{s_q=c}q.
\]
这一定义不依赖 \(\kappa_*\) 的延拓或共轭素位；
它由原 \(p\) 处标架选定，不能为取得更小的乘积自由换 \(c\)。

对每个固定 \(\epsilon>0\)，充分大的原 \(p\) 满足
\[
 \boxed{\sqrt D\,A_c\le p^{1-\epsilon}
          \ \Longrightarrow\ J\in\mathbf Z, \qquad
               D^{5/4}A_c>p^{1-\epsilon}.} \tag{2091.1}
\]
没有二处惰/平/好扭前提，原两个三域可重合，
分母任意，互补方向 \(A_{-c}\) 可任意大。
类数 Siegel 下界使阈值仍未有效化。

## 同一方向如何贯穿有限端与复端

只取 \(\kappa^{N/3}=\tau\)，并取二标 \(z=\theta^c\)。
实际相对角
\[
 \Omega=\theta^c(\kappa\lambda),\qquad
 a=f_\Omega^{(p)}\asymp A_c,\qquad
 \Omega_p=\tau^c\kappa^B=\kappa\tau^{-c}. \tag{2091.2}
\]
在 \(s_q=-c\) 的方向两惯性真正相消；所有其余大素不引入额外导子。
二、三处只有有界因子。
同一有限 Weil 模型的匹配权为
\(\gamma=\eta\tau^c\)，\(\eta\) 是 \(C\) 的二阶角色，
实际转移型参数 \(\beta_0=\tau^c\kappa^{-1}=\Omega_p^{-1}\)。
\(\gamma\ne\eta\)，对应一平面 torus 特征线存在。
互补方向会迫 \(\gamma=\eta\)，正是缺失线；本条没有将其偷偷换成独立参数。

R2087 的真球形二处与孤点 toric 测试供应这些相关型的秩零槽，
包括三域指数三、\(\Omega\) 一/二阶、偶源的额外 CM 情形。
若原有一个极点，在同一完整 \(2p\) 尖的同一非零频率上，
阶三投影为零便给六个 \(W(hv)\phi,\ h\in\mu_6\) 的关系。
固定 Eisenstein 格中有限个有理 norm-one 旋转使每个实方向有唯一极大点；
左乘真 Weyl 平移后，各指标的格长严格下降。
于是整个不可约 \(p\) 维 Heisenberg 轨道被固定有限球张成，矛盾。
该论证直接适用于每个余特征 \(q>p+1\)，未把复数行列式非零直接约化。

在原复尖，Gurevich–Hadani–Sochen 的自相关界给
\[
 |\langle W(hv)\phi,W(h'v)\phi\rangle|\le2/\sqrt p
 \quad(h\ne h').
\]
root 已直接核同作者 [arXiv:0808.1495](https://arxiv.org/pdf/0808.1495)
的 I.1 及 nonsplit 全权定义，并读正式版 IV-B.1。
Hilbert–Schmidt 单位归一 \(\delta_0\mapsto I/\sqrt p\)
给阶三/匹配权投影范数平方至少
\((6-60/\sqrt p)/(9p)\)。
拆成至多 \(p+1\) 个正交中心角色，便在这个固定尖找到一个实际
\(\kappa\)，其首项幅值 \(\gg p^{-C}\)。
之后的 Hecke 列全部使用**这个** \(\kappa\)。

## 真下降列为何给四分之五指数

令 \(S=\sqrt D\,a\)。在每个辅助素 \(r\nmid2paD\)，
从未归一 \(T_rw\) 减去水平部分。
惰素没有水平边；分裂 \(r=\mathfrak r\bar{\mathfrak r}\) 时，
整条加权 CM 轨道的两水平边恰为
\((\Omega(\mathfrak r)+\Omega(\mathfrak r)^{-1})w\)。
余列 \(v_r\) 只计真正下降到乘子序 \(\mathcal O_{ar}\) 的边，
仍在同一个 toric Hecke 支持上。

对 \(r,s\asymp R\)，R2085 的全部极大序正标签计数给
\[
 C_{rs}\ll p^{o(1)}Da^2rs/p.
\]
这是实际有序候选对的数：两侧正规化嵌入各自的唯一提升和唯一上升边
恢复原 CM 类及原下降标签，所以没有额外 \(h_a,r,s\) 因子。
非中心特殊纤维自同构的自比较也计入 \(C_{rr}\)。
平行项只在 \(r=s\) 且同一个真实标签时出现，主理想稳定子保证同相。
所有向量均作单位归一，内积绝对值有统一界。

因此 \(G_{rs}=\langle v_r,v_s\rangle\) 的对角主量为 \(h_aR\)，
非对角不超过 \(C_{rs}\)。
以 \(k_0\asymp R/\log p\) 个真辅助素组成 Gram 矩阵，有
\[
 \operatorname{rank}G
 \ \ge \frac{(\operatorname{tr}G)^2}{\operatorname{tr}(G^2)}
 \gg\frac{k_0}{1+k_0p^{o(1)}(SR/p)^2}.
\]
当 \(SR^{3/2}\le p^{1-\delta}\) 时，这给 \(\gg R/\log p\) 个
同一 \(\kappa\) 的真尖点 Hecke 系统；可能的一维 norm 系统另减一。
若 \(D^{5/4}A_c\le p^{1-\epsilon}\)，取
\(R=\lfloor p^{\epsilon/8}\sqrt D\rfloor\)，则
\(SR^{3/2}\ll p^{1-13\epsilon/16}\)，且 \(R\ll p^{2/5}\)。

联合 Hecke/deck 的整迹格用同一实角色域，
变量数和不需要的槽方程数同乘该域次数，未独立乘两个不相关度数。
短整对应的代价为 \(\ll(p/k_0)\log p\)。
两枚反射 Frobenius 的 Eichler–Shimura 整算子消挠；
R2065 的原同 \(K\) 整数高度下界使原尖参数指数小于此代价。
多项式的整周期下界于是迫路径像为零，
但刚在这个尖选出的真首项 \(\gg p^{-C}\) 使其积分非零，矛盾。
原完整证明中的较弱 \(D^{3/2}\) 只是过渡步骤，不另计新结果。

R2083 通过二处相消选择另一种方向。
只有两个实际方向碰巧一致时，两个证明覆盖重叠；
没有把 R2083 的二处选择任意移到本条 \(p\) 处方向。
大 \(D,A_c\)、\(\theta_p=1\) 及 \(K\ne k\) 仍不由 (2091.1) 排除。

## 完整冻结证明

### The visible inertia direction in the original two-division comparison

Let $E/\mathbf Q$ be non-CM with an original exceptional nonsplit-normalizer prime $p>37$. Assume that the Cartan field $K$ equals the imaginary quadratic sign field $k$ of $E[2]$, and that the cubic two-division character $\theta$ of $G_k$ is ramified at $p$. Set $D=|\operatorname{disc}k|$, $N=p+1$ and $C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$. The following theorem bounds one of the two actual products of inertia primes; primes contributing to the other product may be arbitrarily large. The definition also applies to nonintegral $J=j(E)$.

The earlier [correlated-types calculation](../notes/2026-12-07-the-correlated-cuspidal-types-at-a-good-dyadic-twist-and-a-ramified-residual-prime.md), [two determinant components](../notes/2026-12-07-both-determinant-components-in-the-correlated-two-division-conductor-window.md) and [spherical dyadic test](../notes/2026-12-07-a-spherical-dyadic-test-on-the-actual-two-division-and-rotation-marking.md) fix the marking used here. In particular $p$ is inert in $k$, $p\equiv2\bmod3$, and $\tau=\theta_p$ is a nontrivial cubic character of the local $C$. Choose the orientation of the original full rotation $\lambda:G_k\to C$ for which its exponent on residue units is
$$ B=1-\delta(p^2-1)/12=1+cN/3\bmod N,\qquad
                   c=-\delta(p-1)/4\bmod3\ \in\{1,-1\}.            \tag{1}$$
Here $\delta=v_p\Delta_{\min}\in\{2,4,8,10\}$; conjugate the orientation if necessary, by R294.2. The quotient in (1) is integral since $p$ is odd and $\delta$ is even. Since $3\nmid\delta(p-1)$ we have $c\ne0$. The global rotation is full by [Furio–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780#page=3). In this formula the same identification $k_p\simeq\mathbf Q_{p^2}$ labels $\tau$, the physical torus, and the division-algebra unit weight.

Choose $\kappa_*$ on $C$ with $\kappa_*^{N/3}=\tau$. For every $q\ge5$, $q\ne p$, at which $\theta$ ramifies, assign $s_q=1$ or $-1$ by
$$             (\kappa_*\lambda)|_{I_w}=\theta^{s_q}|_{I_w},
                         \qquad w\mid q\text{ in }k.                 \tag{2}$$
These primes have geometric inertia of order three or six; the cubic inertia is faithful on the original $E[2]$ and in the projective image on $E[p]$. The comparison is independent of $\kappa_*$ because all such extensions have the same restriction to $C[3]$. Inverting the place in $k$ changes both restrictions by inversion. Replacing $\theta$ by $\theta^{-1}$ and $\kappa_*$ by its inverse leaves $s_q$ unchanged. Put $A_c=\prod_{s_q=c}q$; primes with $s_q=-c$ are not included.

**Theorem.** For every $\epsilon>0$ and all sufficiently large original $p$ as above,
$$
       \sqrt D\,A_c\le p^{1-\epsilon}\quad\Longrightarrow\quad
                      J\in\mathbf Z,\qquad
       D^{3/2} A_c>p^{1-\epsilon}.                                    \tag{3}
$$
Section 5 strengthens the second inequality to $D^{5/4} A_c>p^{1-\epsilon}$ by using the Gram matrix of the descending prime columns. The class-number estimates do not make the threshold effective. There are no conditions on $2$, the common cubic subfield of the two division fields, the denominators, or the other inertia product.

## 1. The single group of tests that sees this product

Only take physical characters $\kappa$ such that $\kappa^{N/3}=\tau$, and use the two-mark $z=\theta^c$. For the actual character $\Omega=z(\kappa\lambda)$ we then have
$$
  a=f_\Omega^{(p)}\asymp A_c,\qquad
       \Omega_p=\tau^c\kappa^B=\kappa\tau^{-c}.                      \tag{4}
$$
The bounded factors in $a/A_c$ are supported at $2,3$. Indeed at the active primes the two exponents on inertia add to $c+s_q$, which is nonzero exactly when $s_q=c$. Every other prime $q\ge5$, $q\ne p$, is unramified in $\Omega$: at geometric order four the sign field $k$ already kills the projective involution; at the poles the projective $p$ inertia is trivial and no three-inertia is present. The dyadic and triadic bounds were checked for all characters in the spherical test. At $p$, use (1) and $\kappa^{N/3}=\tau$.

In the two-plane Weil model, use the matched torus weight $\gamma=\eta\tau^c$, with $\eta$ the quadratic character of $C$. A central weight $\psi$ is obtained by restricting to $R=\ker N_{\mathbf F_{p^2}/\mathbf F_p}$ a character $\beta$ of $C$; this restriction is $r\mapsto\beta([r])$. The physical label is $\kappa=\gamma/\beta$ and the finite type parameter is $\beta_0=\eta\beta=\tau^c\kappa^{-1}=\Omega_p^{-1}$. Either extension of $\psi$ can be used since they differ by $\eta$ and $2\mid N/3$. Then $\kappa^{N/3}=\tau$ selects exactly one eigenvalue at a fixed $r_0\in R$ of order three. Indeed $[r_0]$ generates $C[3]$, and $\psi(r_0)=\gamma([r_0])/\kappa([r_0])$. Denote the projector for this eigenvalue by $P_0$. This argument uses the inverse division label allowed by the genuine local transfer, while retaining the physical character itself. For the sign $-c$ in place of $c$, the same match would require $\gamma=\eta$; that right-plane eigenspace is absent.

Throughout $\sqrt D A_c\le p^{1-\epsilon}$ the spherical dyadic test and clean single-column argument supply a cuspidal $g$ for every such $\kappa$, including the Steinberg exceptions. It has nonzero toric central value and finite designated $\Omega^{\pm1}$ Mordell–Weil components. This includes the possible index-three image of the original point in the arithmetic deck, quadratic or trivial $\Omega$, and the additional CM field for an even deck. Consequently a true pole $q>p+1$ would imply
$$                  P_0 e_\gamma(\delta_x+\delta_{-x})=0             \tag{5}$$
in the same full-marked Schrödinger space over $\overline{\mathbf F}_q$, for $x\ne0$ giving the designated additive frequency. The two commuting projectors are the central order-three projector and the matched torus projector. The pole proof is on exactly the one cusp and group algebra from the three notes cited above, with (4) in place of their two-sign test.

## 2. Six Weyl translations at one pole

We give the fixed six-translation argument here to specify precisely what (5) asserts. Pass as before to $\operatorname{End}(V)$, where $V$ is the $p$-dimensional one-plane Weil space. The second-plane $\gamma$-projector selects a torus eigenline with vector $\phi\ne0$, since $\gamma\ne\eta$. The projected input is, up to a common nonzero factor, $(W(v)+W(-v))\phi$ with $v\ne0$. The central $(r_0,1)$ acts by conjugation by the order-three rotation on that plane, up to a scalar; $\phi$ itself is a torus eigenvector. Therefore (5) gives a linear relation between
$$           W(hv)\phi,\qquad h\in\mu_6\subset\mathbf F_{p^2}^1,      \tag{6}$$
in which the coefficients of all six translations are nonzero. The two signs have the same phase because the phase of a product realizing $\delta_x$ is quadratic in $x$.

We use the fixed-support lattice argument proved in [Independent Weyl translates and the original forward cubic conductor, §1](../notes/2026-12-07-independent-weyl-translates-and-the-original-forward-cubic-conductor.md). Its six-point case has the following short proof. In $\mathbf Z[\zeta_3]\subset\mathbf C$ view $\mu_6$ as six fixed complex numbers. The unit-norm elements $z/\bar z$ of $\mathbf Q(\zeta_3)$ are dense on the unit circle, by density of the field in $\mathbf C$. For every real unit direction $w$ choose such a rotation $t$ making the real numbers $\langle w,th\rangle$ all distinct. Only finitely many angles are forbidden. Continuity and compactness give finitely many $t_j$ and a constant $\delta_0>0$ such that for every $w$ one of these rotated six-point sets has a unique maximizer, separated from all the others by at least $\delta_0$. Choose a fixed lattice $\Lambda=b^{-1}\mathbf Z[\zeta_3]$ containing every $t_jh$ and $1,\zeta_3$. For all sufficiently large $p$ the rotations reduce to norm-one elements of $\mathbf F_{p^2}$ and $\Lambda$ reduces onto this entire field. Fix the embedding matching the rotation in (6).

If there were a relation supported on the six points, conjugate it by each $t_j$ in the Weil representation. Since $\phi$ is a torus eigenvector this gives the corresponding relations on $t_j\mu_6$, with nonzero coefficients. For $y\in\Lambda$ of large absolute value take $w=y/|y|$ and the maximizing point $t_jh_*$. Left multiply the relation by $W((y-t_jh_*)v)$, with arguments reduced at $p$. Its true Weyl phases are nonzero. This expresses $W(yv)\phi$ in terms of $W(y'v)\phi$ with $y'=y+t_j(h-h_*)$ and
$$                    |y'|^2\le |y|^2-2\delta_0|y|+O(1).$$
The implicit constant depends only on the fixed complex supports. Induction on squared lattice norm therefore bounds the dimension of the span of all $W(yv)\phi$ by the number of points of a fixed ball in $\Lambda$. But those reduced translations give every element of the finite phase plane, and their irreducible Heisenberg action over $\overline{\mathbf F}_q$ spans the full space of dimension $p$. For large $p$ this is impossible. The same proof would apply to a chosen subset by rotating its own support. This is independent of the residue characteristic $q>p+1$ and does not require a lower bound on an individual complex absolute value. It rules out (5), proving the integrality implication in (3).

## 3. The same six translations at the complex cusp

At the actual complex cusp choose the primitive first additive $p$-frequency, writing it as the norm of $x$ with the required fixed scaling. Give all finite representation spaces their invariant Hermitian inner products. The unitary identification with $\operatorname{End}(V)$, endowed with the Hilbert–Schmidt norm, sends $\delta_0$ to the identity divided by $\sqrt p$ up to a unit scalar. Thus the squared norm after both projections equals $1/(9p)$ times the squared norm of a sum of the six vectors in (6) with coefficients of modulus one and $\|\phi\|=1$. The oscillator autocorrelation estimate gives
$$             |\langle W(hv)\phi,W(h'v)\phi\rangle|
                           \le 2/\sqrt p\qquad(h\ne h').$$
This applies to every weight on a nonsplit torus except its absent quadratic weight. The difference of the two shifts here is nonzero. Hence the squared projected norm is at least $(6-60/\sqrt p)/(9p)$. [Gurevich–Hadani–Sochen, equation (I.1) and Proposition IV-B.1](https://people.math.wisc.edu/~sgurevich/IEEE-Journal.pdf#page=2).

Split this projection according to the at most $p+1$ orthogonal full central characters in the even part. At the same fixed cusp, at least one supplied $\kappa^{N/3}=\tau$ and its corresponding finite type $W_{\beta_0}$ have $\|e_b e_\kappa\|\gg p^{-1}$. This follows by applying the projection to $\delta_x+\delta_{-x}$, of norm $\sqrt2$ and lying in a single primitive $U$-weight, then using the equality of the norms of an operator and its adjoint. It requires no independent averaging in $\kappa,\beta_0$ and no different choice of cusp for the individual summands. For this choice the physical first coefficient has size at least $p^{-C}$ with polynomial finite normalization. Indeed the translates in $G=\mathrm{PGL}_2(\mathbf F_p)$ of a unit vector in the finite type form a tight frame with frame operator $|G|/\dim W_{\beta_0}$ by Schur orthogonality. Some translate followed by $e_\kappa$ pairs with the normalized primitive functional by at least $\|e_be_\kappa\|/\sqrt{\dim W_{\beta_0}}$. The first coefficient of the reference normalized newform in its full-level translate is one; passing from the normalized functional and vector to this reference only improves the lower bound by Cauchy–Schwarz. At $2$ take the spherical-old standard constituent, where the true two-weight has a primitive unit-root difference as first coefficient. The cusp-width factors and the Petersson norm of the finitely projected differential are polynomial in $p$. This argument applies to every $g$ with this chosen pair of labels.

## 4. Excluding the short directional product

Assume $D^{3/2} A_c\le p^{1-\epsilon}$, decreasing $\epsilon$ first if necessary. Then (3)'s first assertion gives integrality; R2065 for this original curve gives
$$
           1+h(J)\gg p^2/(\sqrt D\log^2(2D)).
$$
Choose the archimedean cusp corresponding to this elliptic curve and its actual marking. For $p$ large the local parameter there has absolute value at most $\exp(-c_1p/(\sqrt D\log^2(2p)))$, since its width is at most $2p$. The previous section applies at precisely this cusp. Keep one of the pairs with the polynomial lower bound there and its actual relative field. Set $R=\lfloor p^{\epsilon/4}\sqrt D\rfloor$. Then
$$
            \sqrt D\,a R^2\ll p^{1-\epsilon/2},\qquad
            p^{\epsilon/4}/2\le R\le p^{1/3}.
$$

In the spherical Brandt model for $B_{p,\infty}$ take all primes $R/2<r<3R/4$ outside $2paD$. The basic toric column is $w$ at multiplier order $\mathcal O_a$. For a descending $r$-target, comparison against a target of $T_n w$ with $1\le n\le R$ gives norms $Da^2r^2,Da^2n^2$ for the two oriented pure axes. The trace of their product is $-2Da^2rn+jp$ with $0<j<4Da^2rn/p$ unless the axes are parallel. The normalized oriented CM lift and its unique ascending $r$-edge give the original class in the parallel case. The all-maximal-orders bound in the [two-wild-places count](../notes/2026-12-07-the-two-ramified-cubic-places-of-the-original-bare-two-division-field.md) therefore gives $\ll Da^2R^4p^{-1+o(1)}$ bad candidates altogether out of $\gg \sqrt D a\, R^2 p^{-o(1)}$ candidates. This is $o(1)$ in proportion. There are $O(h_a R)$ candidates per prime, and $\gg h_aR^2/\log p$ in total, so $\gg R/\log p$ primes have a clean target. No splitting condition on $r$ is imposed; the two horizontal edges, when they exist, do not affect a clean target of conductor $ar$. The spherical choice at $2$ uses the full $a$ and only removes a finite marking from this count. At a clean target some coordinate is nonzero by the true toric weight and the principal-idèle stabilizer relation, just as for $r=n=1$. Thus the columns $T_rw$ give at least $k_0\gg R/\log p$ distinct Hecke systems in the toric support. At most one norm-character system is present; remove it, changing $k_0$ by at most one. Every remaining system has the required rank-zero character over its specific $H$.

We recall the integral trace estimate to specify which systems may be used simultaneously. For a fixed $\beta_0$ there are at most $Cp$ systems, since the multiplicity of its finite type in the cohomology of any fixed auxiliary marking and full $p$-level is $O(\dim W_{\beta_0})$, also for the finite Steinberg twist. This follows from the bounded generator count for the tame base modular curve as in R2067. Here $m=\operatorname{ord}\kappa$ is divisible by three because $\kappa^{N/3}=\tau\ne1$, so both $\beta_0$ and the two-marking weights have order dividing $m$. Work with $F_m=\mathbf Q(\zeta_m+\zeta_m^{-1})$. A pair and its inverse are cut out by the true finite-type central sum and the symmetric full deck operators $u^a+u^{-a}$. The exact real deck label generates $F_m$. The real finite-type center and the symmetric deck sum are used on simultaneous embeddings, so the ordinals of unrelated labels are not multiplied. All group sums and the necessary push-pulls, including those on both determinant components, have polynomial operator norm after their finite-group denominators are cleared. The short-integral-correspondence proof in R2062 and [the full cuspidal-character version, §4](../notes/2026-12-07-the-missing-physical-eigenlines-for-the-full-three-primary-rotation.md) gives a nonzero rational integral endomorphism $T$ supported on these $k_0$ good systems and their simultaneous conjugates, with
$$                    \log(2+\|T\|)\ll (p/k_0)\log p.               \tag{7}$$
In applying it, take all good systems in that slot; the torus-character weights and the toric sum are defined over the cyclotomic coefficient field, with inversion interchanging complex conjugates. The nonzero condition is the spectral support of this column and is stable over $F_m$ on the signed pair. Concretely the trace argument uses $m_0[F_m:\mathbf Q]$ variables and at most $(m_0-k_0)[F_m:\mathbf Q]$ unwanted-slot equations, where $m_0\ll p$ is the number of systems before imposing vanishing through good Hecke operators of polynomial index. The coefficients in the embeddings are polynomially bounded and the symmetric powers $\zeta_m^a+\zeta_m^{-a}$ have bounded conjugates. This is the joint trace estimate, including subtraction of the unwanted finite types; it does not use a separately primitive normalization for each form. A nonzero slot of this rational $T$ can be conjugated back to the chosen physical label, where it remains a nonzero slot and where the polynomial first-coefficient bound holds for every participating system.

Use the original arithmetic class $Z$ with $\sigma Z=u^t Z$. Each surviving component is restricted to its true character, so $TZ$ is torsion. For a geometric cusp $c_0$ on the same component, $T[P-c_0]$ is likewise torsion over $H\mathbf Q(\zeta_{2p})$. To kill it while preserving the surviving systems, put $M_0=2pD$ and choose by Linnik two distinct primes in the progressions $-1,M_0-1\bmod 2M_0$, both of polynomial size. Frobenius at each is outside the rotations of $H/k$ and has square one in the dihedral group; if that prime ramifies the residue degree still divides two. Its square is also trivial on the cusp cyclotomic field. Good reduction and Eichler–Shimura therefore give $T_l^2-(l+1)^2$ as an annihilator on the prime-to-$l$ part since $\langle -1\rangle$ is trivial. The product for the two primes annihilates all torsion, preserves the nonzero cuspidal slots by the Satake bound, and adds $O(\log p)$ to (7). This also works for the cyclic or Klein four degenerations of $H$. [Torsion annihilator and growing $D$ comparison](../notes/2026-12-07-the-directed-numerator-product-in-the-varying-two-division-rotation-comparison.md).

The resulting image of the path from $c_0$ to $P$ represents an integral period. The polynomial lower bound on nonzero periods of the source modular curve (R2062) applies to each arithmetic component: it is defined by a finite quotient of the same full $2p$-level cover of polynomial geometric degree. The initial path norm is $\ll p^C|t|$ in the cusp coordinate $t$. By (7),
$$
  (p/k_0)\log p\ll \frac{p\log^2p}{p^{\epsilon/4}\sqrt D}
        =o\!\left(\frac p{\sqrt D\log^2(2p)}\right).
$$
Thus the integral period is the zero vector. A surviving differential at the chosen original cusp, from the same physical $\kappa$, has first coefficient of modulus $\ge p^{-C}$ and polynomial Petersson norm as proved in §3. Its integral along this path cannot vanish for $0<|t|\ll\exp(-c_1p/(\sqrt D\log^2(2p)))$: the leading term has size $\ge p^{-C}|t|$ whereas the tail is $O(p^C|t|^2)$ by the fixed-radius cusp-disc Cauchy bound of R2062. This contradiction proves the second assertion of (3).

The integral noncube bound that uses the product of *all* active primes does not itself bound $A_c$: the complementary $A_{-c}$ can account for that product even after proving integrality. Here the definite divisional test, archimedean label and short-correspondence construction all use (4) for the same direction. The earlier oriented result with exponent $D^{5/4}$ chooses the direction canceled at a particular dyadic comparison and requires the dyadically selected local assumptions. Formula (3) chooses by the original local character at $p$ and has no dyadic hypothesis; when the two directions happen to agree the previous stronger $D$ exponent remains available under its stated assumptions.

## 5. Pairing the prime columns improves the discriminant exponent

With the same choice of $c$ and no other hypotheses, one has in fact
$$                         D^{5/4}A_c>p^{1-\epsilon}.                \tag{8}$$
Use the $\kappa$ selected at the original complex cusp in §3. The following count takes place at this single $\kappa$, in the complex Brandt space with its usual stabilizer-weighted inner product. Write $S=\sqrt D\,a$, and normalize the class sum $w$ by multiplying by its total class mass, so each transported summand has a fixed unit-vector normalization and a coefficient of absolute value one, up to the bounded CM unit index. This does not change any of its nonzero Hecke components.

At an auxiliary prime $r\nmid 2paD$ subtract the horizontal part of $T_rw$. There is no horizontal edge at an inert prime. At a split prime $r=\mathfrak r\bar{\mathfrak r}$ the two horizontal isogenies act on the entire weighted CM orbit by multiplication by the respective ideals. Reindexing the class sum, with its transported local weights, gives $(\Omega(\mathfrak r)+\Omega(\mathfrak r)^{-1})w$. Here the unnormalized spherical Hecke operator counts each edge once; replacing the two values by their inverses leaves this scalar unchanged. Thus the column $v_r$ of descending edges only lies in the same joint Hecke support as $w$. Each automorphic system contributes at most one dimension to the span of these columns: all good Hecke operators act by scalars on that system, including its possible old multiplicity.

For primes $r,s$ in $(R/2,3R/4)$ let $C_{rs}$ count ordered pairs of descending candidates with the same underlying supersingular target and nonparallel normalized embeddings, allowing the bounded special-fiber isomorphisms. Section 4 and the maximal-order count it cites give *for each pair of primes*
$$                 C_{rs}\ll p^{o(1)}Da^2rs/p.                     \tag{9}$$
Indeed, for a given nonparallel ordered pair $(X,Y)$, the order of the first normalized embedding has conductor $ar$ and that of the second has conductor $as$. Each normalized optimal embedding recovers its unique CM lift; on each side its unique ascending edge recovers the source and the descending label. Thus the bound for maximal orders containing $(X,Y)$ also bounds the number of actual ordered pairs up to a constant, with no $h_a$, $r$ or $s$ multiplier. The two-sided ideal ambiguity and the unit groups are bounded as in the proof of (3) of the two-wild-places count. The diagonal self-comparisons by a noncentral automorphism not preserving the embedding are likewise nonparallel and included in (9); an automorphism preserving it is in the order of conductor $ar>1$ and is central. Parallel comparisons force the same normalized lift, $r=s$, and the same descending label up to its CM unit symmetries. Those copies have the same phase by invariance under the stabilizing principal idèle. All these statements also apply with the spherical test at $2$. At the division place each class contributes a transported unit vector in dimension at most two. The inner product of any two of these vectors has absolute value at most a fixed constant, independent of the order of $\Omega$.

Let $G_{rs}=\langle v_r,v_s\rangle$ and $h=h_a$. There are $\asymp hr$ descending candidates in the $r$ column. For different primes, there are no parallel comparisons. For the same prime, removing the at most $O(C_{rr})$ labels in nonparallel comparisons gives singleton candidates; each contributes a norm bounded below by an absolute positive constant. In a stabilizer model, the same bound follows by removing candidates for which a noncentral special-fiber automorphism gives a nonparallel self-comparison. The remaining stabilizer is central and acts trivially. The diagonal upper estimate follows by summing the parallel terms and bounding each nonparallel term by its absolute value. Consequently
$$ \begin{split}
       hR-O(C_{rr})&\ll G_{rr}\ll hR+C_{rr},\\
                 |G_{rs}|&\ll C_{rs}\qquad (r\ne s)
 \end{split}                                                        \tag{10}$$
where the first lower estimate means $G_{rr}\ge c_0hR-C_1C_{rr}$ with fixed positive constants. Meanwhile $h=S p^{o(1)}$ in the logarithmic range at issue, with the lower bound given by Siegel and the upper by the imaginary quadratic class-number formula.

Suppose $S R^{3/2}\le p^{1-\delta}$ for a fixed $\delta>0$, with $R$ growing by a positive power of $p$. Then $C_{rr}=o(hR)$. There are $k\gg R/\log p$ auxiliary primes in the interval, after omitting those dividing $2paD$. The positive Hermitian Gram matrix on these primes satisfies
$$
 \frac{(\operatorname{tr}G)^2}{\operatorname{tr}(G^2)}
 \gg \frac{k}{1+k p^{o(1)}(SR/p)^2}\gg k .                        \tag{11}
$$
Here the denominator uses the *squares* of the off-diagonal absolute values in (9). By Cauchy–Schwarz on the nonnegative eigenvalues, the left side is a lower bound for the rank. Removing the possible one-dimensional norm system still leaves $\gg R/\log p$ different cuspidal Hecke systems carrying the required period for this fixed label. Neither independence of the class phases nor a moment over different local types is needed.

If (8) fails, take $R=\lfloor p^{\epsilon/8}\sqrt D\rfloor$. Then $S R^{3/2}\ll p^{1-13\epsilon/16}$ and $R\ll p^{2/5}$ (on decreasing $\epsilon$ to a fixed smaller positive value if needed). Integrality already follows from (3). Substituting the rank from (11) into (7) gives $(p/k_0)\log p=o(p/(\sqrt D\log^2(2p)))$, at the same physical label where §3 supplies a polynomial first coefficient. The final torsion and integral-period argument of §4 now proves (8). The older dyadic direction and (8) have the same discriminant exponent; their selections of the inertia primes and their local hypotheses differ.