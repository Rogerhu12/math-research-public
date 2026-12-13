# All four hard sides of the raised U quarter pass the full initial distance test

**Proved.** Use the [longer-leg dimensions and real end sections](R940-the-true-U-roof-excludes-the-original-full-cap-data-but-a-longer-leg-passes-all-cap-and-middle-ring-chords.md)
$$
 B=1.10,\quad b=.55,\quad A=.62,\quad H=1.21,\quad F=3.28 .
$$
One can prescribe both complete caps, a positive-width complete middle annulus and **both longitudinal passages through transverse arclength $.01$ on either side of their equators**. For every $\epsilon>0$ there is a smooth closed carrier as in that construction with
$$
 |X_t(i)-X_t(j)|\le (1+\epsilon)d_{G_0}(i,j)                          \tag{1}
$$
for every pair of these material labels, for the full time interval, including labels on different parts. The metric on the right is the actual initial first form, and the distance uses the whole closed sphere. In particular this passes the chord test at one ppm. All prescribed parts have an exact common metric and the diameter, tube and both displacements are as in the linked result. One of the remaining quarter disks together with its reflections still needs an isometric filling. Small loss in (1) is a choice of geometry. This does not give a refining sequence for the fixed-metric error in the disk interiors.

We first prove the result with **zero** loss on the ideal limiting carrier. We use the actual hard passages of [the long-wall construction](R940-macroscopic-exact-walls-up-to-the-roof-of-the-U-by-uniform-hyperbolic-scaling.md), with the dimensions above, for the final transfer to smooth bodies.

## The four sides and reductions

Take the left half of the U from the rigid end rim $V$ to the stationary middle ring $E$, including the full transverse circle. Its initial straight has length $\ell=A+F/2=2.26$, then the bend has angle $\pi/2$. In the upper half use arclength $w\in[0,W]$ from the outer plane point to the inner, and reflect to get the lower half. Write
$$
 \begin{aligned}
 W &=2H+\pi b,\quad h_0=.01,\quad R=B+b=1.65,\\
 \theta&=\max(0,\min(\pi,(w-H)/b)),\quad r(w)=B+b\cos\theta,\\
 Y(w)&=\min(w,H,W-w)+b\sin\theta .
 \end{aligned}
$$
Thus the height is $\pm Y(w)$, with zero on the symmetry plane. The metric in the straight is a product and in the bend is $dw^2+r(w)^2 d\alpha^2$ for turning angle $\alpha$. The other two prescribed parts are the outer and inner walls $O,I$ at $|y|\le h_0$, with $y$ the signed height. Their plane projections are circular offsets and their material lengths are measured along those offset curves. The moving straight lengths are $\ell-f$ and $f$, where $f=Ft/2$. The two turning radii are $R$ and $B-b=b$.

We need only compare paths in this half with endpoints on any of the four sides. A path leaving it through one ring and returning to the same ring pays at least the target chord between those contacts by rigidity. Between different rings it pays that chord by the preceding full-rim result, which also applies on the right. More explicitly one can cut a global path at its first and last visits to the union of the three rim sections. If the two visits are at different rims, use one or two full crossings between them, with rigid middle contacts between the crossings. Endpoints in the caps use their rigidity up to the rim. With no such visit the path lies in one of the halves or one rigid cap. The triangle inequality gives the closed comparison. The pair $V,E$ is already proved, as are pairs on one rigid ring.

In every phase the entire transverse curve at a given station is congruent to the same transverse profile. Applying the minimum longitudinal coefficient pointwise, the initial metric dominates
$$
                 d x_{\rm in}^2+dw^2,
$$
where $x_{\rm in}$ is arclength along the inner offset. This proves the comparison within $I$. For opposite walls, the circular transverse cost alone is at least $W-2h_0>4.12$. For reference, plane coordinates on both offsets increase horizontally and decrease vertically from $V$ toward $E$. At the same station the inner offset is to the right and above the outer by components at most $2b$. If the outer point is earlier along the axis, the two absolute coordinate differences are at most $R+f$ and $\max(2b,b+\ell-f)$. In the other order use $\max(2b,b+f)$ and $R+\ell-f$. The larger of the two resulting norm bounds, including height difference $2h_0$, is below $4.07$ by convexity in $f$ and the endpoint values.

For two points of $O$, write $m\le\ell+R\pi/2$ for their longitudinal difference. A path on the outer flat face pays the Euclidean product distance. Otherwise let $\beta$ be the largest unsigned angle visited on the transverse circle. The length squared is at least
$$
 m^2- m b\pi(1-\cos\beta)+4(H-h_0+b\beta)^2 .
