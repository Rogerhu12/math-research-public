# R28 supplement — The dominant Petersson norm on the full finite ray

**Status: proved, intermediate result.** The identities below retain the original marked inputs. They do not establish the required low-degree nonvanishing or the original usual-Selmer upper bound.


Use the split strong family of the Shimizu comparison. Fix the study prime $p$, $m=p-1$, $I=\mathbf Q(i)$, and $k=2m+1$. In its unitary convention the dominant character before the reciprocal determinant twist is $r_m\nu$, with $r_m^2=\rho^{-4m}\eta'$, $\eta'=\chi_{5\cdot137\cdot219}$, and $\nu=(\gamma_a\gamma_b)^{-1/2}$. Exchanging the order of the two Gaussian axes replaces every angular character below by its conjugate, with identical $L$-function. The reciprocal determinant twists are unitary finite characters, and cancel in the adjoint. Use $F_\nu$ for the classical, $a_1=1$, one-sided dominant theta of weight $k$; at $Q$ always omit the Gaussian ideal factor on the same axis. This includes the selected $U_Q$-old root when $\nu=1$. Away from $Q$ first take its primitive theta vectors. We prove an identity for its absolute Petersson norm in the volume-normalized measure on the common level. This factor enters the conversion of the classical normalized dominant projection into the unnormalized triple integral.

## The same unfolding for every finite character

Let $N$ be a fixed tame level supporting the dominant theta at the old places. Put $\Gamma=\Gamma_1(NQ)$, considered in $\mathrm{PSL}_2(\mathbf R)$ when taking hyperbolic area. All the theta series above are modular on this common group. One can use the same fixed multiple of $N$ for all of them: viewing the primitive vector at such a level does not change the volume-normalized integral. Likewise viewing this very vector at common level $Q^2$ leaves that value unchanged. Summing the coset representatives multiplies the integral and the area by the same index. There is no $Q-1$ from $\Gamma_1$ in this normalization. Write $d\mu=dx\,dy/y^2$, and

$$
 \|F_\nu\|_{\mathrm{av}}^2
 =\operatorname{vol}(\Gamma\backslash\mathfrak H)^{-1}
      \int_{\Gamma\backslash\mathfrak H} |F_\nu(z)|^2y^k\,d\mu .
$$

The Eisenstein series for the cusp of width one at infinity has residue $1/\operatorname{vol}$ at $s=1$. Unfold it in this integral. The $x$-integral retains equal Fourier indices, and the $y$-integral is the gamma integral. Consequently, with the ordinary unnormalized complex $L$-series of ideals for the *unitary* angular character,

$$
 \|F_\nu\|_{\mathrm{av}}^2
 =\frac{\Gamma(k)}{(4\pi)^k}\mathop{\rm Res}_{s=1}D_\nu(s),\qquad
 D_\nu(s)=\sum_{n\ge1}|a_n(F_\nu)|^2\,n^{-(s+k-1)} . \tag{1}
$$


Set $S_0$ equal to the primes dividing the discriminant of $I$ or the fixed conductor of $r_m$. Let $\mathfrak c_0$ have exactly these prime divisors and sufficient conductor exponents for the fixed Katz character below. There is no reason to remove extra split good primes of $I$ merely because a different entry in the triple has extra level. Outside $S_0,Q$, the two Satake roots of absolute value one give the standard generating function for the squares of the normalized coefficients. In particular

$$
 D_\nu(s)=
  \frac{\zeta(s)L(\chi_I,s)}{\zeta(2s)}
  L_I^{(\mathfrak c_0 Q)}(r_m^2\nu^2,s)\,
       \frac{1}{1+Q^{-s}}\prod_{\ell\in S_0}c_\ell(s).        \tag{2}
$$

Here $\chi_I$ is the primitive quadratic Dirichlet character of $I/\mathbf Q$, with all its Euler factors present. For clarity, if the unitarized unramified roots are $u,v$, the local $\sum |a_{\ell^j}|^2\ell^{-j(k-1)}X^j$ is
$(1-X^2)/[(1-X)^2(1-u/v\,X)(1-v/u\,X)]$.
At split primes $u/v$ and $v/u$ are the two Gaussian values of $r_m^2\nu^2$. At inert primes they equal $-1$; the Gaussian Euler factor, in the variable $X^2$, and the $\chi_I$ factor give the same expression. The determinant twist does not enter. This derives the good Euler factors of (2).

At each $\ell\in S_0$ define $c_\ell(s)$ to be the actual local squared-coefficient series divided by $\zeta_\ell(s)L_\ell(\chi_I,s)/\zeta_\ell(2s)$. These are fixed, finite and positive at $s=1$. Indeed at a split prime ramified in the anti character $r_m$ both Gaussian factors are ramified and all positive local coefficients are zero. At an inert or ramified prime there is only one Gaussian ideal prime; the local squared-coefficient series is $1$ if it is omitted, and $1/(1-\ell^{-f s})$ otherwise, $f$ its residue degree. Multiplication by unramified unitary horizontal or determinant characters does not change these squares. This argument also specifies exactly which fixed Euler corrections were used.

