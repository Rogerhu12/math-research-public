# A single polynomial moment gives a closed waist and automatic Cartesian pole jet

**Proved.** A finite trial class keeps both Codazzi equations, all three reflections, the actual closed waist and the Cartesian pole Hessian without fixing either cap. The material coefficient may depend on longitude. Only one scalar moment per time is needed for closure. With a radial material coefficient one can instead prescribe the whole motion of the [known waists](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md) with one moment per Fourier mode. Compatibility then reduces to one polynomial Gauss test. Both variants also admit actual positions without assuming this test has succeeded.

## Reverse integration

Use $0\le r\le H$, $\rho=H-r$, $s=C\phi$ and metric $dr^2+a^2ds^2$ as in the [radial system](./R940-a-common-curvature-interval-for-the-entire-motion-and-automatic-closure-of-the-cartesian-pole-jet.md). Use polynomials in $r$ and trigonometric polynomials in $2\phi$. Require $a$ even in $\phi$, common to the entire clock and positive away from the pole. Prescribe
$$
 a(0,s)=1,\quad p(0,s)=a_{rr}(0,s)=0,\quad
 a=\rho/C-K_*\rho^3/(6C)+O(\rho^4),\qquad p=a_r
$$
with fixed $K_*>0$. Existence follows by endpoint interpolation and adding a sufficiently large multiple of $r^3\rho^4$. This gives a $C^2$ metric across the pole and after reflection at the waist. At the pole subtract the round polar metric of curvature $K_*$. In Cartesian coordinates the difference is $O(\rho^3)$ and the next two derivatives are $O(\rho^2),O(\rho)$ by the finite expansions.

Use the frame in the directions $(a^{-1}\partial_s,\partial_r)$ and second form given by $dn$ with entries $k,h,l$. Choose the mixed entry $h$ odd in $\phi$, zero together with $h_r$ at the waist, $h(H,\phi)=b\sin 2\phi$. Choose $u(r)$ with $u(0)=0,\ u(H)=L=\sqrt{K_*+b^2}$. These fields and $b$ may depend continuously on time. Put
$$
 l=u+\partial_s^{-1}(a h_r+2p h),\qquad
 X(r,s)=-\int_r^H(h_s+p l)\,dv,\qquad k=X/a .                    \tag{1}
$$
The inverse is the periodic primitive of mean zero. Its input is odd regardless of the angular dependence of $a$. Thus $l,X$ are finite polynomials in these variables and even. The two Codazzi identities $l_s=a h_r+2p h$ and $(ak)_r=h_s+p l$ hold identically. There is no division by a curvature or compatibility condition at parabolic points.

## One scalar adjustment

At the waist $l=h=0$. The turn speed with respect to $\phi$ must be $q=C X(0,\cdot)$. To give it mean one, write $\langle\cdot\rangle$ for circular average and replace $u$ by
$$
 u+\eta\,r(H-r)\langle p\rangle,\qquad
 \eta=\frac{\langle X(0,\cdot)\rangle-1/C}
             {\int_0^H r(H-r)\langle p\rangle^2\,dr}.
$$
Recompute (1). This achieves exactly the requested mean and preserves both endpoint values of $u$. The denominator is positive since $p(H,\cdot)=-1/C$.

Set $\theta(\phi)=\int_0^\phi q$, $T=(-\sin\theta,\cos\theta,0)$. Then $T$ changes sign after a half turn and its primitive with speed $C$ closes exactly. Center it by half-turn symmetry. The quarter-turn integral is $\pi/2$ by reflection, giving both coordinate mirrors. Put $Q=e_3$ and $n=T\times Q$ there. The angular frame equations hold at the waist since $p=h=0,k=q/C$. Positive $q$ gives a strictly convex section.

## Prescribing the entire waist instead

For radial $a$ take $h_j(r)\sin(2j\phi)$, $j\ge1$, and cosine coefficients for $l,X$. With $\mu=2j/C$,
$$
 l_j=-(a h_j'+2p h_j)/\mu,\qquad
 -X_j(0)=\int_0^H W_j h_j\,dr,\qquad W_j=(\mu^2+a a''-p^2)/\mu.      \tag{2}
$$
Indeed integration by parts drops $pa h_j$ at both ends. At the pole $W_j>0$. Thus adding a suitable multiple of $r^2(H-r)W_j$ to $h_j$ gives any prescribed $X_j(0)=q_j/C$, preserving all endpoint conditions. For the mean use the previous scalar adjustment. Only finitely many moments are required for the known eight-harmonic turns. The waist itself is unchanged, the neighboring belt now has zero Gaussian curvature at the waist.

## Automatic Cartesian pole and real positions

At $\rho=0$, equations (1) give
$$
       l=L+b\cos2\phi,\qquad k=L-b\cos2\phi,\qquad h=b\sin2\phi .
$$
Indeed the limiting primitive is that of $-2b\sin(2\phi)/C$ and $k$ limits to $l-C h_s$. These are exactly the entries of $\operatorname{diag}(L+b,L-b)$ in the directions $e_\phi=(-\sin\phi,\cos\phi)$ and $-e_\rho=(-\cos\phi,-\sin\phi)$. The choice of $L$ gives Gauss at the pole. Since both $X$ and $a$ contain the factor $\rho$, $k$ and all its polar derivatives remain bounded.

For the transport from the waist use the initial data just supplied. Start the opposite transport at $r=H$ with $T=e_\phi,\ Q=-e_\rho,\ n=e_3$ and position on the axis. The limiting angular equations hold there since $p=-1/C,\ a=0$. The radial equations are regular up to $H$. With polar radius $\rho$ the position from that end has expansion
$$
 Z^+=Z_{\rm pole}+\rho e_\rho-\tfrac12\rho^2(L+b\cos 2\phi)e_3+O(\rho^3)
$$
by $Z_r=Q,\ Q_r=-l n$. The remainder is smooth in $(\rho,\phi)$ and divisible by $\rho^3$, so its two Cartesian derivatives tend to zero. The quadratic part is one Cartesian polynomial. At the waist $Z^-_r=e_3$ and $Z^-_{rr}=0$, giving the reflected $C^2$ join there. Thus the [two-ended position estimate](./R940-position-reconstruction-from-both-ends-with-integral-gauss-error-and-exact-patches.md) applies with end radii $0,H$. Use a cutoff constant near both ends. On the pole side $J_+=O(\rho^3)$ even for bounded Gauss residual, so $J_+/a$ tends to zero. All these estimates are uniform in time.

The only remaining compatibility equation is
$$
                  P=Xl-a h^2+a_{rr}=0.                            \tag{3}
$$
In particular the forcing in the first radial integral is exactly $P n$. At zero forcing the two positions coincide after vertical placement, giving an exact isometry. Otherwise the same integral bound applies, preserving the waist and both polar jets. With the prescribed moving waist the [geometric inequalities](./R940-a-common-curvature-interval-for-the-entire-motion-and-automatic-closure-of-the-cartesian-pole-jet.md) on the actual reconstructed positions suffice for the required reach and both displacement conditions. With free waist one must also check those displacement conditions for the resulting section. Solving (3) with all inequalities on a fixed metric through the entire clock remains open.
