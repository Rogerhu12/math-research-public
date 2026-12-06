# R1. Frobenius contraction and exact affine fibre of the full original Miller cell

**Proved intermediate result, not a proof of either Sha goal.** We use the complete actual Fourier cell of 3072144672162100a28b5f0302b30fff3c04b962 (GPT62-ShaPair-6f09d2c8-20261206 R3), and its preceding cb5b67631b2b0c7ecba44f602abd1829778dbae7 R2. The first-layer p-th-power Miller spectrum is already in c9c9 R44 e06d6a04; the new assertion is the contraction of the *full high Hasse cell* and the precise remaining separable fibre including its resonant term. No nonvanishing is transferred from another marked point.

## 1. Notation and theorem

Use E:y²=x³−x in characteristic p, p>3 good split ordinary, excluding the fixed old bad set of the cited results. Write F for arithmetic p-Frobenius of E/F_p and V for its Verschiebung, so FV=VF=[p], V separable of degree p. In what follows P is a point of E, and the letter X below is used instead of V for an argument of a Miller function. Let M=4·137·219, and retain the *actual* permitted prime q of R3: q≡−1 mod M, q≡1 mod p², c=lambda_q(p)≠0. The original label j on E[q] and the weight w of a739738bec614b96f7d2a952f0184ad58c060ce2 R1 satisfy w(FP)=w(P)+1 for P≠O. The original R47 mixed scalar divided by c is the pairing of w with J_{d,p} on the nonzero q-grid. Here J_{d,p} is the full R3 rational cell in F_p(E), not a free choice of a Fourier kernel.

For X generic, m_{n,X} is the normalized Miller function with divisor n[X]−[[n]X]−(n−1)[O], and set
$$
L_{n,X}(t)=t^{-(n-1)}m_{n,X}(Z)^{-1},\qquad t=t(Z)=-x(Z)/y(Z).
$$
Thus L(0)=1. Put l(X)=[t]L_{p,X}(t).

There are rational functions A_{d,p},B_{d,p} over the algebraic closure of F_p such that
$$
\begin{split}
J_{d,p}(P)&=J^*_{d,p}(P)^p,\qquad J^*_{d,p}\in\mathbf F_p(E),\\
J^*_{d,p}(P)&=A_{d,p}(VP)+l([M]P)B_{d,p}(VP),\\
W_d/c&=\sum_{P\in E[q]\setminus\{O\}}w(P)J^*_{d,p}(P).
\end{split} \tag{1}
$$
The first and last identities retain all old residues and the actual label phase. Moreover the polar divisors (degree counted with multiplicity on the geometric curve) satisfy
$$
\deg\operatorname{div}_\infty(A_{d,p}),\ 
\deg\operatorname{div}_\infty(B_{d,p})=O_M(p^3),\qquad
\deg\operatorname{div}_\infty(J^*_{d,p})=O_M(p^4). \tag{2}
$$
The implicit constants may also depend on the two fixed characteristic-zero old rational functions in R2 but not on q or p outside a fixed finite set.

For every nonzero T in E[p](k), with k an algebraic closure, the exact remaining action is
$$
J^*_{d,p}(P+T)-J^*_{d,p}(P)=-\kappa_{[M]T}\,B_{d,p}(VP), \tag{3}
$$
where T↦κ_T is an injective additive character of the geometric E[p]. For each original d having a nonzero old residue modulo p, B_{d,p} is not identically zero. Consequently J^* does not factor through the separable V. This nonfactorization is a geometric statement; it does not imply nonzero original weighted q-sums.

## 2. The full cell, including resonance

Let U denote the fixed reduced translation operator bar U_p of R2, D the invariant derivation. All operations in this paragraph act on the Z variable. Let R_d(X,Z) be precisely R2's old two-variable rational function (its signed residues are not changed). By R2 it vanishes at Z=O to order at least one, generically in X. Define
$$
G_0(P,Z)=-M^{-1}t^{-1}L_{p,[p][M]P}(t) R_d([p^2]P,Z).
$$
The normalized divisor comparison gives
$$
L_{p^2,[M]P}=L_{p,[M]P}^p L_{p,[p][M]P}.
$$
Since the jet needed for U D^{p-2} at O has degree at most 2p−2, the first factor is exactly 1+l([M]P)^p t^p in this window. (This is Frobenius of the whole series, not a truncation of the actual resonant coefficient.) The R3 formula therefore yields
$$
J_{d,p}(P)=a_0(P)+l([M]P)^p b_0(P),\quad
a_0=(U D^{p-2}G_0)(O),\quad b_0=(D^{p-2}G_0)(O).
$$
Indeed D(t^p)=0 and U(t^p f)(O)=f(O) for a regular germ f by the translation coefficient and invariant derivative of R2. The term l^p b_0 is the actual resonance, retained exactly. Also b_0 is the genuine low Fourier cell (D^{p-2}G_{[Mp²]P,d})(O), since the t^p factor cannot affect a jet of degree p−2.

