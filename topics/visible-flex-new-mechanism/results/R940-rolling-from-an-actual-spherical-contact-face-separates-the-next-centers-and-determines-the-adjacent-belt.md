# Rolling from an actual spherical contact face separates the next centers and determines the adjacent belt

**Proved.** In the geometry of the [signed-load theorem](./R940-no-antipodes-signed-offset-loads-and-actual-contact-pressure-on-the-fixed-middle-sphere.md), normalize the lower reach to one. Use $a=x+N(x)$ and $b=x-N(x)$ as center coordinates of a site. A whole positive center fiber over $a_0$ is described by a compact spherically convex set $K$ in an open hemisphere of unit normals,
$$
                    x=a_0-n,\quad b=a_0-2n,\qquad n\in K .
$$
It may be a point, an arc or a spherical face. The same geometry with orientations reversed applies at a negative center. The results below are geometric conditions on the **actual surface**. No estimates on the pressure weights are needed.

## Separation after two contacts

Consider a different positive center $a'$ sharing the negative center $b=a_0-2n$ with $a_0$. The normals of the corresponding two sites on this negative ball are $n,n'$ with central distance $0<t<\pi$. For a unit $f\perp n$,
$$
          n'=n\cos t+f\sin t,\qquad
             a'=a_0-2(1-\cos t)n+2\sin t\,f.                            \tag{1}
$$
Necessarily $f\cdot m\ge0$ for every $m\in K$. Indeed the shorter negative arc gives (1) for all intermediate times $0<u\le t$. The positive center so produced must lie at distance at least two from $a_0-2m$. Differentiate the squared-distance inequality at $u=0$ to obtain the assertion. In particular if $K$ has interior then $n$ is on its boundary, and at a smooth boundary point $f$ must be its unit inward conormal on the normal sphere.

