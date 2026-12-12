# A prescribed moving equator for any smooth three-mirror metric on the sphere

**Proved.** The reverse mixed-entry method extends to every smooth metric on the standard sphere invariant under the three coordinate reflections. There is no need for the normal geodesics of the equator to focus at one point, or for longitude in polar coordinates to parametrize the equator with constant speed. Given the metric and a compatible family of planar arclength-parametrized sections, an affine construction makes both Codazzi equations and the entire equatorial position and frame exact. A scalar linear integral equation in the radial variable and a contracting angular correction suffice. This leaves one scalar quadratic Gauss equation with the actual large section prescribed. At nonzero residual the two-sided position bound still works. The untouched geometric tests concern the actual positions.

## Coordinates

Use the three sign changes on the standard material sphere, and a smooth invariant $g$. Work on the upper disk. Near its pole use geodesic polar radius $\rho$ for $g$ with longitude $\phi$ in a positively oriented orthonormal tangent frame along the two mirror axes. In a neighborhood of the pole take $r=H-\rho$. Extend $r$ to a submersion off the pole, constant zero on the equator, odd on continuation across it, invariant under the two vertical mirrors, positive on the open upper disk.

Here is one construction. In auxiliary round polar angle $v$ measured from the pole, $\rho/v$ tends uniformly to the norm in $g$ of the corresponding round unit vector and $\rho_v$ has the same positive limit. This follows from the smooth inverse exponential in a chart, writing its value as $v$ times a nonvanishing smooth vector in $(v,\phi_{\rm round})$. For a small annulus in that chart interpolate from $\rho$ to $Bv$ with a smooth nondecreasing cutoff, $B>\sup\rho/v$. The derivative with respect to $v$ stays positive since both radial derivatives are positive and the cutoff derivative multiplies $Bv-\rho$. Use $Bv$ outside and $H=B\pi/2$.

Transport $\phi$ from a small geodesic circle by the flow of $\nabla r/|\nabla r|^2$. This gives global coordinates off the pole since the flow advances $r$ at unit rate on compact slabs. Reflection symmetries are preserved by uniqueness. For $s=C\phi$ with $2\pi C$ the equator length we have
$$
 g=a^2 ds^2+b^2dr^2,\qquad p=a_r/b,\quad d=b_s/a.
$$
Here $a,b>0$ off the pole, $a_r=b_r=0$ at the equator, $b=1$ near the pole, and $a=\rho/C-K_{\rm pole}\rho^3/(6C)+O(\rho^4)$ there. The latter expansion follows by differentiating the geodesic separation equation $a_{\rho\rho}=-K a$ with initial values $0,1/C$.

## Exact boundary value and only one evolving unknown

Give the equator a planar section of the correct length with the two mirror symmetries, positioned with positive tangent $e_2$ at $s=0$ and $-e_1$ at $s=\pi C/2$. For example use the [eight-frequency family](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md) when $C=1.0477$. Evaluate it at arclength $\int_0^s a(0,u)\,du$. This fixed relabeling respects the four quadrants. Take $Q=e_3$, $T$ the unit tangent and $n=T\times Q$. With the previous second form signs, let $k_0$ be the turn per unit arclength. Require $h(0,s)=0$ and $X(0,s)=a(0,s)k_0(s)$ with $X=ak$. The equatorial angular frame equations hold since $p=0$.

Choose $h$ odd in longitude and scalar $u(r)$. Use smooth data on the cylinder in polar variables, with pole data $h(H,s)=\beta\sin2\phi$, $u(H)=L$. The functions and constants may depend continuously on time. Write $D=\partial_s$, and let $D^{-1}$ take odd functions to their periodic primitives of mean zero. Put $Y=b l$. The [two Codazzi equations](./R940-a-common-curvature-interval-for-the-entire-motion-and-automatic-closure-of-the-cartesian-pole-jet.md) become
$$
 \begin{aligned}
 Y&=u+D^{-1}\big(a h_r+2a_r h+(b_s/a)X\big),\\
 X_r&=bDh+2b_s h+pY.                                      \tag{1}
 \end{aligned}
