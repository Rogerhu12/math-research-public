# R2573. A compactly supported physical height correction on the entire movie with the exact fixed-metric determinant at both poles

**Proved, including directed numerical bounds.** On the actual R2151 sphere in its original material coordinates, write $(a_t,b_t)$ for the two signed horizontal first derivatives at the north pole and $(c_t,d_t)$ for its diagonal height Hessian. R2547 establishes that the second two numbers have equal, nonzero sign through the movie. There is an explicit physical closed movie, equal to R2151 outside the two moving Euclidean balls of radius $.001$, with the following properties:

- At each pole its actual height Hessian is $\lambda_t\,\mathrm{diag}(c_t,d_t)$, where $\lambda_t^2c_td_t=c_0d_0$ and $\lambda_t>0$. Its height, tangent map and Hessian ratio at the pole are preserved. Since the tangent plane there is horizontal, the principal directions and the ratio of the original principal curvatures are also preserved.
- It is a strongly space-$C^2$ continuous family of embeddings on the same material sphere with the same physical initial position and fixed metric $g_0$. The maximum relative Gram error over all space and time stays at most **7.400849 ppb**. Reach is greater than **.33079**. The changes of the two rigid-motion quotient displacement bounds are less than $1.8\,10^{-13}$.
- Its height change in position is below $8.8\,10^{-14}$ everywhere. Neither the fixed-metric Darboux equation away from the centers nor all three Gram errors at solver tolerance follow from this polar calculation.

**Whole-time cancellation before taking absolute values.** The R2547 Cartesian pole computation supplies four polynomials divided by one denominator in each of the three native time slabs. Form $Q_t=c_td_t$ and $Q_*=c_0d_0$ using these words. At 1800 bits form the exact common-denominator numerator of $Q_*-Q_t$ before interval division. Subdivide each slab into sixteen dyadic Bernstein blocks. A quotient of same-degree Bernstein polynomials with positive coefficient denominators lies between their smallest and largest coefficient ratios, by convexity. Apply this to $(Q_*-Q_t)/Q_t$, and use
$$
 \lambda_t-1=\frac{(Q_*-Q_t)/Q_t}{1+\sqrt{1+(Q_*-Q_t)/Q_t}}
$$
to retain the small signed quantity. The outward bounds below include both ends of each native time slab. The last column bounds both Hessian-entry corrections.

| Clock | $Q_*-Q_t$ | $\lambda_t-1$ | $\max(|(\lambda_t-1)c_t|,|(\lambda_t-1)d_t|)$ |
|---|---:|---:|---:|
| $[0,1/4]$ | $[-.346,4.650]\,10^{-8}$ | $[-.128,1.721]\,10^{-7}$ | $8.279\,10^{-8}$ |
| $[1/4,3/4]$ | $[-6.924,7.794]\,10^{-8}$ | $[-2.563,2.885]\,10^{-7}$ | $1.232454\,10^{-7}$ |
| $[3/4,1]$ | $[-7.702,2.884]\,10^{-8}$ | $[-2.851,1.068]\,10^{-7}$ | $1.296579\,10^{-7}$ |

In the unrounded union, $-2.850488\,10^{-7}<\lambda_t-1<2.884277\,10^{-7}$. At $1/256,1/8,5/8,1$ its signs are respectively negative, positive, negative and positive. Continuity gives at least three interior clocks at which no pole correction is required. At $t=0$ the correction is identically zero. The same factor works at the south pole because reflection negates both height Hessian entries.

**An explicit physical correction.** Let $p_t$ be the actual north pole, $R=.001$, $e$ the ambient vertical unit vector, and $u=X-p_t$. In the fixed mirror axes set
$$
 H_t=\mathrm{diag}\big((\lambda_t-1)c_t/a_t^2,\,
                          (\lambda_t-1)d_t/b_t^2,\,0\big).
$$
Define $h(X)=\frac12 u^\top H_tu\,\chi(|u|/R)$, where $\chi=1$ on $[0,1/2]$, $\chi=0$ on $[1,\infty)$, and $\chi=1-10s^3+15s^4-6s^5$ with $s=2|u|/R-1$ in the transition. Reflect this height with opposite sign at the south pole and add the two functions. Set $\Psi_t(X)=X+h(X)e$ and $Y_t=\Psi_t\circ F_t$.