At $Q$ the one retained Gaussian prime $\mathfrak q_*$ contributes $a_{Q^j}=a_Q^j$ and $|a_Q|^2=Q^{k-1}$ at every $\nu$, including the selected old form. Its series is $1/(1-Q^{-s})$. In (2), before the displayed Q-correction and with the angular factors omitted at both primes over $Q$, the local factor is $(1+Q^{-s})/(1-Q^{-s})$, because $\chi_I(Q)=1$. This proves the same correction even at $\nu=1$; replacing that specialization with the undepleted primitive old form would change the answer. Equations (1)–(2) now give the exact equality

$$
 \|F_\nu\|_{\mathrm{av}}^2=C_{k,I,r_m}\frac{Q}{Q+1}
                         L_I^{(\mathfrak c_0 Q)}(r_m^2\nu^2,1),
\quad
 C_{k,I,r_m}=\frac{\Gamma(k)L(\chi_I,1)}{(4\pi)^k\zeta(2)}
                       \prod_{\ell\in S_0}c_\ell(1).             \tag{3}
$$

In particular the unramified adjoint Euler factor at the exceptional horizontal character has not silently been restored.

## The Katz normalization on the full ray

Use $D_I=-4$ and the same square-root convention as in the cited interpolation formula. Fix a CM period pair $(\Omega_\infty,\Omega_p)$ for $I$ with the embedding selecting $\mathfrak p\mid p$. At the ideal-character level put
$\lambda_0=r_m^2/N$, so
$L_I^{(\mathfrak c_0Q)}(\lambda_0\nu^2,0)
=L_I^{(\mathfrak c_0Q)}(r_m^2\nu^2,1)$.
In the embedding with $r_m^2((\alpha))=(\bar\alpha/\alpha)^{2m}$ for the elements satisfying the fixed modulus, the idele infinity type of $\lambda_0$ is $(2m+1,1-2m)$. On the opposite CM orientation conjugate the whole character before evaluating. It is therefore in the Katz range $(k_0+j,-j)$, $k_0=2,\ j=2m-1$. The corresponding constant, in Castella's period and square-root convention, is

$$
 \mathcal C_m=(\Omega_p/\Omega_\infty)^{4m}
                \Gamma(2m+1)(2\pi/\sqrt{D_I})^{2m-1}.          \tag{4}
$$

Comparison of these complex and $p$-adic expressions means the usual period-divided algebraic $L$-value mapped by the fixed $p$-adic embedding and multiplied by the indicated $p$-adic period.

Castella, Theorem 2.1.1, supplies an element of
$\mathcal W[[Z(\mathfrak c_0Q)]]$, for $Z(\mathfrak c)=\operatorname{Gal}(I(\mathfrak c p^\infty)/I)$ and $\mathcal W=W(\overline{\mathbf F}_p)$, with interpolation (4) times $\mathcal E_{\mathfrak p}L^{(p\mathfrak c_0Q)}$. This is the whole ray group, including its finite $p$-part at $Q$. The $p$-adic avatar uses the theorem's geometric reciprocity convention $\lambda_0(\sigma_\mathfrak l^{-1})=\iota_p\lambda_0(\mathfrak l)$ for $\mathfrak l\nmid p\mathfrak c_0Q$. Push the measure to $\mathcal W[P]$ by the continuous group-ring map $g\mapsto\lambda_{0,p}(g)[g|P]$, using the matching quotient to evaluate finite characters with this same convention. Here $P$ is the cyclic ratio quotient. Its square-character pullback, or its pullback along $\nu^2=(\gamma_a\gamma_b)^{-1}$, is also an integral map of finite group rings.

The modified local Euler factor is $L(0,\lambda_\mathfrak p)/(\epsilon(0,\lambda_\mathfrak p)L(1,\lambda_\mathfrak p^{-1}))$. Here $\lambda=\lambda_0\nu^2$ is unramified at both primes over $p$, and the standard additive character has conductor zero at the split prime, so the local epsilon factor is 1. On combining with the omission of **both** $p$-factors from $L^{(p\mathfrak c)}$, the net factor relative to $L^{(\mathfrak c)}(\lambda,0)$ is

$$
                 (1-p^{-1}\lambda(\mathfrak p)^{-1})
                 (1-\lambda(\bar{\mathfrak p})).                 \tag{5}
$$

Since $v_p(\lambda_0(\mathfrak p))=-2m-1,\,
v_p(\lambda_0(\bar{\mathfrak p}))=2m-1$, the two subtracted coefficients have valuations $2m,2m-1>0$, including after multiplication by the appropriate Frobenius group element at the two primes in the finite horizontal ray. Thus (5) is a unit **in the group ring itself**. Dividing the Katz image by this unit yields $K_Q\in\mathcal W[P]$ with character values

$$
                   K_Q(\nu^2)=\mathcal C_m
                    L_I^{(\mathfrak c_0 Q)}(r_m^2\nu^2,1).       \tag{6}
