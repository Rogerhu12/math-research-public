# R4523 — The two non-CM weight-twice-the-prime systems have the same integral dihedral representation through three uniformizer digits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-two-non-cm-weight-twice-the-prime-systems-have-the-same-integral-dihedral-representation-through-three-uniformizer-digits.md)。以下保留全部证明正文。

# The two non-CM weight-twice-the-prime systems have the same integral dihedral representation through three uniformizer digits

Fix a sufficiently large inert prime $p$ of $K=\mathbf Q(\sqrt{-3})$. Write $f_0=\theta(D)$ for the normalized conductor-$27$ form and $f_1=\theta(\Psi_1)$ for its marked weight-two nonsplit-Cartan companion at the first study layer, in the chosen embedding. Let $g$ be either characteristic-zero eigenform in the [weight-$2p$ marked block](../notes/2026-12-14-the-entire-weight-twice-the-prime-fermat-block-is-generated-by-its-bad-hecke-operator-and-the-genuine-zonal-row-has-only-the-original-hasse-line.md), and use its full local coefficient ring $R=\mathbf Z_p[\sqrt p]$, with $\pi=\sqrt p$. Then
$$
 \rho_g\otimes\chi_{\rm cyc}^{\,1-p}\pmod{\pi^3}
               \ \simeq\ \rho_{f_1}\otimes_{\mathbf Z_p}R\pmod{\pi^3}.    \tag{1}
$$
Here the cyclotomic character takes arithmetic Frobenius at a good prime $t$ to $t$. Equivalently the traces at all good primes are congruent in $R$ modulo $p\sqrt p$. At each split prime the traces lie in $\mathbf Z_p$ and the congruence there is modulo $p^2$. This identifies an integral dihedral quotient of an actual non-CM system. The trace on the split part keeps the specified CM character $\Psi_1$ to one full digit beyond residual level.

## A balanced correspondence with two horizontal terms

Let $t\nmid3p$ be any rational prime split in $K$. Start with the full sphere of norm $t$ at the passive point, giving each of its $t+1$ cyclic neighbors coefficient one. From it subtract the two horizontal neighbors with coefficient $a_t(f_0)/2$ each. Keep the two old $3$-tests and the same incoming nonsplit torus at $p$ as for the original first-orbit comparison. Call this signed correspondence $D_t$. Its evaluation on the scalar old line vanishes exactly. In fact the full sphere acts by $a_t(f_0)$, while the two horizontal representatives lie in $K^\times$ and preserve the passive vector. After all fixed old projectors this vanishing holds on every raw scalar coordinate separately: the projected array supported on any one coordinate is a multiple of the scalar old eigenform. Thus subtraction of the reference vector within each coordinate before division by $p$ is valid.

On the actual first-orbit weight-two line, the full norm-$t$ sphere acts by $a_t(f_1)$, and the two horizontal transitions still preserve the passive toric evaluation. Indeed they are represented by the two principal ideals over $t$, their $3$-components preserve the $K_3^\times$ toric vector, and at $p$ the full integral nonsplit torus fixes the marked functional. Normalize the passive evaluation to one. This gives the exact reading
$$
                         U(D_t)=a_t(f_1)-a_t(f_0).                        \tag{2}
$$

We record explicitly the extension of the divided comparison to this signed correspondence. On the high side use the same weight-$p+3$ polynomial test $E$ and its torus endpoint as in the [first-carry comparison](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md). Its local identity (5) holds for each transition matrix, including a horizontal one. The exact raw-coordinate cancellation above means that (6) there applies by linearity to $D_t$. Let $F_D$ denote the residual weight-$p+3$ Fourier row of its once-divided high test exactly as in the [integral Hecke projection](../notes/2026-12-14-a-short-integral-hecke-projection-and-a-positive-integer-supported-on-small-primes-for-each-original-fermat-first-digit.md). With its original twist of the good Hecke system, the marked projection of $F_D$ is $-(U(D_t)/2p)\Theta f_0$. The statement uses the high polynomial horizontal vectors with their actual local transitions; it does not replace those extreme vectors by constant scalars.

For the weight-$2p$ row the coefficient is different: take the torus-fixed zonal vector of degree $d=p-1$ at infinity at both ends. Let $H^0$ be the [whole passive zonal series](../notes/2026-12-14-the-passive-zonal-theta-series-calibrates-the-ramified-hecke-generator-and-both-signed-fermat-digits.md). At this weight each horizontal transition really fixes the torus-fixed unit vector. The full sphere acts with the classical-to-unitary scale $t^{-d}$. Consequently the exact unscaled row and its integral division are
$$
        H_D=(t^{1-p}T_t-a_t(f_0))H^0,\qquad G_D=H_D/p.                 \tag{3}
