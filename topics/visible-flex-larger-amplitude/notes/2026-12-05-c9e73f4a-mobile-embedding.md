# Embedding of the mobile waist and transported shoulder

Status: the complete final enlarged-axis interval check and the actual mobile8 state check have passed in public run 47438129889, job 145408466296. The root read the full returned scientific log and manifest.

The verifier uses the genuine 2286d5e9 source and 2228f6f4 radial correction named by SHA-256 in its entry point. It tests the single complete graft used by c9e73f4a_mobile_waist.py. All subsequent positive radial multipliers give embedded closed surfaces with the same direction map. This argument addresses embedding and the existence of an actual full cylindrical collar. For the original 2228 sphere the strict thickness, material displacement and a genuinely changing marked image are now proved in [R1311](../results/R1311-strict-thickness-diameter-and-visible-material-motion-on-the-2228-sphere.md). The present certificate applies to every covered positive radial multiplier; each modified world still needs its own thickness and metric verification.

## Direction map on the original shoulder

Write the archived position as (q,y,z), with radius R and azimuth phi=arg(z-iy). Set U=y z_u-z y_u, T=y z_t-z y_t and J=q_t U-q_u T. Then phi_u=U/R^2 and the native-to-physical Jacobian is J/R^2. The program proves R^2,U,J positive on the whole native strip through t=.55. Each fixed-t azimuth map has degree one. At t=0 the checked half-quadrant signs and exact Fourier parity give winding one, and the winding stays fixed through the strip. At fixed phi the derivative of q with respect to native t is J/U. The outer face q>.8 therefore provides the original single-valued R_o(q,phi) for every point used by the graft.

## Transferred shoulder

In the physical coordinates (x,phi), the new shoulder has transverse radius

    R = R_o(q(x),phi) + chi(x) Delta(phi).