$$

No interpolation by finite-character idempotents has been used. This gives an integral family of multiples of the absolute norm in (3), with the single fixed CM-period conversion and the explicit unit $Q/(Q+1)$.

For the augmentation one can apply the same construction with $\mathfrak c_0$ alone. Its $K_1(1)\ne0$ by positivity of the old primitive-theta norm in (1), or by the primitive adjoint Rankin residue; omitting the fixed $S_0$ contributes only the nonzero factors described above. We obtain

$$
 K_Q(1)=K_1(1)\prod_{\mathfrak l\mid Q}
           (1-r_m^2(\mathfrak l)/Q).                             \tag{7}
$$

At a strong $Q$, $r_m^2(\mathfrak l)=\rho^{-4m}(\mathfrak l)\eta'(\mathfrak l)\equiv-1\bmod p$. In this expression the even power of the unitary normalization is an algebraic $p$-unit; $Q\equiv1\bmod p$ and the residue of the Gaussian axis is $-1$. Both factors in (7) are units of residue 2. Hence $v_p K_Q(1)=v_p K_1(1)$, a fixed finite number independent of the horizontal depth and of $Q$. If division by $K_Q$ is desired only in an augmentation quotient $J^t$, set $b_Q=K_Q(1)$ and multiply by $\sum_{j=0}^{t-1} b_Q^{\,t-1-j}(b_Q-K_Q)^j$; its product with $K_Q$ is $b_Q^t\bmod J^t$. This clears the inverse with bounded loss $t\,v_p K_1(1)$ without inverting $p$ in the finite group ring.

## The character axes in a normalized period comparison

For a nontrivial one-sided diamond character ($\nu\ne1$) the corresponding $Q$-new line at its conductor is unique. With $a_1=1$, projection onto this line reads the normalized Petersson coefficient by $q^1$, once the matching dual nebentype and the trace from $Q^2$ to $Q$ are taken. Equation (3) gives the norm factor needed to return to the unnormalized period. For $\nu=1$ there are two $Q$-old lines. In particular the eigenprojection of $U_Q$ need not be orthogonal to the other old root in the Petersson metric. The norm formula (3) holds there, but transferring a $q^1$-comparison through that root may require a different dual vector. One can exclude $\gamma_a\gamma_b=1$ in addition to the two exceptional original character axes for this last step.

This extra axis does not affect low bidegrees of two **independently integral** comparisons. Write $X=s_a-1,Y=s_b-1$ for independent generators of $P^2$, $|P|=p^M$. Any difference vanishing away from $\gamma_a=1,\gamma_b=1,\gamma_a\gamma_b=1$ is killed in characteristic zero by $XY((1+X)(1+Y)-1)$ and hence is killed integrally. Modulo $p^M$, all terms of the two group relations $(1+X)^{p^M}-1,(1+Y)^{p^M}-1$ of degree $<p$ vanish. Modulo total degree $p$, the leading multiplier $XY(X+Y)$ is regular on homogeneous polynomials over $\mathcal W/p^M$, since its leading monomial has coefficient one. An induction on degree therefore makes every homogeneous part of the difference of degree $d$ with $d+3<p$ vanish modulo $p^M$. In particular $(2,2)$ is protected for $p\ge 11$. This also explains why pointwise division by $|P|$ would be unsuitable.

Equations (3) and (6) settle the changing absolute norm for a classical marked comparison with mathematically fixed archimedean normalizations. They establish neither the value of its first surviving joint jet nor an identification with an independently normalized balanced-point cohomology class. The fixed constant in (3), its CM-period comparison (4), and any fixed old or archimedean scalar from the chosen Shimizu input must be kept in a comparison using other period conventions. No hypothesis on the ordinary Tate–Shafarevich groups is used to compute this norm.

Primary sources: [Castella, §2.1, Theorem 2.1.1, with both local factors and the whole ray group](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf); [Darmon–Rotger, §4.3, Theorem 4.7 and Corollary 4.13, for the normalized ordinary projection](https://smf.emath.fr/system/files/2017-08/ens_ann-sc_47_779-832.pdf); [Lowry-Duda, *Computing the Petersson inner product*, pp. 1–2, for Rankin unfolding](https://davidlowryduda.com/wp-content/uploads/2024/09/compute_petersson.pdf).

## Related proofs in this result

- [R28 — The two original marked periods in one Shimizu pullback](R28-the-two-original-marked-periods-in-one-shimizu-pullback.md).
- [R28 supplement — Ordinary factor and integral one-sided CM projector](R28-supplement-ordinary-factor-and-integral-one-sided-projector.md).
- [R28 supplement — The exact split raw and one-sided reference period](R28-supplement-the-exact-split-raw-and-reference-period.md).
- [R28 supplement — The dominant Petersson norm on the full finite ray](R28-supplement-the-dominant-petersson-norm-on-the-full-finite-ray.md).
- [R29: original coordinates and their fixed conjugate phase](R29-the-undepleted-central-robert-grid-and-the-true-point-coordinate.md).
