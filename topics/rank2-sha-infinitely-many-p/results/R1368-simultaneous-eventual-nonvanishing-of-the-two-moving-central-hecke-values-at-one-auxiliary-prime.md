# R1368 — 固定辅助素数保证两个移动高中心值同时最终非零

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-simultaneous-eventual-nonvanishing-of-the-two-moving-central-hecke-values-at-one-auxiliary-prime.md)。以下保留全部证明正文。

# Both high central Hecke values in the first toric moment are nonzero for every sufficiently large study prime

Write \(K=\mathbf Q(\sqrt{-3})\), \(E_d:y^2=x^3+d\), \(D=E_{-648}\), \(R_0=E_{5625}\). Write \(\phi_C\) for the algebraic Hecke character of \(C/K\), oriented to have type \((1,0)\). The two complex numbers
\[
    L_K(\phi_D^{\,2p+3},p+2),\qquad L_K(\phi_{R_0}^{\,2p+3},p+2)       \tag{1}
\]
are simultaneously nonzero for all sufficiently large primes \(p\equiv11,17\bmod24\). These are the two high central factors in the surviving triple product of the [integral first-moment projection](../notes/2026-12-08-the-isolated-global-cm-eigenform-and-the-actual-weight-one-product-for-the-first-toric-moment.md). The proof in fact applies to every sufficiently large integer \(m\in6\mathbf Z_{\ge0}\), with \(2p+3,p+2\) replaced by \(2m+1,m+1\). The interpolation prime is fixed throughout at seven. Both curves have positive root number and good reduction at seven. This includes the positive-rank curve \(D\), whose central value at \(m=0\) vanishes. The rank-zero value for \(R_0\) and the two old curves are identified in the [complete first toric test](../notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md).

## The ordinary anticyclotomic branch at seven

Put \(7=\mathfrak q\bar{\mathfrak q}\) in \(K\) and choose the embedding for Bannai–Kobayashi attached to \(\mathfrak q\). For either curve write \(\phi=\phi_C\), \(\bar\phi=\phi^c\), and \({\mathcal N}\) for the ideal norm. Then \(\phi\bar\phi={\mathcal N}\). Let \(\mathfrak f\) be its old conductor. At the old compact units its finite factors take values in \(\mu_6\); these are the finite factors of a rational sextic twist of the CM character of \(E_1\). Consider
\[
     \psi_m=\phi(\phi/\bar\phi)^m,\qquad
     h=\widehat{(\phi/\bar\phi)^6}_7 .
\]
The hat is the 7-adic Galois avatar. The finite old part of the sixth power is trivial. At the two places over seven the ratio of the algebraic local units contributes the two opposite powers of a 7-adic unit; the sixth power kills the complete residue groups \(\mathbf F_7^\times\). Thus \(h\) is unramified away from seven and trivial on prime-to-seven local torsion. On local principal units it is, up to the reciprocal Artin convention, \((u,v)\mapsto(u/v)^6\). In particular it is anticyclotomic and nontrivial on the pro-seven group. By class number one and ray class theory the maximal abelian pro-seven extension unramified off seven has Galois group \((1+7\mathbf Z_7)^2\): the kernel from the finite global units has trivial pro-seven part. Its anticyclotomic quotient \(\Gamma^-\) is free of rank one. A finite character of the ray away from seven cannot remain in \(h\), by the same class-number-one calculation. Consequently \(h\) factors through \(\Gamma^-\), with infinite image in \(1+7\mathbf Z_7\).

