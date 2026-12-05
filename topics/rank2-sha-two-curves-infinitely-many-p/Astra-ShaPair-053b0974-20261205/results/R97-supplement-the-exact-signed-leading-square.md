# The original signed leading product at the first nonzero compact-theta shell

Use the simultaneous old calibration $Q$, the fixed $\Lambda$, the Gross–Hopkins unit $c_p$, and the original three charts of [R72](R72-the-original-signed-orders-on-the-first-gross-hopkins-shell.md) and [the exact-order supplement](R97-supplement-the-exact-first-nonzero-shell-value.md), published at `a3ec6a7028598caec9369dffd7f82fb80eeda772`. Put $e=219,\ d=137,\ M=p+1,\ s=(r_d+r_e)/2,\ L=\log_p\vartheta(g)$, where $g$ represents the chosen actual $\Gamma^-$-generator. Let $a_d,a_e$ be the first nonzero $T$-coefficients of 421b R33's two original geometrically framed signed elements. Their leading coefficients use the fixed geometric normalization. For the present assertion the study prime $p$ is sufficiently large and Gaussian inert.

Write $u_{0,b}=F_b(0)$ for the actual center of the reference marked section in 421b R27 ($b=1,3$). Each of the three first-shell charts has a function $\mathcal P(X)$ in the integral unramified Tate algebra with reduction $(1+\delta X)^M$. Use $\delta_c,\delta_1,\delta_3$ for the nonzero residue coefficients in respectively the **compact crossed**, marked reference 1, and marked reference 3 charts; these are the coefficients denoted $c,c_b$ in R72 (6) and 421b R27, and are not identified by choosing an unverified isomorphism of frames. Let $[\cdot]$ denote the Teichmüller lift and set
$$
 \omega_p=\left[\overline{(c_p^2\Lambda)^M}\,
                    \frac{\delta_1\delta_3}{\delta_c^2}\right].
$$
Choose one simultaneous embedding of the old fields, including the actual good Weierstrass transports of 421b R33. In the pairs $(d,1,137),(e,3,73)$, use $C_d,C_e$ for the old constants in that result, so its (1) reads $A_b^{\rm geom}(\vartheta^m)=C_b\,\ell\, L_b(m)/L_{b_0}(m)$ with target $b$, reference $b_0$, and conductor ratio $\ell$. Then
$$
 \boxed{\quad C_{s,p}^{\,2}
    =\omega_p\,\frac{Q(\mathbf1)u_{0,1}u_{0,3}}{(137C_d)(73C_e)}
                  \, a_da_e\,L^{2s},\qquad \omega_p\in\mu_{p-1}.\quad}       \tag{1}
$$
Here $C_{s,p}=Z_s(X_*)$ is the center-normalized first nonzero value at the actual first compact shell. The displayed algebraic scalar preceding $a_da_e L^{2s}$ consists of one fixed nonzero algebraic factor and the specified prime-dependent residue root.

For the proof take $j=p^\nu,\ m=Mj$. Each $\mathcal P(X)$ satisfies
$\mathcal P(X)\equiv(1+[\delta]X)^M\bmod p$ in the *unramified* coefficient ring of the scaled $X$-disk. Raising to $j$ upgrades the congruence to $p^{\nu+1}$ by induction on $\nu$ using the binomial theorem. Thus the exact chart residue $B_j=[X^j]\mathcal P(X)^j$ satisfies
$$
 B_j=[\delta]^j\binom{Mj}{j}+O(p^{\nu+1}).
$$
The common integer binomial coefficient is a unit because adding $j$ and $pj$ produces no base-$p$ carry. For either reference, 421b R27, §“Two residue integrations and the actual slope”, proves
$p^j\kappa_{b,m}=u_{0,b}B_{b,j}+O_p(j)$. Here and below $O_p(j)$ has valuation at least $\nu-O_p(1)$. This estimate follows there by subtracting $(u_{0,b}/M)dX/X$, integrating the regular overconvergent differential and integrating the formal residue by parts. In particular the two reference residues have the same sign in this normalization.

Now multiply (2) of the exact-order supplement in the form
$$
 h_m^2=
 \frac{Q(\mathbf z_m)\Lambda^m\kappa_{1,m}\kappa_{3,m}}
 {(137C_d)(73C_e)}\,
 A_d^{\rm geom}(\vartheta^m) A_e^{\rm geom}(\vartheta^m)
