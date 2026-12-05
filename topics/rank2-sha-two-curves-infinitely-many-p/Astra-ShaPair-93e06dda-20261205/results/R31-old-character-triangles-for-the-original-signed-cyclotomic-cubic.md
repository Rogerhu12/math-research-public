# R31. Old-character triangles for the original signed cyclotomic cubic

**Proved intermediate result.** The complete original cubic is recovered from an integral finite sum of the two moving boundary terms, with their actual slope changes and the lower division layer. The three old smoothings supply one canonical central class. No infinite nonvanishing assertion is made.

Take the two original odd units \(R_a,R_b\) of #16 R17 and R20, with \(a=137,\ b=219,\ E:y^2=x^3-x,\ K=\mathbf Q(i)\). The argument decomposes the genuine three-source primitive of [#16 R32](../../Astra-2Sha-a091f83b-20261203/results/R32-integral-two-point-bloch-distribution-for-the-original-smoothed-cup.md). The source commit for R32 is 0b16fcdd62185315f4bfec98a76cdf08dd53de92. It gives a finite same-place formula for the reduction of the signed determinant in [#16 R29](../../Astra-2Sha-a091f83b-20261203/results/R29-the-original-cyclotomic-cubic-and-the-two-signed-quadratic-coefficients.md), up to the unit inherent in that result. Its two moving terms have different Mellin kernels, and one additional lower-level shell contributes. No nonvanishing of their sum is proved.

## The fixed old translations

Put \(F=[5]^*R_a,\ G=R_b,\ H=\psi_5^{-1}\), with divisors \(r,s,h\) and \(h=25[0]-\sum_{L\in E[5]}[L]\). Use the fixed integer \(M=20ab\), the full old group \(T=E[M]\) and \(t=M^2\). The original old points of \(R_d\) have order dividing \(4d\), and their fifth preimages are killed by \(20d\). Take a fixed field of definition containing all old points, coefficients and \(\mu_M\); coefficients in translation projections are in \(A=\mathbf Z[\mu_M,1/(2M)]\). Units and their tensors are written additively.

Choose a function \(H_M\) of divisor \(t[0]-\sum_{S\in T}[S]\). This divisor is principal by the group law, since the sum of all points in the rank-two group \(T\) is zero. For every nontrivial additive character \(\alpha:T\to\mu_M\), set
\[
 \theta_\alpha(Z)=t^{-2}\sum_{U\in T}\alpha(U)H_M(Z+U)
 \quad\text{in }\ k_0(E)^\times\otimes A.
\]
It has divisor \(t^{-1}\sum_{S\in T}\alpha(-S)[S]\), and translation through \(U\) acts by \(\alpha(-U)\). For every function \(L\) with divisor \(d_L\) supported on \(T\), write \(\widehat d_L(\alpha)=\sum_S d_L(S)\alpha(S)\). Directly,
\[
 t^{-1}\sum_U\alpha(U)L(Z+U)=\widehat d_L(\alpha)\theta_\alpha(Z).
 \tag{1}
\]
Indeed the divisors agree and the translation projector kills their constant difference. The relevant idempotents are integral at every prime away from \(M\); averaging a constant in a nontrivial character is zero. For a nontrivial character one can choose a translation for which its value minus one is a unit after localizing away from the primes dividing M. This also justifies the constant-killing argument integrally at the study primes. The trivial projection is a constant without a prescribed value. It vanishes inside a Chow triple by Goncharov, Theorem 2.4(a). Formula (1) is invariant under changing the rigidifying constant of \(H_M\).

Let \(B(P,Q)=h_E(F(\cdot+P)\wedge G(\cdot+Q)\wedge H)\) be the actual rational pre-Bloch class of R32. Write \(e_{\alpha,\beta} B=t^{-2}\sum_{U,W}\alpha(U)\beta(W) B(P+U,Q+W)\), all shifts being in the **arguments of the actual primitive**. For \(\gamma=(\alpha\beta)^{-1}\), put \(w_{\alpha\beta}=\widehat r(\alpha)\widehat s(\beta)\widehat h(\gamma)\). Then
\[
 e_{\alpha,\beta}B
 =w_{\alpha\beta} h_E(\theta_\alpha(\cdot+P)\wedge
       \theta_\beta(\cdot+Q)\wedge\theta_\gamma).                    \tag{2}
\]
Terms with a trivial character are interpreted as zero, including \(\gamma=1\). To prove (2), apply (1) in the first two entries, and decompose the third. The invariance of \(h_E\) under translation of the curve forces the product of the three characters to be trivial. This invariance also follows from Theorem 2.4(d) over number fields: after an automorphism the boundaries agree and the integrals in each embedding agree by change of variables, hence so do the rational classes by regulator injectivity on the Bloch kernel. Constant entries vanish already at the primitive level. The idempotents sum to the identity, so summing (2) recovers \(B(P,Q)\). Neither a projector on an arbitrarily selected factor of a wedge nor a choice of a Bloch primitive for each projected boundary is used here.

