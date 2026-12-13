# R3260 — Arbitrarily many large-order new angular characters are simultaneously primitive on one actual split Heegner conductor at a fixed study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-arbitrarily-many-large-order-new-angular-characters-are-simultaneously-primitive-on-one-actual-split-heegner-conductor-at-a-fixed-study-prime.md)。以下保留全部证明正文。

# Arbitrarily many large-order new angular characters are simultaneously primitive on one actual split Heegner conductor at a fixed study prime

Fix a sufficiently large ordinary strong-ray study prime $p$ for $A=E_{225}$, a depth $h\ge1$, and a [seventh-reading inert prime $q$](../notes/2026-12-13-the-six-supersingular-returns-and-their-entire-complement-have-maximal-opposite-orders-on-the-actual-elliptic-points.md) through that depth. In particular $q\equiv-1\bmod N$ for $N=p^h$, and the original inverse-weight moment $Y_b$ reduces to zero at the chosen place for $1\le b\le h$. Write $K=\mathbf Q(\sqrt{-3})$. Given arbitrary integers $r,R\ge1$, there are infinitely many individual split conductor primes $\ell$ with the following properties **at this fixed $p$**.

* At a marked $K$-place of $\ell$ the original CM scalars on $A[N]$ are $(1,c)$, where $c$ is a fixed primitive cube root modulo $N$ and the first component is the strict one. The two fixed rational-point Kummer evaluations in that component can simultaneously be prescribed, in particular to detect the original primitive strict relation at full depth. The full descending trace at this prime is $(1-c^{-1})Y_b$, a unit times the original moment, and $p\nmid\ell-1$.
* Let $\Delta_\ell=\mathbf F_\ell^\times$ be the vertical directions with the fixed old and study marks, and let $Z_{\ell,b}$ be the original inverse-weight point formed on any one of these vertical branches. In the actual orbit of $Z_{\ell,b}$ there are at least $r$ distinct characters $\chi$ of $\Delta_\ell$, each of order $>R$ and trivial on $\mu_6$, for which the character projection has a nonzero residual elliptic reading at the selected $q$. The same characters work for every $1\le b\le h$. Their local readings modulo $p^b$ have exact order $p^b$ over the unramified character coefficients. In particular the character projections are nonzero modulo $p$ in the genuine point lattice. Distinct characters here are counted over a splitting coefficient field; multiple characters can belong to the same rational Galois orbit.

The augmentation still vanishes at this $q$. The large number of new characters and the nonzero strict local probe occur on that very same conductor. The point of the construction is to control a matrix of actual kernel labels **multiplicatively**, including their angular positions in the split conductor group.

## A rectangular array of additional CM embeddings

Let $s$ be a power of two with $s\ge r+1$, say $s=2^k$, and take $2k$ distinct rational primes $d_i$ split in $K$, all squares modulo $p$. Choose $\gamma_i\in\mathcal O_K$ of norm $d_i$. Also choose a new split prime $d_0=N\gamma_0$ so that the norm-one torus at $p$ for $\mathbf Q(\sqrt{-10qd_0})$ has order $p-1$ or $p+1$ in its residue field with **exactly one factor of two**. These choices are possible by Dirichlet and class number one: prescribe the quadratic character of $10d_0\bmod p$ to make the quadratic algebra split if $p\equiv3\bmod4$, and nonsplit if $p\equiv1\bmod4$. Avoid the finitely many old primes and $q$. In the supersingular [centralizer order](../notes/2026-12-13-six-actual-supersingular-returns-on-the-fixed-quaternionic-curve-give-a-nonzero-original-angular-digit-at-every-depth.md) use $j\alpha=\bar\alpha j$, $j^2=-10q$.

Index rows by subsets $I$ of the first $k$ indices and columns by subsets $J$ of the last $k$, identifying the two subset lists in their natural order when taking a diagonal. Write
$$
 \gamma_{IJ}=\gamma_0\prod_{i\in I\cup J}\gamma_i,\quad
 d_{IJ}=N\gamma_{IJ},\quad j_{IJ}=\gamma_{IJ}j,\quad
 K_{IJ}=\mathbf Q(\tau_{IJ}),\quad \tau_{IJ}^2=-10q d_{IJ}.
$$
The $s^2$ imaginary quadratic fields $K_{IJ}$ are distinct and are all different from $K$. In the multiquadratic field
$$
             T=K\bigl(\sqrt{-10qd_0},\sqrt{d_1},\ldots,\sqrt{d_{2k}}\bigr)
