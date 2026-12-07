# Genuine second differences with the original Heegner height spectrum

Use the fixed $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, the original marked $Y_\ell$ and $V=\ker N$ from [R1225](../results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md). Let $G=\langle\sigma\rangle$ of order $n=\ell+1$ and $\Delta=\sigma-1$. Write $g_r$ for the class of a chosen split prime ideal over $r$, $H_\ell=\widehat h(Y_\ell)$. The [joint height theorem](2026-12-07-native-hecke-height-correlations-in-the-389a1-heegner-orbit.md) gives the limiting spectral measure $\prod_{r\in S}w_r(z_r)\,dz_r$ for each finite set of fixed good split horizontal primes; $dz_r$ is probability Haar measure and the densities are continuous and strictly positive. We construct actual global points in $\Delta^2V$ with the native local properties at issue. These are calibrated comparisons, not assertions that $Y_\ell$ itself belongs to $\Delta^2V$.

## A fixed three-leg morphism

Take $\beta=2+\sqrt{-7}$ of norm $11$, and $h=g_{11}$ in the matching orientation. Set
$$
                      Y_\ell^\circ=(h-1)^2Y_\ell .
$$
This is the value of the fixed morphism $\varphi_{121}-2\varphi_{11}+\varphi_1$ on $X_0(389\cdot121)$ at the genuine horizontal chain for that ideal, where the subscript specifies the degree of the initial quotient. Since $h=\sigma^d$, $(h-1)^2=\Delta^2(1+\cdots+\sigma^{d-1})^2$ for $0\le d<n$, with the sum zero for $d=0$. This gives an **integral global division in the norm-zero lattice**, before and after any subgroup trace. For every large odd $p^a\parallel n$, the actual point $D_2Y_\ell^\circ$ is in $p^aE(K[\ell])$ by R1225(1), whose group-ring proof applies to any point of $V$, and the uniform absence of $p$-torsion.

In the normalized disk of the [CM Taylor theorem](2026-12-07-cofinite-cm-taylor-nonvanishing-and-the-varying-divisors-of-the-389a1-orbit.md) the new coefficients in the elliptic logarithm are exactly
$$
                         c_j(u^j-1)^2,\qquad u=\bar\beta/\beta
\tag{1}
$$
(up to replacing $u$ by $u^{-1}$ for the opposite orientation). Indeed the horizontal self-isogeny scales the disk coordinate by $u$, and the formal target logarithm is additive. The ratio $u$ has infinite order, by its valuations above $11$. Thus the cofinite nonvanishing persists, with the same set of characteristic-zero zero coefficients and the same $O(j\log(2j))$ height bound.

On the fixed-progression large-factor supply of [R149](../results/R149-finite-family-splitting-and-large-prime-factors.md) one can simultaneously ensure the following for $\gg X/\log X$ original inert primes $\ell\le X$: $n=mp$ with $p>X^{0.667}$, $p\nmid m$, and the genuine $C_m$-trace of $Y_\ell^\circ$ has normalized moving-place valuation $1/p$ and every exact-order $p$ character occurs. To force $m$ past all finitely many exceptional Taylor indices, enlarge the fixed modulus $28$ to a fixed multiple $B$ beyond those indices and impose $\ell\equiv-1\bmod B$; then $B\mid m$ for large $p$. As in the Taylor theorem, discard $\ell\le X/(\log X)^2$ and its exceptional primes for exponent $0.34$. Also omit the primes where $u^j=1\bmod\ell$ for some $1\le j\le\ell^{0.34}$. On a dyadic interval the log-product of the nonzero numerator norms is $O(X^{0.68})$, so this costs $o(X/\log X)$. In particular (1) has a unit at $j=m$. The tame trace kills the lower powers of the disk coordinate, and its first nonzero term has exponent $m$ and multiplier of order $p$. The same formal-torsion and cyclotomic argument in the Taylor theorem applies; alternatively the displayed trace is $(h-1)^2$ times the native trace, which already has every primitive $p$ component and on which $h$ acts with order $p$. The comparison therefore includes the full cofactor trace and actual $p$-division of the second derivative.

For each finite set of marks, including $11$, the height measure of $Y_\ell^\circ$ relative to $H_\ell$ is asymptotically $|z_{11}-1|^4$ times the native joint probability measure. This follows directly by applying the group-ring operator to the orthogonal character decomposition. Integrating out $11$ gives a fixed positive scalar, which cancels upon normalizing by $\widehat h(Y_\ell^\circ)$. Thus every joint limiting measure omitting $11$, including **the entire native $g_2$ spectrum with $w_2(1)=1/15$**, is unchanged.

## The actual order-$p$ Lucas cycles

There is also a comparison preserving every *fixed* finite joint spectrum in the limit, including the mark used for the difference. Use the [Lucas supply](2026-12-07-the-fixed-horizontal-second-heegner-mark-before-the-prime-to-p-trace.md): $p\to\infty$, $\ell$ inert, and $g=g_2$ has exact order $p$ on the **whole** ring class orbit. Choose one such $\ell$ for each of the supplied $p$. These $\ell$ necessarily go to infinity. Let $\mu_\ell(\chi)=\|e_\chi Y_\ell\|^2/H_\ell$ and $s_\ell(z)=\sum_{\chi(g)=z}\mu_\ell(\chi)$ for $z^p=1$. Weak convergence to the continuous native $g_2$-measure implies $\max_z s_\ell(z)=o(1)$: a subsequence of atoms of mass bounded below would accumulate at an atom of the limit.

