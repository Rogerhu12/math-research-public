# One ramified coordinate with the complete old ring-class field and its actual Euler face

**会话核验：2026-11-30。** 加强[全 full-conductor 饱和点包](R1084-marked-prime-separates-all-saturated-full-conductor-point-packets.md)。本次 L0 是真正完整 K[R]，保留其全部 p-primary、prime-to-p 和原 Artin 标；根核验唯一标记处的实际余域、饱和逆像、完整 Euler 范数及有限除法冻结的同一个 Frobenius 见证。需要的矩阵精度 a 和 X 精度 m 均在预选标记深度 A 以内。

Keep the genuine marking prime q_0=q_P of the preceding saturated-packet construction: at the desired large depth A, E[p^A] is rational over k=F_(q_0^2), all positive base Mordell--Weil points reduce into p^A, and the positive compact class X has nonzero residual local evaluation. The signed negative tester of the paired-last-prime argument is retained. Write L_0=K[R], now the ENTIRE old ring-class field, including all its labels and all of its prime-to-p and p-primary parts. One may alternatively use a genuine quotient of this old field. The fixed K here is Q(sqrt(-7)), with class number one, units +/-1, and q_0 an inert auxiliary prime, prime to R. Let L=K[R q_0] and U=L_0 C_(q_0,D), with C_(q_0,D) the single local ring-class quotient of degree p^D, D<=A. The original ring-class coordinate presentation gives Gal(U/L_0)=I cyclic of order p^D. Since the rational inert prime (q_0) is principal in the old order, it splits completely in L_0. The extension at a place over q_0 in U is totally ramified of degree p^D with residue field k. These facts are unaffected by the size of the old class group.

Use red to denote the p-primary reduction at a fixed such place and pr_+=(1+Frob_(q_0))/2 on E(k) completed at p. For every actual point a in M_U one has the exact relation

    p^D red(a) = red(N_I a).

Indeed every element of I fixes the residue of a. Both p-primary Smith exponents of E(k) are at least A; hence p^D red(a) divisible by p^s implies red(a) divisible by p^(s-D) for D<=s<=A. The same implication holds after pr_+. No bound on the degree of L_0 occurs here.

First let M_sharp be the sublattice {a in M_U : N_I a belongs to res M_K}. It is saturated: M_K is saturated in M_(L_0), and we take its inverse image under an integral homomorphism. Rationally it consists of the whole nontrivial I-isotypical part together with base Mordell--Weil. This includes every remaining mixed order or non-core character that is actually nontrivial on I, irrespective of its behavior at the other old coordinates. For its points, pr_+ red(a) vanishes modulo p^(A-D) by the imposed positive base condition. Negative base points have zero pr_+ reduction because the residue Frobenius at a rational inert prime is precisely the conjugation of K on those points.

There is also a pointwise extension involving the actual missing-character part of the Heegner source, at an explicit finite precision. For EACH original label g in Gal(L/K) put

    B_g = Tr_(L/U)(g P_(R q_0)).

The original Heegner norm relation, with no averaging and no omitted old labels, gives

    N_I B_g = a_(q_0) (g|L_0) P_R.

This is equality of complete points in M_(L_0). In the version using a quotient of the old field put the genuine complete old-kernel trace on the right as well. In particular a_(q_0) divisible by p^A implies red(B_g) vanishes modulo p^(A-D) at q_0 for every g, even though the old point (g|L_0)P_R need not vanish. These are the actual complete q_0-fibers, with each old R Artin label left intact.

More generally fix c>=0 with D+c<=A, and in M_U take all W such that

    p^c W belongs to M_sharp + sum_g Z_p B_g.

The finite family obtained by selecting a basis of this entire lattice is stable as a module under rational Galois. Applying N_I, reducing, and then applying pr_+ gives p^(c+D) pr_+ red(W) divisible by p^A, hence

    pr_+ red(W) vanishes modulo p^(A-D-c).

This bound applies to true completed points and does not assume an artificial projector is integral. In particular for b<=A-D-c it permits matching all of their b-th division data. The stronger statement for infinitely deep divisions of M_sharp alone uses saturation and the independence argument of the preceding paper. No such unbounded statement has been made for the B_g after unlimited divisions.

Here is a direct proof of the finite-depth matching, including the case where the new lattice of labeled W is not saturated. Take a matrix depth a>=max(b,m) for the desired finite tests, impose E[p^a] locally at the marking prime in choosing it, and work over F=U(E[p^a]). Thus this choice must satisfy a<=A; if deeper coefficient fields will be frozen, prescribe the marking depth accordingly. The full old ring-class field is abelian over K and unramified at p. Its intersection with the matrix field over K is trivial by the determinant and the ramification of the nontrivial cyclotomic subfields at p (with the same fixed exclusions as before). At the place of q_0, F has the same residue field k and E[p^a] is rational there. Take an arithmetic residue Frobenius h inside G_F at this place. For each W the restriction of its finite Kummer class is unramified (good reduction and q_0 away from p). The finite Kummer value on h is the standard injective map E(k)/p^b -> E[p^b] evaluated on the residue point, with Frob_(q_0^2) trivial on E[p^b]. This map commutes with Frob_(q_0). Thus its value for W has zero positive component. On the actual global positive X_m the value has a primitive positive component: this holds over K_(q_0), remains unchanged on restriction through the totally ramified extension, and follows from the original signed prime choice. Its evaluation is defined by the ordinary local Kummer class even when X is not globally a point.

Choose tau in G_U with rho_(p^a)(tau)=rho_(p^a)(Frob_(q_0)): this uses the full matrix image over U just noted. The element h (tau h tau^-1) remains in G_F. On Kummer translations of every U-point it acts as 1+rho(tau), since tau fixes U and the point; it kills the entire preceding lattice at coefficient depth b and retains a primitive positive translation of X modulo p^m. Consequently the kernel of all these actual labeled b-th division data contains a primitive translation of X_m. Normality and the full matrix action over U imply that its image is the whole natural module. This proof uses one actual local Frobenius witness and never assumes that the non-saturated sum of point lattices has independent translations. For an additional negative residual tester one may further use the signed conjugation preserving the complete normal lattice and doubling positive translations as in the paired theorem. The common full-rational Frobenius on the old fields and on these point divisions, together with an arbitrary unit change in the evaluation of X, is therefore realized at the two new primes by Chebotarev.

The missing cost is explicit. To recover the bare old point gP_R from the Euler face one would have to divide a_(q_0)gP_R by a_(q_0) when that coefficient is nonzero. Its p-valuation is at least A, whereas the guaranteed finite-division budget on the marked complete point is A-D-b. If a_(q_0)=0 the norm is zero and gives no old point. No independence assertion for all unlabeled divisions of gP_R, and no factorization of the variable new-prime Heegner correspondence through just these marked point divisions, follows from the proved estimates.
