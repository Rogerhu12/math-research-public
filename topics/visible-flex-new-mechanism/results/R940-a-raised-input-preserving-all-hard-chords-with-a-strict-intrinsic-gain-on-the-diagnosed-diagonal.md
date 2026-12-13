# A raised input with a strict global length gain and no loss in any of the hard chord tests

**Proved.** On the [inward arm](./R940-a-rotating-rigid-saddle-on-both-roofs-of-an-inward-turning-U.md) there are smooth closed movies with the same geometric bounds
$$
 D_0<9.97,\qquad {\rm reach}>1,\qquad
 \delta_{\rm mat}>3.014,\qquad\delta_{\rm E}>1.75,
$$
the same constant volume, area form and integrated mean curvature conditions, and a common metric on the two full caps, narrow terminal and central collars, the inner walls through height $1.239$, the outer walls through height $.10$, and the rotating saddle through $1.326$ at initial angles $[1.84,1.90]$. The new longitudinal walls can be flat. All initial closed distances between these prescribed labels pay all later chords up to an arbitrarily small relative loss, as in the [wide-wall test](./R940-a-2478-thousandths-wide-inner-wall-with-the-entire-closed-initial-chord-test.md). But in the second row of the [six-distance test](./R940-six-initial-distances-that-force-a-different-input-on-the-inward-arm.md) we now have, in original world lengths,
$$
             d_0(A,B_1)> D+.0013,\qquad D=\sqrt{3.3802^2+2.5344^2}.
$$
Consequently **every** proposed midpoint on the complete initial surface misses at least one of the two endpoint squared distances in that test by more than $600$ ppm relatively. The six-distance exclusion there no longer applies with those same numbers. This is a change of initial intrinsic geometry. It does not settle the turn price for the new geodesics, the other diagonals, or the common metric of the remaining disks.

## Thickening an altered sheet

Use $B=2.24$, $b=1.01$, $P=1.29$, $\beta=1.95$, $E=1.24$, $L=2.20$, $H=1.30$, $S=P+B\beta+E+L$. Start with the same planar axes $C_q(s)$ from the middle, $0\le s\le S$, with first straight $P+Lq$, radius $B$ turn and final straight $E+L(1-q)$. The two sides can again have independent clocks. Put $u=S-s$ and use the developed sheet $C_q(s)+zW$, $|z|\le h(s)$. Change the height by
$$
 h(s)=H+(\xi*f)(S-s),\quad
 f(u)=.092\,\min\{(u-1.52)_+^2,(3.39-u)_+^2,.25\}
$$
where $\xi$ is a nonnegative smooth even probability kernel supported in $[-.005,.005]$. This has a flat top of excess $k=.023$ on $[2.025,2.885]$. The bounds $|h'|\le.092$, $h''\le.184$ follow by convolution since all jumps of the first derivative of $f$ are downward. The sheet keeps one flat intrinsic metric.

Take $\rho=2.015$ and smooth the axes as in the inward-arm proof with curvature at most $.45$. We verify all the normal inequalities of the [variable-height sheet](./R940-a-longitudinal-valley-on-the-core-of-four-equal-sleeves-and-a-two-sided-rolling-rule-for-its-thickening.md). For two stations in one half differing by $a\ge5.25$, the planar chord is longer than $2\rho$. In fact project onto the tangent at the mean of the endpoint angles. With angle difference $\gamma$ the result is at least
$$
  \frac{2}{.45}\sin(\gamma/2)+(a-\gamma/.45)\cos(\gamma/2)
  \ \ge\ \frac{2}{.45}\sin(.975)+(5.25-1.95/.45)\cos(.975)>4.19.
$$
The first expression is decreasing in $\gamma$ on the indicated interval. When $a<5.25$ connect through the fixed height rectangle by clipping endpoint heights to $[-H,H]$. This costs at most $\sqrt{5.25^2+2.6^2}+2k<\pi\rho$. The constrained minimizer argument in that proof applies to these stations. With $w=h'/\sqrt{1+h'^2}$ the squared curvature along it is bounded almost everywhere by
$$
        .45^2+(.184)^2<1/\rho^2 .
$$
Only $w'_+$ occurs at contacts. The sine-kernel inequality thus gives the required empty balls, including normals at the far end.

Across the mirror there is no collision. Outside the raised region the proof for the inward arm applies unchanged. In the raised region the first coordinate of the axis exceeds $2.59$ in the limit. Indeed the earliest turn minimizes it pointwise since $\cos\theta$ decreases and later axes have smaller angles at every station. At clock zero the region is in the straight leg and its minimum is at $u=1.515$. Even arbitrary displacements of length $\rho$ there stay on the correct side. At the center the joined sheet has a common smooth germ. Uniqueness of all normal offsets shorter than $\rho$ on each half and the separation give global uniqueness, since every nearest point gives such an offset.

