# R2169 — The true inert weight reflection and the carry-free transport of the complete mixed angular table

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md)。以下保留全部证明正文。

# The true inert weight reflection and the carry-free transport of the complete mixed angular table

Use the coefficient-$225$ curve and the two real degree-$360$ theta sections $C,S$ in the common scalar-five chart of the [mixed finite table](../notes/2026-12-08-the-linear-tangent-moment-of-the-mixed-table-and-the-original-supersingular-first-digit.md). Divide the actual rank-zero reference by its value at the origin throughout. Write
$$
 c_j=[z^j]C,\qquad s_j=[z^j]S,\qquad c_0=0,\qquad s_0=1 .
$$
These are ordinary Taylor coefficients in the Néron coordinate. Both series are invariant under the sixth roots of unity. All primes below are sufficiently large good inert primes outside the fixed old exclusions. Put $e=p+1$, $N=e/6$ and $\delta^2=-3$. Valuations use $v(p)=1$.

## Reciprocal Fourier moments on the actual slopes

Write $a(\lambda,k)\in K=\mathbf Q(\delta)$ for the original ordered mixed table, with $N_{K_p/\mathbf Q_p}\lambda=-1$ on the Teichmüller slopes and $k\in\mathbf F_p$ the wild tangent. Fix the physical tangent origin and its centering $\widetilde k\in[-(p-1)/2,(p-1)/2]$. Define
$$
 m(\lambda)=\sum_k\widetilde k\,a(\lambda,k),\qquad
 b(t)=\frac16\sum_{\bar\lambda^6=t}{\rm Tr}_{K/\mathbf Q}(\delta m(\lambda)).
$$
The variable $t$ runs over the $N$ roots of $t^N=-1$. Complex conjugation sends $(\lambda,k)$ to $(\bar\lambda,-k)$ on the actual pair, without exchanging its two sections. Centering gives $\overline{m(\lambda)}=-m(\bar\lambda)$. Thus each summand before the fiber average is the rational number $\delta(m(\lambda)+m(\bar\lambda))$. Clearing the fixed alphabet denominators makes $6b(t)$ an integer. Since $\lambda\bar\lambda=-1$, conjugating the slope induces $t\mapsto t^{-1}$. We have $b(t)=b(t^{-1})$ in characteristic zero, and in the residue field $t^p=t^{-1}$.

Define the normalized moments $M_i=N^{-1}\sum_{t^N=-1}b(t)t^i$ in the residue field for every integer $i$. Then
$$
 M_{-i}=M_i=M_i^p,\qquad M_{i+N}=-M_i .                                  \tag{1}
$$
There is one nonzero local scalar $L_p$ such that
$$
 M_0=2L_p c_e,\qquad
 M_i=L_p(c_{e-6i}s_{6i}-c_{6i}s_{e-6i})\quad (0<i<N).                   \tag{2}
$$
In fact the mixed table on one slope gives $m(\lambda)\equiv-e\kappa_p P(\bar\lambda)$, where $\kappa_p$ is the common unit of the physical tame frame and
$$
 P(Y)=c_e+\sum_{0<j<e,\ 6\mid j}c_{e-j}s_jY^j .
$$
The conjugate-slope evaluation uses $\lambda=-1/\bar\lambda$. All exponents are even. Thus its contribution is $P(\bar\lambda^{-1})$. Writing $t=\bar\lambda^6$, the identity $t^N=-1$ gives the reduced polynomial of $b(t)$ with constant $2L_pc_e$ and coefficient $L_p(c_{e-6i}s_{6i}-c_{6i}s_{e-6i})$ at $t^i$, for $L_p=-\delta e\kappa_p$. Summation against $t^{-i}$ extracts precisely that coefficient, and (1) supplies either sign. In particular nonvanishing of the mass is the actual first-digit sufficient test for finiteness of the whole usual $p$-primary group. Its vanishing leaves higher digits to be tested.

For comparison, the individual Hurwitz jets $u_j=C^{(j)}(0)$ cannot themselves serve as moments on this finite torus after scalar period normalization. The [supersingular curvature](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md), with the degree changed to $360$, gives $u_{e+j}\equiv(j+1)\gamma u_j$ for a unit $\gamma$. The sixth and twelfth jets of $C$ are both nonzero by its fixed scalar dilation from the degree-$90$ section, so they are units for all sufficiently large $p$. A common scalar period forcing a common multiplier for the $e$-shift would give $7\gamma=13\gamma$. Formula (2) uses the specific mixed products.

