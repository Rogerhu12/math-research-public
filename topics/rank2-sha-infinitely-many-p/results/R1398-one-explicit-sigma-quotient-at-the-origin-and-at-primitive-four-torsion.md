# R1398 — 两条原中心值行的显式 sigma 商与固定四阶扭点

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md)。以下保留全部证明正文。

# One explicit sigma quotient at the origin and at primitive four-torsion

Let \(K=\mathbf Q(\delta)\), \(\delta=i\sqrt3\), \(\omega=(-1+\delta)/2\), and let \(E:y^2=x^3+1\), with \(dz=dx/(2y)\) and lattice \(\Omega\mathcal O_K\). Here \(\Omega\) is a generator of the CM period lattice. Let \(\sigma\) denote its Weierstrass sigma with \(\sigma'(0)=1\), and \(A=\operatorname{area}(\Omega\mathcal O_K)/\pi\). Define
\[
 G(z)=\frac{\delta}{6}\,
       \frac{\sigma(3z)\sigma(4z)}{\sigma(2z)\sigma(\delta z)},\qquad
 U=-\frac{\delta\Omega}{4},\quad
 G_U(z)=\exp[-18\bar U(z+U/2)/A]G(z+U).                    \tag{1}
\]
The apparent singularities of \(G\) are removable. The origin has \(G(0)=1\). With the period generator chosen as below, \(U\) is a primitive four-division point. Changing the generator by a sixth root of unity gives the same coefficients of orders divisible by six with the corresponding differential identification.

For the two true fixed rows attached to \(D:y^2=x^3-648\) and \(D_0:y^2=x^3+81\), the ratio of their Hermite coefficients of degree \(n\) is a fixed nonzero constant times \(G_U^{(n)}(0)/G^{(n)}(0)\) for \(6\mid n\), whenever the reference coefficient is nonzero. In particular, on the original \(12\mid n\) family the rational numbers \(b_n\) of the [indefinite Shimura-curve comparison](../notes/2026-12-08-a-rational-square-root-on-the-indefinite-shimura-curve-of-discriminant-fifteen.md) satisfy
\[
 b_n^2=b_{n_*}^2\!
 \left(\frac{G_U^{(n)}(0)G^{(n_*)}(0)}
 {G^{(n)}(0)G_U^{(n_*)}(0)}\right)^2.                     \tag{2}
\]
Here \(n_*\) is any normalization weight of the same progression with both coefficients nonzero. These are translated, covariant derivatives in the same degree. Both members of (1), including their relative exponential factor, have been fixed before varying the study prime. The zero of \(G\) at \(U\) is simple. The rank-two value uses derivatives at a single point on the very same reference section.

## The dyadic Schrödinger vectors

We use the [two fixed unary theta sections](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md), with the same Yang splitting \(\chi=\phi_{D_0}N^{-1/2}\). Its infinity component is \(|z|/z\). The underlying Hermitian parameter is 1. At the prime 2 the two characters of the norm-one torus \(T\) are \(1\) and \(\vartheta(z/\bar z)=\chi_{-8}(Nz)\); dependence on the indicated positive weights vanishes on these groups. Put \(\psi_v(t)=\exp(-2\pi i\{t\}_v)\) at finite primes. Write \(v_0=x\delta-y/3\) in the polarization of [Yang, JRAM 485, (2.3), (2.7), (2.18)–(2.20)](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). The Weyl operator is
\[
 D_{v_0}\phi(t)=\psi(y(t+x/2))\phi(t+x).
\]
The alternating form is \(B(v,w)=\operatorname{Tr}_{K/\mathbf Q}(\delta v\bar w)/2\). In particular \(B(\delta,-1/3)=1\). The Heisenberg product uses the cocycle \(\psi(B(v,w)/2)\). The finite Schrödinger Haar measure is normalized to give \(\mathbf Z_v\) measure one.

Write \(O=\mathcal O_{K,2}\) and \(T_a=T\cap(1+2^aO)\). The simultaneous invariants of \(D_z\), \(z\in 2O\), have orthonormal basis
\[
 e_0(t)=(-1)^t{\bf1}_{\mathbf Z_2}(t),\qquad
 e_1(t)={\bf1}_{1/2+\mathbf Z_2}(t).
\]
Indeed \(2,2\omega=-1+\delta\) give respectively the modulation \(-6\) and the shift and modulation \((1,3)\). These force support in \(\frac12\mathbf Z_2\), sign reversal under translation by one on the integral coset, and invariance under that translation on the other coset. Call the resulting space \(V\). The dual of \(2O\) for the **commutator** \(\psi(B)\) is \(O\). The translated spaces \(D_zV\), \(z\in K_2/O\), exhaust the smooth Schrödinger space by finite Fourier decomposition for the compact subgroup \(2O\). They have distinct characters of this subgroup and are orthogonal. The operators from \(O/2O\) on \(V\) form the irreducible two-dimensional Heisenberg representation. For example \(D_1\) acts by opposite signs on its displayed basis and a second nonorthogonal generator interchanges its axes.

We determine the splitting on \(V\), including the possible twist on wild units. For \(t=a+b\delta\in T_2\) and \(z\in O\), \((t-1)z\in 2O\), and \(B(z,tz)/2=3bNz/2\) is integral. Thus the action on \(V\) commutes with its entire finite Heisenberg representation. Since \(-1\) is scalar times parity, it too is scalar there. As \(T_1=\{\pm1\}T_2\), the restriction to \(T_1\) is one character \(\zeta\). No cell shell of valuation \(-h<0\) can supply another eigencharacter with this restriction. In fact take
\[
 t_h=\frac{1+2^{2h-1}\delta}{1-2^{2h-1}\delta}.
\]
It lies in \(T_2\), has \(v_2(b)=2h\), and fixes the cell index of every \(z\) in that shell. The shift \((t_h-1)z\) lies in \(2O\), whereas \(3bNz/2\) has valuation \(-1\). The action on the shell at this element is therefore \(-\zeta(t_h)\); replacing \(t_h\) by its inverse gives the same sign. The tame action of \(\omega\) on \(V\) is nonscalar since it interchanges the noncommuting Heisenberg axes. Consequently the three possible extensions of \(\zeta\) to \(T\) include exactly two eigencharacters.

Yang's local epsilon dichotomy identifies \(\zeta=1\). Indeed take any three characters of \(T\) differing by tame cubics, with common nontrivial restriction to \(T_1\). The lifts via \(z/\bar z\) have conductor \(f\ge2\) in \(O^\times\), since \(1+2O\) surjects onto \(T_1\) by Hilbert 90 and removal of a rational power of 2. On the last coset \(1+2^{f-1}u\) the common nontrivial additive character of \(\mathbf F_4\) is trivial on \(\mathbf F_2\), so its trace parameter is 1. In the primitive Gauss sum over residues modulo \(2^f\), summing this coset forces the residual multiplicative variable to equal 1. Hence the three tame cubics have identical root number. Their other factors in (2.7), including the value at \(\delta\equiv1\bmod2\), are identical. They either all occur or all fail to occur. This excludes nontrivial \(\zeta\) by the incomplete triple just proved. On the actual tame triple the absent lift is the one which cancels the nontrivial cubic of \(\chi_2\): the resulting unramified character has value \(-1\) after the change from \(\psi_{K_2}\) to \(\psi_{K_2}/2\); each nontrivial cubic Gauss sum is 2, giving the opposite sign. Here \(\chi_2(\omega)=\omega\). At 2 the curve \(D_0\) is isomorphic to \(y^2=x^3+1\) (81 is a sixth power there); the latter CM character has conductor \(2\delta\) and is trivial on \(\omega\) at 3, with infinity value \(\bar\omega\). Since \(\widetilde\eta(\omega)=\eta(\omega^2)\), the absent **operator** eigenvalue \(\bar\eta(\omega)\) is \(\omega^2\). Thus the genuine \(\mathcal U=\omega_{1,\chi}(\omega)\) on \(V\) has spectrum \(1,\omega\).

For clarity the full Fourier phase can now be determined without selecting an uncalibrated metaplectic lift. Up to a common number \(\lambda\) of absolute value 1, the kernel of \(\mathcal U\) at \(s,t\) is
\[
 \frac{\lambda}{\sqrt2}\psi_2\bigl(3(s^2+t^2)/2+6st\bigr).
\]
One verification uses the Wigner transform (2.3): multiplication by \(g\) acts on the argument on the right, so conjugation of \(D_z\) uses multiplication by \(g^{-1}\). For the column \((x,y)\), multiplication by \(\omega\) has matrix
\(\left(\begin{smallmatrix}-1/2&-1/6\\9/2&-1/2\end{smallmatrix}\right)\).
Substituting its inverse in the intertwining equation for \(D_z\) gives the displayed symmetric kernel. Equivalently the exponent for \(g=a+b\delta\) is \(\delta^2(a s^2-2st+a t^2)/(2b)\); this is also the quadratic expression in [Yang, Compositio 117, Proposition 1.7](https://people.math.wisc.edu/~tonghaiyang/rank.pdf). Only the commutator calculation is needed at residue characteristic two.

Integrating on the two cosets gives the matrix
\[
 \frac{\lambda}{\sqrt2}\begin{pmatrix}1&\rho\\ \rho&-\rho^2\end{pmatrix},
 \qquad \rho=e^{-3\pi i/4}.
\]
With \(\lambda=1\) its two real eigenaxes \((1,(1\pm\sqrt3)/\sqrt2)\) have respective eigenvalues \(e^{-7\pi i/12},e^{\pi i/12}\). The physical spectrum \(1,\omega\) therefore fixes \(\lambda=e^{7\pi i/12}\), with the plus axis representing the trivial character.

In the following convenient, unnormalized convention the two complete dyadic rows are
\[
 \begin{split}
 A_0(t)&=e_0(t)+\frac{1+\sqrt3}{\sqrt2}e_1(t),\\
 A_1(t)&={\bf1}_{\mathbf Z_2}(t)
   +\sqrt2\,\Re\left(\lambda\psi_2(3t^2/2)\right){\bf1}_{v_2(t)=-2}.
 \end{split}                                                       \tag{3}
\]
To check the second, \(D_{1/2}e_0={\bf1}_{\mathbf Z_2}\). Its \(T_2\) character has kernel \(T_3\), as follows from the same phase \(3bN(1/2)/2\) (on \(T_2\) it is equivalent to the \(T_2/T_3\) character). More explicitly for \(t\in T_2\), \((t-1)/2\in2O\), and the phase is \(\psi_2(3b/8)\); the element \(t=(1+4\omega)/(1+4\bar\omega)\) gives its nontrivial value. The norm \(N(1+4\omega)=13\) verifies the same value for \(\vartheta\). On \(-1\) both values are 1. Since \(T=\mu_3T_1\), the cubic projection \(1+\mathcal U+\mathcal U^2\) of this function gives the required full vector. The three translates belong to distinct cells. Direct integration of \(\psi_2(3x^2/2+6tx)\) on \(\mathbf Z_2\) gives 1 exactly when \(6t+3/2\in\mathbf Z_2\), and zero otherwise. The symmetric unitary kernel gives \(\mathcal U^2=\mathcal U^{-1}\) as the conjugate kernel. This proves (3). By parity the even part of \(D_{1/2}A_0\) is precisely \(D_{1/2}e_0\); the \(e_1\) contribution is odd. Therefore in this exact normalization
\[
                    A_1=\frac12\sum_{g\in\mu_6} D_{g/2}A_0.        \tag{4}
\]
For unitary local normalizations the ratio acquires only the fixed factor \(\sqrt{(3+\sqrt3)/3}\), since the three cells are orthogonal and the squared norms in (3) are \(3+\sqrt3,3\).

## The common ramified vector at three

The conductor of the Hecke character of \(D_0\) is \((18)\); at 3 the exponent in the ramified uniformizer \(\delta\) is four. The conductor-discriminant identity uses \(N(D_0)=972\), whereas \(y^2=x^3+1\) has conductor 36 and its local Hecke conductor at 3 is only \((\delta)\). Both of our rows at 3 use \(D_0\)'s character. The quadratic norm twist between them is locally trivial. Here the residue characteristic is odd so [Yang, Compositio 117, Propositions 1.2, 1.6 and Corollary 1.3](https://people.math.wisc.edu/~tonghaiyang/rank.pdf) applies as stated. In his notation \(\psi'(w)=\psi_3(\operatorname{Tr}(\delta w)/4)\) has conductor \(-2=2n\), so \(n=-1\), and the self-dual lattice is \(\delta^{-1}\mathcal O_{K,3}\). The Weil character \(\xi\) of its lattice-vacuum line is the one in Proposition 1.2(1). We spell out its relevant values.

The restriction \(\chi_3(3)=1\) follows from \(N\delta=3\). On the global unit \(\omega\) the factors at 2 and infinity cancel, giving \(\chi_3(\omega)=1\). Since \(\delta(\omega-1)=3\omega^2\) and \((-3,-1/2)_3=1\), the formula gives \(\xi(\omega)=1\). Next \(\chi_3(\delta)=i\) by the principal idele relation, since its dyadic factor is 1 and its infinity factor is \(-i\). In the present additive convention the ramified quadratic epsilon factor at 3 is \(-i\), so \(\xi(-1)=1\). Thus \(\xi\) is trivial on the six representatives \(\mu_6\). Its conductor is four. Indeed relative to the conductor-one character for \(y^2=x^3+1\), whose vacuum character is trivial on the first congruence subgroup by Proposition 1.2(4), the ratio \(\theta\) is primitive of conductor four and trivial on rational units. On the norm-one principal subgroup the ratio in Proposition 1.2(1) is \(\theta(\delta(g-1))\); this is the character of \(g\) induced by \(\theta\) under Hilbert 90 because \(\delta(g-1)/\overline{\delta(g-1)}=g\). The positive unit filtrations of norm-one elements are hit by \(z/\bar z\) at the same depths: take a square root of \(g\) in its own pro-three filtration. The conductor assertion follows.

For the required trivial eigencharacter Proposition 1.6 uses \(\eta'=\xi^{-1}\), \(k=2\) and \(w\in\delta^{-3}\mathcal O_{K,3}^{\times}\). Existence follows from the local dichotomy in the fixed-two-section comparison. We may take \(w=\delta^{-3}=\delta/9\): on \(T_2=T_3\) the test \(\psi'(-w\bar w g)\) for \(g=a+b\delta\) reads \(\psi_3(3bNw/2)\), \(b\in3\mathbf Z_3\), so only the unit part of \(Nw\) modulo three enters. It is 1 for every such \(w\), since any residue unit in the ramified quadratic extension has square norm modulo three. Here \(T_j\) denotes congruence modulo \(\delta^j\). The quotient \(T/T_2\) is represented by the six elements \(a+b\delta\in\mu_6\). For them \(R(wg)=-b/3,\ I(wg)=a/9\) in the \(1,\delta\) coordinates of Proposition 1.6. Its complete sum is
\[
 \begin{split}
 A_3(t)&=\sum_{a+b\delta\in\mu_6}
       \psi_3(ab/18-bt){\bf1}_{a/9+(1/3)\mathbf Z_3}(t)\\
 &=\sum_{e=\pm1}\big[1+2\Re\psi_3(-1/72-et/2)\big]\,
                         {\bf1}_{e/9+(1/3)\mathbf Z_3}(t).           \tag{5}
 \end{split}
\]
In particular the common function is periodic modulo \(\mathbf Z_3\) and supported at valuation \(-2\). Equivalently its six terms are the translates of the self-dual vacuum indexed by \(wg\) modulo \(\delta^{-1}\mathcal O_{K,3}\). For \(v\in\delta\mathcal O_{K,3}\) each is fixed by \(D_v\): its vacuum is fixed there, and \(B(wg,v)\) is integral by the inverse different of the ramified quadratic extension. For \(v=-2\) each term instead has a nontrivial cube root of unity as its Weyl eigenvalue. Concretely \(D_{-2}\) is multiplication by \(\psi_3(6t)\), which has exact order three on the support of (5).

The full finite vectors are (3), (5), and the unit balls at all other primes. Therefore on rational \(t\) one can use \(M=36,B=4\): both are supported in \(M^{-1}\mathbf Z\) and periodic modulo \(B\mathbf Z\). The 144 coefficients of each row are given by (3) and (5) without any search for a vector. Changes required to make the two finite tensors unitary are fixed real constants and disappear in (2).

## Rational Weyl translation and descent

Put \(s=\sqrt{3\sqrt3}\). We keep the exact full Hermite generating function
\[
 F_i(X)=e^{-X^2/(8\pi)}
 \sum_{t\in(1/36)\mathbf Z} A_i(t)A_3(t)e^{-\pi s^2t^2+stX},
 \quad i=0,1.                                                       \tag{6}
\]
For any rational \(v=x\delta-y/3\in K\) acting on all the finite factors, with \(w=2\pi s x-2\pi i y/s\), the change of variable \(t\mapsto t+x\) in the sum over all rational numbers gives the precise identity
\[
 F_{D_v\varphi}(X)=
 \exp[-\bar w(X+w/2)/(4\pi)]F_\varphi(X+w).                       \tag{7}
\]
The finite product of additive characters at the rational number \(y(t+x/2)\) is the inverse of its real character. Completing the square in (6) yields the displayed linear and constant terms. No arbitrary theta-group phase has been introduced.

Write \(P=8\pi s\). The common real and imaginary periods before pullback are \(P\) and \(72\pi i/s=\delta P\). Their period lattice is \(P(\mathbf Z+\delta\mathbf Z)\), with theta degree 144. The semicharacter is trivial in this basis, since the degree is even. With \(c=2P/\Omega\), the map from \(E\) takes its lattice to \(2P\mathcal O_K\), of index two in \(P(\mathbf Z+\delta\mathbf Z)\). Thus \(F_i(cz)\) has degree 288. A rational \(v\) as in (7) gives the point
\[
                         w/c=\delta\bar v\,\Omega/24.
\]
At every finite place \(D_v\) fixes the reference tensor for \(v\in2\delta\mathcal O_K\): at 2 use \(2O\), at 3 use (5), and at all other places use the unramified lattice. Formula (7) now gives exact invariance under the reduced translations by every element of \(\frac14\Omega\mathcal O_K\). Consequently \(F_0(cz/4)\) is a section of degree 18 on \(E\), with trivial semicharacter in the reduced convention and multiplier \(\exp[18\bar\ell(z+\ell/2)/A]\) at each period \(\ell\). This proof uses the translation operators themselves, including their constants; invariance of their divisor alone would be insufficient.

Lift the six shifts in (4) to \(v_g=-3g/2\in K\). At 2 the difference from \(g/2\) is \(-2g\in2O\) and its symplectic pairing with \(g/2\) is zero. At 3 the translation coordinate belongs to \(\mathbf Z_3\) and the modulation coordinate to \(9\mathbf Z_3\), so (5) is unchanged, including the central half-product. At every other finite place it fixes the unit ball. In the degree-18 coordinate these six analytic shifts become \(4w_g/c=-\delta\bar g\,\Omega/4=\bar g U\). Write \(G_*(z)=F_0(cz/4)/F_0(0)\); its denominator is nonzero by the original rank-zero central value. For a complex shift \(t\) use \(T_tG_*(z)=\exp[-18\bar t(z+t/2)/A]G_*(z+t)\). Equations (4) and (7) give the entire-function identity
\[
      \frac{F_1(cz/4)}{F_0(0)}=\frac12\sum_{g\in\mu_6}T_{\bar g U}G_*(z).
                                                                    \tag{8}
\]

The reference satisfies \(G_*(gz)=G_*(z)\) for \(g\in\mu_6\). Here is why the full analytic identity is available. Its two ramified finite factors have trivial torus character and the standard unramified factors are invariant under every integral torus element. At the real place, the \(j\)th Hermite function has torus character \(g^j\) on the rational roots of unity in this CM orientation, by the same oscillator formula that gives the weight-\(j\) comparison. The rational Weil action leaves the full theta distribution invariant; hence all the Taylor coefficients of (6) outside \(6\mid j\) vanish. This proves the assertion (and would give the same vanishing with the conjugate weight convention). It follows that for \(6\mid j\) the derivatives of all six translates on the right of (8) coincide. In particular \(G_*(U)=0\), since \(F_1(0)=0\) for the original rank-two curve. This is a value at a single primitive four-division point. It follows from the full six-member equality and the symmetry; discarding terms of a generic toric sum would not have implied it.

## The cubic polynomial

Because \(\sigma(z)\) has the reduced multiplier with its usual sign and \(18\) is even, \(G_*(z)/\sigma(z)^{18}\) is an elliptic function with sole possible pole at the origin of order at most 18. The order-six automorphisms give \(\sigma(gz)=g\sigma(z)\), and the quotient is invariant. On \(E\) the invariant functions are rational in \(x^3=y^2-1\). It follows that the quotient is a cubic polynomial in \(X=x^3\), monic since \(G_*(0)=1\). Express it also as an even polynomial \(H(y)\) of degree six.

Take \(v=-2\). At 2 and at all good places it fixes the reference factors. By (5) it has nontrivial cube-root eigenvalue on each of the individual supporting cosets at 3. Hence \(1+D_v+D_{-v}\) annihilates the full reference function. In the degree-18 analytic coordinate (7) gives
\[
          (1+T_\tau+T_{-\tau})G_*=0,\qquad \tau=\Omega/\delta.
                                                                    \tag{9}
\]
Let \(\tau\) represent \(T=(0,1)\); if it represents \(-T\), interchange the last two terms of (9). The group law gives \(y(z+\tau)=(y(z)-3)/(y(z)+1)\). Division by \(\sigma(z)^{18}\) converts \(T_\tau\) into the operator
\[
 {\cal V}H(y)=\frac{(y+1)^6}{64}\,H\left(\frac{y-3}{y+1}\right).
                                                                    \tag{10}
\]
Indeed \(T_\tau(\sigma^{18})/\sigma^{18}\) is elliptic with divisor \(18[-T]-18[O]\), so it is a constant times \((y+1)^6\). Its constant can be fixed without choosing a cubic root in the finite model. Take \(z=\tau/(\omega-1)\), so \(z+\tau=\omega z\). Then \(|\tau|^2=|\Omega|^2/3\), \(A=\sqrt3|\Omega|^2/(2\pi)\), and \((\omega-1)^{-1}=-1/2-i/(2\sqrt3)\). Thus \(\exp[-18\bar\tau(z+\tau/2)/A]=1\); also \(\sigma(\omega z)^{18}/\sigma(z)^{18}=1\). The fixed noncuspidal value of the above Möbius map has \(y=\pm\delta\), for which \((y+1)^6=64\). This proves (10). Replacing \(\Omega\) by its negative to select \(T\) only interchanges inverse translations, leaving their kernel unchanged.

On binary sextics the linear variables \(y\pm\delta\) diagonalize the operator (10). In particular \((y+\delta)^j(y-\delta)^{6-j}\) has eigenvalue \((1+\delta)^j(1-\delta)^{6-j}/64\), trivial exactly for \(j=0,3,6\). In the even subspace negation exchanges the indices \(j,6-j\). Thus the even nullspace of \(1+{\cal V}+{\cal V}^{-1}\) is generated by the two symmetric pairs with \(j=1,2\). In ordinary polynomial coordinates these are proportional to
\[
   (y^2+3)(y^4-18y^2+9),\qquad (y^2+3)(y^4-9).
\]
Using \(X=y^2-1\), monicity shows that
\[
                   H(y)=(X+4)(X^2+c_1X-8).
\]
The point \(U\) from (8) is primitive of order four. The four-division polynomial on \(E\) is \(4y(x^6+20x^3-8)\); this follows directly from the usual duplication formula. Thus \(X(U)\ne0,-4\) and \(X(U)^2+20X(U)-8=0\). Since \(G_*(U)=0\), the value forces \(c_1=20\). We have proved
\[
                G_*(z)=\sigma(z)^{18}
                     \big(x(z)^3+4\big)\big(x(z)^6+20x(z)^3-8\big).
                                                                    \tag{11}
\]
The six zeros of the first factor are \(E[3]\setminus E[\delta]\); the twelve zeros of the second factor are \(E[4]\setminus E[2]\). All are simple. The sigma quotient in (1) has the identical divisor, the identical reduced multiplier as \(|3|^2+|4|^2-|2|^2-|\delta|^2=18\), and the identical value 1 at zero. Alternatively the sigma division functions for \(2,3,4,\delta\) in this differential frame are, respectively, \(-2y,\ 3x(x^3+4),\ -4y(x^6+20x^3-8),\ \delta x\). Consequently \(G_*=G\). In the convention (3) the same-degree ratio in (6) is \(3G_U^{(j)}(0)/G^{(j)}(0)\) for \(6\mid j\), with the scalar for the unitary finite vectors already recorded after (4). Equation (2) follows by calibrating at \(n_*\).

Formula (11) identifies the entire algebraic input of the two-point calculation. The nonzero first derivative at \(U\) lies in a different angular degree from the derivatives in (2). Proving that the original selected coefficients have small enough valuation at infinitely many primes still requires a result on those selected degrees.
