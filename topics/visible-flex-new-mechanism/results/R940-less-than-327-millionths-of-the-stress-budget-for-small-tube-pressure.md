# The small-radius pressure price is below 327 millionths of the stress budget

**Proved.** Use the polynomial seed $X$ and its enlarged middle metric $g$ in the [all-chord construction](./R940-exact-C1-motions-with-arbitrarily-little-chord-contraction-on-all-scales.md). Consider any sequence of single poses, allowing different times, with $r_j\to0$. Suppose $S_j$ are closed $C^{1,1}$ surfaces of reach at least $r_j$, marked by homeomorphisms from the material sphere. Assume:

* intrinsic distances agree with those of $g$ up to factors $1+o(1)$ uniformly in the pair,
* marked Euclidean chords are at least $(1-o(1))$ times those of $X$ at the chosen times.

For nonnegative focal pressures $F_j$ of the two signs, arbitrary finite tangent matrix stresses $T_j$ and vector loads $\lambda_j$ satisfying for every smooth ambient field
$$
 \int \big(-N\cdot DV N+2u\cdot DV u-\sigma r_jN\cdot D^2V[u,u]\big)\,dF_j
             +\int DV:dT_j+\int V\cdot d\lambda_j=0,                 \tag{1}
$$
we have
$$
       F_j(1)\le\big(\sec(.02555)-1+o(1)\big)
                      \big(\|T_j\|_*+r_j\|\lambda_j\|\big).         \tag{2}
$$
Use nuclear total variation for matrices. Here $\sec(.02555)-1<.00032650$. There is **no derivative cost for the marking**, no loss proportional to an unweighted area, and no hypothesis that the stress or the load is diffuse. Whenever actual contact pressures occur in the [signed penalty problem](./R940-no-antipodes-signed-offset-loads-and-actual-contact-pressure-on-the-fixed-middle-sphere.md), use their [positive replacement by focal pressures](./R940-every-actual-double-contact-can-be-spread-as-positive-focal-pressure-on-its-entire-short-arc.md) of exactly the same mass.

## A limiting cylinder

Use units $r_j$ in both the material and ambient coordinates at arbitrary sites. The [whole-plane proof](./R940-a-whole-family-of-straight-material-lines-at-every-shrinking-scale-up-to-the-tube.md) gives, along a subsequence, convergence on each bounded window to $U(s,t)=se+\gamma(t)$, with normal convergence. The intrinsic hypothesis suffices in that argument. For clarity, the short chord estimate still holds for the $C^{1,1}$ surfaces. In unit reach the nearest projection of the segment between sufficiently close sites is a path of length at most twice the chord by the two ball inequalities. Parametrize a minimizing path by arclength. It is $C^{1,1}$ with acceleration normal of magnitude at most one a.e.: in local $C^{1,1}$ graph coordinates, the weak energy equation with Lipschitz metric gives a Lipschitz momentum by testing coordinate translations times a scalar bump and bounding the change of the metric by its Lipschitz constant. More explicitly, for local coordinate curve $z$ and metric $G$, minimality under $\pm h\psi$ implies
$$
 \left|\int G(z)z'\cdot\psi'\right|\le
                         \tfrac12\operatorname{Lip}(G)\int |z'|^2|\psi|.
$$
The ambient acceleration after this regularity step is normal by first variation: integrate the cross term of the squared velocity by parts before passing to the limit in $h$, and the squared change of velocity is $O(h^2)$ by the graph regularity. The ball inequalities then bound its normal component by one. Projecting onto the midpoint tangent gives the same sine estimate as for smooth surfaces. Normal convergence also follows directly from the Lipschitz normal bound along short paths and the ball inequalities applied to all limiting chords.

The limit cylinder has a global lower chord bound
$$
       |U(z)-U(w)|\ge \beta |z-w|,\qquad
       \beta=\sqrt{.999893}/1.000055>.99989150 .
$$
Indeed on the fixed smooth seed the differential has this lower bound relative to $g$ by the 107 ppm test and the middle enlargement. The chord expansion is uniform in time. In particular a circular subarc of radius one of $\gamma$ cannot have length $\ge d=.05110$, since $\sin(d/2)/(d/2)<.99989121$. No extraneous part of the surface enters a fixed bounded ambient window: the chord bound against $X$ and its uniform inverse local bound put all such sites in a bounded material window. The latter follows from smooth compact embedding of the seed movie and its uniform lower singular value.

On any open window we take local weak limits in (1) whenever the total masses there are uniformly bounded. In unit coordinates take $V_j(x)=r_j V((x-x_j)/r_j)$, so the rescaled measures are $F_j,T_j,r_j\lambda_j$ with an optional common normalization. In the limit equation on the cylinder write these as $F,T,\lambda$. Its validity for ambient fields supported over compact subwindows follows by using the convergence of positions, tangencies and normals and cutoffs excluding the rest of the surface.

## Transverse reduction, including singular measures

Write $v(t)=\gamma'(t)$ and orient so $N'=-k v$, $v'=kN$ a.e. Use signed distance $D$ on a local cylinder tube. For a smooth even nonnegative convolution at radius $\eta$ write $W=\nabla D_\eta$. The test $V=fD_\eta W$ with any nonnegative smooth local cutoff $f$ gives
$$
         \int f(1+\sigma u\cdot DWu)\,dF=o(1).
