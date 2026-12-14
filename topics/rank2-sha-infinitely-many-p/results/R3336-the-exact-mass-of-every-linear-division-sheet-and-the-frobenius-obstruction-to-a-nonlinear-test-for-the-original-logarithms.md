# R3336 — The exact mass of every linear division sheet and the Frobenius obstruction to a nonlinear test for the original logarithms

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-mass-of-every-linear-division-sheet-and-the-frobenius-obstruction-to-a-nonlinear-test-for-the-original-logarithms.md)。以下保留全部证明正文。

# The exact mass of every linear division sheet and the Frobenius obstruction to a nonlinear test for the original logarithms

Put $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\mathcal O=\mathbf Z[\omega]$. There are two distinct issues in using higher-dimensional radical bounds to force a prime of primitive original rational logarithm in a prescribed nonidentity halving class. The first is what happens to the whole truncated count under prime-to-residue-characteristic division of marked points. The second is whether a nonlinear divisor on $A^2$ preserves the canonical lifts of its reduction points even to order two.

## Exact mass under all linear division markings

Fix $n=2^k$, points $P_1,\ldots,P_r$ and chosen division points $[n]U_i=P_i$. All data can be read over a number field containing the division points, the $n$-torsion and the CM endomorphisms. Let $M=(a_{ji})$ be an $m$ by $r$ matrix over $\mathcal O$ inducing a surjection $(\mathcal O/n)^r\to(\mathcal O/n)^m$. Allow fixed translates $C_j$ and choose $[n]V_j=C_j$. Set
$$
 R_j=C_j+\sum_i[a_{ji}]P_i,\qquad
 L_j(\mathbf t)=V_j+\sum_i[a_{ji}](U_i+t_i),\quad t_i\in A[n].
$$
Assume the $R_j$ are nontorsion. At an unramified good place $w$ of odd residue characteristic write $d_w$ for the intersection with the zero section, including zero if the reductions differ. For any function $\phi$ of $m$ nonnegative integers that vanishes if any entry is zero, one has the place-by-place equality
$$
 \sum_{\mathbf t\in A[n]^r}\phi\big(d_w(L_1(\mathbf t)),\ldots,d_w(L_m(\mathbf t))\big)
   =n^{2(r-m)}
            \phi\big(d_w(R_1),\ldots,d_w(R_m)\big).                      \tag{1}
$$
Indeed if some $\bar R_j\ne O$ then all terms on the left vanish. Otherwise there is a unique $n$-torsion correction to each $L_j(\mathbf 0)$ making its reduction zero, by étaleness and injective reduction of $A[n]$. Surjectivity of $M$ realizes the tuple of corrections exactly $n^{2(r-m)}$ times. In each such term multiplication by the unit $n$ preserves every positive formal depth. This proves (1) for the truncated radical, the simple-depth indicator, the minimum defining a denominator gcd, or any simultaneous function with the indicated support. One can change the base set of primes or attach arbitrary weights there before summing (1).

Suppose additionally that the actual Kummer translations over the torsion field are all of $A[n]^r$ and all the fixed translate roots are rational over the base of this action. This applies to a basis of the saturated span of the two original points, with $C_j=0$, by the [joint dyadic Kummer theorem](../notes/2026-12-13-every-fixed-dyadic-reduction-profile-of-the-two-original-points-occurs-with-trivial-halving-and-gaussian-frobenius-at-an-exact-geometric-density.md). Over the full marked field, normalize the sum over all places above a base prime by the extension degree, with logarithmic residue-field weights. The contributions of every fixed tuple of division markings agree, even after restricting the base primes to any prescribed Frobenius class. This follows by applying the Galois translations to the summation places; if torsion is fixed first, sum once more down to the original base. Unramified base change preserves normalized logarithmic prime weight. Dividing (1) by $n^{2r}$ now gives the normalized contribution of a single tuple: it is $n^{-2m}$ times the base contribution. For one linear equation the canonical height of the divided point scales by the same $n^{-2}$; for simultaneous gcd conditions the local count scales by $n^{-2m}$. Selecting only residue-degree-one places in a specified nonnormal subfield can retain additional Frobenius information and is not the normalized sum in this identity.

## A finite exceptional set for a nonlinear divisor modulo the square of the study prime

Let $\mathcal D\subset A^2$ over $K$ be a smooth, projective, geometrically integral curve of genus $g\ge2$. Exclude the finitely many primes where the curve, its inclusion as a divisor or the ambient good model fails to extend smoothly. Let $\mathfrak p\mid p$ be a large split ordinary prime. Write $D$ for its reduction over $\mathbf F_p$. The genuine CM endomorphism $\Phi=[\psi_A(\mathfrak p)]$ on each ambient factor reduces to the $p$-power Frobenius on $A_{\mathbf F_p}$, choosing the CM embedding at $\mathfrak p$. There is a nonzero section
$$
              \kappa_D\in H^0(D,\operatorname{Frob}^*N_{D/A^2}),\qquad
                \deg\operatorname{div}(\kappa_D)=p(2g-2).              \tag{2}
