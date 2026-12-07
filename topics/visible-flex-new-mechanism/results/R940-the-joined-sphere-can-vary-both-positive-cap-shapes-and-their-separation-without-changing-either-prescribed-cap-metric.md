# Two physical parameters preserve both prescribed positive-cap metrics on the joined sphere

The [joined sphere](R940-the-fixed-equal-meridian-sphere-with-two-entire-saddle-shoulders-and-two-spindle-caps-has-a-continuous-tube-through-the-whole-moving-panel-family.md) has round material disks of stereographic radius $.64$ and sphere radius $R=11$. There are two independent physical parameters for the complete sphere. The aspect $h$ changes both principal curvatures at each cap centre. A height increment $b$ moves the top and bottom caps in opposite directions. Both preserve the full induced metric on each prescribed open disk, the material coordinate there, and the physical hard waist and negative shoulders. The actual free surface in the taper changes with these parameters.

## Physical positions and two-jets

Let $\xi=(x,z)$ be the original flat material coordinate, $\rho=|\xi|$, and $d=1+\rho^2/(4R^2)$. On the upper hemisphere chart put
$$
 \alpha=\arcsin(z/(Rd)),\qquad
 \theta=\arctan\!\left(\frac{x}{R(1-\rho^2/(4R^2))}\right),\qquad
 \beta=\theta/h.
$$
Relative to the old flat pole the upper replacement function is
$$
 B_h=(hR\cos\alpha\sin\beta,\
 hR(\cos\alpha\cos\beta-1),\
 R\int_0^\alpha\sqrt{1-h^2\sin^2q}\,dq).
$$
Its coordinate tangents are orthogonal, of lengths $R$ and $R\cos\alpha$ in $\alpha,\theta$. Consequently its metric equals $d^{-2}(dx^2+dz^2)$ for every admissible aspect, including the centre in the Cartesian chart. Its principal curvature magnitudes are
$$
 \frac{h\cos\alpha}{R\sqrt{1-h^2\sin^2\alpha}},\qquad
 \frac{\sqrt{1-h^2\sin^2\alpha}}{hR\cos\alpha}.
$$
At the centre they are $h/R$ and $1/(hR)$. In the ranges evaluated below $\cos\alpha>0$, $|h\sin\alpha|<1$ and $|\theta/h|<\pi/2$. The third coordinate strictly increases with $\alpha$ and the first strictly increases with $\theta$ at fixed $\alpha$, giving an embedded cap disk. The reference and the candidate have identical Gaussian curvature $1/R^2$ throughout each prescribed disk.

Write $h_0=.51$, $S(t)=10t^3-15t^4+6t^5$, and let $w=1-S((\rho-.64)/.74)$ on the taper. Set $w=1$ for $\rho\le.64$ and $w=0$ for $\rho\ge1.38$. The complete analytic displacement on the original upper polar sheet is
$$
 \Delta F=w(B_h-B_{h_0}+b e_y).
$$
The lower displacement is its reflection in $y=0$. The two poles use their actual Cartesian material jets. Both joins are $C^2$ because $w'$ and $w''$ vanish at the ends. Every station outside the two material patches keeps its original physical position and all derivatives. The flattening and the cutoff are evaluated on the [original planar reference](https://github.com/Rogerhu12/math-research-public/actions/artifacts/16067485333), so these formulas apply to the same material points after the physical surface has moved. They also add to an existing soft physical displacement whose jets vanish on the prescribed disks.

The derivative at fixed material coordinates is
$$
 \partial_h B_h=\left(
 R\cos\alpha(\sin\beta-\beta\cos\beta),\
 R(\cos\alpha\cos\beta-1+\beta\cos\alpha\sin\beta),\
 -Rh\int_0^\alpha \frac{\sin^2q}{\sqrt{1-h^2\sin^2q}}\,dq\right).
$$
The aspect and height columns are the full two-jets of $w\partial_h B_h$ and $w e_y$ with their appropriate lower reflections. This differentiates the spatial first and second derivatives too. On a hard disk the height derivative has zero first and second spatial derivatives.

## Whole-surface measurements

The independent physical reconstruction used the previous planar input and all 540,930 stations of the actual joined world. Each of nine aspects reproduced all six physical quantities to $4.84\cdot10^{-14}$ and the relative hard metric to $1.67\cdot10^{-15}$. A fourth-order central difference in one mixed parameter direction on 373 stations differed from the analytic columns by at most $9.29\cdot10^{-11}$ over all six slots. The two meridian lengths used the physical plane radial coordinate before the taper, including its unequal angular embeddings after deformation.

| $h$ | $b$ from the reference height | absolute measured meridian difference | maximum sampled curvature |
| ---: | ---: | ---: | ---: |
| .34 | .0277761884 | $2.23\cdot10^{-16}$ | 1.186946 |
| .43 | .0097533516 | below $10^{-14}$ | 1.053515 |
| .49 | .0020552754 | below $10^{-14}$ | 1.053515 |
| .51 | 0 | below $10^{-14}$ | 1.053515 |
| .57 | −.0050110317 | below $10^{-14}$ | 1.053515 |
| .68 | −.0109594850 | below $10^{-14}$ | 1.053515 |
| .86 | −.0153534092 | below $10^{-14}$ | 1.053515 |
| 1 | 0 | $7.46\cdot10^{-7}$ | 1.053515 |
| 1.14 | −.0154130301 | below $10^{-14}$ | 1.053515 |

