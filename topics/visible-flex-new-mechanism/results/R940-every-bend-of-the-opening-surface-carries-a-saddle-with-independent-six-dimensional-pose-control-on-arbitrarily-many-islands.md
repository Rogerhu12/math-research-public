# Every bend of the opening surface carries a saddle with independent six-dimensional pose control on arbitrarily many islands

**Proved.** On the [longer-lead eight-holed sphere](R940-longer-flat-leads-on-the-two-pole-meridians-close-four-diagonal-strips-past-a-direction-reversal.md), replace the nine cylindrical bends on each of the eight transverse half-strips by ruled pieces with a common metric. Each of the $72$ pieces now has **strictly negative curvature on a full transverse band**, including times at which the old bend curvature vanishes. In every such band one can designate any finite number of disjoint, positive-area saddle patches. The patches can be made rigid in their own moving frames. Their poses can then be changed independently by arbitrary sufficiently small continuous time-dependent elements of $SE(3)$ relative to those frames. The ends of the controlled regions stay exactly in their original poses, including both polar regions, the four longitudinal strips and the symmetry joins. No symmetry is imposed on the subsequent controls.

All arms and new transverse pieces together have one fixed exact metric throughout time and throughout these small controls. The metric on the replaced bends is new. The simultaneous bounds
$$
 D<9.4,\qquad \delta_{\rm mat}>2.89,\qquad \delta_{\rm E}>.20,\qquad
 \|S\|<1.015
$$
and the separation of opposite normal centers at $.944$ persist. The construction also retains the strict comparisons at the [seven marked contacts](R940-seven-critical-transverse-chords-admit-one-length-each-and-simultaneous-midpoint-direction-witnesses-through-the-entire-motion.md) for sufficiently small inserted regions and controls. This produces controlled openings on the two sides of every gap. The eight missing disks remain to be filled.

## A ruled metric with a free scalar curvature function

Use a right-handed orthonormal frame $T,E,N$ and a space curve $C$, with derivatives in $s$ given by
$$
 C'=T,\qquad T'=kN,\qquad E'=mN,\qquad N'=-kT-mE .
$$
On a strip in $(s,v)$ coordinates put
$$
                      X=C(s)+v E(s),\qquad H^2=1+m^2v^2.
$$
The induced metric and unit normal are
$$
          g=H^2 ds^2+dv^2,\qquad \nu=(N-mvT)/H.
$$
The second form in the orthonormal frame $X_s/H,E$ and the Gauss curvature are
$$
        \begin{pmatrix} k/H+v m'/H^3&m/H^2\\m/H^2&0 \end{pmatrix},
              \qquad K=-m^2/H^4 .                                          \tag{1}
$$
This follows by direct differentiation. Thus $m=m(s)$ belongs to the fixed metric, and $k=k(s)$ is free. In particular arbitrarily rapid longitudinal change of $k$ has no derivative cost in (1).

When $m$ is constant and nonzero the strip has a useful uniform choice of nonasymptotic directions. In the displayed frame a vector with coordinates $(\delta,1)$ has normal acceleration before dividing by its squared length equal to
$$
                  \delta^2 k/H+2\delta m/H^2 .
$$
On $|v|\le1$ with $|m|<.01$, $|k|<1.005$ the choice $\delta=m$ gives a strictly positive value, and $\delta=-m$ gives a strictly negative one. These vectors are transverse to the lines $s=\mathrm{constant}$ and are defined by the fixed metric even when $k$ passes through zero. They can be integrated to short material curves, with the same strict signs for all times. On any rigid island one may in particular use such curves as boundary data.

## Six-dimensional control on any open subinterval

Assume $m$ is a nonzero constant and $k$ is affine in $s$ with nonzero slope. In any open subinterval variations of $k$ alone, smooth and compactly supported there, give full differential rank six for the terminal Euclidean pose. The pose consists of $C$ and the oriented frame at the far end. This statement holds even if $k$ vanishes at an interior point.

To prove the rank, a kick in $k$ at $s$ rotates the remaining piece about the line through $C(s)$ parallel to $E(s)$, up to an overall sign. This follows by differentiating the frame evolution, since the remaining curve is determined equivariantly by its incoming pose. More explicitly, the rotation velocity vector is $-E(s)$ and the translation component of the infinitesimal Euclidean motion is its negative cross product with $C(s)$. Consequently an annihilating pair of vectors $a,b$ in the dual of the Euclidean motion algebra would satisfy
$$
                     A\cdot E=0,\qquad A=a+b\times C
