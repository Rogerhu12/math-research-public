# The original integrated two-block orbit and the single exact index in its mixed Mordell--Weil lattice

**已证明（2026-11-30，在下述原 bad-prime 输入下）。** 本条把同一原始点的完整积分系数实际下降到有限 Galois cohomology，再把混合部分恢复为 $U$ 中的点，并算出其在整个混合 Mordell--Weil 格中的精确指数。没有把有限 cohomology 的单个系数直接称为点；所得指数与 bad-prime 输入相容。

Inputs are [the actual two-axis field and all its faithful factors](R1084-both-original-axis-fields-and-the-exact-total-cyclic-cost.md), [the full original circle secondaries](R1084-individual-full-circle-secondary-heegner-points.md), and [the true faithful finite quotients at every required order](R1084-all-partial-characters-on-the-first-original-affine-chart.md). The latter statement is used only for the proved rank-one and uniformizer-killed finite quotient; no unproved reverse affine-chart descent is used.

Source checkpoint: 45a2cda8d6f23621e119af5f579e63adde10cbfb9b4dbfd55590d2643684b216. The proof below keeps all original labels and genuine integral abelian-variety morphisms.

Use the actual two-block plane for E=389a1, K=Q(sqrt(-7)), under the bad ordinary-prime hypothesis. Take n=p^m, G=Gal(U/K)=<s> x <t> of type (n,n), and L=K[R] with the full original Artin labels. Each R0 generator has image s and each R1 generator image t. Use the original oriented Heegner point P_R, the two independent positive compact usual directions X1,X2, and the original two individually calibrated secondaries. We can take every required finite precision in advance. In particular choose B large compared with m and the final desired comparison precision, ensure that q+1 and a_q are divisible by p^(B+m) at every auxiliary prime, and that the raw complete derivative D_R P_R vanishes modulo p^B as a genuine point over L. The latter follows from the original vanishing of its integral finite Kummer at this precision. The individuals read X1 and X2 (with their established signs and one common unit) on reduction. None of the points needs to be replaced by a missing-mark lower-conductor source.

Write M_F for the p-completed Mordell--Weil group of E over a field F. These solvable fields have no rational p-torsion. All inclusions M_F in M_L are saturated: if a point of L has its p-power multiple rational over F, each conjugate difference is p-power torsion and hence zero. Apply the same argument to the completed lattices using the true difference operator and flat completion. Let D denote a desired positive precision strictly greater than m; for example choose B >= D+4m+2.

## Actual integrated coefficients

In A_B=(Z/p^B)[G] define [i]_u=sum_(k=0)^(i-1)u^k, with [0]_u=0. For u_k=s at each mark of R0 and u_k=t at each mark of R1 form

$$\mathcal F=\sum_g\left(\prod_k[i_k(g)]_{u_k}\right)\otimes gP_R\ \in A_B\otimes(M_L/p^B).$$

All i_k are the full integer representatives from 0 to q_k, including their prime-to-p parts. Let tau_k be the actual full circle generator. Applying tau_k on the POINT coefficient reindexes i to i-1. For i nonzero one has [i-1]_u=u^-1([i]_u-1). At i=0 the discrepancy from this formula is u^-1[q_k+1]_u times the label-zero contribution. The entire deleted-mark sum is the complete q_k-norm a_(q_k) of the smaller Heegner point, with all other factors kept. The label-zero wrap has factor

$$[q_k+1]_u=\frac{q_k+1}{n}N_u,\qquad N_u=1+u+\cdots+u^{n-1}.$$

Consequently the deleted face and the wrap both vanish at the working precision. We obtain tau_k F = u_k^-1 F, with the operation on the left acting solely on the actual points. On writing F in the group basis, its coefficient at g in G is therefore g times its coefficient at 1; denote that latter coefficient by w_L. It lies in (M_L/p^B)^Gal(L/U). The true finite Kummer of w_L uniquely descends to w in H^1(U,E[p^B]) by inflation--restriction and the absence of E[p](L). This descent is compatible with all coefficient reductions.

