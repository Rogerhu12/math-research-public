# R2280 — Genuine adjacent denominators, their exact primewise slopes and a common two-window test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md)。以下保留全部证明正文。

# Genuine adjacent denominators, their exact primewise slopes and a common two-window test

Write $q_n=c_n/v_n$ for the rational full positive-weight ratio of $s_{225}$ and $a_{5625}/a_{5625}(0)$. Fix a positive six-divisible step $H$ divisible by the principal tame order of one sufficiently large inert prime $\ell$ and by the tame order of a fixed split prime with unit reference on its principal branch. Then every $q_{Hk}$ for $k\ge1$ is defined and nonzero. Use the actual adjacent ratios, their reduced positive denominators and their absolute reduced numerators
$$
 R_k=\frac{q_{H(k+1)}}{q_{Hk}},\qquad D_k=\operatorname{den}(R_k),
 \qquad B_k=|\operatorname{num}(R_k)|.
 \tag{1}
$$
In particular $D_k$ is taken after division of the two genuine ratios and reduction to lowest terms.

At a retained prime $p$, set $e_p=p-\chi_{-3}(p)$ and write $F_p(T)$ for the original integral principal ratio with $F_p(0)=0$. Put $d_p=\operatorname{ord}_0 F_p$ and $b_p=v_p(q_{e_p})$. The [two-type positive-weight calculation](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md) gives $1\le d_p\le b_p<p-1$ away from fixed exclusions. The condition $d_p=1$ is equivalent to finiteness of the whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$. In what follows enlarge the fixed excluded set to include primes at most $H$ and the finitely many nonunit primes of the two nonzero $H$th full moments.

**Exact slopes.** For every remaining prime there are integers $j_0(p),c_p$ such that
$$
                    v_p D_{e_p p^j a}=d_p j+c_p
   \qquad(j\ge j_0(p),\ a\ge1,\ p\nmid a).                         \tag{2}
$$
Thus every sufficiently large retained prime occurs to unbounded exponent in genuine reduced adjacent denominators. The valuation of the ratio of two such denominators at consecutive depths is eventually exactly $d_p$.

**One common finite-window reading.** Put $K=(m+1)!$, $P_m=\prod_{p\le m}p$ and
$$
 J_m(L)=\gcd_{1\le a\le m}D_{aL},\qquad V_m=\frac{J_m(KP_m)}{J_m(K)} .
 \tag{3}
$$
At every nonexcluded $p\le m$ one has
$$
                   d_p\le v_p(V_m)\le b_p .
 \tag{4}
$$
At each fixed such prime $v_p(V_m)=d_p$ for all sufficiently large $m$. Hence a single factor $p$ in the reduced numerator of (3) certifies actual usual primary finiteness whenever $p\le m$ is retained. The union of these finite-stage readings is exactly the retained finiteness set. The construction uses two gcds of positive integers and no local marking in their definition.

**Global size of the adjacent denominators.** For every $A_0,\epsilon>0$ the actual ratios satisfy
$$
       \#\{1\le k\le X:h(R_k)\le A_0\log X\}
                              \ll_{H,A_0,\epsilon} X^\epsilon,       \tag{5}
$$
where $h$ denotes the absolute logarithmic rational height. Moreover
$$
 \frac{\sum_{k\le X}\log D_k}{X\log X}\longrightarrow+\infty,
 \qquad
 \frac{\sum_{k\le X}\log B_k}{X\log X}\longrightarrow+\infty .      \tag{6}
$$
Both statements in (6) hold on any fixed relative interval $[\eta X,X]$ with $0<\eta<1$. This separates the arithmetic sizes of genuine denominators and numerators, whereas (5) by itself only controls their maximum. The sums in (6) range over all positive indices and all prime factors of the corresponding integers.

## The upper neighbor at a principal index

For every retained nonexcluded $p$ and every positive $n\equiv H\bmod e_p$ the two sections have a unit **ratio** $q_n$ at $p$. At an ordinary prime the full moments of both sections at $H$ are units. The positive Hasse recurrence $h_{j+p-1}(S)\equiv a_p h_j(S)\bmod p$, with $a_p$ a unit, propagates both units to every $n=H+te_p$, $t\ge0$. See the [ordinary restricted-power recurrence](../notes/2026-12-12-the-irreducible-projective-jet-locus-its-affine-cone-and-algebraic-independence-at-polynomial-weights.md).