$$
throughout the subinterval. The scalar functions tested here are arbitrary smooth bumps, so the condition holds pointwise.

Put $B=b+mA$ and use subscripts for scalar components in the moving frame. Differentiating $A_E=0$ gives $b_N+m A_N=0$, or $B_N=0$. Since $B'=m b\times T$, the component $B_T=c$ is constant. Differentiating $B_N=0$ gives
$$
                  2m b_E=-k c.
$$
The successive component derivatives of the fixed vector $b$ are
$$
 b_E'=m b_N,\qquad b_N'=-k b_T-m b_E,\qquad b_T'=k b_N .
$$
It follows that $b_N=-k'c/(2m^2)$ is constant, and hence $k b_T=k c/2$. On the open set where $k\ne0$ this implies $b_T=c/2$ and $0=k b_N$, so $c=0$ by the nonzero slope. Now all components of $b$ vanish, and so do those of $A$ by $B_T=B_N=A_E=0$. This proves the rank.

For completeness the nonlinear conclusion works uniformly for a continuous compact time family of these affine functions. At each time six smooth bumps in the given interval suffice by the rank. Choose finitely many such lists covering time by continuity. On their combined list the endpoint differential $D$ has the continuous right inverse $D^{\mathsf T}(DD^{\mathsf T})^{-1}$ in pose coordinates. Use these six columns as parameters, taking pose differences in a neighborhood of the identity. The derivative of the endpoint map in them is the identity at zero, so on a uniform small ball the residual can be solved by contraction, continuously in all inputs and time. This argument requires neither a time derivative nor a fixed choice of six particular bump locations across all times. It gives an actual open neighborhood of the terminal pose. Its size may depend on the chosen subinterval, slope and $m$.

## Insertion into the exact moving transverse strips

In the notation of the earlier closure, the material center segment on each bend has projected length $h_i>0$ and perpendicular displacement $b_i$. Start the new frame with $T=p_i$, $E=q_i$ and the old normal; $p_i,q_i$ are its rotated material directions. On this segment take
$$
           0\le s\le h_i,\qquad v=b_i s/h_i .
$$
Retain an open strip about it. The new outgoing point is $C(h_i)+b_i E(h_i)$, and the outgoing tangent frame is obtained from $T,E$ by the old inverse basis change at the plane end. Take $m$ a small smooth function, zero near both ends, equal to a fixed positive constant $m_*$ on the entire middle half. On an open neighborhood of that half take
$$
                        k(s,t)=k_i(t)+\eta(s-h_i/2),\qquad\eta\ne0 .
$$
Use the same endpoint curvature cutoffs as in the earlier proof, with the affine addition cut off away from the central band. In particular both $m$ and $k$ vanish in actual plane collars. Every new metric joins the former plane metric smoothly there. The oblique center segment is a material marker, with generally changed speed on the interior. Equations (1) show directly that its entire neighborhood has the same metric in all poses.

As $m_*,\eta$ and the small cutoff widths tend to zero, the terminal position and frame converge uniformly with their first derivatives in the nine controls to the former uncut maps. This follows by the integral equations of the linear frame system and $C'=T$; the cutoff changes of the coefficients and their control derivatives tend to zero in $L^1$. Use fixed transition widths for $m/m_*$ inside the strip, so $\|m'\|_\infty$ also tends to zero. Consequently the strict uniform contraction inequalities in the earlier proof persist with the modified endpoint map. Solve the same four residual equations with the new maps. This gives the exact initial symmetric configuration of the eight half-strips, with the terminal position on the half-turn axis and terminal tangent plane perpendicular to it. The material identifications at the leads, plane joints and symmetry joins are unchanged. The solved scalar controls are continuous in time.

One can equivalently first fix the small smooth cutoffs on an actual embedded solution of the longer-lead proof, then introduce $m_*,\eta$ sufficiently small. In this order one has $C^2$ convergence on a fixed strip neighborhood, as well as continuous convergence of the corrected controls. This allows the strict rolling and displacement margins to be used directly. The uniform local curvature bound follows from (1) with arbitrarily small $\|m\|_{C^1}$.

