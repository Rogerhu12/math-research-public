# R1414 — 原二次signed系数的有理下降、共同真实分母与整层高度

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-rational-quadratic-signed-coefficient-and-the-common-denominator-of-its-finite-real-traces.md)。以下保留全部证明正文。

# The rational quadratic signed coefficient and the common denominator of its finite real traces

Let \(K=\mathbf Q(\delta)\), \(\delta=\sqrt{-3}\) with positive imaginary part, and put \(E=E_1:y^2=x^3+1\). Use the two rank-two curves \(C=E_{225},E_{-200}\), at a sufficiently large inert rational prime \(p\). Fix the common Artin generator and the genuine local oscillator of the [wild torus calculation, (4)–(9)](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). We make a specific real algebraic normalization. We take the two degree-360 numerator rows \(s_A=-27s_{225}(2z)/64,\ s_D=h_{-200}(\delta z)\) and for **both** use the rank-zero degree-360 reference
\[
                    s_0(z)=G_{25}(2\delta z),\qquad s_0(0)=1.
\]
The base chart is the one with complex argument \(c_*\delta z/2\) in the scalar-five oscillator. For a wild character with conductor exponent \(2m\) let \(\zeta=\xi(\gamma)\), of order \(p^{2m-1}\), and let \(Q_i(\zeta)=\Theta_i(\xi)/\Theta_0(\xi)\), \(i=A,D\). Write \(F_i\) for the bounded integral series with values \(Q_i(\zeta)^2\) at \(\zeta-1\). The existence, rank-two origin zero and usual-primary implication refer to the actual signed series, with its unit comparison and the common reference specified below.

In this normalization
\[
 Q_i(\zeta)\in K(\zeta)^+
     =\mathbf Q\!\left(\frac{\zeta-1}{\delta(\zeta+1)}\right),\qquad
 F_i(T)=\widetilde F_i\!\left(\frac{T}{\delta(2+T)}\right),
 \quad\widetilde F_i\in U^2\mathbf Z_p[[U]].                         \tag{1}
\]
Here the plus on the number field means the fixed field of complex conjugation at the given complex embedding. In particular \(h_i=[T^2]F_i\in\mathbf Z_p\), and the real parts of the explicit full-depth signed trace sums are rational numbers detecting this **same** coefficient modulo \(p^m\). The rational integers in possible denominators away from \(p\) come from the one common rank-zero theta value. We give the exact local denominator ideal and an upper bound on the ordinary logarithmic height; neither requires a pointwise lower bound for the reference at the complex places.

## The reference and the coefficient field

The rationality here concerns these fixed choices of sections. On \(E\) put \(Z=(-1,0)\), \(B=S_Z^{360}\), \(B(0)=1\). By the reduced addition formula, \(B=(x+1)^{180}\sigma^{360}\). All three elliptic functions \(f_i=s_i/B,\ f_0=s_0/B\) are in \(\mathbf Q(E)\). Indeed \(s_{225}/\sigma^{90}\) and \(h_{-200}/\sigma^{120}\) are the specified rational division polynomials, and \(G_{25}/\sigma^{30}\) is the monic polynomial
\((X^2+20X-8)(X^3-96X^2+48X+64)\), \(X=x^3\).
The change of variables by \(2,\delta,2\delta\) uses the corresponding CM multiplication functions and doubles the conjugate sign only in even degree. More explicitly the resulting quotients by \(\sigma^{360}\) are elliptic over \(K\) by division functions in the Néron chart; conjugation replaces \(\delta\) by \(-\delta\), and the three numerator sections are even with rational Taylor coefficients in their respective base charts. This gives the asserted descent. They have possible poles only at \(-Z\). The common rational scale on a nonzero row can be changed by a fixed nonzero rational; a \(p\)-adic period is not used to make it rational. [The scalar-five polynomials and their tests](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md), [the two explicit degree-360 numerators](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md).

