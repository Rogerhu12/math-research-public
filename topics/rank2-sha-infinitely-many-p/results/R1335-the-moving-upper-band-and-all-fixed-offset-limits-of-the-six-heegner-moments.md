# R1335 — 六个原矩的移动高指标带及完整首阶极限

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-moving-upper-band-and-all-fixed-offset-limits-of-the-six-heegner-moments.md)。以下保留全部证明正文。

# The moving upper band and all of its fixed-offset limits in the original six Heegner moments

Let $p>7$ be a sufficiently large inert prime as in the [complete first-shell comparison](R1305-one-complete-first-shell-integral-for-the-original-heegner-derivative.md). Write $d=p+1$, choose $\pi^d=p$, and work over the unramified coefficient field of the original marked curve, enlarging it to split the separable reduced first shell if necessary. Normalize $v(p)=1$. Use the six *unaveraged* marked branches of the [integer trace](R1333-a-fixed-sextic-integer-trace-for-both-types-of-prime-in-the-original-heegner-test.md). Include each actual coefficient $c_i$ in its differential and choose its primitive $f_i$ to vanish at the center. The six-branch sum at multiples of six recovers the complete physical moment with its original fixed scalar. Below $M=dk$ with $k=p^h$, so $6\mid M$. Individual shifted indices need not be multiples of six and always refer to the displayed marked branch.

Use the strict tame parameter $u$ and the horizontal parameter $\tau$ of the first-shell comparison. With $s=u/\pi$, $z=s^d$, $Z=\tau^d/p$, there is an actual endpoint $a$ and a unit $\lambda=-1/a$ such that
$$
 L(z)=u/\tau=(1+\lambda z)V(z),\qquad Z=z/L(z)^d,\qquad V(0)=1,\quad V\equiv1\bmod p .
$$
Here $L,V,V^{-1}$ are overconvergent on the closed unit disk. Take $V$ and its logarithm on one radius greater than one as in that comparison. The function $f_i(\pi s)$ is overconvergent there after decreasing the radius if necessary. Indeed its differential has integral coefficients in the strict algebraic chart at every good tame prime. An antiderivative only introduces the integer Taylor index in the denominator, absorbed by the rescaling $\pi$. This also follows from the formal elliptic logarithm of the original centered point-map.

## Exact shear and the depth of the moving band

Put $\nu_i=Z_i/12$, with the same initial quasimodular scalars $Z_i$ as in the [six-center recurrence](R1330-a-universal-ramanujan-polynomial-at-the-six-fixed-physical-centers.md). In this paragraph $Z_i$ is a number and $Z$ alone is the shell coordinate. In the sheared uniformizer $v_i=\tau/(1-\nu_i\tau)$ put $h^\flat_{i,n}=[v_i^n]f_i$. Then
$$
 h^\flat_{i,n}=W_iU_{n-1}(Q_i,R_i)/n!,\qquad
 [\tau^M]f_i=\sum_{\ell=0}^{M-1}\binom{M-1}{\ell}\nu_i^\ell h^\flat_{i,M-\ell}. \tag{1}
$$
Indeed $\tau=v_i/(1+\nu_iv_i)$. The new density is $(1+\nu_i v_i)^{-2}G_i(\tau)$. Its weight-two logarithmic input is $(1+\nu_i v_i)^{-2}Z_i(\tau)-12\nu_i/(1+\nu_i v_i)$ by $G_i'/G_i=Z_i/6$. Its initial value is zero. The transformed weight-four and weight-six inputs are $(1+\nu_i v_i)^{-4}Q_i(\tau)$ and $(1+\nu_i v_i)^{-6}R_i(\tau)$. Differentiation verifies the same three Ramanujan equations and the same initial density $W_i$, proving the first equation. Substitution of $v_i$ in the primitive proves the second.

In the original algebraic parameter $t$, write $H(t)=t/\tau$. Lagrange inversion gives
$$
 n h^\flat_{i,n}=[t^{n-1}]\, (df_i/dt)(H(t)-\nu_i t)^n .
$$
Both factors have integral Gauss norm after $t=\pi x$ on $|x|\le1$, by the scaled period bounds and integrality of the marked differential. Before adjoining $\pi$, the coefficients belong to an unramified field. Consequently $v(n h^\flat_{i,n})\ge-\lfloor(n-1)/d\rfloor$. For $1\le\ell<M$, using $\binom{M-1}{\ell}/(M-\ell)=\binom M\ell/M$ and $\binom M\ell=(M/\ell)\binom{M-1}{\ell-1}$ proves
$$
 v\!\left(p^{k-1}\binom{M-1}{\ell}\nu_i^\ell h^\flat_{i,M-\ell}\right)
 \ge \lfloor\ell/d\rfloor-v_p(\ell).                                    \tag{2}
