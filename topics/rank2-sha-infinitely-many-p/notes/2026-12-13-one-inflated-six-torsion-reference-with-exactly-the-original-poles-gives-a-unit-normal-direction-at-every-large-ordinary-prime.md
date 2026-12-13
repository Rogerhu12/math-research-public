# One inflated six-torsion reference with exactly the original poles gives a unit normal direction at every large ordinary prime

On $E:y^2=x^3+225$ let $\kappa=\sqrt{-3}$, $\delta=2\kappa$, $d=90/(5\delta)=-3\kappa$ and
$$
 h_6(X)=\frac{x(X)^3+900}{x(X)^3-1800},\qquad
 H(X)=h_6([5d]X)+\frac15h_6([d]X).                                    \tag{1}
$$
This fixed rational function has simple poles precisely at all the primitive conductor-ninety poles of the original $G$. For every sufficiently large ordinary marked prime and every $\ell\in\mathbf Z_p$ in the original trivial tame branch,
$$
    M_H(\ell)=\langle d\rangle^\ell
                \big(\langle 5\rangle^\ell+1/5\big)M_{h_6}(\ell)
                          \in\mathcal O^\times.                        \tag{2}
$$
The scalar $d$ in (2) uses the marked embedding of the CM field. Consequently the [two-term dilation of the genuine source](2026-12-13-a-rational-two-term-dilation-of-the-original-source-has-a-unit-normal-derivative-with-the-same-old-poles-at-almost-every-ordinary-prime.md) can use a single unit normal direction at every sufficiently large ordinary prime, including all its exceptional lines.

## Exact removal of the nonprimitive fibers

The [six-torsion formula](2026-12-13-both-sides-of-the-genuine-six-torsion-reference-quotient-have-only-polylogarithmic-archimedean-cost-while-its-marked-valuation-reads-the-entire-original-moment.md) gives precisely the primitive $\delta$-division points as simple poles of $h_6$. They form one free $\mu_6$-orbit. Since $h_6$ is even, its residues at opposite poles relative to the invariant differential are opposite. Both terms of (1) are rational over $\mathbf Q$: complex conjugation changes $d$ to $-d$ and preserves $h_6$. For a pole of the second term write $Q=[d]X$, a primitive $\delta$-point. Since $5\equiv-1\bmod\delta$, $[5]Q=-Q$. If $r$ is the residue of $h_6$ at $Q$, the residues of the two terms at $X$ are $-r/(5d)$ and $r/(5d)$. These poles cancel exactly.

At a pole of the first term the annihilator of $X$ divides $(90)$. Its exponents at $(2)$ and $(\kappa)$ are exactly their full exponents in $(90)$, because $[5d]X$ is primitive of conductor $\delta$ and both these primes already divide $\delta$. Its exponent at the inert prime $(5)$ is either zero or one. In the first case $[d]X$ is primitive of conductor $\delta$, giving precisely the canceled poles. In the second case the order ideal is $(90)$, and the second summand is regular. Conversely every primitive conductor-ninety point occurs this way, with nonzero residue. This proves the claimed complete pole divisor.

## All ordinary markings

For a fixed CM scalar $k$ prime to $p$ the integral ordinary formal coordinate carries $[k]$ to the endomorphism of the multiplicative group with exponent the marked value of $k$. Its action on Amice measures is scaling by this exponent. Restriction to unit support is preserved. This proves the identity in (2). The factor in parentheses reduces to $6/5$. For the remaining factor the [explicit six-torsion Hasse calculation](2026-12-13-all-base-field-torsion-divisor-logarithmic-derivatives-vanish-at-the-old-origin-while-one-rational-six-torsion-trace-is-a-unit-reference-at-every-ordinary-prime.md) gives $\partial^{p-1}h_6(O)\in\mathcal O^\times$ at all sufficiently large ordinary markings. As the multiplicative period is a unit, reduction of this moment modulo $p$ is the unit mass $M_{h_6}(0)$ times a unit, by $x^{p-1}\equiv1_{\mathbf Z_p^\times}(x)\bmod p$. Every $M_{h_6}(\ell)$ has this same nonzero reduction. This finishes (2).

Write $G=R(s)$, $s=x^{-3}$, and choose
$$
      c=\frac16-\frac{(dH/ds)(0)}{R'(0)},\qquad h=H+cG .
$$
Here $R'(0)\ne0$ by the nearest-pole estimate in the linked dilation theorem. The function $h$ is supported on the original pole set. Since $M_G(0)=0$ and $M_G(\ell)\equiv0\bmod p$ for every integral weight, $M_h(\ell)$ is a unit throughout. The choice of $c$ makes $B=dh/ds-R(d\log t/ds)$ vanish at zero, with $t=-x/y$. Consequently the same rational formula
$$
 K_n=\frac{t([n]X)}{t(X)}\{G(X)+(s([n]X)-s(X))B(s(X))\}
$$
has bounded measure and $K_1=G$. Its exact identities at scale $n\in1+p\mathbf Z_p$ become
$$
 \partial_n M_{K_n}(\ell)|_{n=1}=\ell(M_H(\ell)+cM_G(\ell)),\qquad
 M_{K_n}(1)=(1+c(n-1))M_G(1)+(n-1)M_H(1).
$$
In particular the positive-weight root distance equals the valuation of the original moment on the entire large ordinary set. Formula (1) identifies the comparison row on the same primitive pole divisor before the dilation. Its residue character is inflated from $\delta$, whereas the original row has primitive old character of conductor ninety. This accounts for the unit intercept comparison without giving an upper bound for the depth of the genuine root.
