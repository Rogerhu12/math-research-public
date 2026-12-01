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

## Four equiangular observations

The optional `--angular-fourth` evaluates the same signed matrix on each angular cell. Let $P_i$ be its symmetric matrix at node $i$, and $D_i=P_{i-1}-2P_i+P_{i+1}$. The cubic interpolant on cell coordinate $s\in[0,1]$ equals the linear interpolant minus

$$
\frac{s(1-s)}6\big[(2-s)D_i+(1+s)D_{i+1}\big].
$$

Its largest eigenvalue is bounded above by the larger endpoint eigenvalue plus one eighth of $\max(0,-\lambda_{\min}D_i,-\lambda_{\min}D_{i+1})$. For any fixed unit direction the interpolation remainder is bounded by $b B$, where $B$ is the maximum matrix operator norm and $b=(9/384)(2\pi d/n)^4$. Indeed, the product of the four interpolation factors has absolute value $s(1-s)(2+s(1-s))\le9/16$, and the fourth derivative of a degree-$d$ trigonometric Rayleigh quotient is bounded by $d^4B$. Applying both signs gives $B\le (\max_i\lVert P_i\rVert+\max_i\lVert D_i\rVert/8)/(1-b)$ when $b<1$. The computation also has the previous second-derivative norm bound for $B$. It takes the smaller available norm bound and the smaller certified largest-eigenvalue bound. It applies the argument independently for each time Bernstein coefficient and fixed radius, using interval arrays for all endpoint and derivative values.

The non-diagonal analytic test gives a new upper bound $0.03434432534423195$, with an independent sampled value $0.03347711695013978$. The constant anisotropic example keeps its bound $0.004000000000006922$.

A separate native test regenerated the full R447 exterior with the original 16-span, 13-mode, eight-trial command, producing exterior coefficient `7ea073bc`, archive `3f5b5e6c` and complete native position `03d691fa`. Both trial tensors have shape $(3,12,9,3)$. At zero-based C-order index $i$, their coefficients are $2^{-23}((29i+7)\bmod101-50)$ and $2^{-22}((13i+11)\bmod79-39)$ respectively. The target is the initial form of the first tensor plus this native position. All 240 independent Cartesian jet comparisons fell inside the directed boxes. With 288 angles, 24 time cells, 2,048 arc panels and signed threshold $.004$, on chart 5 and $v\in[41/200,41/200+1/32768]$ the signed upper changed from $0.005405079377347403$ to $0.005204637729376155$, with a certified point lower bound $0.00512706658427289$. On chart 0 and $v\in[7/20,7/20+1/32768]$ the corresponding bounds are $0.001823624860985314$, $0.001758082670073635$ and $0.001725629753308725$. These two enclosures concern the specified subsets of this independent physical fixture. The R453 production field retains its own identity and full-domain bounds.

## Directed point quotients in the frozen metric

`--direct-rayleigh` augments the lower bound in each unmarked row. For a standalone check, `--witness-row 5:41/200` uses only that local radial coordinate on subchart 5 and all specified angle and time nodes. Repeat the option for additional rows. `--compare-parent` evaluates those rows on the original discovery position and on the separately bound increment, with exactly the same frozen metric. No radial cell cover is needed for a point lower bound.

At a selected nodal point let $A=I_h-g_*$ and $D=g_*$ in the two canonical unit directions. Floating-point generalized eigenvectors suggest dyadic $w=(p,q)$. The verifier evaluates $w^TAw$ and $w^TDw$ by interval arithmetic on the actual three entries. A bound of $3e(p^2+q^2)$ is subtracted from the absolute numerator lower bound and added to the denominator upper bound, where $e$ is the existing endpoint-angle error. The verified row rank gives $\sup\lVert R\rVert<1$. The angle perturbation on the frozen reference is then bounded by its true degree times the phase-endpoint error; the same reference shift occurs in the numerator. The quotient uses a positive numerator and a positive denominator upper bound. Its validity is independent of the quality of the estimated eigenvector. The output returns the exact row fraction, phase and angular indices, dyadic witness direction, numerator lower and denominator upper.

On the non-diagonal test the lower bound rises from 0.028348597279545886 to 0.03345079357783443. On the independent real 7ea native fixture above, chart 5 at $41/200$ gives the directed lower bound $1479081966410913/288230376151711744$, from phase node 24/24 and relative angle node 0/288. The position at that material point is evaluated separately with the full registered Cartesian family.

The optional `--literal-time-anchor` intersects the original time-node intervals with a second exact interpolation formula. The Lagrange weights sum to one, so for any dyadic midpoint $c$ the raw matrix entry equals $c+\sum_i w_i(s_i-c)$. Each source sample $s_i$ occurs once. At a genuine interpolation node the code also intersects with the literal source sample. The denominator uses the same frozen metric and the same periodic angular shift. On the real chart-5 band the cubic signed upper becomes $0.005204198659631247$. The separate 240 Cartesian checks all passed with the new intersection enabled.