At an inert prime use ordinary Taylor coefficients in the common degree-$360$ scalar dilation of the two sections. The same dilation in the two slots leaves their full derivative ratio unchanged. Write $F$ for either section, $f_j=[z^j]F$, and $w_j=[z^j]\exp(-\beta z^{e_p}/p)F$ with the common unit $\beta$ of the [carry-free mixed table](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md). For $H<e_p$ its restricted series is
$$
       T_{F,H}(X)=\sum_{l\ge0}(X)_l(p/\beta)^l w_{le_p+H}.
$$
Here $(X)_l=X(X-1)\cdots(X-l+1)$. The cited corrected sigma bound gives $v_p(w_j)\ge-\lfloor j/(5(p-1))\rfloor$. At all sufficiently large $p$ every term with $l\ge1$ is divisible by $p$ throughout $\mathbf Z_p$, and the series converges uniformly. Indeed $le_p+H<(l+1)(p+1)$, giving $l-\lfloor(le_p+H)/(5(p-1))\rfloor\ge1$ and tending to infinity with $l$. Its reduction is the constant $w_H=f_H$. This is a unit for both sections after the fixed exclusions, since $p>H$ and the fixed scalar dilation is a unit. Expanding the exponential back gives
$$
          f_{te_p+H}=(\beta/p)^t\,T_{F,H}(t)/t!
                \qquad(t\ge0).
$$
The scalar and factorial cancel between the two sections, proving the unit assertion. This argument allows arbitrarily many base-$p$ carries in the upper neighbor.

In particular, whenever $e_p\mid k$, the lower weight $Hk$ is principal and the upper weight $H(k+1)$ has unit ratio. The principal lower ratio has positive valuation by $F_p(0)=0$. Hence
$$
                           v_p D_k=v_p(q_{Hk}) .
 \tag{7}
$$
In the native weight variable let $f_p(z)=F_p(\exp(z\log u_p)-1)$, with $v_p(\log u_p)=1$. Its first nonzero coefficient is $[z^{d_p}]f_p$. At $z=H e_p p^j a$, $p\nmid a$, that term uniquely minimizes the valuation once $j$ is sufficiently large, uniformly in $a$. The ordinary separate Euler correction is a unit, and the inert interpolation is exact. Because $p\nmid H e_p$, (7) yields (2) with $c_p=v_p([z^{d_p}]f_p)$.

## Removing accidental zeros of individual samples

Write $F_p(T)=\sum f_i T^i$ and $\nu_{p,r}=\min_i(v_p(f_i)+ri)$ for integral $r\ge1$. At each such radius the first face is nonzero with all exponents in $[d_p,b_p]$. For $e_p\mid L$ the samples $q_{HaL}$ have valuation at least $\nu_{p,1+v_p L}$ and reduce, after dividing by this power of $p$, to the first-face polynomial evaluated at the residue of $a$, using $u_p^{HL}-1$ to set its scalar. This is the initial-face formula of the positive-weight calculation. Since $p\nmid H$ and $b_p<p-1$, some $1\le a\le p-1$ attains the minimum. For every nonexcluded $p\le m$, both $K$ and $KP_m$ are divisible by $e_p$. By (7),
$$
 v_p J_m(K)=\nu_{p,r},\qquad v_p J_m(KP_m)=\nu_{p,r+1},
              \qquad r=1+v_pK.
$$
Every active index at either radius is at least $d_p$, and one may use an index of size at most $b_p$ minimizing at $r$ as an upper test at $r+1$. This gives (4). At a fixed prime $r\to\infty$ with $m$, so eventually $d_p$ is the only active index at both radii. This proves all the claims for (3).

Write $\vartheta_m=\sum_{p\le m,\ {\rm retained}}\log p$, with the enlarged fixed exclusions understood. If for some $\delta>0$ an unbounded sequence of windows satisfied
$$
        \sum_{\substack{p\le m\\{\rm retained}}}v_p(V_m)\log p
                                      \le (2-\delta)\vartheta_m,     \tag{8}
$$
then $\sum_{p\le m,\,d_p=1}\log p\ge\delta\vartheta_m$ on that sequence. This follows by charging one unit of $\log p$ at every retained prime and another at every multiple center. The prime number theorem gives a positive upper relative prime density under (8). A strict upper bound of this kind for the true gcd quotient remains open.

## Counting small actual adjacent ratios on the whole inert disk

Fix the inert $\ell$ in the choice of $H$. On its principal disk put $f(z)=F_\ell(\exp(z\log u_\ell)-1)$. The meromorphic function
$$
                         \Psi(x)=f(H(x+1))/f(Hx)
