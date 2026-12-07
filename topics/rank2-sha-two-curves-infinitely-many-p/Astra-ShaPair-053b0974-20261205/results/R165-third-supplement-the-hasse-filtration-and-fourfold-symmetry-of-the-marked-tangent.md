# The actual marked CM tangent has Katz filtration \(p\) and a fourfold local symmetry

Let \(p\) be a sufficiently large split study prime on the irregular ray \(\chi_\ell(p)=1\) of the indicated row of R165. Write \(D_\delta={\bf H}'_-(0)-{\bf H}'_+(0)\) in its Iwasawa coordinate \(T=(1+p)^m-1\). Keep \(K_d{\cal S}{\cal B}_d(0)\) and the R165 Igusa mark \(x_d\). All tame level refinements below are fixed independently of \(p\). The following statements concern this specified integral form. In particular reductions of \(D_\delta\) use the normalized logarithm \(\ell_p=\log_p/\log(1+p)\).

## An integral representative on the fixed tame curve

Set \(s=p-1\), so \(4\mid s\), and use the two primitive harmonic lifts \(H_{-,s},H_{+,s}\) of R165. On a common fine tame model put
\[
 B={\cal B}_d(0),\qquad G=B G_\delta,\qquad
       D^{(p)}=B\,\frac{H_{-,s}-H_{+,s}}p.                         \tag{1}
\]
Both primitive lifts have weight \(p\), the same tame conductor \(4\ell\), and the same nebentypus. At every ideal away from \(p\) with Gaussian generator \(z\), both \(z^s,\bar z^s\) reduce to 1. At \(p\) the two unramified Euler polynomials agree in characteristic zero: the old values \(\eta(\pi)=\eta(\bar\pi)=\varepsilon\in\{1,-1\}\) are equal, and the two powers \(\pi^s,\bar\pi^s\) are interchanged. Multiplicativity gives the congruence at every Fourier index. The \(q\)-expansion principle on the smooth tame curve proves integrality of (1); equivalently an integral section reducing to zero at the Tate expansion reduces identically to zero on the geometric component. Galois transport treats all components if full level is used.

Compare these full primitive forms with their ordinary stabilizations *before* the final translation. The difference in each case is \(\varepsilon\pi^sV_p H_{\pm,s}\) in the fixed study embedding. Its Fourier expansion is divisible by \(p^s\); this also holds at every ordinary Igusa point for the canonical-subgroup degeneracy. The common \(\Lambda\)-adic family difference vanishes at weight zero and has coefficient \(D_\delta\) at \(T\). Consequently its specialization at \(T_s\), divided by \(p\), reduces to \(sD_\delta\), since \(T_s/p\equiv s\bmod p\). In particular the integral marked tangent has the weight-\(p\) representative \(s^{-1}K_d{\cal S}D^{(p)}\) modulo \(p\). The bounded old coefficients in \({\cal B}_d(T)\) have identical derivatives on the two branches; those terms multiply their vanishing zeroth difference. The final translation multiplies the \(pn\) coefficient by \(e_\ell(upn)\). No commutation of \({\cal S}\) with \(V_p\) is being used. More generally at \(m=t(p-1)>0\), the full primitive difference divided by \(p\), after \(B\), has reduction \(t\,{\rm Ha}^{t-1}D^{(p)}\). This follows by the same stabilization and \(q\)-expansion arguments, using \({\rm Ha}(q)=1\). It includes \(m=8(p-1)\) if one works throughout the same dyadic toric progression.

## The Hasse divisor

Before the final translation, the common reduction of \(BH_{\pm,s}\) is
\[
            {\rm Ha}\,G-\varepsilon G^p.                            \tag{2}
\]
Here \(G\) has rational \(p\)-integral Fourier coefficients, \(G^p(q)=G(q^p)\) in characteristic \(p\), and \(B\) commutes with this \(p\)-degeneracy. Both terms on the right have weight \(p\). Formula (2) follows from the common ordinary weight-one stabilization at \(T=0\); it also follows by removing one factor in the common Euler polynomial. The first coefficient of \(G\) is 1 or \(1/2\), respectively. On a fixed tame fine component \({\rm Ha}\) has simple zeros at exactly the supersingular points and weight \(p-1\). Because \(\deg\omega>0\), the fixed weight-one \(G\) cannot vanish at all these points: their number is \((p-1)\deg\omega\), whereas its nonzero reduction has zero divisor of degree \(\deg\omega\). It follows that (2) is nonzero at a supersingular point.

To transfer this to (1), choose a degree-one auxiliary prime \((w)\) of \(\mathbf Z[i]\), prime to all levels and \(p\), so that
\[
          \eta(w)=-\eta(\bar w),\qquad \bar w/w\equiv1+p
                       \pmod{p^2}\quad\hbox{in the study embedding}. \tag{3}
\]
At the two primes over \(\ell\) prescribe opposite quadratic signs, and prescribe \(1,1+p\), respectively, at the two primes over \(p\) to order two. Impose the primary normalization at 2 if desired. Chinese remaindering and degree-one primes in Gaussian ray classes give such \(w\). The chosen generator can be normalized in the specified ray. Both the old characters and the \(s\)-th powers are unchanged by a remaining Gaussian unit. For \(q=Nw\), the two weight-\(p\) eigenvalues \(a_q^-,a_q^+\) satisfy
\[
  \frac{a_q^--a_q^+}{p}
    =(\eta(w)-\eta(\bar w))\,\frac{\bar w^s-w^s}{p}
       \not\equiv0\bmod p .
\]
Here \(q\) may depend on \(p\); this conclusion needs no fixed-base non-Wieferich assertion. The classical \(T_q\) commutes with \(B\) on the unshifted tame forms. Thus \((T_q-a_q^+)D^{(p)}=((a_q^--a_q^+)/p)BH_{-,s}\). Multiplication by the Hasse invariant commutes with prime-to-\(p\) Hecke operators modulo \(p\), by prime-to-\(p\) isogeny invariance or by their Fourier formula. If \({\rm Ha}\) divided (1), it would divide (2), a contradiction. The final rational translation, on a common fine level, is the pullback of an invertible prime-to-\(p\) finite-adelic change of level. The induced maps on the open curves are étale surjections and preserve the supersingular divisor, so this operation retains the conclusion. The fixed \(K_d\) is a \(p\)-unit at the primes under discussion.

