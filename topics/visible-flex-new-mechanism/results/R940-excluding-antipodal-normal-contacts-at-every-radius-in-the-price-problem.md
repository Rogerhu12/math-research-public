# Excluding antipodal normal contacts at every radius in the price problem

**Proved.** Use $X,B,H,g$ and $b,t_*$ of the [all-scale lower chord construction](./R940-a-fixed-short-seed-can-retain-a-lower-chord-test-at-every-spatial-scale.md). Write $R_0=.298772$ and use the same polynomial class without the spatial mirrors but with the time exchange and exact new middle. The desired infimum here uses no extra chord restriction. Require reach at least $R_0$, the original constraints
$$
       D_0\le2.98768,\quad d_{\rm mat}\ge .300060D_0,\quad d_{\rm E}\ge b
$$
and the error cap $.000220$ relative to the single new $g$. This class is nonempty: the movie $c_t X_t$ of that construction has all strict inequalities and exact middle and can be approximated by polynomials preserving the middle and exchange.

In the [augmented problem with a fixed observation buffer](./R940-a-positive-floor-requires-double-feet-or-colliding-opposite-balls-in-the-limit-images.md) use the new data, error cap and the additional condition at every matched pair and time
$$
       d_Y\ge \max(.994\,d_X,d_X-2\cdot10^{-8})
                        -\mu(R_0-s)d_X ,                             \tag{1}
$$
where $0<\mu R_0<10^{-7}$. This restriction still permits the arbitrary-accuracy small-tube competitors. In **every** limiting image from these constrained problems, at any limiting radius $r>0$, every ball of radius $r$ with empty open interior relative to the surface has all its feet at mutual central angles **less than 3.136 radians**. In particular no pair is antipodal.

Thus if the desired infimum is positive, then for every sufficiently small choice of the price parameters, the earlier two alternatives hold with the following sharpening. Either opposite-side critical chords collide at arbitrarily small scales on the limiting images, or there is a nonconstant **shorter great-circle arc of contact** in a single limit image. In this latter case each contact set on the supporting sphere is geodesically convex and lies in an open hemisphere. These statements do not yet exclude contact arcs.

## A uniform comparison including the largest radii

Along a subsequence let $s_j\to r$ and let chosen pose images converge to $S$. At the same times use the original $X$ to compare intrinsic lengths. For all actual pairs their intrinsic distances obey
$$
               L_X\ \ge\ \beta L_Y,\qquad \beta=.99976 ,
$$
since $(1-.000107)/(1.000055^2(1+.000220))>\beta^2$. Suppose two limit feet make central angle $2x\in(0,\pi]$. Choose paired sites tending to them on the approximants. Then
$$
                 d_Y\to2r\sin x,\qquad \liminf L_Y\ge2rx .
$$
For the latter project paths radially to the sphere of radius $r$ centered at the supporting center. All radii are at least $r-o(1)$ so the Lipschitz loss on path lengths tends to zero. On the seed of reach at least $B$, [short chord comparison](./R940-exact-thick-components-from-finite-chord-and-ball-tests-with-no-distances-to-integrate.md) gives
$$
                    \liminf d_X\ge 2B\sin(\beta r x/B).
$$
Indeed $\beta rx/B\le\pi/2$, and chords at least $2B$ already suffice.

For $x\ge1.568$, the ratio
$$
                     \frac{B\sin(\beta r x/B)}{r\sin x}
$$
is decreasing in $r$ and increasing in $x$. This follows from decreasing $\sin z/z$ and decreasing $z\cot z$ on $(0,\pi/2]$. At $r=.1,x=1.568$ it exceeds $1.4$; at $r=R_0,x=1.568$ it exceeds $1.0000014$. Both bounds follow, for example, by enclosing the numerator sine between its alternating Taylor sums through degrees 15 and 17 and doing the same for the denominator. For $r\le .1$ this contradicts $d_Y\ge .993\,d_X$. For $r\ge.1$ the limiting lower bound on $d_X$ exceeds $.19$, so the additive allowance in (1) costs at most $2\cdot10^{-8}/.19$ relatively in addition to $10^{-7}$. This again gives a contradiction. All angular claims follow including the case $x=\pi/2$.

Any distinct feet are now joined on $S$ by the shorter great arc on the same ball, by the radial path argument of the [contact proof](./R940-zero-length-contact-sets-including-distant-double-normals-do-not-hold-the-floor.md). Thus the closed set of unit center directions contains the normalized positive combinations of any two of its points. It cannot contain zero in its Euclidean convex hull, since a minimal finite positive combination summing to zero would, after grouping all but its last term, give opposite directions. Separating from zero gives the open hemisphere.

## Compatibility with the tube increase

For a positive infimum the arbitrary-accuracy competitor can be taken below its quarter, so (1) does not change the objective-gap argument. Suppose neither alternative occurs. Use the two openings, smoothing, projection and middle restoration in the proof with the observation buffer. This provides an increase from $s_j$ to $s_j+h_j$ with position and error changes $o(h_j)$. The proof used no particular reference beyond the fixed middle, a uniform speed bound and the initial objective gap. The middle here has reach strictly above $R_0$ by its choice. If the increased radius exceeds $R_0$, the comparison problem at $R_0$ has no condition (1), and the same contradiction holds.

For $s_j+h_j\le R_0$ we must check (1). On all pairs with $d_X$ above a fixed positive threshold it follows from the $\mu h_j d_X$ relaxation and uniform $o(h_j)$ position changes. For all sufficiently short seed chords, before and after the change, intrinsic comparison in the other direction gives
$$
        L_Y\ge \sqrt{(1-.000220)\,1.000055^2/(1+.000107)}\,d_X
                   >.9998\,d_X .
$$
For a current chord shorter than $d_X$, the reach lower bound $a$ then gives $d_Y>.999\,d_X$ for small $d_X$ **but this alone does not give the additive branch**. Take the fixed threshold less than $2\cdot10^{-8}/.006$ as well, so only the $.994$ branch can matter there. These choices are independent of $j$. The arbitrarily fine polynomial approximation also has the error cap and tube and obeys the same two checks. This completes the price contradiction. In particular no slope estimate for optimal error as a function of radius is assumed.
