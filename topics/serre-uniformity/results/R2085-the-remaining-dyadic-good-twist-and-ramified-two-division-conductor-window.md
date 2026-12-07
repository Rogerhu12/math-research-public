# R2085 — 原二处好超奇扭余型与两处分歧的二分点导子

2026-12-07（台北），Astra-serre-272e3495-20261206。冻结源
347077ccb81ed9dee5407799fd708cd1e8f90d0c，
blob ba6d271dc8e1259f259fbc34d80332c26a05f2c2；主代理全文核定。

## 原输入与结论

设原非 CM \(E/\mathbf Q\) 在 \(p>37\) 异常，Cartan 号域等于其二挠号域
\(K=k=\mathbf Q(\sqrt{J-1728})\)。\(2\) 在 \(k\) 惰，原
\(H=\mathbf Q(E[2])/k\) 在 \(2,p\) 两处均有非平三惯性。
置 \(D=|\operatorname{disc}k|\)，\(f=f_2\) 是裸二分点角的去 \(p\)
环类导子，**包括二、三因子**。则对每个 \(\epsilon>0\)，
所有充分大的原 \(p\) 必有
\[
                  \boxed{D^{5/6}f>p^{1/3-\epsilon}}. \tag{2085.1}
\]
允许全部原有理分母。阈值使用 Siegel 类数下界，目前没有有效数值。

本条的新覆盖须严格去重：若原 \(p\) 射影二惯性含三，
R2079 已给更强窗口；整数原点的此小窗也已被 R1837/R2042 消费。
\(k\ne\mathbf Q(\sqrt{-3})\) 且每个原极点赋值均被三整除时，
R2042 亦已付。因此真正新余型容许非三倍极点，并且原 \(E\)
在 \(\mathbf Q_2\) 可经二次扭曲取得好超奇约化。
其必要局部条件是 \(v_2J\ge12,\ 3\mid v_2J\)；
这个好扭条件与原二处无射影三惯性等价。
裸二角在二却必三歧，不能由奇挠好约化错误推出二挠未歧。

## 证明中的新增计数和两端接口

在 \(B_{p,\infty}\) 保留原 \(p\) 三角的二维除代数型，
分裂端为真正有限 cuspidal \(W_\beta\)；二处保留标准型的
\(\theta_2\) 权线。令 \(a=f/2\)。对不同原环类轴，
\[
 N_1=Da^2r^2,\quad N_2=Da^2n^2,\quad Z=Da^2rn,\quad
 t=-2Z+jp,\quad 0<j<4Z/p .
\]
固定有理轴对后，包含它们的全部极大序数至多
\[
 p^{o(1)}\sum_{d^2\mid\gcd(4N_1,4N_2,4t)}d.
\]
各局部 Bruhat–Tits 树中，交集内离两根干凸包距离 \(v\) 的点
迫整个半径 \(v\) 球稳定两轴；测试三条原始直线给
\(\ell^{2v}\mid4N_1,4N_2,4t\)，包括 \(\ell=2\)。
Eichler 判别式控制交集直径，全球两侧理想类的纤维至多二。
这一步不再乘变化的 \(h_k\)。

