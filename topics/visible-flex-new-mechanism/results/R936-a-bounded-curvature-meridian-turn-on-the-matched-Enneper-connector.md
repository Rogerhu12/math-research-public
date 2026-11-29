# R936. A bounded-curvature meridian turn on the same marked Enneper connector

**Proved.** There is a periodic, one-parameter family of embedded first shoulders for the R924 material. It contains the zero-control, two-height R931 shoulder. Every shoulder has the prescribed two open Enneper collars and unit meridian metric on every angle. At the other end of this family the whole turn through the lowest point, on a specified open sector, has spatial meridian curvature less than $8.1<1/.12$. The construction retains a positive length-adjustment parameter on the modified sector. It controls one tangential direction of this part of the shoulder. The two remaining metric equations, the other principal curvature, and reach for the entire shell require their own tests.

## 1. The actual interval and its angle range

Use the exact $w_l=w_r=1/10,\ L=47/40,\ \epsilon=1/2048,\ \delta=\epsilon+1/20$ R931 shoulder. Its $b(\phi)$ is the positive root for the continuous length integral. All statements below concern this physical surface. The bounds of R931 §2 and its previously paid rational control table involve no new numerical evaluations here. Write $v_L=.05/(L-2\delta)<.047$. For $v_L\le v\le1-v_L$ the two Enneper continuations are constant in the radial variable at each $\phi$. Write their vectors as $A,B$, and set $h=|(B-A)_{xy}|$, $c=B_z-A_z$. Work in the open sector $\sin\phi>0,\ |\cos\phi|<.12$, inside the constant angular portion $C=-1,S=0$. In its central portion $|\cos\phi|\le1/64$ one has
$$
 .502<h<.514,\qquad .70<c<.749,\qquad .322<b(\phi)<.44 .
$$
In fact R931 §3 gives an axial $B_y-A_y>.503$ and an error in each endpoint's $y$ of at most $.65\cos^2\phi$. Thus $h\ge B_y-A_y>.503-1.30/64^2>.502$. R931 §2 gives the displayed bounds on $c,b$ and upper bound on $h$ throughout the larger sector. There $h>.503-1.30(.12)^2>.484$ suffices to define the deformation. The strict $8.1$ bound uses the central portion. No lower bound of .502 for $h$ at every angle of the full circle is used.

The meridian's horizontal projection is a line on the saturated part. Its height there is $Z=A_z+cv-4bv(1-v)$. Put
$$
 v_0=\tfrac12-c/(8b),\quad t=h(v-v_0),\quad a=8b/h^2,\quad
 u=h(v_0-1/20).
