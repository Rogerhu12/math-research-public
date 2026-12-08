# Period continuation of the two physical first-carry series

Let \(E:y^2=x^3+1\) have period lattice \(\Lambda\) for \(dz=dx/(2y)\). With the invariant parameter at the origin set \(v=x^{-1/2}\sim z,\ u=v^6=x^{-3},\ h(u)=(1+u)^{-1/2}\), and \(A(u)=z/v,\ B(u)=\sigma(z)/v\). The ordinary point considered here is the origin of a complex Taylor expansion. The residue test below concerns inert rational primes.

The two original target sections are
\[
 s_m(z)=\sigma(z)^m P_m(x^3),\qquad
 (m,P_m)=(72,P_1),(120,P'_1).
\]
The true degree-72 row and its fixed normalization are given in [the first polynomial comparison](2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md). The degree-120 row and its independent old vector at 5 are given in [the second polynomial comparison](2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). These sections begin \(7z^6\) and \(35z^6\) in the indicated normalizations. Write \(V_m(u)=u^{m/6}P_m(1/u)\) and
\[
 F_m(u)=V_m(u) B(u)^m h(u) A(u)^{-2}.
\]
For \(p=6\ell-1\equiv11\bmod12\) sufficiently large, the original quantity \(p^{-1}s_m^{(p+1)}(0)\) is \(-[u^\ell]F_m(u)\bmod p\). A unit suffices for finiteness of the usual \(p\)-primary group of the corresponding fixed rank-two curve. The assertions below describe both complete coefficient sequences in precisely this algebraic parameter.

## The continuation space has infinite dimension

For every \((c_{72},c_{120})\in\mathbf C^2\setminus\{(0,0)\}\), the holomorphic germ \(c_{72}F_{72}(u)+c_{120}F_{120}(u)\) satisfies no nonzero homogeneous linear differential equation over \(\mathbf C(u)\). The same conclusion holds over a finite algebraic extension of \(\mathbf C(u)\) after passing to the corresponding finite cover.

To prove this, pull back from \(u=x^{-3}\) to the complex logarithm \(z\). The exact identity is
\[
 F_m(x(z)^{-3})=h(x(z)^{-3})\,v(z)^2\,s_m(z)/z^2.             \tag{1}
\]
Choose any nonzero period \(\lambda\), taking a positive multiple if necessary so that the algebraic prefactor in (1) returns to its initial value. In fact \(v^2=1/x\) is elliptic and a choice of the square root in \(h\) can only contribute a sign. Use a regular base point away from all intervening branch values, zeros and poles. A path lifting translation by \(\lambda\) can be chosen there. More explicitly, remove from \(E\) the finitely many preimages of the branch values of \(u\) and any proposed differential equation's poles. The fundamental group of this punctured torus still surjects onto \(\Lambda\). Repeating one such loop gives lifts ending at \(z+k\lambda\). On any further finite cover, a fixed positive power of the same loop lifts to a closed loop.

Put \(a_\lambda=\bar\lambda/(\operatorname{area}(\Lambda)/\pi)\). The reduced Weierstrass sigma multiplier for the equianharmonic lattice is \(\exp(a_\lambda(z+\lambda/2))\) up to its semicharacter, and \(a_\lambda\lambda>0\). Thus the \(k\)-th continuation of (1), after removing its common algebraic prefactor, is
\[
    C_{m,k}\,s_m(z)\frac{\exp(mk a_\lambda z)}{(z+k\lambda)^2}
        \qquad(C_{m,k}\in\mathbf C^\times).                     \tag{2}
\]
The constants include the full sigma semicharacter and the quadratic part of translation. They are independent of \(z\).

For one \(m\), any finite linear relation among (2), with coefficients \(b_k\), after division by \(s_m(z)\) would say a rational exponential sum vanishes. The summand at any \(k\) with \(b_k\ne0\) has a double pole at \(z=-k\lambda\), and the other summands are regular there. This proves linear independence. In the two-row case let \(L_m(z)\) be the same finite sum without \(s_m(z)\). For nonzero \(b_k\) the double-pole argument makes each \(L_m\) nonzero. Since \(m\) is integral, both belong to \(\mathbf C(z,e^{a_\lambda z})\). A finite relation for the combination with both \(c_m\ne0\) would therefore imply
\[
                       s_{120}/s_{72}\in\mathbf C(z,e^{a_\lambda z}). \tag{3}
\]

Choose \(z_0\) where both sections are finite and nonzero. Their actual reduced translations give
\[
 \log |s_{120}(z_0+j\lambda)/s_{72}(z_0+j\lambda)|
    =\frac{48|\lambda|^2}{2(\operatorname{area}(\Lambda)/\pi)}j^2+O(j)
       \quad(j\longrightarrow+\infty).
\]
For a nonzero polynomial in \(z,e^{a_\lambda z}\) along this sequence, the term having highest exponential power dominates: its coefficient is a nonzero polynomial in \(z_0+j\lambda\) with finitely many zeros, and the exponent bases have distinct absolute values since \(a_\lambda\lambda>0\). The logarithm of its absolute value is \(O(j+\log j)\), also for any nonzero quotient of such polynomials. This contradicts (3). Hence the continuations of the combination span an infinite-dimensional space. At a regular base point a linear differential system of rank \(r\) has a space of solutions of dimension \(r\). Every algebraic linear functional of that system has finite-dimensional continuation after a finite base change, proving the assertion.

The same argument with the denominator \((z+k\lambda)^2\) omitted applies to the undivided numerators \(hV_m B^m\). In that case linear independence of the distinct exponentials follows after setting \(z=z_0+j\lambda\) and taking the largest exponential power. A product relation, in contrast, holds exactly: \(s_{72}^5/s_{120}^3=P_1(x^3)^5/P'_1(x^3)^3\). The ordinary product convolves lower Taylor coefficients. It gives no linear transport of the two sampled Taylor coefficients.

## The two polarizations and their CM axes

An isogeny pullback along \(\alpha\) multiplies the degree of a theta line by the degree of \(\alpha\). Over \(\mathbf C\), a common pullback of these two polarizations by endomorphisms of \(E\) would require \(72N\alpha=120N\beta\), with \(0\ne\alpha,\beta\in\mathcal O_K,\ K=\mathbf Q(\sqrt{-3})\). The valuation at 5 of any norm from \(K^\times\) is even, since 5 is inert, while \(120/72=5/3\) has odd valuation there.

The same obstruction applies at every sufficiently large inert prime even if the CM action is allowed to change to its conjugate. For the supersingular reduction, its endomorphism algebra contains \(K\); the ordinary \(p\)-power Frobenius endomorphism \(J\) from the \(\mathbf F_p\)-model has \(J^2=-p\) and satisfies \(J\alpha=\bar\alpha J\). Indeed the reduced model has trace zero (cubing permutes \(\mathbf F_p\)) and Frobenius conjugates the nonrational sixth roots. The algebra is \(K+KJ\), the entire quaternion endomorphism algebra. A quasi-isogeny preserving \(K\) by conjugation either commutes with \(K\) and belongs to \(K^\times\), or belongs to \(K^\times J\). Its reduced norm is respectively a \(K\)-norm or \(p\) times one. For \(p\ne5\) both have even valuation at 5, ruling out the same equality for two CM-normalizing pullbacks of any degrees. If a geometric endomorphism \(b\) leaves the normalizer, then its commutator with \(\delta=\sqrt{-3}\) is nonzero. The endomorphisms commute on the one-dimensional tangent space, so \([b,\delta]\) has zero derivative, hence inseparable degree divisible by \(p\). The positive quaternion norm gives \(p\le N([b,\delta])\le4N(b)N(\delta)=12N(b)\). In particular any such endomorphism of uniformly bounded degree is absent for sufficiently large \(p\).

These results constrain an interpretation of the entire two sequences as linear periods in their indicated parameter and a direct identification of the two CM-polarized lines. A comparison of only the coefficients at \(n=(p+1)/6\) with a different arithmetic object would require separate interpolation or specialization identities. The nonvanishing of one of those residues for infinitely many primes remains open.