$$
fix $\tau_{IJ}=\sqrt{-10qd_0}\prod_{i\in I\cup J}\sqrt{d_i}$. Identify its quadratic field with $\mathbf Q(j_{IJ})$ by this choice. The algebraic integers of $K_{IJ}$ are $\mathbf Z[\tau_{IJ}]$, since all the radicands are squarefree and $2\bmod4$ after the sign. An $\ell$ split completely in $T$ with a principal degree-one prime $(\xi)$ in $T$ gives
$$
             \alpha_{IJ}=N_{T/K_{IJ}}\xi=u_{IJ}+v_{IJ}\tau_{IJ}
$$
of norm $\ell$. Each $u_{IJ}+v_{IJ}\varepsilon j_{IJ}$ for $\varepsilon\in\mu_6$ is an actual cyclic arrow from the unmarked supersingular CM root to itself. Both $u_{IJ}$ and $v_{IJ}$ are nonzero for these sufficiently large prime norms. The arrows are vertical in characteristic zero because their reductions are not in $K$. Imposing $\xi\equiv1$ away from $p$ at a sufficiently fine fixed old level makes them preserve the original old mark, and trivializes the finite CM character of $N_{T/K}\xi$.

## Independently prescribing the zero and nonzero entries

Write $D=[T:K]=[T:K_{IJ}]$, a power of two. The norm to its own quadratic subfield of a local element embedded from that subfield is its $D$-th power. The norm to every other quadratic subfield is $1$ whenever the element has quadratic norm one. This follows from the restrictions of the quadratic characters, or by pairing the two conjugates equally often in the other norm. It remains true for the split local algebras.

Put $c=\zeta$ for a primitive cube root in $\mathbf Z/N$ and choose $s_0=\zeta^2$, so $s_0^2=c$. Begin the local prescription for $\xi$ with a scalar in $\mu_3$ whose $D$-th power is $s_0$. Multiply by a norm-one element from $K\otimes\mathbf Z_p$, using the inverse of the $D$-power map on $\mu_3$, to make the two residues of $N_{T/K}\xi$ equal to $(1,c)$. All the $\alpha_{IJ}$ still have scalar residue $s_0$. Leave it so off the diagonal. There every displayed arrow acts by a scalar on the study flags, and its original weighted reduction is zero at $q$.

On each diagonal independently, multiply $\xi$ by a local norm-one element from its $K_{IJ}$, to make $\alpha_{IJ}=s_0 w^D\bmod N$. The residue norm-one group of this $K_{IJ}$ has the same type as for $d_0$ because all $d_i$ are squares modulo $p$. Its order has $2$-adic valuation one. Consequently the $D$-th powers give a subgroup of size at least $(p-1)/2$, **uniformly in $r$**. Reduction from the integral norm-one torus is onto by smoothness; we can take any lifts. If $u+v\tau_{IJ}$ is the chosen value, exclude $uv=0$ and
$$
                         8\cdot10d_{IJ}(v/u)^2=7\pmod p .
$$
These exclude boundedly many elements, as each projective ratio has at most two lifts on a fixed norm conic and all $d_{IJ}$ are units. Thus every diagonal choice can be made at every sufficiently large fixed $p$, independent of how many fields are used.

Indeed the six projective transformations of that diagonal entry have the common parameter $d=10d_{IJ}(v/u)^2$ and their numerator shifts are $z\varepsilon$, with $z\ne0$ in the original CM frame. The formula for the actual [sum of the six seventh readings](../notes/2026-12-13-the-six-supersingular-returns-and-their-entire-complement-have-maximal-opposite-orders-on-the-actual-elliptic-points.md) gives $6a_p(A)^{b-1}z^6(8d-7)\ne0$ modulo $p$. The possible extra inverse-sixth-power term cancels. The old torus transport only permutes the six labels. Off the diagonal the six scalar actions give six copies of the zero original reading.

## The genuine angular labels at the new prime

For a split $\ell$ use a diagonal $K$-basis in the local Morita space and use the ratio of the first coordinate to the second as the vertical line coordinate. The upper off-diagonal entry of $j$ is a nonzero scalar $J_\ell$. The kernel of $u_{IJ}+v_{IJ}j_{IJ}$ is the eigenline for $j_{IJ}$ with eigenvalue $\tau_{IJ}\bmod(\xi)$: the norm generator $\alpha_{IJ}$ is in the selected prime. Its coordinate is
$$
          J_\ell\,\gamma_{IJ}/\tau_{IJ}
         =t_0\prod_{i\in I\cup J}\eta_i,\qquad
          \eta_i=\gamma_i/\sqrt{d_i},\qquad
          t_0=J_\ell\gamma_0/\sqrt{-10qd_0}.                                    \tag{1}
$$
All reductions are taken at that same prime. Replacing $j_{IJ}$ by $\varepsilon j_{IJ}$ leaves its eigenvalue fixed and multiplies its coordinate by $\varepsilon$. Simultaneous inversion of the ratio convention in (1) gives the same argument. These are actual $\ell$-kernel lines of the prime correspondence; a line determines its arrow from the source and its original point reading. No claim that the displayed arrows exhaust all marked returns is needed.

