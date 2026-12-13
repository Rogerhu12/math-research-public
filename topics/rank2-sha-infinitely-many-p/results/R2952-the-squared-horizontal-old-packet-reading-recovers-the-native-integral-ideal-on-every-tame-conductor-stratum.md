# R2952 — The squared horizontal old-packet reading recovers the native integral ideal on every tame conductor stratum

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-squared-horizontal-old-packet-reading-recovers-the-native-integral-ideal-on-every-tame-conductor-stratum.md)。以下保留全部证明正文。

# The squared horizontal old-packet reading recovers the native integral ideal on every tame conductor stratum

Keep $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$, the cubic character $\Omega$ of $K=\mathbf Q(\sqrt{-3})$, and the fixed oriented definite tests of R2684, R2944 and R2948. Let $p$ be a sufficiently large split study prime with
$$
 a_p(B)\not\equiv\pm1,\qquad a_p(A),a_p(C)\not\equiv1\pmod p .
$$
These conditions keep relative density one of split primes. Let $\Sigma$ be any finite set of good primes split in $K$, congruent to one modulo $p$, regular for $A,C$, and with distinct residual roots for $B$. Put $n_q=p^{b_q}\mid q-1$, $\Delta=\prod C_{n_q}$, and $R=O[\Delta]$ for a finite coefficient DVR with the old data. Write $[2]$ for the automorphism of the group ring induced by squaring every angle.

Choose the R2948 integral rank-one refinement using at each letter the first inducing slot carrying the inverse of the moving angular character. Use old test vectors on a simultaneous sign space for the old rational torus normalizer, as in R2684. Take a generator $v$ over $R$. Write $H_\Sigma\in R$ for its integral horizontal toric reading, with the fixed old torus volume removed, oriented so that $H_\Sigma(\eta)$ is the $\Omega\eta$ period of $N_{\eta^{-1}}v$. Thus it uses one representative per fixed old torus coset and the Fourier sums of the genuine integral generator. Write $T_\Sigma$ for the bounded downward Brandt table of R2684 with its original Artin labeling. Then, on the full integral ring including every partial conductor,
$$
                  (H_\Sigma^2)=\big(([2]T_\Sigma)^2\big)
                       =\big(([2]\operatorname{Pf}N_\Sigma)^2\big).        \tag{1}
$$
Here $N_\Sigma$ is the usual alternating Selmer presentation for the rank-two target. The chosen generator changes the horizontal reading by a ring unit, including the possible inversion in the diamond convention. We give the conductor corrections and the fixed nonzero calibration; no assertion of a nonzero original first coefficient is used.

## Rational reversal within the refinement

Let $j$ be the rational quaternion normalizer in R2684; it induces conjugation on $K$, has central square, is a unit at all good unmarked vertices and stabilizes the old compact data. At each marked split $q$, $j$ is antidiagonal with unit off-diagonal entries in the torus-adapted basis. Multiply on the right by a torus idele $t_\Sigma$, equal to $\operatorname{diag}(q,1)$ at each such place and one elsewhere, so that $j t_\Sigma$ is the Iwahori Atkin-Lehner element up to compact diagonal units. Write $J$ for right translation by $j t_\Sigma$. It normalizes the ratio kernels, interchanges a compact diamond with its inverse, and conjugates $U_q$ to its adjoint: inversion of the double coset of $\operatorname{diag}(q,1)$ gives that of $\operatorname{diag}(1,q)$ modulo the center. It preserves the good localization. Choose the old line projector self-adjoint and $j$-stable. This can be arranged on the original rational old multiplicity space with its positive definite rational mass pairing, using the original fixed $j$-sign vector and the old Hecke construction of R2948. If old tensors are used, choose the factors on the stable sign spaces and their duals compatibly, or work on the full fixed old multiplicity space with the one rational sign vector. The old local representations at nonsplit places stay the same. Spherical projection at extra good split old refinements is invariant under the chosen local $j$. Consequently $J$ takes the rank-one summand onto its exact adjoint summand. In particular
$$
                   u=B(v,Jv)\in R^\times