$$
At any correspondence norm $m$ one sums the full chains consisting of a prescribed norm-$t$ arrow followed by the norm-$m$ operation. When $t\mid m$ the norm-$tm$ quaternion reducing to zero modulo $t$ can have several allowed norm-$t$ ancestors. Every such chain retains its assigned weight. The sum of the raw coefficients on the $t+1$ neighbors equals $t+1-a_t(f_0)$ and cannot be discarded at an imprimitive $t$-component. Formula (3) counts these chains by ordinary Hecke composition. Their *scalar weighted* mass is zero for every $m$ by scalar old balancing.

Here is the coefficient check of the comparison. If $p\nmid 3m$, the divided zonal coefficient on each chain gives the finite logarithm of $Na/(tm)$ after dropping its constant term by the scalar cancellation. The divided high endpoint of that same chain gives $-m/2$ times the same finite logarithm. This is the coefficientwise identity of the [integral zonal construction](../notes/2026-12-14-a-single-integral-weight-twice-the-prime-zonal-theta-series-has-the-full-original-fermat-form-as-its-katz-derivative.md), whose calculation uses only the summed old balance and the local first-carry formula. If $p\mid m$ then only the top monomial of the divided zonal polynomial can survive mod $p$. It gives minus the primitive scalar mass, zero because removing a central $p$ identifies the nonprimitive chains with the full lower shell whenever $p^2\mid m$, and that mass is also zero. Multiples of three vanish as usual. This proves integrality and full $p$-depletion of $G_D$. The identity $A^2 F_D=-\Theta G_D/2$ follows first away from $p$, then on all coefficients by the same theta-kernel argument in weight $3p+1$; here $A$ denotes Hasse. In the marked weight-$2p$ block the depleted line is $\mathbf F_p A^2 f_0$, and $\Theta f_0\ne0$. Projecting and comparing gives
$$
                     \epsilon G_D\equiv (U(D_t)/p)A^2 f_0\pmod p.       \tag{4}
$$

## Traces and integral representations

The block algebra is $\mathbf Z_p[T_p]$, with $T_p^2=p u_p$ and $u_p\equiv1\bmod p$ by the passive theorem. Twisting by $\epsilon_K$ exchanges the two eigencharacters and sends $T_p$ to $-T_p$. At split $t$ it fixes $T_t$, so $T_t$ acts by a single scalar $A_t\in\mathbf Z_p$. As $A_t\equiv a_t(f_0)\bmod p$, expression (3) on the block is the integral scalar $(t^{1-p}A_t-a_t(f_0))/p$ times $\epsilon H^0$. The latter reduces to $A^2 f_0$ with first coefficient one. Equations (2) and (4) now give
$$
                       t^{1-p}A_t\equiv a_t(f_1)\pmod {p^2}.             \tag{5}
$$
At inert $t\nmid3p$, the same quadratic twist negates $T_t$, so $T_t=b_t T_p$ with $b_t\in\mathbf Z_p$. The full integral block calculation gives $p\mid b_t$: all good operators act scalarly modulo $p$ on the full weight-$2p$ lattice in the block, and the reduction of $T_p$ there is a nonzero nonscalar Jordan block. Both CM forms have trace zero at inert $t$. Thus the normalized traces agree modulo $pT_p$, which generates $(\pi^3)$.

Both determinants after the indicated twist are the cyclotomic character. By Chebotarev and continuity, the two traces agree on every element of $G_{\mathbf Q}$ modulo $\pi^3$. Their residual representation is absolutely irreducible. To see the integral assertion without choosing compatible semisimplifications in a nonreduced ring, take four group elements whose residual matrices span $M_2(\mathbf F_p)$. The residual matrix trace pairing is nondegenerate, so the same four images on either side form a basis over $R/\pi^3$. Mapping these two bases to each other carries the image of every group element to its partner by equality of all pairwise traces of products. This gives an algebra isomorphism of the two matrix rings, since products of group elements again belong to the group. Such an automorphism over a local ring is inner: first identify the two rank-one images of the standard complementary idempotents and then rescale one basis vector to match the off-diagonal matrix units. This proves (1) for stable lattices. In particular it applies on the full study-prime decomposition group, though the characteristic-zero Hodge--Tate weights of the two sides differ. The congruence controls the balanced Hecke correspondence at every split prime; it does not give a unit evaluation for either prescribed cubic color.