## Arbitrarily many independently movable rigid saddle patches

Work on a fixed embedded motion just obtained, with $m=m_*$ on the middle of every bend. For each desired island choose a disjoint block of this middle region. Reserve an open control interval on each side of a shorter central interval in the block. The number of blocks is finite, with no universal upper bound. On a still shorter interval about the center of the block set $k$ to zero for every time, using a smooth interpolation to the old $k$ inside the central interval. Leave the two control intervals untouched for the moment. This changes the transfer of the frame and point across the central interval by arbitrarily little, uniformly in time, as the modified length tends to zero. The surface on the interval where $k=0$ is now a rigid saddle patch: its defining equations have time-independent coefficients, with the incoming pose the only varying datum. The actual part used in the strip can be the intersection with its fixed material neighborhood. This has positive area and reaches both strip sides if the whole cross section is kept.

Apply the control lemma on the second reserved interval to restore the exact outgoing pose of the entire block. The pose to restore is close enough for this after choosing the modified length small, since the reserved intervals and their control neighborhoods were fixed first. The change of the incoming pose of this second interval does not affect the rank. Indeed the transfer of that interval in its own incoming frame depends only on its two coefficients. This produces the new base motion with rigid patches and exactly the same downstream positions and frames as before.

To give the rigid patch a prescribed additional small Euclidean motion, change the transfer of the first reserved interval. The unaltered portion between that interval and the rigid patch then carries this same spatial motion. Change the second control again to keep the outgoing transfer of the block exactly fixed. Both corrections exist by the uniform open-neighborhood result, taking the initial restoration in the interior of its permitted neighborhood. All coefficients and resulting embeddings depend continuously on the small prescribed poses and on time. The blocks affect disjoint portions of the material, so all their poses can be selected simultaneously. In particular the prescriptions can break the initial symmetry between the eight halves without any mismatch of position or frame at a symmetry join. The metric is independent of every correction by (1).

The rigid interpolation over very short arcs has a uniform curvature bound but need not be small in $C^2$ as a change of the original motion. The following detail ensures the rolling estimates still hold. The original surface has strict opposite-center slack at $.944$ away from coincident feet. By choosing the modifications sufficiently short first and the pose changes sufficiently small afterwards, the resulting immersions are uniformly $C^1$ close to that surface. In (1) the absolute curvature stays below $1.015$ by the convex interpolation of $k$ to zero, the small control amplitudes and the earlier bounds on $m,m'$. As usual take the patches inside slightly larger material neighborhoods and their modifications on the same extensions. This gives surface charts past the boundary.

In a common tangent graph of sufficiently small slope about the first foot the Hessian of the height is bounded by $1.015(1+\epsilon^2)^{3/2}<1/r'$ for some $r'>r$, by making the slope bound $\epsilon$ small. Such graphs with a uniform domain exist on the extended charts by the $C^1$ closeness just proved. Every nearby graph point lies outside both open tangent balls of radius $r'$ at the first foot by Taylor's formula. The same applies at the second foot. To see the two opposite balls are disjoint locally, use a single graph plane of small slope containing the projections of both feet, and the point halfway between the two proposed opposite centers. If the centers are less than $2r'$ apart, this midpoint lies strictly inside both balls. Its horizontal projection lies in the graph domain for sufficiently close feet, since the two opposite normal contributions cancel up to $r'$ times the normal difference, which is uniformly small by the derivative bound on the graph. The two ball centers are on opposite vertical sides of the graph at that projection, by small slope, the definite vertical component of both normals and closeness of the feet. The graph values there are outside the open vertical intervals cut out by the balls by the Taylor bound at each foot, hence the intervals are disjoint, a contradiction. Shrinking from $r'$ to $r$ gives strict slack for distinct nearby feet by concavity of squared slack in the radius. Compactness and $C^1$ closeness give strict slack for the remaining separated pairs. This argument uses no derivative of the longitudinal curvature.

Uniform $C^1$ closeness also preserves embedding and the displacement estimates with their original strict margins. It preserves the finite set of strict midpoint tests by compactness in time and inclination. This proves the claims on the full common-metric piece. No common lower bound on the control neighborhoods as the number of islands increases is asserted.