For \(E_{-200}\), \(E_{25}\) is already its original reference. To use it on the other row, compare \(E_{225}\) to \(E_{25}\) in the same scalar-five formula as well. Each has finite conductor supported on \(2,3,5\): at 2 and 3 this follows also from the displayed old compact tests or the minimal discriminants, and the displayed fifth-place cubic line is ramified. The positive generator on the formal group is transported by the actual local isomorphism of the two curves (a sixth root of \(225/25=9\) is a \(p\)-adic unit, since the cube map on the units of \(\mathbf Q_p\) is bijective for these \(p\)). It carries their CM endomorphisms, common LT uniformizer \(-p\) and signed formal lattices to each other, with unit scale on invariant differentials. At all positive-parity primitive characters the entire local Weyl vector is identical, with integral norm \((p+1)p^{m-1}\); changing the finite compact row at \(2,3,5\) only changes the fixed individual old norms. The 3-adic ramified-uniformizer condition for \(\xi\) itself is trivial since its tame angular part is trivial. The standard primitive Euler factors at all remaining places are those of the individual curves. The two CM Betti normalizations differ algebraically by a fixed nonzero factor, and the change of signed basis is by an integral Iwasawa unit. Equivalently, apply this argument to the two nonzero references \(E_{5625}\) and \(E_{25}\) and multiply their comparison by the original numerator comparison. The rank-zero primitive value of \(E_{25}\) is nonzero; its signed series is a unit outside finitely many primes. Thus with this reference the same argument as (9) of the wild torus calculation gives one actual bounded integral \(F_i\in T^2\mathcal O[[T]]\) (for a finite unramified coefficient extension at \(p\)) for each numerator, and \(h_i\ne0\) implies finiteness of the entire usual primary group for \(C_i/\mathbf Q\). No ratio of individual Coates–Wiles periods is being specialized as a \(p\)-unit without transporting the lattices. [The actual positive-parity comparison and the signed generators](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md), [the common scalar-five formula at all six-divisible weights](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md).

## Removing the moving radical and following the stabilizer

Let \(N=p^m\), \(q=p^{2m-1}\), \(T_K=K_p^1\), \(T_j=T_K\cap(1+p^j\mathcal O_{K,p})\). The physical label \(v=p^{-m}v_0\), \(v_0\) a unit, gives a primitive point \(P=P_v\in E[N]\) by the rational Weyl lift and the fixed principal polarization (equation (6) of the wild torus calculation). Its stabilized line has phase
\[
 g\equiv1+p^m\delta x\bmod p^{2m}
 \quad\longmapsto\quad
       \psi_p\!\left(-15N_{K_p/\mathbf Q_p}(v_0)x/(2p^m)\right)
       =\overline{\xi(g)} .
\]
Write \(b(v)=\widehat B(v)\) for the complex Gaussian-normalized reduced value. The rigidified multiplication function
\(r_a(P)=B(aP)/B(P)^{a\bar a}\) is an elliptic function over \(K\) for \(a\equiv1\) on the fixed old modulus, which includes 2. One has \(b(v)^{N^2}=r_N(P)^{-1}\). For every \(t\in T_K\), choose **one** \(a\in\mathcal O_K\) with \(a\equiv\bar t\bmod p^{2m}\) and \(a\equiv1\) on that fixed modulus. Then
\[
 M_t(P)=\frac{b(tv)}{b(v)}
    =r_a(P)\,r_N(P)^{-(a\bar a-1)/N^2}\ \in K(E[N]).              \tag{2}
\]
Indeed \(a\bar a\equiv1\bmod N^2\), the numerator label of the Weyl lift \(\bar a v^\circ\) agrees with that of \(tv\) modulo \(p^{2m}\), and all fixed old stabilizers act trivially. The Gaussian factors cancel under multiplication by \(a\) since \(|a|^2=a\bar a\). Taking the indicated **integer** power in (2) keeps the full Weyl phase. In particular this rational function evaluated at the primitive point is independent of the chosen \(a\); replacing \(t\) by an element equal only modulo \(p^m\) in general changes its value by the stabilizer phase.

