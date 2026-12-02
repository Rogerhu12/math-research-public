# A thick closed near-stadium carrying an exact finite negative shoulder on a waist of curvature at least 0.30

Use circumferential arclength \(u\) of period \(2\pi\) on the waist, and inward meridian arclength \(t\) on either shoulder. There is a marked family of closed \(C^2\) embeddings, with every diameter \(<2.77\), reach \(>.28\), full Euclidean-group material discrepancy \(>.848\), and positive image discrepancy. On the whole waist and **both full shoulders of length .10** it induces one fixed metric through all phases. Off the marks this metric is \(dt^2+(1+10^{-10}t^4)^2du^2\) on the shoulders. The identifying marks lie inside the waist. The remaining portions of both caps have an actual spatial closure, whose common metric has yet to be matched. A separate specification below extends the exact shoulder metric to two true regular polar disks for that static problem.

The [previous physical comparison](R938-one-near-stadium-carrier-with-five-phase-marks-and-a-static-rotational-cap-equation.md) had minimum waist curvature \(10^{-4}\), transition half-width \(10^{-5}\), and a known varying first form on its flared ring. This construction chooses new material data. It uses the [full nonlinear negative-entrance theorem](R938-an-exact-negative-entrance-for-the-full-marked-near-stadium-waist.md), together with effective continuation estimates and a global normal-fiber check for its developed positions.

## True arclength and both amplitudes

Set \(R=8/25,\ b=3/10,\ k_H=1/R=25/8,\ \epsilon=1/25,\ H=\pi/2\). On a quarter of the waist let the unsmoothed curvature be \(k_H\) for \(0\le u< u_0=R(\pi/2-\delta)\) and \(b\) from \(u_0\) to \(\pi/2\), where
\[
 \delta=\frac{b(1-R)\pi}{2(1-bR)}=\frac{51\pi}{452}.
\]
The second arc has length \(\delta/b\), so the quarter has exactly length \(\pi/2\) and turns through \(\pi/2\). Extend by reflection and period \(\pi\). Convolve the curvature in genuine arclength with the even probability density \(\eta_\epsilon\) proportional to \(\exp[-1/(1-(u/\epsilon)^2)]\) on \(|u|<\epsilon\), zero elsewhere. Write \(\kappa\) for the result. Its values are in \([.30,3.125]\). On each of the two long arcs the exact constant value \(b\) persists over length \(2\delta/b-2\epsilon>2.28\). Integrate its turning angle, starting from tangent \((0,1)\), to obtain the actual unit-speed waist. Half-periodicity, total turning \(2\pi\), positivity and reflection give an embedded strictly convex closed curve with opposite tips \((\pm A,0),(0,\pm B)\) after centering. Write \(K\) for the enclosed convex body.

For the unsmoothed arcs the two half-axis lengths are
\[
 A_0=R+(1/b-R)\sin\delta,\qquad B_0=R+(1/b-R)(1-\cos\delta).
\]
These follow by integrating the tangent over the two circular arcs. The continuous turning angle is piecewise linear. On a quarter its change under the convolution is supported within \(\epsilon\) of the single breakpoint. There it is, up to sign, \((k_H-b)(\eta_\epsilon*x_+-x_+)\) after translation. The latter difference inside the parentheses is nonnegative by convexity. Its integral is \(\frac12\int y^2\eta_\epsilon(y)\,dy\): on \([-L,L]\), \(L>\epsilon\), the integral of \((x-y)_+-x_+\) is \(-Ly+y^2/2\). Therefore the integrated norm of the unit tangent error on each quarter is at most \(e=(k_H-b)\epsilon^2/2=.00226\). Both coordinate errors \(|A-A_0|,|B-B_0|\) are at most \(e\); every centered boundary position differs from its old counterpart by at most \(2e\).

In the unsmoothed first quarter the two circle centers are \((A_0-R,0)\) and \((0,B_0-1/b)\). Their dot products with the oriented tangent are nonpositive there. Squared distance to the origin thus decreases along that quarter. The support on the first arc is \(R+(A_0-R)\cos\theta\), and on the second it is \(1/b+(B_0-1/b)\sin\theta\), for the outward normal \((\cos\theta,\sin\theta)\). Both decrease to the final support \(B_0\). These statements extend by reflection. Using \(3.14<\pi<22/7\) gives \(.354<\delta<.3547\). Taylor's alternating bounds give \(.346<\sin\delta<.348,\ .937<\cos\delta<.939\). Consequently
\[
 A-B>(226/75)(.346+.937-1)-.00452>.848,\quad
 K\subset 1.374 B_2,\qquad .49 B_2\subset K .
\]
For the last two inequalities use \(A_0+2e<1.374,\ B_0-2e>.49\). A shift by \(H\) changes the chord between the two major-axis labels from \(2A\) to \(2B\). Any orthogonal map and translation leave a pointwise displacement of at least \(A-B\) on these two labels. Neither is marked.

