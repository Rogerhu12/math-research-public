# One fixed residue in an algebraic parameter for the ordinary and supersingular Heegner tests

On the fixed old cover of the discriminant-ten Shimura curve take the projected elliptic morphism $\Phi_C$ to $C:y^2=x^3+225$, the CM point $x$ and the compatible marked tangent of the [all-prime test](2026-12-10-the-full-inert-and-split-conductor-one-field-in-one-elliptic-coordinate-and-its-integral-index.md). Let $Z$ denote the projective horizontal coordinate and $G=\log_C(\Phi_C-\Phi_C(x))$ the formal primitive, so $[Z^m]G=H_m$. The following uses the full old torus projection at $3$, including the ramified uniformizer, as in the [fixed progression source](2026-12-10-the-nonzero-angular-differentials-in-every-progression-and-fixed-clean-conjugates-of-the-inert-companion.md). There is a single algebraic local parameter $T$ at $x$, independent of the prime and with $Z=T+O(T^2)$, for which the characteristic-zero series
$$
                  B(T)=G(T)\,Z'(T)
                       \left(\frac1{Z(T)}+\frac1{Z(T)^3}\right)       \tag{1}
$$
is regular at zero. Put $b_i=[T^i]B$. For every sufficiently large prime $p$ at the marked embedding,
$$
        b_{p-1}\text{ is }p\text{-integral},\qquad
        b_{p-1}\equiv H_{1+p-\chi_{-3}(p)}\pmod p.                  \tag{2}
$$
In particular $b_{p-1}$ a unit implies $\mathrm{Sha}(C/\mathbf Q)[p^\infty]=0$. Both $T$ and the characteristic-zero series in (1) are fixed for the full set of study primes. Formula (2) uses only first reductions of coefficients of degrees strictly less than $p$ in the original differential equations. It does not require computing a Frobenius lift modulo $p^2$.

Indeed, take the projective action of $\omega$ and $\delta=\sqrt{-3}$ at the fixed CM point. After shrinking the neat old level by a fixed finite intersection it acts there through a group of order six, since $\delta^2$ is central, and $\omega^3=1$. At the old prime $3$ one uses the eigenvector projected on the full distinguished torus line. The global units give the tangent cubic character, and $\delta/\bar\delta=-1$ gives the additional involution; all good spherical vectors are fixed under the compact action away from $3$. In the uniformizing disk the action on $Z$ is linear through the faithful order-six tangent character. The old projected primitive transforms by the same character, including the minus sign for the involution, as proved in the fixed progression source. The right translations at finite places with their rational left representatives also define this action algebraically on the chosen cover. Project a rational uniformizer onto its tangent-character subspace by the finite average and normalize its derivative on the marked tangent. This gives $T$ over a fixed number field, with integral local expansion and inverse changes of good algebraic parameters away from finitely many primes. In this parameter $Z(T)$ and $G(T)$ only contain powers $1\bmod6$. Moreover $G$ has exact order seven by the [seventh differential](2026-12-10-the-seventh-angular-differential-and-the-primitive-seventh-power-heegner-point-of-the-original-curve.md). It follows that $G Z'/Z$ and $G Z'/Z^3$ are regular, with powers in the two classes zero and four modulo six, respectively.

Here is the coefficient computation, including its denominator bounds. Write $Z=T U(T)$, $U(0)=1$, and let $m=p$ if $p$ splits and $m=p+2$ if $p$ is inert. In characteristic zero, the exact residue for $H_m$ in the algebraic coordinate is
$$
       H_m=\operatorname{Res}_{T=0} G(T) Z'(T)Z(T)^{-(m+1)}\,dT.    \tag{3}
$$
For $m=p+\ell$ with $\ell=0$ or $2$, this is
$$
     [T^{p-1}]\, G(T)\,Z'(T)Z(T)^{-(1+\ell)}\,U(T)^{-p}.
$$
The factor before $U^{-p}$ has order $6-\ell$. Thus $U$ is needed in this expression only through degree $p-7+\ell<p$, and $Z$ only through degree $p-6+\ell<p$. These coefficients are integral. Indeed the rank-two algebraic Gauss–Manin equation in a regular frame in the good algebraic parameter has integral coefficients outside a fixed finite set, and recursive horizontal solution of the system to degree $d$ divides only by the successive integers $1,\ldots,d$. The Hodge line and horizontal initial axes are algebraic, so forming their projective quotient entails only inversion of an integral unit. The same bounds apply when taking $Z'$ in the displayed coefficient.

For $G(T)$, the target parameter $t_C=-x_C/y_C$ of $\Phi_C(T)-\Phi_C(0)$ is an integral algebraic series of order seven. The elliptic logarithm in $t_C$ has integral derivative. To compute $G$ through degree $m$ one therefore divides by indices at most $\lfloor m/7\rfloor<p$ in that logarithm. Hence all the required coefficients of $G$ are integral even when $m=p+2$. In the remaining truncated product $U^{-p}\equiv1\bmod p$ by the characteristic-$p$ power map, since no term of $U^{-p}$ at degree $p$ or higher can contribute. This proves (2): $p-1=0\bmod6$ at a split prime and $p-1=4\bmod6$ at an inert prime, so the two cases in (3) are selected directly by (1). The [primitive Hermite ratio and its reference valuation](2026-12-10-one-primitive-hermite-ratio-at-the-first-weight-above-either-study-prime-and-the-complete-ordinary-horizontal-row.md) then gives the usual primary consequence.

For clarity about the geometry of (1), write $Z=Y_1/Y_0$ for the components of the moving Hodge line in the two horizontal axes, with $Y_0(0)=1$, $Y_1(T)=T+O(T^2)$. Then, writing $\mathcal W=Y_0Y_1'-Y_1Y_0'$,
$$
       B=G\,\mathcal W\,
                          \frac{Y_1^2+Y_0^2}{Y_0Y_1^3}.              \tag{4}
$$
The two periods come from one algebraic Gauss–Manin module and $dG$ is an algebraic differential on the same fixed cover. In particular the denominators in (4) are genuine horizontal periods. The single coefficient in (2) is the constant term selected by the Cartier rule on the truncated germ $B(T)\,dT$ in an algebraic uniformizer. Determining all Cartier coefficients or proving infinitely many nonzero reductions of this constant requires further information.

The explicit [thirteenth angular coefficient](2026-12-10-the-thirteenth-angular-differential-of-the-original-heegner-map-and-the-two-smallest-rotation-types.md) also fixes the second separation index in the conductor-one field calculation: the powers allowed here are $1\bmod6$, the coefficient at seven is nonzero and the next one, at thirteen, is nonzero. Thus for the full old orientation the number $M$ there is exactly thirteen. The discriminant exponent of the order generated by the one elliptic coordinate is $7(e-g)+13(g-1)$, with $e=p-\chi_{-3}(p)$ and $g=\gcd(7,e)$.