$$
The following points must lie among its zeros: any reduction $z$ with a lift $Z$ in the unramified integers modulo $p^2$ on $\mathcal D$ for which $\Phi Z=\sigma Z\bmod p^2$, where $\sigma$ is the Witt vector Frobenius on the unramified coefficients. In particular this includes all prime-to-$p$ torsion Teichmüller lifts on $\mathcal D\bmod p^2$. The bound counts distinct geometric reductions over all finite residue extensions together.

To prove (2), work modulo $p^2$ in the smooth ambient model. For a local equation $f$ of the lifted divisor near a geometric point use the local germ
$$
           \frac{\Phi^* f-f^p}{p}\pmod{(p,f)}.                           \tag{3}
$$
The construction is on the $\mathbf F_p$-model and then extended to the geometric field; the preimage of an open in the special fiber under absolute Frobenius is that open. Changing a generator by a unit multiplies (3) by the $p$th power of that unit on $D$. Thus the local germs give the section of the Frobenius pullback of the normal bundle. Equivalently it is the homomorphism from the Frobenius pullback of the conormal line to $\mathcal O_D$ obtained by applying $\Phi^*$ to the lifted ideal and dividing modulo that ideal by $p$. If $\Phi Z=\sigma Z\bmod p^2$ and $Z$ lies in the specified lift of $D$, then $\sigma Z$ does also, as the model coefficients at this split prime are in $\mathbf Z_p$. This forces (3) to vanish at $z$.

Were $\kappa_D=0$, the endomorphism $\Phi$ would preserve the divisor ideal modulo $p^2$, since $f^p$ already belongs to that ideal. Its restriction would give a Frobenius lift on the smooth curve modulo $p^2$. For such a lift $\widetilde F$ the divided differential $d\widetilde F/p\bmod p$ is a morphism $\operatorname{Frob}^*\Omega_D^1\to\Omega_D^1$. It is nonzero: in an étale parameter $t$ its value on $dt$ is $t^{p-1}dt+dh$, whose Cartier operator is $dt$. But the degree of the source is $p(2g-2)$, greater than the degree $2g-2$ of the target. A nonzero morphism of those line bundles is impossible. This proves nonvanishing. Adjunction on the abelian surface gives $\deg N_{D/A^2}=2g-2$, proving the zero count. In genus one a smooth curve in the abelian surface is a translate of an elliptic subgroup, by translating a geometric point to the origin and applying the rigidity of maps of abelian varieties. In genus zero there is no nonconstant map to the abelian surface.

## A threshold for the original rational logarithms

Fix the two original rational generators $P,Q$. At the split good prime $p$, the order $\#A(\mathbf F_p)$ is prime to $p$ by rational three-torsion and Hasse. Thus $e_p>0$ means the lifts of both $P$ and $Q$ are equal modulo $p^2$ to their prime-to-$p$ torsion lifts. Indeed their differences from those lifts are formal points, and the formal logarithm preserves valuation on $p\mathbf Z_p$. The same holds in unramified extensions for every prime-to-$p$ division point of a fixed CM combination of $P,Q$ plus prime-to-$p$ torsion. To see this, choose a division root of its torsion lift reducing to the desired residue point. The root is prime-to-$p$ torsion, inertia fixes it, and the formal multiplication by the prime-to-$p$ denominator is invertible. This propagates equality modulo $p^2$. Each torsion lift satisfies $\Phi Z=\sigma Z$ by CM reciprocity and good reduction.

Consequently, if a smooth genus-$g$ curve as above has more than $p(2g-2)$ **distinct reductions** on it of pairs in the prime-to-$p$ division hull of the original points which themselves lie on the lifted curve modulo $p^2$, then $e_p=0$. Reduction points may be taken over different unramified extensions. This conclusion can be checked after any separately specified halving and Gaussian Frobenius condition. Merely finding the points on $D$ modulo $p$, or a simple zero of a nonlinear function along an arbitrary tuple, does not produce points on the lift modulo $p^2$. For one fixed curve of genus at least two, Mordell–Lang gives only finitely many characteristic-zero intersections with this fixed finite-rank division hull. Thus achieving the threshold at unbounded study primes requires changing the curve or finding genuinely local modulo-$p^2$ intersections. The threshold supplies no such family at present.
