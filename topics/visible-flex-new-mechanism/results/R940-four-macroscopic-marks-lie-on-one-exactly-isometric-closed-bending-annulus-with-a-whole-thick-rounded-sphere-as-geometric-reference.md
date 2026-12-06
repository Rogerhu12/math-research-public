# Four macroscopic marks on one exactly isometric closed bending annulus

The explicitly parametrized annulus in this note has one flat metric for all phases. Every phase has reach at least \(1.003\). It already contains all four true material marks. Their endpoint displacement in the full Euclidean quotient exceeds \(3.01089864\). Both remaining boundary components are complete plane curves. A separate, explicitly rounded closed sphere contains the annulus as an unchanged open belt and has reach at least \(1.001\), initial diameter below \(9.93012802\), and terminal diameter above \(17.46350144\). The metric of its physical caps changes. The initial cap of this particular rounded reference gives a short path proving that its literal metric cannot serve as the common closed metric.

## A fixed-length, simple closed plane curve

Use coordinates \((x,z)\), and put
\[
 R_0=1.003,\quad R_1=1.004,\quad R=1.001,\quad
 d_0=.004,\quad d_1=.003,\quad S=2.94,\quad H=1.016,\quad e=.010,\quad w=.15 .
\]
Let \(J(v)=v^4(5/2-3v+v^2)\) on \([0,1]\), so \(J'=10v^3-15v^4+6v^5\) and \(J(1)=1/2\). Write \(b=R_0\pi/2-d_0/2\). The quarter-turn angle \(\alpha(x)\) increases as \(x/R_0\) for \(0\le x\le b\), continues as \([b+d_0(v-J(v))]/R_0,\ v=(x-b)/d_0\), up to \(x=b+d_0\), and then equals \(\pi/2\). For \(.02\le\lambda\le1\), start at \((0,H)\) and integrate the unit tangent
\[
 T_\lambda(x)=\left(\sqrt{1-\lambda^2\sin^2\alpha(x)},\ \lambda\sin\alpha(x)\right),\qquad 0\le x\le S .
\]
Call the resulting endpoint \((a_\lambda,H+z_\lambda)\) and its tangent angle \(\theta=\arcsin\lambda\). Thus \(z_\lambda=\lambda z_1\). The curvature magnitude is at most \(1/R_0\), since the ratio \(\lambda\cos\alpha/\sqrt{1-\lambda^2\sin^2\alpha}\) is at most one. At \(\lambda=1\) set the curvature equal to zero on the final straight subinterval. Uniform continuity through this endpoint phase follows by separating a neighborhood of \(b+d_0\), where \(\alpha'\to0\), from the part where the denominator is bounded below. This gives a family continuous in the spatial \(C^2\) topology.

The soft part of the quadrant has one material length \(L=H+z_1+\pi R_1+d_1+e\). It starts with a straight part of length \(u\), turns clockwise from \(\theta\) to \(-\pi/2\), then descends vertically for length \(v\) to the line \(z=0\). Prescribe absolute curvature \(J'(t/d_1)/R_1\) in the first \(d_1\) of the turn, \(1/R_1\) in its middle and the reversed ramp in the last \(d_1\). Its length is \(A=R_1(\theta+\pi/2)+d_1\) and its change of direction is exactly \(\theta+\pi/2\). Write the turn displacement as \((D_x,D_z)\). The two straight lengths are
\[
 u={L-A-H-z_\lambda-D_z\over 1+\sin\theta},\qquad
 v=H+z_\lambda+u\sin\theta+D_z .
\]
The angle clock is symmetric under reversal, so its displacement bisects the two terminal tangents and \(D_z\le0\). Comparing the two ramps with the length-\(d_1/2\) circular subarcs they replace gives
\[
 |(D_x,D_z)-R_1(1+\sin\theta,-\cos\theta)|\le3d_1 .
\]
The middle arc agrees up to a fixed translation. The same bound from the corresponding ideal semicircle also holds along the first or last ramp by the subarc-length estimate. Consequently \(u\ge0\), \(v\ge H-R_1-3d_1>0\), and \(u_1=e/2\).

This right upper quadrant has arclength \(S+L\). Reflect it in \(z=0\) with arclength reversed, then reflect the resulting half in \(x=0\) with arclength reversed. It gives a closed curve \(C_\lambda\) of fixed circumference \(P=4(S+L)\). The center of the original graph has horizontal tangent and even curvature. The rightmost reflection station has an open vertical straight, so the joins have matching material two-jets. The source uses \(u_{\rm mat}\in\mathbb R/2\pi\mathbb Z\) increasing from the upper center, with speed \(P/(2\pi)\).

## The entire normal strip

Orient the curve starting rightward from \((0,H)\), so the left unit normal \(N\) is outward. In each upper-right quadrant the \(x\) coordinate is nondecreasing. Height increases then decreases to zero, with the decreasing part wholly after the increasing part. Constant-\(x\) intervals are traversed once with one vertical tangent, and the initial and final lines of the quadrant meet only at their declared reflection stations. For every signed \(h\) with \(|h|<\rho=\min(R_0,R_1,H)=1.003\), the planar parallel \(C_\lambda+hN_\lambda\) has derivative \((1-h\kappa)T\) of strictly positive relative speed. Its top starting height is \(H+h>0\); its right endpoint still has height zero and the outward normal is horizontal there. Thus the same monotonicity and strict quadrant separation hold for the entire parallel curve, including when the original upper graph has a vertical straight at \(\lambda=1\). Reflection gives an embedded Jordan curve at every \(h\).

All these parallel curves are nested with strictly outward normal speed one. For any compact interval of offsets, the inverse function theorem and compactness of each embedded level give local strict inclusion of the bounded Jordan domains for successive offsets. A finite subdivision transports this inclusion to any two distinct levels. The normal map is consequently injective on the whole open strip. A nearest point to a compact regular plane curve satisfies normal orthogonality. The preceding strip gives \({\rm reach}(C_\lambda)\ge\rho\). The product
\[
 F_\lambda(u_{\rm mat},y)=
  (C_{\lambda,x}(P u_{\rm mat}/2\pi),\,y,\,C_{\lambda,z}(P u_{\rm mat}/2\pi)),\qquad |y|\le w
\]
has the exact common metric \((P/2\pi)^2du_{\rm mat}^2+dy^2\). Nearest-point minimization splits between the planar curve and the closed interval. This also proves reach at least \(\rho\) for the complete annulus as a set including both boundary circles.

## An actual complete geometric sphere

Let \(\Omega_\lambda\) be the closed bounded planar region, \(D_\lambda=\{x\in\Omega_\lambda:\operatorname{dist}(x,\partial\Omega_\lambda)\ge R\}\), and \(K_\lambda=D_\lambda\times[-w,w]\) in the corresponding planar and perpendicular coordinates. The inner offset is a Jordan disk, and \(\Omega_\lambda=D_\lambda+R B^2\). Indeed the normal strip foliates the removed collar and the true inner rolling disks stay in \(\Omega_\lambda\).

The exterior reach of \(D_\lambda\), regarded as a closed set, is at least \(\rho+R\). Every point inside the removed collar has its one nearest point on the interior parallel by the normal strip. For a point outside \(\Omega_\lambda\), every path segment to \(D_\lambda\) must cross the outer curve and spend length at least \(R\) thereafter, so the distance to \(D_\lambda\) is at least the distance to \(\Omega_\lambda\) plus \(R\). In the range strictly below \(\rho+R\) the unique nearest outer point gives equality by following its inward unit normal another \(R\). Equality for another candidate forces this same collinear continuation. The normal-strip argument on the removed collar can also be obtained from the 1-Lipschitz signed distance and its equality condition on the segment to the inner parallel. Cartesian product preserves the same set-reach bound for \(K_\lambda\).

The closed body \(K_\lambda+R B^3\) has boundary a \(C^{1,1}\) sphere. For a closed set of reach at least \(\rho+R\), its positive distance level \(R\) has reach at least \(\min(R,\rho)\): in this smaller two-sided neighborhood the nearest point of the core is unique, and the required point on the level lies on that same normal ray. Equivalently, distance to the core is smooth to first order throughout the open normal region, its normalized gradient rays continue to any smaller positive distance below \(\rho+R\), and equality in the distance lower bound forces the same ray. Thus all closed surfaces here have reach at least \(R\). On \(|y|<w\) they agree identically with the marked annulus. Each quarter roll has the formula
\[
 \big(C_\lambda(s)-R(1-\cos\phi)N_\lambda(s),\
       \pm(w+R\sin\phi)\big),\qquad 0\le\phi\le\pi/2,
\]
with the components understood in planar and perpendicular order. The two remaining faces are exactly \(D_\lambda\) in the planes \(y=\pm(w+R)\). The embedded inner parallel varies continuously with the phase; a planar isotopy of these Jordan disks supplies a fixed topological disk parametrization of the caps. Relative spatial smoothing from the common positive reach can preserve, for example, the open subannulus \(|y|<w/2\) and its true four marks while giving a closed \(C^2\) geometric family with arbitrarily small losses in the strict reach and diameter margins. The deformation of the two cap metrics remains an independent requirement.

## Directed diameter, marked displacement and a real cap obstruction

The initial smoothed upper generator differs from its radius-\(R_0\) ideal quarter circle followed by a vertical tangent only within a material interval of length \(d_0\) in its tangent and hence by at most \(2d_0\) in its endpoint position. Thus \(a_1\le R_0+2d_0\) and \(\left|z_1-(R_0+S-\pi R_0/2)\right|\le2d_0\). The initial soft turn is a perturbed semicircle. The entire initial plane curve lies in the convex hull of four disks of radius \(R_1+3d_1\) centered at
\[
 (\pm(a_1+R_1),\ \pm(H+z_1+e/2)).
\]
The initial straight sections and the original graph are included by the corresponding enclosing rectangle and the two horizontal support extensions of those four disks. This gives planar diameter \(D_p<9.92444999\). Every point of \(D_1\) has its radius-\(R\) disk inside \(\Omega_1\), hence \({\rm diam}(D_1)\le D_p-2R\). Therefore
\[
 {\rm diam}(K_1+RB^3)\le 2R+\sqrt{(D_p-2R)^2+4w^2}<9.93012802 .
\]

Take the material points \(y=0\) at the four copies of \(x=S\) in the original generators. Their coordinates are \((\pm a_\lambda,0,\pm(H+z_\lambda))\) with the same two signs attached to each material label for every \(\lambda\). The four-point mean is zero. Its cross covariance between the two endpoint states is diagonal with nonnegative entries. Thus any \(O(3)\) matrix and translation have root-mean-square error at least \(\sqrt{(a_{.02}-a_1)^2+(z_{.02}-z_1)^2}\). The identity attains that error at every one of the four labels. Using \(a_{.02}\ge S\sqrt{1-.02^2}\) gives a lower bound \(3.01089864\). This exceeds \(0.3\) times the complete initial diameter by more than \(0.03186024\).

At \(\lambda=.02\) the two right/left midline stations \(u_{\rm mat}=\pi/2,3\pi/2\) have separation \(2(a_\lambda+u\cos\theta+D_x)>17.46350144\). Thus the complete geometric family has endpoint unmarked Hausdorff distance modulo all rigid motions greater than \(3.76668671\). The initial horizontal cap of the rounded body gives a path between these same labels of length at most \(2w+\pi R+2(x_{\max,1}-R)<7.49873425\). The inner planar disk contains that horizontal segment at \(z=0\): the inward parallel has one rightmost vertical intersection interval and its left reflection there, and the entire central segment lies in its bounded Jordan domain. The path uses a vertical wall, a quarter roll at each end and this straight segment. Consequently the terminal metric, compared with the literal initial rounded-cap metric, must have a largest relative length-squared excess exceeding \(4.42358\) somewhere in any motion preserving these same initial paths and terminal labels. A new initial cap metric or a different terminal return is required for a common-metric completion.

## Reproducible physical fields

The [arbitrary-parameter evaluator](../scripts/r940_evaluate_the_closed_plane_section_and_both_complete_rounded_caps_of_a_macroscopically_bending_euclidean_cylinder.py) exposes \(\texttt{curve}(u,\lambda)\), \(\texttt{cylinder}(y,u,\lambda)\), and \(\texttt{rounded}(u,\phi,\lambda,\texttt{side})\). The [directed high-precision checks](../scripts/r940_certify_the_diameter_tube_and_rigid_quotient_for_a_whole_closed_four_mark_annulus_and_its_rounded_fillings.py) evaluate the analytic bounds above. Run 47679845980, job 146178097635, completed successfully. Artifact 16001005159 contains nine physical fields, the rounded cap rims, the true marked clock and all directed scalar outputs. The 19,560,370-byte ZIP has SHA-256 06a07b8cdbf42a5f13d5fdf72441a162c8e870029cbd6a9806c211aed0c9d73d.

## A common-metric cap with parallel plane coordinate circles

There is a restriction for an arbitrary cap metric \(E\,du^2+2F\,du\,dv+G\,dv^2\) when its complete material circles lie in parallel planes. Suppose in an ambient orthonormal frame for each phase the immersion is \((C_t(u,v),h_t(v))\), where \(u\) runs around an embedded regular plane curve. At a fixed latitude write \(a=\sqrt E\), \(T=C_u/a\), take its continuous oriented plane normal \(n\), and set \(C_v=(F/a)T+w_t n\). Let \(\kappa_t\) be its signed planar curvature. The equations
\[
 w_t^2=G-F^2/E-h_t'(v)^2,\qquad
 a\kappa_t w_t=\partial_u(F/a)-a_v
\]
follow from the metric and the \(u,v\) mixed derivatives. Assume the motion is continuous including the first spatial derivative. At this latitude \(c_t=h_t'(v)^2\) is constant through the connected family. Indeed, if it varied, take its values on an open interval strictly below a larger attained value. There \(G-F^2/E-c\) is uniformly positive on the whole circle, so \(w_t\) has a single nonzero sign around each loop. The turning theorem gives
\[
 \left|\int {\partial_u(F/a)-a_v\over\sqrt{G-F^2/E-c}}\,du\right|=2\pi .
\]
The integral is real analytic for all \(c<\min_u(G-F^2/E)\). Its square would be constant there by analytic continuation, but the integral tends to zero at \(c\to-\infty\). This proves the claim. Where \(w_t\ne0\) its sign is now continuous and fixed across phases, so the signed curvature is fixed there as well. At a latitude where \(w_t\) is nonzero everywhere the entire plane curve is congruent through the motion by its fixed arclength and curvature. This allows free regions with zero in-plane normal speed, as in the original cylinder, and it does not constrain a general cap whose coordinate circles leave the parallel-plane ansatz.