Take the boundary of the $b$-neighborhood and then the distance smoothing of the variable-height sheet proof. In particular the normal interval has lengths $b$ inward and $\rho-b$ outward, and the convolved distance has the two-sided Hessian margin there from the upper and lower tangent balls. Preserve the exact smooth faces near the indicated walls by cutoffs before the end germs, using the common convolution across the ends. This yields spatially smooth embedded spheres of reach strictly above one with room for small corrections.

For the initial diameter the old core away from the bump still satisfies the [convex hull estimate](./R940-all-hard-labels-of-the-long-bar-U-with-inward-turn-1-95-pass-the-initial-closed-distance-test.md). If one station is changed, the planar distance from it to **the entire axis** is below $7$ in the limit. In fact with
$$
 (X,Z)=(P+B\sin\beta+(3.44-u)\cos\beta,\ B(1-\cos\beta)+(3.44-u)\sin\beta)
$$
one need only test $u=1.50,3.40$ by convexity. The distance to either disk of the hull is bounded above for all its points by $B+\sqrt{(X+P)^2+(Z-B)^2}<6.99$, and to either terminal center by $\sqrt{(X+X(0))^2+(Z-Z(0))^2}<6.31$. Adding the full height difference $2(H+k)$ in quadrature and then $2b$ gives less than $9.51$. Thus the earlier diameter and displacement estimates persist. In particular the terminal center marks and the final outer equators at angle $\pi/2$ are unaffected. The original lower diameter witness also persists.

## Exact portions and the initial projection

Keep $s-b\theta$ fixed on the inner face and $s+b\theta$ on the outer one, with $\theta$ the angle of the smoothed axis. The metrics on both faces are Euclidean in those labels and height. On the selected saddle the first registration again gives the rigid rotation and translation of the inward-arm proof. The upper edge of the wider initial angular interval used there has station tending to $P+1.92B<5.591$ and moves to smaller stations. The changed heights start only at $S-3.395=5.703$. In particular the convolution neighborhoods of that saddle are identical up to the rigid motion, with unaltered round arcs beyond the shoulder smoothing. There is a collar of agreement where it joins the face.

The computation (2) in the variable-height sheet proof applies for every level radius in $(0,\rho)$, so the area at each level is independent of the clocks before smoothing, by cancellation on the faces and integration over the two semicircles. It follows that volume and integrated mean curvature are constant there too. For exact correction after smoothing use the three reflected controls of that proof on each arm in its common positive-curvature terminal germ, two on the rounded portion and one on the outer face above the prescribed height. The germ can be chosen as in the inward-arm proof on $.003<u<.009$, with the required rigid collar narrower. Keep this positive density fixed first. To see that the errors to be corrected can tend to zero at fixed density and fixed axis smoothing, use the actual smooth axes for the level-area calculation. The common integral values depend on the fixed developed sheet and end caps alone. Let the distance convolution radius tend to zero. The uniform curvature bound and smooth convergence off the joins give convergence of all three integrals, uniformly over the clocks. The three independent responses $(1,2H_{\rm mean},K)$ therefore give corrections as small as desired. The upper complement per arm is a disk with the saddle recess as before. Extend the labels across it by the short-clock projection and collar interpolation of the sheet proof followed by the compactly supported divergence correction, fixing the exact parts on slightly larger open sets. This gives the area-preserving registration, including the time-zero identity. All seams keep their prescribed neighborhoods.

In the limiting **initial** surface there is a length-nonincreasing map to the old entire initial surface, identical on the specified marks. In each altered portion of the terminal straight take orthogonal nearest projection onto the old solid infinite cylinder, the product of a line and a filled stadium. The old solid is contained locally in the enlarged one. More explicitly, at a changed station the outer normal of the edge semicircle has longitudinal component of magnitude at most $|w|\sin\psi$, with $\psi$ measured up from either face, and upward component $\sqrt{1-w^2}\sin\psi$ on the upper half. For each $\psi$ the longitudinal coordinate in the terminal frame is
$$
        u-b\,\frac{\partial_u h}{\sqrt{1+(\partial_u h)^2}}\sin\psi ,
$$
writing $h$ as a function of $u$. Its derivative is at least $1-b\cdot .184>0$. It fixes the two unaltered ends of the affected interval. In this straight slab the entire old filled cylinder lies in the new solid since its defining height segment is contained in the new sheet. Hence projection on each new boundary point lands on the old cylindrical boundary. It preserves longitudinal coordinate and is nonexpanding by convexity. It glues to the identity at both ends and fixes both old walls. The same applies in the reflected arm. This proves the assertion for curve lengths, by local projection and identity where the two maps agree.