$$
This bound is termwise and before summing the six branches. In particular, for any fixed nonnegative integer $C$, all offsets $\ell\ge d(3h+C+1)$ have depth at least $2h+C$: $v_p(\ell)\le h+1$ since $\ell<dp^h$. For every fixed lower index $r$, the term with $M-\ell=r+1$ in (1) more directly has depth at least $k-1+v(h^\flat_{i,r+1})$. This includes the complete $Z_i^{M-1}$ contribution. Hence these terms alone give no arbitrarily deep lower bound for a fixed logarithmic donor from the first weight $p+1$.

For the bad-prime implication one can take $C\ge v_p(\alpha_{\rm old}\log_A P_0/p)+2v_p(b^d-1)$, increasing it by one if testing strict failure at a given depth, with notation as in the first-shell comparison. Indeed $F\in I^2$ gives
$v_p(p^{k-1}h_{B,M})\ge v_p(\alpha_{\rm old}\log_A P_0/p)+2h+2v_p(b^d-1)$ for all large $h$. The valuation of the fixed physical normalization is added if required. Thus (2) isolates an actual moving band of width $O(dh)$ at this precision. No uniform upper bound on the reference height valuation is used.

## A single-pole coefficient lemma

If $K(z)$ is meromorphic and overconvergent on the unit disk with its only pole possibly at $a$, of finite order, then
$$
 \lim_{k=p^h,\ h\longrightarrow\infty}
 \frac{[Z^k]K(z(Z))}{\lambda^k\binom{dk}k}
 = K(0)+\frac1d\operatorname{Res}_{z=a}K\,d\log Z .                       \tag{3}
$$
The inverse $z(Z)$ is the formal inverse at zero. All residues use the positively oriented algebraic residue convention. Put $t_*=1+\lambda z$. In Lagrange inversion the input to the coefficient of $z^{k-1}$ is $K'V^{dk}(1+\lambda z)^{dk}/k$. Split $K' V^{dk}$ into an analytic part on a slightly larger disk and a finite principal part $\sum_{j=1}^J c_j(k)t_*^{-j}$. These are continuous operations on the fixed pole-order space: multiply by $t_*^J$, expand around $a$, split off its Taylor polynomial through degree $J-1$, then divide by $t_*^J$. Translation to $a$ preserves every closed disk of radius $>1$. Thus the split respects $K' V^{dk}=K'+dk K'\log V+O(|k|_p^2)$ in that space.

For a fixed analytic input $H$ in this Lagrange numerator the limiting functional is $-\int_0^a H(z)\,dz$. Indeed its degree $n-1$ coefficient receives $\lambda^{-n}\prod_{j=1}^{n-1}(k-j)/\prod_{j=1}^{n}(pk+j)$ for $1\le n\le k$. At $k=p^h$ this has norm $|1/n|_p$ and limit $\lambda^{-n}(-1)^{n-1}/n$. The uniform exponential coefficient decay controls both tails and permits the same assertion for an analytic input converging uniformly on a slightly larger disk.

The input $t_*^{-j}$ has instead the exact normalized value
$$
 C_j(k)=\lambda^{-1}\frac{(pk)_{\underline{j-1}}}{(dk)_{\underline j}},
$$
where the subscript denotes falling factorials; the formula is used once $k>J$. The $j=1$ term is $1/(\lambda dk)$. There is no residue in $K'$ itself, and its product with $dk\log V$ contributes exactly $\operatorname{Res}_a(dK\log V)=-\operatorname{Res}_a K\,d\log V$ after division. For each $j\ge2$, $C_j(k)$ tends to $-p/(\lambda d(j-1))$ by canceling the initial factors $pk$ and $dk$. Write $K=K_{\rm reg}+\sum_{b\ge1}q_b t_*^{-b}$. The regular derivative contributes $K_{\rm reg}(0)-K_{\rm reg}(a)$. The terms with $j\ge2$ contribute $(p/d)\sum q_b$. The complete value is thus
$K(0)-K_{\rm reg}(a)-d^{-1}\sum q_b-\operatorname{Res}_aK\,d\log V$.
In the local parameter $t_*$ one has $dz/z=dt_* /(t_*-1)$ and $d\log Z=dz/z-d\,dt_*/t_*-d\,d\log V$. This gives (3), including all finite parts.

