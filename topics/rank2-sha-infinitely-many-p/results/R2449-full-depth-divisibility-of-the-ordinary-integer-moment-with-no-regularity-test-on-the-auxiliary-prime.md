# R2449 — Full-depth divisibility of the ordinary integer moment with no regularity test on the auxiliary prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-full-depth-divisibility-of-the-ordinary-integer-moment-with-no-regularity-test-on-the-auxiliary-prime.md)。以下保留全部证明正文。

# Full-depth divisibility of the ordinary integer moment with no regularity test on the auxiliary prime

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $r$ any sufficiently large split study prime, and $q$ any good split prime with $a=v_r(q-1)\ge1$. Take the angular quotient $G_q$ of order $r^a$, $R=O[G_q]$ on one CM line, $\nu=\sum_{g\in G_q}g$ and $\iota(g)=g^{-1}$. Let $A_q$ be the actual unaveraged integer quaternionic sum projected to $G_q$, and $B_i(q)$ the full integer binomial moments of [the common moment theorem](../notes/2026-12-12-one-rational-integer-moment-at-a-split-prime-for-the-entire-usual-primary-at-arbitrary-depth.md). Let $P$ be the Pfaffian in [the strict and relaxed presentation](../notes/2026-12-12-a-strict-and-a-relaxed-place-give-an-integral-pfaffian-modulo-the-full-tame-norm-even-at-anomalous-conductors.md), with either ordering of the two places over $q$.

**Theorem.** In $R/(\nu)$ one has
$$
                          (A_q)=(P P^\iota).                      \tag{1}
$$
In particular for $c=\operatorname{corank}_{\mathbf Z_r}\operatorname{Sel}_{r^\infty}(E/\mathbf Q)$,
$$
        v_r(B_i(q))\ \ge\ a-\lfloor\log_r(i+1)\rfloor
                        \qquad (1\le i<c).                      \tag{2}
