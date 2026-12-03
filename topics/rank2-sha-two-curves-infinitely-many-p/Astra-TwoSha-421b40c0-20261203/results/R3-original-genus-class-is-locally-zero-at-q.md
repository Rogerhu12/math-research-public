# R3: The ramified place of the original integral genus class is uniformly zero

**Status: proved intermediate obstruction.** This is an exact local vanishing result for the specified original class, not a global vanishing claim and not the infinite-prime target.

Fix D=Q(√−959), H=H_D, H_q the ring class field of conductor q with q inert in D and Q(i), X=X₀(32) pointed at infinity, C=Gal(H_q/H)=⟨σ⟩ of order n=q+1, N=Σσ^j, Δ=σ−1 and D_C=Σjσ^j. Let P=Σ_{a∈Pic O_D}γ(a)x_a and Y₁=2(1−c)P for the original full genus packet with γ=χ137 restricted to G_D. Let Y_q and α_q be the original child sum and its class in (ker N)/Δ(ker N).

## The base point is zero integrally

For b∈Gal(H/D), bP=γ(b)P. Conjugation inverts b, so (1−c)P also transforms by γ under this group and by −1 under c. As γ extends to the even χ137 on G_Q, its odd extension is χ137χ_{−959}=χ_{−7}. Hence T=(1−c)P corresponds to a rational point of X^(−7). The Gross–Zagier height identity for the unramified genus character at the original 32-marking makes P torsion: the twisted base-change L-function is, up to the common isogeny at 2, L(E137,s)L(E7,s), and its derivative at 1 vanishes because E137 has rational rank two, so L(E137,1)=L′(E137,1)=0 by the analytic-rank-zero/one theorems. The 32-Heegner hypothesis holds, as −959≡1 mod 8. One may equally apply the height identity after the fixed modular isogeny because a finite isogeny kernel preserves torsion.

Here X has model y²=x³+4x; hence X^(−7) has model y²=x³+196x. At the good inert primes 3 and 19 the orders are 4 and 20, because the Gaussian CM traces vanish. Injectivity on prime-to-characteristic torsion excludes every odd prime: use 3 for all odd primes other than 3 and 19 for 3. The only rational 2-torsion other than the origin has x=0. A double equal to this point requires x²=196 by the doubling formula, so x=±14; the corresponding y² values are ±7·28², neither a rational square. Thus X^(−7)(Q)_tors has exponent two. The original factor of two gives Y₁=2T=0, as an actual point before reduction.

## Full integral local cokernel at q

Fix w|v|q in H_q/H/D. The principal inert prime (q) splits completely in H/D, so H_v is unramified quadratic over Q_q, with residue k=F_{q²}. The local reciprocity quotient F_{q²}^×/F_q^× is the whole cyclic C. Therefore L=(H_q)_w/H_v is totally and tamely ramified of degree n, with this same residue field. X has good reduction, and Fr_q²=[−q], hence X(k)=X[n] geometrically via reduction. The residue group has no q-primary torsion; its n-torsion lifts canonically via the finite étale n-torsion scheme to X(H_v)[n]. This gives a C-equivariant decomposition

    X(L)=X(H_v)[n] ⊕ X₁(L),

where X₁ is the kernel of reduction and C fixes the first summand. Multiplication by n is an automorphism on the pro-q formal group X₁(L). Write K_w=ker(N:X(L)→X(L)). The identity ΔD_C=n−N shows explicitly that for each y∈K_w∩X₁(L), the formal point z=[n]^{−1}D_C y belongs to K_w and satisfies Δz=y; indeed ND_C y=0. Meanwhile K_w∩X₁(L) has no Δ-invariants (as an invariant there has ny=0). Thus Δ acts bijectively on this entire subgroup. The local norm-zero quotient, not merely one graded piece, is consequently

    K_w/ΔK_w ≅ X(k) ≅ (Z/nZ)², via reduction.                      (∗)

In particular there is no integral congruence at any formal depth on a norm-zero y after its residue vanishes.

The complete, flag-preserving Heegner congruence at q sends every descending q-child to Fr_q of its parent on reduction. It respects each of the original 32-flags and also each conjugate sum. See [the original complete marked local comparison](../../../rank2-sha-infinitely-many-p/results/R1082-fixed-elliptic-quotient-angular-derivative-and-usual-selmer-bound.md), second section, esp. (2); before the Hall trace the multiplicity is one for one chosen child per parent. The equality is semilocal if c permutes the primes w, where the rational q-Frobenius commutes with the permutation and the residue-field isomorphisms. Therefore

    red_w(Y_q)=Fr_q(red_v(Y₁))=0,   loc_w(α_q)=0 in (∗).