For a fixed element $v$ built out of any finite list of the fixed split horizontal marks, set
$$
 A_v(j)=\sum_{\chi}\mu_\ell(\chi)\chi(v)\chi(g)^j .
$$
Finite Fourier orthogonality gives, for $d=\pm1,\pm2$ and $p>2$,
$$
 \frac1p\sum_{k\bmod p}|A_v(dk)|^2
 =\sum_{z^p=1}\left|\sum_{\chi(g)=z}\mu_\ell(\chi)\chi(v)\right|^2
 \le\max_z s_\ell(z)=o(1).
\tag{2}
$$
There is one choice $1\le k_\ell<p$ on each orbit making these correlations $o(1)$ simultaneously for each fixed $v,d$. For example enumerate the countable list of $v$ and impose its first $M_\ell$ constraints with error bound $(\max s_\ell)^{1/8}$, where $M_\ell\to\infty$ slowly enough. Chebyshev's inequality and (2) give fewer than half of the residues as exceptions for large $\ell$.

Now put $Y_\ell^\star=(g^{k_\ell}-1)^2Y_\ell$. The expansion $|z^{k_\ell}-1|^4=6-4(z^{k_\ell}+z^{-k_\ell})+(z^{2k_\ell}+z^{-2k_\ell})$ and (2) show that $\widehat h(Y_\ell^\star)/H_\ell\to6$ and that all of its normalized joint horizontal measures converge to exactly the original measures. For every $\ell$ its global second-difference quotient is nevertheless zero, already by
$$
             Y_\ell^\star=(g-1)^2 X_\ell,\qquad
             X_\ell=(1+g+\cdots+g^{k_\ell-1})^2Y_\ell\in V.
\tag{3}
$$
The first moving-place Taylor coefficient is still a unit for every large such $\ell$: the native leading coefficient is a unit and the tame multiplier of $g^{k_\ell}$ has exact order $p$. In characteristic zero the source germ has coefficients $c_j(u_2^{k_\ell j}-1)^2$ with $u_2=\bar\alpha_0/\alpha_0$ of infinite order. This gives cofinite characteristic-zero Taylor support on every one of these germs. No uniform height estimate for this moving collection of coefficients is being used. After the true prime-to-$p$ trace, each character of exact order $p^a$, $p^a\parallel n$, that occurs in the native trace remains present, since its restriction to the order-$p$ subgroup is faithful. The Lucas selection alone does not bound the size of that trace cofactor.

The inverse in (3) is a genuine global point with $\widehat h(X_\ell)/\widehat h(Y_\ell^\star)\to\infty$. On $z\ne1$ its height contribution is the spectral mass of $Y_\ell^\star$ times $|z-1|^{-4}$; the $g$-fixed part of $X_\ell$ can only increase its height. Integrate continuous nonnegative cutoffs supported off $1$ and bounded above by $|z-1|^{-4}$, pass first to the limiting joint height law and then increase the cutoffs. The resulting integral diverges because $w_2(1)>0$. Thus large inverse heights forced by the low frequencies occur on an explicit globally divisible source.

## What all the fixed marks distinguish

For a fixed nonzero Laurent polynomial $P$ in finitely many $g_r$, the normalized joint measure of $P(g_r)Y_\ell$ equals the native limiting measure for those same marks only if $P$ is a scalar times a monomial. Indeed its Radon–Nikodym density is $|P(z_r)|^2$ divided by its integral. The native density is strictly positive on the whole torus, so $|P|$ would have to be constant there. If the support of $P$ has two or more elements, choose an integral linear functional having unique and distinct maximum and minimum on the support. The Fourier coefficient of $|P|^2$ at their difference is the product of their two nonzero extreme coefficients, one conjugated. This contradicts constancy.

In particular no fixed rational morphism from a split horizontal chain $X_0(389d)$ to $E$ supplies the $g_2$-second inverse of the original point for infinitely many inert $\ell$. Here $d$ is fixed, prime to $389$, and is supported on chosen good split primes; enlarge the list of marks by $2$ if needed. Up to a constant and after fixed-denominator multiplication, each such morphism is a linear combination of the original degeneracy maps: the pullback of the target differential lies in the isotypic space of the conductor-$389$ newform, which is spanned at level $389d$ by its degeneracies, by the oldform decomposition and multiplicity one. The coefficients can be taken rational since all these maps and differentials are rational. On the genuine chosen horizontal chain the maps are exactly the associated $g_r$ monomials. The constant drops out under a difference. An inverse would give a fixed nonzero polynomial $Q=(z_2-1)^2P-c$, with nonzero integer $c$, satisfying $Q(g_r)Y_\ell=0$ infinitely often. This contradicts $\widehat h(Q(g_r)Y_\ell)/H_\ell\to\int |Q|^2\prod w_r>0$. Fixed-level oldform inverses are thereby excluded. Integral inverses over the varying ring class fields are not required to arise from such a morphism.

A. O. L. Atkin and J. Lehner, [Hecke operators on $\Gamma_0(m)$](https://doi.org/10.1007/BF01359701), Math. Ann. 185 (1970), 134–160.
