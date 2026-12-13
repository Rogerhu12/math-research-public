# R3394. Remove arbitrary parabolic tangencies under a Dini condition

**Proved.** On the R2151 and B metrics allow arbitrary parabolic tangency sets. In R3378 with the R3382 improvement it suffices that near each tangential null mark on the open arcs the second form of the limiting immersion is locally Dini continuous on each side up to the arc. This includes every positive Hölder exponent. Only a transverse modulus in the graph construction below is needed. No angle, curvature-ratio or isolation hypothesis is imposed. Assume rank one at null marks on the open arcs as well as at the finitely many exceptional vertices. The simple-zero test alone supplies this under a modulus $o(\sqrt h)$, but need not be invoked for that purpose here. See R3406 for a weakening and the scope correction. Keep the compactness, margins, chamber support, reflection, simple-mark and double-mark orthogonality hypotheses of R3382. The conclusion is uniform relative descent at sufficiently small positive error.

There are two issues. The kernel may rotate much faster than the first power of the transverse distance. Also a whole arc of tangencies would defeat a covering estimate by small balls. We use the intrinsic simple zero on one side, then recover square integrability from the signed test itself.

## A mixed derivative estimate

Write the immersion locally as a graph $f(x,v)$ over a tangent plane, using a fixed rotation so the arc projects to $v=\gamma(x)$ and $f_{vv}$ is bounded away from zero. The curve is $C^2$ in this projection. Use a smaller box about a tangency. Put $z=f_v(x,v)$ and let $v=T(x,z)$ be the inverse. For $D=f(x,T)-zT$ the graph curvature identity gives
$$
 D_z=-T,\qquad D_{xx}=a(x,T)T_z,\qquad
 a(x,v)=(1+|\nabla f|^2)^2 k(x,v).
$$
Thus $T_{xx}=-\partial_z(a(x,T)T_z)$ in distributions. Here $a$ is locally Lipschitz, vanishes along the arc and has a continuous nonzero one-sided $v$ derivative there on the chosen analytic side of R3326. This uses only $C^2$ changes to the graph coordinates. At a seam the two derivatives need not match. The sole modulus used below is a uniform Dini modulus $\omega(w)$ of $T_z$ in $z$ on the box. The assumed two one-sided moduli suffice by continuity across the arc, since the coordinate changes are locally bi-Lipschitz with Lipschitz first derivatives for the change to the graph and $T_z=1/f_{vv}$.

Use a fixed smooth even nonnegative kernel of integral one for convolution in $z$, writing $T_w$ for the resulting function at width $w$. On an $x$ interval and a $z$ neighborhood where $|a(x,T)|\le C M$, at widths $w\le M$ with room for the kernels we have
$$
 |T_w-T|\le Cw\omega(w),\qquad
 |(T_w)_{xx}|\le C(1+M\omega(w)/w).                         \tag{1}
$$
Subtract the constant product at the kernel center in the differentiated convolution and use Lipschitz continuity of $a(x,T)$ in $z$. In particular on such an interval of length at least $\delta\sqrt M$, for each fixed small $\delta>0$,
$$
 |(T_M)_x-T_x|\le C\sqrt M
 \left(\delta+(\delta+\delta^{-1})\sum_{j\ge0}\omega(2^{-j}M)\right).       \tag{2}
$$
Indeed compare successive averages of widths $w,w/2$ by a one-sided difference of length $\delta w/\sqrt M$ in $x$, using (1) for both the difference of values and the second derivatives. Use either direction with room, halving the step if necessary. Summation gives (2) since $T$ is $C^1$. If the interval has length comparable to $\sqrt M$, the bound is $o(\sqrt M)$, by first fixing $\delta$, then sending it to zero.

Here is the needed control of the interval length. Center at a tangency $(0,\gamma(0))$ and let $z_0=f_v(0,\gamma(0))$. Then $T_x(0,z_0)=\gamma'(0)$ by the kernel condition. For small $r$ put
$$
 M=r^2+\sup_{|x|\le 4r}|T(x,z_0)-\gamma(x)|.