$$
for the unscaled group-ring pairing of R2948. Its specializations give the counting pairing divided by $|\Delta|$.

Write $\chi=\Omega\eta$. Rational left invariance, $x j=jx^{-1}$ modulo the center, and the substitution $y=x^{-1}t_\Sigma$ give
$$
             \mathcal P_{\chi^{-1}}(J\phi)=\chi(t_\Sigma)^{-1}
                                                   \mathcal P_{\chi}(\phi).
$$
Also $J N_{\eta^{-1}}=N_\eta J$. Thus the bilinear pair in the global formula evaluated with $w=Jv$ gives one square, up to the single group element and the old root of unity $\chi(t_\Sigma)^{-1}$. This is an identity of actual torus evaluations. It does not rely on coefficient-field conjugation preserving the chosen $p$-adic place.

## The missing-letter stabilization

At a marked $q$ where $\eta$ is unramified on units, put $z=\chi_q(\operatorname{diag}(q,1))$ and let $\alpha,\beta$ be the arithmetic inducing roots for $\pi_\eta$, $\alpha$ the one selected by the refinement. Then $\alpha\beta=q$. In particular $\alpha$ has the inverse moving character in its first inducing factor. Choose spherical $f_0$ and put $f_1=\pi(\operatorname{diag}(q,1)^{-1})f_0$. In the two-vertex basis,
$$
 U_q f_0=(\alpha+\beta)f_0-f_1,\qquad U_q f_1=q f_0,\qquad
 v_\alpha=f_0-\alpha^{-1}f_1.
$$
The first identity is the $q+1$ spherical neighbors with the opposite neighbor removed; the second follows directly from the $q$ upper-unipotent cosets. The local $J$ exchanges $f_0,f_1$. Their normalized invariant bilinear pairing has both diagonal entries one and off-diagonal entry $(\alpha+\beta)/(q+1)$, by the spherical adjacency operator. Hence
$$
        b_{\rm loc}(v_\alpha,Jv_\alpha)
              =\frac{(\alpha-\beta)(\alpha^2-1)}{\alpha^2(q+1)}.
$$
All factors in this denominator and numerator are $p$-units: $q=1\bmod p$, and its two residual roots are distinct. On the toric functional with weight $\chi$ the two-vertex ratio is $z$, and with weight $\chi^{-1}$ it is $z^{-1}$. Starting with normalized spherical factor one, the two toric multipliers for $v_\alpha,Jv_\alpha$ have product $z^{-1}(1-z/\alpha)^2$. Divide by the preceding local pairing. Relative to the normalized full-support factor $1+q^{-1}$ in R2948, the correction at a missing letter is exactly
$$
         D_q=\frac{q(\alpha-z)^2}{z(\alpha-\beta)(\alpha^2-1)}.            \tag{2}
$$
In the lower group ring the same symbols are elements: use the marked Frobenius at $q$ lifted with trivial own coordinate. The finite twists in $\alpha,\beta,z$ are group elements, with inverse exponents in $\alpha$ and $z$. Missing-letter specializations give their actual unramified uniformizer values. Regularity makes $\alpha-z$ a unit by the $A$ Euler factor below. The adelic pairing contributes $u(\eta)\prod(q+1)^{-1}$ times the fixed old volume at every stratum, by R2948. Thus the $q^{-1}$ in that note continues to apply, multiplied by (2) for each missing letter.

## Integral critical arrays and the adjoint unit