## Every fixed upper offset of the vertical Ramanujan polynomial

The points above $z=a$ in the $s$ disk are the $d$ roots $s_H^d=a$. At every such point $\chi=\pi/\tau=L(s^d)/s$ is an integral local parameter with unit derivative: the reduction of its numerator is $1+\bar\lambda s^d$ and the roots have unit derivative $d\bar\lambda s_H^{d-1}$. The inverse series on the open residue disk is integral after the unramified splitting extension. Write $\Phi_{i,H}(\chi)=f_i(\pi s_H(\chi))$, using the local inverse with $s_H(0)=s_H$. All evaluations below are in $|\chi|<1$; in particular $|\pi\nu_i|<1$. These germs have bounded coefficients, since $f_i(\pi s)$ is integral up to a fixed factor on the closed unit disk, translation is integral, and inversion of a series with integral coefficients and unit linear term is integral.

For every fixed integer $\ell\ge0$ the full upper-offset limit is
$$
 \lim_{k=p^h}\frac{p^{k-1}h^\flat_{i,dk-\ell}}{\lambda^k\binom{dk}k}
   =-\frac{\pi^\ell}{pd}\sum_H [v^\ell]\Phi_{i,H}(\pi\nu_i+v).             \tag{4}
$$
In particular this evaluates the fixed-offset limits of $W_i U_{dk-\ell-1}/(dk-\ell)!$ without replacing $W_i$ by another initial source.

First prove (4) without the shear, taking $\nu_i=0$ only in the parameter change while retaining the original germ. The rotation group on $s$ is $\mu_d$. Decompose the full function $f_i(\pi s)=\sum_{r=0}^{d-1}s^r J_r(z)$ by residue classes in its convergent power series. Set $w=\tau/\pi=s/L(z)$, so $w^d=Z$. The sum of terms of $w^\ell f_i(\pi s(w))$ with exponent divisible by $d$ is a function of $Z$, and in parameter $z$ it equals
$$
 K_\ell(z)= z^{(\ell+r)/d} L(z)^{-\ell} J_r(z), \qquad
 0\le r<d,\quad \ell+r\equiv0\bmod d .
$$
It has at most an order-$\ell$ pole at $a$ and $K_\ell(0)=0$; for $\ell=0$ the latter follows from centering. Furthermore $[Z^k]K_\ell(z(Z))=\pi^{dk-\ell}[\tau^{dk-\ell}]f_i$. To evaluate the residue, pull back to each $s_H$. The projection is unramified there, and $K_\ell$ is the average over the $d$ sheets of $w^\ell f_i$. In coordinate $\chi=1/w$, $d\log Z=-d\,d\chi/\chi$. Each individual residue therefore equals $-d[\chi^\ell]\Phi_{i,H}$. Combining their average with (3) proves the asserted unsheared limit.

For the shear expand the exact inverse of (1):
$$
 h^\flat_{i,M-\ell}=
 \sum_{j=0}^{M-\ell-1}\binom{M-\ell-1}{j}(-\nu_i)^j
                        [\tau^{M-\ell-j}]f_i .
$$
The unsheared Lagrange bound is the same with $\nu_i=0$ inside $H(t)-\nu_i t$. Thus the valuation of its $j$th summand after multiplying by $p^{k-1}$ is at least $\lfloor(\ell+j)/d\rfloor-v_p(M-\ell-j)$. For $1\le b=\ell+j<M$ this is bounded below by $\lfloor b/d\rfloor-1-\lfloor\log_p b\rfloor$. Indeed if $v_p(b)<h$ then $v_p(M-b)=v_p(b)$; otherwise $b\ge p^h$ and $v_p(M-b)\le h+1$. Also $\binom{dk}{k}$ is a unit by the base-$p$ digits of $dk$. These estimates justify the limit through the whole growing sum; $b=0$ contributes just its already evaluated limit. For fixed $j$, the binomial tends to $\binom{-\ell-1}{j}=(-1)^j\binom{\ell+j}{j}$. Substitution of the unsheared limit now gives exactly the Taylor translation in (4).

There is an exact check on the entire offset array. The coefficients $\binom{dk-1}{\ell}$ in (1) tend to $(-1)^\ell$, and (2) justifies summation through the limit. The resulting Taylor series at $\pi\nu_i$, evaluated at displacement $-\pi\nu_i$, recovers $-(pd)^{-1}\sum_H\Phi_{i,H}(0)$. The numerator sum over $i$ is zero by the original rank-two Hecke endpoint equality. This recovery includes every vertical $U$ offset in (1), with no branchwise vanishing assumption. The first derivative of the full sum still involves the first derivative of its vertical coefficients.