The heights in the table are rounded for display. For the round cap the scan found no sign-changing height root and retained $b=0$. At the tested stations the point diameter was $9.41292814$, the diameter of the union of the inward radius-$.944$ balls was $9.41294959$, and the minimum inward capsule support was $.0784382$. The $h=.34$ taper exceeds the focal bound $1/.944$. The new sample measurements and the full analytic hard-cap identities have different scopes. The earlier continuous tube proof remains available for the reference and a sufficiently small parameter neighbourhood by its strict geometric margins and compactness. The metric on the rest of the closed sphere still has to agree with the prescribed rotational metric.

The integer station order is all global rows flattened in their saved order, followed by the bottom and top Cartesian poles. The cache holds the latitude, longitude, taper and reflection sign at every active station. The function returns displacement from the original physical field and both Jacobian columns. The height argument is an increment from $.08434360739805678$. [Native scientific run and complete cache](https://github.com/Rogerhu12/math-research-public/actions/runs/47881940521/artifacts/16087856546) · [Physical parameter evaluator](../scripts/r940_released_spindle_cap_physical_six_jets_and_its_two_parameter_jacobian.py) · [Independent reconstruction and derivative checks](../scripts/r940_freeze_the_true_planar_material_cap_coordinates_and_verify_the_nonrigid_spindle_geometry_columns.py)

## A continuous corridor for the whole tube and the moving panel

There is a connected set of aspect and absolute pole-height pairs with projection $[.50,.86]$ onto the aspect axis. It contains eighteen closed rectangles with nonempty overlap of adjacent height intervals. Every point of every rectangle gives an entire carrier with reach at least $.944$ and diameter below $9.418$. With the original moving circular-seat panel, the radius is at least $.943$ throughout the clock and the two marked points still give more than $2.88757$. Here the scalar heights are absolute increments from the old flat polar plane, before subtracting the original cap shift. In units of $10^{-5}$ their lower and upper endpoints, for successive aspect intervals $[.50,.52],[.52,.54],\dots,[.84,.86]$, are
$$
\begin{array}{rrrrrr}
(8212,8684)&(8041,8513)&(7869,8342)&(7729,8170)&(7621,8030)&(7513,7922)\\
(7404,7814)&(7296,7705)&(7188,7597)&(7139,7488)&(7090,7440)&(7041,7391)\\
(6992,7342)&(6944,7293)&(6895,7245)&(6846,7196)&(6797,7147)&(6748,7098).
\end{array}
$$
Each pair retains the exact round cap metric on $\rho\le.64$. The complete free annular metric can vary across this set.

Only the two polar disks and tapers differ from the previous continuous proof. On the hard disk both curvature magnitudes are below $.19$, and the radial arc from the centre has length at most $.64$. Thus $|N_h|<.122$, $N_y>.992$ and $|X_h|\le.64$. Along each radial arc the vertical tangent rate has absolute value at most $.19$, so $H+t-.039<X_y\le H+t$, using $4.391<H<4.394$ and the upper orientation. With $r=.944$ these imply $C_y>3.16$, $N\cdot(C-3.16e_y)>.20$, $|X|<4.709$, and $|C|+r<4.709$ for $C=X-rN$.

On the remaining annulus recover the displacement from the true material plane before constructing the physical two-jets. Put $t_2=\rho^2/(4R^2)$, $d=1+t_2$. The two horizontal displacements of the upper spindle before tapering equal
$$
 R\cos\alpha\,[h\sin(\theta/h)-\sin\theta]-x\,t_2/d,\qquad
 R\,[E(\alpha,h^2)-\sin\alpha]-z\,t_2/d
$$
where $E(\alpha,h^2)=\int_0^\alpha \sqrt{1-h^2\sin^2 v}\,dv$. The height relative to the old flat plane is
$$
 t+R\cos\alpha\,h[\cos(\theta/h)-\cos\theta]-2hR\,t_2/d .
$$
The first two angle differences were evaluated by Taylor expansion through powers $21$ and $20$, including their first and second derivatives. Here $|\theta|<.14$, $h\ge.50$. The value and the first two derivatives of every omitted tail have magnitude below $10^{-16}$ by Taylor's remainder bound. For the meridian integral write $c=\sqrt{1-h^2\sin^2\alpha}$. Its first and second derivatives after subtraction of $\sin\alpha$ are
$$
 \frac{(1-h^2)\sin^2\alpha}{c+\cos\alpha},
 \qquad
 \frac{\sin\alpha(1-h^2)(1+h^2\cos^2\alpha)}
 {c(c+h^2\cos\alpha)} .
$$
For $|\alpha|\le A<.14$ the integral difference itself is $(1-h^2)\alpha^3$ times a number between $(1-A^2/6)^2/6$ and $1/[3(c_{\min}+\cos A)]$. These factorizations keep the enclosures of small displacements valid over positive-width aspect intervals.

In the polar orthonormal reference frame every accepted box has both $G\pm rB$ positive definite, $C_y>3.160001$, $N\cdot(C-3.16e_y)>.001$, $|X|<4.7089$ and $|C|+r<4.7089$. Reflection covers both caps. The interval verifier used $324350$ accepted radius-angle leaves, with zero unresolved boxes and maximum sum of dyadic depths $15$. Together with the unchanged side and shoulder inequalities this supplies the complete convex-spine normal-tube proof. The hard cylinder, both panel margins and the traced material labels are the same as in the [continuous reference and panel theorem](R940-the-fixed-equal-meridian-sphere-with-two-entire-saddle-shoulders-and-two-spindle-caps-has-a-continuous-tube-through-the-whole-moving-panel-family.md). Equal lengths of the two whole mirror meridians are an additional scalar condition. The interval tube certificate itself does not impose that equality. [Reproducible interval cover of the parameter corridor](../scripts/r940_certify_a_connected_corridor_of_physical_spindle_aspects_and_heights_on_the_entire_joined_closed_sphere.mjs)
