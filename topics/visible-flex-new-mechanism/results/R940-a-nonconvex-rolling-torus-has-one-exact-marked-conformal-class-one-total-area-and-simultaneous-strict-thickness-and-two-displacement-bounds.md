# A thick rolling torus with one exact marked conformal class and one total area

**Material registration.** The reported two-mark lower bound uses the explicitly chosen material map. The [spatial symmetry and material phase theorem](R940-the-spatial-involutions-of-the-rolling-torus-lock-both-material-phases-in-any-exact-continuous-common-metric.md) shows that the moving meridional phase used for this witness is incompatible with a continuous exact common metric on these symmetric surfaces. The diameter, reach and conformal-class statements retain their original hypotheses. The displacement in the symmetry-compatible registration is a separate physical measurement.


**Proved.** There is a continuous family of $C^2$ embeddings of a fixed marked two-torus, with a common rectangular conformal class and one total area, such that
$$
D_0<9.94942736,\qquad {\rm reach}(F_t)>.1D_0+.00134555 .
$$
At the same terminal time the material displacement modulo translations and all of $O(3)$ exceeds $3.07685060$, and the image displacement modulo the same rigid motions exceeds $.01229198$. In the common flat coordinates every metric is $h_t(x)Q$ with one fixed determinant-one matrix $Q$. Equality of the positive functions, and a part-per-million bound for their differences, remain open.

## The actual spatial construction

Use the [closed rolling tube](R940-a-complete-thick-torus-has-simultaneous-visible-and-material-motion-after-a-shear-of-its-convex-meridian-cores.md). Its horizontal spine has side length $.36$, bend radius $B=2.148$ and the original curvature ramps of length $10^{-4}$ at the ends of each half-turn. Use side height $.00003\sin^6(\pi v/.36)$. The meridian curvature radius in normal angle is
$$
\rho=r_0+A\cos^{768}\theta,\qquad r_0=1.012,\qquad A=2.023\,4^{384}/{768\choose384},\qquad L=2\pi(3.035).
$$
Its two semidiameters are $X=r_0+A/769<1.10340111$ and $Y=r_0+A\int_0^{\pi/2}\cos^{769}\theta\,d\theta>4.18765550$.

Take rolling radius $R=1.003$ and zero shift of the spine. Modify the midpoint of each half-turn where its tangent is perpendicular to $y=0$. Set $\delta=10^{-4}$ and $\eta(t)=t^3(10-15t+6t^2)$. Before this midpoint replace the last length $\delta/2$ of constant curvature by a segment of length $\delta$ with curvature $\eta(1-s/\delta)/B$. Both turn through $\delta/(2B)$. After the midpoint use the reversed increasing ramp. Insert a straight segment of length $\ell$ between the two ramps. Reflection in $y=0$ and central inversion give the other halves. The tangent advances by exactly $\pi$ on each half-spine, and the two opposite tangent functions integrate to zero over the full period. Curvature and its first two derivatives match. The centers of the straight inserts lie in $y=0$.

For $0\le\beta\le.048$, sweep the inward $R$-parallel of this meridian around the spine. Apply $(x,y,z)\mapsto(x+\sin\beta\,z,y,\cos\beta\,z)$ to the entire resulting solid, and then take its Minkowski sum with a closed ball of radius $R$. Its boundary is the raw torus. The reduced meridian is strictly convex since $\rho-R\ge.009$. At the inserts the surface consists of straight cylinders perpendicular to $y=0$. The planar section is the sheared reduced oval plus a round disk of radius $R$. Its circumference satisfies
$$
P_\beta\le (L-2\pi R)\sqrt{1+\sin(.048)}+2\pi R<19.372180.
$$
At zero shear the inward and outward offsets exactly recover the original entire meridian.