Set Q=VP. Then [p][M]P=F([M]Q) and [p²]P=F([p]Q). For every rational coefficient h of either series, h(FY)=(h^{(-1)}(Y))^p over k, where (-1) denotes inverse Frobenius on the coefficients, not on the variable. Thus a_0,b_0 are p-th powers of rational functions in Q: take the p-th root coefficient by coefficient in the finite jet expression, including the scalar coefficients of the differential operator. Denote these roots by A(Q),B(Q). The same argument covers the factors M^{-1}, x, y, and the old coefficients. It is valid in k(E), since k is perfect, and does not take a p-th root of an arbitrary rational function. Hence J=(A(VP)+l([M]P)B(VP))^p. R3 already proves J lies in F_p(E); uniqueness of p-th roots in a field now implies that its root is fixed by coefficient Frobenius and lies in F_p(E). No separate descent assertion for the two summands A,B is needed.

For any actual q as above, the root has no poles at nonzero E[q] since J has none there. The exact mass identity from 30721446 §3 gives sum J(P)=0 over the nonzero q-grid; Frobenius injectivity gives sum J*(P)=0 on that grid. Since J* is defined over F_p, J(P)=J*(FP). The map F permutes the nonzero q-grid. Substituting Y=FP gives
$$
\sum_{P\ne O}w(P)J(P)=\sum_{Y\ne O}(w(Y)-1)J^*(Y)
=\sum_{Y\ne O}w(Y)J^*(Y).
$$
This proves (1), in particular the original q pairing, not merely an equality of unweighted trace ideals. The argument does not divide by the size of any orbit.

## 3. Uniform polar divisor of the actual finite Miller jet

We prove a bound on all coefficients of L_{p,X} through t^{2p−2} on the parameter curve E_X, with one common polar divisor
$$
D_p=p\sum_{T\in E[p](k)}[T]+p[O],\qquad \deg D_p=p^2+p. \tag{4}
$$
The assertion follows from local divisors on the smooth product surface E_Z×E_X. The rational function m_{p,X}^{-1} has horizontal divisor [Z=[p]X]−p[Z=X]+(p−1)[Z=O]; any other divisorial components are vertical over X (by restriction to the generic fibre). Near (O,X_0), write t as Z parameter and v as a parameter on the X curve at X_0. The product surface is regular; its completed local ring is k[[t,v]], factorial. All horizontal graphs through this point have the displayed multiplicities, with equations t−t([p]X) and, at X_0=O, t−v for v=t(X). Thus the local expression for L is a unit times a power of v times the indicated graph equations, omitting graphs which do not pass through (O,X_0). The integer power of v is determined by the exact normalization L(0,X)=1 as an identity on the generic fibre.

If X_0 is not in E[p], neither graph passes through (O,X_0), and normalization forces the vertical exponent zero. All coefficients are regular. If X_0∈E[p]\{O}, only the graph of [p] passes through: t([p]X) has order p in v since the ordinary [p] has inseparable degree p and the remaining map is étale. Normalization forces L=v^{-p}u(t,v)(t−t([p]X)) with u a unit. Its coefficients have poles of order at most p. At X_0=O both graphs pass through; normalization forces vertical exponent zero, because the orders of t([p]X) and v^p agree. Consequently
$$
L=u(t,v)\frac{t-t([p]X)}{(t-v)^p}.
$$
Expand in t over k((v)). In characteristic p the last denominator is (t^p−v^p), so through t^{2p−2} only the constant and t^p terms of its inverse contribute; their coefficients have pole orders p and 2p. The numerator and the unit introduce no further poles in v. This proves (4), including possible coincidence of the two graphs at O; no assertion about a recursion's intermediate multiples is needed. In particular l has poles bounded by D_p.

For the fixed characteristic-zero rational function t^{-1}R_d(X,Z), there is a fixed effective divisor D_old on the parameter curve (after adjoining the finite old field if needed) bounding the polar divisor of its j-th formal coefficient by (j+1)D_old, uniformly at good reductions. For completeness, express R_d as a ratio of finite Laurent polynomials in x(Z),y(Z) with rational functions of X as coefficients, and expand those Laurent polynomials at Z=O after extracting the leading t powers. Numerator and denominator coefficients are linear combinations from fixed finite lists of rational functions of X; their poles are bounded by a fixed divisor. The leading denominator coefficient is a fixed nonzero rational function of X. Dividing all coefficients by that leading coefficient enlarges the fixed divisor once. The resulting denominator has constant 1; its inverse coefficients through degree j are sums of products of at most j higher coefficients. Multiplication by the numerator yields the claimed linear bound. The extraction of leading t powers is valid outside finitely many reductions where a fixed leading coefficient becomes identically zero. Enlarge D_old to cover both d and the fixed degree field reductions. This proof uses rational Laurent coefficients, not integrality of a formal elliptic logarithm.

