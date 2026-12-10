# R1571. A complete quadratic-radius saddle with a uniform normal tube, and closed macroscopic geometric caps

**Scope.** This gives a complete noncompact embedded common-metric family with a two-sided normal tube on its entire two ends. A fixed open part of that same family is installed on one closed material sphere for all times. On the closed sphere the actual initial diameter is below $2.90$, all-time reach is at least $.30$, full Euclidean material displacement is at least $.59$, and the endpoint images are noncongruent. The central band and both entire rounded caps carry their exact common metrics. The intervening side strips have a real metric defect. An initial material shortcut through either cap rules out **any** placement of the missing regions at the prescribed endpoint on this particular whole metric, even without a curvature restriction. The infinite surface is not used as a substitute for the closed one.

The characteristic estimates have predecessors [R734](R734-hyperbolic-core-continuation-computable-width-and-normal-balls.md) and [the earlier negative shoulder](../../visible-flex-new-mechanism/results/R938-macroscopic-negative-shoulder-with-an-injective-normal-tube-and-positive-round-disk-area-transport.md). Compare [R1404](R1404-a-complete-sine-gordon-waist-with-embedded-band-and-normal-neighborhood.md) and [R1457](R1457-a-complete-fejer-waist-belt-with-continuous-support.md) for different finite constant-curvature belts. We do not claim a new general immersion theorem or a new intrinsic metric class. The global proper embedding, whole normal tube and actual closed dimensions below use the particular law and physical Cauchy data.

## A moving oval of one perimeter

Use time $0\le t\le1$, $a=.90-.03t$, $b=.27$ and planar support
$$
 H(\theta)=1-\tfrac a3\cos2\theta-\tfrac b{15}\cos4\theta.
$$
Write $u=(\cos\theta,\sin\theta,0)$ and $v=u_\theta$. The curve is $\gamma=H u+H' v$ and has radius of curvature
$$
 \rho=H+H''=1+a\cos2\theta+b\cos4\theta,\quad
 .355\le 1-b-a^2/(8b)\le\rho\le 2.17 .
$$
Its perimeter is $2\pi$. The extremal supports are $1-a/3-b/15$ and $1+a/3-b/15$, at the two coordinate axes, by monotonicity as a function of $\cos2\theta$. Both reflections are symmetries. Let $q$ be arclength from the positive first axis, and in the moving data evaluate the curve and tangent at $q+\pi t/2$. The shift is on one marked circle; the oval itself changes with time.

## Complete continuation

Set $\lambda=1/5$,
$$
 r(s)=\sqrt{1+\lambda^2s^2},\quad
 g=ds^2+r^2dq^2,\quad k=\sqrt{-K}=\lambda/r^2 .
$$
At $s=0$ give $F=\gamma$, $E=F_s=e_z$, $W=F_q/r=v$, $n=E\times W=-u$. Write $L,M,N$ for the signed second form in the frame $(E,W)$. Initially $N=1/\rho$, $M=0$. Throughout use $L=(M^2-k^2)/N$. Put
$$
 P=(k+M)/N,\qquad Q=(k-M)/N.
$$
The angular and meridian sign conventions are those of [R1567](R1567-a-finite-common-metric-strip-on-the-25-core.md); here the variables are unnormalized. With $c=r_s/r$ the two ordinary Codazzi equations are $N_s=M_q/r+c(L-N)$ and $M_s=L_q/r-2cM$. Since $k_s/(2k)=-c$ they give
$$
 (\partial_s+(Q/r)\partial_q)P=cP(PQ-1),\quad
 (\partial_s-(P/r)\partial_q)Q=cQ(PQ-1).
$$
Initially $P=Q=\lambda\rho$. In both outward directions $cr_s\ge0$ and the coefficient of the source in the outward parameter $|s|$ is $d\log r/d|s|$. The rectangle comparison along characteristics therefore gives
$$
 .071/r\le P,Q\le .434 .
$$
Indeed both upper faces point inward and the logarithmic derivative of either positive variable is bounded below by $-d\log r/d|s|$. The lower bound is positive on every compact interval. As in R734, differentiation in $q$ and multiplication by $P+Q$ cancels the product of the two derivatives on each characteristic. The resulting linear transport estimates and then higher derivative estimates continue the smooth periodic solution across every finite interval, uniformly in time there. Equivalently use the continuation argument of R1567 with speed coefficient $1/r$ and the present two right sides.