Use the actual bounded ordinary Katz measure on the ray of conductor \(\mathfrak f7^\infty\). Twist it by the fixed 7-adic avatar of \(\phi\), then push it forward to \(\Gamma^-\). Write \(F_C(T)\) for this measure in the coordinate \(T=\gamma-1\) for a topological generator. It has bounded coefficients, after at most one fixed scalar for the choice of integral period. A choice of inverse reciprocity everywhere replaces the corresponding parameters by their inverses. With the convention that integration at \(\widehat\psi\) gives the Katz value \(L_{7,\mathfrak f}(\psi)\), we have
\[
   F_C(\nu(\gamma)-1)=L_{7,\mathfrak f}(\phi\nu),\qquad
   F_C(h(\gamma)^t-1)=L_{7,\mathfrak f}(\psi_{6t})                  \tag{2}
\]
up to that same nonzero scalar. Here \(\nu\) is any finite character of \(\Gamma^-\) and \(t\ge0\) is an integer. In particular the two sides use exactly the same finite old and residual branch. The construction of the bounded measure on the unit ray, and the interpolation for both kinds of evaluation, are in [Bannai–Kobayashi, Definition 3.8, Definition 3.9 and Theorem 3.11](https://arxiv.org/pdf/math/0610163).

To see that \(F_C\ne0\), take finite characters \(\nu\) of large 7-power order. The sign of \(\phi\nu\) equals the positive sign of \(\phi\), since seven splits. The nonvanishing theorem of Burungale–He–Kobayashi–Ota gives \(L_K(1,\phi\nu)\ne0\) for all sufficiently large orders. In their convention \(L_K(1,\phi\nu)\) denotes \(L_K(\phi\nu,1)\). It suffices to apply their Theorem 1.1 with tower prime \(7\) and valuation prime \(11\), which is prime to both old conductors, or Theorem 1.3(a) directly with the fixed prime \(7\). [Burungale–He–Kobayashi–Ota, §1.1.1 and Theorems 1.1 and 1.3(a)](https://arxiv.org/pdf/2408.13932).

Both primes over seven ramify in every such sufficiently deep \(\nu\), as conjugation exchanges them and inverts the character. At type \((1,0)\), the complex value on the Katz side of (2) is \(L_K((\phi\nu)^{-1},0)=L_K(\bar\phi\nu^{-1},1)=L_K(\phi\nu,1)\), the last equality by conjugating ideals. At a ramified prime the corresponding Euler factor is omitted and the local interpolation Gauss factor is nonzero: its character is taken at its actual primitive conductor and is multiplied by nonzero powers of the uniformizer character and of \(7\). The displayed factor \(1-(\phi\nu)(\mathfrak q)/7\) in the BK convention equals one at the ramified place. At all primes of the exact old conductor the central complex character is ramified. Even if a common larger tame modulus is used, at an additional unramified old prime \(\mathfrak l\) the omitted factor \(1-(\phi\nu)^{-1}(\mathfrak l)\) is nonzero, since the complex absolute value of the subtracted term is \(N\mathfrak l^{-1/2}\). The remaining periods are nonzero. Thus the first equality in (2) gives a nonzero specialization of the very power series used in its second equality.

## Interpolation at every weight of the original form

For \(m=6t\) the infinity type of \(\psi_m\) is \((m+1,-m)\), which lies in the range \(k>l\ge0\) of BK Theorem 3.11, with \(k=m+1,l=m\). Its finite old conductor equals that of \(\phi\), and it is unramified at both places over seven as a complex Hecke character. The second equality of (2) therefore interpolates
\[
  L_K(\psi_m^{-1},0)=L_K(\bar\phi^{2m+1},m+1)
                     =L_K(\phi^{2m+1},m+1).                        \tag{3}
\]
Indeed \(\psi_m^{-1}=\bar\phi^{\,2m+1}{\mathcal N}^{-(m+1)}\), and \(c\) permutes ideals with their norms. With the fixed assignment of the two primes the two explicit interpolation Euler factors are
\[
        (1-\psi_m(\mathfrak q)/7)\,
        (1-\psi_m^{-1}(\bar{\mathfrak q})).
\]
The second is the removed Euler factor in \(L_{\mathfrak f\bar{\mathfrak q}}\) in the statement of BK; the Gauss sum is one. Each subtracted complex number has absolute value \(7^{-1/2}\): \(\psi_m\) has weight one independently of \(m\). Any extra old Euler factor is nonzero by the identical absolute value argument at its norm. The factorial \(m!\), the CM periods, and the nonzero power of \(2\pi/\sqrt3\) in the formula cannot alter vanishing. This is a statement of exact vanishing equivalence, without a bounded-valuation claim on these weight-dependent factors.

Now \(a=h(\gamma)\) is a 7-adic unit of infinite order in \(1+7\mathbf Z_7\). The values \(a^t-1\) for \(t\in\mathbf Z_{\ge0}\) are distinct and lie in the single closed disc \(7\mathbf Z_7\). If \(F_C(T)=\sum a_nT^n\ne0\) has bounded coefficients, \(F_C(7U)\) is a nonzero restricted power series, since \(7^n a_n\to0\). By Strassmann it has only finitely many zeros on \(\mathbf Z_7\). This works as well over the completion of the maximal unramified coefficient field and allows arbitrary multiplicity at the origin. Hence only finitely many \(m\in6\mathbf Z_{\ge0}\) give a zero in (3). Taking the union of the two finite exceptional sets and substituting \(m=p+1\), a multiple of six for both progressions, proves (1).

There is also a simultaneous fixed-seven depth statement. Choose \(t_0\in\mathbf Z_{\ge0}\) outside these finitely many exceptions, with \(6t_0-1\) prime to seven. By continuity, the valuations of the two nonzero values \(F_C(a^{t_0}-1)\) stay constant on \(t\equiv t_0\bmod 7^b\) for a sufficiently large fixed \(b\); here \(a\) can be taken separately for the two curves. Chinese remaindering \(p\equiv6t_0-1\bmod7^b\) with either \(p\equiv11,17\bmod24\) gives an invertible rational prime progression. On this progression both full Katz-normalized values have fixed finite 7-adic valuations. This describes one and the same auxiliary place for all the weights.

The original usual Selmer criterion concerns the residue at the varying prime \(p\) of the full old projected modular coefficient. Equation (1) removes exact complex zeros of its two high global \(L\)-factors as a possible continuing explanation for vanishing of that residue. It does not evaluate the complete local test-vector pairing or prove a valuation bound at the study prime.
