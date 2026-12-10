# The divided Rubin–Stark determinants give a submodule of the original strict Kummer line

R57 Supplement 334. Use the notation and hypotheses of R331. Fix one of the two original curves, a sufficiently large good inert \(p\) and \(n\ge1\). Set \(F=K(E[p^n])\), \(O=\mathbf Z_{p^2}\), \(O_n=O/p^n\), \(\Delta=D\times H=\mathrm{Gal}(F/K)\), \(e=e_\omega\), \(R=O[H]\), and \(\mathrm{ev}:R\to O_n\) for the actual \(\psi_n|_H\). Keep the earlier \(S\) and an admissible smoothing set \(T=\{\mathfrak t\}\) as there: \(S\) contains infinity and all ramified places, and \(\mathrm{Fr}_{\mathfrak t}=-1\) with residue characteristic prime to the roots of unity of \(F\). Write \(u=\epsilon^\infty_{F/K,S,T}\) on the \(e\)-summand. Use the same arithmetic Artin convention and keep one ordering of the two split places throughout.

Let \(x:A_n\twoheadrightarrow O_n\) be the actual primitive strict Mordell–Weil Kummer character from the two original rational points. Let \(I_1=\operatorname{Fitt}_{O_n,1}(A_n)\). There is a single module of test functions, independent of all subsequent choices of split primes. For every pair of such tests the divided degree-two Stark evaluations define one strict class \(b\in\operatorname{Hom}_{O_n}(A_n,O_n)\). Their span is exactly
\[
              \langle b\rangle=I_1\, O_n x.                         \tag{1}
\]
For every \(a\in A_n\) the ideal of all their values is \(x(a)I_1\). If \(I_1\ne0\), some single pair of tests yields a generator of the right side of (1). The coefficient in (1) can include the full unramified torsion index, and can vanish identically at this depth. No arbitrary choice of local linear forms is built into (1).

## One module of integral tests