$$
Indeed $D_\eta=O(\eta^2)$ on the surface, $W=N+O(\eta)$, $DW=O(1)$ and $D^2W=O(1/\eta)$. Tangent stress terms vanish in the limit. Derivatives falling on $f$ cost $O(\eta)$ since $D_uD_\eta=O(\eta)$. The averaged integrand is bounded below by $-O(\eta)$ since $\|D^2D\|_{\rm op}\le1+O(\eta)$ a.e. there. This local argument is also the qualitative part of the [center estimate](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md). The $e$ row of the distance Hessian vanishes. Consequently $u=\pm v$ almost everywhere for $F$. Moreover on every smaller compact window
$$
 \int\!\!\int \rho_\eta(x-y)|D^2D(y)u+\sigma u|^2\,dy\,dF(x,u,\sigma)\to0 .       \tag{3}
$$
Here $\rho_\eta$ is the kernel. It follows that the two sign marginals $\mu_+,\mu_-$ are mutually singular, since along a subsequence $v\cdot DWv$ converges to opposite values on them.

Next use $V=fW$. On the pressure directions $N\cdot D^2W[v,v]\to-1$ in local $L^1(F)$. In fact, keeping $v=v(t)$ constant under ambient differentiation, this expression is the integral of $\partial_v\rho_\eta(x-y)$ against
$$
          (N(x)-\nabla D(y))\cdot D^2D(y)v.
$$
Replace the second factor by $-\sigma v$ by (3) with a twice larger kernel, using $|N(x)-\nabla D(y)|=O(\eta)$ and $|\nabla\rho_\eta|\le C\eta^{-1}\rho_{2\eta}$. The result is $\sigma v\cdot DWv\to-1$. Thus the undifferentiated focal coefficient tends to $-\sigma$. The cross term with one derivative of $f$ vanishes since $N\cdot DWv=O(\eta)$. Extract a limiting measure $H$ for $DW:dT+W\cdot d\lambda$. It satisfies $|H|\le |T|_*+|\lambda|$. We obtain
$$
   \int(f+D^2f[v,v])\,dP+\int D_N f\,dM=\int f\,dH,                \tag{4}
$$
with $P=\mu_+-\mu_-$ and $M=\mu_++\mu_-=|P|$.

Locally on a rectangle disintegrate by $s$ against the projection of $M+|H|$. A common full measure set suffices by taking a countable dense set of smooth tests. In the transverse curve use a linear ambient coordinate $x$ with $x'(t)>1/2$ on a small interval. Applying (4) with functions of $x$ gives, on each such slice, that the second distributional derivative of $(x')^2P$ in $x$ is a measure plus a first derivative of a measure. Thus $P$ is absolutely continuous on the slice: one integration gives a measure for the first derivative locally, the next gives a function of bounded variation. Hence $M$ too is absolutely continuous there. At almost every $t$ in arclength the mollified tangent Hessian tends to $-k(t)$ by differentiation in the normal chart, so (3) gives $k=\sigma$ almost everywhere for $\mu_\sigma$. In (4) the second-order term together with the normal term is exactly the arclength second derivative acting against $P$. To use any smooth arclength test, represent it as a $C^{1,1}$ function of $x$ and smooth in $x$. The second derivatives converge a.e. with a common bound and both lower derivatives converge uniformly, which now suffices. Therefore on almost every slice
$$
                       P=p(t)\,dt,\qquad p''+p=H.                   \tag{5}
$$
The density has a continuous representative with locally bounded variation of its first derivative. The same argument applies on disks by exhausting with countably many rectangles and disintegrating with a common dominating marginal.

## Price of the sign intervals

On any interval of strict sign of $p$, the curvature $k$ equals its sign a.e., so this is a circle arc of length less than $d$. Each such interval meeting the disk $B_L$ in $(s,t)$ has both endpoints inside $B_{L+2d}$ when the equation holds there. At the endpoints $p=0$. For an interval of length $\ell<d$, the Dirichlet Green kernel of $-\partial_t^2-1$ is nonnegative: on $[0,\ell]$ it is $\sin(\min(t,z))\sin(\ell-\max(t,z))/\sin\ell$. Its integral in $t$ is at most $\sec(\ell/2)-1$ by solving with right side one. Thus after summing disjoint intervals and integrating the slices,
$$
      F(B_L)\le c\,(|T|_*+|\lambda|)(B_{L+2d}),\qquad
                         c=\sec(.02555)-1.                         \tag{6}
$$
Endpoint atoms are unnecessary for this upper bound.

## Return to the closed surface

Let $G_j=|T_j|_*+r_j|\lambda_j|$ and also write $F_j$ for its site marginal. Use $g$-balls on the material sphere. For each fixed $L>1$ and $\xi>0$, at all sufficiently late indices, uniformly in the center,
$$
 F_j(B_{Lr_j})\le cG_j(B_{(L+1)r_j})+\xi(F_j+G_j)(B_{(L+1)r_j}).
$$
Otherwise normalize by the last total mass in a failing ball. Pass to local measure limits in the open disk of radius $L+1$, keeping also a limit of the normalized total $G_j$ in that ball. Compactness on the smaller disk bounds the limiting upper mass of the left by the mass in the closed disk of radius $L$. Apply (6) with $L+1/4$ and use lower semicontinuity of variation on the larger open disk. This contradicts the fixed excess $\xi$. Rescaled intrinsic balls converge to the indicated Euclidean disks by the uniform metric comparison in charts.

Integrate the displayed inequality over all centers with $dA_g$. Each site is counted with weight $\pi (Lr_j)^2(1+o(1))$ or $\pi((L+1)r_j)^2(1+o(1))$ uniformly. Let $\xi$ decrease to zero and then $L$ increase to infinity to obtain (2). The proof does not control the price at macroscopic radius, or when all-chord comparison is removed.
