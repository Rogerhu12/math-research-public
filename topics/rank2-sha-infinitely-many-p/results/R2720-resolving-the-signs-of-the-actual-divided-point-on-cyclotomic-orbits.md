# R2720 — Resolving the signs of the actual divided point on cyclotomic orbits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-resolving-the-signs-of-the-actual-divided-point-on-cyclotomic-orbits.md)。以下保留全部证明正文。

# Resolving the signs of the actual divided point on cyclotomic orbits

Let $A,B,C$ be the curves of coefficients $225,2025,25$, let $K=\mathbf Q(\sqrt{-3})$, and take the actual exceptional split auxiliary $q$ and $m=p^h$ of [the globally divided point theorem](../notes/2026-12-12-a-globally-divided-actual-companion-point-whose-two-residue-reductions-test-the-entire-original-primary.md). Thus the nontrivial cubic Frobenius relates the three curves, $\pi_B\equiv1+p^h\bmod p^{h+1}$, and $Q=(-9,36)$ generates each of the two residue $p$-groups in the indicated CM markings. Let $H=C_m$, $y=\sigma-1$, and $O$ be one completed CM coefficient ring above $p$. It is unramified over $\mathbf Z_p$. Write $\Xi\in O[H]$ for the integral quotient $U_q=\Xi U'_q$, and $T\in O[H]$ for the [bounded cubic Brandt sum](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). Both augmentations vanish. Use the simultaneous Fourier orientation, replacing $T$ by its forward or reverse Artin labeling as in the globally divided point comparison.

One has
$$
                         (\Xi)=(T)\quad\text{in }O[H]                      \tag{1}
$$
at depth $h=1$ for **every** such $q$. It also holds at every depth whenever the first nonzero degree of $T\bmod p$ in the cyclic augmentation variable is less than $p$. There is no auxiliary fixed inert-character Frobenius condition in either statement.

Call a direction optimal here if its first actual alternating obstruction on $\operatorname{Sel}_p(A/\mathbf Q)$ is invertible. Put $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)=2k$. On every optimal direction (1) holds at all $h$ if $k<p$, and at all $h>1+(k-1)/(p-1)$ for general $k$. Consequently the comparison holds at *every* positive depth on the optimal directions of every sufficiently large ordinary $p$ and a relative density-one set of inert $p$. This follows directly from the [ordinary rational-block bound](../notes/2026-12-12-a-uniform-half-length-bound-for-every-rational-character-block-in-the-ordinary-cm-division-class-group.md) and the [density-one inert bound](../notes/2026-12-12-a-density-one-half-bound-with-a-square-root-gap-or-an-integral-sparse-excess-for-the-original-selmer-dimension.md). The new ingredient is the finite cyclic sign calculation below.

## A square over the unramified coefficient ring

Write $N=\sum_{g\in H}g$ and $\mathcal A=O[H]/N$. In the notation of the globally divided point theorem, $\Xi=y\widetilde\Psi$, with $\Psi\in\mathcal A$. The conjugation relation there, on both slots together in the split case, is
$$
                    -\sigma^{-1}J\Psi^\dagger=b\rho\Psi ,
                         \qquad J\in\mathcal A^\times .
$$
Here $\dagger$ is coefficient conjugation with group inversion, $b$ is the old CM unit, and $\rho$ a translate. Lift $J$ to a unit $\widetilde J$ in the group ring on each component, which is possible by locality. Multiplication by $y$ kills all lift errors, since $yN=0$. Using $y^\dagger=-\sigma^{-1}y$ gives the equality $\widetilde J\Xi^\dagger=b\rho\Xi$ in the full group ring. The proven point norm and marked determinant comparison now gives
$$
                          (\Xi^2)=(\Xi\Xi^\dagger)=(T^2).                \tag{2}
$$
If computed after extending coefficients, this ideal equality descends by faithful flatness to $O[H]$. The two elements in (2) are associates since the ring is local. Pass, if necessary, to a finite unramified quadratic extension $O'/O$ to take a unit square root at the augmentation. The remaining augmentation-one factor has a square root by the integral binomial series, as the augmentation ideal of a finite $p$-group is topologically nilpotent and $p$ is odd. Thus there is $V\in O'[H]^\times$ such that with $Z=VT$ one has
$$
                              \Xi^2=Z^2.                                  \tag{3}
$$
Both augmentations are still zero. The unramified coefficient extension here is important: every exact-order $p^j$ cyclotomic factor is irreducible over its fraction field. On each such orbit (3) gives a single sign $\Xi=\pm Z$, with no constraint needed on a common zero orbit. At $h=1$ there is only one nontrivial orbit, so equality up to a common sign holds on every character. Fourier injectivity and descent prove (1) in this case.

## How many roots can carry the opposite sign?

Represent group elements by polynomials of degree $<p^h$ in $y$. At $h\ge2$ suppose $T\bmod p$ has initial degree $a<p$. Since $2a<p^h$, (3) gives the same degree $a$ for $\Xi\bmod p$. The leading coefficients of $\Xi$ and $Z$ have equal squares, so one of $(\Xi+Z)/2,(\Xi-Z)/2$ has initial degree $a$; call it $P$. The other, $W$, vanishes wherever $P$ is nonzero on the characteristic-zero characters. If $W$ is nonzero at any nontrivial character, the entire exact-order orbit is in the zero set of $P$ by unramifiedness and (3). The augmentation is also a zero of $P$. The product of the corresponding monic linear factor and the cyclotomic polynomial therefore divides $P$ integrally. Modulo $p$ it is a power of $y$ of exponent at least $1+(p-1)=p$. This contradicts $a<p$. Hence $W=0$, proving (1) by descent.