Before adding the side ripple, the new spine is convex and has curvature at most $1/B$. Its inward rolling radius is at least $B$ for every $\ell$. On chords of length at least $.4$, apply the two-point comparisons in the [original spine proof](R940-a-complete-thick-torus-on-a-nonconvex-spine-has-exact-meridian-distances-and-a-periodic-binormal-continuation-of-nine-moving-marked-ovals.md) with position error $.00003$ and normal error $4\pi(.00003)/.36$. For shorter chords the old convex arc has length at most $2B\arcsin((.4+.00006)/(2B))$. The ripple multiplies this upper bound by at most $\sqrt{1+(4\pi(.00003)/.36)^2}$. Its outward signed curvature is at most $4(.00003)(\pi/.36)^2$, because the positive part of the second derivative of $\sin^6 x$ is below four; the absolute derivative of second order is at most six. The two comparisons therefore give inward spine rolling radius above $2.1201$ and outward radius above $40$. These estimates allow both new convex ramps and the new straight parts.

The signed-distance remainder on the reduced solid in the rolling-tube proof gives exterior reach for the sheared core at least
$$
(2.1201-(X-R))\cos^2(.048)>2.01504907>2R .
$$
Every signed displacement of size less than $R$ on the rolled boundary lies on a unique exterior core normal fiber at distance in $(0,2R)$. Thus the raw surfaces are embedded, have torus topology and have global reach at least $R$.

## The period equation on the whole family

Write $\mathcal R(\beta,\ell)=1/E_{11}(\beta,\ell)$ with both normalized harmonic periods equal to one on their respective generators. Reflection in $y=0$ reverses the longitude and preserves the meridian. The normalized longitudinal harmonic coordinate is constant on each fixed circle. Its two constants differ by $1/2$ modulo one, as can be seen by doubling a longitudinal path between the circles. The energy matrix is diagonal; its determinant is one by the Hodge star, so $\mathcal R=E_{22}$.

On cutting at the fixed circles, each half has voltage difference $1/2$. If its capacity for voltage difference one is $C$, then $E_{11}=C/2$ and $\mathcal R=2/C$. Adding $d$ to each insert adds two flat half-cylinders of length $d/2$ and circumference $P_\beta$ to a half. Use a scaled old minimizing voltage in its original region and linear voltages between constant values on the new ends. Minimization over the joining voltages gives
$$
\mathcal R(\beta,\ell+d)\ge\mathcal R(\beta,\ell)+2d/P_\beta .
$$
This competitor does not presuppose uniform flux at the join. Compare the reflected-cylinder method on a different torus in [R1139](../../visible-flex-larger-amplitude/results/R1139-a-joint-return-of-the-two-marked-exits-at-one-rectangular-conformal-modulus-with-a-pointwise-grip-on-the-same-closed-images.md). Here the actual closed surfaces and quantitative geometric bounds are different. The energy is continuous jointly in $(\beta,\ell)$. Pull back using normalized spine coordinates; the two curvature ramps have matching zero jets at their midpoint when $\ell$ tends to zero. Uniform convergence and uniform ellipticity of the metric imply continuity of the variational minima.

Put $q=\sin(.048)$ and $f=1+2.75q^2$. The [new directed calculation](../scripts/r940_certify_a_real_straight_period_control_on_the_nonconvex_rolling_torus_together_with_its_area_and_both_macroscopic_motions.cpp) uses the exact matrix formula from the [paired physical conductivity proof](R940-the-two-opposite-physical-shears-of-the-rolling-torus-have-a-complete-quadratic-conductivity-and-period-bound.md), now for radius $1.003$. For every azimuth, every meridian angle, every $-1/40\le k\le1/B$ and every $|\beta|\le.048$, the mean conductivity of the opposite shears is bounded above by $fI$. The mean physical area factor lies in $[1-3q^2,1+3q^2]$. This factor for each single shear is $\sqrt{\det G}\det\Lambda$ in the cited formula. Reflection in the original spine plane exchanges the two shears. Integrating gives
$$
\mathcal R(0,0)/f\le\mathcal R(\beta,0)\le f\mathcal R(0,0),\qquad
(1-3q^2)A_0^b\le A_\beta^b\le(1+3q^2)A_0^b ,
$$
where $A_\beta^b$ is the raw area without the inserts.