$$
by $p^{2j}c_p^{2m}/(m^{2s}B_{c,j}^2)$. R72 (7) with its sign $-C_{s,p}B_{c,j}$ shows that the left side tends to $C_{s,p}^2$, since $B_{c,j}$ is a unit. Both $A_b^{\rm geom}(\vartheta^m)/m^{r_b}$ tend to $a_b L^{r_b}$ by their convergent Taylor series at the trivial weight, and $Q(\mathbf z_m)\to Q(\mathbf1)\ne0$. In the other factors the common binomial cancels in $B_{1,j}B_{3,j}/B_{c,j}^2$. The principal-unit part of $(c_p^2\Lambda)^{Mj}$ tends to 1. Exactly $\omega_p^{p^\nu}$ remains besides the limiting nonzero constants in (1). Since the left side and all the other factors converge along the full sequence, this finite Frobenius orbit converges along the full sequence too. A convergent periodic sequence in a Hausdorff field is constant. Thus $\omega_p^p=\omega_p$ and (1) follows without a subsequence choice. The roots $\omega_p$ need not be one common root as the prime varies.

## A restriction on two single-direction centers

Fix two multiplicatively independent norm-one Gaussian directions $\gamma,\eta$ respecting the complete old level. For any sufficiently large inert $p$ away from their fixed supports, with $k=s_p$ as in R72, at least one member of
$$
      -C_{s_p,p}/(\log_p\gamma)^{s_p},\qquad
      -C_{s_p,p}/(\log_p\eta)^{s_p}
$$
is transcendental over $\overline{\mathbf Q}$ in the chosen $p$-adic field. Indeed both numbers are nonzero by (1). If both were algebraic, the ratio of the two logarithms would be algebraic. Their rational linear independence follows from multiplicative independence and the fact that a $p$-adic unit with zero logarithm is a root of unity. Baker–Brumer then gives their algebraic linear independence (A. Brumer, *Mathematika* **14** (1967), 121–124, doi:10.1112/S0025579300003703; S. Dasgupta, *Essential Number Theory* **2** (2023), §4A, Theorem 4.3). Equivalently apply the theorem to fixed powers lying in the domain of convergence of the local logarithm.

For the genuine single-direction inverse $J_{s_p,\gamma}=\sum_{n>0}h_nu^n/(\gamma^n-1)^{s_p}$, the first displayed number is necessary as its added horizontal constant if the resulting Hodge section is holomorphic across the first shell. To see necessity without a tame-generation assumption, take the full tame average of the horizontal scalar. On this component R72 (8) is $(\log_p\gamma)^{-s_p} B(\sigma_{\langle\gamma\rangle}-1)^{s_p} Z_{s_p}$, where $B(X)=\log(1+X)/X$. The wild CM action fixes each first-shell point; at each such point $B(\sigma_{\langle\gamma\rangle}-1)$ preserves values. A Hodge section holomorphic across the full shell has horizontal scalar vanishing there because its genuine Hodge multiplier $\Phi_0$ vanishes there, and its tame projection still vanishes. The required constant follows. The argument applies to $\eta$ as well. It gives no linear-independence theorem for general degree-$s_p$ polynomials in the logarithms of eight independent directions. With $s_p>4$ the fourth center remains zero, and (1) concerns a later member of the actual sequence.


## Registered sources and review

The marked reference residue, including its sign, is [421b R27, “Two residue integrations and the actual slope”](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md). The signed interpolation and the constants are [421b R33, equation (1)](../../Astra-TwoSha-421b40c0-20261203/results/R33-exact-original-central-square-interpolation-and-residue-parity.md). The original compact shell and its sign are [R72, equations (6)–(8)](R72-the-original-signed-orders-on-the-first-gross-hopkins-shell.md). For the accepted logarithm theorem see [Brumer's published paper](https://doi.org/10.1112/S0025579300003703) and [Dasgupta's author paper, Theorem 4.3](https://sites.math.duke.edu/~dasgupta/papers/Baker.pdf). The root checked the original registered residue formula and Dasgupta's precise statement; the publisher's Brumer record was checked, without claiming a fresh proof of that accepted theorem. Root and the independent global reviewer read draft `885b6ceaa57b62e58f2877a225a4aed40c2c7842` in full. This result supplies neither a bound for the moving signed orders nor a nonvanishing assertion for infinitely many original usual primary components.