The augmentation of F is D_R P_R, so N_G w_L=0 modulo p^B. Reduction modulo p gives two genuine independent first derivatives in the augmentation variables. Explicitly evaluate each group coefficient with weight its s-exponent, or its t-exponent, modulo p. The weight in s is the sum over marks of R0 with binom(i_k,2) at that mark and i_l at each other mark, since the derivative of [i]_u at 1 is binom(i,2). Reducing the exponent modulo n does not change the result modulo p. The same holds on R1. The calibration, restriction injection and independence of X1,X2 give two independent classes in M_L/p. In group notation x=s-1,y=t-1, mod p one has N_s=x^(n-1), N_t=y^(n-1), and sum_i i s^i=s dN_s/ds=-x^(n-2)-x^(n-1). Thus the two independent elements are, up to signs and the vanishing full norm, x^(n-2)y^(n-1)w_L and x^(n-1)y^(n-2)w_L.

It follows that the full orbit of w_L gives a split injection of coefficient modules

$$A_B/\bigl((\mathbf Z/p^B)N_G\bigr)\ \hookrightarrow M_L/p^B.$$

Here split refers to Z/p^B-modules, not to G-modules. Over k=F_p the source is k[x,y]/(x^n,y^n,x^(n-1)y^(n-1)); its socle is exactly the two indicated monomials (use the monomial basis). Every nonzero submodule meets the socle. Its image there is injective by the two actual derivatives, proving injectivity. Both integral coefficient modules are free over Z/p^B as modules for the coefficients alone. The residual injection therefore has a unit maximal minor, proving the assertion through the stated precision. Its reduction to any smaller precision is the same injection. This is an actual integrated orbit both in M_L/p^B and, under the unique Kummer descent, in finite Galois cohomology over U. Its complete single coefficient w has not yet been claimed to be a point of U.

## Integral recovery of the mixed element on U

The class xy w is usual at every place of U. At q in R0 the decomposition group of U/K is exactly <s>, the other ring labels split, and the local extension is totally ramified of degree n. Its residue cardinality is q^2. At a place above q the action of s on H^1(U_w,E[p^B]) is trivial. Indeed E[p^B] is already constant over the quadratic base field at q. For tame inertia tau over K_q, the tame pro-p inertia of U_w is generated by tau^n up to a unit. Conjugation by tau on a Frobenius lift changes it by a power of tau^n whose exponent is plus or minus (q^2-1)/n; conjugation fixes the inertia generator. The exponent is divisible by p^B. The wild q-inertia has zero H^1 with these coefficients. Thus any representative of s acts trivially on the required cohomology; inner automorphisms of the local subgroup act trivially on cohomology as usual. An identical argument with t applies to R1. Since G is abelian the assertions hold at all primes above the same q, so xy w has zero localization everywhere above R. At the prescribed study and bad places use the original split or prime-to-p finite descent. At other finite places outside R, an unramified extension leaves inertia unchanged, and the original point Kummer is finite at good primes away from p. These are the very finite local conditions used to descend the raw derivative. Therefore xy w is a class of the usual finite Selmer over U. Equivalently use the actual Weil restriction B_U from U to K.

Here the exact group-ring multiple needed to return to a point is bounded independently of the auxiliary field degrees. For each nontrivial rational character orbit of G write H for its kernel, C=U^H, d=[C:K] and choose a generator for Gal(C/K). Let J be the order-p subgroup of this cyclic quotient. The genuine norm B_U->B_C, followed by p-N_J on B_C, takes values in the connected norm kernel A_d=B_C->B_(C^J) (here A_d means the kernel of that homomorphism). Follow it by the genuine coordinate inclusion into B_U. Multiplication by d/p now gives exactly

$$|G|e_\chi=\frac d p N_H(p-N_J),$$