$$
Indeed the longitudinal cost is at least the positive part of $m-b(1-\cos\beta)\pi/2$ and the transverse variation is at least $2(H-h_0+b\beta)$. Use $1-\cos\beta\le\beta$ and $16(1.19)>m\pi$ to bound the displayed expression below by $m^2+4h_0^2$. This suffices.

## From a rigid ring to the inner wall

Let $m$ be the inner longitudinal distance from the chosen ring to the wall mark. Relative to the common inner corner on that ring, the target transverse mark is displaced outward in the plane by $\sigma=b(1-\cos\beta)$, where $\beta$ is angle from the **inner** side. Write $\Delta$ for its signed height difference from the wall mark. The transverse arclength distance $d$ on the circle satisfies on the round part and the inner face
$$
 d^2-\Delta^2-\sigma^2
 \ \ge\ 2b(1.20)(\beta-\sin\beta)
        +b^2[\beta^2-2(1-\cos\beta)].                                \tag{2}
$$
In fact on the round part use the actual height from the wall mark to the start of the round, at least $1.20$, and expand the squares. On the inner vertical part both sides vanish. On the opposite flat face $\beta=\pi$, $d\ge1.20+\pi b$ and $|\Delta|\le1.22$. The two possible arcs have minimum length $2H+\pi b-|y_{\rm in}+y_{\rm out}|$. In particular $d-\pi b\ge H-h_0$, and $\Delta^2-(d-\pi b)^2\le 4Hh_0$. Thus on that flat face allow a subtraction of $4Hh_0$ in (2), which will be covered by the strict estimates at $\beta=\pi$ below.

From the chosen corner to the wall mark in the target traverse a straight $c$, a turn of angle $\gamma\in[0,\pi/2]$ with radius $b$, and possibly a final straight $e$ when $\gamma=\pi/2$. The initial straight may itself be cut short. Thus $m=c+b\gamma+e$. The two planar travels are $c+b\sin\gamma$ and $b(1-\cos\gamma)+e$, with the latter directed **away** from the displaced transverse mark. The squared initial distance lower bound is $m^2+d^2$. Subtract the squared target chord, put $x=1-\cos\gamma$, $z=1-\cos\beta$, and divide by $b^2$. The result is at least
$$
 \gamma^2-2x+\beta^2-2z -2xz
 +\frac{2(1.20)}b(\beta-\sin\beta)
 +\frac{2c}b(\gamma-\sin\gamma)
 +\frac{2e}b(c/b+\gamma-1-z),                                       \tag{3}
$$
with the correction at $\beta=\pi$ just noted.

Here $\gamma^2-2x\ge x^2/3$ and $\beta^2-2z\ge z^2/3$ from the first two terms of $\arcsin$ on the half-angle. Also
$$
 \beta-\sin\beta\ge z^2/2,\qquad
 \beta-\sin\beta\ge(\sqrt2/3)z^{3/2}.
$$
The first follows by differentiation and the second by integrating $\sqrt{z/(2-z)}$. If $z\le.58$ the second bound gives $(2(1.20)/b)(\beta-\sin\beta)\ge(8/3)z^2$. Thus the expression without the last term is nonnegative by a square. If $z\ge.58$, minimize $x^2/3-2xz$ at $x=1$ on $[0,1]$. The remaining lower bound
$$
       1/3+(1/3+1.20/b)z^2-2z
$$
is positive there and exceeds $4$ at $z=1.69$. For $V$ one has $c\ge A$ whenever $e>0$, and $e\le F/2$. The last term can then be negative only for $z>1.69$ and loses less than $1.86$, also leaving the stated correction at $z=2$. For $E$ and $e>0$, $c$ ranges from zero to $\min(F/2,m-b\pi/2)$. The squared target chord is convex in $c$ on this interval. At zero it is the actual initial chord. At the other endpoint either $e=0$ or $c=F/2$ and the final term is nonnegative. This proves both pairs.

## From the end rim to the outer wall

Measure the transverse displacement $\sigma$ from the outer corner toward the inside. In the target use distances $c,e$ and angle $\gamma$ as above with radius $R$. The planar squared chord is
$$
       (c+R\sin\gamma)^2+(R(1-\cos\gamma)+e-\sigma)^2 .
$$
The height difference is fixed. At fixed $m=c+R\gamma$ with $e=0$, the derivative in $\gamma$ of the displayed expression equals $-2R[c(1-\cos\gamma)+\sigma\sin\gamma]\le0$. Increasing the phase decreases the first straight length. If a final straight $e$ is reached, the change from the position $(c+e,0)$ at the same full angle to $(c,e)$ in the displayed formula is $-2e(c+\sigma)$. Thus the initial chord already dominates.

## From the middle ring to the outer wall