## Effective full-period continuation through a fixed physical interval

Let \(p=1+ct^4,\ q=\sqrt{p''/p},\ \tau=\sqrt3\,\operatorname{arsinh}(\sqrt c\,t^2)\) and \(t_f=.12\). With \(L=p l,\ U=m/q\) and the sign of the second form chosen with inlet \(l=\kappa\), the exact equations in the negative-entrance theorem are
\[
 L_\tau=U_u+B_c(U^2-1)/L,\qquad
 U_\tau=\partial_u[(U^2-1)/L]-A_c U,\qquad
 B_c=pp'q\ge0,\quad A_c=\partial_\tau\log(p^2q)>0.
\]
The meridional coefficient is \(n=pq^2(U^2-1)/L\). The theorem's local singular-inlet proof applies verbatim to this fixed smooth positive \(\kappa\): its regularizations start at \((L,U)=(\kappa,0)\), have nonpositive singular energy term, and converge in continuous \(H^3\) in \(u\) up to \(\tau=0\). All bounds in that proof use only the lower curvature and finitely many norms of the selected waist.

Introduce the positive variables \(r=(1+U)/L,\ s=(1-U)/L\). Direct differentiation gives
\[
 (\partial_\tau+s\partial_u)r=-A_c(r-s)/2+B_c r^2s,\qquad
 (\partial_\tau-r\partial_u)s=A_c(r-s)/2+B_c rs^2.
\]
Both start at \(1/\kappa\). At their joint minimum the singular term increases the component attaining it, and at their joint maximum it decreases the component. Comparison of extrema on the compact circle, by upper Dini derivatives or the characteristic equations, yields
\[
 .32\le r,s\le M=(b^2-p'^2)^{-1/2}
 \quad\text{while } p'<b .
\]
Indeed \(M(0)=1/b,\ M_\tau=B_c M^3\) since \(B_c\,d\tau=p'p''\,dt\). For \(W=\max(\|r_u\|_\infty,\|s_u\|_\infty)\), differentiation of the two equations and the same comparison give
\[
 D^+W\le W^2+3B_c M^2 W.
\]
For example the velocity derivative in the first equation contributes \(-s_u r_u\), and the differentiated rank-one damping has nonpositive sign on the signed component attaining \(W\). This also covers opposite signed angular derivatives. The comparisons can be started at positive times and passed to zero using the continuous \(H^3\) inlet.

The convolution normalization gives \(\|\eta_\epsilon\|_\infty\le e^{1/3}/\epsilon<1.4/\epsilon\), by integrating the unscaled bump over \([-1/2,1/2]\). Supports of different jumps are disjoint. Hence
\[
 W(0)\le(k_H-b)1.4/(\epsilon b^2)<1100.
\]
For **every** \(0<c\le1/4096,\ t\le .12\), we have \(p'\le .006912c<1.7\cdot10^{-6}\), \(M<3.334\), and \(\tau<.025\sqrt c\). The factor \(J=\exp(3\int B_c M^2d\tau)=[b^2/(b^2-p'^2)]^{3/2}<1.000001\). The scalar Riccati comparison bounds \(W\) by \(1100 J/(1-1100\int_0^\tau J\,d\sigma)<2000\). It follows that the nonlinear solution exists through the whole fixed interval: its state stays in a compact subset of \(L>0,\ |U|<1\), and its angular first derivatives stay bounded. On any interval away from the obtained inlet the coefficients in time are smooth and bounded. Differentiating the diagonal equations up to third order there bounds successively the higher derivatives by linear Gronwall inequalities with bounded lower-order products; the last \(H^4\) differentiated energy has the same continuation bound by integration along the two transports. Equivalently use the one-dimensional symmetric hyperbolic continuation criterion with the bounded \(C^1\) state on an interval bounded away from zero. The inlet proof may first be applied with any fixed higher Sobolev index for smooth data. There is no singular restart at a positive time. The Gauss--Weingarten development from the closed waist then gives the real periodic position and frame. In particular the two characteristic speeds have absolute value at most \(3.334\) in \(\tau\). For the constants here \(2(3.334)\tau<.003\) even at \(c=1/4096\), leaving two genuine circular sectors of width \(>H\) all the way through this collar by finite propagation.