Write \(F_T^\times\) for all elements of \(F^\times\) locally congruent to one above \(T\), with no restriction on their divisors away from those places. Set
\[
              M=e(O\otimes_{\mathbf Z}F_T^\times).
\]
For every finite \(S'\supset S\) disjoint from \(T\), \(U_{S'}=e(O\otimes\mathcal O_{F,S',T}^{\times})\) is an \(O\)-direct summand of \(M\). Before tensoring, the quotient injects by divisors in the free abelian group on primes outside \(S'\cup T\) and so is free abelian. Tensoring with \(O\) is exact. The \(e\)-part of the resulting free quotient is \(O\)-projective, giving an \(O\)-linear splitting. This works for the infinite-rank module \(M\). Consequently every \(R\)-linear map \(U_{S'}\to R\) extends to an \(R\)-linear map \(M\to R\). Indeed, take the coefficient of \(1\in H\), extend that \(O\)-linear functional to \(\ell:M\to O\) using the splitting, and set
\[
                m\longmapsto\sum_{h\in H}\ell(h^{-1}m)\,h.
\]
This extension entails no division by \(|H|\). In particular exterior products of two such maps account for all the integral contractions appearing in the BKS formula for any one split auxiliary.

The following published ingredients apply at this possibly wildly ramified coefficient. Bullach–Hofer, *Documenta Math.* 28 (2023), Theorem 5.8(b), gives integral equivariant leading terms because \(\mathrm{Gal}(F K^{\mathbf Z_p^2}/K)=D\times\mathbf Z_p^2\) has no \(p\)-torsion. Burns–Kurihara–Sano, *Documenta Math.* 21 (2016), Theorem 1.5(ii), with \(i=0\), gives the Fitting formula using the **transposed** Selmer module. As checked in R331, the \(e\)-components of the ray and ordinary class groups agree here: on residues at \(T\) the order-two decomposition generator acts trivially on the \(p\)-Sylow and has \(\omega=-1\), and the permutation modules at finite \(S\) vanish on \(e\). In the rank-one instance at \(S\) the free summand in the transposed Selmer group is \(R\). Therefore for every integral test \(\alpha:M\to R\)
\[
       \operatorname{ev}(\alpha(u))\in\mathrm{Fitt}_{O_n,0}(A_n)=0. \tag{2}
\]
The last equality is exact at every depth, since \(x\) splits off \(O_n\). Rank-one integrality means \(\alpha(u)\in R\) even if \(u\) is first defined in the rational exterior bidual. The cited theorem does not invert \(p\) before (2).

## The resulting unramified class

Fix \(\alpha,\beta\in\operatorname{Hom}_R(M,R)\), and put
\[
       D(z)=\alpha(u)\beta(ez)-\beta(u)\alpha(ez),
       \qquad z\in F_T^\times
\]
in additive notation for the module of units. On \(S\)-units \(D\) vanishes in the rational group ring: the \(e\)-part of the rational \(S\)-unit module has rank one at every simple constituent of \(R[1/p]\). Equation (2) gives \(\operatorname{ev}D(z)=0\) for every \(z\in F_T^\times\).

For an ideal \(\mathfrak a\) supported outside \(S\cup T\), choose \(m>0\) and \(z\in F_T^\times\) such that \((z)=\mathfrak a^m\) outside \(S\). Associate to it \(D(z)/m\), in \(R[1/p]\) initially. It is independent of both choices, by passing to a common multiple and the vanishing on \(S\)-units. A change \(\mathfrak a\mapsto(a)\mathfrak a\) by a principal divisor with \(a\in F_T^\times\) adds \(D(a)\). For any given ray \(S\)-ideal class, one may choose a representative that is a prime \(w\) of \(F\) above a prime of \(K\) splitting completely in \(F\). In fact the corresponding ray \(S\)-class field is Galois over \(K\), and an element of its Galois group over \(F\) representing the class gives the required prime by Chebotarev, choosing \(w\) to select the original conjugate. For this representative the quotient \(D(z)/m\) is integral by the rank-two BKS formula for \(S\cup\{\mathfrak q\}\), \(\mathfrak q=w\cap K\): the ordered element equals \(u\wedge(ez/m)\) over \(R[1/p]\) by the extra split Euler zero and the equivariant valuation row. The same integrality follows for every representative by adding \(D(a)\in R\).

We may now evaluate \(D(z)/m\) in \(O_n\). Its value depends only on the ray \(S\)-ideal class, by (2), and is additive by using a common \(m\) for a product. It is \(\psi_n\)-equivariant: the action on \(ez\) is the tame character times the regular action of \(H\), and all group-ring coefficients commute. The ray and \(S\) identifications recalled above give the announced map \(b_{\alpha,\beta}:A_n\to O_n\). It belongs to the original \(K\)-strict group by unramified class field theory and the CM descent in R331. The pairing order can be fixed to make the displayed sign positive. In particular one cannot cancel the reduction (2) across the denominator: a prime with \(x([w])\) a unit has \(p^n\mid m\).

## Exact equality of the characters

Every element \(a\) of \(A_n\) is represented by an actual ideal class before extending scalars. Indeed \(\mathbf Z_p[\Delta]\to O_n\), \(g\mapsto\psi_n(g)\), is onto by the full unramified Teichmüller action, and the class group is finite. Lift \(a\) to a ray \(S\)-class, and choose \(w\) as above. All tests on \(U_{S+\mathfrak q}\) extend to \(M\), so BKS and Fitting base change give
\[
       \big\langle b_{\alpha,\beta}(a)\big\rangle_{\alpha,\beta}
       =\operatorname{Fitt}_{O_n,0}(A_n/O_n a).                 \tag{3}
\]
In detail the \(e\)-part of \(X_{F,S+\mathfrak q}\) is \(R^2\); hence the index-two Fitting ideal of the transposed Selmer group used there is the zeroth Fitting ideal of its ray \(S+\mathfrak q\)-class module. Removing the primes over \(\mathfrak q\) quotients \(A_n\) by \(O_n a\). Right exactness of scalar extension suffices.

Split \(x\) and use a module presentation by the diagonal matrix \(\mathrm{diag}(0,p^{e_2},\ldots,p^{e_k})\). An exponent \(n\) gives another zero diagonal element. Adjoining any \(a\) as a relation appends a column. All maximal minors vanish except potentially \(x(a)\prod_{i\ge2}p^{e_i}\), since all the others retain the first zero column. Thus the right hand side of (3) is \(x(a)I_1\), with the empty product equal to one. Apply (3) first to every \(a\in\ker x\). Every individual \(b_{\alpha,\beta}\) vanishes on \(\ker x\) and is therefore an \(O_n\)-multiple of \(x\). Apply (3) next to one \(a_0\) with \(x(a_0)=1\). Its values generate exactly \(I_1\), proving (1). In the principal local ring \(O_n\), a nonzero ideal generated by a collection of elements contains a generator in that collection, which proves the assertion about a single pair of tests. This does not prescribe that pair independently of \(p,n\).

## Joint specialization with a fixed Galois extension

Let \(L/K\) be a fixed finite Galois extension, and exclude primes dividing \([L:K]\) as well as the fixed old exceptions. Use \(F'=F_{n,137}F_{n,219}\). Since the two CM characters differ by the quadratic twist by \(137\cdot219\), \([F':F_{n,d}]\le2\). Over each \(F_{n,d}\), the Kummer extension cut out by \(x_d\) has Galois group \(O_n\), unramified everywhere. The group stays \(O_n\) over \(F'\). Their compositum over \(F'\) has group \(O_n\oplus O_n\). Indeed, at a prime over 137 in \(K\), inertia acts by \(-1\) on \(E_{137}[p^n]\) and by \(+1\) on \(E_{219}[p^n]\). This follows from good reduction of both the untwisted \(j=1728\) curve and \(E_{219}\) there and from the ramified quadratic twist for \(E_{137}\). Thus a common Galois quotient of the two kernels would have both actions and would be killed by two. For completeness the conjugation actions on these kernels are the specified CM actions since the defining cocycles are global; they factor through \(\mathrm{Gal}(F'/K)\). The kernels are \(p\)-groups with \(p>3\), so their common quotient is trivial.

The relative extension \(LF'/F'\) has prime-to-\(p\) degree and is linearly disjoint from this joint Kummer extension over \(F'\). Consequently conditional on a prime \(\mathfrak q\) of \(K\) splitting in \(F'\) and having any fixed Frobenius conjugacy class in \(L/K\) compatible with \(F'\cap L\), the proportion hitting both unit coordinates is exactly
\[
                         (1-p^{-2})^2.
\]
Here and in (1) the choice of a place over \(\mathfrak q\) changes each coordinate by a unit, so all primitivity assertions are conjugacy invariant. For prescribed coordinate elements up to conjugacy one can instead use Chebotarev in the joint compositum and choose the place. In particular a compatible fixed old Frobenius condition leaves the full two-coordinate distribution intact. On this positive-density cell the two ideals read by degree-two Stark elements are exactly the two original \(I_{1,d}\). Changing the split prime cannot decrease either ideal's valuation: the factor it contributes to (3) is \(x_d(a)\), which is already a unit on the indicated cell. This determines precisely which arithmetic input is still needed for infinitely many unchanged study primes: some nonzero common-index scalar on at least one original curve at an actual finite depth. The rank-two expression, including its division before evaluating at the true ramified coefficient, remains part of that input.