For a set of representatives \(t\in T_K/T_m\), put
\[
         A_i(P,\xi)=\sum_t \xi(t) M_t(P) f_i(\bar tP),\qquad
         A_0(P,\xi)=\sum_t \xi(t) M_t(P) f_0(\bar tP).              \tag{3}
\]
The point label agrees with \(\bar tP\) by the conjugation in the physical map from \(v^\circ\) to the elliptic curve. Each expression is its true theta sum divided by \(b(v)\). Replacing \(t\) by \(tg\), \(g\in T_m\), multiplies the Weil translate by \(\bar\xi(g)\) and its coefficient by \(\xi(g)\). Changing the numerator lift of the starting label by a multiple of \(p^m\) can make a Heisenberg scalar: if \(v\) becomes \(v+l\) with \(l\in\mathcal O_{K,p}\), the change of \(D_{t(v+l)}\phi\) is \(\psi_p(-[tv,tl]/2)\), independent of \(t\). Changing the initial point by a norm-one multiple reindexes the whole sum and multiplies both rows by the same character value, with the possible common Weyl scalar. Thus their ratio depends only on \(\xi\). This explains why fixed \(p^{2m}\) lifts in the derivation of (2) are compatible with comparing different orbit representatives specified only modulo \(p^m\).

Take \(L=K(E[N],\mu_q)\). It contains (3). For \(\sigma\in\mathrm{Gal}(\overline{\mathbf Q}/K)\) write \(\sigma P=bP\) with \(b\in(\mathcal O_K/N)^\times\). For all \(E[N]\) this is the same multiplier: the module is free CM rank one and all its CM endomorphisms are over \(K\). Write \(\sigma\zeta=\zeta^l\). By the determinant on \(E[N]\) and the Weil pairing, \(b\bar b\equiv l\bmod N\). All functions \(r_a\) are defined over \(K\); hence \(\sigma M_t(P)=M_t(bP)\) evaluated by exactly the same choice in (2). The physical label of \(bP\) has numerator congruent to \(\bar b\,v_0\bmod N\); its norm is \(lN_{K_p/\mathbf Q_p}(v_0)\bmod N\). This is the required stratum for \(\xi^l\), with its exact stabilizer character, and \(b\bar tP=\bar t\,bP\). This proves
\[
                         \sigma Q_i(\zeta)=Q_i(\zeta^l).             \tag{4}
\]
In particular \(Q_i(\zeta)\in K(\zeta)\). The same complex conjugation of the full physical torus sums used in the wild comparison acts by the same \(t_*\)-factor on numerator and denominator. Thus \(Q_i(\zeta)\) is real. The element \(u_\zeta=(\zeta-1)/(\delta(\zeta+1))\) is real, \(K(u_\zeta)=K(\zeta)\), and \(K\cap\mathbf Q(\mu_q)=\mathbf Q\) since \(p>3\) and the latter is ramified only at \(p\). Degree comparison gives \(\mathbf Q(u_\zeta)=K(\zeta)^+\). This proves the field statement in (1), without identifying \(Q_i(\zeta^{-1})\) with \(Q_i(\zeta)\).


## Descent of the integral series and the finite rational approximations

The extension \(K_p/\mathbf Q_p\) is unramified. Enlarge the unramified coefficient ring in the signed comparison to contain it. The local cyclotomic extension is totally ramified; any automorphism of the unramified coefficient field fixing \(K_p\) can be extended to fix all \(p\)-power roots of unity. Each \(F_i(\zeta-1)\) is then fixed by (4). A bounded integral power series over a finite unramified extension that vanishes at every one of these infinitely many roots minus one is zero, by Weierstrass preparation. It follows that \(F_i\) has coefficients in \(\mathcal O_{K_p}\). Write \(\tau\) for its nontrivial coefficient involution and extend it to the cyclotomic compositum by fixing the roots of unity. On \(K(\zeta)\) this automorphism is the product of complex conjugation and the automorphism that fixes \(K\) and takes \(\zeta\) to \(\zeta^{-1}\). Applying (4), the reality of each physical ratio and bounded-series uniqueness gives
\[
             F_i^\tau(T)=F_i((1+T)^{-1}-1).                         \tag{5}
\]
Make the integral change \(V=T/(2+T)\), with inverse \(T=2V/(1-V)\). Inversion negates \(V\); in the expansion in \(V\), the coefficients of the even powers belong to \(\mathbf Z_p\) and those of the odd powers to \(\delta\mathbf Z_p\). On setting \(V=\delta U\) all coefficients are in \(\mathbf Z_p\). This proves the remaining assertions of (1). More precisely the coefficient of \(U^2\) is \(4\delta^2 h_i=-12h_i\). In particular the original full signed quadratic coefficient with this comparison is recovered in \(\mathbf Z_p\), not merely up to conjugating an individual finite character.