## Physical derivatives at the chosen value of \(c\)

Fix \(c=10^{-10}\) from here on. Set \(Y_0(u,t)=(\gamma(u),h+t)\), \(h=.01\), and let \(Y(u,t)\) be the true upper development locked to that cylinder at \(t=0\). In what follows either sign of the unit normal gives the same norm estimates. We have \(q<.416\sqrt c,\ |m|\le q,\ |n|<.59c\), since \(1/L=(r+s)/2\le M\) and \(p-1<.00021c\). Also
\[
 |U_u|=\left|\frac{2(sr_u-rs_u)}{(r+s)^2}\right|
 \le W/.32\le6250,\qquad
 |L-\kappa|\le6250\tau+3.334\int B_c\,d\tau <157\sqrt c .
\]
The last integral is \(p'^2/2\). The orthonormal frame equations give \(|Y_{tt}|=|n|,\ |Y_{ut}|\le p'+p|m|<.42\sqrt c,\ |N_t|\le|m|+|n|<.42\sqrt c\). Integrating from the true waist:
\[
 |Y-Y_0|<.009c,\quad |Y_t-e_z|<.071c,\quad
 |Y_u-\gamma'|<.051\sqrt c,\quad |N-N_0|<.051\sqrt c .
\]
The first bound follows already from twice integrating \(.59c\). The angular second derivative has the intrinsic meridional term of norm \(pp'\) and the signed normal coefficient \(pL\); the cylinder coefficient in the same sign convention is \(\kappa\). Hence \(|Y_{uu}-\gamma''|<158\sqrt c\).

Retain this exact position up to \(t=.10\). On \([.10,.12]\) interpolate by
\(\widetilde Y=Y_0+\chi(t)(Y-Y_0)\), where \(\chi=1-S((t-.10)/.02)\), \(S(x)=10x^3-15x^4+6x^5\) clipped at its two ends. The same formula, with \(\chi=1\), applies on the earlier interval. We have \(|\chi'|<94,\ |\chi''|<37501\). Position and both first derivatives of \(\widetilde Y-Y_0\) each have norm \(<2\cdot10^{-6}\); all three second derivative norms are \(<.002\). For the mixed term use \(.42\sqrt c+94(.051\sqrt c)\); for the meridional term use \((.59+188(.071)+37501(.009))c\). This cutoff creates a genuine spatial join whose two jets agree with the cylinder at its remote end.

## Normal segments, including both closing caps

At \(h+t_f\) use the upper half of the outer \(R_c=.30\) parallel of the symmetric convex gauge core from the preceding near-stadium construction. More explicitly its planar base is \(P=K\ominus R_c B_2\), its vertical half-thickness is \(t_0=.01\), and it is \(\{f(p_P(x))+f(|z|/t_0)\le f(1)\}\) in centered coordinates. Use the same smooth convex increasing \(f\) flat at zero, with positive derivative away from zero and unit derivative above \(10^{-4}\). The support \(h_K-R_c\) has positive curvature radius at least \(.32-.30\); in particular \(P+R_c B_2=K\). The equator of the cap agrees to second order with the cylinder. Use the reflected lower construction. The base core centered before its height translation lies in \(P\times[-t_0,t_0]\); \(P\subset(1.374-.30)B_2\) by its support. Thus every point of the two translated cap halves has norm at most \(\sqrt{(1.374-.30)^2+.14^2}+.30<1.385\). Elsewhere the norm is at most \(\sqrt{1.374^2+.13^2}+2\cdot10^{-6}<1.385\). These strict bounds give \(D<2.77\).

Here are the global normal estimates on the modified slab. Orient \(N\) outwards there and write \(n_0(u)\) for the exterior horizontal normal of the cylinder. For \(\widetilde Y\) the unnormalized cross product \(w=\widetilde Y_u\times\widetilde Y_t\) differs from \(n_0\) by \(<4.1\cdot10^{-6}\). Normalizing gives \(|N-n_0|<10^{-5}\). For \(i=u,t\), the two cross-product derivative terms and the second-derivative bounds give \(|w_i-(n_0)_i|<.00402\) (the only nonzero reference second derivative has magnitude at most 3.125). Applying \((I-NN^T)/|w|\), whose difference from \(I-n_0n_0^T\) has norm \(<.000025\), gives \(|N_i-(n_0)_i|<.005\). The least eigenvalue of the actual Gram matrix exceeds .99999, by the two first-column estimates. Each entry of the scalar second form differs from the reference entry by \(<.00204\). Its true shape-operator norm is \(<3.14\), also on the interpolated strip.

For \(|d|<.29\) compare \(\Phi=\widetilde Y+dN\) with \(\Phi_0=(\gamma+dn_0,h+t)\). The position error is \(<.00001\), and each first derivative error in \(u,t\) is \(<.0015\). Thus the height \(Z\) of \(\Phi\) strictly increases with \(t\), from \(h\) to \(h+.12\), with \(Z_t>.9985,\ |Z_u|<.0015\). Each fixed height and signed distance gives one periodic planar curve \(W(u)=\Phi_{xy}(u,t(u),d)\), where \(|t_u|<.00151\). We have
\[
 |W-(\gamma+dn_0)|<.00001,\qquad
 |W_u-(1+d\kappa)\gamma'|<.00151,
\]
since the reference horizontal \(t\)-derivative vanishes. The reference polar determinant is \((1+d\kappa)(\gamma\cdot n_0+d)>(1-.29(3.125))(.49-.29)>.0187\). Its perturbation has magnitude \(<.00151(1.374+.29)+.00001(1+.29(3.125)+.00151)<.0026\). Thus the angle strictly increases, with winding one by closeness to the reference parallel, whose radial norm is \(>.20\) for \(|d|<.29\). Each ray hits that layer exactly once.

At each height and angle the resulting radius is strictly increasing with \(d\). Indeed the full normal map is a local diffeomorphism because \(.29(3.14)<1\). Passing to height and angle as the other two coordinates is locally invertible by the previous estimates. The radial derivative in \(d\) is therefore nonzero, has constant sign by continuity and is positive at the known cylinder boundary (its support increases strictly with \(d\), or use its outward normal). This proves fiber injectivity throughout the slab, including its two boundary levels. The middle cylinder obeys the same nesting directly. In the upper cap its parallels are upper halves of the convex core plus \((R_c+d)B_3\); they are nested, regular and contained in the upper slab \(Z\ge h+.12\), with equality precisely at the equatorial seam. The lower cap reflects into the disjoint lower slab. On a shared level the parametrizations represent the same footpoints. Every nearest point on the closed \(C^2\) surface belongs to its normal line, so this injectivity gives reach at least .29 for this actual unmarked closed surface.

## Phase and the remaining cap equation

Use \(u\)-translation through phases \(0\le s\le H\) on the waist and the exact shoulders. As in the preceding carrier, extend these angular coordinates across the two topological disks by an annular interpolation of the increasing angular lift that agrees with ordinary polar rotation near the centers. Before marking the physical image stays fixed. Inside each long circular cylinder patch, phase translation acts by a rotation about the true vertical axis of its circle. The two axes are distinct, since \(1/b>B\) and their centers are opposite. Each starting interval has room for the full shift \(H\). Put four individually recognizable, affinely independent marked centers on the first patch and one on the second, avoiding the chord labels. Transport sufficiently small disjoint \(C^2\) normal marks by these two genuine rigid motions, with untouched open matching collars, as in the [five-mark result](five-transported-marks-on-two-screws-separate-moving-registered-images.md). The unmarked piecewise smooth surface is \(C^{2,1}\), including the true shoulder inlet by the negative-entrance bounds. The distinct Hessian Hölder exponents at the five marked centers persist. The first four force any endpoint congruence to be the first rotation, and the fifth requires the second, whose affine part differs by a nonzero translation at phase \(H\). The image discrepancy is positive. The marks may be made so small that the full family retains \(D<2.77\) and reach \(>.28\) by [uniform \(C^2\) stability of the normal inequality](R938-transporting-four-material-marks-on-one-long-helicoidal-rail.md). The material chord estimate gives \(>.848>.3(2.77)\) with unrestricted \(O(3)\) and translation.

The complete position, frame, and signed second form at \(t=.10\) are those of the exact periodic development. They supply definite boundary data for a static far-cap problem. For example take \(p_0=\cos\theta\) from the previous carrier, with its sphere seam at \(t=1.4\), and set \(p_{\rm ext}=\zeta(1+ct^4)+(1-\zeta)p_0\) using a fixed smooth step \(\zeta=1\) up to .10 and \(0\) above .20. Reflect the complete rotational material about the cylindrical waist. Both ends are regular unit-sphere metric disks and \(p_{\rm ext}\ge\cos t\) until \(t=\pi/2\), so the earlier global hemisphere contraction still supplies the waist chord comparison. These data require an actual static Gauss--Codazzi or physical-position solution on the far pieces, followed by a global normal and diameter check for that solution. The present closed spatial completion guarantees the measured amplitudes and normal tube for its own images, and exact common first form only on the stated waist, marks and two full negative shoulders.
