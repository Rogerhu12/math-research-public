# R408. Three strict whole-domain refinements of the unequal eight-packet family

For the **same complete metric and material sphere as R407**, four explicit families $P_0,P_1,P_2,P_3$ satisfy $M(P_3)<M(P_2)<M(P_1)<M(P_0)<10^{-6}$, where
$$
 M(P)=\sup_{0\le t\le\pi,\ p\in S^2}
 \left\|g(p)^{-1/2}\bigl(I_{P_t}(p)-g(p)\bigr)g(p)^{-1/2}\right\|_2.
$$
Each family separately satisfies the current reach, held motion, holding-patch and endpoint noncongruence requirements. The following intervals have been rounded outwards. Entries are in units of $10^{-7}$.

| Cumulative physical position | Point lower bound | Whole-domain upper bound |
|---|---:|---:|
| Native $P_0$ | 9.65245856 | 9.94201521 |
| Native plus d133, $P_1$ | 9.50391763 | 9.64840477 |
| $P_1$ plus cd1e, $P_2$ | 8.83534899 | 9.39982378 |
| $P_2$ plus 34a2, $P_3$ | 7.76979618 | 8.46478181 |

Every child upper bound is smaller than the previous position's *point lower bound*. The unresolved question is convergence to an exact continuous isometry or a justified solver tolerance under further refinement. These four intervals alone do not establish it.

## Position and metric

Use the R407 eight-packet field, taper, unequal amplitudes, longitudinal length, complete exterior shell, grip registration and time interval. The native seed SHA-256 is 69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41. On the inlay $g$ is the mean of the 48 exact native first forms at $j\pi/48$, $0\le j<48$. The same static first form is used on every unchanged exterior piece. The mean always uses $P_0$.

Each additional group is an actual Cartesian displacement. Its spatial basis is a tensor product of quintic splines, with the first and last three control rows zero along each edge. Its time basis has constant, cosine and sine terms. Each field is added to the existing position before differentiating its metric. The negative longitudinal patch is the spatial reflection $\delta P(-x,y)=\operatorname{diag}(-1,1,1)\delta P(x,y)$ of the positive patch. Every displacement vanishes with its two-jet on the seams. Each nonzero basis function has material support disjoint from the interior of $H=\{|x|\le.1109999,\ .00465\le y\le.00505\}$. The open interior of this same rectangle furnishes the grip in all four families. Its own closure has diameter at least $.2219998$.

The ordered position-group SHA-256 values are

1. d133c2a7753945b47078cb54aee998cb0ac0f8022ebf8dcb82679f49c231f7c0
2. cd1e6541ba3004f9b7f4f2884008b160e31d0b089acd8738bfec5a618634a068
3. 34a265c54e87023873702caa88b617464c38b6baf35cd0679007d3196e9e6585

Each file identifies the native field and all its preceding groups. The first two runs used $9\times12$ and $13\times18$ spatial settings with four and six time harmonics, giving six and eight accepted updates. The last solve used the actual position Jacobian at 16 phases to search an additional $11\times15$ space with six harmonics. Three nonlinear updates were accepted. Every old coefficient remains in its own group, giving nested cumulative spaces even when the new group has fewer spatial coefficients than its immediate predecessor.

## Whole-domain metric bounds

Write $V,U$ for the native material tangents and $v,u$ for the sum of the actual Cartesian tangent corrections. Before comparison with the fixed reference the exact Gram increments are
$$
 2V\cdot v+|v|^2,\qquad V\cdot u+U\cdot v+u\cdot v,\qquad
 2U\cdot u+|u|^2 .
$$
Use the signed native second-order harmonic from R407, the leading native tangent terms in the cross products above, and the full correction quadratic. Split material rectangles at every native pulse, taper and active spline knot. The resulting three principal polynomials have spatial degrees at most 12 and 10. Rational inverse Bernstein interpolation gives all matrix controls on each rectangle. Its row absolute sums propagate the explicitly paid binary64 blend, product and matrix-transform errors.

The native quartic terms use the true unequal four-packet averages. The source for degree six uses positive Taylor majorants of the closure ratio, its two amplitude derivatives and the transverse primitives. The complex-amplitude radius-24 estimate from R407 then starts at degree eight. For the bounded errors $(r_E,r_F,r_G)$ added to a control matrix $(a,b;b,d)$, bound the top eigenvalue separately for the two signs using diagonals $\pm a+r_E,\ \pm d+r_G$ and off-diagonal absolute value $|b|+r_F$. This allows different contributions in the two diagonal directions. The last proof uses the derivative-control radii of the groups meeting each individual rectangle. True finite coefficients of both transverse halves are included, paying any literal mismatch under the nominal transverse parity by a first-derivative error bound $\epsilon$ and Gram allowance $6\epsilon+\epsilon^2$.