$$
Then $.20<v_0<.31$, $u>0$, and $|t|\le u$ corresponds to $1/20\le v\le2v_0-1/20<.57$. The whole interval lies strictly inside the saturated part. The original plane curve has $Z=Z_0+at^2/2$. Its vertical unit tangent component and its signed plane curvature are $S_0(t)=at/\sqrt{1+a^2t^2}$ and $S'_0(t)=a/(1+a^2t^2)^{3/2}$, respectively. More generally the signed curvature of $(t,Z(t))$ is $dS/dt$ when $S=Z'/\sqrt{1+Z'^2}$.

On the central portion the mean turning rate $\bar k=S_0(u)/u$ satisfies $\bar k<8$ uniformly. Indeed
$$
 \bar k^{-2}=h^4/(8b)^2+h^2(.45-c/(8b))^2
        \ \ge\ h^4(.45)^2/(h^2+c^2).
$$
This last expression increases in $h>0$ and decreases in $c>0$. The rational endpoint comparison $64(.45)^2(.502)^4>(.502)^2+(.749)^2$ proves the assertion. In contrast the original curve's spatial meridian curvature at the lowest point is $a\ge 8(.322)/(.514)^2>9.7$.

## 2. Matching both endpoint germs with a strict curvature bound

Let $d=1/1024$, and take a smoothstep weight $w(t)$ on $[0,u]$, equal to one up to $(1-d)u$, equal to zero from $(1-d/2)u$ onwards. On the middle interval use one minus the clipped seventh-degree smoothstep. Set
$$
 k_c=\frac{\int_0^u wS'_0}{\int_0^u w},\qquad
 S_1(t)=\int_0^t [w k_c+(1-w)S'_0]\,d\xi,\quad 0\le t\le u,
$$
and extend by oddness. Its value and derivative agree with $S_0$ on full neighborhoods of both endpoints, by the defining equality of integrals. Its derivative is positive. Monotonicity of $S'_0$ gives $0<S_1(t)< S_0(t)$ wherever the integrated difference has not yet returned to zero, for $t>0$. Indeed $w(k_c-S'_0)$ changes sign once from negative to positive on the support of $w$, and its total integral is zero. In particular $|S_1|<1$.

One has $k_c\le\bar k/(1-d)$. When $1-w$ is nonzero,
$$
 S'_0(t)\le a[1+a^2(1-d)^2u^2]^{-3/2}
 \le \bar k(1-d)^{-3}.
$$
Thus, on the central portion, $0<S'_1<8(1-d)^{-3}<8.1$. This bound applies at the smooth joins as well. On the remaining saturated part outside $[-u,u]$ the original curvature is at most $S'_0(u)<8$. The later length correction has a separate support.

Choose a clipped order-seven angular cutoff $\chi$ which equals one when $\sin\phi>0,\ |\cos\phi|\le 1/64$, vanishes once $|\cos\phi|\ge .12$ or $\sin\phi\le0$, and interpolates with the same smoothstep. For $0\le\lambda\le1$, use $S=(1-\lambda\chi)S_0+\lambda\chi S_1$. Define $F(s)=s/\sqrt{1-s^2}$, $W(s)=(1-s^2)^{-1/2}$. Replace the height for $|t|\le u$ by
$$
 \widetilde Z(t)= Z(t)+\int_{|t|}^u [F(S_0(\xi))-F(S(\xi))]\,d\xi .
$$
The derivative is $F(S(t))$ on both sides of zero, including its smooth limit there. The two radial ends agree on open collars. All angular derivatives through order two agree too, since the formulas agree in neighborhoods of their moving endpoints. At $\lambda=1,\ \chi=1$ the desired curvature estimate covers the entire turn. On the intervening angular cutoff the formula supplies a smooth embedded shoulder, with no uniform $8.1$ estimate asserted there.

There is also a two-point consequence for the actual surface normals. At $\lambda=1,\chi=1$, take any two points on the same meridian with $v_L\le v\le2/3$. On this entire interval the meridian is a regular plane convex arc with turning strictly less than $\pi$, and $0<\kappa<8.1$. For the untouched pieces this follows from $S'_0(t)\le S'_0(u)<8$ for $|t|\ge u$. Put $R=1/8.1$. In the source tangent and inward plane normal coordinates write $\theta\in[0,\alpha]$ for the positive turning angle to the destination, so $0<\alpha<\pi$. Subtracting $R\,d\theta$ from the arclength measure leaves a positive measure $d\mu$. Relative to the center of the inward disk the terminal point is
$$
 R(\sin\alpha,-\cos\alpha)+\int_0^\alpha(\cos\theta,\sin\theta)\,d\mu .
$$
The first vector has squared norm $R^2$ and scalar product $R\sin(\alpha-\theta)\ge0$ with the integrand vector. Convexity gives the outward disk directly, and reversing the traversal gives both inequalities at the other source. For the normal of the full surface, its component in this meridian plane is a multiple of the plane unit normal with absolute coefficient at most one. Thus for either order and either sign the **full three-dimensional normal balls of radius .12** miss every such partner on that same meridian. This argument includes widely separated points inside the stated interval. For partners at much larger azimuthal separation the horizontal projection supplies an additional comparison. A source in the central portion has $|X|<1.30/64+.003<.024,\ y>.60$, directly from the two Enneper continuations. For destinations on the whole first shoulder with $\sin\phi'\le0$, the $y$ coordinate is nonpositive. For $|t'|=|\cos\phi'|\ge.46$, the lower bound $|X'|\ge.60|t'|-.003$ gives $|X'-X|>.24$. When $.27\le|t'|<.46$, the absolute linear coefficient of $t'$ in $X'$ is larger than 1.04 for both horizontal endpoint profiles: the smaller core estimate is $.75[1+.75^2(1-4(.46)^2/3)]>1.04$, and the tilted radial coefficient exceeds $1.12$. Subtracting its tilt error gives $|X'|\ge1.04(.27)-.003$, again enough. These distances exclude both ordered normal balls for all $\lambda$, including all choices of height on the compensation support. The remaining different-label comparisons near this sector are open.

## 3. Exact meridian length and complete boundary registration

The replacement produces the exact length deficit
$$
 D_\lambda=2\int_0^u [W(S_0)-W(S)]\,dt .
$$
It is strictly positive when $\lambda\chi>0$, and vanishes otherwise. Choose a nonzero nonnegative compact bump $H(v)=[4y(1-y)]^4$ on $2/3<v<5/6$, with $y=6(v-2/3)$, extended by zero. On that distinct saturated interval lower the original height by $\mu H$. At $\mu=0$ the derivative of the additional arclength is
$$
 -\int \frac{Z_v H'}{\sqrt{h^2+Z_v^2}}\,dv
 = \int \frac{h^2 (8b)H}{(h^2+Z_v^2)^{3/2}}\,dv>0 .
$$
The arclength is strictly convex in $\mu$, since its second derivative is $\int h^2(H')^2/(h^2+(Z_v-\mu H')^2)^{3/2}\,dv>0$. It grows without bound by the triangle inequality and the positive total variation of $H$. There is therefore a unique $\mu\ge0$ restoring $D_\lambda$, and $\mu>0$ exactly when the turn changes. The positive derivative at zero gives a smooth local inverse even at the edge of the angular cutoff. Extend $\mu=0$ outside it. Compactness and the explicit strict margins give a periodic, jointly $C^2$ family in the indicated variables. The compensation region and the other angles still need their own curvature estimates.

The complete horizontal graph is unchanged in all three regions. R931's strict positive horizontal radial derivative and degree-one injectivity give regularity and embeddedness of the new physical annulus and preserve its planar separation from the adjoining interiors of the two true Enneper pieces. Assign to a point the registered material coordinate $s=\int_0^x|\widetilde Y_x|\,dx$, measured from the start of this shoulder. The total equals $47/40$ at every angle. The speed is positive throughout. Hence the two open boundary collars have $s=x$ (on the terminal one integrate backwards from $L$). Both complete endpoint two-jets, including mixed derivatives, are exactly the prescribed ones. The R924 material and the rest of the marked shell retain their original definitions. In these coordinates $|\widetilde Y_s|=1$ exactly for every $\lambda,\phi$. The circumferential and mixed equations still require a solution for that very same target. Rotating with the existing phase and evaluating at the original shifted material angle preserves every stated meridian and seam assertion. The R931 marked two-ball inequality was proved for its original height and is not claimed for the modified one.

The companion script evaluates the continuous integral formulas by numerical quadrature. Its finite values have that numerical status. The curvature estimate above follows directly from the inequalities on the exact physical profiles.