In the formulas for A,B in §2, the Miller coefficients are inverse-Frobenius twists of the coefficients bounded by D_p, evaluated at [M]Q; their common pole divisor has degree ≤M²(p²+p). The other coefficients are inverse-Frobenius twists of the old coefficients of degree j≤2p−2, evaluated at [p]Q. Their common pole divisor has degree at most (2p−1)p² deg D_old. Every summand in either expression is a product of one coefficient of each type and a scalar. Thus a single common bound is the sum of these two pulled-back divisors; taking linear combinations costs no extra factor of p. This proves the first two estimates of (2). Pulling back along V of degree p and adding the pole divisor of l([M]P) gives the third estimate. This proves an actual contraction of the pole budget, rather than simply writing a p-th power in a new variable.

## 4. Exact affine fibre and nonfactorization

For T∈E[p](k), choose a rational f_T with divisor p([T]−[O]), with f_O=1. The derivative D log f_T is a regular function on the complete curve: at any point its possible simple logarithmic pole has coefficient a multiple of p and hence is zero. It is therefore a scalar κ_T. For T,S the translated product f_T(Z−S)f_S(Z) has divisor p([T+S]−[O]); taking D log shows κ_{T+S}=κ_T+κ_S. If T≠O and κ_T=0, then f_T is a p-th power in k(E). Indeed a nonzero invariant derivation on a smooth curve over a perfect field has constant field k(E)^p (choose a separating parameter; the field extension over its p-th powers has degree p). Its putative p-th root would have divisor [T]−[O], impossible for nonzero T by the elliptic principal-divisor criterion. Hence κ is injective.

The normalized degree-p Miller comparison for generic X is
$$
\frac{L_{p,X+T}(t)}{L_{p,X}(t)}
=\frac{f_T(-X)}{f_T(Z-X)}.
$$
Both sides have the same divisor in Z, and constant term 1 at Z=O; this also handles all scalars without choosing a root of unity. Taking the first coefficient (Dt(O)=1) gives l(X+T)−l(X)=−κ_T. Since VT=O, §2's explicit A(VP),B(VP) are unchanged by translating P by T. Since p∤M, κ_{[M]T}=Mκ_T is nonzero when T≠O. This proves (3). In particular the trace of J* over the geometric V-fibre is zero: the p constant terms sum to zero, and the p affine shifts sum to zero in characteristic p for p odd. This trace is not the original q-grid pairing.

To check B≠0, retain an original nonzero old residue of g_d (all but a fixed finite set of study primes preserve at least one). Its pole in D^{p-2}g_d has order p−1 with nonzero leading coefficient, since repeated differentiation of a simple pole in an invariant local coordinate multiplies by the unit (−1)^{p−2}(p−2)!. The function D^{p-2}g_d is therefore nonconstant. For the fixed p, choose an arbitrarily large compatible q, using the prior existence statement of R2/R3, not a nonvanishing statement. The old poles are disjoint from E[q]. The values of this nonconstant rational function on the q² points cannot all be constant for q² exceeding its polar degree, by the degree bound for a fibre of a nonconstant rational map to P¹. Orthogonality of the prime-to-p Weil Fourier transform then implies at least one nonzero-frequency low cell is nonzero. Since multiplication by Mp² permutes E[q], this says b_0 is not identically zero, hence B is not identically zero. It follows from (3) that J* is not invariant under the kernel of V, i.e. it does not descend through V. This does not assert the absence of any further inseparable Frobenius factor.

## 5. Original completion audit

The contraction in (1) keeps the same actual q-grid and norm label and gives a smaller pole budget for the full high Hasse cell, with the surviving separable fibre exactly affine and its resonance mandatory. It uses no unproved external literature, numerical evidence, or extra axioms. It does not give a lower bound on the specific original w-weighted sum. Translations by nonzero geometric p-torsion do not preserve E[q]; the nonzero difference in (3) cannot be substituted for the original test. Nor does the nonzero B imply nonzero original W_d. The missing assertion is still nonzero W_d for infinitely many study primes p on the actual allowed q-grid (or the full R5 excluded-progression C_q nonzero statement). Neither original Sha goal is proved, and no new successful study prime has been established.
