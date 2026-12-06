# A transverse cylindrical cap gives the closed annulus a thick initial filling and a long intrinsic route

Keep the entire initial planar section, the arclength clock and the four marks of [the complete moving annulus](../scripts/r940_evaluate_the_closed_plane_section_and_both_complete_rounded_caps_of_a_macroscopically_bending_euclidean_cylinder.py), with its [original directed geometry](../scripts/r940_certify_the_diameter_tube_and_rigid_quotient_for_a_whole_closed_four_mark_annulus_and_its_rounded_fillings.py). There is a different complete initial sphere, with diameter below $9.95351$ and reach greater than $.9976$, carrying that exact cylindrical belt and, on its two sides, eight genuinely moving material patches of both signs of Gaussian curvature. The true initial intrinsic distance between the two opposite midline marks ($u=\pi/2,3\pi/2,\ y=0$) exceeds $12.9817$. The previous planar filling gave a path shorter than $7.50$. The new filling can be smoothed to $C^2$ relative to the entire belt and these eight patches while retaining diameter below $9.95352$, reach greater than $.9975$ and the path bound $12.9816$.

The eight new patches have one explicit metric on the **whole** interval $.02\le\lambda\le1$. The rest of each cap is a genuine geometric initial filling with a well-defined metric. An isometric continuation of that remaining material is open.

## A compact core with two different cylinder faces

Write $\Gamma$ for the indicated $\lambda=1$ section in the $(x,z)$ plane, oriented from $(0,H)$ rightward and with the left unit normal $N$ outward. The established planar two-sided reach is $\rho\ge1.003$. Use its actual inward parallel $\Gamma_c=\Gamma-RN$, $R=1.001$, enclosing the planar disk $\Omega_c$. Its exterior set-reach is at least $\rho+R$. Put $B=3.42$ and take the solid
$$
 K=\{(x,y,z):(x,z)\in\Omega_c,\ y^2+z^2\le B^2\},\qquad
 S=\partial(K+R\mathbb B^3).
$$
This is the intersection of a cylinder around the given planar disk and a circular cylinder about the transverse $x$-axis. Along the upper half of the initial parallel, $z_c\ge0$ and $N_z\ge0$; reflection gives the reverse signs below. Indeed the upper-right quadrant has $T_x\ge0$ and $N_z=T_x$, and $d\Gamma_c/ds=(1+R\kappa)T$ has positive factor. Its height increases and then decreases to zero. This also applies at all vertical straight pieces. The other half follows by the actual material reflection.

At the two intersection edges, both outward unit normals therefore have nonnegative dot product. They are transverse because $|z_c|<B$. A unit proximal normal has the form $\alpha n_c+\beta n_B$ with $\alpha,\beta\ge0$ and $\alpha\le1$. The last relation follows by squaring its norm. For every $q\in K$,
$$
  n_c\cdot(q-p)\le |q-p|^2/[2(\rho+R)],\qquad n_B\cdot(q-p)\le0 .
$$
The first inequality is the planar support inequality of $\Omega_c$, trivially extended in $y$; the second is ordinary convexity. They prove the same quadratic upper bound for every proximal unit normal of $K$, including its smooth faces. At a nearest point $p$ of a point at distance $d<\rho+R$ outside $K$, the squared-distance difference to any other candidate $q$ is at least $(1-d/(\rho+R))|q-p|^2$. This proves the full exterior set-reach of $K$. Consequently the distance-$R$ level $S$ has reach at least $\min(R,\rho)=1.001$. Its interior core is a ball, since $\sqrt{B^2-z^2}$ is positive on $\Omega_c$ and the $y$ fibers are intervals. The distance sublevel retracts to $K$ by the unique foot and its boundary is a regular compact sphere. Equivalently the two graph faces, the cylindrical side and their two normal fans glue to a sphere.