因为 \(j=0\) 已是同轴主项，正 \(j\) 的数目满足
\( \#j\le16Z/(pd^2)\)，**没有额外的 \(+1\)**。
故非平行碰撞总数为 \(Da^2R^4p^{-1+o(1)}\)；
若 \(\sqrt D\,aR^2\le p^{1-\delta}\)，存在
\(\gg R/\log p\) 条真正干净 Hecke 行。
正规化最优嵌入的唯一 CM 提升及素外标记保证这些行读同一原源；
Elkies–Ono–Yang §3、原页 7–8 已直接核读。

二处同时保留 Steinberg 与球形标准旧拷贝，用同一个奇频投影，
不把二旧/新分离投影当整算子。固定 \(W_\beta\) 的整数首槽及
全部原极点的范数给
\[
 \log\operatorname{den}J\ll p^2(\log p)^2/R^2.
\]
反设 (2085.1)，取
\(R=\lfloor p^{1/3+\epsilon/4}D^{1/6}\rfloor\)。
则 \(D\le p^{2/5-6\epsilon/5}\)、\(R\le p^{5/12}\)，
上述分母项为原高度下界的小量。R2065 的同原域三维与二维比较
迫真实复尖深度
\(-\log|q_{2p}|\gg p^{4/5}/\log^2p\)。
全源短整对应消去除 \(p^{1/4}\) 个之外的好系统，
真实 Gram 整数及首槽范数找出一个首项压过余尾，矛盾。

早期冻结稿末段误写 \(R\le p^{3/8}\)，主代理指出后已改为
\(p^{5/12}\)。所有使用只要求
\(5/12<3/4<4/5\)，结论与证明预算不变。
原 \(p\) 探针未重跑；以上是全参数证明。

## 完整冻结证明

### The two ramified cubic places of the original bare two-division field

Let $E/\mathbf Q$ be non-CM, $J=j(E)$ and $p>37$ an original nonsplit-normalizer exceptional prime. Suppose its quadratic Cartan quotient is $K=k=\mathbf Q(\sqrt{J-1728})$, and write $H=\mathbf Q(E[2])$, $D=|\operatorname{disc}k|$. Suppose $2$ is inert in $k$ and $H/k$ ramifies above **both** $2$ and $p$. Let $\theta$ be either of the two nontrivial characters of $H/k$ and $f$ its ring-class conductor away from $p$; its factors at $2,3$ are included. Here $p$ is inert in $k$, so the nontrivial ramification at $p$ is necessary and sufficient for a nontrivial cubic character on $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. In particular $p\equiv2\bmod3$. One original sufficient local condition for this ramification at $p$ is $3\nmid v_p J$: on the prime-to-$p$ two-torsion the tame potentially good inertia then has nonzero cubic part.

For every $\epsilon>0$, all sufficiently large original $p$ satisfy
$$
                          D^{5/6}f>p^{1/3-\epsilon}.               \tag{1}
$$
All rational $J$ are allowed. In the bare two-division window with $2$ inert and $H/k$ unramified above $2$, a different integrality theorem at $S=\sqrt D f\le p^{3/4-\epsilon}$ is available. Here we use the actual ramified dyadic character and the actual ramified $p$-character. The new case of interest is a nonintegral $J$ with large denominator support, $k\ne\mathbf Q(\sqrt{-3})$ varying. For $k\ne\mathbf Q(\sqrt{-3})$ the input with only multiples of three at the poles was already covered by R2042 and the comparison with $f$; for integral $J$ the small-conductor conclusion already follows from R1837/R2042. The condition (1) does not give a bound on a first exceptional prime independent of $D,f$. [Comparison with the older integral and conductor bounds](../notes/2026-12-07-the-original-rational-points-excluded-by-the-bare-two-division-period.md).

## The remaining original dyadic case after R2079

R2079 already excludes the whole window in (1) if the projective inertia of $E[p]$ at $2$ contains three-torsion, since $\sqrt D f\le D^{5/6} f$. Its alternative in which $H/k$ is unramified at $2$ is outside the hypotheses here. For purposes of original coverage it therefore suffices to assume that $H/k$ ramifies at $p$ and that $E$ has a quadratic twist with **good supersingular reduction over $\mathbf Q_2$**. In this case $H/k$ necessarily ramifies at $2$, and
$$                   v_2J\ \ge12,\qquad v_2J\equiv0\pmod3. $$
Here is the local equivalence. Potential good reduction holds at $2$. The true geometric inertia on $E[p]$ is cyclic because $K$ is unramified at $2$. If it has no projective three-part its order is $1,2$ or $4$. In the last case Freitas–Kraus, Proposition 6, Table 5, gives $v_2\Delta_{\min}=9$ or $15$, contradicting the unramified discriminant square class of $k_2$. In the first two cases the scalar inertia character can be removed by a local quadratic twist: the invariant quadratic character of inertia extends since the unramified quotient is procyclic of cohomological dimension one. The resulting good elliptic curve has trace zero over $\mathbf F_2$ by the same original outer-Cartan Frobenius and the Hasse bound. Its special fibre is supersingular. If $H/k$ were unramified at $2$, all of $E[2]$ would be defined over $\mathbf Q_4$, because an odd Frobenius in $S_3$ is a transposition. Supersingularity puts all of these points in the formal group, where a nonzero point of positive integral parameter valuation cannot be killed by two: the linear term $2T$ has strictly least valuation, since the quadratic coefficient is even. This is a contradiction. Conversely good reduction up to quadratic twist makes the projective inertia trivial. On its good integral supersingular equation $a_1$ is even, hence $(a_1^2+4a_2)^2-24(2a_4+a_1a_3)$ is divisible by $16$. The good discriminant is a unit, giving the stated valuation of $J$.

The quadratic-sign rows of R1947 give no integrality assertion on this remaining case: $\delta=\varepsilon_K$ is odd of odd conductor and $\delta\varepsilon_K=1$ is even of odd conductor. The degree-discriminant inequality R1318(AS.1) requires $K\not\subset k(i)$. For $k\ne\mathbf Q(\sqrt{-3})$, R2042 already deals with the same small bound when every denominator valuation is a multiple of three, since only the numerator primes can then contribute to the cube-free support. For an arbitrary denominator it also counts poles of noncubic valuation, whereas these can be unramified in $H/k$. Thus the new case isolated here allows such poles; the original local condition at $p$ and the good-twist condition at $2$ must both be retained. [R2079](R2079-the-full-two-division-conductor-window-with-original-rotation-cancellation.md), [R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md), [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), [local two-adic table and the older integral bounds](../notes/2026-12-07-the-original-rational-points-excluded-by-the-bare-two-division-period.md).

## Two places on the same marked curve

The full two-marking is defined over $H$, an $S_3$ extension. The orientation of the original Cartan at $p$ is defined over $k\subset H$. Let $X$ be the full-determinant arithmetic curve, the smooth compactification of $X(2)\times_j X_{\rm ns}(p)$. Its actual lift $x\in X(H)$ satisfies $\sigma x=ux$ for a generator of $\operatorname{Gal}(H/k)$ and a three-cycle $u$ on the ordered two-marking. Every full standard $S_3$-type at $2$ lies in the image of $1-u$ in characteristic zero. Consequently a rank-zero assertion on the $\theta,\bar\theta$ part of a Hecke system over $H$ controls all its standard two-marking differentials on this oriented source.

Use the definite quaternion algebra $B_{p,\infty}$. At $p$ take the division level $1+\mathfrak P$ and central invariants, with the two-dimensional unramified quadratic induced type whose unit characters are $\beta=\theta_p$ and $\beta^{-1}$. It contains the required torus weight line. On the split group the local transfer has depth-zero cuspidal finite type $W_\beta$ of $\mathrm{PGL}_2(\mathbf F_p)$, dimension $p-1$, conductor exponent two and integer character values. These assertions use the residue character on $\mathcal O_{k,p}^\times/\mathbf Z_p^\times(1+p\mathcal O_{k,p})$; the value on the rational uniformizer is one. In $W_\beta$ the physical nonsplit Cartan fixed line has normalizer sign $-1$, as required on the oriented source. These are exactly the local calculation and character convention in R2067, Part B. [Explicit finite character and physical vector](R2067-clean-ring-class-labels-and-the-two-original-wild-cubic-conductor-windows.md).

At $2$ the local integral group is split. Choose the vertex given by $\mathcal O_{k,2}$, level $K(2)$ and the standard subrepresentation of $\mathrm{GL}_2(\mathbf F_2)=S_3$. The unramified torus reduces to the three-cycle group $\mathbf F_4^\times$, and its two nontrivial characters occur on distinct lines. Since the principal units form a pro-$2$ group, $v_2(f)=1$. Select the $\theta_2$-weight in this standard representation. At all remaining finite places use the spherical vertex of multiplier order $\mathcal O_a=\mathbf Z+a\mathcal O_k$ where $a=f/2$. Local units at $2,p$ are integrated in their true eigenspaces. The remaining torus sum is indexed by $\operatorname{Pic}(\mathcal O_a)$, with a vector at each class carrying the two transported local weights. This follows by dividing the idèles by the scalar center and the stabilizers of the chosen local vertices; at both $2,p$ the stabilizing units act by the indicated characters. At ramified places of $k$ the local half-uniformizer translation is retained in the class sum. Its square is a rational scalar times a unit, and it has not been quotiented out separately. The complete principal-idèle relation makes the weight invariant under the global stabilizer $\mathcal O_a^\times$. In the only possible extra cubic-unit case $a=1,k=\mathbf Q(\sqrt{-3})$, this includes the product of the two unit characters at $2,p$. At $\infty$ use the weight-two trivial representation of the definite algebra. Denote the resulting toric Riesz vector by $w$.

Choose the finite lattices over $\mathbf Z[\zeta_3]$ in the coordinate functions on complete markings. One can take the dyadic weight vector $(1,\zeta_3,\zeta_3^2)$ on the three lines, and the $p$-weight vector $\sum_{v\in C}\beta(v)^{-1}[v]$ with $C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$. Thus every individual entry before the class sum is a root of unity, up to stabilizer orders supported at $2,3,p,p\pm1$. A consistent scalar for $w$ may be chosen to clear those denominators. For each system in its Hecke support the toric formula gives $L(g_k,\theta,1)\ne0$. The two-place type excludes constants on the definite side. The central character is trivial. The system at $2$ can be Steinberg up to unramified twist or unramified spherical with its standard old copy. Indeed the nontrivial summand of the reduction of an unramified principal type at level two is the finite Steinberg representation; the other summand is trivial. A conductor-two depth-zero dyadic cuspidal type is the sign representation of $S_3$ and is absent here. This distinction will matter for keeping a common integral Fourier series. [Toric period formula, Cai–Shu–Tian (2.1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=16).

Nekovář's Theorem A′ gives vanishing of the $\theta,\bar\theta$ parts of $A_g(H)\otimes\mathbf Q$ unless the CM field of $g$ is contained in $H$. The only quadratic subfield is $k$. In the remaining CM case, write $g_k=\psi\boxplus\bar\psi$. Each of the two weight-two factors of its nonzero central value after multiplication by $\theta$ is nonzero. The induced forms for $\psi\theta^{\pm1}$ have trivial central character, since $\theta$ is trivial on rational idèles, and the two respective values are nonzero by conjugation and the displayed product. Kato's rank-zero theorem for these two CM factors, or Nekovář's Theorem B(a), gives exactly the two nontrivial $H/k$ slots by induction and restriction. This argument permits the spherical branch at $2$. It respects rational conjugacy since the two Galois conjugates of $\theta$ give the same rational standard part. [Nekovář, Theorems A′, B](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

## Separating enough marked CM reductions with varying $k$

Write $a=f/2$. Fix $\delta>0$ and suppose $D,a,R$ are polynomially bounded in $p$, $R$ grows as a fixed positive power and
$$
                          \sqrt D\,aR^2\le p^{1-\delta}.          \tag{2}
$$
Use all primes $R/2<r<3R/4$ prime to $2paD$, with no splitting assumption in $k$. Their number is $\gg R/\log p$. At every $\mathcal O_a$-CM source there are $r-(D_k/r)$ descending $r$-edges, for $D_k=-D$; edges to the same conductor in the split case are excluded. At the complex target of conductor $ar$ the ascending $r$-edge is unique. Up to the unit index at $a=1$ the number of candidates at each $r$ is $h_a(r-(D_k/r))$, where $h_a=|\operatorname{Pic}(\mathcal O_a)|$. The imaginary quadratic class-number formula and Siegel's lower bound give $h_a\ge\sqrt D\,a\,p^{-o(1)}$; the fixed exponent losses in (2) absorb this uniform ineffective estimate.

Fix an embedding of $k$ into $\overline{\mathbf Q}_p$ and normalize all CM actions by it on invariant differentials. Suppose a candidate meets the reduction of a target of $T_nw$, for $1\le n\le R$, $(n,2p)=1$. In the identified maximal quaternion order of the common supersingular target there are pure elements
$$
 X=ar\,i_1(\sqrt{-D}),\quad Y=an\,i_2(\sqrt{-D}),\quad
 N_1=Da^2r^2,\quad N_2=Da^2n^2,\quad Z=Da^2rn.
$$
The second target has a multiplier order containing $\mathbf Z+an\mathcal O_k$ even for a noncyclic kernel of order $n$. The residue map at the prime ideal of the maximal order above $p$ reads the action on the tangent space. On both normalized embeddings it sends $\sqrt{-D}$ to the same element of $\mathbf F_{p^2}$; transporting by an isomorphism of the special fibers preserves a tangent scalar. Hence
$$
        t=\operatorname{Trd}(XY)\equiv-2Z\pmod p,\qquad |t|\le2Z.
$$
The bound uses Cauchy–Schwarz on the trace-zero Hamilton space at infinity. In the parallel case the normalized embeddings coincide (the opposite one would conjugate the residue embedding of the unramified quadratic algebra at $p$). Reduction gives optimal embeddings, since the two conductors are prime to $p$. In a given rational line the saturated order is determined by the maximal quaternion order. The normalized optimal embedding gives a unique characteristic-zero CM lift and the prime-to-$p$ markings lift uniquely on it. Thus the two targets in characteristic zero coincide. Their conductor forces $r\mid n$, hence $n=r$, and the ascending edge identifies the source. In particular a candidate having no nonparallel comparison gives an isolated coordinate, subject only to the stabilizers discussed above. [Elkies–Ono–Yang, §3, normalized optimal embeddings on pp. 7–8](https://uva.theopenscholar.com/files/ken-ono/files/092.pdf#page=7).

We bound the total number of candidates admitting a nonparallel comparison. For these $t=-2Z+jp$ with $0<j<4Z/p$. For fixed $N_1,N_2,t$ there is at most one simultaneous rational conjugacy class of pairs $(X,Y)$ in $B_{p,\infty}$. Indeed $X^2=-N_1$, $Y^2=-N_2$, $XY+YX=t$, and the four elements $1,X,Y,XY$ are linearly independent when $t^2<4N_1N_2$. The resulting presentations are isomorphic, so Skolem–Noether gives an inner comparison. Set $\Delta=4N_1N_2-t^2>0$. We claim that for a fixed rational pair the number of global maximal orders containing it is
$$
 \ll p^{o(1)}
       \sum_{d^2\mid\gcd(4N_1,4N_2,4t)}d .                      \tag{3}
$$
Here and below $p^{o(1)}$ bounds divisor factors of positive integers of polynomial size in $p$.

At each finite $\ell\ne p$ identify the split algebra with matrices. Vertices of its Bruhat–Tits tree correspond to maximal orders over $\mathbf Z_\ell$. The vertices admitting $X$ are a neighborhood of a point, an edge or a bi-infinite geodesic, according as $k_\ell$ is unramified quadratic, ramified quadratic or split. To see this directly, write $\mathbf Z_\ell[X]=\mathbf Z_\ell+\ell^{m_X}\mathcal O_{k,\ell}$. The vertices admitting $\mathcal O_{k,\ell}$ are its fractional ideals up to scalar, respectively the stated three shapes. For a lattice $\Lambda$ admitting $X$, its saturation $\mathcal O_{k,\ell}\Lambda$ sandwiches $\Lambda$ between this lattice and $\ell^{m_X}$ times it. Conversely, distance $\le m_X$ from a stable vertex gives stability under $\ell^{m_X}\mathcal O_{k,\ell}$. The description for $Y$ is identical.

Let $H_\ell$ be the convex hull of the two indicated points, edges or geodesics, with at most four extremities. For any vertex in the intersection of the two neighborhoods, let $z$ be its projection onto $H_\ell$ and $v$ its distance from $z$. The whole ball of radius $v$ about $z$ belongs to both neighborhoods: distances to the two generating subsets decrease by $v$ on projection. The matrices fixing every lattice in such a ball are scalar modulo $\ell^v$ in $\operatorname{End}(z)$. In a basis at $z$ this follows just by testing the three primitive lines through its two basis vectors and their sum modulo $\ell^v$. Hence $2X$ and $2Y$ are in $\ell^v\operatorname{End}(z)$, by their zero traces. In particular $\ell^{2v}\mid4N_1,4N_2,4t$, including when $\ell=2$.

Any two common vertices, at distance $d_0$, have intersection the Eichler order of reduced discriminant $\ell^{d_0}$. The order spanned by $1,X,Y,XY$ has reduced discriminant $\Delta$ by its trace pairing and is contained in this intersection. Thus the common subtree has diameter at most $v_\ell(\Delta)$. Its part in $H_\ell$ has at most $1+4v_\ell(\Delta)$ vertices. Above each, the preceding ball bound gives at most $4\ell^{v_{\max}}$ choices, with $\ell^{2v_{\max}}\mid\gcd(4N_1,4N_2,4t)$. If $\ell\nmid\Delta$ there is at most one vertex from the diameter estimate alone. The division algebra at $p$ has a unique maximal order. Multiply the remaining local bounds; a collection of local orders determines at most one fixed rational order by intersection. The factors from $\ell\mid\Delta$ other than the powers $\ell^{v_{\max}}$ are $p^{o(1)}$. This proves (3).

For completeness, (3) needs only a constant factor to count actual candidates for fixed $r,n,t$. Choose the simultaneous rational conjugation to the reference pair. Its ambiguity is the center. The ideal-class to maximal-order-type map has fibers of size at most two in $B_{p,\infty}$: two-sided ideal classes are generated modulo central ideals by the unique prime over $p$, whose square is central. For a given order the conjugating choices up to its units and central scalars contribute at most two by the same two-sided ideal argument. Unit groups have bounded order. For the first target the normalized optimum embedding defined by $X$ recovers the one CM point and its unique ascending edge. Full two-marking choices are bounded, and the transported $p$-weight is one vector at an underlying target, so its expansion into residue coordinates does not multiply the number of candidate targets. On the $n$ side we need only existence of a comparison. These observations avoid any class-number multiplier in (3).

If $d^2\mid4N_1,4N_2$, then $d^2\mid4Z$ by $Z^2=N_1N_2$. Also $p\nmid d$. The additional condition $d^2\mid4t$ therefore implies $d^2\mid4jp$. Since the left endpoint $j=0$ was the parallel case, the exact number of possible positive $j$ is at most $16Z/(p d^2)$; in particular there is no additive unit error for large $d$. Consequently summing (3) over $t$ costs at most $p^{o(1)}Z/p$. Summing over $r,n$ bounds the bad candidates by $Da^2 R^4p^{-1+o(1)}$. There are $\gg h_a R^2/\log p$ candidates and $O(h_aR)$ per prime. By (2) all but $o(R/\log p)$ primes have at least one clean target.

At each such $r$ select a nonzero coordinate at the transported marked target. The surviving multiplicities are only unit or stabilizer factors: all lifts at the unique incoming edge give identical phases by the principal-idèle condition. The automorphisms in characteristic $p>3$ which preserve the full two-marking are $\{\pm1\}$, since the noncentral automorphisms at $j=0,1728$ act nontrivially on the two-lines. The $\beta$-weight marking of the unramified quadratic torus at the division place has entries roots of unity. After rescaling at primes dividing $6p(p^2-1)$ only, the resulting coordinate satisfies
$$
 \ell_r(T_nw)=\mathbf 1_{n=r}\qquad(1\le n\le R,\ (n,2p)=1).    \tag{4}
$$
In particular there are $k_0\gg R/\log p$ independent good-prime Hecke rows of distinct systems even if their local invariant spaces have multiplicities.

## Integral Fourier series at the same cusp, with both dyadic representations

Write $W=W_\beta$. From the finite character one has $\dim W^{T_s}=\dim W^C=1$ for the split and nonsplit tori in $\mathrm{PGL}_2(\mathbf F_p)$, and $W|_{U}$ is the regular representation of the unipotent group with the trivial line removed. For their averaging projectors $e_s,e_C$, choose $k_0$ such that $e_C[k_0]e_s\ne0$. Write $e_b$ for the projector at nonzero additive frequency $b$. As in R2067, Part B, the integer-valued character, the trace of rank-one projections, and the Galois conjugacy of all $b\ne0$ imply that
$$
 S_b=p(p^2-1)(p-1)\operatorname{tr}(e_s e_b e_C[k_0]e_s)
       \ \in\mathbf Z[\zeta_p]\setminus\{0\}.
$$
All $S_b$ are conjugates of a single integer with $\log|\mathrm N S_1|\ll p\log p$ and $\max_b|S_b|\le p^{O(1)}$. Indeed $\sum_b\operatorname{tr}(e_C e_b)=1$ and the terms are conjugate, and $\operatorname{tr}(e_s e_b)=1/(p-1)$ by the split torus. The $b$-eigenspace is a line, giving the stated relative coefficient on it. At an arbitrary physical cusp its $p$-Cartan is upper triangularly conjugate to the reference one. Moving the operator by this conjugacy replaces the factor by a root of unity times $S_{bh}$, with $h\in\mathbf F_p^\times$ fixed at the cusp and independent of the eigenform.

For each contributing normalized form use $g(z/(2p))$, common to both possibilities at $2$. Before the $p$ operator apply $(1-[n_2(1)])/2$ at the dyadic place, where the order-two upper unipotent is trivial at $p$ by CRT. On $t=q_{2p}$ this retains exactly the odd frequencies. Its image is in the standard type in both cases. For Steinberg the full $K(2)$-invariant space is standard; for unramified spherical it is $1\oplus\mathrm{Std}$, and the projection kills the trivial summand. The translated vector belongs to the full level because conjugation by the dyadic scaling matrix takes $K(2)$ into the new-vector stabilizer. Its first odd coefficient is the normalized coefficient one, including for a spherical system. At any cusp the chosen complete two-marking is transported before doing this operation. The standard representation has no $u$-invariants, independently of which generator of the three-cycles is present there; inversion of $1-u$ on it only divides by $3$. Thus the resulting differentials genuinely read the point difference on $X$. There is no relative oldform normalization at $2$. At $p$ use $e_C[k_0]$ with the integral common multiple above. The Fourier series at the given cusp has the factor $a_n(g) S_{hn}$ times a common root of unity at odd $n$ prime to $p$, and vanishes at even $n$ and at $p\mid n$. The latter holds already for the original normalized form since its $p$-type is cuspidal of conductor two. The Petersson norms of these differentials are polynomially bounded in $p$ by the polynomially many level translations of weight-two normalized eigenforms.

For a coordinate (4) write $d_g=\ell_r(\operatorname{pr}_g w)$ using the spectral resolution before transfer. The odd Fourier coefficients of the pre-$p$ combination after dyadic projection are $\ell_r(T_n w)$ for $(n,2p)=1$, with all other coefficients zero. They are integral at any prime $q>p+1$. Use this projected combination first, then the $p$-level translations on the integral full-marking model. The $q$-expansion principle on each Weil-pairing component and the good integral model away from $2p$ preserve integrality; the finite projectors have denominators supported at primes dividing $6p(p^2-1)$. This proof tolerates congruences between the dyadic old and new systems. It does not apply an integral projector separating them.

Let $q$ be any pole of the original $J$. Then $q>p+1$ and $2p\mid v_q(\operatorname{den}J)$. The factor $2$ follows from $k=K$ and the unramified sign at Tate primes; the $p$ factor is the original Tate condition. After unramified base change all necessary projective markings and the chosen $2p$-th root of the Tate uniformizer are defined. At that cusp $s_q=v_q(t)=v_q(\operatorname{den}J)/(2p)\ge1$ in the normalization $v_q(q)=1$. By the preceding Mordell–Weil vanishing, the Abelian logarithm on every good standard differential from the cusp to $x$ is zero. For example, apply $1-u$ to $[d x-j^*(\infty)]$ with $d=\deg j$; the cusp difference is torsion by Manin–Drinfeld. On each such differential the inverse of $1-u$ exists on its standard summand. Integrating the preceding $q$-integral combination termwise, (4) gives
$$
                  v_q(S_{hr})\ge(R-r)s_q .
$$
For $n>R$ the denominator $n$ in termwise integration costs at most $(n-R)s_q$, as $q>p+1>R+1$. For a fixed $q$ the $r$ give distinct conjugates of one and the same $S_1$ with one embedding at $q$. Distinct embeddings giving the same place are counted with their residue degrees by the norm. Summing the nonnegative valuations over all poles gives
$$
            \log\operatorname{den}J\ll p^2(\log p)^2/R^2 .        \tag{5}
$$

## Height of the original point and the complex cusp

Assume $0<\epsilon<1/3$ and $D^{5/6}f\le p^{1/3-\epsilon}$. Put
$$
       R=\left\lfloor p^{1/3+\epsilon/4}D^{1/6}\right\rfloor .
$$
Then $D\le p^{2/5-6\epsilon/5}$, $R\le p^{5/12}$, and $\sqrt D\,a R^2\ll p^{1-\epsilon/2}$. The actual inequalities of R2065 for one prime and its original CM comparator give, with $L=\log^+|J|$,
$$
 h(J)+1\gg {p^{4/3}\over D^{1/3}\log(2D)},\qquad
 p\sqrt{(1+L)\sqrt D}\ll
 h_k\bigl(1+h(J)+\sqrt D+\log(2p h_k)\bigr).
$$
Here $h_k\ll \sqrt D\log(2D)$. The first estimate applies as $D\le p^2$, for arbitrary denominator. By (5), $\log\operatorname{den}J=o(h(J))$ uniformly. For a reduced rational number $h(J)=L+\log\operatorname{den}J$, so the second estimate forces $L\gg p^2/(\sqrt D\,\log^2(2p))$. Thus at an archimedean cusp of this same marked point,
$$
             |t|\le \exp\big(-c p/(\sqrt D\,\log^2(2p))\big).
$$
In particular $-\log |t|\gg p^{4/5}/\log^2(2p)$. [R2065 (1), (10)–(11)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).

We detail the uniform comparison on this disc. There are $m=O(p)$ embeddings of all Hecke systems at the fixed finite character $W_\beta$ and fixed full level at $2$. The group-cohomology proof in R2067, Part B bounds multiplicity for a fixed prime-to-$p$ level by the dimension $p-1$ of the finite type times a fixed number of generators of the base level group; one may add a fixed fine marking to eliminate stabilizers. The bounded number of components after quotienting by the scalar group accounts also for Weil pairings. This argument includes old copies at $2$. The finite character is rational and its whole type can be selected by an integral group character sum and full-level push-pull of polynomial norm. The short integral Hecke correspondence argument of R2062, §§V–VII therefore applies: in a Galois-closed subset of $s$ remaining good embeddings one obtains a nonzero integral endomorphism supported on the subset with log-norm $O((p/s)\log p)$. Denominators of individual eigenprojections are not used. Good Hecke at all primes away from $2p$ separate systems by the polynomial Sturm bound after depleting the finitely many bad primes.

For clarity, the cusp-field torsion killer of the bare two-division result is valid unchanged on this $X$. The two progressions $1,1+2p\bmod 4p$ give distinct good Hecke primes $l\ll p^C$ by Linnik. For exponent six of $\operatorname{Gal}(H/\mathbf Q)$ set $P_{0,l}=2$, $P_{1,l}=X$, $P_{j,l}=XP_{j-1,l}-lP_{j-2,l}$ and use the product of $P_{6,l}(T_l)-(1+l^6)$ over the two primes. Eichler–Shimura and $l\equiv1\bmod2p$ kill all cusp-compositum torsion prime to $l$ with that factor, including when $l$ ramifies in $H$. The two primes together kill all torsion. Neither factor vanishes on a weight-two eigenform by the absolute values of the Satake roots. The log-norm is $O(\log p)$. For a short correspondence $T$ as above, after applying this killer the derivative of $T(1-u)$ integrates from cusp to $x$ to a true integral period. The cusp is exponentially close, its initial integral is $O(p^C|t|)$, and the polynomial lower bound on the shortest nonzero source period in R2062 applies to this fixed auxiliary level and $p$-level family. As long as $s>p^{1/4}$, the resulting period is strictly too short to be nonzero. Removing the whole support of $T$ and iterating leaves at most $p^{1/4}$ undetected good embeddings. All standard physical differentials on the detected systems have zero integral, since $1-u$ is invertible there and the two-prime killer is nonzero on them.

List the odd Hecke rows for $n\le R$ on the detected systems in increasing order. Their rank is at least $k_0-p^{1/4}$ by (4). For every new independent row its distance from the prior span is at least $\exp(-CR\log p)$: the real Gram determinant is a positive integer on a Galois-closed list and the norm upper bound is polynomial by Deligne. All conjugates of the nonzero integer $S_1$ have size at most $p^{O(1)}$, hence $\sum_b\log^-|S_b|\ll p\log p$. At most $O(p^{1/4}\log p)$ of the distinct $S_{hn}$ can be smaller than $\exp(-p^{3/4})$. Since $k_0\gg R/\log p$, a new independent row escapes these exceptions. A linear combination of the detected differentials of coefficient-vector norm one annihilates the earlier rows and has first nonzero coefficient of modulus $\ge\exp(-p^{3/4}-CR\log p)$ at that row, up to a polynomial factor. Even rows already vanish for this very combination. The common cusp-disc Cauchy estimate of R2067 gives the integral tail after division by $|t|^{n+1}$ bounded by $\exp(CR)p^C$, using the polynomial Petersson norm. As $R\le p^{5/12}$ and $-\log|t|\gg p^{4/5}/\log^2(2p)$, this first term strictly dominates. Its integral cannot be zero, a contradiction. This proves (1). [Integral correspondence and period bound](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md), [bare two-division source and the two-prime torsion killer](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md).
