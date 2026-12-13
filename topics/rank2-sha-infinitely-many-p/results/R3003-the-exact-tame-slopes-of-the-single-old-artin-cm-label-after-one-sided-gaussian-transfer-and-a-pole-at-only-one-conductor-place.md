# R3003 — The exact tame slopes of the single old Artin CM label after one-sided Gaussian transfer and a pole at only one conductor place

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-tame-slopes-of-the-single-old-artin-cm-label-after-one-sided-gaussian-transfer-and-a-pole-at-only-one-conductor-place.md)。以下保留全部证明正文。

# The exact tame slopes of the single old Artin CM label after one-sided Gaussian transfer and a pole at only one conductor place

Use the two one-sided ray periods $P_q^s$, $s=\pm1$, and their differences $V_s$ in [the rational norm denominator construction](../notes/2026-12-13-one-rational-norm-of-a-one-sided-ray-period-at-each-conductor-and-the-exact-denominator-at-every-regular-order-prime.md). We also use the same construction on the quotient of order $p$ for $p=P^+(q-1)>X^\beta$, $q\asymp X$, with $2/3<\beta<0.6759$ and $q$ in [the retained family for the two curves](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md). Fix a place of the algebraic numbers above $q$, of valuation $v_q(q)=1$, and the CM orientation at that place. For each nontrivial angle $\chi$ write $d_\chi\in\{1,\ldots,p-1\}$ for the conductor jump and $h_{A,\chi},h_{C,\chi}$ for the two nonnegative even primary lengths in that reference. They are on the **same** angle. Put
$$
               e_\chi=(h_{A,\chi}+h_{C,\chi})/2,\qquad
               D=\max_{e_\chi=0}d_\chi .                                \tag{1}
$$

At this place the undepleted Artin first-stratum Fourier coefficient has the exact valuation
$$
            v_q\bigl(\mathcal B(\chi)\bigr)=e_\chi-d_\chi/p.             \tag{2}
$$
The transferred array in the one-sided field unramified at the chosen place has Fourier valuations $e_\chi$. The transferred array in the other one-sided field has Fourier valuations $e_\chi+1-2d_\chi/p$. These formulas apply to $V_s$ and to its unique trace-zero additive primitive $P_q^s$ on the quotient of order $p$. In particular the latter field is totally ramified there, and the **single algebraic number**, hence every one of its conjugates over $K$, has valuation
$$
                              1-2D/p<0.                                 \tag{3}
$$
On the unramified side all conjugates are integral, and at least one is a unit. The conductor bound gives
$$
                  2D/p-1\ \ge\
                  \frac{\log\log q-O_\beta(1)}{\log q}-O(1/p).
                                                                            \tag{4}
$$
The full prime-to-six period in the ramified direction also has a pole of at least this magnitude. These are poles at the moving conductor $q$; the different denominator primes at issue for the original usual primary are the regular divisors of $q-1$.

## Absolute normalization of one Eisenstein reading

Denote the undepleted Eisenstein first-edge table of the old test by $\mathcal C$, for $e=\theta(1)$ and toric weight $\mu_C$. We give the conversion between the spherical torus integral and the algebraic CM sum, which matters before taking a ratio. At each old lattice the input differential is fixed. Each first quotient by a cyclic subgroup has period lattice containing the original lattice with index $q$, when its differential pulls back to the input differential. Its covolume is $1/q$ times the old covolume. On an elliptic curve with differential the Petersson-normalized absolute value of a weight-one section equals its algebraic absolute value times the square root of this covolume, up to the fixed convention for the archimedean measure. Thus the algebraic value at each such quotient, relative to the unitary normalization of the old component, acquires a factor $\sqrt q$. This ratio is independent of the neighbor, and applies also after each of the fixed old isogenies. Equivalently it follows directly from $|\omega_1|^{-1}|e(\tau)|$ for the differential lattice $\omega_1(\mathbf Z+\tau\mathbf Z)$, whose covolume is $|\omega_1|^2\operatorname{Im}(\tau)$.

The weight-one Hecke convention divides the algebraic first-edge sum by $q$. The unit torus acts on the $q-1$ descending lines with equal measure $1/(q-1)$. The conversion of this torus average to the algebraic stratum sum therefore has absolute factor $(q-1)/\sqrt q$. In this calculation the archimedean *phase* is the weight-one trivialization at the original CM differential; transport by the quotient isogeny fixes its complex differential on the universal covering plane. The corresponding positive metric change is the covolume ratio just computed. All old CM normalizations and the old infinite torus character stay fixed.

For a nontrivial angular character the split local Tate integral of the translated Eisenstein lattice $\{(x,y):x\equiv y\bmod q\}$ has normalized absolute value $\sqrt q/(q-1)$, as calculated in [the unfolded Eisenstein comparison](../notes/2026-12-13-one-eisenstein-cm-denominator-identifies-the-genuine-wild-table-with-the-actual-heegner-point-quotient-up-to-its-original-augmentation.md). Its local central Euler factors are one. Multiplying gives one, including the full conductor dependence. With the same real old period as for the individual CM value $x_C(\chi)=L_K(\psi_C\chi,1)/\Omega_C$, the global unfolding consequently gives
$$
                  |\mathcal C(\chi)|=c\,|x_C(\chi)|,                     \tag{5}
