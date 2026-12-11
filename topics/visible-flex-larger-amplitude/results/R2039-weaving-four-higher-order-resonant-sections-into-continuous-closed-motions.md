# Weaving four independently refined resonant sections into continuous closed motions

**Status.** Two complete numerical movies on the original R2042 section 3 initial metric retain its moving waist marks. The larger budget improves the worst independent time sample from 95.65 to 45.68 ppm. Both remain above one ppm. The exact pointwise test below distinguishes limitations of normal corrections at a fixed registration from those of the finite position space.

## Fixed physical data and time interpolation

Write $Y_t$ for the actual original analytic movie, including its saved 118 updates, and $g_0=(dY_0)^T dY_0$. The four inputs are the final $(D,M,K)=(49,49,25)$ spatial corrections from [R2082](R2082-four-successive-orders-at-one-initial-metric-and-fixed-marked-coordinates.md), at times $1/4,1/2,3/4,1$. On each original grid evaluate the correction as the difference of the full position jet and its analytic base jet, as in R2082, before adding it to $Y_t$. The new work performs no updates of the four original solves.

Use the global north-to-waist material angle $\theta$ of [R2035](R2035-a-global-material-clock-on-every-unchanged-resonant-image.md) and the original azimuth $q$. For each correction $C_j$, subtract its first Cartesian component at the waist mark times $(\sin\theta\cos q,0,0)$. Each subtraction has amplitude below $2\cdot10^{-12}$ by the native guard. The other two components vanish at this mark by reflection. Form the natural cubic spline in time through $0,C_1,C_2,C_3,C_4$ and add it to $Y_t$.

There are 24 scalar spatial weights. Each is a Gaussian in $\cos^2\theta$ times $\sin^m\theta\cos(mq)$, with $m=0,2,4$ and four radial centres in each of the true cap and shoulder intervals. To the woven position $Y$ add all $C_j$ times each scalar weight or the constant one, plus each single Cartesian component of $Y$ times each scalar weight. For the first component in the latter group subtract the scalar's value at the marked waist point. The 172 position fields preserve that point and its opposite. The weights extend smoothly across the polar axis and evenly through the waist. The physical two-jets across the cap join come from the same fields on both sides. The temporal coefficients are zero initially and are interpolated by a second natural cubic spline. This defines a continuous time family in the spatial $C^2$ topology on the full reflected material sphere.

Fit all three whitened Gram entries to the same $g_0$ at each of 9 or 17 time knots, including zero. The two jobs perform four iteratively weighted least-squares steps at every noninitial knot. The step length is limited by the maximum actual change of the two material position derivatives relative to the reference tangent lengths. Training has 32 cap nodes, 58 shoulder nodes and 132 angles, plus the polar test node. Separate checks use 48/80/166 and 72/116/222 and respectively double and quadruple the number of temporal intervals. Every row comes from the full nonlinear differential of the reported positions.

| Time knots | Independent times | Peak at first grid, ppm | Peak at second grid, ppm | Worst phase on second grid |
| ---: | --- | ---: | ---: | ---: |
| 9 | 17 and 33 | 95.9723 | 95.6500 | $3/16$ |
| 17 | 33 and 65 | 45.8129 | 45.6739 | $7/32$ |

At the four common quarter times, both final second-grid checks give 3.7644, 2.3371, .79341 and 1.5135 ppm. Minimizing the weighted training objective can raise an individual peak relative to the saved input. At $t=1/8$ the untouched cubic interpolation costs 197.146 ppm on the training grid. The position correction reduces this to 10.188 ppm there. At $3/8$ it reduces 194.477 to 15.506 ppm. In the finer time solve the largest fitted-knot training value is 19.416 ppm at $5/16$. Interpolation between independently fitted knots is still expensive.

The 65-time test obtains absolute principal curvatures at most 3.01224, and a minimum of .13120 for $\langle\operatorname{diag}(1,1,.12)(F-.33055N),N\rangle$. The first Cartesian component of the material waist mark goes from 1.3699927 to .7049927 on the actual positions. The curvature and support values are grid diagnostics. Continuous reach, diameter and image displacement for either interpolated movie still need independent proofs.