Here Delta is ellipse radius minus original waist radius at the same physical azimuth. The point lies on a unique ray locally exactly when R>0 and R-x R_x>0. The unit radial direction moves strictly toward the axial pole as x/R increases. Write lambda=x q'-q. The exact derivative identity is

    R-x R_x = R_o - (q+lambda) R_o,q + (chi-x chi') Delta.

For the published advance profile, d=.068+.035/2, start=.103, w=.20(.8-start) and k=d/(.8-start-w). Since lambda'=x q'', lambda rises during the two initial acceleration intervals, is constant between the two catch-up ramps, then decreases to zero. Thus 0<=lambda<=d+k(start+w/2)<.113. Also 0<=chi-x chi'<=1+1.875(.8)/(.8-.068)<3.06. The interval program verifies Delta>-.02 from the actual archived waist, uniformly for every pair of elliptical axes in the rational boxes [1.11260911,1.11260915] and [.59420440,.59420445]. These boxes contain the exact algebraic cardinal axes, as verified using rational arithmetic. A recorded run's actual ellipse_axes can be passed to --axes to check membership, parsing each serialized binary64 number and comparing its exact rational value. The interval claim covers the entire boxes without assuming equality between evaluations on different NumPy versions. The original R_o^2>.35 gives positivity of R.

Set D=y^2+z^2 and M=(y y_t+z z_t)U-(y y_u+z z_u)T. Then R_o,q=M/(sqrt(D) J). It suffices to verify both polynomial endpoints, apart from one positive square root,

    D J - (q+lambda) M - .062 sqrt(D) J > 0,    lambda in {0,.113}.

Linearity in lambda covers every physical station without numerically inverting a two-dimensional chart. The endpoint lambda=0 covers the original shoulder beyond the exact physical return x=.8 up to t=.55.

## Closure and all new design directions

Beyond the graft the archived raw body's oriented determinant X dot (X_u cross X_t) is positive. An exact rational Bernstein control bound proves positivity of the archived radial multiplier. The rolled collar lift and its two first derivatives are enclosed throughout its support using R<=.176 and |theta|<=.085. On the separate true polar disk |theta|<.031 gives support at least (p-rho sin(.031)) cos(.031)>1.043. The exact rational endpoint coefficients verify the prescribed waist reflection and the rolled rim's value, tangent and second derivative. On the cap the mathematical position uses the true arclength integral. The implementation's evaluation of its scalar positions by positive Gauss quadrature satisfies the same elementary size inequalities.

The normalized position X/|X| now gives a local diffeomorphism from the compact closed sphere to the unit sphere. It is a covering, so the simple connectivity of the target gives a global diffeomorphism. Every positive multiplier preserves this direction map, hence gives an embedded radial graph. The optional state reader verifies positivity by the nonnegative cubic B-spline partition of unity, the triangle bound on each shoulder Fourier row and the sum of the absolute mobile waist coefficients. On the native core the four waist modes depend only on physical azimuth. With their absolute sum at most .2 the physical axial width remains at least .8 times the innermost face minimum, so the full product [-.0512,.0512] times the complete physical waist curve is present.

## Interval arithmetic

The original raw rational coefficients, rational meridian knots and rational rim conditions are read exactly. The warm JSON numbers are read as binary64 and converted exactly to fractions, following the archived Python reader. The fixed native cuts are the same binary64 values converted exactly to fractions. On each radial cell, exact rational endpoint values and first derivatives form the cubic Bernstein control hulls for both values and derivatives. The angular cells use mpmath.iv enclosures of pi and of every sine and cosine. Float conversion of interval or rational endpoints is expanded by one adjacent binary64 value. Products, sums, square roots and reciprocals use outward endpoints. Vector reductions include a conservative standard floating-point summation error bound. No derivative padding from a sampled trigonometric transform enters the test. The public workflow pins Python's major and minor version and both numerical packages.

## Reproduction

Source computations/c9e73f4a_mobile_embedding.py: 12403 bytes, SHA-256 6ee243a5563c3d9f23be6834e1b3c1acb6f14f3a765593ce4090e42f7930cd55. Workflow .github/workflows/visible-larger-c9e73f4a-mobile-embedding.yml: 4210 bytes, SHA-256 b70c91815ac2bd7f85c55a39c59b98767c68b43b39f3c7d95cb07b210d085a20. It authenticates all three archives, all three members and the recorded graft configuration before running

```sh
python computations/c9e73f4a_mobile_embedding.py step3.json shape4.json --axes 1.1126091266453102 .5942044219303284 --state mobile8.json
```

The complete interval report and input receipts are retained as the public Actions artifact. Reach is not inferred from this direction-map certificate.


## Actual final public interval return

Published source commit `529bb1ceec76abb89316f7c65d3ffd545fe83960`; [run 47438129889](https://github.com/Rogerhu12/math-research-public/actions/runs/47438129889), job `145408466296`, artifact `15895464283`. The root read the entire 24576-character official log. All 384 angular cells and 672 radial cells passed. The strictly positive reported lower bounds were:

| Quantity | Returned lower bound |
|---|---:|
| U | .4261227432508582 |
| J | .5534531979363538 |
| D = y²+z² | .35282281619940903 |
| P at lambda=0 | .1365684348358189 |
| P at lambda=.113 | .05113090234612776 |
| Outer oriented volume | .1498862543443568 |
| Original multiplier | .9650791664031719 |
| Outer face x | .8495181446039581 |
| True rolled-cap support | 1.043 |

The native core face x is enclosed in [.06505944800457207,.06605317902053298], giving the certified full mobile cylindrical halfwidth above .0512. The actual axis-box radial difference obeys Delta>-.0009143678787439714. The serialized mobile8 state has multiplier above .9432695914330852 and waist coefficient l1 below .025542268916748583; its actual axes lie in the specified exact rational boxes.

The official uploaded archive is 1142 bytes, SHA-256 `755e4a93bb6b008106038644bc05df0e41578524da27e6592836a8fce3906a8b`. The returned manifest identifies `embedding.json` by SHA-256 `8d957307bb9214f99dee82665d2f3bb08078676bbb2003149befecbee032d7c2` and `inputs.json` by `66edd4a9ae28be5b22668b6d6b37e45fe1ec2a347a45e044e28037bb23b8573a`. These are the full official log and artifact identities; a separate local ZIP rehash is not being claimed. The mobile8 curvature and finite normal-radius failures remain as recorded in its own actual-run note.