$$
Indeed the mixed equation gives $a h_r=b l_s-2bp h+b_s(l-k)$, and the first equation for $k$ gives $(ak)_r=b h_s+2b_s h+bp l$. In (1) the input to the primitive is odd for even $X$. The scalar $u$ is the angular average of $Y$. No division by $k$ or $l$ is used.

Propagate $X$ towards the pole. In any angular $C^m$ space this is the linear integral equation obtained by integrating the second line of (1) from the equator, with bounded linear part $V\mapsto p D^{-1}((b_s/a)V)$. The potentially singular coefficient is zero on the whole polar collar. Iteration converges since the $j$-fold Volterra integral norm is bounded by $(MH)^j/j!$ for an operator bound $M$. Uniqueness gives consistency for all $m$, smoothness by (1), and continuous dependence on the data. One may begin on the upper boundary of a previously solved exact strip if the given metric and coordinates agree there. In that case use the traces $h,h_r,u$ of the exact strip.

## Polar closure and scalar residual

Correct $X(H,s)$ to zero with the [contracting inverse](./R940-exact-waist-projection-for-longitude-dependent-polynomial-and-smooth-cap-metrics.md) supported strictly inside the collar $b=1$. Use the desired increment $-X(H,s)$ in the forward integral there. Formula (1) is exactly the operator used by that inverse in this region. The corrections to $h,u$ are supported away from both ends, and $X$ at smaller radii is unchanged. This gives an affine projection fixing all preexisting matches. In particular any actual smooth realization with these symmetries and orientation supplies its own $h$ and $u=\langle b l\rangle$ as a fixed point of the projection. The limiting pole tensor is diagonal in Cartesian mirror coordinates with entries $L+\beta,L-\beta$ by the [polar jet calculation](./R940-one-polynomial-moment-gives-a-closed-waist-and-an-automatic-polar-jet-without-a-fixed-cap.md). Choosing $L^2-\beta^2=K_{\rm pole}$ imposes Gauss at the pole as well, when such data are desired.

The one remaining scalar equation is
$$
             P=XY-ab h^2+p_r+d_s=0.                         \tag{2}
$$
This is just $ab(\det S-K_g)$ with the regular polar limit taken by continuity. For fixed metric it is quadratic in the affine fields with prescribed pole data. Smooth time-dependent sections can be replaced throughout by families continuous in time in the smooth space topology. No time derivatives enter.

## Actual positions at nonzero error

Use the [bidirectional transport](./R940-position-reconstruction-from-both-ends-with-integral-gauss-error-and-exact-patches.md) from the equator and the pole with $Z_r=bQ$ and the new radial frame matrix
$$
 A=\begin{pmatrix}0&-d&bh\\d&0&Y\\-bh&-Y&0\end{pmatrix}.
$$
The angular matrix is unchanged. Direct substitution gives $w_r=P n$, $v_r=b w\times Q$ for the two angular defects of that result. In the second identity the tangential term cancels by $b_s=ad$. Thus use the signed integrals of these right sides. The frame comparison at fixed radius is unchanged, as is the bound on $D_s$ for the position difference $D$. For $D_r$ replace $B_0$ by $b_{\max}B_0$ in the integral giving $N$, and in the final differential estimate replace $|\lambda'|N$ by $|\lambda'|N/b_{\min}$, taking maxima and minima over the circle. These replacements follow by using the unit radial derivative $b^{-1}\partial_r$. The pole calculation is unchanged. At the waist $Z_r=b e_3$ and $Z_{rr}=-bdT-bY n$ is horizontal. Thus reflection gives a $C^2$ map with exactly the prescribed section.

At $P=0$ the two maps agree after vertical placement and are isometric to $g$. The actual initial radius, upward motion along the chosen lines, focal and cylinder bounds of the radial criterion would suffice with the stated eight-frequency waist. Allowing general $b$ removes the assumption that all meridians from that waist are geodesics which reach the pole together. No claim is made here that (2) and the global inequalities have been attained.
