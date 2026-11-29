# R937. A full terminal strip of the fixed R937 metric with angular relative error below $10^{-14}$

Consider the same eight-angle material and the same two signed fold amplitudes as R937. This construction covers every angle in the previously free return interval $a\le w\le2a$, where $a=1/1024$. The upper hard collar remains prescribed on $w\le a$. The lower half is the specified reflection. Throughout the new strip an explicit embedding has the prescribed radial Gram entry and zero shear, and its angular relative error is strictly less than $10^{-14}$. Every compact angular subset away from eight rays also has a positive-width **exact** one-sided extension. The widths on that latter statement can shrink as the subset approaches an exceptional ray.

## A whole-circle physical strip

Use the exact functions $\rho(w),H_n(w)$ of R937. Put
$$
 R_a=\rho(a),\qquad
 R_*(w)=R_a+\int_a^w\sqrt{\rho_u^2+(H_n)_u^2}\,du .
$$
Let $P(x,y)=(f(x),y,Z_0+g(x))$ be the actual signed bent terminal sheet. Its true first derivatives satisfy $f'=\cos\vartheta, g'=\sin\vartheta$, with the actual unequal R937 angles on the two half axes. All mathematical bounds here concern those real sine/cosine primitives. The stored finite polynomial evaluations of the fold are approximations to them. Define
$$
 X(w,\phi)=P(R_*(w)\cos\phi,R_*(w)\sin\phi).
$$
On the hard side use the same expression with radius $\rho(w)$. Both formulas give identical full two-jets on the common edge since $(H_n)_w=(H_n)_{ww}=0$ there. In fact $R_*-\rho=O((w-a)^7)$. The signed fold makes $f'>0$, so injection and immersion follow from $R_{*,w}>0$ and the planar polar coordinates. The change of radius prescribes the complete far-edge spatial data. If $p=R_*(\cos\phi,\sin\phi)$, the individual traces are $P(p)$, $DP\,p_i$, and $DP\,p_{ij}+P_{xx}(p_i)_x(p_j)_x$ for $i,j\in\{w,\phi\}$. The physical six traces at $2a$ can serve as terminal data for the remaining bridge.

The metric of $P$ in Cartesian coordinates is exactly the ordinary planar metric. The resulting full tensor on the strip is
$$
 (\rho_w^2+(H_n)_w^2)dw^2+R_*^2d\phi^2 .
$$
The target tensor on this whole interval has the same first entry and angular coefficient $\rho^2$. The relative operator error is exactly $R_*^2/\rho^2-1$; it is independent of material angle and phase. Arbitrary phase rotation and the prescribed reflection preserve this identity. The formula includes finite physical sections at every radius, rather than just endpoint data.

## An absolute bound and both signed balls on the strip

Write $r,Z$ for the unoffset meridian, $v=-Z_w/r_w$, and $ℛ=.105$ for the normal offset. R937 gives $r_w>.024, |r_{ww}|<.02, |Z_w|\le .06w^2, |Z_{ww}|\le .12w$ and $v_w\ge0$. Therefore $0\le v\le2.5w^2$, $0\le v_w\le5w+(.06)(.02)w^2/.024^2<5.01w$ on $w\le2a$. Also $\rho_w>.024$, $\rho>.79$, and
$$
 |H-Z_0|\le.02w^3+(.105)(2.5)^2w^4/2,\qquad
 |H_w|\le.06w^2+(.105)(2.5)(5.01)w^3 .
$$
The clipped septic on the transition has derivative at most $35/(16a)$. With $w/a\le2$ these inequalities give $|(H_n)_w|<.16w^2$. Directly rationalizing the integrand now gives
$$
 0\le R_*(w)-\rho(w)
 \le {(.16)^2\over .048}\int_a^{2a}u^4du
 ={(.16)^2\over .048}\,{31a^5\over5}.
$$
This bound is less than $3\times10^{-15}$. Substitution into $2(R_*-\rho)/\rho+[(R_*-\rho)/\rho]^2$, with $\rho>.79$, proves the stated $10^{-14}$ bound. A finite integrator can use the same rationalized surplus instead of subtracting nearly equal arc lengths. This small fixed intrinsic error alone supplies no sequence tending to zero and gives no exact global solution.

Every point of the strip and of the same unrelieved folded disk lies on one generalized cylindrical graph over the horizontal plane. Its single possibly nonzero principal curvature has magnitude at most $(1/400)(15/8)/.22<.022$ throughout the occupied radii. As a graph in horizontal coordinates its second derivative is bounded by $.022/\cos^3(.0025)<.023$. The latter also holds on the horizontal segment between any two of these points, since all their original absolute horizontal $x$ coordinates are below 1.1 and the signed fold graph extends throughout that range. Taylor's formula gives
$$
 2|N_p\cdot(q-p)|\le .023\,|q-p|^2
$$
at either ordered source point. Hence both corresponding signed tangent balls of radius $1/.023$ avoid penetration by every point of this same strip or unrelieved disk. The relief patches and the remaining shell require their own mixed-pair checks.

## Exact partial return from the opposite hard end

At the edge $w=a$ exclude the eight angles where $|R_a\cos\phi|=.31$ or $.53$. Within the flat-slope regions $|x|<.31$ and $|x|>.53$, the original disk is a patch of an actual plane. Its parametrization there is the restriction of a fixed Euclidean isometry of the original horizontal plane. In a neighborhood of any compact subarc, apply the same ambient isometry to the unbent meridian with height $H_n$. The result is an explicit exact continuation of the given first and second traces into the nonflat strip, for small positive width. Reflection through the same hard plane gives the other local choice because the first two radial derivatives of the new height vanish at the edge.

In $.31<|x|<.53$, select $s$ as outward arclength and set $D(s)=\rho(w(s))$, $s(a)=0$. In this orientation $D'(0)=1$ and $D''(0)=0$. The actual circumferential second-form coefficient on the initial circle, up to a fixed normal sign, is
$$
 l=\vartheta'(R_a\cos\phi)R_a^2\sin^2\phi .
$$
The derivative of the specified quintic fold angle is strictly nonzero on these open strips, and their angles have nonzero sine. All data are one-sided analytic, including the actual signed hard fold there. Apply the same first-order Gauss--Codazzi system of R925 §4 and the R937 first-latitude result, solving $b=(m_1^2-DD'')/l$ at this regular Cauchy port. The prescribed ring position and frame reconstruct the same actual embedding along the initial arc. At the edge $b=m_1^2/l$ agrees with the full existing developable second form, so the resulting exact world and the prescribed disc have matching physical two-jets. Analytic uniqueness joins overlapping solutions of this same curved-arc problem. Shrinking the width uniformly on each compact subarc gives a genuine embedded patch by transversality and compactness. The excluded interfaces do not come with a transverse nonzero $l$; this argument does not assert exact continuation across them, or compatibility with the separately constructed left-hand strip across the central bridge.
