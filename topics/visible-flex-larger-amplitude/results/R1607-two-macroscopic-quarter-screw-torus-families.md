# R1607. Macroscopic S4 torus completions, two transverse metric entries and a directed material bound on a broad nonrigid section family

**Status: proved within the stated scopes.**

There are two finite material constructions. The first closes the actual R1591 hard strip through a thin returning annulus. It gives a strongly spatial-$C^2$ continuous family of embedded tori with genuine nonrigid meridian sections, full-Euclidean material displacement $>.25D_0$, and positive uniform reach. Its transverse and mixed metric entries on the *whole torus* are exactly their initial values. The longitudinal entry changes on the fixed offset part of this explicit return. The second construction changes the physical Frenet curve and uses broad nonrigid closed meridians over its entire time interval. For this single frozen broad input we prove a smooth quarter closure root throughout, upper diameter $D_0<3.035275$ for its whole initial image and full-$E(3)$ endpoint material displacement $>.61961483>.2041D_0$. Its whole meridian speed is exact. Independent physical sampling gave a minimum normal-chord and focal radius ratio $.10279$ and a substantial longitudinal or mixed metric error. A continuous whole-tube or embedding certificate for the broad input remains open.

## The thin torus on the R1591 strip

Write the true hard strip as $\Gamma_h(q)+vB_h(q)$ with $v\in I(q)=[\ell(q)-.08,\ell(q)+.08]$, for $3/16\le h\le7/8$. Here $T,H,B$ denote the R1524 moving Frenet frame, with $T'=\kappa_hH$, $H'=-\kappa_hT+\tau B$ and $B'=-\tau H$. The torsion is fixed and $|\ell|<.05125$ by R1595. The smooth three-dimensional chart
$$
 \Phi_h(q,f,v)=\Gamma_h(q)+fH_h(q)+vB_h(q)
$$
has Jacobian of absolute value $|1-\kappa_h f|$. It embeds a uniform neighborhood of the compact moving strip $f=0$, $v\in I(q)$. Indeed its restriction there is embedded by R1532, and its derivative is invertible there. If no uniform neighborhood worked, two colliding parameter sequences would limit to one pair of hard points at the same time. Embeddedness gives the same limiting material point, and the inverse function theorem with the time parameter gives injectivity in a common local chart, a contradiction. The same argument applies at either edge by first allowing both coordinates in an open neighborhood.

Choose a small fixed $\delta>0$. In every $(f,v)$ plane take a smooth Jordan loop comprising a straight face at $f=0$ covering $I(q)$ and narrow open end extensions, two rounded ends and a parallel back face at $f=d_*\delta>0$. The loop varies smoothly in $q$ by translation in $v$ with $\ell(q)$. For an explicit rounded end use unit speed and let its positive curvature be a smooth compactly supported bump on an interval of length $\delta$, symmetric about the midpoint and of integral $\pi$. Its initial and final tangents are opposite. Symmetry cancels the net displacement parallel to the face and yields a positive fixed normal displacement $d_*\delta$. The other end uses the opposite tangent throughout. Straight extensions can have length $\delta$ each. Thus throughout the construction $|f|+\operatorname{dist}(v,I(q))=O(\delta)$.

A material back-wall arc can move nonrigidly while preserving the two indicated entries. Take the periodic Bishop angle
$$
 \gamma(q)=-.8\sin(2q)+.275\cos(2q)+.075\sin(6q),
 \qquad \gamma'=-\tau,\quad |\gamma|\le1.15 .
$$
The two columns of $(H_h,B_h)R(\gamma)$ have vanishing normal-plane connection; their derivatives in $q$ are tangent multiples of $T_h$. Here $R$ is the oriented planar rotation. Write $c_0(w)=(1+.1w^2,w)$ for $|w|<1/4$. In the Frenet plane the arc $\delta R(\gamma)c_0$ has positive $f$ and strictly increasing $v$ uniformly in $q$: the respective lower bounds after dividing by $\delta$ are $\cos(1.15)-1/4$ and $\cos(1.15)-.05$. It therefore gives a smooth graph over $v$. Insert that graph into the middle of the back face, keeping it on $|w|<.15$ and blending its height by a smooth cutoff to $d_*\delta$ before $|w|=1/4$. All these $v$ lie in the common interior of $I(q)$ for sufficiently small $\delta$. The graph stays positive and avoids the straight front face.

For fixed nonparallel tangent directions at two points of $c_0$ choose nonnegative smooth bumps $\chi_1,\chi_2$ with small disjoint supports there. A third nonzero smooth bump $\chi_3$ has disjoint support. All three are supported in $|w|<.10$. Replace $c_0'$ by
$$
 c_\lambda'=R(a_1\chi_1+a_2\chi_2+\lambda\chi_3)c_0'.