Integrate the actual frame and position in $s$ with $E_s=Ln$, $W_s=Mn$, $n_s=-LE-MW$ and $F_s=E$. All angular equations propagate by compatibility; the given closed waist and its entire frame, not just the shape entries, are periodic. Hence the primitive is single valued on the whole cylinder. The sign change $s\mapsto-s$ together with reflection in height gives the same Cauchy data and solution.

We will use
$$
 \frac{.2}{.434 r^2}\le N=\frac{2k}{P+Q}\le\frac1{.355r},
 \quad |M|\le k,\quad |M|/N=|P-Q|/2\le .217,\quad
 |L|=k\frac{2PQ}{P+Q}\le .0868/r^2.
$$
In particular the shape norm is below $3.018$. Also $E$ turns away from the vertical by an angle at most
$$
 \int_0^{|s|}\frac{.0868}{1+.04x^2}\,dx
 = .434\arctan(.2|s|)<.683 .
$$

## Every parallel surface on both infinite ends

For $|d|\le.32$ the offset $F+d n$ is regular. The derivative of its height with respect to $s$ is at least $\cos(.683)-.32\sqrt{.0868^2+.2^2}>.70$. Each fixed horizontal plane therefore intersects that offset in one closed regular parametrized curve, smoothly indexed by $q$. The height bound also gives properness.

At a point of the offset a horizontal tangent vector is proportional to $W+\alpha E$ with $|\alpha|=|W_z/E_z|\le\tan(.683)<.82$. The signed normal curvature of the offset has numerator, up to positive factors,
$$
 N+2\alpha M+\alpha^2L-dK(1+\alpha^2)
 =N(1+\alpha P)(1-\alpha Q)+d k^2(1+\alpha^2).
$$
Indeed the offset shape map is $S(I-dS)^{-1}=(S-dK I)/\det(I-dS)$. The first product is at least $.2(1-.82\cdot.434)^2/(.434r^2)>.18/r^2$ and the possible adverse term is below $.022/r^4$. Thus every such plane section has strictly signed curvature. Its turning number is one by continuous variation from the original oval, so the section is a simple strictly convex curve. The horizontal projection of $n$ points inward, by continuity from the waist.

At fixed height and fixed planar outward normal, differentiate the support of this section in $d$. The derivative is $-1/|n_{\rm hor}|$, since the material correction is tangent to the offset and the resulting velocity is horizontal with scalar product one against $n$. The strictly nested sections prove joint injectivity of the entire two-sided normal map. Properness supplies nearest points and excludes any point with two nearest points at distance below $.32$. Thus the complete common-metric family consists of proper embeddings of reach at least $.32$, not only of periodic immersions.

## The quantitative zone used for closing

Write $p(\theta,z)$ for the support function of the actual horizontal sections of $F$, suppressing time. Thus the section points in the world plane are $p u+p_\theta v+z e_z$. For $|z|\le.27$ one has $|s|<.28$ since the meridian angle up to $.28$ is at most $.0868(.28)<.025$. At such points $|E-e_z|<.025$ and $|W_z|,|n_z|<.025$. The following deliberately rounded bounds suffice:
$$
 .35<p+p_{\theta\theta}<2.3,\qquad
 |p_z|<.026,\qquad |p_{\theta z}|<.27,\qquad 0<p_{zz}<.093 .
$$
To verify them put $\alpha=-W_z/E_z$, $|\alpha|<.026$. The unit horizontal tangent is proportional to $W+\alpha E$. Its normal curvature $I$ satisfies
$$
 .987 N < I =
 \frac{N+2\alpha M+\alpha^2L}{1+\alpha^2}<1.012 N ,
$$
using $|M|/N\le.217$, $|L|/N=PQ\le.434^2$. Its horizontal curvature is $I/\sqrt{1-n_z^2}$; use $r^2\le1+.04(.28)^2$, the displayed bounds for $N$, and $|p_z|=|n_z|/\sqrt{1-n_z^2}$. For the transverse unit tangent perpendicular to this section, the cross entry of the shape matrix has magnitude at most
$$
 |M|+|\alpha|(|L|+N)<.249N.