$$
The following two sets of sufficiently large split primes coincide:
$$
 \left\{r:\ \exists q\ {\rm good\ split},\
                 r\mid\frac{q-1}{\gcd(q-1,B_2(q))}\right\}
       =\{r:\ \#\Sha(E/\mathbf Q)[r^\infty]<\infty\}.             \tag{3}
$$
The same cutoff is used on both sides. On the left one only tests the two rational integers. In particular no local point count or removal of anomalous factors is needed.

## A transverse prime with a nonconstant conductor trace

Write $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$. For a prescribed arbitrarily large $b$ choose a fresh regular split prime $\ell$ with angular quotient $G_\ell$ of order $r^b$, invertible residual first obstruction, and the image $x$ of $\mathfrak q$ in $G_\ell$ a generator. Here is the compatibility check. If $\mathfrak q=(\pi)$, the last condition is the nontrivial $r$th power residue of $\pi/\bar\pi$ at a prime above $\ell$, by the description of the ring class group. In the governing construction of [the joint distribution](../notes/2026-12-12-the-joint-prime-distribution-of-the-actual-minimal-toric-orders-on-one-auxiliary-conductor.md), include $q$ among the old places and take residual linear action $-1$ with identity on $\mu_{r^b}$. The linear fields are unramified at $q$. Over them the two indicated radicals have independent order-$r$ Kummer coordinates by their valuations at the two places, independent also of the prime generators away from $q$. We can therefore choose the residue of the ratio nontrivial. The evaluation corrections and the primitive commutators in that construction fix the entire radical field. They prescribe any alternating matrix, hence an invertible one, over the chosen fiber. Equivalently this uses the [all-depth prescription](../notes/2026-12-12-all-tame-depths-on-one-optimal-prime-and-a-canonical-free-summand-measuring-the-original-selmer-corank.md). Chebotarev gives such $\ell$ away from any further finite list.

Use the coordinate $1+Y$ for a generator of $G_\ell$. On setting the $q$ coordinate to one, the full period at conductor $q\ell$ becomes
$$
                 (a_q-x-x^{-1}) A_\ell,\qquad
                 a_q=q+1-\#E(\mathbf F_q).
$$
Modulo $r$, the first factor has order zero for regular $q$ and order exactly two otherwise: in the second case it is $-(x-1)^2/x$, and $x=(1+Y)^u$ with $r\nmid u$. The other factor has order $s$ for $\varphi(r^b)>s$, since the primitive valuation is exactly $s$. Thus the residual order of the product is $d=s$ or $s+2$ for $b$ sufficiently large. The extra two degrees replace the unit trace used in the regular case.

## Cancellation in the quotient

In $(R/(\nu))[G_\ell]$ write $A$ for the two-prime toric sum, $Z$ for the imprimitive marked CM sum and $P'$ for the two-prime mixed Pfaffian. By the strict and relaxed presentation and the toric norm comparison,
$$
                   A^2=U Z Z^\iota=V(P'P'^\iota)^2               \tag{4}
$$
for units $U,V$ over an unramified coefficient extension. Indeed each characteristic-zero character of this quotient is ramified at $q$. The only imprimitive correction required is at $\ell$, and it is the integral unit from [the Euler comparison](../notes/2026-12-12-two-integral-euler-corrections-and-the-quaternionic-quadratic-moment-at-every-regular-conductor.md), since $\ell$ is regular. The normalizer identity for inversion is independent of regularity. The quotient is torsion free over $O$, so the character check suffices for this squared identity.

Fix $n\ge1$ and put $D=R/(\nu,r^n)$, with maximal ideal $J$. Choose $h$ with $J^h=0$, then $L>(h+2)(s+2)$ and $b$ so large that $\binom{r^b}{j}$ is divisible by $r^n$ for $1\le j\le L$ and $\varphi(r^b)>L$. We now use (4) in $D[Y]/(Y^{L+1})$ with the permitted unramified extension. Modulo $J$ the $q$ coordinate becomes one. Hence $A$ has order $d$ there by the preceding trace calculation. Choose a square root of $V$ after a residue extension and Hensel lifting. For one sign of $W=\sqrt V\, P'P'^\iota$ we have $A+W$ of order $d$ modulo $J$, since $2d<L$. Then $(A+W)(A-W)=0$. The coefficient argument of [integral cancellation](../notes/2026-12-12-an-unsquared-integral-toric-ideal-and-lossless-moments-at-all-regular-angular-conductors.md) puts $A-W$ in $J^i$ through degree $L-id$ by induction: reduce the product in $J^{i-1}/J^i$ and use the nonzero leading coefficient of degree $d$. In particular their constants at $Y=0$ agree.

Projection to $Y=0$ gives $A_q$ times the unit trace at $\ell$. The mixed complex projects to the one at $q$ since the $\ell$-local complex is acyclic and the strict local cone at $\mathfrak q$ commutes with base change by its explicit tame model. The minimal alternating presentations give the same Pfaffian ideal by the congruence argument in integral cancellation. This proves equality of ideals modulo $r^n$, descending by faithful flatness. Taking all $n$ proves (1).

## Returning to the full integer moment

Put $X=\sigma-1$ at $q$. In the polynomial for $\nu$ the degree-$j$ coefficient is $\binom{r^a}{j+1}$. Consequently we may truncate through degree $i$ modulo $r^{a-\lfloor\log_r(i+1)\rfloor}$ whenever the exponent is positive. The actual coefficients through $i$ are the full $B_j(q)$ modulo that power, by the cyclic binomial relation. The mixed alternating matrix over the original ring has augmented nullity $c$ in characteristic zero. By integral block reduction its Pfaffian starts in degree at least $c/2$ in the truncation. Its inverse-label image has the same property. This proves (2). For an infinite usual primary one has $c>2$ and the right side of (2) at $i=2$ is $a$. For a finite primary the regular witness already exists by integral cancellation. This proves (3) without any density restriction on the split study primes.
