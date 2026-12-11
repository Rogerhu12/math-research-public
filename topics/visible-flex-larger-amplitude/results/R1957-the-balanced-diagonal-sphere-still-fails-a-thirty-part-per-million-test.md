# R1957 The balanced diagonal sphere still fails a thirty-part-per-million test

The simultaneous matching in R1953 survives on genuine smooth thick spheres, but the full intrinsic metrics of its **specific symmetric upright cut and original end** cannot even be $1.00003$-bilipschitz. The conclusion is independent of registration and holds for all sufficiently close smoothings in that construction. It uses the initial end $k=-.67$ and $k=0$, before the auxiliary normal bumps turn on. It does not apply to arbitrary fillings of the same meridian network.

## A uniform lower bound on upright Gaussian curvature

Use the entire parameter box of R1953. On the diagonal face the core has one zero and one nonpositive outward principal curvature, the latter of magnitude below $1/2$. On the **unit parallel boundary** its two eigenvalues are therefore zero and a number in $[-1,0]$. On either new circular-edge fan they are
$$
 1,\qquad -\frac{\sin\theta}{2.01-\sin\theta},\qquad 0\le\theta\le\psi .
$$
The R1945 aperture is $\tan\psi=P/(\cos\alpha+t\sin\alpha)$ with $P=\sqrt{1-t^2}$, $.340<t<.342$ and $-.132<\alpha\le 1.009$. The denominator is greater than .819 at both endpoints and has no interior minimum. Since $P<.941$, this gives $\sin\psi<.756$ and the negative magnitude is below .604. The other edges are straight or planar polygon edges and the vertices give unit spherical patches. Outside the diagonal faces and curved-edge fans all the remaining regular pieces are weakly convex. These lists cover the upright surface up to piecewise smooth seams of zero area.

The local smoothing estimates must allow the diagonal face alone to have a principal curvature close to $-1$. To see what happens at a join, work with the ambient signed-distance Hessians of R1929. At distance $o(1)$ from the zero level these have the same eigenvalues up to $o(1)$ and a zero normal eigenvalue. Indeed the parallel curvatures change by $\kappa\mapsto\kappa/(1+s\kappa)$, uniformly here, and the seam normals sweep zero volume in this tube. Thus almost everywhere these matrices are of one of two types, to vanishing error.

* The diagonal face type lies between $-I$ and 0.
* The other type lies between $-.604I$ and $I$.

Here and below use quadratic-form order. Mollification averages the Hessians. The exact signed distances in the reserved saddle charts have the second bounds. On the hard network the exact local pieces at the upright phase are planar or straight extrusions and have one zero surface curvature and the other of magnitude at most one. Either type suffices according to its sign. Blending adds only $o(1)$ from cutoff derivatives by the uniform first-order convergence. If w is the total first-type weight at a point, the final matrix therefore lies between
$$
 -[w+.604(1-w)]I-o(1)I,\qquad (1-w)I+o(1)I.
$$
Restrict to the tangent plane and divide by the gradient length $1+o(1)$. If the two resulting eigenvalues have opposite signs, the magnitude of their product is at most
$$
 [w+.604(1-w)](1-w)+o(1)\le .604+o(1).
$$
In particular $K_G\ge-.607$ everywhere on the smooth upright sphere. All the estimates are uniform as the matched point in the parameter box varies. In choosing the cutoffs one can take fixed neighborhoods of the reserved charts with uniform interior margins, as in R1945.

## A larger terminal rectangle and an angular average

On the actual terminal angular sheet of R1949, take
$$
 .77<\theta<1.12,\qquad .04<\beta<.46.
$$
Here $\theta$ is the angle denoted by $\lambda$ in the clipping calculation. To check the increased upper endpoint, the upper x test is
$$
 x_*+\ell(C_s-C+hR+qr)
 +(R-2\sin\theta)(\sin\beta-\ell h\cos\beta)\le A .
$$
Use $R=2.01$, $r=2-2\cos\theta<1.13$, $x_*<1.252$, $1.350<\ell<1.351$, $\ell h>1$, $h<.743$, $C_s<.692$, $C>1.533$, $A>3.082$. The left side is less than
$$
 1.252+1.351(.692-1.533+.743R+.67(1.13))-.208(.896-.445)<3.082 .
$$
The other clipping tests are strict by the angular description in R1949. The metric of the exposed unit parallel surface is
$$
 g=d\theta^2+(R-\sin\theta)^2 d\beta^2,\qquad
 -K_G=F(\theta)=\frac{\sin\theta}{R-\sin\theta}.
$$

Use the centre $(.95,.25)$ and radius $b=.16$. Every path of this length stays inside the rectangle by the two coordinate costs. There is room to smooth, and on compact subsets the initial surface converges smoothly to this patch, by the regular distance projection and the R1945 chart rule. The following limiting area estimate therefore persists with arbitrarily small loss. In the smooth approximations short geodesics are uniquely minimizing by the tangent-ball and interval Poincaré argument in R1933. The negative curvature in this chart excludes conjugacy.

For an initial direction with $\theta'(0)=\cos\omega$, the geodesic equation gives
$$
 \theta''=-\frac{\cos\theta}{R-\sin\theta}(1-\theta'^2).
$$
Up to length b we have $.79\le\theta\le1.11$, so $\theta''>-.64$. On the same interval $0<F'<1.15$ and $F''>-1$, using
$$
 F'=\frac{R\cos\theta}{(R-\sin\theta)^2},\qquad
 F''=\frac{R(2-\sin^2\theta-R\sin\theta)}{(R-\sin\theta)^3}.
$$
Taylor's inequality with $|\theta'|\le1$ gives
$$
 -K_G(s)\ge .679+F'(.95)\cos\omega\,s-.88s^2 .
$$
The Jacobi density J satisfies $J\ge s$ and $J''=(-K_G)J$. In the lower bound obtained by integrating $J''\ge(-K_G)s$, the linear term of this curvature estimate cancels upon averaging in $\omega$. Thus
$$
 \frac{|B(b)|}{\pi b^2}
 \ge 1+\frac{.679 b^2}{12}-\frac{.88 b^4}{60}>1.001438 .
$$
In particular the actual smoothed initial ball has ratio above $1.001435$.

By the uniform upright estimate every ball there of radius $0<l\le.16001$ has area at most
$$
 \frac{2\pi}{.607}\big(\cosh(\sqrt{.607}\,l)-1\big)<1.001297\,\pi l^2 .
$$
This follows by the upper Jacobi comparison until each cut point. Under an intrinsic $1.00003$-bilipschitz map the initial ball lies in a ball of radius $1.00003 b$ and area can shrink by at most $1.00003^2$. The initial ratio would then be at most $1.001297(1.00003)^4<1.001418$, a contradiction.

Consequently a replacement of this balanced filling must address the size or strength of the most negative regions. Merely preserving many smaller congruent saddle charts, even with both scalar balances and arbitrary changes of material coordinates on the remaining surface, still leaves this obstruction.