$$
has the exact value $R_k$ at every positive integer $x=k$. It is transcendental over $\mathbf C_\ell(x)$: the two distinct true translates are algebraically independent over $\mathbf C_\ell(X,\log X)$ in the multiplicative weight coordinate, by the [additive-shift theorem](../notes/2026-12-12-additive-shift-independence-of-the-actual-theta-ratios-and-many-distinct-unit-tame-centers.md). Substituting $X=\exp(Hx\log u_\ell)$ is locally an invertible analytic change and $\log X=Hx\log u_\ell$. An algebraic relation for $\Psi$ on any subball would clear to a forbidden relation of the two translates by analytic continuation.

Cover $\mathbf Z_\ell$ by finitely many rational residue disks on each of which one of $\Psi,1/\Psi$ is analytic with bounded Gauss norm in the rescaled parameter on the closed disk. At a common zero of numerator and denominator remove their common order locally, then take the chart with nonzero denominator. Shrinking about each center and using compactness gives the finite cover. Rational height is unchanged by reciprocal. On a fixed chart write $\psi$ for its analytic choice and take the $J=(D+1)^2$ functions $x^i\psi(x)^j$, $0\le i,j\le D$. They are linearly independent by transcendence.

There is a constant $C_D$ on this chart such that every nonzero linear combination of these functions has at most $C_D$ zeros in the disk. Indeed their coefficient arrays in the rescaled Taylor variable have a finite full-rank minor. Normalize a linear combination by the largest absolute coefficient in its vector of combination scalars. The minor gives a fixed lower bound for the maximum among its first finitely many Taylor coefficients, whereas all sufficiently late Taylor coefficients are uniformly smaller, since the basis series are restricted analytic. The last possible maximizing index is bounded. Strassmann's theorem gives the asserted bound. This also avoids a compactness assumption on the algebraic closure of the coefficient field.

Take positive integral $x_i\le X$ in a common class modulo $\ell^a$ inside the chart, with $h(\psi(x_i))\le A_0\log X$. For any $J$ such points the monomial evaluation determinant has valuation at least $a\binom J2-O_D(1)$. To see this, pass to the rescaled chart parameter and multiply the finitely many series by fixed scalars to make their Gauss norms at most one. Translating the chart parameter to one of the points preserves integrality. Expand each column in powers of the differences from that point. In a nonzero determinant term the powers assigned to the columns are distinct, and their sum is at least $\binom J2$. The differences are divisible by $\ell^{a-a_0}$ for the fixed chart depth $a_0$. Undoing the scalars proves the bound.

If the determinant were nonzero, clearing the denominators of the $J$ rows to power $D$ gives a nonzero rational integer of absolute logarithm at most $\log(J!)+JD(1+A_0)\log X$. Choose $a=\lfloor\epsilon\log_\ell X\rfloor$ and choose $D$ with $\epsilon\binom J2>JD(1+A_0)$. Then every such determinant vanishes for large $X$. The evaluations in that residue class have rank below $J$, so one nonzero polynomial of the displayed bidegrees vanishes on all their points. Its analytic substitution has at most $C_D$ zeros by the uniform bound, which also covers classes with fewer than $J$ points after increasing the constant. Summation over $O(X^\epsilon)$ classes and the fixed finite cover proves (5).

## Separating the true denominators and numerators

The fixed Hurwitz denominators and Gaussian estimates for the two original sections give $h(q_n)=O(n\log(2n))$ wherever defined. Indeed the two full moments have one fixed common denominator, and their cleared integer absolute values satisfy that logarithmic bound. On $[\eta X,X]$, (5) for any fixed $A_0$ and $\epsilon<1$ shows that all but $o(X)$ terms have height greater than $A_0\log X$. Letting $A_0$ vary gives $\sum h(R_k)/(X\log X)\to\infty$ there. For endpoints $a,b$ of the interval we have the exact telescoping identity
$$
               \sum_{k=a}^b\log|R_k|=\log|q_{H(b+1)}|-\log|q_{Ha}|
                                          =O_H(X\log(2X)).
$$
For a nonzero reduced rational $R$, twice its logarithmic denominator is at least $h(R)-\log|R|$, and twice the logarithm of its absolute numerator is at least $h(R)+\log|R|$. Summing proves (6), including the interval starting at $1$. Large global denominators can have contributions from primes outside the finite test window in (8). Their global growth supplies no upper bound for the smooth part of (3).
