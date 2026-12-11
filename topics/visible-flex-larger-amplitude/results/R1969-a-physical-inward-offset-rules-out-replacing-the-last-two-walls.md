# R1969 A physical inward offset rules out replacing the last two walls

Consider the R1925 corner body at any of $q=.626,.635,.645$, with its original arm data. In **each of the eight sectors** free both straight walls above the last axial bend and all of their common rounded edge. Even arbitrary spatial replacements of these patches cannot attain the R1949 endpoint area and integrated curvature together at the required thickness. One can replace all eight independently. This extends the R1965 test beyond ruled cuts and beyond a parallel-body ansatz for the replacements themselves.

The claim concerns a specific boundary. At a core point of height $V<z<H$ take the two straight faces in that quadrant, including their common corner, and on the physical surface take all their outward unit lifts. The resulting patch consists of two planes and the intervening cylinder. Use the closure in defining its boundary, including the cross-sectional arcs at both ends of the cylinder. The other edge fans along the top and the join at V stay with the retained surface. The same convention applies in the rotated copies. Replacements have the same oriented boundary positions and tangent planes. The whole surface is an embedded sphere. We also give the stability statement for smoothings below.

## A lower bound using only the patch boundary

Write $\mathcal A$ for area and $\mathcal H$ for the integral of the sum of the outward principal curvatures with the round sphere positive. For any sphere of reach at least $r=.996$, put
$$
 P_r=\mathcal A-r\mathcal H+4\pi r^2 .
$$
This is the area integral for $F-rN$ counted with multiplicity. Indeed its Jacobian is $(1-r\kappa_1)(1-r\kappa_2)\ge0$, and the curvature product integrates to $4\pi$. It is enough to pass to the limit from smaller r. These arguments apply directly to smooth spheres and to the piecewise smooth $C^{1,1}$ references by R1937. The actual ratio in the question forces reach above $.996$ by the two retained initial flat ends in R1941. That estimate has strict room and persists for close smooth data.

The vector area of an offset replacement equals
$$
 \frac12\oint (F-rN)\times d(F-rN)
$$
on its specified boundary, independently of its interior. This follows from Stokes, with the same identity for a Lipschitz map by smooth approximation or graph charts. Its norm is a lower bound on the corresponding part of $P_r$.

Use the R1925 symbols for the original core. Write $x(z)=A-\ell(z-C)$, $y(z)=X+(z-V)\cot T$, let $\bar x,\bar y$ be the averages on $[V,H]$, and set
$$
 B_1=H-V,\qquad k_*=\sqrt{1+\ell^2},\qquad
 S=B_1(k_*\bar y+\bar x/\sin T),\qquad
 D=B_1(\bar y,\bar x,\ell\bar y-\bar x\cot T).
$$
These are the scalar and vector areas S and D of the original two planar faces. Put
$$
 n_x=(1,0,\ell)/k_*,\quad n_y=(0,\sin T,-\cos T),\quad
 E=\arccos(n_x\cdot n_y),\quad
 L_e=B_1\sqrt{1+\ell^2+\cot^2 T}.
$$
The inward displacement by r takes the original patch to the two planes translated by $\epsilon n_x,\epsilon n_y$ from their core positions, and to a cylinder of radius $\epsilon=1-r$ along the common edge. Its area and vector area become
$$
 S+\epsilon L_e E,\qquad
 D+\epsilon L_e\tan(E/2)(n_x+n_y).
$$
Indeed integrate the unit normals along their shorter great-circle arc. Since D is a positive combination of the two normals, its scalar product with their sum is positive. Thus each new patch contributes at least $|D|$.

For the unaltered sphere $P_r=A_K+\epsilon H_K+4\pi\epsilon^2$ in the R1937 notation. Subtract the eight removed contributions and apply the lower bound. This gives the common test
$$
 P_r^{\rm new}\ \ge\
 A_K-8(S-|D|)+\epsilon(H_K-8L_eE)+4\pi\epsilon^2 .             \tag{1}
$$
The cylinder is important here. Simply applying the core bound after retracting a new surface by a full unit would not give a nonnegative Jacobian at the actual reach threshold.