In consequence **all** the earlier limiting hard-label chord tests transfer, since the later prescribed positions have the same limiting values. For the passage to smooth surfaces one may take the cutoffs and corrections above arbitrarily small after fixing each axis smoothing. Separated pairs follow by compactness of bounded-length paths and convergence of the hard marks. For pairs converging to the same mark, the fixed collars, flat walls and rigid saddle are locally isometric on open extensions with room beyond the tested widths. In the face coordinates a coalescing pair has intrinsic distance asymptotic to the norm of its label difference by uniform tangent continuity. In a rigid chart the comparison follows from rigidity itself. At the joins these charts overlap, using the larger saddle and collar intervals, and $1.239<H$ leaves a fixed vertical margin. Equivalently, for a pair converging to a chart overlap point use one extended chart containing both points. Uniform graph control there also follows from the two-sided normal radius. This gives arbitrarily small uniform relative loss.

## A strict gain for every route between the diagonal endpoints

Work on the initial limiting surface. Let $x$ be the inner longitudinal distance back from the terminal rim. It is the straight coordinate $u$ in this entire leg. On the old lateral surface the product metric $dx^2+dv^2$ is a lower bound, with $v$ periodic transverse arclength, because the inner circle gives the smallest longitudinal factor. Use the transverse coordinates of the projected path and write $d_C$ for the shorter stadium arclength. The two marks have coordinates
$$
 (x_A,v_A)=(3.3802,1.23),\qquad (0,v_B)=(0,1.30+1.01\cdot2.44).
$$
Put $y=v_B-v_A=2.5344$, $\lambda=x_A/D$, $\nu=y/D$. On that lateral surface use
$$
             F(x,v)=\lambda x+\nu\min\{d_C(v,v_B),y\}.
$$
Its Lipschitz bound in the product metric is one. In paying paths to $B_1$ only use $F$ up to the first encounter with the terminal rim. At such a point the remaining ambient chord already pays $F(0,v)$. To see this, any chord of the stadium with shorter arclength $z$ has length at least $2b\sin(\min\{z/b,\pi\}/2)$. Choose the path between the marks with total turn $\gamma\le\pi$ and length $l\ge z$. Its projection onto the middle tangent is at least
$$
       2b\sin(\gamma/2)+(l-b\gamma)\cos(\gamma/2)
$$
by the curvature bound. This is decreasing up to $\min(l/b,\pi)$ and proves the assertion. For $z\le y$ the ratio of this chord bound to $z$ exceeds $.75$ (by continuity at zero), and for $z>y$ use monotonicity of the bound. Here $\nu<.61$. A path through the center plane before this rim can be discarded: its longitudinal length to that plane and then to the rim is at least $2(P+(B-b)\beta+3.44)-x_A>10$ if it turns back directly. Any excursion into the opposite arm can be omitted for this lower bound by using the first and last center crossings. Thus no other end cap provides an exception.

Suppose a competing path costs at most $D+\delta$, $\delta=.00130$. Before the first encounter with the terminal rim consider any point with $2.07\le x\le2.65$ and set $a=x_A-x$, $z=d_C(v_A,v)$. The preceding portion costs at least $\sqrt{a^2+z^2}$ by projection. The following portion costs at least $F(x,v)$. Since $\min(d_C(v,v_B),y)\ge y-z$, we obtain
$$
 \sqrt{a^2+z^2}-\lambda a-\nu z\le\delta,
 \qquad
 |\lambda z-\nu a|\le\sqrt{2(D+\delta)\delta}.
$$
Moreover $\min(d_C(v,v_B),y)\le y-z+\delta/\nu$ by the same comparison. Hence $.416<z<1.12$, and $v=v_A+z$ on the short arc to $v_B$. Indeed the opposite choice has clipped distance $y$ since $y+1.12$ is below half the perimeter. Thus the projected point has round angle $\theta=(z-.07)/b$ with $\sin\theta>.335$.

On this whole slab the actual cross section is a raised stadium of excess $k$, by the longitudinal monotonicity above and the constant plateau. If its radius from the old upper center in the projected direction is $r_1$, we have
$$
 r_1=k\sin\theta+\sqrt{b^2-k^2\cos^2\theta}.
$$
In particular $r_1>b+.00742$. The differential of transverse projection along the actual circle has norm at most $b/r_1$ by radial projection. There is no longitudinal mixing on the plateau. The norm of the pulled-back differential of $F$ is at most
$$
              \sqrt{\lambda^2+\nu^2(b/(b+.00742))^2}<1-.00260 .
$$
The crossing has length at least $.58$, counting only time in this slab before the first rim. Integrating the improvement over the unit Lipschitz bound gives a total cost at least $D+.58\cdot .00260>D+\delta$, a contradiction. All numerical bounds above follow, for example, by sine and cosine Taylor bounds through degree 24 on $[-3,3]$ with remainder $3^{25}/25!$ and squaring positive root bounds.

The strict distance gain persists for sufficiently small smoothing and corrections by compactness of bounded-speed paths. For any $M$ at least one of $d_0(A,M)$ and $d_0(B_1,M)$ now exceeds $(D+.0013)/2$. Squaring and using $(1+.0013/D)^2>1.0006$ proves the stated failure of the simultaneous match.