## A finite normal correction at fixed registration

Let $Y$ be any regular immersion with first and second forms $g,b$, and let $N$ be its unit normal with $dN=-dY\,g^{-1}b$. For the actual normal graph $Y+hN$ its material first form is exactly
$$
 g-2hb+h^2 b g^{-1}b+dh\otimes dh .
$$
Consequently, if $b(v,v)=0$ and $g_0(v,v)=1$, every height gives squared length at least $g(v,v)$. A positive measured excess in that direction survives even a finite height. This assertion is pointwise and allows an arbitrary first derivative of the height.

There is also a sharp algebraic test without choosing an asymptotic direction. For a fixed real $h$ let $A(h)$ be the first three terms above whitened by $g_0$ and let $\lambda_-(h)\le\lambda_+(h)$ be its eigenvalues. The best operator error after choosing the independent covector $dh$ is $|\lambda_+(h)-1|$. Indeed a positive rank-one addition has largest eigenvalue at least $\lambda_+$ and smallest eigenvalue at most $\lambda_+$. If $\lambda_-<1$, raising its eigendirection to one attains the lower bound, and otherwise the zero addition attains it. With $b\ne0$, $\lambda_+(h)$ is a continuous convex coercive function, since it is the square of the operator norm of an affine map from the $g_0$ tangent space into Euclidean space. The minimum over independent $h,dh$ is therefore $\max(0,\min_h\lambda_+(h)-1)$. If $b=0$, retain $|\lambda_+(0)-1|$. Agreement of independently chosen values and gradients at neighboring points is a separate condition.

In the two finest audits choose both true asymptotic directions wherever the whitened form has one eigenvalue below $-.001$ and the other above $.001$. The largest observed positive excesses are 49.1603 ppm at $5/16$ in the nine-knot movie and 21.6824 ppm at $19/64$ in the seventeen-knot movie. These numbers use floating-point fields. A certified lower bound would require enclosing the jets at an offending point. A tangential material change or a redesigned physical position can change this test.

## Reproduction

Actions run 48810991611 used jobs 150074002032 and 150074002301. Extract the literal `weave.py` through its `WEAVE_SOURCE` delimiter in workflow [weave-four-higher-order-resonant-sections](https://github.com/Rogerhu12/math-research-public/blob/d3e529e9b082d8a299c78cfddec1aef19c193508/.github/workflows/larger-6b811939-weave-four-higher-order-resonant-sections.yml). Removing the ten YAML block-indentation spaces gives 9953 bytes and SHA-256 `1cd974d381457b3e3cc707c3801faa972acf8e5d4a9290826ac0368fa8a1cae9`. Recover the six imported source files from the R2035 job at time .25, archive 16535445664, and use the dependency pins and source hash guard in that workflow. The R2042 and four R2082 numeric input archives are all named and hash-checked in the producer. Set `NODES` to 9 or 17 with `SECTION=0 WORD=0 PART=waist` and run `python -u weave.py`.

| Knots | ZIP artifact, bytes | ZIP SHA-256 | State bytes and SHA-256 | Report bytes and SHA-256 |
| ---: | --- | --- | --- | --- |
| 9 | 16537101404, 22327 | `8dfc231caffa606567637e2289fff241173b04a4025eebb94ed58de24405bccd` | 11157, `daf1d7d5439cac6cf07cc176aba9ed52ef06cb1986400d32920ab9327af583c6` | 38154, `ff6bfc175c192fef5d1e0a81f742b6976fa943722811f6dc305b346eeeeea932` |
| 17 | 16536486918, 39507 | `3c9d800c9a4d8078677a20edc71a7480b0840286e1680450ebff2fb254493984` | 21901, `12fd68ce3020335036b757eed8ab35c9df784f43e08f5e3f7392f487ac80ec4d` | 75469, `f2735dfbd2c06524446c39ffedd2cdf68f96214848234dfb5a47e1ad1195d9bc` |