$$
for a fixed $c>0$. Both quantities belong to fixed complex real-sign lines: inversion of the real edge and conjugation of the old test gives the line for $\mathcal C$, and conjugation of ideals gives reality of the Hecke value with a real period. After a fixed factor $1$ or $\sqrt{-3}$ the ratio is real of fixed absolute value. This fixed absolute value is algebraic by evaluating at one nonzero algebraic pair. Its valuations at all sufficiently large conductors vanish, regardless of the sign of the individual ratio. This passage to exact valuations requires the real-sign lines in addition to (5).

The individual CM value has valuation $h_{C,\chi}-d_\chi/p$ by [the single-component conductor formula](../notes/2026-12-13-the-exact-ramified-tame-pole-of-each-individual-cm-value-and-of-every-low-degree-moment-of-the-true-one-sided-period-product.md) applied to $C$. The same Lie jump applies for $A,C$, with the fixed CM orientation, since it comes from the same tame angular eigenspace. The real point ratio $Z(\chi)$ satisfies $Z(\chi)^2=k x_A(\chi)/x_C(\chi)$ with $k\in\mathbf Q_{>0}$ fixed by [the normalized relative point comparison](../notes/2026-12-13-simultaneous-avoidance-of-two-prescribed-residues-by-the-actual-heegner-point-quotient-on-common-empty-conductor-components.md). The actual Artin-to-Eisenstein quotient at this angular order is a fixed factor times this ratio, up to sign and a group translate. Their possible translates have valuation zero. Combining these three equalities gives (2).

## Distributing the two Gauss slopes

For each nontrivial $\chi$ the two Fourier multipliers from the cyclotomic period matrix are opposite Gauss sums and their valuations are complementary fractions in $(0,1)$, by the Gauss calculation in the norm denominator construction. The group-ring Fourier matrix on this quotient and its inverse are integral at $q$, as $q\equiv1\bmod p$. In the one-sided field unramified at the selected prime all Fourier valuations must be integers: the character roots already belong to $\mathbf Q_q$. By (2) the Gauss multiplier in this direction must have valuation $d_\chi/p$. The other Gauss sum then has valuation $1-d_\chi/p$. Here the arrays are compared with their original $\chi$ labels, allowing the inverse labels in one target when its angular generator is reversed. This proves the two formulas for $V_s$. Passing to $P_q^s$ divides each nonzero component by a $q$-unit $\chi(\tau)-1$ and possibly changes its sign, by the exact difference equation. The trivial component is zero.

At the ramified side the $p-1$ valuations have pairwise different fractional parts, since multiplication by $2$ permutes the nonzero indices modulo $p$. Every nonempty-length component has positive valuation there as $e_\chi\ge1$. More than half the components have $e_\chi=0$. Indeed the empty proportions for $A,C$ separately exceed $3/4+(\log\log q-O_\beta(1))/(4\log q)$ by the two-curve result cited above. Their same-angle intersection has size at least $(p-1)(1/2+(\log\log q-O_\beta(1))/(2\log q))$. Since the $d_\chi$ are a permutation, $D$ is at least this large. The unique smallest valuation is therefore the negative number in (3), which survives inversion of the Fourier matrix in every coefficient. This proves (3) and (4). In the unramified field the presence of a nonzero Fourier component of valuation zero and invertibility of the Fourier matrix prove the unit assertion.

For a quotient replacing $n$ by $p\mid n$, trace from the larger one-sided field projects $V_s$ to its smaller version: summing the translates of each Gauss period over the kernel gives the smaller Gauss period, and summing the Artin labels over that kernel gives the smaller Artin coefficient. The same holds for $P_q^s$, since trace commutes with $\tau-1$ and its trace to $K$ is zero. Total ramification of the larger one-sided field at the marked prime gives the same valuation for every conjugate there. The trace inequality then gives the asserted pole lower bound at full $n$.

## The opposite conductor place at full composite order

For completeness there is a geometric integral bound for any sufficiently large good split $q$ and the full $n$, independently of the retained family. On each of the finitely many fixed old CM curves the $q$-divisible group splits over the local integers according to $\mathcal O_K\otimes\mathbf Z_q=\mathbf Z_q^2$. It has one connected and one étale factor. Each descending line projects isomorphically to the étale factor on geometric generic fibers. Over a finite extension trivializing the torsion its generator specializes to a point of exact order $q$ on the special fiber. The sections generated by this point stay disjoint, so the flat closure of the subgroup is étale. The quotient isogeny pulls a generating differential back to a generator. The integral weight-one form and old prime-to-$q$ markings therefore give integral individual evaluations before the explicit factor $1/q$. Thus all $q b_i$ are integral at both primes over $q$.

The anticyclotomic field is totally tamely ramified of degree $n$ at each of these primes. All $q b_i$ have the same reduction; their sum is zero and $q\nmid n$. Their common reduction is zero. Similarly all the conjugates of the cyclotomic weight $G=\sum_j j\Pi_j$ have the same reduction. In the compositum at $q$ the inertia image has size $n$, since only one of the two residue-unit directions is ramified there. Subtracting $G$ in the defining trace sum yields $v_q(qP_q^s)\ge 2/n$. On the unramified side this gives $v_q(P_q^s)\ge0$ by integral valuation; on the ramified side it gives $v_q(P_q^s)\ge-1+2/n$.

Finally complex conjugation fixes the periods $\Pi_i$, since $\ell(-1)=0$, and sends $b_i$ to $\varepsilon b_{-i}$ in the real-origin convention. Thus it interchanges the two numbers $P_q^+,P_q^-$ up to the fixed sign $-\varepsilon$ (or a group translate with changed origins). Their two rational norms are equal exactly, as their degree $2n$ is even.
