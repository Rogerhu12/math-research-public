# The original four-digit layer on pure opposite division poles with no old calibration and an exact reciprocal identity

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, and take the fixed real rational normalization of the original function $G$. Consider the positive-density set of marked ordinary primes whose true CM generator $\pi$ is $1\bmod 2f^2$. For every $b\ge1$ put $\alpha=\pi^b$, and in the invariant Weierstrass differential of $E$ define
$$
       B_\alpha=\Psi_\alpha/\Psi_{\bar\alpha},\qquad
           H_{\alpha,r}=G(1-B_\alpha^r),\qquad 1\le r\le6.              \tag{1}
$$
All original ninety-division poles cancel. The only possible poles of $H_{\alpha,r}$ are the **nonzero points of the pure opposite group $E[\bar\alpha]$**, of order at most $r$. At every point of the entire connected layer $E[\alpha]$ including $O$, the first $r$ Taylor coefficients of $H_{\alpha,r}$ and $G$ agree in characteristic zero. Their integral Amice difference belongs to $((1+u)^{p^b}-1)^r\mathcal O[[u]]$. In particular $r=4$ preserves exactly the native finite wild tables of weights zero through three, and compares the entire integral weight line modulo $p^{4b}$. The only unbounded parameter here is the opposite division level; the mean complex logarithmic size satisfies
$$
        \int_{E(\mathbf C)}\log^+|H_{\alpha,r}|\,dz_{\rm Haar}\ll_r1.
                                                                            \tag{2}
$$
The conjugate construction gives, in the field of rational functions,
$$
              \frac1{H_{\alpha,r}}+\frac1{H_{\bar\alpha,r}}=\frac1G.     \tag{3}
$$
At every primitive old pole $-P$ of residue $r_P$ there is the exact value
$$
             H_{\alpha,r}(-P)
                   = r\,r_P(\alpha-\bar\alpha) E_1^*(P).               \tag{4}
$$
Thus the full fixed old row is visible after just one common scalar, while the connected readings are exactly the original ones.

## Exact phases on the fixed ray

Use the [canonical odd CM division polynomials](2026-12-13-the-connected-division-polynomial-gives-a-four-digit-weight-descent-for-the-original-derivative-with-a-phase-free-fixed-old-fermat-term.md), so $\Psi_\alpha(z)=\sigma(\alpha z)/\sigma(z)^{N\alpha}$. Put $s(z)=\exp(-|z|^2/(2A))\sigma(z)$ for $A$ equal to the lattice area divided by $\pi_{\rm real}$. At each fixed old point choose a lift $z_P\in f^{-1}\Lambda$. For any $\gamma\in 2f\Lambda$, the reduced sigma translation factor of $s(z_P+\gamma)$ is exactly one. Indeed $\gamma\in2\Lambda$ gives positive sign and the symplectic product of $\gamma$ with $z_P$ is an even multiple of the basic lattice area, making the remaining phase one. The congruences on $\alpha$ and $\bar\alpha$ therefore give
$$
     s(\alpha z_P)=s(\bar\alpha z_P)=s(z_P),\qquad B_\alpha(P)=1
                          \quad(0\ne P\in E[f]).
$$
For the quotient the Gaussian factors cancel because the two endomorphisms have the same norm. Prime ideals trivial in the ray class field of modulus $2f^2$ have such a generator, which is the genuine CM generator since the old finite normalization is trivial on $1\bmod f$. This gives the indicated positive-density family. All powers $b$ use the same ray.

The divisor of $B_\alpha$ is $E[\alpha]-E[\bar\alpha]$. The two groups meet only at $O$ and the common point cancels, with $B_\alpha(O)=\alpha/\bar\alpha$. The old poles of $G$ are simple, so the exact values $B_\alpha(P)=1$ cancel them from (1). At nonzero $E[\alpha]$ the difference from $G$ vanishes to order at least $r$. At $O$ it vanishes to order at least six since $G$ does. This proves the geometric assertions. Conjugation interchanges the two polynomials because the Weierstrass model and differential are real; it takes $B_\alpha$ to $B_\alpha^{-1}$. The elementary reciprocal identity then gives (3). In particular $|B_\alpha(X)|=1$ on the nonsingular real-value locus.

The exact analytic formula $|B_\alpha(z)|=|s(\alpha z)|/|s(\bar\alpha z)|$ has no large residual power of $|s(z)|$. Since the two isogenies preserve Haar probability measure on pullback and $\log|s|$ is integrable, the mean of $|\log|B_\alpha||$ is at most twice the fixed mean of $|\log|s||$. This gives (2) by $\log^+|1-B_\alpha^r|\le\log2+r\log^+|B_\alpha|$ and the fixed bound for $G$.

## Integral precision at the study prime

At the generic point of the good fiber the Gauss valuation of each division polynomial is zero, including at a prime dividing its degree. For the connected study prime this follows by canceling the leading valuation $b$ against the $b$ connected shells in the polynomial product for $\Psi_\alpha$. For $\Psi_{\bar\alpha}$ it follows from the unit leading coefficient and étale torsion, as detailed in the [balanced division-polynomial construction](2026-12-13-balanced-auxiliary-division-polynomials-interpolate-the-original-layers-with-logarithmic-old-calibration-and-logarithmic-mean-on-the-complex-torus.md). At this marked prime the nonzero pure opposite points stay disjoint from the origin in the special fiber, so $B_\alpha$ and $H_{\alpha,r}$ are integral germs there. On the ordinary multiplicative disk their difference from $G$ vanishes to order $r$ on every $p^b$th root of unity minus one. Division by the monic distinguished polynomial $((1+u)^{p^b}-1)^r$ has zero remainder. The asserted degree-$<r$ equality and $p^{rb}$ integral moment congruence now follow from the [unit-supported finite difference](2026-12-13-the-complete-native-jets-on-each-connected-layer-from-one-fixed-auxiliary-prime-tower-with-no-original-poles.md).

## The old germ after pole cancellation

Away from its divisor the invariant logarithmic derivative of $B_\alpha$ is
$$
       \partial\log B_\alpha(X)
             =\alpha E_1^*([\alpha]X)
                          -\bar\alpha E_1^*([\bar\alpha]X).             \tag{5}
$$
The terms involving $N\alpha\,E_1^*(X)$ cancel between the two division polynomials. Their antiholomorphic contributions cancel as well. Thus at any nonzero old point $P$, $\partial^j\log B_\alpha(P)=(\alpha^j-\bar\alpha^j)\partial^{j-1}E_1^*(P)$ for $j\ge1$, with the derivatives of the completed zeta interpreted in the holomorphic variable. Equation (4) follows by evaluating the constant term of $G(1-B_\alpha^r)$ at $-P$, using oddness of the completed zeta. All subsequent coefficients are likewise polynomials in these displayed logarithmic derivatives and the fixed Laurent coefficients of $G$. None of these old evaluations yet excludes deep cancellation in the marked full angular sum.
