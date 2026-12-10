# R1606. Cartesian boundary positions and frames of four moving isometric polar disks

**Status: proved.** On the exact R1600 sphere take any of the [four complete finite isometric cap families](R1604-four-finite-isometric-polar-caps-and-a-scalar-normal-interface.md). After alignment to the two marked vertical mirror planes, the intrinsic metric, boundary height and a single scalar inward height derivative determine the entire moving Cartesian rim and both material derivatives there. The reconstruction uses no spatial derivative of this last scalar. On the $X=4$ disk the two horizontal coordinates at the 1,025 nodes of one quadrant have simultaneous enclosure widths below $.006833$ and $.006955$, and the horizontal tangent angle has width below $.008987$ radians, throughout the continuous physical amplitude range $0\le\alpha\le .332$. The same calculation encloses all points between nodes. At $\alpha=0$ this cap has a horizontal strictly convex rim whose curvature at the $q=0$ mark exceeds the curvature of the circle of the same length by more than $.00060$. At three amplitudes whole-disk polynomial sub- and supersolutions sharpen the boundary normal to full widths below $.002790,.002142,.000806$. A circular horizontal receiver fails the terminal interface condition.

## Reconstruction from the true normal trace

Let $s$ be positive boundary arclength and $\nu$ the inward unit conormal in the material metric. The Cartesian height is $-w$. Along the material rim write
$$
 d=w_s,\qquad n=w_\nu,\qquad A=1-d^2,\qquad Z=\sqrt{A-n^2}>0 .
$$
The scalar $n$ belongs to the explicit pointwise interval in R1604. Positivity of $Z$ and strict positivity of the projected curvature hold uniformly there. Put $t=(\cos\theta,\sin\theta)$ and $l=(-\sin\theta,\cos\theta)$. The material unit tangent, inward conormal and upward unit normal in space are respectively
$$
 T=(\sqrt A\,t,-d),\quad C=((-dn\,t+Zl)/\sqrt A,-n),
 \quad N=((dZ\,t+nl)/\sqrt A,Z).
$$
These formulas follow from the known vertical components, orthonormality and the positive projected orientation, or directly by taking $N=T\times C$. If $\kappa_g$ is the inward geodesic curvature then the spatial arclength acceleration is $\kappa_g C+\mathrm{II}_{ss}N$. Its vertical component gives $\mathrm{II}_{ss}=(\kappa_g n-w_{ss})/Z$. Taking the signed horizontal determinant with $P_s=\sqrt A\,t$ yields
$$
 \theta_s=\frac{\kappa_g-nw_{ss}/A}{Z},\qquad P_s=\sqrt A\,t.
$$
Thus the unknown function enters algebraically. All other quantities in this equation, including $w_{ss}$, are fixed directly by the prescribed boundary height and the metric. For example, the derivative with respect to $n$ of the first right hand side is $(\kappa_g n-w_{ss})/(A-n^2)^{3/2}$.

Normalize at the two material mirror axes. At $q=0$ the projected tangent is $+e_y$ and $P_y=0$. At $q=\pi/2$ it is $-e_x$ and $P_x=0$. Initially these are the directions of the actual immersion. They persist because the cap is a continuously oriented graph, the metric and boundary height have the two reflections, and uniqueness and normalized flat development realize them in space. In the fundamental quadrant these choices give
$$
 \theta(0)=\pi/2,\quad\theta(\pi/2)=\pi,\quad
 P_x(q)=-\int_q^{\pi/2}\sqrt{A g_{qq}}\cos\theta\,dq,
 \qquad P_y(q)=\int_0^q\sqrt{A g_{qq}}\sin\theta\,dq .
$$
The vertical coordinate is $z(X)+\alpha b(X)\cos(2q)$. Reflection extends the formulas around the full rim. The R1600 material convention takes increasing $x$ into the polar disk. Consequently the Cartesian derivatives on the common material circle are
$$
 F_q=\sqrt{g_{qq}}\,T,\qquad
 F_x=\frac{g_{xq}}{\sqrt{g_{qq}}}\,T+
 \sqrt{g_{xx}-g_{xq}^2/g_{qq}}\,C .
$$
In particular the support $F\cdot N$, the complete tangential plane and the target frame for a two-sided material boundary solver require the same single unknown $n$. The integral constraints above also provide two ways of propagating each tangent-angle bound, from the left and from the right. Their intersection gives a stronger enclosure.

## Directed finite-amplitude bounds

Use the original four proven cuts. Retain $c_-=-.439$ and take $c_+=.542,.341,.201,-.008$ in increasing cut order, slightly widening the four enclosure pairs of R1604. At the boundary in its normalized polar tangent pair let the Gram entries be $a,b_g,c$ and $D_g=ac-b_g^2$. For each $k=\sqrt{1+c_\pm(e^2-\alpha^2)}$ compute the exact barrier normal from $w=H_b+k(H-H_b)-\alpha b(X)\cos(2q)$ as in R1604. The actual $n$ lies between the two results. The gradient bounds already proved in R1604 give the respective lower bounds $.000047,.086803,.247686,.561914$ for $Z^2$. These are used by intersection when evaluating the quotient above. All physical quantities and the metric are those of the same frozen initial immersion.

