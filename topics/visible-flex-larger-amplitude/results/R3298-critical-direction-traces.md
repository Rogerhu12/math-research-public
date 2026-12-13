# R3298. Include the critical half-Hölder case by transporting a single positive trace

In R3290 the two unoriented line fields on their respective closed projections need only be Hölder of order $1/2$. All the other hypotheses and the conclusion of that result are retained. In particular the continuous normalized strain example works at exponent **equal** to $1/2$. An estimate $O(\sqrt h)$ by itself would give an $O(1)$ error in the chamber identity, which need not be small compared to any of the strict support margins. The step below removes that entire error by equilibrium.

## Preliminary bounded interaction

Use the hypothetical equilibrium, signs $m,n$, and $\mu=m+n$ of R3290. All local arguments apply to either order of the signs. The linear growth $\mu(B_h)\le Ch$ there is unchanged. The like-sign contributions in absolute value now integrate to $O(1)$ by the same argument. The identity and strict sign on mixed pairs therefore give a **bounded** integral of the mixed product. The lower kernel bound in R2962 then implies in each relatively compact coordinate rectangle, for every fixed finite $R$,
$$
 \int n(B_{Rh}(p))\,dm(p)\le C_R h^2 .
 \tag{1}
$$
Indeed smooth at a sufficiently large constant times $h$. For each such pair the intersection of the two inner kernel balls has area at least $c_R h^2$, and each kernel is at least $c_R/h^2$ on that intersection. Coordinate and round distances are locally comparable.

Take $h=2^{-j}$ throughout the next steps. At $m$-almost every point $p$, simultaneously for all positive integers $R$,
$$
 n(B_{Rh}(p))=o(h^{3/2}).
 \tag{2}
$$
This follows by summing (1) after division by $h^{3/2}$ and applying Tonelli. No density of $m$ with respect to surface area is assumed.

## A positive scalar flux and its trace

Fix $p$ in the support of $m$ satisfying (2). Use the two separating world vectors $a,b$ of R3274 in a small neighborhood. In the case of a single sign use the corresponding single-line choice in R3290. Use $x=a\cdot X$ as one coordinate and complete to a $C^1$ chart $(x,y)$ with nonsingular differential. Translate $p$ to the origin. Denote a unit world mark by $U$, its material vector by $u$ and its sign by $\sigma$. The ambient equilibrium tested with $b$ times a scalar is
$$
 \partial_x\rho+\partial_y J=0,\qquad
 (\rho,J)=\sum_{\rm signs}\sigma(b\cdot U)(u^x,u^y)\,d\mu_{\rm sign}.
$$
These are pushforward measures, with $u^x=a\cdot U$. The first component is comparable to $\mu$ and $|J|\le C\rho$. In a smaller rectangle the projection of $\rho$ onto $x$ has bounded density by R3274. Hence write $\rho=dx\,\rho_x$ and $J=dx\,J_x$ with locally uniformly bounded slice masses.

For every compactly supported smooth $\phi(y)$ the derivative of $\rho_x(\phi)$ is $J_x(\phi')$, essentially bounded by $C\|\phi'\|_\infty$. Consequently the nonnegative slices have a weakly continuous representative on the open interval of $x$ values. To construct it use a countable dense family on compact subintervals in $y$, extend the Lipschitz representatives from common good $x$'s, and use the local mass bound and positivity. This yields a trace at $x=0$ regardless of which $p$ was fixed.

## The tangent measures on these scales

Use the rescaling $(x,y)\mapsto (x/h,y/h)$ and divide the pushed measures by $h$. On compact sets the rescaled $\rho$ is bounded and its slices are exactly $\rho_{hx}(h\,dy)$ in pushforward notation. Their local mass bounds are uniform even after this rescaling. The Lipschitz estimate for the rescaled tests is the same, since the two factors $h$ and $1/h$ cancel. Every subsequence thus has a further one converging weakly on compact subsets of the plane, with slice convergence against compact tests uniform on compact $x$ intervals by equicontinuity. The limiting trace at zero is $\rho_0(\{0\})\delta_0$, by bounded convergence in the single fixed slice.

By (2) the rescaled $n$ disappears. The continuity and simplicity of the first mark make the limiting flux equal to $c$ times the limiting density, $c=u^y(p)/u^x(p)$. Thus every limit is the constant-velocity transport of this trace,
$$
 \rho_0(\{0\})\,dx\,\delta_{cx}(dy).
$$
This follows by testing with translated functions of $y-cx$. Therefore the rescaled $m$ also converges to a constant multiple of this line measure, possibly zero, by dividing by the limiting positive flux coefficient. In particular no second parallel line occurs at a nonzero scaled offset.

## First angular variation on the line

Choose consistent local orientations for the first mark, and write $U_0=U(p)$. The functions
$$
 W_h(z)=(U(hz)-U_0)/\sqrt h
$$
on the rescaled first support are locally bounded and uniformly $1/2$-Hölder there. They vanish at zero. Extend componentwise by the infimum extension with the same Hölder constant in the square-root distance. Pass on any subsequence to a further one converging uniformly on compact sets. Write $W$ for the limit.

Test the vector equilibrium against a rescaled scalar test times any constant vector $d$ perpendicular to $U_0$. After the measure and coordinate rescaling above divide by $\sqrt h$. The entire opposite contribution tends to zero by (2). If the limiting first mass is nonzero, the first contribution gives
$$
 \int (d\cdot W(x,cx))(\partial_x+c\partial_y)\psi(x,cx)\,dx=0 .
$$
Here the constant nonzero factors, including $u^x(p)$, have been removed. Hence this component is constant on the line and zero by continuity at zero. The component along $U_0$ is zero there as well, since unit length gives $U_0\cdot W_h=-\sqrt h\,|W_h|^2/2$ on the first support, and every point of the limiting line is approached by those supports. This proves for each fixed $R$, also when the limiting mass is zero,
$$
 \frac{1}{h^2}\int_{B_{Rh}(p)} |U(q)-U(p)|^2\,dm(q)\longrightarrow 0 .
 \tag{3}
$$
Indeed one may majorize the rescaled integral by a continuous compact cutoff times $|W_h|^2$ integrated against the rescaled mass. Every subsequence admits the argument just given.

## Return to the chamber identity

The left member of (3) is uniformly bounded by the Hölder and linear growth bounds. Use a finite cover with consistent local orientations and integrate by dominated convergence over $p$. In the R2962 pair formula the absolute product of the alternating factors for like signs is bounded by $C(|U(q)-U(p)|^2+h^2)$ on each such patch, using the Lipschitz left inverse of $dX$ in smooth material coordinates. The integrated product of the two smoothing kernels is bounded above by $Ch^{-2}$ and vanishes unless the two centers are within $2h$. Thus the entire like-sign error tends to zero, for each sign separately.

The mixed product now tends to zero as in R3290 along the same dyadic sequence. The comparisons, convolution contradiction on the asymptotic rectangles and seam argument there need only this sequence. They exclude the hypothetical equilibrium and give the stated uniform relative descent. This does not estimate the starting error or impose Hölder control on the subsequent normalized tensors.