Choose fixed target $f\mathcal R(0,0)+.0001$, strictly above every zero-insert resistance. There is a unique positive length $\ell(\beta)$ achieving it. The roots are continuous by joint continuity, strict increase and a common bounded bracket. At zero shear the area form is $\rho(\sigma+jx)\,dv\,d\theta$ and $\int\rho x=0$ by central symmetry. Thus $A_0^b=LS$, where $S$ is the new spine length before the inserts. The unit-period trial meridian form $ds_{\rm mer}/L$ has energy $S/L$. Hence $\mathcal R(0,0)\le S/L<.74552069$. Bounding the side lengths with the stated slope gives $271.10455479<A_0^b<271.10456233$. Consequently
$$
\ell(0)\le L[(f-1)S/L+.0001]/2<.04595735,\qquad
\ell(\beta)\le P_{\max}[(f-1/f)S/L+.0001]/2<.09211753 .
$$

## All-time normalization and the same terminal witnesses

Scale each entire raw torus by
$$
b_\beta=\sqrt{\frac{A_0^b+2L\ell(0)}{A_\beta^b+2P_\beta\ell(\beta)}} .
$$
All areas are equal. The harmonic forms and their energies are unchanged by this uniform scale. The Hodge star pairs the two normalized forms up to a constant. Their holomorphic combination has no zeros on a torus, as the canonical divisor has degree $2g-2=0$. Integration gives a conformal local diffeomorphism to the flat period torus; it has primitive marked periods and degree one, hence is a diffeomorphism. The constant rectangular periods are now the same for all $\beta$. After fixing the additive constants, uniform elliptic regularity gives continuity of the harmonic maps and their inverses in spatial $C^2$. In normalized coordinates the surfaces are at least $C^{3,\alpha}$, $0<\alpha<1$, from the two matching curvature derivatives. Continuous addition of a flat translation is allowed.

At matched spine tangent angle the extra arclength per bend is a positive measure of mass $\delta+\ell$, with support within $\delta/(2B)$ of its central tangent. Its atom $\ell$ is vertical in the spine plane. The other additional length changes the horizontal position by at most $\delta^2/B$ and, after centering the halves, the vertical position changes by at most $(\delta+\ell)/2$. The meridian uses exactly the same normal angle. The old proof of $D_0<9.903370$ needs only the side position and slope bounds verified above. Therefore $D_0\le D_b+\ell(0)$ where $D_b=9.903370+\delta+2\delta^2/B$.

If $A_l,A_u$ bound $A_0^b$ and $l_m$ bounds the root uniformly, then
$$
b_\beta\ge\sqrt{\frac{1+2L\ell(0)/A_u}{1+3q^2+2P_{\max}l_m/A_l}} .
$$
After multiplying by $R$ and subtracting $(D_b+\ell(0))/10$, the lower bound is concave in $\ell(0)$. Testing both endpoints of its certified interval proves the strict reach margin above. Also $.99011284<b_\beta<1.00670997$ for all phases.

Choose the two vertical extrema of an initial fixed reflection circle. Their physical distance is $2Y$. They differ in flat coordinates by $(0,d)$ for some $d$. On a terminal fixed circle take the coordinate along the sheared long axis as a periodic function $z(\theta)$ of the flat meridian coordinate. The function $z(\theta+d)-z(\theta)$ has mean zero. At any of its zeros the corresponding two section points have identical long-axis coordinate. Their distance is bounded by the perpendicular width, at most $2[R+(X-R)\cos\beta]\le2X$ before scaling. Indeed projection on $(\cos\beta,0,-\sin\beta)$ multiplies the horizontal projection of the reduced oval by $\cos\beta$. Choose the terminal flat translation sending the ordered initial pair to this pair, and interpolate continuously in the flat torus. The change of the registered chord gives the lower bound $Y-b_{\max}X$ against all orthogonal transformations and translations. It exceeds $.3D_0$ by $.09202240$.

At the same endpoint the right midpoint spine coordinate is at least $x_c=B+.18-.0003$. The inserted tangent-angle mass on the first half of that bend has nonnegative horizontal component. Use the top point of the reduced oval on this section and its centrally opposite point. Since $\operatorname{diam}(K+RB)=\operatorname{diam}(K)+2R$ for a compact solid,
$$
D_{\rm end}\ge 2b_{\min}\left[R+\sqrt{(x_c+(Y-R)\sin(.048))^2+((Y-R)\cos(.048))^2}\right]>9.97401131.
$$
The image Hausdorff distance modulo rigid motions is at least half the diameter change.

