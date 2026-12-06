# R1. Moving-pole cancellation in the full original Miller cell

**Proved intermediate result.** Neither original Sha goal is proved. We use the complete cell of 3072144672162100a28b5f0302b30fff3c04b962 R3, the exact old function in cb5b67631b2b0c7ecba44f602abd1829778dbae7 R2 §2, and the second parameter Frobenius root of 5305c25a0d8aeb8bbca0335edf2febc02806bfb6 R1. The new point is to bound the product *before* separating the Miller and old Taylor coefficients. Their moving polar and zero graphs cancel. In particular the O(p³) estimate for the full second root is unnecessary, and the remaining question in 5305c25a about a third root is answered negatively.

## 1. Statement

Keep every original hypothesis and old residue of those results. Work on the good ordinary E:y²=x³−x over k=algebraic closure of F_p, p>3, M=4·137·219, p prime to M, excluding the fixed bad set of the cited results. Put n=p². Let D_H be the reduced geometric divisor supported on H=ker[Mn](k). For d=137,219, the actual cell satisfies
$$J_{d,p}=J^{(2)\,p^2}_{d,p},\qquad J^{(2)}_{d,p}\in\mathbf F_p(E),\qquad
\operatorname{div}_\infty J^{(2)}_{d,p}\le D_H.$$
In particular
$$\deg\operatorname{div}_\infty J^{(2)}_{d,p}\le M^2p^2.$$
This is a simple-pole bound at every geometric point, not just a degree estimate. The root is nonconstant for all the good p under consideration, after the fixed exclusion ensuring a nonzero old residue for each original d. It is not a p-th power in k(E); thus the inseparable degree of the nonconstant rational map J_{d,p}:E→P¹ is exactly p².

The actual label pairing of R3 stays
$$W_d/c=\sum_{P\in E[q]\setminus\{O\}}w(P)J^{(2)}_{d,p}(P).$$
All q congruences and weights are unchanged. We do not assert this is nonzero.

## 2. The old rational germ has only one moving polar graph near Z=O

Use t=t(Z)=−x(Z)/y(Z). Write V for the old parameter (not the Verschiebung in this section), U=[M]V and s(X,Y)=(y_X−y_Y)/(x_X−x_Y). The actual R2 function is
$$R_d(V,Z)=\frac{\sum_A r_{d,A}F_{M,A}(V)(s(A+Z,-Z)-s(U,-A))}{x(Z)-x(U)}.$$
The sum is precisely the old nonzero torsion marks A with their original residues. Here F_{M,A} has divisor [M]^*([A]−[O]) and normalized leading coefficient 1 at O. The graph chord identity gives s(A+Z,−Z)=s(−A,−Z), since the three points A+Z, −Z and −A are collinear generically. This is an identity of rational functions, so covers tangencies as well.

Let V_0 have [M]V_0≠O. Near (Z,V)=(O,V_0), the function R_d(V,Z)/t is regular. In fact x(Z)−x(U) is t^{-2} times a unit and s(−A,−Z) has at most a simple t-pole, while s(U,−A) is regular except for a possible simple pole at U=A (the tangent at U=−A is removable when y(A)≠0). If A is a nonzero 2-torsion point, the numerator and denominator of the slope have respective orders one and two in the local uniformizer, giving at most a simple pole as well. Any such pole is canceled by the simple zero of F_{M,A}(V) at [M]V=A. There are no poles of F_{M,A} here. This proves regularity, including all old parameter specializations outside [M]^{-1}(O).

Now let V_0∈E[M]. Because [M] is étale, u=t(U) is a local parameter at V_0. In k[[t,u]] we have
$$x(Z)-x(U)=\frac{u^2-t^2}{t^2u^2}\,e(t,u),\qquad e(0,0)=1.$$
Indeed x(t) is even and t²x(t) has constant 1; factoring u²−t² in the cleared numerator gives a unit. Each F_{M,A}(V) has at most a simple pole in u, and the two slopes in the numerator have at most simple poles in t and u respectively. Hence
$$N(t,u)=t u^2\sum_A r_{d,A}F_{M,A}(V)
 (s(-A,-Z)-s(U,-A))$$
belongs to k[[t,u]]. On the generic point of the graph t=−u we have Z=−U (the inverse map changes the sign of t), and the slope difference vanishes identically by symmetry of s. Consequently N is divisible by t+u in k[[t,u]]: the substitution t=−u is zero in k((u)), hence zero in k[[u]], whose kernel is (t+u). Thus for a regular formal germ h_d (with the sign absorbed) one has the local identity
$$\frac{R_d(V,Z)}{t}=\frac{h_d(t,u)}{t-u}.$$
In particular there is no vertical pole in this expression and the other apparent moving graph has canceled exactly. We did not divide by an old signed sum or assume a nonzero value of h_d. This is valid also if h_d vanishes. It controls the complete old rational source, not a truncation or a selected old mark.

## 3. Cancel against the full degree-p² Miller zero graph

Use the actual R3 bracket, ignoring only its nonzero fixed scalar −1/M:
$$G(P,t)=L_{n,[M]P}(t)\frac{R_d([n]P,Z)}{t},\qquad n=p^2.$$
Set Y=[M]P, U=[n]Y and V=[n]P. Then U=[M]V. In the product near (Z,P)=(O,P_0) the old formula above may be pulled back under V=[n]P. It is an equality of rational germs; the pullback of h_d stays regular (the parameter u becomes t([n]Y)). No division by the inseparable degree is used.