## The spherical cancellation in each term and the full first-order sum

Each $f_i$ here is centered at the *single canonical target center*. It is not centered separately at the first neighbors. Nevertheless
$$
                         \sum_H\Phi_{i,H}(\chi)=C_i                       \tag{5}
$$
is constant in $\chi$ for each of the six branches. Indeed each individual differential in the [six-branch construction](R1323-one-descending-three-isogeny-and-the-complete-six-physical-two-neighbors.md) is a fixed scalar times a fixed away-from-$p$ translate of the level-six differential on its prescribed determinant component. It belongs to the original $\pi_B$ with its spherical vector at $p$, or before the determinant twist to the $E_1$ spherical vector. Both have $a_p=0$ here. The determinant-component description is essential: on the full fine curves the good-prime correspondence transports the marking from the predecessor component to the target one. Equivalently the adelic spherical operator commutes with all the old translates, on the entire type including the determinant twist. Each individual summand is a translate, component restriction at the fixed CM target being taken after that construction.

On a characteristic-zero neighborhood of the actual predecessor the $d$ cyclic branches are étale in their source projection. On every one the target parameter $1/\tau$ equals the *same* constant times the predecessor horizontal parameter, by the common projective period change in [the original Hecke boundary](R1308-the-algebraic-hecke-boundary-of-the-complete-first-shell-integral.md). Thus evaluation with the same $\chi$ on all $d$ target disks gives exactly the local differential trace of this good-prime correspondence. It vanishes. The trace of primitives is therefore constant, and analytic identity continues that equality on $|\chi|<1$. Its value is $C_i=\sum_H f_i(\pi s_H)$ in the chosen centering. Only their full original numerator satisfies $\sum_i C_i=0$ up to its common physical normalization. Coefficients taken at a fixed quotient coordinate with *different*, rotated arguments $\zeta\chi$ on these branches do not represent this spherical trace.

In particular (4) is zero at every $\ell\ge1$ *separately for each* $i$; at $\ell=0$ it is $-C_i/(pd)$. The argument also proves this for an unshifted parameter. For all $\ell\ge1$ the meromorphic differential $K_\ell\,d\log Z$ has no residue: the one possible interior pole at $a$ has residue zero by the unsheared case of (4) and (5), and $K_\ell(0)=0$ cancels the pole at zero. It has an overconvergent meromorphic primitive $D_{i,\ell}$ vanishing at zero. To construct it integrate the finite polar Laurent polynomial at $a$ and the analytic remainder separately. The coefficient of the logarithmic term is zero. The denominators from integrating a power series preserve convergence on every strictly smaller overconvergence radius. Now
$$
 [Z^k]K_\ell(z(Z))=k[Z^k]D_{i,\ell}(z(Z)).
$$
Applying (3) gives the *first* unsheared upper-offset slope at $\ell\ge1$:
$$
 U_{i,\ell}=\lim_{k=p^h}\frac{p^{k-1}[\tau^{dk-\ell}] f_i}{k\lambda^k\binom{dk}k}
                =\frac{\pi^\ell}{pd}\operatorname{Res}_a D_{i,\ell}\,d\log Z .  \tag{6}
$$
For $\ell=0$, write $U_{i,0}$ for the analogous first jet after subtracting its nonzero possible constant $-C_i/(pd)$. Its existence follows from the analytic coefficient argument of the first-shell comparison. The same argument applies to each $J_0$, even before evaluating the endpoint. For $\ell>0$, no moving arithmetic reference quantity was divided out in (6).

Here are uniform bounds that allow first jets of the full offset arrays and the binomial weights to be summed. Choose $1<R<p$ sufficiently close to one that all the $J_r,V,V^{-1},\log V$ converge on $|z|\le R$ and $\|V-1\|_R<p^{-1/(p-1)}$. Its powers have norm one. For $0\le r<d$, $\|J_r\|_R$ has one fixed upper bound. For $K_\ell=z^{(\ell+r)/d}t_*^{-\ell}V^{-\ell}J_r$, the norm of $t_*^{\ell+1}K_\ell'$ on that disk is at most $C R^{\ell/d+C}$, with $C$ independent of $\ell$. Differentiation of the numerator, the fixed units and $t_*^{-\ell}$ only introduces integral integer factors. Multiplication by $\log V$ and $(\log V)^2$ respects the same bound after increasing $C$. For a pole of order $J=\ell+1$, translation $z\mapsto z+a$ preserves the radius and norm. Every coefficient of the finite principal part after the split in (3), as well as the full norm of the regular part, is bounded by this same bound times a constant independent of $\ell$: in variable $t_*$ subtract the first $J$ terms of $t_*^J K_\ell'$, then divide by $t_*^J$. The same split works after multiplying by $V^{dk}$ and taking its Taylor expansion in $k$ through any of the first three orders.