Use the integral Katz measure on the ray class group of fixed tame modulus enlarged by $\Sigma$, before specialization in its finite part. References are Hida and Tilouine, *Anti-cyclotomic Katz p-adic L-functions and congruence modules*, Theorem 5.1, equation (5.6a) (the integral measure and the imprimitive finite Euler factors in the positive-weight range), and Bertolini, Darmon and Prasanna, *p-adic Rankin L-series and rational points on CM elliptic curves*, Theorem 3.1 (the imaginary-quadratic fixed-period normalization). Work temporarily over the completed unramified coefficient ring containing the unit $p$-adic CM period. Twisting the measure by a fixed integral $p$-adic avatar and pushing to the finite ring class quotient gives an integral group-ring element. Substituting a power of a finite angle is a group-ring operation prior to evaluation.

For a CM character $\nu$ of type $(k,0)$, $k=1,2$, the interpolation at a finite angle $\theta$ uses $L((\nu\theta)^{-1},0)=L(\nu\theta,k)$ in our cases. Indeed $\nu^c=N^k/\nu$, $\theta^c=\theta^{-1}$, and one may conjugate the ideals in the series. The algebraic complex normalization uses one fixed CM period to power $k$ and the fixed weight constants. Use $\nu=\psi_A,\psi_C,\psi_B^2$ with angles respectively $\eta^2,\eta^{-2},\eta^2$. Write their fixed-period primitive values as $\mathcal L_A(\eta^2),\mathcal L_C(\eta^{-2}),\mathcal L_D(\eta^2)$. The last is the varying part of the adjoint, since
$$
           L(1,\operatorname{Ad}\pi_\eta)
                     =L(1,\chi_K)\,L(\psi_B^2\eta^2,2).
$$
This follows by taking the trace-zero endomorphisms of the induced two-dimensional representation.

For precision at $p$, choose the CM type so that $\psi(\mathfrak p)$ is the nonunit and let $a=\psi(\bar{\mathfrak p})$ be the unit root. For the weight-one inducing character, the two Katz interpolation factors are $(1-y/a)^2$, where $y$ is the value of the corresponding moving angle at $\mathfrak p$. For $\psi_B^2$ they are $(1-py/a^2)(1-y/a^2)$. These follow from $(1-\nu\theta(\mathfrak p)/p)(1-(\nu\theta)^{-1}(\bar{\mathfrak p}))$. All are units of the group ring by the hypotheses at $p$. The $p$-adic period is a unit. Fixed extra deletions in the tame base modulus give fixed nonzero factors: the moving characters are trivial at $2,3,5$. Divide these factors and the $p$-interpolation factors out integrally. The remaining arrays $F_A,F_C,F_D$ interpolate the displayed primitive algebraic values times the fresh deleted Euler factors precisely at the letters on which the twist is unramified. Ramified finite characters have no fresh finite Euler factor there. Equivalently this uses the imprimitive form of the integral Katz measure; in the notation of Hida and Tilouine one can use the positive-weight formula (5.6a) of their Theorem 5.1 on the full ray group, or de Shalit's imaginary-quadratic elliptic-unit measure in the interpolation convention of the cited Theorem 3.1. Use the same good CM differential for all tame moduli. The source formulas are available in [Hida–Tilouine](https://www.numdam.org/item/10.24033/asens.1671.pdf) and [Bertolini–Darmon–Prasanna](https://msp.org/pjm/2012/260-2/pjm-v260-n2-p02-s.pdf).

The augmentations of $F_C,F_D$ are units for all sufficiently large $p$ as above. Their undeleted values are fixed nonzero algebraic numbers after period normalization; for $C$ this is the original rank-zero value, and for $D$ it follows from nonvanishing of the adjoint at one (or its Petersson formula). The $C$ deletions are units by regularity. At a missing letter the $D$ and $A$ deletions in our orientation are respectively
$$
 E_D=(1-\alpha/(q\beta))(1-\beta/(q\alpha)),\qquad
 E_A=(1-\beta z/q)(1-\alpha/(qz)).
