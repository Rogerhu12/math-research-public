# Stability of marked harmonic area characters under approximate isometric registration

Take the marked global harmonic coordinates of the preceding torus period result. In these coordinates the two metrics are positive scalar multiples of the constant matrices $M_i=H_i^{-1}$, $\det H_i=1$. The probability densities of area are $p_i(y)$, with $\int p_i=1$ on the unit coordinate torus. Write $c_i(k)=\int p_i(y)e^{2\pi i k\cdot y}\,dy$. Harmonic coordinates are unique up to origin for each fixed pair of period classes, so $|c_i(k)|$ is well defined under any registration isotopic to the identity. Any constant scaling of an endpoint leaves its $p_i$ unchanged. These conclusions apply to a material path starting at the identity. A free choice of integer mapping class would require transforming the labels.

## A bound for every material map

Assume the pulled-back last metric has eigenvalues in $[1-\epsilon,1+\epsilon]$ in the initial metric, $0\le\epsilon<1$. In harmonic coordinates the registration lifts to $T(y)=y+b+w(y)$ with periodic mean-zero $w$. Put $K=\sqrt{(1+\epsilon)/(1-\epsilon)}$ and $R=\lambda_{\max}(H_1,H_0)\ge1$. The ratio of the two singular values of $M_1^{1/2}DT M_0^{-1/2}$ is at most $K$. Their product is $\det DT$, whose integral is one. The integral of $Dw$ is zero. Subtracting the square norm of the constant part gives
$$
\int |M_1^{1/2}Dw M_0^{-1/2}|_F^2\,dy\le E=K+1/K-R-1/R .
$$
Here the trace of $M_0^{-1}M_1$ is $R+1/R$ by the two determinant-one identities. A negative right side already rules out the proposed error.

The pullback area multiplier $J$ relative to initial area lies in $[a,b']=[1-\epsilon,1+\epsilon]$. With $m$ its expectation under the initial area probability, the distance in $L^1$ between that probability and its normalized endpoint counterpart is $\mathbb E |J-m|/m$. Convexity in $J$ bounds this by the two-endpoint distribution having the same mean, giving $2(b'-m)(m-a)/(m(b'-a))$. The maximum is at $m=\sqrt{ab'}$ and equals $2(K-1)/(K+1)$. At $\epsilon=0$ the same value follows directly. For any unit-modulus test function this bounds the error in pulling its integral back.

For each nonzero $k$, define
$$
 B_k^2=(k^T H_1 k)\sum_{m\ne0}
 { |c_0(k-m)|^2 \over m^T H_0m},\qquad
 C_k={\sqrt{10}\,\|p_0\|_2(k^T H_1 k)\over2\lambda_{\min}(H_0)} .
$$
Then every such registration satisfies
$$
 \big|\,|c_1(k)|-|c_0(k)|\,\big|
 \le {2(K-1)\over K+1}+B_k\sqrt E+C_k E .
$$

Indeed set $z=k\cdot w$. After taking out the flat origin phase, expand $e^{2\pi i z}$ to first order. The absolute Taylor error is at most $2\pi^2 z^2$ for every real $z$. The linear integral pairs $z$ with $e^{2\pi iky}p_0$. Fourier Cauchy–Schwarz on its nonzero modes with weight $m^TH_0m$, and the bound on the full matrix $Dw$, give $B_k\sqrt E$ with both factors of $2\pi$ accounted for. Either Fourier sign convention gives the stated sum by $m\mapsto-m$ and real $p_0$. For the remainder, Hausdorff–Young with Cauchy–Schwarz gives
$$
 \|z\|_4^2\le (\sum_{m\ne0}|m|^{-4})^{1/2}\|\nabla z\|_2^2/(4\pi^2).
$$
There are $8j$ lattice points on square shell $|m|_\infty=j$ and $\sum_{j\ge1}8j^{-3}<10$. Since $\|\nabla z\|_2^2\le(k^TH_1k)E/\lambda_{\min}H_0$, Hölder with $p_0\in L^2$ proves the result. For $|l|_\infty>N$ the missing part of the sum in $B_k^2/(k^TH_1k)$ is bounded by the residual Parseval energy divided by $\lambda_{\min}(H_0)\max(1,N+1-|k|_\infty)^2$. The same proof with the roles of endpoints exchanged gives a second test with the same $K$. For the inverse the metric eigenvalues are in $[1/(1+\epsilon),1/(1-\epsilon)]$ and the density argument only needs their ratio.

If both endpoints instead lie separately within $\epsilon$ of an arbitrary common metric, their relative eigenvalues lie in $[(1-\epsilon)/(1+\epsilon),(1+\epsilon)/(1-\epsilon)]$. The theorem then uses $K=(1+\epsilon)/(1-\epsilon)$ in every term. A lower estimate calculated for the fixed induced initial metric does not transfer unchanged to this convention.

## Actual finite tests on three physical families

The periodic Q3 potentials and both independent endpoint evaluations use the six true physical charts and the field/phase hashes of the preceding marked-period note. The new reader checks the coefficients of each potential separately against that solve. Both endpoints are integrated in their actual separate harmonic coordinates, with the coordinate Jacobian included in the second moment of density. The two rules cover every finite element with tensor Gauss orders five and seven. The character calculation uses the $84$ independent nonzero representatives in $[-6,6]^2$, plus conjugation and $c(0)=1$. In these comparisons $R$ is conservatively set to one. All these reported diagnostics use finite approximations to the harmonic maps and their densities.

| Position controls | Physical identity | Order 7 amplitude change, ppm | Fixed initial error model, order 5 / 7, ppm |
|---|---|---:|---:|
| dde2418c | 853a237bcbe842bd074a6da1e2ba0a578f8c5ee17c24bf0666342cadebc28e37 | 11.74068691 | 4.75391007 / 4.76978127 |
| d0cdf7d7 | e5ad89fac23666c1eed6e2f0f98a9a7d4b02bcd7b7bb7a7aacaf4330f2bc80ac | 10.77542560 | 4.35980841 / 4.37766103 |
| a7c8559b | 93b111b587060a1b09e5738d0c5945dd656b836055b71752f0874fbbff770b87 | 12.03413022 | 4.87113546 / 4.88897513 |

All six comparisons select $k=(2,3)$. The two order-seven dde2418c amplitudes are $1.38183662684\cdot10^{-5}$ and $2.07767935716\cdot10^{-6}$. Its computed coefficients are $B_k=1.46126394$ and $C_k=43.79005129$. Reverse ordering gives $4.76977766$ ppm in the same error model. A continuous exclusion for any of these fields requires rigorous enclosures of their exact harmonic-map moments and coefficient bounds. The quadrature comparison does not establish those enclosures.

Run `3f95_r262_harmonic_area_characters.py` with the same `--factory` and `--inputs` as the preceding period solve, plus `--potentials period-20.npz --observation period-20.log --modes 6 --order 7 --save character-7.npz`. Save its small text summary to `character-7.log`. Run `3f95_r262_harmonic_area_dual_test.py --period period-20.log --moments character-7.npz --observation character-7.log`. For the cross-check use order five in the first command and the corresponding files in the second.