Measure $m$ from $E$ on the outer offset. Now $c$ first increases from zero. In the complete-turn region the squared target chord is convex in $c$. In the partial turn the derivative of half the squared chord at fixed $m$ in $c$ is $c(1-\cos\gamma)+\sigma\sin\gamma\ge0$. On the unturned straight it is constant. Hence only the initial and terminal targets need to be tested.

For the terminal target define $C=F/2$, $J=R\pi/2$ and, for $0\le l\le\ell+J$, put
$$
 c=\min(l,C),\quad \gamma=\min(\pi/2,(l-c)/R),\quad e=(l-C-J)_+,
 \quad X=c+R\sin\gamma,\quad Z=R(1-\cos\gamma)+e .
$$
If the outer wall mark has height $y_0$, the target distance is the value at $(m,w)$ of
$$
        D(l,w)=\sqrt{X^2+(Z-\sigma)^2+(y-y_0)^2},\qquad
 \sigma=b(1-\cos\theta),\quad y=\pm Y(w).
$$

Clip the initial path's outer arclength coordinate to the interval between the marks. This decreases length because only transverse motion remains beyond the clipped interval. If the path starts in the straight, replace the part up to its last visit to the junction by a shortest path on that straight product cylinder, using the junction's actual transverse endpoint. Equivalently one may project that part onto the straight and then take the product shortest path. The bend portion starts at the junction or at the original mark when $m\le J$. We use two estimates depending on the largest unsigned $\theta$ reached on that bend portion.

### Small angles

Suppose the largest angle is at most $1.30$. The replaced straight path uses the short arc through the same outer neighborhood. Set $l$ equal to the initial outer longitudinal coordinate measured from the wall mark toward $E$, so the initial endpoint has $l=0$ and the final one has $l=m$. The initial metric dominates
$$
       \lambda^2 dl^2+dw^2,\qquad
       \lambda=(B+b\cos\theta)/R .
$$
We show that $D$ has gradient norm at most one for this smaller metric. The values at the two endpoints are zero and the target chord. On the flat face this is immediate from the unit planar speed of $(X,Z)$. On the round part, after squaring and multiplying by $D^2$, the required inequality is
$$
 X^2+(Z\cos\theta+U)^2\ \ge\
        \lambda^{-2}\big(X\cos\gamma+(Z-\sigma)\sin\gamma\big)^2,
 \qquad U=\sigma+(H\mp y_0)\sin\theta .
$$
For $e>0$ the absolute value after dividing the right linear expression by $\lambda$ is $R+e/\lambda<R+C=X$ since $e\le A$. For $e=0$ it is $R\sin\gamma+c\cos\gamma/\lambda$. Subtracting its square from $X^2$ and completing the square in $\sin\gamma$ gives the lower bound
$$
       -c^2(\lambda^{-2}-1)-R^2(1-\lambda)^2
       =-c^2(\lambda^{-2}-1)-\sigma^2 .
$$
Use $\cos\theta\ge0$. After division by $\sigma$ it suffices that
$$
 \frac{1.20^2(1+\cos\theta)}b+2(1.20)\sin\theta
             \ge \frac{C^2(1+\lambda)}{R\lambda^2}.
$$
On $[0,.8]$ use $\cos\theta\ge.696$ and on $[.8,1.30]$ use $\cos\theta\ge.267$, $\sin\theta\ge.717$. These give respectively $4.44>3.84$ and $5.03>5.02$ with the left and right sides rounded inward for the comparison. Continuity covers zero angle. Integrating the gradient bound along the path proves the chord inequality.

### Larger angles

First take $y_0=0$. Fold in the plane. By the argument of [the earlier cap test](R940-the-true-U-roof-excludes-the-original-full-cap-data-but-a-longer-leg-passes-all-cap-and-middle-ring-chords.md), write $q$ for the largest $w$ on the bend portion, $v$ for the terminal transverse coordinate, and
$$
 f=(m-J)_+,\qquad \psi=\min(\pi/2,m/R),\qquad
 G(x)=\int_x^q\sqrt{1-(\mu/r(w))^2}\,dw .
$$
For each $0\le\mu\le r(q)$ there is a lower bound
$$
       \psi\mu+G(v)+
       \begin{cases}
       G(0) & m\le J,\\
       \min_{0\le z\le q}[\sqrt{f^2+z^2}+G(z)] & m\ge J .
       \end{cases}                                                   \tag{4}
$$
At equality either is allowed. The simpler bound $\sqrt{(f+\psi r(q))^2+(2q-v)^2}$ also holds.

