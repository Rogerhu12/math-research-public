# Signed whole-field comparison on the fixed angularly varying R453 metric

Let $g_*$ be the frozen R453 initial form, $B$ the original radial diagonal comparison form, and $A=I_h-g_*$. For each sign $s=\pm1$ and a positive trial accuracy $e<1$ form $S_s=sA-e(g_*-B)$. If $S_s\preceq\gamma B$ for both signs, then
$$sA-e g_*=S_s-eB\preceq(\gamma-e)B.$$
On any row where $\alpha B\preceq g_*\preceq\beta B$, the relative error is at most $e+(\gamma-e)/\alpha$ when $\gamma\ge e$. When $\gamma< e$ it is at most $e+(\gamma-e)/\beta$. The latter formula retains the negative margin.

At fixed rotating angle, $S_s=s(I_h-B)-(s+e)(g_*-B)$. The position Gram is polynomial in normalized time. Only the shift of the reference longitude contributes to the time interpolation remainder, with absolute multiplier $|s+e|$. The two centered matrices at each ghost phase and their two radial derivatives are combined with their signs before multiplying by the radial half-width. The fixed metric always comes from the original discovery field at time zero. The current position is the exact common-space sum of the independent discovery and fixed-correction archives.

For an actual radius and one time Bernstein coefficient write $P(\phi)=B^{-1/2} S_s(\phi) B^{-1/2}$. Its Rayleigh quotients are trigonometric polynomials of degree at most $d$. Put $c=(\pi d/n)^2/2<1$. At a maximizing angle a fixed maximizing Rayleigh quotient has zero first derivative and second derivative bounded by $d^2\sup_\phi\|P(\phi)\|$. Using both signs bounds the all-angle norm by the angular-grid norm divided by $1-c$. Applying the estimate to the largest signed eigenvalue then gives
$$
\sup_\phi\lambda_{\max}(P(\phi))
\le\max_i\lambda_{\max}(P_i)
 +\frac{c}{1-c}\max_i\|P_i\|.
$$
This permits a negative largest eigenvalue. The time Bernstein convex hull and the separate all-angle remainder then enclose the whole phase interval. All eight material pieces, including both full marked collars, use the original radial coverage and mass checks.

On each marked collar the physical difference adds at most $2M_0(\mu+\mu_0)+2(\mu+M_0)d_z+d_z^2$. The initial metric term adds at most $e[2M_0(1+\mu_0)+M_0^2]$. Here $M_0$ bounds the derivative from the reporting plane to the native patch, $\mu,\mu_0$ bound the two Cartesian correction derivatives in the plane's orthonormal frame, and $d_z$ bounds the vertical derivative change. The marked reference factors are $(\sqrt{1-\eta}-M_0)^2$ and $(\sqrt{1+\eta}+M_0)^2$ with a positive lower square-root margin.

The BigInt fixture verified 17,248 signed rational positive-semidefinite inequalities in 8,624 examples, including 3,384 nonnegative and 5,240 negative comparison margins. For $g_*=\mathrm{diag}(1.2,.8)$ and $A=\mathrm{diag}(.0048,0)$ the exact signed comparison gives $.004$ at $e=.0045$. The separate lower-rank estimate gives $.006$. A second fixture ran the production radial/angle/time batch on four real radial intervals. Its moving reference had angular frequency two and a mixed entry. On a separate 17-radius, 911-angle and 161-time grid the maximum generalized eigenvalue norm was $.03347711695013978$. The signed upper was $.03436285782971401$ and the earlier upper on the same four intervals was $.038131156573995864$. The fixture matrices test the actual numerical implementation. They supply no estimate for a fitted immersion.

The whole-field source is `3f95_r262_fixed_waist_signed_gram.py` at `bfafb6f2686326f0e30c956edb4219dc318e3457`. Its input arguments are the five original files accepted by `3f95_r262_fixed_waist_gram.py`, plus `--expected-metric` and `--goal`. Run `node 3f95_r262_fixed_signed_gram_comparison.cjs` at `7dcf406b79edbcf39dda918c78c9043ec2d7b122` for the exact rational check and `OPENBLAS_NUM_THREADS=1 python 3f95_r262_signed_angular_comparison_fixture.py` for the interval implementation check. Each actual optimized field requires an independent complete cover.
