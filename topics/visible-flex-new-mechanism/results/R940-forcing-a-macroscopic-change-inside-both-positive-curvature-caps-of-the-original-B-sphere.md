# How far each elliptic cap of the original B sphere must move

Let \(X\) be the actual R2710 initial B sphere, including its three control layers. Keep the original two opposite material marks \(q_+,q_-\) on its long waist axis. In any other placement \(Y\), put \(a=|Y(q_+)-Y(q_-)|/2\). Suppose the length of every material path in \(Y\) is at most \(\lambda\) times its original length. In **each** of the two material caps there are opposite anchors \(p_\pm\) in the same connected open region of strictly positive original Gauss curvature. For every rigid motion \(A\), including orientation reversal,
\[
 \max_{\pm}|Y(p_\pm)-A X(p_\pm)|
       >1.4165281646500-a-.4251398644119\,\lambda.
\]
The choice of \(A\) may be made independently for the two caps. For a new half-chord at most \(.38\) and exact common metric, the required displacement in each positive region exceeds \(.61138830023\). Even if both metrics are within one ppm of the same positive tensor, it exceeds \(.61138787\). In the latter statement use \(\lambda=\sqrt{(1+10^{-6})/(1-10^{-6})}\). No symmetry of the new placement is needed.

For intrinsic points within distance \(\eta\) of a witnessing anchor, the lower bound decreases by at most \((1+\lambda)\eta\). Thus for any orientation and translation the corresponding displacement persists on a positive-area open set in each cap. The sets may depend on the placement and on the chosen rigid motion.

## Certificate on the entire original meridian

The original meridian is fixed by a vertical reflection. Along it write \(X=(x,0,z)\), with radial parameter \(u\) and material angle \(\theta=0\). Its two principal coordinate directions are orthogonal. Away from the pole, its Gauss curvature has the sign of
\[
 (x_u z_{uu}-z_u x_{uu})(x_u z_{\theta\theta}-z_u x_{\theta\theta}).
\]
In the regular polar chart the second factor is divided by \(u^2\) at zero. The exact first polar jets give \(x_{\theta\theta}(0)=z_u(0)=z_{\theta\theta}(0)=
\partial_u z_{\theta\theta}(0)=0\). They follow from the original pole sitting on the two mirror planes, the horizontal pole tangent plane, and twice differentiability in material Cartesian coordinates. The checker verifies the enclosures of these cancellations before deflating the polynomial.

The run split at every physical Hermite, spectral-chart and correction-spline breakpoint, added a uniform radial partition and divided every remaining interval into eight. On the connected prefix from the pole both signed factors had the same strict sign on **616 consecutive parent intervals**, including the regularized origin. The full path had 868 parent intervals. At the waistward end of interval 615 (zero-based), the original half-chord \(x_*\) exceeds \(1.4165281646500\). The **entire** remaining arc to the waist, integrated with upper rounding on each interval, has length \(L<.4251398644119\). The reflected meridian through the pole joins the two opposite anchors inside the same positive chamber. The horizontal reflection gives the corresponding statements in the other cap.

The two anchor images under \(Y\) are at most \(2a+2\lambda L\) apart, by joining them through the corresponding waist marks and using the world chord between the latter. The original anchor separation is \(2x_*\). The triangle inequality proves the displacement claim, including its quantifier over all rigid motions.

[Directed original-control checker](../scripts/r940_certify_a_positive_meridian_path_from_the_original_B_pole_and_its_price_for_a_space_waist.py), revision 9760d0a70dd3ef64d9d4965bf53ae3294687e60a. [Native run 49218386804](https://github.com/Rogerhu12/math-research-public/actions/runs/49218386804), job 151414054171, artifact 16719383923. The lower-directed difference \(x_*-L\) is \(>.99138830023816\). The depth at which the directed sign test stops is used only to choose an anchor.

## A single exact rigid patch already constrains the full waist

Suppose \(Y\) is a \(C^2\) isometric immersion of the original metric. If it agrees up to a material rigid motion on one nonempty open patch of either anchored positive component, then \(a>.99138830023816\). The same conclusion holds if the two maps have the same material first jet after rigid alignment on a nontrivial regular \(C^1\) arc in that component. One application is a retained spatial segment of an original planar geodesic under its material arclength registration. Its nonzero curvature fixes the normal line. On a connected subarc the sign of the transverse material derivative is fixed and can be matched, when necessary, by reflection in the plane of the curve.

Here is the continuation argument at the regularity in question. For a fixed ambient direction \(e\) let \(h_i=e\cdot X_i\), where the two aligned immersions have the same metric \(g\). The height equation is
\(\det_g\nabla^2 h_i=K(1-|\nabla h_i|_g^2)\).
Set \(H=(h_1+h_0)/2\) and \(v=h_1-h_0\). The linear equation is
\[
 \operatorname{cof}_g(\nabla^2H):\nabla^2 v
          =-2K\,\langle\nabla H,\nabla v\rangle .
\]
At a boundary point reached from an open set of equality the two spatial jets agree to second order. Three independent fixed directions \(e\) sufficiently close to their common normal therefore give, separately on a neighborhood, a uniformly definite principal coefficient (reverse sign if needed). In dimension two \({\rm div}_g(\operatorname{cof}_g\nabla^2H)=-{\rm Ric}_g(\nabla H)\) distributionally. This follows by smooth approximation for \(C^{1,1}\) metrics. For a fixed metric merely induced by a \(C^2\) reference surface in a smooth chart, approximate that immersion in \(C^2\): the smooth metrics converge in \(C^1\), their intrinsic curvatures converge in \(C^0\) by the Gauss equation, and the divergence identity for the smooth approximations passes to the limit. One may approximate \(H\) in \(C^2\) at the same time. The height difference thus solves a scalar planar divergence-form elliptic equation with bounded drift. Local unique continuation, applied for the three independent \(e\), extends equality across that boundary point. Connectedness extends it to the whole positive component. See [Alessandrini, Strong unique continuation for general elliptic equations in 2D](https://arxiv.org/abs/1004.4527).

For a common first jet on an arc, tangential differentiation gives equality of the two second forms on its tangent direction. Their values there are nonzero with the same sign since \(K>0\). This gives local definiteness of the averaged height Hessian at the arc. The height difference and its first derivatives vanish on the arc, so its zero extension from either side solves the same local weak equation, with zero interface flux. Continuation gives an open patch of equality and hence the preceding result. For related curve rigidity under \(C^{2,1}\) hypotheses see [Ghomi and Spruck, Rigidity of nonnegatively curved surfaces relative to a curve](https://doi.org/10.1093/imrn/rny167).

The exact bound applies to retaining a **material** patch or jet of the specified positive region. It leaves open compressions that move the whole elliptic chamber relative to itself, changes of the original metric, and witnesses using other material marks. The direct displacement inequality remains valid without exact isometry.