The [directed verifier](../scripts/r1606/physical_rims.py) encloses the R1600 profile at each cut with the original Taylor march. It splits $[0,\pi/2]$ into 1,024 angle cells and $[0,.332]$ into 128 closed parameter cells; the exact endpoints are also evaluated separately. In each cell multiply the enclosed rate by $ds/dq$ before integrating. If $J_i$ encloses this positive derivative on cell $i$, the forward interval at node $j$ is $\pi/2+\sum_{i<j}J_i\Delta q$ and the backward interval is $\pi-\sum_{i\ge j}J_i\Delta q$. The true angle belongs to their intersection. Between two successive nodes its value lies between the endpoint bounds by strict monotonicity. Integrate the horizontal velocities on those full cell intervals. Their signs also give full-cell position enclosures from the adjacent nodes. Arbitrary subdivisions of the final cell give the same procedure at an individually specified material label.

| Cut $X$ | Maximum tangent-angle width at nodes | Maximum $P_x$ width at nodes | Maximum $P_y$ width at nodes |
|---:|---:|---:|---:|
| 3 | .412681 | .275622 | .291687 |
| 3.25 | .094803 | .069557 | .071518 |
| 3.5 | .036289 | .026964 | .027606 |
| 4 | .008987 | .006833 | .006955 |

The stated upper bounds apply to every parameter, including all intermediate amplitudes. The Cartesian height is explicit at each node or point. At the terminal parameter the height is constant, hence the projected curve itself is traversed at material arclength. Its plane curvature is $\theta_s$. If it were circular its radius would be
$$
 R_c=\frac{2}{\pi}\int_0^{\pi/2}\sqrt{g_{qq}(q)}\,dq .
$$
At the $X=4$, $q=0$ mark the directed calculation encloses $\theta_s-1/R_c$ in $[.01\mathbin{\pm}.00939]$. Its strictly positive lower bound proves the noncircularity statement without reconstructing the unknown exact Darboux solution.


## Sharper certified normals at three original times

On the $X=4$ disk put $s=e^2-\alpha^2$ and $V=H-H_b$. At $\alpha=0,.16,.28$, let $P$ be the corresponding [frozen rational polynomial](../scripts/r1606/normal-words.json). With $y=r/R$ its summands are $v_{ji}R^2(1-y^2)y^j T_i(2y^2-1)\cos(jq)$ for $j=0,2,4,6,8$ and $i=0,\ldots,6$. These are regular polynomials in the two planar coordinates and vanish along the material boundary. The original nonlinear fits chose trial coefficients. The subsequent comparisons below use only the frozen rational values and the true metric.

Denote by $B(\cdot,\cdot)$ the symmetric polarization of $\mathcal Q$ in R1604 and set $Z_0=H+\alpha D$, $\epsilon=.022$. For the candidate heights $w_\pm=Z_0+s(P\pm\epsilon V)$ the signed residual divided by $s$ is
$
 -\mathcal Q(D)+2B(Z_0,P)+s\mathcal Q(P)+s\epsilon^2\mathcal Q(H)
 \ \pm\ \epsilon\,[2\mathcal Q(H)+2sB(P,H)] .
$
Indeed $B(H,D)=0$. The [directed full-disk comparison](../scripts/r1606/certified_normal.py) checks the absolute value of the first four terms is strictly less than the signed positive last coefficient, including at the pole, and verifies both covariant Hessians are positive definite. It uses the common positive multiplier $\det g$ in the normalized polar frame for all of these quadratic forms. The maximum principle comparing directly against the existing R1604 solution then gives $w_+\le w\le w_-$. The two boundary values coincide, so the inward derivative is between those of the barriers.

Use $a,b_g,c,D_g$ as above, and let $n_H,n_D$ be the inward derivatives of $H,D$. The sharper bracket has pointwise center and half-width
$
 n_H+\alpha n_D+2s R\sqrt{c/D_g}\sum_{j,i}v_{ji}\cos(jq),
 \qquad s\epsilon\,|n_H| .
$
Here $T_i(1)=1$ gives the boundary radial derivative $-2R$ of every radial basis factor. At $\alpha=0,.16,.28$ respectively the entire normal bracket has maximum full width below $.002790,.002142,.000806$, with $300126,312499,313571$ certified boxes. This comparison sharpens the true function at all material angles at the three indicated parameters. The preceding all-time enclosures also apply between them.

The [numerical interface function](../scripts/r1606/interface_target.py) returns Cartesian positions, material tangents, oriented normals, support and both barrier normals at arbitrary material labels. It can use the original fitted normals at eight amplitudes, or evaluate the barriers and turning intervals directly. The numerical values are representatives for a matching solver. [Source identities, all ray results and interface checks](../notes/2026-12-10-r1606-spatial-polar-rims-and-interface-targets.md) record their accuracy and scope. Achieving the exact full-curve and normal match from the waist and preserving the global tube of the closed movie remain open.
