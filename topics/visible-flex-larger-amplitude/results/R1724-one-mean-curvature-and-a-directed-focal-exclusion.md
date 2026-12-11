# A single mean curvature for the three-reflection metric and a directed focal exclusion

**Status: the smooth reduction and the specified frozen initial-point exclusion are proved.** The four hemispherical continuations are numerical. This result uses the actual metric and symmetry of the macroscopic R1600 endpoint pair.

## Complete Codazzi parameter

Let $g$ be the full first form of the unperturbed physical embedding $F_+=X+.332Y_2$ of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md). Reflection of the material longitude in the two coordinate meridians and reflection across the equator are three commuting involutive isometries. One may take the original polar finite regularity in its valid classical differentiability range, or the smooth regular-tail choice of R1680. The following intrinsic statement uses smooth data.

For a vector field $V$ write $\mathcal D V=(\mathcal L_Vg)/2-(\operatorname{div}V)g/2$. On the sphere, each invariant smooth mean curvature $H$ determines a unique invariant symmetric Codazzi tensor of trace $2H$,
$$
B(H)=Hg+T,\qquad T=\mathcal D V,\qquad
(\nabla^i\nabla_i+K_g)V=2(dH)^\sharp .
$$
Indeed Codazzi in real dimension two is equivalent to $\operatorname{div}B=d\operatorname{tr} B$. The displayed vector equation is obtained from $\operatorname{div}\mathcal D V=(\nabla^i\nabla_i V+K_gV)/2$. Its kernel is exactly the conformal Killing fields, by integration against $V$. A trace-free divergence-free covariant symmetric tensor is a holomorphic quadratic differential in isothermal coordinates; the sphere has none. These facts give uniqueness of $T$ and smooth elliptic solvability on the orthogonal complement of the vector kernel once the six compatibility integrals vanish.

For this actual finite symmetry group all six vanish automatically. Uniformize the sphere. Its finite conformal symmetry group, allowing orientation reversal, is conjugate into $O(3)$: in the hyperbolic ball model it fixes the unique minimizer of the sum of squared distances to any finite orbit. The three generators fix distinct entire circles and therefore become three distinct plane reflections. Their normals are mutually perpendicular by commutation. The conformal Killing fields on the round sphere are $a\times p+b-(b\cdot p)p$. The three reflections act by $b\mapsto Rb$ and $a\mapsto\det(R)Ra$, and neither representation has a nonzero joint invariant. Averaging any kernel field over the group gives zero. Its pairing with an invariant one-form thus integrates to zero. This reasoning applies to **every** invariant smooth one-form, not just $dH$.

The full remaining equation for an isometric realization on the original material sphere is the scalar equation
$$
H^2-\tfrac12|T|_g^2=K_g .
$$
It is necessary by Gauss and sufficient for a global immersion by Gauss--Codazzi and the simply connected fundamental theorem of surface theory. Fixing the position and oriented frame at one base point removes the Euclidean integration constants. Smooth parameter dependence in a strong smooth topology gives a strongly spatially $C^2$-continuous choice of the developed immersions. Embedding, material amplitude, image discrepancy and reach remain separate checks. With $|K|\le C^2$ the local focal constraint on any accepted realization takes the explicit scalar form $|H|\le(C^2+K)/(2C)$, since its two principal curvatures are $H\pm\sqrt{H^2-K}$.

The same elliptic inverse permits an actual change of the shared metric. Write $g_u=e^{2u}g$, with one group-invariant scalar $u$ fixed at all times, and take $A=e^{2u} H_u$. For a trace-free covariant two-tensor in dimension two $\operatorname{div}_{g_u}T=e^{-2u}\operatorname{div}_{g}T$. Consequently
$$
B=A g+T,\quad \operatorname{tr}_g T=0,\quad
\operatorname{div}_g T=dA-2A\,du,\quad
A^2-\tfrac12 |T|_g^2=e^{2u}(K_g-\Delta_g u).
$$
The right inverse of $\operatorname{div}_g$ stays fixed for this whole class, including nonrotational mixed angular controls. This identity also fixes the signs and scalar normalization if several true phases are optimized with the same $u$.

## The actual finite focal witness

For the separate two-mode input in [R1720](../notes/R1720-full-waist-and-mixed-polar-boundary.md), take the actual material point $x=17/40,\ q=\pi/2$, $m=38$, high fraction $.001/38^2$, amplitude $.332$, and positive spectral coefficient $.015427137810255242$. The high field used here is evaluated from its true normalized left initial conditions and no far shooting-join assumption is needed. The two coordinate directions are principal at that reflection longitude.