The [checker](../scripts/r940_lower_the_initial_U_crossing_cost_from_the_outer_plane_to_the_raised_middle_ring.js) verifies that the maximum of these bounds exceeds $D(m,v)$ by more than $.021$ whenever $q\ge H+1.30b$. With $n=1024$ each of the two ranges for $m$ is split into $n$ equal units, and the transverse units are $\Delta=W/n$. Start with both complete boxes for $(m,v,q)$ and bisect each dimension if needed. The target is bounded above by its center value plus the sum of the two half-widths in $m,v$, by unit speed. Take the lower endpoints of $f,\psi$ and $r(q)$ in the elementary bound and use the positive part of twice the smaller $q$ minus the larger $v$ for its transverse term. In (4) take $\mu$ as a listed fraction of the radius at the larger $q$. For the lower primitive use right Riemann sums as in the linked proof, terminating at the smaller $q$. Values beyond that limit may be negative. Round each candidate $z$ to the nearest transverse unit, paying at most $\Delta$ for the two terms together. The lower bound at the upper $v$ can use clipping to the upper $q$. These relaxations include all endpoints and all paths.

The default V8 run (or run the script with Node, no arguments) used $38316$ boxes and accepted $31819$ leaves. The minimum table gap exceeded $.022$. The same elementary Taylor and bisection errors as in the linked cap test are covered by $.001$. In particular the primitive radicands have error below $3\cdot10^{-10}$, there are at most four sums of length at most $W$ in any bound, and minimizing a table does not add its entry errors. The single JSON line with LF has SHA-256
`795ebd945367bc41142c2637ed1ee3f07a5bf2091f7751dc5f49a917db2767f8`.

For $|y_0|\le h_0$ prepend the transverse walk from zero height to the prescribed wall mark, which costs at most $.01$. The desired target chord can also increase by at most $.01$. This leaves positive slack in the larger-angle test. It suffices here to apply (4) to the existing bend portion, using the prepended cost on the straight or, for a bend-only path, keeping the added transverse walk at its original station. The bend maximum still belongs to the checked range. This finishes the ideal four-side proof.

## Relative transfer through all short distances

Use smoothings tending to zero in the linked constructions, with the optional independent displacement adjustments zero. Take the extra common central bar length tending to zero, all the actual wall widths at least $.01$ to either side of their center, and shrinking positive widths for the middle annulus and the complete end collars. The exact wall construction works on any fixed compact part of the height plateau. In choosing its scale after each axis smoothing, require the wall splices to converge in spatial $C^1$ to the original stretched surfaces at the same axial stations. This is possible by its scaled transverse estimate. Likewise take the integral corrections arbitrarily small. For (1) the area re-registration off the hard labels is immaterial.

Suppose for contradiction that a fixed positive loss in (1) is exceeded along a subsequence. All hard points have convergent subsequences in the limiting material charts and in both placements, with the rigid ring labels and the offset arclength labels used above. Bounded-length shortest paths on the closed initial bodies have subsequential uniform limits at bounded speed. If the initial distances stay bounded below, the ideal comparison and lower semicontinuity give a contradiction.

For distances tending to zero the initial paths shrink into the neighborhood of one limiting hard point. The key is control in material charts at the initial elbows, even as the limiting axis curvature jumps there. Write the smooth side profile as $C(s)-a(w)N(s)+y(w)W_{\rm ht}$, with $W_{\rm ht}$ the height vector and $w$ arclength around the profile. On the unspliced side use
$$
                 x=s+a(w)\alpha_t(s).
$$
At fixed $x,w$ the actual metric, before the small splices, is
$$
                  (dx-a'(w)\alpha_t(s)\,dw)^2+dw^2 .
$$
The coordinate change and its inverse have bounded first derivatives uniformly since $1+a\kappa$ has a uniform positive lower bound. It agrees with the rigid labels at the ends and in the common center germ. At the hard walls one can use instead an $a$ frozen to the respective signed radius on the designated plateau and smoothly cut back to the original $a$ before leaving the plateau. On the plateau the profile converges in $C^1$ to the vertical line by the constant stretch. The difference of the coordinate changes is small in first derivatives by taking the stretch sufficiently large **after** the axis smoothing. This choice realizes the exact wall labels. The splice estimates of the linked constructions perturb the displayed metric by uniformly vanishing errors in these coordinates.

Near any limiting hard wall point $a'$ tends to zero. Near an end section or the middle section the turn $\alpha_t$ has the same limiting value in every phase, since the arclengths there agree and the turns are uniformly Lipschitz in station. Both statements hold along the shrinking paths, also on the other half by reflection. Thus the ratio of the target and source squared lengths tends uniformly to one there. On the rigid caps this already holds identically. These charts can be used across each seam by splitting the length integral into its portions on the two sides. Uniform local comparability follows either from these formulas or from the uniformly controlled local graphs and the bounded frame changes. Integrating the target length along the same material path again contradicts a fixed positive loss. This proves (1) including arbitrarily close pairs.

This transfer uses the actual short longitudinal walls and the chosen width margin. It asserts no such result for the full height, and it does not remove the metric defect of the roofs.