Here are conservative bounds directly from the original section, in its true units. Its initial A endpoint satisfies $.995\le a_1\le1.011$ and $|z_1-[1.003+2.94-\pi(1.003)/2]|\le.008$. The first straight after A has length $.005$. Write $Z_c=H+z_1+.005$, so $3.38049<Z_c<3.39650$. The soft semicircle has maximum curvature $1/1.004$ and differs in position by at most $.009$ from the true translated circular comparison. The maximum height of its inward parallel is reached at horizontal tangent. Hence $\max|z_c|<3.40851$ and $\max|x_c|\le2.027$. Thus every point of the side has at least $.2800$ of open vertical half-width at its physical wall, while the hard belt uses only $.15$. The complete size bound is
$$
 D(S)\le2\big[1.001+\sqrt{2.027^2+3.42^2}\big]<9.95314 .
$$
A physical parametrization consists of the true side, the two roofs and the two edge fans. In each roof, if $x,z$ range in $\Omega_c$ and $z=B\sin\psi$, then
$$
 (x,\ \pm(B+R)\cos\psi,\ (B+R)\sin\psi)
$$
is the physical face. Each edge fan uses the normalized convex combinations of its two real normals at the **same** core edge point and adds $R$ times that unit vector to the point. These formulas give the complete body, including the nonplanar parts of its caps.

## Two solid disks that every route must pass

Let $\Delta x$ be the horizontal displacement of the true clockwise soft semicircle. Monotone turning from $\pi/2$ to $-\pi/2$ with absolute curvature at most $1/1.004$ gives $\Delta x\ge2(1.004)$ by integrating $\cos\theta\,ds$. It is at most $2(1.004)+.009$. Define $c=a_1+\Delta x/2$. The two edges of the inward parallel at the ends of that semicircle have abscissas $a_1+R$ and $a_1+\Delta x-R$. Thus $c$ is strictly between them and $c\ge1.999$. Throughout that piece the upper parallel has height at least $Z_c$, as is seen from the positive arclength factor and the symmetric turning angles. The vertical line segment $x=c,\ |z|\le Z_c$ lies in $\Omega_c$. The reflected line at $-c$ has the same property.

It follows that $K$ contains both true planar disks $x=\pm c,\ y^2+z^2\le Z_c^2$, since $B>Z_c$. Its $R$ parallel body contains the disks in those same planes of radius $Z_c+R$, all points of strictly smaller radius lying in its interior. A surface path from $(X,0,0)$ to $(-X,0,0)$ with $X=a_1+\Delta x$ must meet the two exterior regions in order. The outer path pieces have length at least $\sqrt{(X-c)^2+(Z_c+R)^2}$ each; the middle piece has length at least $2c$. Hence **every** surface path between the two marked midline points has length greater than
$$
 2\sqrt{1.004^2+(3.38049+1.001)^2}+2(1.999)>12.9880 .
$$
The explicit route along each vertical wall to the level $y=B$, across the radius-$R$ quarter at $z=0$, then along the roof generator on that same plane, gives the separate upper bound $2B+\pi R+2(X-R)<14.05$. Thus the original fully extended terminal return with chord greater than $17.4635$ remains excluded for this particular initial filling. A softened terminal return is tested against the new interval. For endpoints at $y=\pm.15$ on the same opposite stations the transverse term $Z_c+R$ becomes at least $Z_c+R-.15$.

## Eight mixed-curvature patches on one metric

Use the even compactly supported height
$$
 q(y)=.00018(1-v^2)_+^3,\qquad v=2(|y|-.18)/1.50-1 ,