Native run 47906508015, job 146932318806, visited 172527 boxes, accepted 86264 and left zero unresolved. The [final scalar inequalities](../scripts/r940_price_the_full_straight_period_control_and_its_actual_initial_and_terminal_geometric_margins.py) were evaluated with 128-bit Arb. Integer source fb7613a6170b583207abe2a0b15a2b85c9e10bbc, blob 3549313e3b2d8c7582a519b8a81aa0e012ad21eb. Scalar source 88c3b8db00d7e3db3f224f62e6d6727a1dff0f04, blob 585ea5ee11c2fee830d13b8f75f918dec8191690. Trigger bad43e8ff9245446a9e5197db6db96b21af5fd66. Artifact 16099356589, 1063 bytes, SHA-256 1eb34c4252f241e8111f389ace49ba9752ce0f8fdb14084949f8ead74e6cc342.


## Which physical control the remaining density requires

The two straight cylinders are the two full open flat components. Indeed the core's two principal directions before the shear give Gaussian curvature zero precisely where the spine curvature or the meridian normal's horizontal component is zero. Invertible affine transformation preserves the rank of the second fundamental form. Parallel displacement through a regular normal neighborhood preserves that rank, too. Outside the two inserts, the additional zeros are curves with empty interior. The two cylinders have identical circumference and width. Their intrinsic isometry types must be fixed even if an isometry interchanges them. Hence a common exact metric would require $b_\beta P_\beta=L$ and $b_\beta\ell(\beta)=\ell(0)$. Substituting these in the equal-area equation eliminates the inserted length entirely:
$$
 A_\beta^b/(S L)=(P_\beta/L)^2 .
$$

In fact this equality fails for every positive shear of this fixed base spine. Put $q=\sin\beta$, let $n$ be the horizontal spine normal's $x$-component, and set $h=1-2qn\sin\theta\cos\theta-(1-n^2)q^2\cos^2\theta$. In the native area formula the terms proportional to spine curvature change sign on $\theta\mapsto\theta+\pi$. The remaining integrand per unit spine arclength is $(\rho-R)\sqrt h+R\cos\beta/h$. The quadratic form of $h$ on $(\cos\theta,\sin\theta)$ has determinant $\cos^2\beta$, so the second summand integrates exactly to $2\pi R$. Thus
$$
 J(n)=2\pi R+\int_0^{2\pi}(\rho-R)\sqrt h\,d\theta,\qquad
 A_\beta^b=\int_{\rm base}J(n)\,ds,\qquad P_\beta=J(1).
$$
The tangent-line bound $\sqrt{1+v}\le1+v/2$ gives $J(n)\le L-(1-n^2)q^2W/2$, where $W=\int(\rho-R)\cos^2\theta\,d\theta$. The two convex turning arcs each traverse a full half-circle with $ds\ge B\,d\phi$, so $\int(1-n^2)ds\ge\pi B$. The side sections add a nonnegative integral.

For $P_\beta$ pair $\theta$ with $-\theta$. Its square-root factor is $m(x)=\sqrt{(1+\sqrt{1-x^2})/2}$ with $x=q\sin2\theta$. Here $1-m=x^2/[2(1+m)(1+\sqrt{1-x^2})]<.126x^2$ on $0<|x|\le.048$. Write $C_k={2k\choose k}/4^k$. The moments are $W=\pi(r_0-R)+2\pi A C_{385}>12.72$ and $M=\int(\rho-R)\sin^2 2\theta\,d\theta=\pi(r_0-R)+8\pi A C_{385}/772<.095$. These bounds use $A C_{385}=2.023(769/770)$. Consequently
$$
 A_\beta^b/(S L)\le1-\frac{\pi B W}{2SL}q^2<1-.15q^2,\qquad
 (P_\beta/L)^2\ge(1-.126Mq^2/L)^2>1-.002q^2.
$$
This intrinsic distinction concerns exact isometry on this particular one-parameter physical family. An approximate Gram field need not identify its zero-curvature sets. To retain the open flat components under a new exact construction, an additional change of the curved base surface must correct the normalized base area; adjusting only the straight lengths cannot do so.