$$
Fix the left endpoint and set the integral of $c_\lambda'-c_0'$ to zero. The two derivatives in $a_1,a_2$ are independent: for narrow supports they point near the two nonparallel rotated tangents. The implicit function theorem gives small smooth $a_1(\lambda),a_2(\lambda)$ such that both full endpoint neighborhoods remain unchanged. Speed is preserved at each $w$. The curve changes on the third support for any sufficiently small nonzero $\lambda$. Choose one small increasing smooth clock from zero to a fixed nonzero value on the whole hard interval. Use $\delta R(\gamma)c_\lambda$ on that material back arc. Uniform $C^1$ closeness preserves its graph and separation. After aligning the Frenet frames, at least three noncollinear points of each section are fixed. Any rigid motion fixing them acts identically on their plane. Thus the changed meridians are genuinely nonrigid, including as labelled spatial curves. This differs from the hypothesis of the [R1554 closed rigid-section obstruction](R1554-closed-rigid-material-sections-force-one-ambient-rigid-motion.md). [R1227](R1227-a-closed-fixed-bishop-plane-profile-cannot-carry-the-R1226-material-slide.md) treats a static Bishop profile and a prescribed material slide on another input.

Let $r$ run around this closed meridian at each $q$. On its fixed-profile regions put $U=(f,v)$ and $J_2(f,v)=(-v,f)$. The planar coefficients $U(q,r)$ are independent of $h$, and
$$
 X_r=(H_h,B_h)U_r,\qquad
 X_q=(1-\kappa_hf)T_h+(H_h,B_h)(U_q+\tau J_2U).
$$
Hence $|X_r|^2$ and $X_r\cdot X_q$ are both time independent. On the moving Bishop arc use $w$ as local coordinate. Its $w$ speed is $\delta|c_0'|$ and $X_q|_w$ is parallel to $T_h$; the mixed entry vanishes. This proves the same two global entries in any fixed material transition $w=w(q,r)$ since $q$ stays unchanged. On the original straight face the third entry is also exactly the actual hard metric.

For all sufficiently small *fixed positive* widths the uniform chart gives a smooth embedded torus at each time. The whole movie has positive uniform reach by compactness and the local normal inverse theorem, followed by separation of pairs outside local coordinate neighborhoods. The distance of each point to the original hard strip is $O(\delta)$ uniformly. R1537 §4 bounds the actual $h_0=3/16$ hard-hard diameter by $1.571533238172$. Choose $\delta$ so the whole initial diameter is below $1.576$. R1575's four original upper-rim labels still have full material error $>.3943089192703077>.25D_0$. The two isolated hard Gaussian-curvature minima and the mean-curvature argument of R1524 §7 still apply on the retained open hard strip, giving incongruent images except for at most countably many times. The normal-tube lower bound here is qualitative. On a fixed positive-depth back interval the term $(1-\kappa_hf)^2$ changes when $\kappa_h$ changes. Shrinking $\delta$ does not make this literal width a common-metric solution.

## One broad nonrigid torus map with a different physical hard family

Fix the full twenty binary real input coefficients in the numerical note. The time $h$ runs from $0$ to $1$. With those constants the curvature and torsion are
$$
 \tau=T[\cos(2q-p_t)+b_6\cos(6q-3p_t+d_p)],\quad z=4q-p,\quad w=z-o,
$$
$$
 \kappa_h=c(h)+(1-h)a[\cos z+c_2\cos(2z+.2)]
 +h b[\cos w+c_2\cos(2w-.2)]+j\sin(\pi h)\cos(4q-.7).
$$
The spin frame starts at identity and solves the R1524 quaternion equation with body generator $(0,\tau,0,\kappa_h)/2$. Its translation starts at zero with velocity $T_h$. Set $L=\pi/2$ and fix the root $Q_z(L)=1/\sqrt2$. Torsion changes sign and curvature repeats after each quarter. As in R1524, $J=R(Q(L))\operatorname{diag}(1,1,-1)$ has spectrum $(-1,i,-i)$. The quarter positions close after four steps around $O=(3I+2J+J^2)P(L)/4$. Below $\Gamma_h(q)$ is centered at $O$.

Here are the meridians of this new map; all decimals in its literal implementation other than $\pi$ mean the indicated binary reals. Set
$$
 R(q)=R_0(1+u_4\cos(4q-p_4)),\quad A=\pi R+d,\quad
 L_c=A+.16/(1+e),\quad x=(r\bmod 1)L_c-.08/(1+e)
$$
for periodic $0\le r\le2$. The turning angle $a_*(x)$ is zero for $x\le0$, is $\pi$ for $x\ge A$, and is $(x-d/2)/R$ on $d\le x\le A-d$. For $0<x<d$ it is $(d/R)(2.5t^4-3t^5+t^6)$ with $t=x/d$; at the last ramp it is $\pi-a_*(A-x)$. Define $\theta=a_*+\pi\mathbf{1}_{r\ge1}$, $\mu=1+e\cos^{2m}(a_*)$. In the next expression $\eta$ is $g$ times the zero-mean angular primitive of the oscillatory part of $\kappa_{.43}$, plus $k_c\cos(4q-p)$. Write
$$
 V=L_c\mu(-\eta\sin\theta,-\sin\theta,\cos\theta).