$$
On this interval and within $M$ of $z_0$, $|a(x,T)|\le CM$. In (2) the interval might be too short. Instead take steps $rw/M$ in its proof at zero. The error bound there becomes
$$
 C r+C(M/r+r)\sum_{j\ge0}\omega(2^{-j}M).
$$
Taylor expand $T_M(\cdot,z_0)$ from zero using (1) and compare with $\gamma$. It follows that $M\le C r^2+o(M)$ uniformly on compact subarcs. Hence $M=O(r^2)$.

Now $|a(x,T)|\le C_Lr^2$ on $|x|\le 4r, |z-z_0|\le Lr^2$ for any fixed $L$. Apply (1),(2) with scale $r^2$. The slopes $T_x(x,z)$ at any two such $z$ differ by $o(r)$ for $|x|\le 2r$. Indeed compare each to its width-$r^2$ average derivative and then the two smooth averages by a difference of length $\delta r$ in $x$. The differences of the two averaged **values** at the two ends of that step differ by $o(r^2)$ since $T_z$ is uniformly continuous. The second-derivative cost is $O_L(\delta r)$. This proves the claim in the same order of limits. In particular $T_x(x,z)=\gamma'(x)+O_L(r)$ by (1) and tangency at the center.

If other tangencies $x_i$ approach zero, take $r=|x_i|$. Evaluate $(T_{r^2})_{xx}$ on the whole connecting interval with center $z_0+Ar^2$, with a fixed signed $A$ large enough for the kernel to lie wholly on the chosen side. This is possible by the bound for $M$ and the lower bound on $|T_z|$. In the convolution derivative replace the factor $T_z$ by $T_z(0,z_0)$ at cost $o(1)$ since $a=O_A(r^2)$. Differentiate the remaining factor, giving the uniform limit $-a_v(0,\gamma(0))T_z(0,z_0)^2$. At either end the averaged first derivative is $\gamma'$ up to $o(r)$ by the preceding slope comparison and the endpoint kernel conditions. Consequently
$$
 \gamma''(0)=-a_v(0,\gamma(0))T_z(0,z_0)^2\ne0 .              \tag{3}
$$
At a tangency the Christoffel term in the graph coordinates on the arc tangent vanishes since the graph Hessian annihilates that tangent. Thus (3) implies nonzero intrinsic geodesic curvature there.

Return to the smooth arc coordinates $(x,y)$ of R3378, with $y=0$ on the arc. For coordinate second form entries $a_0,b,c$ put $\tau=-b/c$ throughout the box. For $E$ the zero set of $\tau$ on the arc we have proved
$$
 |\tau|\le C\sqrt h,\qquad |a_0|\le Ch
 \quad\text{if }\operatorname{dist}(x,E)\le 2\sqrt h,\quad |y|\le 2h .     \tag{4}
$$
Indeed in the graph the slope $-f_{xv}/f_{vv}$ is $T_x$. The indicated points relative to a nearest tangency are within $O(\sqrt h)$ along the graph arc and $O(h)$ transversely, hence within $O(h)$ of its central $z_0$ by the bound on $M$ and invertibility. Their image arc tangent differs from the graph kernel slope by $O(\sqrt h)$, so the mixed second form on the new coordinate vectors is $O(\sqrt h)$. The determinant identity gives the second bound. All constants can be localized. By (3) the coefficient $\Gamma^y_{xx}$ is nonzero at every accumulation point of $E$ in the box.

## A square-integrability estimate from the signed test

Take an alleged limiting equilibrium and the stress notation of R3378, (1). Work in a box at a tangential null mark with the local sign chosen so that $F\ge c_1\mu$, $\mu=m+n$. Here $m$ denotes the mass of the tangential sign. Take the box off mirrors. Isolated intersections with mirrors are among R3374's finite exceptions. An arc in a mirror is intrinsically geodesic by reflection and uniqueness on the mirror, or simply by invariance of its tangent acceleration and reversal of its intrinsic normal. By (3) its tangencies in each such box are isolated and R3374's ball cutoffs suffice there.