$$
The coordinate $z$ tangent is the sum of $p_{\theta z}v$ and a perpendicular tangent of length $\sqrt{1+p_z^2}$. Its second form pairing with $v$ is zero, since the $\theta,z$ mixed derivative is parallel to $v$. This gives the claimed mixed derivative bound. The same coordinates give exactly
$$
 K=-p_{zz}/[(p+p_{\theta\theta})(1+p_z^2)^2].
$$
The bound $0<-K\le .04$ proves the remaining assertion. We also have $p(\theta,0)=H(\theta)$, $p_z(\theta,0)=0$, so
$$
 H\le p(\theta,z)\le H+.093(.27)^2/2<H+.0034.
$$

For $0\le z\le.16$ use the support $h(\theta,z)=p(\theta,\eta(z))$. Start $\eta(0)=0$ and take, on the successive intervals,
$$
 \eta'=\begin{cases}
 1 & 0\le z\le.05,\\
 \cos(\pi(z-.05)/.04) & .05\le z\le.09,\\
 -1 & .09\le z\le.12,\\
 -[1+\cos(\pi(z-.12)/.04)]/2 & .12\le z\le.16 .
 \end{cases}
$$
This $C^2$ substitution returns exactly to zero with zero first and second derivatives, since the four integrals are $.05,0,-.03,-.02$. It remains between zero and $.05+.04/\pi<.063$. Here $|\eta'|\le1$ and $|\eta''|<79$. For $.16\le z\le.34$ use
$$
 h=(1-\chi)H_t+\chi H_0,\qquad
 \chi=10x^3-15x^4+6x^5,\quad x=(z-.16)/.18 ,
$$
where the subscript on $H$ indicates the time. Continue constantly above $.34$ for the join. Reflect across $z=0$. This is an actual support chart $h u+h_\theta v+z e_z$, equal to the exact solution on a neighborhood of the whole material strip $|s|\le.045$ because $|F_z|\le |s|$ (here $F_z$ denotes the height component).

Putting $B=\sqrt{1+h_z^2}$, we have
$
 h+h_{\theta\theta}>.35,\qquad |h_{\theta z}|<.27,\quad
 |h_{zz}|<1.79,\qquad h\le1.2854 .
$
On the first part use $|p_z|\le .093\eta$, so $|h_{zz}|<.093(1+.063\cdot79)$. On the second part the radius is a convex combination and $|H_t-H_0|\le.01$, $|H'_t-H'_0|\le.02$. Use $\max|\chi_x|=15/8$ and $\max|\chi_{xx}|=10/\sqrt3$.

## Attaching the two roundovers and testing every normal offset

Now use the **outward** normal, and signed offsets $|d|\le.30$. On the side its direction is $(u-h_z e_z)/B$. At fixed $\theta$ the offset height $Z=z-d h_z/B$ is strictly increasing, since its derivative is $1-d h_{zz}/B^3>0$. It covers precisely $[-.34,.34]$. At fixed $Z$ the section has support $h+d/B$ evaluated at the corresponding $z(\theta,Z,d)$. Indeed its angular derivative is $h_\theta$ after the implicit correction, as is also clear by projecting the tangent onto $u$. Its radius of curvature equals
$$
 h+h_{\theta\theta}+d/B+
 \frac{d h_{\theta z}^2}{B^3-d h_{zz}}
 >.35-.30-\frac{.30(.27)^2}{1-.30(1.79)}>0 .
$$
This proves regularity and simple convex sections for every such offset.

Write $P_*(\theta)=H_0(\theta)$. At the upper end use the quarter-turn integrals of [R1565](R1565-a-folded-thick-sphere-and-the-tangent-angle-obstruction-at-two-exact-disks.md) with $T=\pi/2$ and
$$
 \mathcal L(\beta)=.32+.0005[\beta(T-\beta)]^{-1/2},
 \quad C(\beta)=\int_0^\beta\mathcal L(x)\cos x\,dx,\quad
 S(\beta)=\int_0^\beta\mathcal L(x)\sin x\,dx .
$$
Then $A=C(T)=S(T)<.322$. The upper section has support $P_*-S(\beta)$, height $.34+C(\beta)$ and outward normal $\cos\beta\,u+\sin\beta\,e_z$. Fill the terminal planar convex domain of support $P_*-A$. The lower construction is its reflection.

