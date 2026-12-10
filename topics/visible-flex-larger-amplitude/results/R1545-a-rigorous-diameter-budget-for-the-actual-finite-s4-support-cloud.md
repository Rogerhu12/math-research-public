# R1545. A rigorous initial-diameter budget for the actual finite S4 support cloud

**Status: proved for the explicitly generated finite convex bodies and the original exact hard band.** This pays the diameter of their union and of the indicated additional polar generators. It does not assert that the relative seam and saddle graft have already been certified, or that the new cap has a common metric through time.

## 1. The fixed physical word

Keep the initial time $h_0=3/16$, the true centered and axially registered S4 hard band of R1537, and $R=.197$. The selected new cap uses the actual finite cloud produced by the half-turn version of the initial support source, Git blob 1507fe6fd32c4eb6dd873a186e5c3472c692a66e. Its parameters are $\epsilon=.001$, subsequent positive-side width $.024$, 49 transverse layers, $Q=192$ during the original numerical continuation, $n_q=8192$ finite angular centers per layer, and $\eta=1.2\,10^{-7}$. The original RK4 counts are 128 on the signed part and four steps between each successive pair of transverse layers.

Every generated binary64 center and log weight is interpreted as an exact real constant of this finite input. The continuation generating these constants is not asserted to be an interval solution of the finite-width Cauchy problem. That assertion is unnecessary for the convex support body defined below. Reproducibility retains the literal producers, dependencies, versions and the generated cloud hash. A later refinement of an isometric movie must keep the chosen cloud and $\eta$ fixed.

The selected code replaces opposite half-circle centers by
$$
\bar Y(q)=\tfrac12\{Y(q)+J^2Y(q+\pi)\},\qquad
J=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&-1\end{pmatrix},
$$
and similarly averages their weights. The direct certificate uses the resulting binary64 values, including rounding of this averaging. It does not rely on treating a floating addition as exact real averaging.

For $n\in S^2$, let
$$
H(n)=R+\eta\log\!\left(1+\sum_{\nu=1}^{49n_q}
                 \exp(\lambda_\nu+n\cdot Y_\nu/\eta)\right).
$$
The initial 1 supplies the center $0$ with log weight zero. The body with this support is strictly convex. Indeed, writing its soft weights as $p_\nu$, its spherical radius tensor is
$$
\nabla^2_{S^2}H+HI
 =\left(R+\eta\Big[-\sum p_\nu\log p_\nu+\sum p_\nu\lambda_\nu\Big]\right)I
   +\eta^{-1}\operatorname{Cov}_p(Y_\nu^T).
$$
The diagonal term is at least $R+\eta\min(0,\min\lambda_\nu)>0$ for this source. The southern body is its image under the exact $J$.

The original unaveraged source 2c842a911f5ead700550bec1d80b5b7e97f68050 also has four separately checked words, with $n_q=8192,32768$ and $\eta=4\,10^{-8},1.2\,10^{-7}$. They are individual physical inputs, not successive mesh refinements of the selected word.

## 2. Reference to the genuine initial edge

Let $E$ be both exact edges of the original hard band and $Y_*=\{X+RN:X\in E\}\cup\{0\}$, using the actual inward normal. R1537's interval and integer calculation gives
$$
\operatorname{diam}(Y_*)+2R<1.817894746640,\quad
\sup_{x\in E,y\in Y_*}|x-y|+R<1.665418530224,\quad
\operatorname{diam}(E)<1.571533238172. \tag{1}
$$
Every hard ruling lies between its two endpoints. Thus (1) already controls all hard points, not only edge samples.

The new reference calculation uses the same validated scalar root, 112-bit Arb and 32768 quarter propagator steps. Its true root radius is below $.000001270879$. All positions, normals and the screw center use the existing analytic ODE error bounds; they are not treated as exact midpoint values. The exact axis and the projection of the initial tangent construct the true axial frame. The quarter symmetry is interval-identified as the displayed $J$.

At 8192 full-circle reference nodes, the numerical initial-edge centers differ from the corresponding true interval centers by at most
$$
e_{\rm ref}<.000230132361. \tag{2}
$$
For an interval vector, the code first takes nonnegative upper endpoints of the absolute components and only then sums their squares. Finiteness is asserted. This avoids the old indeterminate-square problem recorded in R1530.

For every finite center, choose its nearest reference angular index. All centers and these numerical reference centers are quantized to the integer lattice of scale $2^{26}$. If $M$ is the largest sum of the three squared integer coordinate differences, then
$$
|Y_\nu-y_*(q_{\rm nearest})|
 \le 2^{-26}\sqrt M+\sqrt3\,2^{-26}+e_{\rm ref}. \tag{3}
$$
The second term pays both vector roundings. The largest squared norm is evaluated exactly with signed 64-bit integer arithmetic, after bounding every coordinate difference below $2^{29}$, so the three-term sum cannot overflow. Formula (3) tests every one of the 401408 selected centers, including all layers. It is a directed finite-cloud covering argument; no interpolation between transverse layers or unproved Cauchy-error bound is inserted.

For the selected half-turn word, (3) gives
$$
d<.025185257529,\qquad
\max_\nu|Y_\nu|<.796654703007. \tag{4}
$$
The origin also belongs to both center sets. Reflection by the exact $J$ preserves the covering error. Convex combinations preserve it as well.

## 3. All three pair types and additional polar bodies