Take $m$ divisible by every positive integer at most $R$ prime to $p$, with $(m,p)=1$. Require $\ell$ to split completely in
$$
                   W=T(\mu_{6m},\,\eta_1^{1/m},\ldots,\eta_{2k}^{1/m}).
$$
This makes every $\eta_i$ an $m$-th power in $\mathbf F_\ell^\times$. The extension over $T$ is unramified at $p$, since the $\eta_i$ are units there, $(6m,p)=1$ and $T$ is unramified there. In the ray field of $T$ choose the principal-generator residue prescribed at $p$ above and the identity at the other places. Its Artin element belongs to the subgroup generated by inertia at $p$, so it is compatible with the identity on $W$ on their intersection. The same holds on adjoining $\mu_{6m}$ to that ray field. Over this enlarged abelian field, adjoining $W$ has degree prime to $p$ by Kummer theory.

We may simultaneously prescribe the two rational-point readings in the $(1,c)$ Frobenius, exactly as in the [single-prime construction](../notes/2026-12-13-six-actual-returns-at-one-split-prime-whose-complete-descending-trace-is-a-fixed-unit-times-the-original-moment-and-whose-frobenius-tests-the-strict-line.md). Here $T/K$ is multiquadratic, so still contained in $K^{\rm ab}$. A scalar of order three on both CM components can be squared to give a nontrivial scalar over $T$; its commutators contain the full translation group. Thus the translations remain full after any abelian base extension of $T$ containing $T(A[N])$, and after the further prime-to-$p$ extension supplied by $W$. Choose the ray modulus to include the CM conductor. Chebotarev over $T$ now gives the simultaneous element, and one can choose degree-one primes over $\mathbf Q$, the others having density zero. The principal ray class gives the required generator $\xi$. No angular sector is required in this construction. The two horizontals at $\ell$ contribute $(c+c^{-1})Y_b$ and the full sphere $(1+c)Y_b$, so the stated descending trace follows.

## Rank over the character field

Keep the fixed seventh-reading place over $q$, extended to the actual mixed ring class field. All prime-to-$q$ projective CM flags there reduce over $\mathbf F_{q^2}$, on which the squared Frobenius is scalar. At depth one apply the connected scalar reading over $\mathbf F_p$ from the seventh calculation. For $t\in\Delta_\ell$ let $f(t)$ be the reading of the genuine vertical angular point at the $\ell$-kernel $t$, and put $f_6(t)=\sum_{\varepsilon\in\mu_6} f(\varepsilon t)$. The mixed CM orbit before or after the old point projection has its vertical angular action by multiplication: the split local units with identity old and study components transport precisely those vertical lines. Keeping the rigid old mark realizes all labels, even if the projected elliptic points have a stabilizer.

By (1) and the zero/nonzero prescriptions, the $s$ by $s$ matrix
$$
    \left(f_6\left(t_0\prod_{i\in I}\eta_i
                         \prod_{j\in J}\eta_j\right)\right)_{I,J}
$$
is diagonal with every diagonal entry nonzero. Over $\overline{\mathbf F}_p$ Fourier-expand $f_6$ on $\Delta_\ell$; this is a semisimple expansion since $\ell\equiv c\not\equiv1\bmod p$. Each individual character contributes a matrix of rank at most one, by its multiplicativity on the two products. All characters of order dividing $m$ together contribute a **single constant matrix**, since the input ratios are $m$-th powers. At least $s-1\ge r$ distinct other characters therefore have nonzero Fourier coefficients. Their orders exceed $R$, since each order is prime to $p$. All are trivial on $\mu_6$ by the average. The Fourier coefficient is a true projected elliptic point reading: extend the reduction map and the scalar functional linearly and use the character idempotent, whose denominator is an $\ell-1$ unit at $p$. Taking the inverse convention only replaces the character by its inverse.

Finally for each fixed vertical line the inverse-weight numerator at depth $b$, modulo $p$, is $a_p(A)^{b-1}$ times that at depth one after inclusion in the upper point field. Group the unit study slopes by their last digit. Their weights reduce to the parent weight; the sum of the children is $a_p$ times the parent minus its predecessor, up to a fixed additive constant. The predecessor contributions occur in multiples of $p$ beyond the first step and at that step their total is zero by the nontrivial tame weight. The same zero total removes the additive constant. This proves the identical residual scaling for all $\ell$-labels and hence for all Fourier coefficients. Since $A(\mathbf F_{q^2})/p^b$ is free of rank two over $\mathbf Z/p^b$, the asserted exact orders follow. These are nonzero new-conductor character projections while the original augmentation at this place remains zero.
