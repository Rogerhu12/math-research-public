# A closed radial metric for the transverse chiral boundary

Take [the actual chiral shoulder and its transverse parabolic exit](R940-the-open-chiral-shoulder-reaches-a-transverse-parabolic-port-with-a-single-scalar-matching-condition-for-the-positive-disk.md). The following construction closes its intrinsic metric at each pole and gives this same metric a thick rotational realization. Its boundary radius, derivative, and curvature at the outgoing circle are those of the real nonround Cauchy problem. The nonround embedding of the complementary disk is still to be found.

Use inward meridian arclength $\ell$, radius $J$, and a planar generating curve $(J,Z)$ with $J'=\cos\theta$, $Z'=\sin\theta>0$. In the rotational realization the cylinder radius is one and its half-height is $.025$. On its inherited negative shoulder, $Z'=\sqrt{1-(J')^2}$; use the same prescribed $J$ as in the actual nonround shoulder through the parabolic boundary. Take the actual outgoing ratio for $d_b(\ell)=c\cdot .7(1-e^{-125\ell})$. Intrinsic curvature on the positive side initially continues the same germ $K=d_b(\ell)^2(\ell-\ell_*)$. Develop $J_c''=-KJ_c$ there from the outgoing data. Within the first $.03$ of new arclength choose the meridional curvature
$$
 \theta'=(1-S)KJ_c/\sqrt{1-(J_c')^2}+2.6S .
$$
The smooth step goes from zero to one on arclength $(.006,.024)$ and is constant off this interval. The true metrics and all available radial derivatives coincide on a whole neighborhood of the outlet. On this short transition $J_c<1.025$, $|J_c'|<.136$, and $0\le K\le.494(.03)$. These bounds follow directly by integrating the positive-curvature equation for this short interval. The meridional curvature stays in $[0,2.6]$. It is strictly positive after the initial endpoint.

Let $(J_1,Z_1,\theta_1)$ be the resulting terminal data. Continue with the tangent angle as parameter, $d(J,Z)/d\theta=R(\theta)(\cos\theta,\sin\theta)$. Let $A=2.78$, $B=2.88$, $R_c=5/13$. Write $R=R_c(1-S)+R_pS$ where $S$ is now the smooth step on the angle interval $(A,B)$. In both places the normalized step is $e^{-1/t}/(e^{-1/t}+e^{-1/(1-t)})$ on $(0,1)$. Choose
$$
 R_p=-\frac{J_1+R_c\int_{\theta_1}^{\pi}(1-S)\cos\theta\,d\theta}
                 {\int_{\theta_1}^{\pi}S\cos\theta\,d\theta}.
$$
The denominator is strictly negative. This single scalar sets $J(\pi)=0$. For $\theta\ge B$ the exact profile is a round spherical piece $J=R_p\sin\theta$, so the pole is a regular interior point. In the positive disk $K=\theta'\sin\theta/J>0$. Reflect the completed meridian about the central waist plane.

## Complete geometry of this rotational realization

The [directed script](../scripts/r940_close_the_actual_chiral_parabolic_radial_metric_with_a_positive_rotational_disk_and_certify_its_reference_tube.py) takes the full previously admissible range $1\le J_*\le1.019$, $0\le J'_*\le.135$. The positive-arc initial tangent lies between $\arccos(.135)$ and $\pi/2+.078$. Enclose its transition integrals on 256 angle intervals by step monotonicity and directed trigonometric values. For every admitted input this gives
$$
 2.3827541<R_p<2.4806208,\quad Z_{\rm pole}<.8749371,\quad
 \max J<1.026571,quad 2\max|X|<2.697676 .
$$
In the negative and parabolic pieces $|\theta'|=|K|J/\sqrt{1-(J')^2}<.52$ and $\sin\theta/J\le1$. On the positive part $\theta'\le2.6$ by construction. Before $\pi/2$ the radius is bounded below by $.99$. For $\theta\ge\pi/2$, the pole condition and $R\ge1/2.6$ give $J(\theta)=\int_\theta^\pi R(a)(-\cos a)da\ge\sin\theta/2.6$. On the short launch interval the radius is likewise $>.99$. This controls the second principal curvature $\sin\theta/J$ everywhere, including the regular pole.

The outward Euclidean support is $J\sin\theta-Z\cos\theta$. The five lower enclosures in the script are $.9494003,.9430066,.8552259,.5895528,.4331690$ for the negative part, the launch, and the remaining three angle sectors ending at $1.9,2.4,\pi$. These use $J(\theta)=J_1+R_c(\sin\theta-\sin\theta_1)$ up to angle $2.4$, and for the last sector they use $Z(\theta)\ge Z(2.4)$ and $-\cos\theta\ge-\cos(2.4)$. The cylinder has support one. Consequently all parallels at signed distances $|s|<.284$ have positive ordinary radial support and nonsingular principal factors. Their radial projections are local diffeomorphisms on the closed sphere and hence are one-sheeted. At fixed projected direction the radial coordinate has strictly positive derivative in $s$, since its scalar product with the outward normal equals one. This is the registered whole-sphere normal-offset criterion with the identity matrix. It gives reach $\ge.284>D/10$.

Native run `48435933553`, job `148774589877`, artifact `16348088226`, ZIP SHA-256 `1b3bab3ab9abf71063dbc884a1b452c3e45978878be6842bb7ca9a0fb4b7268e`, read the measured outgoing member `924e27e626841b7346bf6c9aa043f4376f006644b9184402d1795bceba05facc`. In the nominal case $R_p=2.46830782956$, the complementary disk has meridian length $1.31973458660$, and its rotational pole height is $.85746028820$. The independent endpoint comparison gave $(J,J')=(1.01793386156245,.13309193610810)$. The stored nonround Dirichlet trace covers $[.20399238,.97421990]$, and the corresponding sampled inward trace covers $[.34608419,.55541672]$. These are the two functions of the nonround problem. The rotational reference has constant traces at this circle.

The position of the nonround terminal still depends on the free unprotected waist and the negative law. The positive profile can vary as well: sufficiently small smooth changes of the angle-radius function supported before $A$ preserve positivity and the strict inequalities; the same scalar pole equation determines the adjusted constant $R_p$. This supplies truly closed metrics during the boundary search. A remaining requirement is to match the complete positive disk to the true nonround terminal with one such metric, including the registered Neumann function.