$$
zero away from $.18<|y|<1.68$. With $q$ so extended define the actual global spatial map
$$
 \Phi_\lambda(x,y,z)=
 \left(x,\int_0^y\sqrt{1-q'(t)^2/\lambda^2}\,dt,\ z+q(y)/\lambda\right).
$$
It is a proper $C^2$ diffeomorphism throughout $.02\le\lambda\le1$ by its strictly positive second-coordinate derivative. It fixes the complete original hard belt in an open neighborhood. On all four original A arcs for $0\le s\le1.2$, the actual wall is available past $|y|=1.68$. At the initial state its center height is bounded by $H+1.003[1-\cos(1.2/1.003)]<1.66$. The same estimate holds before adding any later caps, since the traced upper A height only decreases; the finitely extended wall segments alone define the moving patches. They meet the hard wall on an open collar.

In the true quadrant arclength, write $z_s=\lambda p(s)$ on a reflected A segment, with $p=\pm\sin\alpha$. Then for the image of that segment times the $y$ interval the **three** material Gram entries are exactly
$$
  g_{ss}=g_{yy}=1,\qquad g_{sy}=p(s)q'(y)
$$
at every phase. Direct differentiation of the two unit generators gives the intrinsic and physical Gaussian curvature
$$
 K(s,y)=\frac{p'(s)q''(y)}{(1-p(s)^2q'(y)^2)^2}.
$$
The strict interior of every active patch includes both curvature signs. The actual material points and tangent planes move, and there is no phase-dependent material relabeling.

The complete changed initial body is $\Phi_1(S)$. On all of space $|q'|\le.00048,\ |q''|\le.00192$. The exact formulas for the second coordinate give $\|D\Phi_1-I\|<.000482$ and $\|D^2\Phi_1\|<.001923$. Applying the two-sided chord inequality to every source pair yields
$$
 \operatorname{reach}(\Phi_1 S)\ge
 \frac{(1-.000482)^2(1.001)}
 {1+.000482+(1.001)(.001923)}>.99763 .
$$
Indeed after a change $A=D\Phi$ the normal is $A^{-T}n/|A^{-T}n|$; Taylor's inequality adds at most $\|D^2\Phi\|\,|\Delta|^2/2$ before the denominator comparison. The displacement is less than $.000181$ since the horizontal integral's lag on each half-line is bounded by $1.5(.00048)^2$. The diameter is therefore below $9.95351$ and the marked initial route lower bound decreases by at most the factor $1-.000482$, giving $12.9817$. The upper route remains shorter than $14.06$. All four unchanged hard marks retain their existing full rigid-quotient lower bound $3.01089864>.3(9.95352)$ for a terminal curve preserving the original A marks.

The complete closed initial reference has $C^{1,1}$ junctions only along the rounded joins; the portions just used as common material have their own genuine $C^2$ open collars. Apply the [relative smoothing theorem](R940-a-complete-positive-reach-initial-skin-can-be-smoothed-relatively-to-its-actual-hard-open-patches-with-arbitrarily-small-geometric-loss.md) there with arbitrarily small geometric loss. Its normal graph has induced metric arbitrarily close to that of the original by the signed-distance mollification and its uniform gradient and height bounds. Choosing the loss small preserves the stated path and diameter bounds.

## Physical fields

The [arbitrary-coordinate evaluator](../scripts/r940_price_the_complete_cross_cylinder_cap_and_its_true_finitely_moving_mixed_curvature_material_tongues.py) has source blob 9cf2a88ed53c08c623054569683fac40e90f3a5c, commit 6057bce551c37a7fe1f555d16faf55ba4cca7f62. Run 47681416974, job 146183102344, evaluated all six spatial traces on 101,904 wall points, 101,904 fan points and 288,508 roof points of the changed initial body. Their maximum sampled absolute principal curvatures were $.997010$, $1.000311$, and $.227990$. Six phases each used 35,784 marked points on the new tongues; the common Gram discrepancy was at most $3.34\,10^{-16}$, and both signs of $K$ reached absolute value $.0019137458$. The all-domain geometric and common-patch statements above come from the formulas. Artifact 16000996677 (30,012,543 bytes, SHA-256 3e28c01e62383fd8fc11c3719fb452210cd5dc72305c99056b19467cd5c26c18) retains all these new six-jets in their original material coordinates. The cap interior between the common patches and the opposite roof has its own evolving-metric problem.