For all $m\in K$ we obtain the strict separation estimate
$$
               (a'-a_0)\cdot(m-n)\ \ge (1-\cos t)|m-n|^2.             \tag{2}
$$
For an analogous outgoing center $a''$ at $m$ with central angle $u$ it follows that
$$
          |a'-a''|\ \ge (2-\cos t-\cos u)|m-n| .                      \tag{3}
$$
Thus **two different positive centers have at most one common negative center**, and conversely. In the incidence graph with an edge at each actual site there is no four-cycle on distinct vertices. This statement includes single or nonsmooth fibers and requires no regularity of a choice of contacts. On outgoing angles at least $\delta>0$, the first normal is a Lipschitz function of the new positive center, with constant at most $1/[2(1-\cos\delta)]$.

There is also an angular constraint at a simultaneous junction. Suppose from the same site a second positive-fiber normal is given by $m=n\cos v-g\sin v$ so the positive arc has outward initial **physical** tangent $g$. Then the negative arc of (1) has initial physical tangent $f$ and $f\cdot g\le0$. This follows directly from $f\cdot m\ge0$. In particular at a site in the interior of a positive arc the negative arc, if present, must leave orthogonally.

## The belt issuing from a spherical face

Let $K$ have a $C^2$ boundary segment with arclength parameter $s$ on the normal sphere, $n'=T$ and $f$ its inward conormal. Write
$$
                T'=-n+\kappa f,\qquad f'=-\kappa T .
$$
Spherical convexity gives $\kappa\ge0$ by differentiating the supporting inequality twice. Wherever negative arcs emerge from the segment, (1) and the shorter-arc property prescribe all points up to their ends. On any open parameter region swept out this way the actual position and normal are
$$
 \begin{aligned}
       X(s,t)&=a_0-(2-\cos t)n(s)+\sin t\, f(s),\\
       N(s,t)&=\cos t\,n(s)+\sin t\,f(s).
 \end{aligned}                                                        \tag{4}
$$
The negative center is $b=a_0-2n$, and the next positive center is (1). These coordinates are one-to-one since the negative center identifies $n$ and the normal identifies $t$. The assertion is conditional on the indicated arcs being present. In particular no lower semicontinuity of the length of the available arc is assumed.

Let $V=-n\sin t+f\cos t$ and $D=2-\cos t+\kappa\sin t$. Direct differentiation gives
$$
         X_s=-DT,\qquad X_t=V,\qquad N_s=(2-D)T,\qquad N_t=V.
$$
In the open belt $D>1$. The two principal values of $D_SN$ in directions $V,T$ and the two area factors are
$$
       k_V=1,\quad k_T=1-2/D,\qquad
       J_-=0,\qquad J_+\,dA=4(D-1)\,ds\,dt .                           \tag{5}
$$
The density in the actual signed-load theorem is therefore prescribed there by
$$
             h\,dA=4w_+(a')(1-\cos t+\kappa\sin t)\,ds\,dt .
$$
At $t=0$ the limiting pair of principal values on this side is $1,-1$. The portion with $0<t<\pi$ has neither a second saturated sign nor any other principal direction saturating the negative sign. This conclusion holds with continuous $\kappa$: the displayed coordinates are a regular $C^1$ parametrization and the displayed normal is $C^1$, which gives $C^2$ local graph functions by differentiating the slope obtained from the normal.

For any differentiable terminal time $t=\ell(s)\in(0,\pi)$,
$$
               \frac{d a'}{ds}=-2(D-1)T+2\ell'(s)V .                 \tag{6}
$$
It cannot be constant even to first order. The stronger finite-pair version (3) precludes an entire family of these outgoing arcs from ending on one other positive spherical face at any two distinct first normals.

If a further positive arc starts at the terminal curve with outgoing physical tangent $e$, that tangent is perpendicular to $d a'/ds$. To see this, a different negative center on the new positive fiber has distance two from $a'$, minimal among the whole terminal curve. The derivative of $a'$ is perpendicular to the chord to this center. Use the shorter arc and let the angular increment decrease to zero. Also $e\cdot V\ge0$ by the angular constraint applied to the returning negative tangent $-V$. Thus (6) determines the further direction uniquely:
$$
               e=\frac{\ell' T+(D-1)V}
                         {\sqrt{\ell'^2+(D-1)^2}} .                   \tag{7}
$$
Here the orthogonality to $N$ and to (6) gives the two possible signs and $D>1$ resolves the sign.

## Pressure on the open belt

Use the [all-focal representation](./R940-every-actual-double-contact-can-be-spread-as-positive-focal-pressure-on-its-entire-short-arc.md). On compact subpatches of (4), only negative pressure in the $V$ direction is possible. Indeed the nonnegative focal center estimate (3) in the [rolling-center proof](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md) converges there to the continuous directional quantities $1+\sigma D_SN[w,w]$. They vanish on the pressure, and (5) identifies the sign and line. If $m$ denotes the negative pressure in $(s,t)$ coordinates, then
$$
                 \partial_{tt}m+m=-4(D-1)w_+(a')\,ds\,dt .             \tag{8}
$$
For rigor apply the [joint center identity](./R940-convex-center-potentials-localize-pressure-even-for-accumulating-double-feet.md) to smooth tests of $(a,b)$. On the belt $L_a$ is the ordinary second derivative along $t$, with $b$ fixed. The angle $t$ is smooth in $(a,b)$ here as the arccosine of the scalar product of $(a_0-b)/2$ and $(a-b)/2$. A continuous compactly supported factor of $s$ can be uniformly approximated on a compact subarc by smooth functions of $b$ alone since $b$ is injective. These factors are never differentiated in $L_a$. For tests in a small rectangle multiply also by a smooth cutoff in $(a+b)/2$, equal to one on a neighborhood of the rectangle with support on the surface inside a slightly larger belt chart. Use the approximations on that larger chart, including the zero portion of the transverse factor. Passing to the limit gives the product tests of (8), hence the distributional identity.

If the belt reaches two free edges where both endpoint pressure densities vanish and $\ell(s)<\pi$, then for each such line the longitudinal Dirichlet solution of (8) has total mass
$$
    \int_0^{\ell(s)}
       \left(\frac{\cos(t-\ell(s)/2)}{\cos(\ell(s)/2)}-1\right)
                              4(D-1)w_+(a')\,dt .
$$
Indeed the parenthesis is the zero-boundary solution of $-g''-g=1$, so integration by parts gives the formula. The statement applies to the density with respect to $ds$ when these traces are imposed. More explicitly on each smaller rectangle subtract a particular solution obtained by integrating the continuous source with the sine kernel. The homogeneous remainder is $\cos t$ and $\sin t$ times signed transverse measures, by ordinary one-dimensional distributional integration (pair first with transverse tests and determine the coefficients by two fixed longitudinal moments). On an interval with both zero traces, the determinant $\sin\ell$ is nonzero and the singular transverse homogeneous terms vanish. The expression bounds the mass by $(\sec(\ell/2)-1)$ times the integrated load on that line. These boundary conditions are conditional. Nonzero traces and the outgoing terms in (7) can transfer forces to other pieces. In particular (8) alone does not exclude a closed pressure network.