## Enclosing the last chamber

Use the R1949 clipped face atlas with $v=T-\delta$, $\delta=.72\sin^2(\pi q/.67)$, so the axial arc ends at $\lambda_f=a-T+\delta$. Add $x(V)\delta$ per sector in $H_K$ for the new straight join along the short profile. The angle there is exactly $T-v$. All the other terms are unchanged as formulas with the new arm parameters. In particular no interaction reaches the open last chamber.

Here are outward bounds from run 48788822715, job 149996119442. The last column is a **lower** bound.

| q | T | $H-V$ | $A_K$ | $H_K$ | $A_K-8(S-\lVert D\rVert)$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| .626 | 1.0037 to 1.0038 | .929 to .930 | 110.2780 to 110.2806 | 89.1905 to 89.1951 | 103.6853 |
| .635 | .9515 to .9516 | .810 to .811 | 109.2066 to 109.2090 | 89.0769 to 89.0811 | 103.6580 |
| .645 | .8831 to .8832 | .657 to .658 | 107.8475 to 107.8497 | 88.9779 to 88.9817 | 103.6751 |

The positive straight root is bracketed with outward signs. In all three cases $x_*>1.20$ with $R=2.01$, and the checks give
$$
 R(1-qc)<(C-C_s)/h,\quad z_*=C+(A-x_*)/\ell<V,\qquad
 0<\lambda_t<\lambda_0<\lambda_f<\pi/2 .
$$
For the last comparison, $a<2.28,\ T>.883,\ \delta<.031$ suffice. Thus the angular test at $\pi/2$ fails even at $\beta=0$ since the height there exceeds V and $x=x_*$. It fails throughout by the same monotonicity in $\sin\beta-\ell h\cos\beta$ as in R1949. The short side is positive by the R1925 bounds. The three path integrals use 512 panels each with the R1949 integer enclosure and derivative oscillation remainder. Three earlier tests at .603, .610 and .617 stopped at the $\lambda_f>\lambda_0$ assertion. They furnish no integration bounds and no conclusion about their replacement problems.

For the three certified cases, $C<1.7,\ A<4,\ H>3.96$ follow from the displayed intervals and the R1925 definitions using $h<.78$, $w<1.5$ and $cS<.86$. Thus $\ell<2$, $\cot T<1$, and $L_e E<\sqrt6\pi<8$. It follows from (1) that
$$
 P_r^{\rm new}>103.658+.004(88-64)>103.75 .
$$
But R1949 gives for the terminal reference
$$
 P_r^{\rm end}<103.292411+.004(89.073)+4\pi(.004)^2<103.650 .
$$
This proves the exclusion, with a margin even for small independent errors in the two targets.

## Stability and scope

One may take sufficiently close R1929 smoothings on the retained pieces and at the endpoint. For precision, take the boundaries by the short normal graph identification of the reference surface with its smoothing, and keep the smoothed complement. On the original sphere the three curvature measures, with continuous weights also depending on the normal, converge weakly by the three outer-layer moment argument of R1945 and uniform convergence of the normals. The measures have uniformly bounded densities relative to area by the uniform reach. A shrinking neighborhood of the finite patch boundaries has vanishing area, uniformly in the limit by the normal graph bounds. Thus both the scalar and vector offset areas converge on each of the selected patches. This proves persistence of the strict gap by using the smoothed original patches in the Stokes comparison. Changing smaller subpatches inside those patches is also covered.

Equal area is necessary for a common metric. Equal integrated curvature follows for sufficiently smooth isometric motions by first variation, and is an explicit second target of R1953 and R1961. We have not assumed its conservation for every continuous path of spatial $C^2$ embeddings. Even for a smooth motion the conclusion leaves open alterations of the earlier clipping sheet or of the lid and the adjacent fans.

Artifact 16524409881 contains `straight_face.json` with SHA256 `04fc041eaef531f0dba9143f77dc3192eca6cb84da8195d2543fa3cbf12bcfef`. The [manifest](../notes/r1969-132.json) restores the Python source with the R1839 loader.