For \(j\ge1\) put \(C_{j-1}(X)=\prod_{b=1}^{j-1}\Phi_{p^{2b}}(X)\). For each \(m\ge1\) set
\[
 S_{i,m}=\sum_{j=1}^m p^{1-j}
   \sum_{\operatorname{ord}\zeta=p^{2j-1}}
       C_{j-1}(\zeta)\frac{Q_i(\zeta)^2}{2-\zeta-\zeta^{-1}} .
\]
Equation (4) puts each primitive sum in **\(K\)**. The polynomial at a higher level need not be real at an individual root. By (5) and [integral interpolation, (1)–(4)](../notes/2026-12-08-the-entire-quadratic-signed-coefficient-from-the-primitive-wild-theta-values-at-every-precision.md),
\[
 R_{i,m}:=\frac{S_{i,m}+\overline{S_{i,m}}}2\in\mathbf Q,\qquad
              h_i-R_{i,m}\in p^m\mathbf Z_p .                       \tag{6}
\]
Indeed \(S_{i,m}\) is \(p\)-integral and its error is in \(p^m\mathcal O_{K_p}\); conjugation on \(K\) is the above coefficient involution and fixes \(h_i\). The order-\(p\) term and the complete positive-kernel, precision-one version of the interpolation are themselves nonnegative rational sums. In each higher summand in (6) the actual weight is the real part of \(C_{j-1}(\zeta)\), which can have either sign. Real projection costs no \(p\)-adic precision.

## The common denominator, including the primes away from \(p\)

First, \(M_t(P)\) is a unit at every finite place of \(L\). Here is a group-scheme verification that also treats the fixed small primes. Work at a finite place and pass to a finite extension with good reduction for \(E\). One can make this choice once at each of the finitely many bad places, since \(j=0\) gives potentially good reduction. For a point \(Q\) distinct from \(-Z\) write \(i(Q,-Z)\) for the intersection multiplicity of the two sections on the good elliptic scheme, in the valuation normalization of the chosen field. The horizontal divisor of \(r_N\) is
\[
           [N]^*(360[-Z])-N^2\,360[-Z].
\]
The difference between its closure in the given pullback form and the actual principal divisor is vertical on the smooth irreducible special fiber. Evaluate at \(O\), using \(r_N(O)=1\), to determine the vertical constant. For \(P\in E[N]\) primitive this gives exactly
\[
       v(r_N(P))=360 N^2\big(i(O,-Z)-i(P,-Z)\big),\qquad
       v(b(v))=360\big(i(P,-Z)-i(O,-Z)\big).                        \tag{7}
\]
We evaluate the pullback Cartier divisor directly; separability of \([N]\) on the special fiber is not required. At a place not dividing \(p\) the reduction of \(P\) has exact order \(N\), and that of \(-Z\) has order dividing two. At a place dividing \(p\), supersingular reduction sends \(P\) to \(O\), distinct from \(-Z\). Thus \(i(P,-Z)=0\) everywhere, including above 2. The same holds for all the orbit points, whence the claim about the ratio (2). The possible nonunit factors of \(b(v)\) depend only on the fixed rigidifying point and model. The sum over finite places of their normalized logarithmic absolute values stays bounded independently of \(p,m,\xi\).