Put $M_\lambda=\max(0,\max\lambda_\nu)$. For every unit normal,
$$
H(n)\le R+\max(0,\max_\nu n\cdot Y_\nu)
       +e_H,\qquad e_H=\eta\{\log(49n_q+1)+M_\lambda\}.
$$
The certificate also pays the difference between the binary64 value of $R$ and the exact $.197$. In the selected word, $\max\lambda_\nu=-2.503726233679567$ and $e_H<.000001548329$.

Containment of convex bodies from support inequalities, (1), and (4) therefore give
$$
D_{\rm cap,cap}<1.868268358354,\qquad
D_{\rm hard,cap}<1.690605336081,\qquad
D_{\rm hard,hard}<1.571533238172. \tag{5}
$$
The first bound includes two points in the same cap or in different caps. Thus the union of the original hard band and both entire finite support bodies has diameter
$$
D_{\rm union}<1.868269. \tag{6}
$$

This bound persists on adjoining any number of extra convex generators contained in the common ball $B(0,.85)$, before taking convex hulls within the respective caps. The old cap bodies lie within radius
$$
.796654703007+.197+.000001548329<.993657.
$$
A new-to-old pair is consequently below $1.843657$; a new-to-hard pair is below $.85+.883995=1.733995$ by the original true hard radius bound; two new points have distance at most $1.7$. All are smaller than (5). Taking convex hulls does not increase diameter.

This applies to the earlier pole balls of radius $.31$ centered at $(0,0,\pm.23)$. It also applies to the newer northern polar generator
$$
(0,0,.34275)+E_{.032,.032,.00025}+B_{.197}
$$
and its reflected mate: its norm is at most $.34275+.032+.197=.57175<.85$. This deliberately simple bound suffices. The selected native driver evaluated the smaller added-radius $.6$ case; the $.85$ extension follows directly from the displayed norm bounds without another scientific computation.

Finally, if subsequent relative support smoothing and the nonconvex graph graft change the relevant completed subsets by total Hausdorff error at most $\zeta$, their diameter increases by at most $2\zeta$. The selected numerical certificate leaves
$$
1.88-D_{\rm union}>.011731641646,\qquad
\zeta<.0058658 \tag{7}
$$
as a sufficient remaining allowance. Equation (7) is an explicit remaining condition, not a claim that the actual seam/graft error has been proved. It also does not pay their curvature, whole normal tube or common metric.

## 4. Original computations and frozen identities

The literal kernel is [quarter_screw_finite_seed_diameter.py](../scripts/r1545/quarter_screw_finite_seed_diameter.py), Git blob 4b3af9a31e03c498ae0bd66cd855080227f2ac54. The selected-word driver is [quarter_screw_selected_symmetric_diameter.py](../scripts/r1545/quarter_screw_selected_symmetric_diameter.py), blob c423933abedb2dc9f42fac715342d556596f6a52. The source restorer copies the exact retained dependencies and runs no science.

| Original word | $n_q$ | $\eta$ | Upper bound for the union diameter |
|---|---:|---:|---:|
| Unaveraged | 8192 | $4\,10^{-8}$ | 1.868266293916 |
| Unaveraged | 8192 | $1.2\,10^{-7}$ | 1.868268358354 |
| Unaveraged | 32768 | $4\,10^{-8}$ | 1.868272350278 |
| Unaveraged | 32768 | $1.2\,10^{-7}$ | 1.868274636523 |
| Selected exact half-turn input | 8192 | $1.2\,10^{-7}$ | 1.868268358354 |

The first four original cases completed in [run 48458838119](https://github.com/Rogerhu12/math-research-public/actions/runs/48458838119), job 148853758170, trigger 3e23be5613d6ba307004dd0cf6ef5b585e657391. Artifact 16361115080 has 1380 bytes and ZIP SHA-256 1ef06b84251d5a419c253a8d885d10b24596ef26bc546e490810c9cd17c0fa94. The original scalar log SHA-256 is 288bc38a2d468a8fb43723c820de4cc9148a92c0bdda0bebbfed02e2a5cd67a6. Its actual pull was 02:44:05.411957341Z on 2026-12-10 at 43f862ba09466b7b4070d2295255635b665d4193, with all three governing README comparisons unchanged.

The selected physical word completed in [run 48459664985](https://github.com/Rogerhu12/math-research-public/actions/runs/48459664985), job 148856546581, trigger 71b76cdd69ac42394c10f410ec1f6eedafbdfbef. Artifact 16360247527 has 1013 bytes and ZIP SHA-256 08db84a41f3f476013263e32e9e022f906e9e4a04589b15959937dec024da378. Its original scalar log SHA-256 is d0978852d0083b6f3d83988dd8f42b28c09da06989fe9b90594ff9bf887a7476. The actual pull was 02:50:18.436467520Z at 64f14e8699c5ccb5493461b37392266dfc54df92, with unchanged rules. Its selected 401408-center binary64 word, in little-endian row order, has SHA-256 af2bca7ecc79ff6614f97b3056b11dd8e57f339e5232f0150b0f9288736f420e.

Both original computations used Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0. The first local scientific-trigger push failed with pack-objects signal 9; a fresh pull and a negotiated, single-threaded no-delta ordinary push succeeded. The later executor interruption led to the same repository's native fallback for the selected word. Neither original scientific budget was rerun for registration. Generated center arrays and scalar logs are not committed.

The next mathematical requirement is the same connected closed material surface, with all joins, full-time reach and all three Gram components on one fixed metric. The diameter calculation alone cannot supply it.