It follows that the marked tangent has exact Katz filtration \(p\). Its weight-one meromorphic representative \(s^{-1}K_d{\cal S}(D^{(p)}/{\rm Ha})\) has at worst simple poles on the supersingular divisor and has a genuine simple pole at some supersingular point of the tame curve. For \(p\nmid t\) the weight-\(1+t(p-1)\) representative above is divisible by exactly \(t-1\) full Hasse factors. These pole statements are on the tame curve, before any ramified Igusa pullback. See Katz, [*A result on modular forms in characteristic \(p\)*, §IV, pp. 60–61](https://web.math.princeton.edu/~nmk/old/modformcharp.pdf#page=8) for filtration and simple Hasse zeros, and [Howe, §3.2 and Lemma 3.3.1](https://www.cambridge.org/core/journals/compositio-mathematica/article/spectral-padic-jacquetlanglands-correspondence-and-a-question-of-serre/7398F4C0CFA138C6C5CAA4C16ABD2415) for prime-to-\(p\) quasi-isogeny compatibility and the reduced supersingular divisor.

## Mixed jets at the original ordinary point

For the actual \(F_{\pm,m}=K_d{\cal S}{\cal B}_{d,m}H_{\pm,m}\) in R165, for \(4\mid m\) and every \(k\ge0\), the stronger algebraic identities are
\[
\begin{aligned}
 ({\cal D}^kF_{-,m})(E_0,\omega_0)
   &= b^{-1}2^{m+2k}\delta^k
                P_d^{(m+k)}(0)P_h^{(k)}(0),\\
 ({\cal D}^kF_{+,m})(E_0,\omega_0)
   &= b^{-1}2^{m+2k}\delta^{m+k}
                P_d^{(k)}(0)P_h^{(m+k)}(0).                       \tag{4}
\end{aligned}
\]
Indeed the two Fourier multipliers on the physical plane are \(\pi i(r-is)/\Omega,\pi i(r+is)/\Omega\). Differentiate the restored factor \(\exp(\pi d Z_1Z_2/\Omega^2)\) and the physical Fourier expansion \(m+k,k\) times in the two variables, or in the reverse order. The Leibniz coefficient for \(j\) equal differentiations on the restored Gaussian is \(\binom{k}{j}\binom{m+k}{j}j!\). With the Fourier multipliers and \({\rm Im}\,\tau_d=1/(4d)\), its relative scalar on the harmonic series is \((-1/(4\pi {\rm Im}\,\tau_d))^j\). These are exactly the lower terms of the \(k\)-fold Maass–Shimura operator in initial weight \(m+1\). Converting the resulting weight \(m+2k+1\) to the specified \(\omega_0\) introduces the same \(\theta_0^2(2\pi i/\Omega)=b^{-1}\) and \(2^{m+2k}\) as in the pure computation. The section on the holomorphic side is \(P_d(Z_1)P_h(\delta Z_2)\), giving (4).

Both original functions have Taylor coefficients supported in degrees divisible by four. Hence both sides in (4) vanish whenever \(4\nmid k\). At the R165 Igusa mark the Katz operator is \(\Theta=t_{\rm ST}\,d/dt_{\rm ST}\), with ordinary Maass–Shimura comparison and the frame \(\omega_{\rm can}=\Omega_p^{-1}\omega_0\). For fixed \(k\), \(\Theta^k\) preserves integral \(q\)-expansion congruences (it multiplies coefficient \(n\) by \(n^k\)). In particular the error of ordinary stabilization in (4) tends to zero on the R165 sequence \(m_j=w+(p-1)p^j\). Bounded specialization and the same weight-variable identity theorem used there give \(\Theta^k{\bf F}_\pm(T)(x_d)=0\) for \(4\nmid k\), throughout the Iwasawa weight disk. Differentiate and use the cancellation of the old operator derivative. The corresponding Serre–Tate derivatives of the marked tangent vanish at every order outside \(4\mathbf Z\).

Equivalently its local power series, written formally in \(\log t_{\rm ST}\) in characteristic zero, contains only degrees divisible by four. This implies equality of the two expansions at \(t_{\rm ST}\) and \(t_{\rm ST}^{i_p}\), where \(i_p\) is the study image of \(i\). If the original \(M'_d(0)=0\), the constant term vanishes as well by R165. The physical tangent therefore vanishes to order at least four at the canonical lift \(x_d\). The same lower bound holds for its reduction in the ordinary disk: \(1,2,3\) are units modulo \(p\), and \({\rm Ha}\) is a unit there. The fourth derivative in (4) has not been shown to vanish.
