# The native Mellin trace of one generator of a full tame local field and the exact index of its integral power basis at every unramified weight

Take the actual logarithmic series of the [original global torsion tensor](2026-12-14-the-entire-native-mellin-series-is-one-external-valuation-of-a-global-torsion-tensor-whose-marked-logarithm-has-constant-exact-valuation.md) at a sufficiently large ordinary $p$. Write $U=\widehat{\mathbf Q_p^{\rm ur}}$, $e=p-1$, $\Delta=\mathbf F_p^\times/\mu_6$, $g=\gcd(e,12)$, and $h=e/g$. Let $L$ be the degree-$h$ subfield of the totally tamely ramified extension $U(\zeta_p)/U$. Set $H(X)=\log_p\mathcal V(X)$, and let $M(X)$ be the complete original trivial-tame Mellin series.

For every $X_0\in U$ of positive valuation, including $X_0=0$, one has
$$
 U(H(X_0))=L,\qquad
 v_p(\sigma H(X_0)-H(X_0))=12/e
              \quad(1\ne\sigma\in\operatorname{Gal}(L/U)).
$$
If $p\equiv7\bmod12$, or if $p\equiv1\bmod12$ and $\delta=\sqrt{-3}$ is square in $\Delta$, there is the full series identity
$$
               \frac1h\operatorname{Tr}_{L/U}H(X)
                                 =\tfrac14\log_p3\,M(X).              \tag{1}
$$
In the remaining case one takes the average of two such traces, from $H$ and one genuine nonsquare rotation in the same field $L$. Each series separately generates $L$ at every unramified weight. Thus (1) identifies the original central order with that of the next-to-leading coefficient of an actual local minimal polynomial on the indicated primes.

At all these weights the discriminant exponent of the power basis is $12h(h-1)/e$. The length of the quotient of the maximal order by its power-basis order is zero for $p\equiv1\bmod12$ and $(h-1)/2$ for $p\equiv7\bmod12$. In the former case $H(X_0)$ is a uniformizer and its minimal polynomial is Eisenstein. The same power basis then gives $\mathcal O_L[[X]]=\mathcal O_U[[X]][H(X)]$. These assertions concern the actual central specialization even when its trace vanishes.

## The precise inertia action

Write $T=\iota(\zeta_p-1)$ and, for $j\in\Delta$, define the genuine rotations
$$
 H_j(X)=\int_{\mathbf Z_p^\times}\!
 (1+X)^{\ell(x)}\sum_{a\in\mathbf F_p^\times}
                   \zeta_p^{ax}\log_p B(ja^{-1}T)\,d\nu_G(x).
$$
The integral formal trivialization $\iota$ and the coefficients of $\nu_G$ are defined over $U$, so all these series belong to $\mathcal O_{U(\zeta_p)}[[X]]$. They depend only on $j\bmod\mu_6$. For tame inertia $\sigma_b(\zeta_p)=\zeta_p^b$ one has $\sigma_bT=bT$ and
$$
                          \sigma_b H_j=H_{b^2j}.                      \tag{2}
$$
Indeed the change $a'=ba$ supplies the second factor of $b$ in the argument of $B$. The pointwise Fourier expansion for $H$ in the cited construction, with $j$ in the argument, gives
$$
     \frac{H_j(X)}{r^6(\zeta_p-1)^6}
         \equiv j^6\,V_6(X)\pmod{\mathfrak m},\qquad
                       r=(-x_E/y_E)(T),
$$
where $V_6$ is an integral series with unit constant term after reduction. The initial term of $\log B(ja^{-1}T)$ is $-15j^6a^{-6}r^6$ modulo higher order; the constant-frequency sum is unchanged by $j$. Thus any two distinct rotations have difference of exact valuation $12/e$ at every indicated weight, because $j^6$ distinguishes $\Delta$. Equations (2) and this separation show that the stabilizer of $H(X_0)$ is precisely $b^{12}=1$. This proves the field and conjugate-distance assertions for $H$ and all $H_j$.

## The trace and the power order

The local trace divided by $h$ is the average over the subgroup $\Delta^2$ of rotations. If $|\Delta|$ is odd this is all of $\Delta$. If $|\Delta|$ is even and $\delta\in\Delta^2$, its average also removes every nonconstant multiplicative term, by the [exact support of the true $B$ class and its Frobenius norm](2026-12-14-the-shortest-frobenius-norm-at-three-which-removes-all-global-units-from-the-entire-original-torsion-valued-mellin-series.md). In each case the constant class is $-[3]/4$ on one label, and the sum of the nonzero additive labels on a unit input is $-1$. This proves (1). If $\delta\notin\Delta^2$ and $|\Delta|$ is even, averaging over the two cosets gives (1) with the two normalized traces in place of one. The separate quadratic component on the full series is genuinely nonzero even after taking the marked logarithm: the nontrivial quadratic $B$ projection is a nonzero multiplicative class which is a unit at the marked place, hence has nonzero logarithm for this rational character, and its matching Mellin series is nonzero by a positive-weight specialization.

Multiply the squared pairwise distances of the $h$ conjugates to obtain the stated discriminant exponent. The maximal-order discriminant exponent for a totally tamely ramified extension of degree $h$ is $h-1$. Subtraction and division by two gives the two indices. For $p\equiv1\bmod12$ the valuation $12/e=1/h$ also directly proves that each value is a uniformizer. To obtain the power-basis assertion over the formal disk, express $1,H(X),\ldots,H(X)^{h-1}$ in any integral $\mathcal O_U$-basis of $\mathcal O_L$. The constant specialization has unit determinant by the index calculation. Its determinant is therefore a unit of $\mathcal O_U[[X]]$, proving the assertion.