The offset on the turn changes these functions to $P_*-S+d\cos\beta$ and $.34+C+d\sin\beta$. The turning speed is $\mathcal L+d>0$. The height increases until the horizontal terminal tangent. The angular radius of curvature remains positive: $S-d\cos\beta$ is increasing to $A$, and $P_*+P_*''>.35$. The unshifted construction is regular $C^2$ in turning arclength, since the turning curvature tends to zero at both ends. At the side join the axial tangent is vertical with zero acceleration, exactly as for the support chart with $\eta'=\eta''=0$. At the planar join continue in the inward planar normal coordinate; the same tangent, angular and mixed derivatives agree, and the meridian acceleration again vanishes. The two-dimensional faces are ordinary flat domains with no polar singularities.

At fixed offset and fixed height strictly between the two planar levels there is exactly one strictly convex section. Moreover, as $d$ increases the two planar levels move outward. At each fixed common interior height the support derivative in $d$ is positive, the reciprocal of the horizontal length of the outward unit normal. This includes the joins by continuity. At the planar level for a smaller offset, the complete filled face is strictly inside the corresponding section of the larger offset: use convergence of the supports to the face support from within, and the support derivative lower bound one. Thus each offset is embedded, and different offsets are disjoint, including all side-to-face and face-to-face comparisons. This proves reach at least $.30$ for each closed surface.

Every point has horizontal norm at most $1.282+.0034$ and absolute height below $.662$, uniformly. Hence
$$
 D_0\le 2\sqrt{1.2854^2+.662^2}<2.90 .
$$

## Material identification, image change and a shortcut through the cap

Use the common $(\theta,z)$ cylinder for material away from the protected central strip, and leave the two rounded ends including their full faces stationary. On that strip require precisely the prescribed $(s,q)$ motion. Here is one explicit way to extend the material identification. On $|z|<.05$ use the time-dependent vector field in $(\theta,z)$ obtained by differentiating the chart coordinates of the true solution at fixed $(s,q)$. These charts are genuine periodic diffeomorphisms onto their image by the positive height derivative and strictly convex horizontal sections. Multiply the field by a smooth function equal to one on $|z|\le.046$ and zero for $|z|\ge.049$, then take its time flow from the identity. For $|s|\le.045$ the required paths stay in the unchanged region of this vector field, by their height bound, so uniqueness gives exactly those paths. Elsewhere this defines a material diffeomorphism stationary near the rounded ends; the assembled sphere has strong spatial $C^2$ continuity. Its full initial tensor is the ordinary pullback at time zero. The central strip and both end pieces realize the corresponding parts of this tensor at every time.

Take the two marks $s=0$, $q=0,\pi$. Initially their distance is $2(.682)$; finally it is $2(1+.87/3-.018)=2.544$, since each quadrant has precisely one quarter of the perimeter. Half the distance change is $.590$, a lower bound under every Euclidean alignment, strictly more than $.2D_0$. The two open planar faces are the only maximal open planar subsets: every other open piece meets a height with nonzero normal curvature in the horizontal direction. Any ambient congruence must preserve their unordered planes, hence their midplane. The midplane section changes diameter from $2(1.282)$ to $2(1.272)$, so the endpoint images are not congruent even under reflections.

There is a price not detected by the normal balls. At the initial time the first-axis reflection symmetry holds on the complete belt by uniqueness starting from the symmetric unshifted oval. Consequently $h_\theta(0,z)=h_\theta(\pi,z)=0$. At these two angles the two actual side paths from waist to upper turn each have length below $.34\sqrt{1+.026^2}$, since the interpolation on $[.16,.34]$ is constant initially. The upper turns at those angles have length $Q=.32\pi/2+.0005\pi$ each. Their endpoints are joined inside the planar face by the straight chord of length $2(.682-A)$. Thus the path between the two original material marks has length
$$
 < 2[.34\sqrt{1+.026^2}+Q+.682-.32]<2.42 .
$$
This is a material path of the actual initial sphere, irrespective of the choice of chart on the side. At the endpoint any realization of that whole metric must give a chord shorter than $2.42$, contrary to $2.544$. Even the upper quadratic-form allowance $(1+2\cdot10^{-6})g_0$, which covers one part per million in each entry of an initial orthonormal frame, leaves a strict contradiction. In particular one cannot repair this geometry by simply recomputing positions on the two missing strips. An initial metric with longer shortcuts, or different physical Cauchy data, is required. The complete negative belt and its two-sided tube do not impose this particular short cap.