For $2\le j\le J<k=p^h$ the functions $C_j(k)$ in (3) factor as
$$
 -\frac{p}{\lambda d(j-1)}
     \frac{\prod_{b=1}^{j-2}(1-pk/b)}
          {\prod_{b=1}^{j-1}(1-dk/b)} .
$$
Each factor differs from one in norm at most $|k|_p p^{\lfloor\log_p j\rfloor}$. Their product through first order incurs error $O(|k|_p^2(j+1)^2)$ before multiplication by its prefactor. For $j=1$, use the expansion of the simple-pole coefficient through order two, with an $O(|k|_p^3)$ remainder *before* division by $k$. For the regular analytic part, the proof of the coefficient lemma gives the same first-order estimate as in the first-shell comparison: the degree $n-1$ factor, after its constant and linear terms, has error at most $|k|_p^2(n+1)^3$ for $n\le k$. At $n>k$, exponential decay absorbs every polynomial, also after division by $|k|_p^2$. The constants here are uniform in $\ell$ after inserting the preceding norm bound. Thus, for $\ell+1<k$, the normalized unsheared offset coefficient has its constant and linear terms with error bounded by
$$
 C |k|_p^2 |\pi|^\ell R^{\ell/d}(\ell+2)^C .
$$
The same bound without $|k|_p^2$ holds for the two jet coefficients separately. In particular $|\pi|R^{1/d}<1$.

Apply the exact inverse shear formula in the proof of (4). For $\ell+j<h^2$ and $h$ sufficiently large all its binomials have a first jet with polynomial coefficient and polynomial second-order error constants in $\ell+j$. Explicitly expand $\binom{dk-\ell-1}{j}$ as $\sum_{b=0}^j\binom{-\ell-1}{j-b}\binom{dk}b$. The first factors are integral; for $1\le b\le j$ the others equal $(-1)^{b-1}(dk/b)\prod_{a=1}^{b-1}(1-dk/a)$. Their first-order remainders are bounded by $C |k|_p^2(j+1)^2$. The discarded tail $\ell+j\ge h^2$ of the full double sum has norm $o(|k|_p^2)$, by the explicit uniform exponential-times-polynomial bound preceding (4), integrality of both binomial weights and $|\nu_i|\le1$. The same is true for the convergent constant and first jet tails by $|\pi|R^{1/d}<1$. These estimates permit first-order passage through both finite expanding sums in (1). The nonarchimedean norm bounds a finite or convergent sum by its greatest term, independently of the number of pairs of indices.

Write $\dot S^\flat_{i,\ell}$ for the first jet of $p^{k-1}h^\flat_{i,dk-\ell}/(\lambda^k\binom{dk}k)$ along $k=p^h$, after removing its constant in (4). Formula (5) kills every positive-offset constant. There is no first derivative from the $\ell=0$ binomial, whose value is identically one. Since $\binom{dk-1}{\ell}|_{k=0}=(-1)^\ell$, one obtains the entire original numerator slope, in the fixed six-branch normalization,
$$
 \sum_i\sum_{\ell\ge0}(-\nu_i)^\ell\dot S^\flat_{i,\ell}.                \tag{7}
$$
For $\ell\ge0$, the separate slopes also obey
$\dot S^\flat_{i,\ell}=\sum_{j\ge0}\binom{\ell+j}j\nu_i^j U_{i,\ell+j}$. This follows from the inverse shear with the same estimates: the derivative of its binomial multiplies a zero constant whenever $\ell+j>0$. At $\ell=j=0$ the binomial is identically one. In particular (6) supplies the complete positive-offset input in (7). Summing the translation back gives the exact check $\sum_\ell(-\nu_i)^\ell\dot S^\flat_{i,\ell}=U_{i,0}$. The surviving first slopes depend on the original characteristic-zero Hecke integral; (5) offers no vanishing claim for those slopes or proof that their original combination is nonzero infinitely often.