$$
For $E_D$ use $\alpha\beta=q$; the underlying weight-two CM Euler roots at $s=2$ are $\alpha^2/q^2,\beta^2/q^2$. The two unramified products in $C$ have roots $\alpha z,\beta/z$, leaving $\beta z,\alpha/z$ in $A$. Thus $E_D$ is a unit by the nonscalar hypothesis, and $E_A$ by regularity. Unit augmentation implies unit in the entire local group ring. Finally, the exclusions at $p$ discard only $O(\sqrt X)$ split primes up to $X$: by Hasse, for sufficiently large $p$, the exceptional trace is the bounded integer $1$ or $-1$, and $4p=t^2+3m^2$ for the corresponding CM Frobenius and trace $t$.

## Gluing all conductors

Put $V_q=D_q E_D/E_A$ in the lower ring. Modulo $q-1$ substitute $\beta=\alpha^{-1}$. The three expressions become
$$
 D_q=\frac{\alpha(\alpha-z)^2}{z(\alpha^2-1)^2},\qquad
 E_D=-\frac{(\alpha^2-1)^2}{\alpha^2},\qquad
 E_A=-\frac{(\alpha-z)^2}{\alpha z}.
$$
In particular $V_q\equiv1\bmod(q-1)$ integrally. With $N_q=\sum_{g\in C_{n_q}}g$, lift the lower expression using trivial own coordinate and put
$$
                    \mathcal V_q=1+N_q(V_q-1)/n_q\in R^\times .
$$
This is integral because $n_q\mid q-1$, and is a unit by augmentation. It specializes to $V_q$ at the missing letter and one otherwise, also in the presence of any other missing letters. Thus the exact bilinear formula and the reversal identify $H_\Sigma^2$ with $F_A/F_D$ times an integral unit: the varying factors are $u$, a torus translate, roots of unity, $\prod q^{-1}$ and $\prod\mathcal V_q$. The remaining fixed scalar is a unit outside a fixed finite set of $p$. To check algebraicity of this scalar, divide the period by the fixed old torus volume as stipulated, and calibrate (1) of R2948 at one algebraic nonzero full-support example. The short-conductor split pairs in the R2684 calibration give nonzero native central value for all primitive characters, with $q\le X$ and $p>X^{.67}$ for $\gg X/\log X$ pairs. The excluded equality of residual roots would require $a_q(B)=\pm2$ for large $X$ by Hasse, accounting for $O(\sqrt X)$ primes $q$ by the CM norm equation; each such $q$ has at most one such $p$. Thus a nonscalar example exists. This single calibration need not have the study splitting type later used for Katz. Its two algebraic torus readings, nonzero normalized CM values and algebraic local factors give a fixed nonzero algebraic scalar. Its exceptional denominators and prime divisors are finite.

For clarity one can compare with the downward table directly in the same Katz normalization. On full support, the squared absolute value for $[2]T_\Sigma$ is the fixed nonzero old multiple of $\prod q$ times $\mathcal L_A(\eta^2)\mathcal L_C(\eta^{-2})$, by R2684. The rational reversal there identifies its conjugate evaluation with its evaluation times a root of unity and a group translate. On a missing letter the square of the toric Hecke deletion divided by $q$ and the two deleted $A,C$ Euler factors is $1\bmod(q-1)$ in the lower ring, as computed in R2684, with the angle replaced by its square. The same norm interpolation of that unit gives all lower strata. Hence $([2]T_\Sigma)^2$ is $F_A F_C$ times a unit. Since $F_C,F_D$ are units, the two square ideals agree. Faithful flat descent from the unramified period coefficient ring gives (1) over the finite coefficient ring defining the two actual tests. R2684 identifies the original table with the Selmer Pfaffian over this ring.

The new horizontal reading contains neither the long list of downward lines in its toric sum nor a division by the order of a tame angular quotient. Its vector lies on the genuine varying definite level. Equality (1) does not make that vector a fixed function as the auxiliary primes vary.