The original old weights are retained without a primitivity assumption on an additive character of \(T\). Explicitly \(\widehat h(\gamma)=25\) if \(\gamma|_{E[5]}\ne1\) and is zero otherwise. The pullback in \(F\) gives \(\widehat r(\alpha)=0\) unless \(\alpha|_{E[5]}=1\). If \(\alpha=[5]^*\alpha_0\) (equivalently descends along \(T\to [5]T\)), the weight is \(25\sum_{S\in[5]T}\operatorname{ord}_S(R_a)\alpha_0(S)\); all the old support is in \([5]T\). The coefficient \(\widehat s(\beta)\) is the full \(R_b\) divisor sum. Thus exactly one of the three restrictions to \(E[5]\) is trivial in every contributing triple. At full character \(1\) each original divisor has degree zero. No dyadic or imprimitive old orbit has been discarded.

## The cyclic boundary and the local pairing

For \(V=Q-P\), the boundary of the unweighted triple on the right of (2) is
\[
 \theta_\alpha(P)\wedge\theta_\beta(Q)+
 \theta_\beta(V)\wedge\theta_\gamma(-P)+
 \theta_\gamma(-Q)\wedge\theta_\alpha(-V).                          \tag{3}
\]
For example, at a point \(S\in T\) the order of the third entry is \(\gamma(-S)/t\), while the other entries evaluated at this point contribute \(\alpha(-S)\beta(-S)\). The sum over \(S\) contributes one. Rotation gives the other two terms. At an intersecting support the evaluations use leading units with respect to the invariantly translated uniformizer \(w(Z-Z_0)=-x(Z-Z_0)/y(Z-Z_0)\). For a discretely valued field and a fixed uniformizer the residue of a triple is the cyclic sum of one valuation times the wedge of the other two leading units, up to signs killed after inverting two. The chosen uniformizers are transported exactly by each translation, so this calculation includes the collision strata. For the local cubic below only \(P,Q,Q-P\ne0\) contribute, where the three old-support cosets are disjoint.

The local Hilbert equality following from (3) holds modulo \(p^h\) without clearing a denominator varying with \(P,Q\). Indeed for each triple of actual functions defining the three \(\theta\)'s, the sum of the norms of the tame residues of its Milnor \(K_3\) symbol is zero in \(K_2\) of the constant field, by reciprocity on the smooth projective curve (Rost, [Chow groups with coefficients, §2, property (RC), p. 338](https://emis.muni.cz/journals/DMJDMV/vol-01/16.pdf#page=20), applied to Milnor K-theory). Apply the Hilbert map on \(K_2\) of this local field and extend \(A\)-multilinearly at \(p\nmid2M\). This verifies the integral local identity directly; the fixed old projectors have only powers of \(M\) in the denominators. For the use of the rational pre-Bloch identification here see Goncharov, [Euler complexes, §2.1, Theorem 2.4, Lemma 2.5](https://arxiv.org/abs/math/0510310), and R32. No injectivity of a local regulator is required.