Both bumps meet only their respective original cap. To see this, let $y$ be on the old image at distance less than $R$ from one pole. Every point of the chord to $y$ is within $R/2$ of the image. With original reach $\tau=.3308$, its nearest-point projection has length at most $R/(1-R/(2\tau))<.001002$. This projection estimate follows by differentiating the normal coordinates: a principal tangent factor at signed normal distance $d$ is $(1-d\kappa_i)^{-1}$ and $|\kappa_i|\le1/\tau$. The projected curve therefore cannot exit the pole's material disk $r\le.004$, since R2159 gives material differential singular value $>.8625$ throughout the old cap, and reaching that boundary costs at least $.00345$ in length. The same argument with chord $2R$ excludes overlap of the Euclidean balls, since the opposite pole lies outside that disk. The radial cutoff is constant near its center. Consequently $h$ is $C^2$ and time-continuous with its first two spatial derivatives. At a pole its gradient vanishes, and the pullback of its ambient Hessian by the old two horizontal tangent vectors is exactly $(\lambda_t-1)\operatorname{diag}(c_t,d_t)$. For the fixed $g_0$ and a height with zero gradient the covariant Hessian is the ordinary coordinate Hessian. The surface Gauss identity for the initial physical height gives $K(g_0)\det(g_0)=c_0d_0$ at the pole. Thus the corrected height attains the exact fixed-metric Darboux determinant there.

**Global bounds.** R2159 and the table give $\|H_t\|\le1.296579\,10^{-7}/.8625^2<1.744\,10^{-7}$. The radial cutoff satisfies $\|D\chi\|\le3.75/R$, $\|D^2\chi\|\le24/R^2$, including its tangential Hessian eigenvalue. On either ball,
$$
 |h|\le\tfrac12\|H_t\|R^2<8.8\,10^{-14},\quad
 \|Dh\|\le2.875\|H_t\|R<5.02\,10^{-10}=\gamma,\quad
 \|D^2h\|\le20.5\|H_t\|<3.58\,10^{-6}=L .
$$
The ambient map is bi-Lipschitz with constants $1\pm\gamma$, hence preserves embedding. Its metric change relative to the old metric is at most $2\gamma+\gamma^2$. On the affected caps the old relative error was at most 4.285651 ppb, so the new error there is less than 5.30 ppb. Outside the caps retain R2259. The Hausdorff and pointwise material distances to the old movie are each below $8.8\,10^{-14}$, so even a two-endpoint comparison of quotient displacements loses less than $1.8\,10^{-13}$.

For completeness, project a chord difference $\Psi_t(y)-\Psi_t(x)$ to the new normal space at $\Psi_t(x)$. Its first-order term $D\Psi_t(x)(y-x)$ kills the old tangential component after this projection, and the old normal component has norm at most $|y-x|^2/(2\tau)$ by the tangent-ball characterization of reach. The Taylor remainder is at most $L|y-x|^2/2$. Dividing by the squared transformed chord and applying the same characterization gives
$$
 \operatorname{reach}(Y_t)\ \ge\
 \frac{(1-\gamma)^2}{(1+\gamma)/\tau+L}>.33079 .
$$
This proof prices the whole image, including distinct pairs of surface points.

**Reproduction.** The true three-slab pole polynomials, 1800-bit Bernstein subdivision, and fixed clocks are in commit 805f29f71b94aa7cb325539c43ee67b91f7c6d04. Run 48958735573, job matrix $slab=0,1,2$, produced the following small data. The height formula above then generates the physical corrected sphere directly using the original R2151 parametrization.

| Slab | Artifact ID | Archive SHA-256 | JSON SHA-256 |
|---|---:|---|---|
| 0 | 16611386026 | d1a37d27782f03f39b05944c494dc1cd8a5af466d94dfa19a4bbf5d9e0914b28 | 3515d8a81b7707e78dd146ca23f035c4e5133db5e1efaa1d5a96a92f5f8f4746 |
| 1 | 16611350193 | f4ad3c1a9098c3aa0cbfac0a094841b03015a6f8dde74345ea0aa1f927cab8c7 | 4d7d6151cc25257391ba4d1549256487e7feb1d8de7a132ee1cf54c8669af359 |
| 2 | 16611016162 | b78b053972422c37d07a152faa199bebf646141b9a545389115fd970f793025d | cfdf1265cab3dc5ca539ba2e7bf171dd5539b5e9de8a188f5860942d93ca0aa5 |

[Public calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48958735573).