$$
Rotate the first two entries of $V$ through the finite angle
$$
 \sin^3(a_*)[a_s(1+.4\cos4q)(h+.2\sin\pi h)+a_2 h\cos(4q-p+.4)]
$$
and call the result $V_h$. The true position is
$$
 U_h(q,r)=\int_0^r V_h(q,t)\,dt,\qquad
 X_h(q,r)=\Gamma_h(q)+(T_h,H_h,B_h)U_h(q,r).
$$
The apparent half-period angle jump gives opposite tangents and the underlying functions are constant through each consecutive flat join. We have $V_h(q,r+1)=-V_h(q,r)$, hence exact periodic closure of every meridian and $|X_{h,r}|=|V|$ at every material point. The angle varies within the free curved parts. The straight face includes the actual band $\Gamma_h+vB_h$ for $|v|\le.08$. Under $q\mapsto q+L$ the material meridian reflects $r\mapsto-r$. The $T,H$ position coefficients are even and the $B$ coefficient is odd under this simultaneous transformation. Thus the four quarter-related marked points really form a $J$ orbit at every time.

## Validating the continuous root, true marker and initial image

The complete directed producer and its partial-cloud assembler are under scripts/r1607. Its input is exactly the selected original broad-trajectory word, including its variable turning radius. All scalar inequalities cited here use 128-bit Arb arithmetic or exact integers.

Use 48 time cells, with a linearly interpolated dyadic center $c_*(h)$ and root walls $c_*\pm1/40$. The midpoint quaternion scheme uses 1280 substeps per quarter for the wall tests. On the walls and the intervening strip the body generator and its first two $q$ derivatives have norms below $3,6,28$ by summing the literal trigonometric amplitudes. The constant-unitary midpoint evolution therefore differs at the end of a quarter by at most $10L^3/N^2$ in quaternion norm, using the R1524 midpoint Duhamel estimate. For the wall interpolation let
$$
 u=(a+b)(1+|c_2|)+\pi|j|+\sup |c_*'| .
$$
The differentiated unitary evolution bounds its second wall derivative by $(Lu/2)^2+L\pi^2|j|/2$, including the nonaffine time term here. Interpolation loss is this bound divided by $8\cdot48^2$. The derivative bound from the two wall secants loses at most $L^2/(4\cdot40)+L^2 u/(8\cdot48)$ by the two ordered variation integrals. The verified side sign margin exceeds $.0047501$, the maximum center slope is below $.59084$, and the partial derivative of the closure residual in $c$ exceeds $.17782$ over the full wall tube. Thus one smooth simple root exists on the whole interval.

For the endpoints use 36000 midpoint substeps per quarter. The global position error at any mesh endpoint is bounded by $180/N^2$ from the midpoint tangent sum as in R1524; the above generator bounds also give $|T''|<32$. An error $dc$ in the root adds at most $L|dc|/2$ to the quaternion and $L^2|dc|/2$ to position. The calculated endpoint root errors are $<3.0\times10^{-7}$. Directly integrate the true $V_h$ with outward rectangle enclosures, splitting the two ramps and all intervening domains by interval unions. The marked grid label $(r,q)=(2\cdot70/112,2\pi\cdot95/100)$ has the same orbit data as $(.75,.4\pi)$. For its centered position $X$, the axial projector is $(I-J+J^2-J^3)/4$. The four-label centered Procrustes minimum over all translations and both orthogonal orientations is the Euclidean difference of the pair (cylindrical radius, absolute axial height), in root-mean-square norm, by R1524. The material supremum dominates this value. Its strict lower bound is $.61961483$.

Cover the entire initial quarter by 180 closed angular cells and both half-meridians by 384 radial cells each. At each angular cell use its midpoint validated quaternion and a whole-cell normal-coordinate integral. Across the half-width $\Delta q/2$ the resulting Euclidean error due to frame and centerline variation is bounded by $(1+4|U|)\Delta q/2$ since the real frame generator norm is $\sqrt{\kappa^2+\tau^2}<4$ on this initial input. Include all four true quarter images. This produces 552960 integer representatives at scale $2^{22}$, with a uniform real covering radius below $.035111$. For each of the 2402 integer directions on the boundary of $[-10,10]^3$ compute exact dot-product minima and maxima. For any unit direction scale its largest component to modulus ten and round the other two. The sine of the angle to this integer direction is at most $1/(10\sqrt2)$. The maximum normalized cloud width is below $2.957456$. Adding twice the covering radius and using the angular cosine bound gives the true diameter upper bound
$$
 D_0<3.035275,\qquad \delta_{\rm mat}/D_0>.2041 .
$$
These bounds concern every material point of the broad initial map and the actual endpoint positions. The numerical shape and reach tests in the note do not prove this broad map embedded or thick for the whole time interval. Its mixed and longitudinal strains remain substantial even though each meridian's speed and spatial closure are exact.
