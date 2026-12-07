# The individual old spectral coefficient and the prime-power angular period

Use $M=4384$, $\zeta=\zeta_{17}$, the two integer rows $a_{\rm Re},a_{\rm Im}$, and $\beta=\beta_{\rm Re}+i\beta_{\rm Im}$ of R147. Let $\bar\beta$ conjugate both $i$ and $\zeta$. Each embedding $\sigma$ of $L=\mathbf Q(\zeta)$ fixes the original $i$. Put
$$b_\sigma=\frac{17}{28}\sigma(\bar\beta).$$
For the original prime-power test of R150, at every permitted primitive $\xi$ at the split study prime $p$,
$$
 b_\sigma\frac{\Theta'_{\alpha,e}(\xi)}{1-\beta_p/\alpha}
 =4\,\sigma(\eta_1(1+i)^3)\,\xi(8)\,E_{\sigma,p}\,I_{\sigma,p}(\xi).              \tag{1}
$$
Here $\beta_p=p\chi_{137}(p)/\alpha$ and $I_{\sigma,p}$ is the individual projection of $(V_8g_\sigma)h_\sigma[k]$ in the exact dyadic test. On the specified Hida branch it equals the specialized unbalanced $p$-adic $L$-function divided by the first family's congruence generator. All $b_\sigma$ are nonzero and are units outside a fixed finite set of rational primes. Equation (1) separates all sixteen terms of the original coefficient trace. The bound for exceptional $p$ in the Euler factors is that of the R150 supplement.

## The original old space

Take the R108 signed Brandt space of functions on the $3312$ raw states modulo their signed Hurwitz-unit and dyadic-uniformizer relations. The Hermitian inner product sums on all raw states before quotienting. A signed orbit thus has weight its raw cardinality; a negatively self-identified orbit has value zero. Let $s$ be its dyadic coordinate and $r$ its line in $\mathbf P^1(\mathbf F_{137})$. Define $F=0$ at the axes on the following charts and, for $r=3^k$, set
$$
 F(s,r)=c_s\{\zeta^k+(-1)^k\zeta^{-k}\},\qquad
 (c_0,c_1,c_2,c_5)=(1,1,-1,-1).
$$
Transport by the signed relations and give value zero to any unmet orbit. The exact certificate below verifies consistency and shows that the met orbits are precisely those of dyadic norm $1\bmod4$. Before applying $\operatorname{tr}\beta$, this is the physical symmetric old weight of the completed two-column test. Indeed the old first-column determinant and scale of $h^{-1}$ contribute $\chi(a)$, and $r=b/a$ at its two nonzero old coordinates. Its value is therefore the dyadic sign times $\eta_1(a)\eta_2(b)+\eta_2(a)\eta_1(b)$. Swapping the two Gaussian variables interchanges the two completed columns, with their overlap and squared ray label preserved. The symmetrization is valid before the old trace.

Write $P_\Pi$ for projection onto the original joint $T_3=0,T_5=4i$ line spanned by $\Phi$. The finite Hecke operators commute and are normal, with $T_l^*=\chi_{137}(l)T_l$ by reversal of the normalized correspondences or direct matrix verification. The R108 integer certificate gives this joint eigenspace dimension one. Thus $P_\Pi F=\langle F,\Phi\rangle\Phi/\langle\Phi,\Phi\rangle$ with linearity in the first slot. The raw counts are
$$
 \langle\Phi,\Phi\rangle=5376,\qquad
 \langle F,\Phi\rangle=96\sum_{k=0}^{16}(a_{{\rm Re},k}-i a_{{\rm Im},k})\zeta^k .
$$
Consequently $P_\Pi(\sigma F)=b_\sigma\Phi$. Nonvanishing follows from $i\notin L$ and the sum-zero, nonzero real rational row: the only rational relation on the seventeen powers of $\zeta$ is their sum. Moreover $\sum(a_{\rm Re}^2+a_{\rm Im}^2)=112$ and both row sums vanish, whence $\sum_\sigma\sigma(\beta)b_\sigma=1$.

The checker imports the original R108 certificate and its signed representatives. For the $4\cdot138$ new chart values it checks all seventeen coefficients in the free cyclic group basis separately at each repeated signed representative, even before specializing to $\zeta$. It finds $72$ positive signed orbits, with $1656$ raw representatives. It verifies the dyadic norm criterion on every raw state, the vanishing of $\Phi$ on the other half, and both adjoint matrix identities entry by entry. It computes the two inner products from these raw states.

## Passage through the unaveraged trace

For primitive $\chi=\xi^2$ define $\mathcal A_{e,\xi}(w)=\sum_{x\in G_e}\chi(x)w(g_{e,x})$. On indices prime to $2p137$, the coefficients of the actual individual completed form $U_{p^e}(A_e+B_e-C_e)$ are $\mathcal A_{e,\xi}(T_n\,\sigma F)$. This follows from the two-column count: eight signed integral right generators, four slopes per angle, the ordered-pair weight $1/16$, and $1/2$ for the symmetrization. None uses the old coefficient trace. At indices $3\bmod4$ the positive-state-support criterion gives the same zero on both sides. The good-index assertion suffices to extract the packet.

More explicitly, use the formal coefficients $a_n(w)=\mathcal A_{e,\xi}(T_nw)$ at these good indices for every old signed vector $w$. For each good prime $l$, the usual Hecke relation gives
$$
 a_n(T_l w)=a_{ln}(w)+\chi_{137}(l)l\,a_{n/l}(w),
$$
with the last term zero when $l\nmid n$. Thus all polynomials in the good classical Hecke operators act on the good coefficients of the individual completed form by the same polynomials on $\sigma F$. On the finite Brandt module a polynomial in $T_3,T_5$ cuts out the displayed line. To project also the classical form onto $\Pi$, use a polynomial agreeing with the two projectors on the union of the finite sets of eigensystems, using additional good operators as necessary. All good operators are semisimple. Strong multiplicity one separates distinct primitive automorphic representations away from $2p137$. On the Brandt side the specified $T_3,T_5$ eigenspace is already simple. On the classical side the unaveraged trace (1) of R150 has level $M$, precisely the tame conductor of $\Pi$, so its $\Pi$-isotypic space is the newform line. Evaluation at $n=1$ now gives its actual scalar $b_\sigma H'_e(\xi)$.

Pass to the ordinary stabilization. Its first coefficient on the image of $f_\Pi$ is $\alpha/(\alpha-\beta_p)$; undoing $U_{p^e}$ contributes $\alpha^{-e}$. The separate Euler and dyadic identities before tracing give $l(A_e+B_e-C_e)=E_{\sigma,p}4\sigma(\eta_1(1+i)^3)\xi(8)I_{\sigma,p}(\xi)$. This proves (1). Along the principal ordinary branch both sides give bounded functions after clearing a fixed denominator at the study prime. Equality at primitive characters of arbitrarily high conductor gives equality of these functions by Weierstrass preparation. The factor $\xi(8)$ is translation by the fixed group element of $8$. Each individual projection consequently has the original order at augmentation. This calculation leaves the value of that order open.


## Integral comparison on a density-one subset of the ordinary branches

Assume $p$ sufficiently large for the stated Hida branch and take a coefficient DVR $\mathcal O$ containing the coefficient values. The first CM family is residually absolutely irreducible and $p$-distinguished. Hsieh §3.3, after (3.1), identifies its specialized congruence generator with the congruence number of the classical ordinary system at this weight. Here the first form has weight two and trivial $p$-part of the nebentypus, so ordinary control uses level $Mp$.

At the fixed level $M$, only finitely many rational primes can give a residual coincidence of this primitive system with another characteristic-zero eigensystem. Indeed there are finitely many old and new primitive systems, and for each different system one fixed nonzero good Hecke difference suffices, with its field norm clearing all embeddings. Exclude also the fixed primes required for this separation and the coefficient orders. The target first system is new of exact tame level $M$, so its tame eigenspace has multiplicity one. At $p$ only one of its two roots is ordinary. A genuinely $p$-new weight-two system at level $Mp$ with trivial $p$-part of the nebentypus is Steinberg with unramified twist at $p$; its $U_p$ eigenvalue satisfies $U_p^2=\chi_{137}(p)$. Thus a congruence to the first family forces $\alpha^{68}=1\bmod p$, also if the family before the tame twist has root $\chi_{137}(p)\alpha$. This exceptional set of split $p\le X$ has size $O(\sqrt X\log X)$ by the trace bound in the R150 supplement. Outside it the localized classical ordinary Hecke algebra has exactly one characteristic-zero eigensystem with multiplicity one. It is a torsion-free $\mathcal O$-subalgebra of the corresponding coefficient field, with integral Hecke eigenvalues and containing $\mathcal O$, hence is $\mathcal O$. The classical congruence number is a unit, as is its chosen Hida specialization.

It follows from (1) that on this set every one of the sixteen canonical Hsieh diagonal series generates the same principal ideal as the original ordinary angular series, after extension to the common coefficient ring. The finite old coefficients, the Euler corrections, the $p$-stabilization factor, $4$, and the translation by $8$ are all units there. No division by the original first derivative occurs. The conclusion controls the normalization of the series whether that derivative vanishes or not.

## Exact certificate and source check

Run `node scripts/r152-fixed-old-spectral-coefficients.mjs` with the original `brandt137-certificate.mjs` alongside it; `BRANDT137_SOURCE` can name that same original file explicitly. The root run on 2026-12-07 independently reproduced all 3312 states, 142 quotient coordinates, 1656 covered raw states, 72 covered signed roots and denominator 5376. Its real numerator is `[-192,-288,-96,0,96,192,0,-96,384,192,96,192,0,-288,0,-96,-96]`; its imaginary numerator is `[0,-192,384,0,0,192,192,0,0,0,0,-192,-192,0,-384,0,192]`. Global review independently reconstructed the signed states and checked the adjoints and the same inner product.

The period and all its local factors are [R150](R150-the-primitive-prime-power-trace-and-the-ordinary-angular-distribution.md) and its [exact Hsieh-test supplement](R150-supplement-the-exact-dyadic-test-in-the-ordinary-triple-product-projection.md). The arithmetic congruence-number specialization used here is [Hsieh, section 3.3, after (3.1)](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf). The density-one assertion is relative to the specified admissible split ordinary branches, after the fixed finite exclusions and the displayed thin set. It does not assert that every split prime is weight-one regular. Both root and global review checked the newform-level multiplicity, the possible Steinberg congruences and the coefficient-ring argument. No nonvanishing of the original augmentation derivative is assumed or concluded.