For the optimal assertion use the [integral alternating presentation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md). Its minimal matrix has constant term divisible by $p$, and on an optimal direction its residual linear term is invertible. Thus whenever $p^h>k$ the initial degree of $T\bmod p$ is $k$, by its associate Pfaffian. There is also an exact valuation at *every* character of order $p^j$, $1\le j\le h$:
$$
                          v_p T(\zeta_{p^j})=k/\varphi(p^j).              \tag{4}
$$
Here $T(\zeta)$ means evaluate $\sigma$ at $\zeta$. Indeed divide the evaluated matrix by $\zeta-1$. Its constant term divided by $\zeta-1$ vanishes in the residue field, since $v_p(\zeta-1)<1$. Its reduction is the invertible linear coefficient. Its Pfaffian is therefore a unit after this division, and the unit relating the original Pfaffian to $T$ stays a unit. This proof of (4) also applies when the displayed valuation is at least one.

Suppose now $h\ge2$ and $h>1+(k-1)/(p-1)$. Then $k\le(h-1)(p-1)$, $2k<p^h$ and $k<\varphi(p^h)$. As above, choose $P$ with residual order $k$, and $W$ the complementary part. If $W$ is nonzero, let $j$ be the largest order index on its support. Then $j<h$ because $P$ cannot vanish on the full top orbit. Since $P$ vanishes at augmentation and all order-$p^j$ characters,
$$
                             1+\varphi(p^j)\le k.
$$
On the other hand $W$ vanishes at augmentation and at every orbit of order above $p^j$. Consequently $W(y)$ is divisible as an integral polynomial by
$$
                         y\prod_{i=j+1}^h\Phi_{p^i}(1+y).
$$
At a primitive order-$p^j$ root, every displayed cyclotomic factor has value $p$. There $W=\pm Z$, so (4) implies $k\ge1+(h-j)\varphi(p^j)$. Combining the two inequalities gives
$$
 h\le j+\frac{k-1}{\varphi(p^j)}
          \le 1+\frac{k-1}{p-1},
$$
the last inequality following from $k-1\ge\varphi(p^j)$ and $p^{j-1}-1\ge j-1$. This contradiction proves the claimed depth threshold.

The bound from this square-and-valuations argument is sharp already for scalar polynomials. At $h\ge2$ put $a=1+(h-1)(p-1)$ and $Z(y)=y^a$. Form $W$ supported at exact order $p$, with $W(\zeta_p)=Z(\zeta_p)$ and zero augmentation. It is integral: divide $(\zeta_p-1)^a$ by $(\zeta_p-1)\prod_{i=2}^h\Phi_{p^i}(\zeta_p)$, obtaining a unit in $\mathbf Z_p[\zeta_p]$ by equality of valuations. Represent it by an integral polynomial $g(\zeta_p-1)$. Then $W=y\prod_{i=2}^h\Phi_{p^i}(1+y)\,g(y)$ has the required values. The elements $Z$ and $Z-2W$ have the same square at every character, whereas the latter's first coefficient is $-2p^{h-1}g(0)$ modulo $p^h$, nonzero since $g(0)$ is a unit. The first coefficient of $Z$ is zero. This example concerns integral group rings and does not assert arithmetic realization.

## Exact point reductions with prescribed regular or split markings

The true reduction difference $y_q$ of the globally divided point $Y_q$ equals a unit times $[y]\Xi$ in $O/p^h$, while $[y]T$ has the same truncated valuation as the discrete logarithm of the bounded multiplicative residue $M(q)$. Unit association in (1) preserves the linear coefficient ideal because the augmentations vanish. Thus on each of the above sets
$$
                   \min(h,v_p y_q)=\min(h,v_p\log M(q)).
$$
If the original usual primary is infinite, $y_q=0$ on them. For every sufficiently large $p$ there are optimal $q$ as deep as desired with the indicated two independent $B$ markings, by the commutator prescription in the globally divided point theorem. This remains true after requiring complete splitting in the fixed inert calibrating layer used in [the unary-section comparison](../notes/2026-12-12-a-fixed-unary-theta-section-and-the-full-residue-precision-of-the-divided-companion-point.md): that layer is totally ramified at its own auxiliary good prime whereas the governing and $B$-marking fields are unramified there. Thus the complementary Frobenius condition can be imposed in full.

If the primary has finite order $p^t$, let $h>t/2$ also satisfy one of the above optimal criteria. The conditional fraction of marked primes giving *both* optimality and $v_p y_q=t/2$, before conditioning on optimality, is
$$
                  (1-p^{-1})\prod_{i=1}^{k-1}(1-p^{1-2i}).
$$
Indeed the first alternating matrix is uniform on all alternating $d$-by-$d$ matrices in the prescribed compatible fiber, by the cited governing calculation. Its entry on the fixed two compact directions must be nonzero: the linear Pfaffian at augmentation is this entry times a unit times $p^{t/2}$ at the first surviving digit. Conditional on a nonzero entry the first two coordinates are a symplectic plane, and their alternating Schur complement is uniform of dimension $2k-2$, with invertibility fraction $\prod_{i=1}^{k-1}(1-p^{1-2i})$. This also gives positive density when the calibrating layer is required to split. The existence of such nonzero differences for infinitely many distinct original $p$ remains to be shown.