Define $\lambda$ by the geometric mean of the two densities relative to $\mu$, times $\mu$. On the region in (4) the normal equation gives
$$
 |G|\le C(\sqrt h\,\mu+\lambda),\qquad
 |H|\le C(h\mu+\sqrt h\,\lambda).                             \tag{5}
$$
Indeed the normal curvature of the first mark $u$ is $c(u^y-\tau u^x)^2+O(h)$, so $(u^y-\tau u^x)^2m\le C(hm+n)$. Also $n\le Cm$ by the choice of box. This gives the first inequality. For the second use $H=2\tau G-(a_0/c)F$, avoiding a separate term of order $n$.

Identify $E$ with its lift to $y=0$. Off $E$, $\lambda$ has a locally square integrable density $b$ with respect to $dx\,dy$ and for any nonnegative Lipschitz $\phi$ compactly supported off $E$ in the box,
$$
 \limsup_{s\downarrow0}\int\phi J_s\le-c_2\int\phi b^2\,dx\,dy .  \tag{6}
$$
Here $J_s$ is the global rotational test of R3382. To justify this, first work off the entire zero set $Z$. The scalar averages of R3382 (1) satisfy $m'_s n'_s\ge(\lambda'_s)^2$ by Cauchy–Schwarz. The averages of $\lambda$ converge weakly as measures to $\lambda$, since the weight integrates to one in the target variable by change of variables and is supported within $O(s)$ of its source for each fixed chart construction. The left integrals stay bounded for a fixed cutoff by Stokes with the bounded primitive $Y_s$ and bounded total variation. Boundedness of $Y_s$ follows from R3370 (3), linear growth and local integrability. R3382 (3) gives local weak $L^2$ compactness and the estimate by lower semicontinuity, with a fixed weight by testing also with its square root in $L^2$ duality.

The constant $c_2$ can be chosen **independent** of distance from $Z$. At a double tangential center the mixed coefficient with identity transport has strict sign and stays uniformly separated from zero by continuity on a small box for both source points and the target. R3382 allows the transports as close to identity as this requires by shrinking the subboxes off $Z$ individually. Like-sign absorption costs at most half this uniform bound after taking $s$ sufficiently small for each finite cover. At a single center omit the absent sign. Use a partition of the given weight so there is no covering multiplicity loss. Shrink the box so the second mark, if present, stays uniformly away from the kernel. Shrink the box so the second mark, if present, stays uniformly away from the kernel. On $Z$ off $E$ the transverse argument of R3370 gives zero mass and its strip estimate with cutoff $\phi$. Apply the preceding result to the complementary weight for each fixed strip, then shrink it, using Fatou's lemma on the right. This proves (6).

Fix a smooth nonnegative compactly supported $\zeta$ in the box. Let $\chi_h$ be one for $\operatorname{dist}(x,E)\le\sqrt h, |y|\le h$ and zero outside the region of (4), with $x,y$ derivative bounds $C/\sqrt h,C/h$. Smooth cutoffs with these bounds follow by smoothing slightly narrower transitions. The closed transition region $B_h$ is inside $\{\chi_{h/16}=0\}$ and disjoint from $E$. Use a slightly larger box for distances. Put
$$
 L_h=\int\zeta(1-\chi_h)b^2\,dx\,dy.
$$
Stokes as above gives $L_h\le C_\zeta/h$ by (6). We improve this to
$$
 L_h\le C_\zeta(1+\sqrt{L_{h/16}}).                           \tag{7}
$$

Let $e(x)$ be the unit world direction of $X_x(x,0)$ and $\Pi=I-e\otimes e$. Write $A=(I-\Pi)Y_s,\ B=\Pi Y_s$. Then
$$
 dY_s\times dY_s=d\big(A\times dA+B\times dB+2A\times dB\big)
$$
because the discarded one-form is exact. In this primitive the terms with frame derivatives are quadratic in $Y_s$ times continuous coefficients depending only on $x$, times $dx$. The other terms have size bounded by a constant times the corresponding components of $\Pi dY_s$. In Stokes against $w(X-p_C)$ for $w=\zeta\chi_h$ or $\zeta(1-\chi_h)$, integrate the frame terms back by parts only in $y$. This costs at most $C\int |w|\,|dY_s|$. No derivative of $e'$ is needed.

For fixed $h$, in the terms with derivatives of $\chi_h$, the upper bounds for the projected components in the limit $s\downarrow0$ are the measures
$$
 |\Pi\partial_xY_s|:\ C(|H|+h|G|),\qquad
 |\Pi\partial_yY_s|:\ C(|G|+h|F|).
$$
Indeed the source fluxes are $X_xG+X_yH$ and $X_xF+X_yG$ up to signs. At a source $|\Pi X_x|\le C|y|$. Smooth rotational coordinate and frame changes cost $O(s)$ times the averaged mass, which vanishes against each fixed continuous weight. Thus insert (5) against the absolute cutoff derivatives. All terms without such derivatives cost at most $C_\zeta$ and, for $w=\zeta\chi_h$, at most $C_\zeta$ times the mass of the closed shrinking region on a fixed compact subset. The transition terms cost at most
$$
 C\int_{B_h}\zeta\,d\mu+
 C h^{-1/2}\int_{B_h}\zeta b\,dx\,dy .
$$
The area is $O(h)$, so Cauchy–Schwarz gives (7) by (6) with the complementary weight. Iteration bounds $L_h$ uniformly, since the crude bound $C_\zeta 16^j/h$ at level $j$ is raised to the power $2^{-j}$ and the prefactors have summable logarithms. Hence $b$ extended by zero on $E$ lies in $L^2_{\rm loc}$ throughout the box.

## The remaining trace

The restrictions of $G,H$ to $y=0$ vanish by testing the two divergence equations in R3378 (1) with $y\rho(y/\epsilon)\psi(x)$, $\rho=1$ near zero with compact support. Thus the stress density relative to $\mu$ has rank one there almost everywhere since $F\ge c_1\mu$. Both fractions cannot be positive, since at double marks the determinant of the stress density is minus the product of the fractions times the squared area of two independent vectors. The sign of $F$ forces $n|_E=\lambda|_E=0$. Test the second equation with $\zeta\chi_h$. The derivatives on the transition cost at most
$$
 C_\zeta\left(\mu(B_h)+h^{-1/2}\int_{B_h\cap\operatorname{supp}\zeta}b\,dx\,dy\right)=o(1)
$$
locally, by the vanishing indicators of the transition sets and absolute continuity of the square integral. The remaining left terms vanish by the restrictions of $G,H$. Thus $\Gamma^y_{xx}F|_E=0$. By (3) only isolated points could carry this measure's underlying mass. They are countable and have zero mass by linear growth. Hence $\mu(E)=0$.

The same transition bound and now the vanishing mass in the closed region give
$$
 \lim_{h\downarrow0}\limsup_{s\downarrow0}\left|\int\zeta\chi_h J_s\right|=0 .
$$
First fix the finite exceptional point cutoffs of R3374. On the remaining compact portions cover the relevant tangencies by these boxes and the isolated mirror tangencies by ball cutoffs. Use a fixed partition, with the transverse estimate on the rest of the arcs for each fixed choice of tangency collars. Take $s$ to zero first, then the transverse thickness, then the tangency widths and finally the exceptional point radii. R3382's local contradiction off $Z$ applies since the discarded upper bounds vanish, and $Z$ has zero mass. This proves the stated descent by R3242.

The result concerns the limiting equilibrium. It does not certify simplicity of the limiting marks, strict chamber support or compactness for a numerical iteration, nor locate the onset of descent.