## A single characteristic-zero array

For $r>0$ divisible by six and $0\le j\le r$ divisible by six, define
$$
 B_{r,j}=\frac{c_{r-j}s_j-c_js_{r-j}}{s_r} .                             \tag{3}
$$
We use this expression only when $s_r\ne0$. This holds for every $r=de$, $d\ge1$, at all retained inert primes. The array is defined from the two fixed sections, with no study-prime input. Let
$$
 \beta=360p[z^e]\log(\sigma(z)/z),
$$
a unit. For $r=de$, write $j=ae+h$, $0\le h<e$. If $h>0$, then $a<d$ and
$$
 \frac{B_{de,ae+h}}{p\,d{d-1\choose a}}
       \equiv \frac{c_{e-h}s_h-c_hs_{e-h}}{\beta}\pmod p.                \tag{4}
$$
If $h=0$ and $2a\ne d$, then
$$
 \frac{B_{de,ae}}{p{d\choose a}(d-2a)}
       \equiv \frac{c_e}{\beta}\pmod p .                                  \tag{5}
$$
Both quotients are integral even when their explicit divisors include further powers of $p$. For $h=0$, $2a=d$, the alternating entry is identically zero. Equations (4) and (5) hold for arbitrary $d$, including all base-$p$ carries. Taking $a=0$ in (5) gives the characteristic-zero ratio $c_{de}/s_{de}$ at every multiple of $e$.

Here is a proof which keeps the common scalar $\beta$ in both slots. For either $F=C,S$ put $f_j=[z^j]F$ and $w_j^F=[z^j]\exp(-\beta z^e/p)F$. The [corrected sigma estimate, (3)](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md) gives
$$
 v(w_j^F)\ge-\lfloor j/(5(p-1))\rfloor .
$$
Its hypotheses hold for the two equal-degree sections in this unshifted sigma frame: $t^{360} F/\sigma^{360}$ is regular integral at the origin outside fixed primes, and the isolated coefficient in the logarithm of $(\sigma/z)^{360}$ is $\beta/p$. For $0\le h<e$ define the restricted Newton series, with $(X)_l=X(X-1)\cdots(X-l+1)$,
$$
 D_{F,h}(X)=\sum_{l\ge0}(X)_l(p/\beta)^l w_{le+h}^F .
$$
The Gauss valuation of the $l$th term is at least $l-\lfloor(le+h)/(5(p-1))\rfloor$. This tends to infinity. For large $p$ it is at least one for $l\ge1$, and at least two for $l\ge2$. Indeed $le+h<(l+1)(p+1)$, with $3(p+1)<5(p-1)$, and the lower bound thereafter increases weakly by at least one on each two-step interval. For $h=0$ the same inequalities suffice. Thus
$$
 D_{F,h}\equiv f_h\pmod p,\qquad
 D_{C,0}(X)\equiv (p/\beta)c_e X\pmod {p^2}.
$$
Here $w_h^F=f_h$ for $h<e$, and $w_e^C=c_e$ since $c_0=0$. At every integer $a\ge0$, direct multiplication by the formal exponential gives the exact equality
$$
 D_{F,h}(a)=a!(p/\beta)^a f_{ae+h}.                                     \tag{6}
$$
In particular $D_{S,0}$ is a unit in the restricted algebra, so $s_{de}\ne0$. Put $\Phi=D_{C,0}/D_{S,0}$. It has $\Phi(0)=0$ and
$$
 \Phi(X)\equiv (p/\beta)c_e X\pmod {p^2}.
$$

For $h>0$ the two complementary indices have residues $h,e-h$ and block indices $a,d-a-1$. Substitution of (6) into (3) gives, after exactly the division in (4), the cross product of the two corresponding pairs of $D$-values divided by $\beta D_{S,0}(d)$. This gives (4). For $h=0$ the two block indices are $a,d-a$. The exact value of the left side of (5) is
$$
 \frac{D_{S,0}(a)D_{S,0}(d-a)}{D_{S,0}(d)}
       \frac{\Phi(d-a)-\Phi(a)}{p(d-2a)}.                               \tag{7}
$$
The divided difference of an integral restricted series is integral at any pair of integral arguments, by the identity for each difference of monomials and convergence. Applying this after subtracting the indicated linear term of $\Phi/p$ proves (5), including all near-coincident arguments.

## A full-precision reading on every resonant pair near the center