The three rational \(f_i\) have only fixed horizontal poles at \(-Z\). On these same good models their vertical denominators are fixed. Equation (7) and the separation just proved show that there is a **fixed** positive integer \(D_*\), independent of all study primes and layers, such that \(D_* A_0,D_* A_A,D_* A_D\) are algebraic integers. In general this assertion for the three coordinates before taking their ratio cannot remove the denominator \(A_0(P,\xi)\) of (3). The following ideal records it exactly. For \(F=K(\zeta)^+\), let
\[
 \mathfrak d_{p,m}
  =\{b\in\mathcal O_F:\ b Q_A(\zeta),\,b Q_D(\zeta)\in\mathcal O_F\}.
\]
Using one primitive root for this definition suffices for its absolute norm or its contraction to \(\mathbf Z\). In the common computation field \(L\) containing \(F\) one has the equality of fractional ideals
\[
 \mathfrak d_{p,m}\mathcal O_L
   =(A_0)\,(A_0,A_A,A_D)^{-1}.                                     \tag{8}
\]
This follows at every valuation by subtracting the minimum of the three coordinate valuations from \(v(A_0)\). It is invariant under common change of scale and includes every primitive old and wild factor. Since \(F_i(\zeta-1)\) is integral and equal to \(Q_i(\zeta)^2\), the ideal has no factor above the study prime: \(K(\mu_{p^{2m-1}})\) has just one place above \(p\), and so does \(F\). Denote by \(D_{p,m}\) the positive generator of \(\mathfrak d_{p,m}\cap\mathbf Z\). The non-\(p\) denominator of the two rational values \(R_{i,m}\) in (6) divides
\[
                 2\,\operatorname{lcm}_{1\le j\le m}D_{p,j}^2 .
                                                                        \tag{9}
\]
The factor two allows the real trace projection; away from \(p\) the only other factors in (6), including the reciprocal of \(2-\zeta-\zeta^{-1}\), are integral. The contraction treats all conjugate ideals at once. Formula (8) does not show that the integers in (9) are bounded independently of \(p,m\).

There is an unconditional joint height bound, allowing the denominator to vary. Write \(e=p+1,\ k=p^{m-1}\) and use the absolute logarithmic projective Weil height. One has
\[
            h([1:Q_A(\zeta):Q_D(\zeta)])
                 \le \log e+\tfrac12\log k+O(1),\qquad
 \log D_{p,m}\le [F:\mathbf Q]\big(\log e+\tfrac12\log k+O(1)\big).
                                                                        \tag{10}
\]
The constants depend on the three fixed sections. To see the complex estimate, each archimedean reduced section \(\widehat s_i(v)\) is bounded in absolute value by a fixed constant: its Gaussian norm is a continuous function on the compact complex torus. Within a fixed primitive norm stratum there are \(k\) characters trivial on the tame part extending the prescribed stabilizer phase. Choose a common vector \(v\) there. Group the \(ek\) terms of the physical sum by the \(k\) wild cosets to obtain the Fourier transform of \(k\) tame sums of length \(e\). Each tame sum has absolute value \(\le Ce\). Finite Fourier orthogonality gives mean square at most \(C^2 e^2 k\) over the \(k\) characters. There are \(\varphi(p^m)\) primitive norm strata, all with the same bound, and together they give the \(\varphi(p^{2m-1})\) conjugate characters in (4). Changing the starting vector in a stratum changes the unnormalized complex sum only by a scalar of absolute value one. For the archimedean height use the projective coordinates \((A_0,A_A,A_D)\). At each embedding fixing \(K\) their absolute values are the three reduced sums at the conjugate physical character divided by \(|b(v')|\) for the new starting vector. The modulus \(|b(v')|\) is also \(|\sigma b(v)|\) for any extension of the embedding, since their \(N^2\)-th powers agree by \(r_N\). Conjugate complex embeddings have the same absolute-value estimates. By the product formula and (7) the mean contribution from \(-\log|\sigma b(v)|\) is bounded independently of the layer. The elementary logarithmic mean bound using the sum of the three squared moduli, together with the integral coordinate bound \(D_*\), proves the first inequality. For the second, \(D_{p,m}\le\operatorname{N}_{F/\mathbf Q}\mathfrak d_{p,m}\), whose logarithm divided by \([F:\mathbf Q]\) is the nonarchimedean contribution to this same height in the affine coordinates \(1,Q_A,Q_D\).

This gives two rational, common-denominator finite sums and their exact \(p\)-adic precision for each growing prime. No uniform bound for the common reference denominator in (8), or lower bound for either rational approximation relative to that denominator in the physical \(p\)-adic place, follows from (10). The infinite-prime usual-primary assertion remains open.