For any integer a the unique formal solution of Δz=aY_q, Nz=0, in the semilocal product is z=[a/n]D_C Y_q; additional local solutions differ by the fixed torsion X(k) in each factor. This yields, in particular, a formal solution of all the conjugation-compatible conditions for a=4: cY_q=−Y_q and cD_C Y_q=D_CY_q+nY_q imply cz=σz, using equivariance of unique formal division. Thus for all q in the candidate progression the exact local equation and reflection are solvable, even if the global equation fails. Local p-torsion at p|q+1 must be retained in explaining the quotient; unlike the Mordell–Weil group in the source, X(L) contains the entire X[n].

The same norm-kernel quotient has a global realization: over H let A=ker(Res_{H_q/H}X→X), a connected abelian variety since over a splitting field the sum map on X^n has connected kernel. The endomorphism Δ of A is an isogeny, its geometric kernel the diagonal X[n], as is seen by writing the cyclic shift on n coordinates and imposing their sum zero. Thus K/ΔK=A(H)/ΔA(H) injects by Kummer into H¹(H,X[n]). Formula (∗) shows the image of this particular class is locally trivial at q. The argument makes no assertion of global divisibility or of the required infinitely many prime divisors of ord(α_q).

## The first nonzero ramified digit also inverts

Choose a uniformizer π_L of L and write ζ = red(σπ_L/π_L), a primitive nth root in k by tame total ramification. In any formal parameter t of the rational marked curve, X_d(L)/X_{d+1}(L) ≅ k additively for d≥1 via P↦t(P)/π_L^d modulo π_L. Inertia acts on this graded piece by ζ^d. If y∈K_w∩X₁(L) is nonzero with exact formal depth d, then n does not divide d. Otherwise N acts there by n, nonzero in k, contradicting Ny=0. The unique formal inverse z of Δz=y has exactly this same depth: the identical norm-zero argument for z shows Δ preserves its first nonzero depth. Its actual first residue is

    red(t(z)/π_L^d) = (ζ^d−1)^(−1) red(t(y)/π_L^d).

For the right side 4Y_q on the stated ray q is odd, hence its first residue is four times that of Y_q. This formula applies at the actual first nonzero depth even if cancellation among original genus parents has delayed it. If all coefficients vanish, Y_q is already zero in the local point group. There is consequently no remaining nonzero ramified digit to test for failure of the global equation.

There is an explicit single cocycle for the global Kummer realization. Over a separable closure write y_i=σ^iY_q, Σ_i y_i=0. Choose nR=W=Σ_i i y_i and set z_i=R+Σ_{0≤j<i}y_j. Then Σ_i z_i=nR−W=0, z_{i+1}−z_i=y_i, and z=(z_i) is an actual geometric Δ-division of the tuple y in the norm abelian variety. If g|_{H_q}=σ^s, the resulting element of the diagonal kernel is

    δ_Δ(Y_q)(g) = gR−R−Σ_{0≤j<s}σ^jY_q,

with the displayed cyclic ordering and indices 0,…,n−1. This includes its restriction over H_q as the ordinary n-Kummer cocycle of W. It follows by comparing gz and z at coordinate s, where (gz)_s=gz_0, and noting the difference is diagonal since Δ(gz−z)=0. The formula works simultaneously for all divisors of n and exhibits precisely the local lift solved above.

## Original sources and remaining statement

The integral Y_q, reflection and norm conventions are those of the mother [one integral order for all primes](../../../rank2-sha-infinitely-many-p/results/R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md); the implication of a prime divisor of ord(alpha_q) for the entire usual Sha group is [the partial integral order theorem](../../../rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md). The Gross–Zagier height formula used for the original conductor-one packet is the classical published theorem of B. Gross and D. Zagier, *Heegner points and derivatives of L-series*, Invent. Math.84 (1986),225–320, [DOI](https://doi.org/10.1007/BF01388809). The exact rank-two certificate is [the original E137 descent](../../../rank2-sha-infinitely-many-p/results/R1082-exact-rational-rank-and-the-entire-two-primary-sha-of-the-original-curve.md).

The unresolved statement remains that the orders of these global classes have infinitely many prime divisors. This proof shows why arbitrary extra ramified digits at q cannot establish that statement.