since e_chi is the difference of the two subgroup averages at H and its index-p overgroup. This is an equality of integral endomorphisms; no central idempotent is applied after a division by p. The original results at the TRUE conductor and order of every character give rank one over its faithful ring and the full finite usual Sha on A_d killed by its uniformizer, hence killed by p. Thus applying p times this composite to the finite Selmer class produces a true Kummer over U. The trivial-character contribution N_G xy is identically zero. Summing yields a completed point P in M_U whose p^B-Kummer is p n^2 xy w. Its restriction to L equals the finite Kummer of p n^2 xy w_L. In M_L this makes P divisible by p n^2 when B>2m+1, and saturation of M_U allows the same division in M_U. We get an actual point P' with

$$P'\equiv xyw_L\pmod{p^{B-2m-1}M_L}.$$

The two actual point norms N_s P' and N_t P' are divisible by the same power of p in M_U, since N_s x=N_t y=0 and M_U is saturated in M_L. Define

$$z=\left(1-\frac{N_s}{n}\right)\left(1-\frac{N_t}{n}\right)P'.$$

The two correction terms and the double correction are integral, even if treated with the cruder loss 2m on the double term. Thus z is an actual completed point of U, killed by N_s and N_t, equal to xy w_L modulo at least p^D in M_L. This construction concerns the actual original full point and its coefficients. It uses the finite Selmer local conditions and the full faithful Sha bounds at exactly the specified conductor. A statement solely about an abstract rational representation would not give this integral congruence.

## Exact saturation of the original mixed orbit

Let M_mix=ker(N_s : M_U->M_U) intersect ker(N_t : M_U->M_U). All faithful rational components nontrivial in both coordinates occur with multiplicity one. The number of individual geometric characters with both coordinates nontrivial is (n-1)^2, so M_mix has this rank over Z_p. Its inclusion in M_L is saturated. The orbit map on the actual z is

$$B_0=\mathbf Z_p[G]/(N_s,N_t)\longrightarrow M_{\rm mix},\qquad a\longmapsto az.$$

The source is free of rank (n-1)^2; each of the two monic norm factors has degree n-1. Over Z/p^D, multiplication by xy identifies the source with the ideal xy A_D. One can see this first for a single cyclic group: x maps the free group ring onto its augmentation kernel with kernel the free line N_s. Tensor the two split sequences of modules over the coefficient ring. In A_D a multiple c N_G belongs to xy A_D exactly when nc=0 modulo p^D. Indeed the ideal is precisely the matrices with row and column sums zero (use the elementary decomposition of each group ring into its augmentation ideal and its identity coordinate). Every row and column sum of c N_G is nc. By the actual orbit injection above, the kernel of the residual orbit map through precision D is therefore isomorphic to

$$\{c\in\mathbf Z/p^D:nc=0\}=p^{D-m}(\mathbf Z/p^D),$$

a single group of order n. Computing the reduction in M_mix or M_L is identical by saturation. Since D>m and the two free source and target ranks agree, Smith normal form shows that the map is injective integrally, all but one elementary divisor are 1, and the remaining divisor is exactly n. An actual rank loss would already contribute p^D to this kernel. In particular the original mixed Heegner orbit has the precise integral index n in its full simultaneous norm-zero Mordell--Weil lattice.

The missing point may be specified integrally. Write U_s=(N_s-n)/x and U_t=(N_t-n)/y as the integral polynomials in x,y obtained by taking the indicated polynomial divided differences. In B0 put b=U_s U_t. Its image under multiplication by xy in A_m is N_G. Thus b z is divisible by n in M_mix. The element b is primitive in B0: modulo p it is x^(n-2)y^(n-2) in k[x,y]/(x^(n-1),y^(n-1)). Hence b z/n generates the full additional quotient, and

$$M_{\rm mix}=\mathbf Z_p[G]z+\mathbf Z_p\,\frac{bz}{n}.$$

This identifies the saturated position for every genuine lift z satisfying the proved comparison precision, with its actual rational characteristic summands fixed. It does not identify the pure-axis contributions to the single coefficient w as points of U. In particular characters with a nonzero nonunit first coordinate and unit second coordinate still require control of their low-root derivatives on the earlier block. The original usual Sha finiteness assertion remains open.