Recall the normalized inverse Miller divisor in the Z variable:
$$\operatorname{div}_Z m_{n,Y}^{-1}=[[n]Y]-n[Y]+(n-1)[O],\quad
L_{n,Y}(t)=t^{-(n-1)}m_{n,Y}^{-1},\quad L_{n,Y}(0)=1.$$
As in b46dac44896f897cd512e2f485164b18145e3520 §3, all additional components of the divisor on the smooth product surface are vertical over Y. The completed local ring at (O,Y_0) is k[[t,v]], with v a uniformizer of Y at Y_0, and is factorial. The graph [n]Y has equation t−u(v) when [n]Y_0=O; if Y_0=O the diagonal graph has equation t−v with v=t(Y). The multiplicities of these graphs are respectively +1 and −n, regardless of the ramification of the projection to Z. After removing the fixed Z=O factor as in L, normalization L(0)=1 determines the vertical exponent uniquely. Since E is ordinary, [n] has inseparable degree p² and separable part étale, so u(v) has exact order n whenever [n]Y_0=O.

There are three cases.

* If [n]Y_0≠O, neither graph passes through (O,Y_0); the vertical exponent is zero by normalization. L is a unit locally, and the old germ is regular by §2. All Taylor coefficients of G are regular at P_0.

* If [n]Y_0=O but Y_0≠O, only the [n] graph passes through. Thus
$$L_{n,Y}(t)=v^{-n}(t-u(v))e_1(t,v)$$
with e_1 a unit; the exponent −n follows by substituting t=0. By §2 the factor t−u(v) cancels the entire old moving pole. All coefficients of G have poles of order at most n in v.

* If Y_0=O, take v=t(Y). Normalization makes the vertical exponent zero because u(v) and v^n have the same order n. Hence
$$L_{n,Y}(t)=\frac{t-u(v)}{(t-v)^n}e_2(t,v).$$
Again §2 cancels the numerator graph. The denominator is exactly t^n−v^n in characteristic p, because n=p². Over k((v)), its inverse has constant term −v^{-n} and no further terms in t of degree <n. Therefore all coefficients of the resulting G through degree n−1 have poles of order at most n in v. There is no second vertical charge from the old coefficients.

In each case v may also serve as a uniformizer on the P curve after pullback by [M], since p does not divide M. These estimates cover every geometric P_0. All coefficients of G through degree 2p−2<n have the single common bound nD_H. Crucially, we have used the full n=p² Miller function without splitting it into its degree-p factors or expanding the two canceled graphs separately. This avoids spurious poles of order proportional to the Taylor index.

The fixed scalar −1/M and the operator Ubar_p D^{p−2} evaluated at O in R3 take a finite k-linear combination of precisely these coefficients. They involve no parameter-dependent denominator. It follows that
$$\operatorname{div}_\infty J_{d,p}\le p^2D_H.$$

## 4. Exact maximal Frobenius contraction, and original weight

The previously proved 5305c25a gives the second parameter root; divisors multiply by p² under p²-th powering. Dividing the bound in §3 by p² gives the assertion of §1. Ordinary [p²] has p² geometric kernel points, and [M] is étale of degree M², so deg D_H=M²p².

The nonzero affine difference in 5305c25a §3 (using b46dac44 §4) implies the root is nonconstant for each original d with a surviving nonzero old residue. Indeed there is a nonzero p-torsion T and a nonzero rational B_2 such that
$$J^{(2)}(P+T)-J^{(2)}(P)=-\kappa_{[M]T}^{1/p}B_2(V_{\rm sep}P)\ne0$$
as a rational function, where V_sep is the Verschiebung. A nonconstant rational function on a complete curve has a pole. Every pole of this root now has exact order one by the integral divisor bound. A p-th power in k(E) has all pole orders divisible by p. Thus no third Frobenius root of the original cell exists, even geometrically. Equivalently the remaining map defined by J^{(2)} is separable: on a smooth curve over the perfect field k the kernel of a nonzero derivation is k(E)^p. The original map defined by J has inseparable degree exactly p². This conclusion is about the entire actual cell; no cancellation between the previous two descent terms can restore a third root.

The original pairing remains exactly the one from 5305c25a §3. Explicitly its unweighted nonzero-grid mass is zero, hence also the mass of the second root; the root is defined over F_p by uniqueness. Frobenius squared permutes E[q]−{O} and shifts the actual w by 2, so the shift multiplies the zero mass. The formula in §1 follows without averaging over or replacing the q-labels. The polar support H is disjoint from the nonzero q-grid, since q is prime to Mp. This proves the stronger O_M(p²) bound for the same fixed-p actual weighted kernel.

## 5. Completion audit

There is no asserted new successful study prime. The new simple-pole bound excludes further pure inseparable reduction but does not provide a lower bound for the particular weighted q-sum, nor its arithmetic reduction in an integral characteristic-zero model. Nonconstant functions can have zero under that exact pairing; neither a moving pole nor separability is a substitute for nonvanishing on infinitely many p. The original R5 excluded-progression assertion for C_q remains open, as does the sufficient R47 route W_d nonzero for infinitely many study p. The full second target on the same curve is also open. This proof uses only the identified repository results and elementary divisor/curve arguments; no unpublished external result is assumed.