If $p^k\mid a,d$, $k\ge0$, and $d\ne2a$, formula (7) strengthens to
$$
 \frac{B_{de,ae}}{p{d\choose a}(d-2a)}
          \equiv \frac{\Phi'(0)}p\pmod {p^{k+1}} .                       \tag{8}
$$
Every coefficient of degree at least two in $\Phi/p$ is in $p\mathcal O$. In the divided difference at $x=d-a,y=a$ its degree-$n$ term is divisible by $p^{1+(n-1)k}$. Also $D_{S,0}(0)=1$, $D_{S,0}\equiv1\bmod p$, so the prefactor in (7) is $1\bmod p^{k+1}$. This proves the estimate, uniformly even when $d-2a$ has arbitrarily large valuation. The limit is the native one. In fact the exact [degree-$360$ Newton weights](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md) differ from our $D_{F,0}(X)$ only by the common factor $(\beta/\beta_0)^X$ on both sections, where $\beta_0$ is the pole coefficient of the common translated rigidifier and $\beta/\beta_0\equiv1\bmod p$. This follows from (6) at the positive integers and continuity. Their ratio is exactly $\Phi$. If a different nonzero-mass reference is taken for the signed comparison, the two ratios differ by a restricted unit nonzero at zero, and their slopes have the same vanishing because the target has zero mass. The [signed comparison for the coefficient-$225$ section](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) therefore gives $\Phi'(0)\ne0$ precisely when the entire usual $p$-primary group is finite. For example $a=p^k$, $d=3p^k$ gives only interior entries of the same rational array for this full-precision limit.

## The reciprocal Gram matrix and a simultaneous rational test

Put $L=\lceil N/2\rceil$. Inversion on $t^N=-1$ has $L$ orbits: the only possible fixed element is $-1$, present exactly for odd $N$. Consider any $m\ge1$ and the $m$ by $m$ matrix with $1\le i,j\le m$
$$
 K_{ij}=M_{i+j}+M_{i-j}-{\bf1}_{i=j}M_0 .
$$
Before the diagonal subtraction the entries are the normalized pairing of $t^i+t^{-i}$ with $t^j+t^{-j}$ against $b(t)$, divided by two. Each inversion orbit gives at most one rank. Consequently
$$
 M_0=0\Longrightarrow {\rm rank}\,K\le L,\qquad
 M_0\ne0\Longrightarrow {\rm rank}\,K\ge m-L.                          \tag{9}
$$
The two ranges are disjoint for $m>2L$.

One can realize (9) on one rational matrix at all the chosen divisors of a fixed common weight $r$. To spell out the normalization, choose $24m<r$ and a nonempty finite set $\mathcal P$ of retained inert primes with $p+1\mid r$. Fix $1\le l\le2m$ and use the entry $B_{r,6l}$. For each $p\in\mathcal P$ take $d=r/e$, $6l=ae+h$. The inequality $6l<r/2$ excludes the identically zero resonant midpoint. In (4) let $D_{p,l}=p d{d-1\choose a}$ and $\epsilon_{p,l}=(-1)^a$ when $h>0$. In (5) take $D_{p,l}=p{d\choose a}(d-2a)$ and $\epsilon_{p,l}=2(-1)^a$ when $h=0$. Equations (1), (2), (4), (5) give
$$
 \epsilon_{p,l}B_{r,6l}/D_{p,l}
           \equiv M_l/(\beta L_p)\pmod p .
$$
All entries are rational in the common real Néron chart for these sections. Equivalently one can carry out the construction over their fixed field of definition and at its indicated places. Define $H_l=\prod_{p\in\mathcal P}p^{v_p(D_{p,l})}$. Choose an integer $u_l$ by the ordinary Chinese remainder theorem with $u_l\equiv\epsilon_{p,l}H_l/D_{p,l}\bmod p$ for each $p\in\mathcal P$. Then $X_l=u_lB_{r,6l}/H_l$ is integral at all the chosen places and realizes exactly these moments with the same nonzero scale at each place. Form
$$
 \mathcal K_{ij}=X_{i+j}+{\bf1}_{i\ne j}X_{|i-j|},
$$
where the second term is omitted when $i=j$. This is a single characteristic-zero matrix with reduction $K/(\beta L_p)$ at each indicated prime. In particular the ranks (9) hold for it. Its construction requires $p+1\mid r$ and provides no archimedean or exterior denominator bound on its minors sufficient for cross-prime nonvanishing. The first-digit rank distinction and the characteristic-zero endpoint limit (8) concern different precisions.