For a fixed spatial control and fixed unit Rayleigh vector the central expression is a time trigonometric polynomial of degree at most $2m$, where $m$ is the largest active temporal order. The rational half-angle angular net supplies a true covering radius. Bernstein's second derivative bound at a maximum controls the difference between that maximum and its nearest sampled value. Adding all outward arithmetic allowances and dividing by the validated eigenvalue floor of the original $g$ bounds the full normalized operator over every point and phase. The exterior has zero defect. The first child used $74\times80$ spatial cells with 512 time nodes. The next used $49\times52$ with 464. The last used $59\times64$ with 464.

For the lower endpoint of each interval, evaluate the native partial-packet integrals and the complete list of corrections at an actual material point. Compute all 48 exact reference contributions using interval arithmetic, evaluate the new Gram at a rational unit-circle phase, and take a signed rational Rayleigh quotient against $g$. This gives an independently directed lower bound on each parent maximum.

## Closed geometry and meshes

For each group, exact spline control differences and Bernstein conversion enclose the position, both first derivatives and all three second derivatives over time. The first two children use whole-group bounds. The third uses $96\times74$ spatial rectangles, both signs of the transverse coordinate and local derivative controls. The static shell curvature bound $8.951$ is included in the closed-surface maximum. Positive horizontal projection determinant and unchanged edges give a single graph over the same region. Curvature and outward radial support on the whole mother imply injectivity of the signed normal offsets by the covering and ordering proof of R397. The nonmoving bottom-plane witness and the unmodified open grip give the held motion. The signed graph volume changes by at most its projected-area bound times the certified vertical change, including the correction caused by horizontal displacement. Distinct endpoint volumes exclude every Euclidean congruence, including reflections.

For each of the four positions the moving patch projects into the same top polygon and has absolute height less than $.01$. The unchanged quarter meridian and the corrected rectangular diagonal of R407 therefore give the common bound $D\le1.105771121681388553777456$ directly, including the entire static exterior and every mixed pair. The published scalar and matrix receipts still identify the same positions; their earlier diameter component is superseded by the joint meridian estimate. The calculation is [the directed whole-shell consumer](../scripts/3f95_strong_unequal_packet_correlated_shell_diameter.cjs), source SHA-256 `dc0074b4988b6cbeeefa2c5f5c602889fe802238da05cb207491ad4e9f53a450`.

For the last complete family the proof gives $|\kappa|<8.962818$, outward support $>.11138812$ and reach $\ge.1107$. The original bottom witness gives $\delta_{\rm hold}>.05547945$ and the fixed open grip has closure diameter at least $.2219998$. In the prescribed grip registration the resulting ratios are $\operatorname{reach}/D>.10011113$, $\delta_{\rm hold}/D>.05017263$ and $\operatorname{diam}(\overline H)/D>.20076469$. The absolute endpoint volume difference exceeds $1.5550940\times10^{-6}$.

The three meshes of this same last family have 39,644 vertices, 79,284 consistently oriented triangles, Euler characteristic two and 3,964,284 bytes each. Exactly 65 mesh vertices lie in the declared holding rectangle. They are among 201 common vertices of the larger planar plateau that agree across the three registered frames.

| Frame | Binary STL SHA-256 |
|---|---|
| Initial | 26dc413c15723bc3212e0a2047a103012f2af6b2ffd7307ece57b6dcb507b91b |
| Middle | 21f56f08a8f517da3914a73f7c6e8e1c6a1ad6770f2febbc4529758f16b07e8e |
| Terminal | effc9b0b743396e226f05f832535a0b20159c97f6efc5dfc0cdb3bfcf27d58cf |

The source prefix in the scripts directory is 3f95_strong_unequal_packet_. The two position generators are positions.py and phase_newton.py. The scalar and matrix bound implementations are sixth.py, correlated_sixth.py, wide_gram.py, local_gram.py and point.py. The complete position identity enters child_gram.py, the two closed-geometry consumers are child_geometry.py and local_geometry.py, and mesh_frames.py constructs the three last meshes. R407 identifies the native analytic pieces. All fields, intermediate controls and mesh bytes can be regenerated outside Git.