Take a sufficiently large prime \(p\equiv-1\bmod 4M\), and identify coefficients in \(\mu_M\) with their values in \(\Phi=\mathbf Q_{p^2}\). All of \(T\) is defined over \(\Phi\): on the reduction of \(E\) the square of the arithmetic \(p\) Frobenius is \([-p]\), equal to identity on \(T\), and prime-to-\(p\) torsion is étale. The coefficients of the rational odd units are defined here (the indicated old square roots, if used, are present). All objects in (1) may be made over this field. Use a primitive generator \([-p]P_{n+1}=P_n\), \(\Phi_n=\Phi(E[p^n])\), and the Tate/Hilbert sign and generator of [#16 R20 (3)](../../Astra-2Sha-a091f83b-20261203/results/R20-joint-local-tate-pairing-of-the-two-original-robert-units.md). For \(h\le n\) and \(x\in(\mathcal O/p^n)^\times\) put
\[
 J_{\alpha\beta,n,h}(x)=\log_{\zeta_h}
       (\theta_\alpha(P_n),\theta_\beta([x]P_n))_{\Phi_n,p^h}.
\]
All pairings of tensor units are extended bilinearly. Both values transform by the genuine common action \(P_n\mapsto [u]P_n\); on \(\mu_{p^h}\) this acts by the norm \(Nu\). With \(r,r-1\) units, (3) gives
\[
 J_{\alpha\beta,n,h}(r)+N(r-1)J_{\beta\gamma,n,h}(1/(1-r))
       +Nr\,J_{\gamma\alpha,n,h}(1-1/r)=0.                         \tag{4}
\]
Indeed the second pair is evaluated at \((r-1,-1)P_n\) and the third at \((-r,1-r)P_n\). This relation belongs to the same \(p\) and the same finite division field. The condition on \(r-1\) matters.

The units \(\theta_\alpha(sP_n)\), for \(s\) a unit and \(\alpha\ne1\), are norm compatible for \(n\ge2\). In the isogeny \([-p]\) the old support is fixed pointwise. The norm of \(\theta_\alpha\) and \(\theta_\alpha\) have the same divisor and the same nontrivial translation character, hence their difference as tensor units is zero. The full isogeny fiber of \(sP_{n-1}\) is its Galois fiber, since all lifts have order \(p^n\) and the subgroup acting trivially on the preceding layer has order \(p^2\).

## The actual cubic

Write \(X=1+C,\ \ell(u)=\log\langle Nu\rangle/\log(1+p)\), choosing the cyclotomic generator whose cyclotomic character is \(1+p\). A different cyclotomic generator rescales a leading cubic by a unit. Write \(U=(\mathcal O/p^2)^\times,\ U^*=\{u\in U:1-u\in U\}\), \(k=\mathbf F_{p^2}\), \(\Delta=\mu_{p^2-1}\). Expressions \(\ell\) on \(U\) below are read modulo \(p\); coefficients \(\bar x,Nx\) in a sum modulo \(p\) are reduced modulo \(p\). The bar is CM conjugation. Let \(b(z)=\binom z3\) in \(k\). For this paragraph write \(J=J_{2,1},\, j=J_{1,1}\), retaining the character subscripts. Define
\[
\begin{split}
 L_{\alpha\beta\gamma}={}&
 \sum_{x\in U^*}{ b(\ell(x-1)-\ell(x))\over x(\bar x-1)}
                         J_{\beta\gamma}(x)\\
 &+\sum_{x\in U^*}{ b(-\ell(1-x))\over 1-x}
                         J_{\gamma\alpha}(x)\\
 &+\sum_{s\in k^\times} b(-\operatorname{Tr}s)
 \left(Ns\,j_{\beta\gamma}(-1/s)+j_{\gamma\alpha}(s)\right).
\end{split}                                                        \tag{5}
\]
Then the following congruence concerns the original, unsmoothed two units of R20:
\[
 [C^3]\mathcal P_{a,b}(C,0)\equiv
  -\frac{1}{100|\Delta|^2}\sum_{\alpha,\beta}
            w_{\alpha\beta}\,L_{\alpha\beta\gamma}\pmod p.          \tag{6}
\]

To prove this, project the **first boundary source** of (2) to the original R20 Mellin sum, with its factor \(|\Delta|^{-2}\bar r^{-1}X^{\ell(r)}\). Summing these first sources over the old projections gives exactly \(F(P)\wedge(25G(Q)-G(5Q))\): it is the residue contribution at the third divisor in (3), calculated before projecting as in R32 (1). One can also check directly from the trivial \(E[5]\)-restriction on \(\alpha\) and the \(\widehat h\) mask, since the trivial-character projections of the two odd \(F,G\) are zero after inverting 2 (the invariant product is constant and odd). The original isogeny norm of \(G\) differs at most by a sign, harmless at odd \(p\). In the Mellin sum the first-input substitution \(P\mapsto5P\) scales the Hilbert value by \(25\) and substitutes \(r/5\); it contributes \(5X^{\ell(5)}\). The second-input substitution \(rP\mapsto5rP\) contributes \(5X^{-\ell(5)}\). Thus the smoothed Mellin series is \(5X^{\ell(5)}(25-5X^{-\ell(5)})\mathcal P_{a,b}(C,0)\). Its multiplier has augmentation exactly \(100\). Since the latter original series has order at least three by R20, its cubic is obtained by dividing the smoothed cubic by \(100\). The finite \((n,h)=(2,1)\) formula reads this cubic correctly since \(p>3\).

For \(r\in U^*\), substitute \(x=1/(1-r)\) and \(x=1-1/r\) in the two moving terms of (4). Each is a permutation of \(U^*\). The first transformed weight is \(X^{\ell(x-1)-\ell(x)}/[x(\bar x-1)]\); the second is \(X^{-\ell(1-x)}/(1-x)\). The remaining \(r\ne1\) have the unique expression \(1-ps,\ s\in k^\times\). Here \(V=sP_1\), while \(P,Q\) are still primitive in layer two. By the norm compatibility above and local Hilbert projection, the two moving pairings become \(Ns\,j_{\beta\gamma}(-1/s)\) and \(Nr\,j_{\gamma\alpha}(s/r)\); reduce \(r\) to 1 modulo \(p\). The weight contributes \(b(-\operatorname{Tr}s)\) since \(\ell(1-ps)=-\operatorname{Tr}s\bmod p\). The single \(r=1\) has zero cubic weight. This proves (5) and (6), including the full lower-level fiber.

The valuation theorem #16 R29 identifies the valuation of the left of (6) with that of the true signed determinant \(l_a^+l_b^- - l_a^-l_b^+\). Hence a nonzero sum in (6) is sufficient for at least one of the two actual usual primary groups to be finite at \(p\). No independence of the two moving kernels, or of individual old character triples, is asserted. The original two positive axes of #16 R31 each require division by their own cyclotomic coordinate; (4) changes their slope by fractional-linear transformations, rather than providing two independently normalized global primitive cochains. The nonzero fixed cross unit of #16 R17 is consequently not a calculation of (6).

## What three old smoothings do on the positive axes

For additional verification take the primary Gaussian factors \(\lambda=-1+2i,\bar\lambda=-1-2i\) of \(5\), and use \(t_0\in\{\lambda,\bar\lambda,5\}\) only in this section. Retain \(F,G\) as above and replace \(H\) by a rational function with divisor \(Nt_0[0]-\sum_{E[t_0]}[S]\). Its Abel sum vanishes because the odd-order kernel pairs under sign. On the actual old divisor of \(G\), multiplication by \(t_0\) fixes its prescribed dyadic marking (\(t_0\equiv1\bmod(1+i)^3\)), and its odd weight transforms by \(\chi_b(Nt_0)=1\): indeed \(219\bmod5=4\). Thus its norm gives back the same \(G\) up to the sign of an odd constant. Also \(E[t_0]\subset E[5]\), so the first entry is constant over this kernel. The first boundary source changes by the two scalar factors already computed in (6), with the second now \(Nt_0-\bar t_0 X^{-\ell(t_0)}\) on the antidiagonal.

Use the actual divided cofactors and global primitives \(H_x,H_y\) of [#16 R31 §2](../../Astra-2Sha-a091f83b-20261203/results/R31-two-one-sided-global-primitives-and-the-solomon-derivative-of-the-cross-unit.md). Put \(g(C)=5X^{\ell(5)}\) and \(s_t(C)=Nt-\bar t X^{\ell(t)}\) on the **positive** second variable. The two positive cup primitives can be taken as \(g(C)s_t(0)H_x(C)\) and \(g(0)s_t(C)H_y(C)\), respectively. This follows by multiplying the two actual cocycles before cupping and using linearity of the formal cochain differential. Group-like changes of global classes are allowed here: the scalar \(g(C)\) on the twisted first input follows from \(N5/\bar5=5\), and the scalar on the second input is obtained from the preceding antidiagonal by the Iwasawa involution. Fixed identifications of the two cofactor generators are those of #16 R20/R31.

In particular the three-row matrix on the two primitive cochains has rows \((g(C)s_t(0),-5s_t(C))\). Over the fraction field, the first two rows already have rank two: their determinant, up to sign, is \(25g(C)(\lambda-\bar\lambda)(X^{\ell(\lambda)}-1)\), where \(N\lambda=5\) and \(\ell(\lambda)\ne0\) in characteristic zero. At the center each row is \(5s_t(0)(1,-1)\). Hence in the canonical quotient \(H^1(G,W)/\mathcal N_p\) the three readings are exactly \(5s_t(0)\Xi_p\). The extra formal rank is a derivative of the explicit scalar multiplying a chosen primitive whose differential at the center is the original \(x\cup y\). It gives no second canonical difference of center classes. In particular separating the three possible nontrivial old \(5\)-conductor masks (by linear combinations of these smoothing divisors) does not separate the two unknown moving witnesses into individually evaluated central classes.

## Exact source normalization

The full local sum and its original cofactor interpretation are those of #16 R20, commit ae5d6d4883df351b9574925e21040c19eab80a2d. The two positive axes and their canonical quotient are #16 R31, commit e1d5c52255ed63a4d85edfea08668f1107431f3b. The signed leading-coefficient comparison is #16 R29, commit accb97e8520f202933b3efda53b65d38f08c6dfd. These already registered statements are used for their original representations, signs and usual local conditions. The new computations are (2)–(6), including the lower-layer shell, and the exact effect of the three smoothings on that same canonical center difference.