For reproducibility the point word integrates three scalar oscillators $y''=-j^2Qy$, $j=1,2,38$, $(y(0),y'(0))=(1,0)$. They give $G,h_2,h_{38}$, with $r=1/G$, $u=G'/G$. It splits exactly at the onset of the original polynomial bump and uses 1200 equal steps on each part. On a step of width $h$, with $c=j^2$ and $W=\sup|Q|$, the elementary integral inequalities give
$$
\sup|y|\le (|y_0|+h|v_0|)/(1-h^2cW),\qquad \sup|v|\le |v_0|+hcW\sup|y|.
$$
The denominator is checked positive at every step. Integrating these bounds also encloses signed values of $y,v$ on the entire step. Taylor through degree two for both components uses the interval remainders $y'''=-c(Q'y+Qv)$ and $v'''=-c(Q''y+2Q'v-cQ^2y)$. All potentials, derivatives, enclosures, square roots and output endpoints are evaluated with finite directed ball arithmetic. The input is checked both with nominal rational decimal coefficients and with the stored floating polynomial and binary parameter literals interpreted as exact numbers.

At $q=\pi/2$ write $F_x=A e_r+C e_z$, $F_{qq}=D e_r+E e_z$. Both mode sines vanish, both cosines are $-1$, and $F_q=r e_q$. Hence
$$
k_x=(A C'-C A')/(A^2+C^2)^{3/2},\qquad
k_q=(-C D+A E)/(r^2\sqrt{A^2+C^2}).
$$
The two directed words both give $k_x=-4.08751748\ \pm 4.33\,10^{-9}$ and $k_q=.0141434903\ \pm 7.66\,10^{-11}$; the lower endpoint of $|k_x|$ exceeds $4.0875174756756$. The opposite waist marks give $D_0\ge2.664$ in the nominal input (and a larger directed lower value in the binary word). The focal-radius inequality for an embedded $C^2$ surface now gives $\operatorname{reach}/D_0<.09184$. This excludes the frozen input regardless of how the remaining surface is completed while preserving the point and marks. R1678 selects an arbitrarily small perturbation and its geometric existence conclusion is separate.

## Whole-hemisphere trace response

The archived five-word native experiment used trigger `409074c30a6a0c397eec6970d628d0ceb438ab65`, run 48695154493, and workflow `f3250ff0439c9dfe81d798b4764cb113d66274c6`. The complete source has two scripts and reuses the archived analytic geometry of R1720 and the R1680 meridian producer. The four physical words use the unperturbed R1600 metric, the order-two exact finite bending pair, two angular and radial levels, and either prescribed or free higher waist harmonics. They solve the global linear trace response before fitting the scalar nonlinear Gauss equation at six material times. In the coordinate solver $l,m,n$ are second-form entries divided by $r^2$, and $e,f,g$ are metric entries divided by $r^2$. The trace law gives $l=(2H(eg-f^2)+2fm-en)/g$, without division by any second form. The resulting linear Codazzi equations are coupled by a fourth-order radial Hermite--Simpson solve between the waist and the regular polar end; the two physical developments meet independently at $x=1.6$. The finite polar cut is $x=18$. The stored source contains the full boundary and quadrature conditions.

| Word | Native job | Artifact and original ZIP SHA256 | Half-time Gauss peak | Maximum actual waist-side Gram | Maximum actual pole-side Gram |
|---|---:|---|---:|---:|---:|
| 0 | 149680284699 | 16478431813, `35f1f6ede0c533d3c32104e95a33f2236e16e4881fd921407ceb162c369152b7` | 0.7144611 | 0.05851719 | 0.2022759 |
| 1 | 149680284969 | 16478850555, `6d7ec03c1e8db4d4b723eb2f9111f7869d25ea25f5a0988d8e697313ccc162ea` | 0.8179397 | 0.05601132 | 0.2050033 |
| 2 | 149680284675 | 16478581483, `802a2f341c28a622152a80e6809f10bfa5fb28e8b95956d684109981454c8e8d` | 0.1511051 | 0.008125974 | 0.02098132 |
| 3 | 149680284259 | 16478319639, `e51d9bfb938a9fc4222f09949356b36f64a9f5d1706d312da1d09682615352f2` | 0.1114892 | 0.004483451 | 0.01380696 |
| 4 | 149680284702 | 16477364796, `bb9bae6d88b90d120f5175acbc7792ca9b281cc490ca52a92347897f4e5177c9` | directed point | directed point | directed point |

The independent nonrigid check supplies $H_--H_+$ from the exact opposite physical endpoint, solves its trace system and compares the resulting full tensor and world frames. The finer response recovered the normalized second form within $3.34\,10^{-8}$, with interface position/normal mismatch below $1.79\,10^{-8}$/$9.62\,10^{-9}$, and all direct Gram rows below $1.45\,10^{-8}$. The independently differenced Codazzi rows have errors up to $2.30\,10^{-6}$, recorded separately from the linear-system residual below $10^{-15}$. For the free, finer half-time word the developed interface position/normal gaps were $.001494$ and $.005201$. Its Gauss residual and both actual Gram rows above tolerance leave the full movie open. The numerical implementation alone does not certify the continuous trace response or any stated local reach for a fitted middle frame.
