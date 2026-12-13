# A full flat annulus folds through a change of sign of curvature on a closed thick torus

**Proved.** There is a smooth movie of a closed embedded torus with
$$
 D_0<2.506,\qquad \operatorname{reach}\ge .251,\qquad
 \delta_{\rm mat}>.791,\qquad \delta_{\rm E}>.075 .
$$
Both displacements are witnessed at the last time. Throughout this movie an entire annulus $.974\le r\le1$, $s\bmod 2\pi$, has the **exact common metric**
$$
                        dr^2+r^2 ds^2 .
$$
It starts as an ordinary plane annulus. The motion of this flat annulus alone forces the required material displacement in **any** exact closed continuation of the stated thickness and initial diameter, regardless of the other shape or its registration. That test is in the last section.

This uses a different closure from the [perpendicular net](./R940-an-exact-two-way-crossing-for-perpendicular-goursat-and-translation-bends.md). Angular position closure is enforced first on the unit sphere. In the present torus construction the outer return has varying metric. A calculation below shows the change there is large. To obtain a solution the return must be redesigned, retaining the moving rim or replacing it by comparable data.

## A closed spherical direction curve of length exactly $2\pi$

Write $P=\pi/2$, $l=.27P$, $L=P-l$, $B=\sqrt{1/.27^2-1}$, and use $0\le b\le B$ as time. First use a two-arc model. On $0\le s\le P$ integrate orthonormal triples
$$
          G'=T,\qquad T'=-G+\kappa N,\qquad N'=-\kappa T,\qquad
          N=G\times T.
$$
Take $\kappa=x b$ on the first length $L$ and $\kappa=-b$ on the last length $l$. We choose $x$ so that $T(0)\cdot T(P)=0$. For $R_1=\sqrt{1+x^2b^2}$, $R_2=\sqrt{1+b^2}$ this equation reads
$$
 \cos(LR_1)\cos(lR_2)
       -\frac{1-xb^2}{R_1R_2}\sin(LR_1)\sin(lR_2)=0 .              \tag{1}
$$
Indeed on a constant segment $T''=-(1+\kappa^2)T$, and the two one-sided vectors $T'$ at the join have scalar product $1-xb^2$.

There is a smooth branch $0<x<.12$, including a regular limiting choice at $b=0$. Set $f_c(z)=\sqrt{1+z}\cot(c\sqrt{1+z})$. For $0\le c\sqrt{1+z}\le P$ and $c>0,z\ge0$ its derivative is between $-c/2$ and zero. In the derivative formula this uses
$$
        0\le w-\sin w\cos w\le w\sin^2 w
$$
for $0\le w\le P$, since $w\cos w\le\sin w$. Both angles in (1) are in this range for $0\le x\le.12$. With $z=b^2$ divide the equation by the two positive sine factors normalized by the $R_i$ and by $z$. This gives
$$
   D(x,z)=x+\frac{f_L(x^2z) f_l(z)-1}{z}=0
$$
with removable value at zero. One has $D(0,z)<0$ and
$$
 D(.12,z)\ge .12-.12^2(L/2)\cot l-(l/2)\tan l>0,\qquad
 D_x\ge1-.12 L\cot l>.68 .
$$
Here $\cot l<2.24$ and $\tan l<.453$, for example by the alternating sine and cosine series. At $b=B$, (1) gives $xB^2=1$.

For the step profile **any two tangents** on the quadrant have nonnegative scalar product. On the same arc this follows from its angle length. Across the join the scalar product is (1)'s left side with both angle lengths shortened as appropriate. It is nonnegative by the full-length equality and $1-x b^2\ge0$, and positive for points sufficiently close. Set the axes by
$$
                  T(0)=e_x,\qquad T(P)=-e_y ,
$$
using a proper rotation. Thus $G_x$ increases from zero, $G_y$ decreases to zero, and both are positive in the interior. At zero $b$ the curve is the planar unit quarter circle. At $b=B$ the second arc turns its tangent through $P$, with $xB=1/B$. Hence
$$
     -T(P)=(G(0)+B N(0))/\sqrt{1+B^2},\qquad
     G(0)=(0,.27,\sqrt{1-.27^2}).
$$
The first equality follows because $G+B N$ is constant on the first arc. Consequently $0\le G_y\le.27$ on the terminal quadrant.

## Smooth the turn and keep the angular coordinate unique

Use a nonnegative even smooth probability kernel supported on $[-\epsilon,\epsilon]$ (for instance the normalized rescaling of $\exp(-1/(1-z^2))$ on $|z|<1$), convolving the step extended constantly past both ends. Keep $x$ free during this operation. For all sufficiently small fixed $\epsilon$ one can enforce the same orthogonality exactly for every $b$. In fact $T(0)\cdot T(P)$ is even in $b$, since changing the sign of the geodesic curvature reflects the curve across its initial tangent plane through the origin. The value at zero vanishes for all $x$. The transfer matrix and its derivatives through any fixed order in $(x,b)$ converge uniformly to the step transfers, by iterated integration of the bounded coefficient matrices converging in $L^1$, also after parameter differentiation. Thus after division by $b^2$ the function converges in $C^1$, by Taylor's formula. In the step model the divided function is $D$ times a uniformly positive factor. The regular root on the compact interval persists, with $0<x<.12$. Use it and perform the same final rotation. Reflect the quadrant in the two coordinate planes to make a closed spherical unit-speed curve $G$ with period $2\pi$. This is smooth through the joins: position lies in the mirror plane and tangent is perpendicular to it, and the geodesic curvature is constant near each end. Reflection accompanied by parameter reversal preserves that signed curvature, so uniqueness for the frame equations gives matching smooth continuations.

The following inequalities hold for **one** such smoothing throughout the movie. First, uniformly in time, for $s\ne q$ in the same closed quadrant,
$$
             \operatorname{sign}(q-s)\, T(s)\cdot G(q)>0.         \tag{2}
$$
For the step profiles the left side is the integral from the smaller argument to the larger of $T(s)\cdot T(w)$. It is strictly positive by the tangent test. Away from the diagonal use compactness and uniform convergence. Near it the same integrand is at least $1/2$ by $|T'|\le\sqrt{1+B^2}$. The first-quadrant coordinates $G_x,G_y$ are positive except for the respective vanishing ends, by (2). We also choose the smoothing small enough that at the final time
$$
     .2699<G_y(0)<.2701,\quad 0<G_z(0)<.964,\qquad
                 |G_y(s)|<.271\quad\text{on the entire circle}.    \tag{3}
$$
These requirements persist by the strict bounds for the step profile.

Use points
$$
                         D(s,r,y)=rG(s)+yN(s) .
$$
We claim that $s$ is unique from the point $D$ throughout the following extended range:
$$
 \begin{split}
    (r,y)&=(r_c,y_c)+w,\qquad |w|\le .503,\\
 .973\le r_c&\le1.0004,\qquad .252\le y_c\le.2524 .
 \end{split}                                                     \tag{4}
$$
There $\partial_s D=(r-y\kappa)T$ with $r-y\kappa>0$. Indeed $-B\le\kappa<.43$ and the affine bound is checked at its two extremes:
$$
 .973+.252B-.503/.27>.008,\qquad
 .973-.2524\cdot .43-.503\sqrt{1+.43^2}>.31.
$$
On a quadrant the function $s\mapsto D(s,r,y)\cdot G(q)$ has a unique maximum at $q$ for fixed $q$ in that quadrant, by (2). Its value is $r$. Thus also for fixed $s$ the maximum over $q$ in the same quadrant is uniquely at $s$. To include the other quadrants, $D$ has the same signs of its two horizontal coordinates as $G$. For the step profile this follows by integrating $(r-y\kappa)T$ from the respective mirror, since $T_x\ge0$, $T_y\le0$ and each has strict sign near its own transverse endpoint. The statement persists under the smoothing uniformly on (4), by these endpoint derivative tests and compactness away from the zeros. Consequently a reflected point cannot give a larger scalar product with $D$, and equality at the maximum gives only the same point on the parameter circle. This proves the claim. Once $s$ is known, $G,N$ recover $r,y$. The entire map $D$ is regular there.

At the last time $G_z\ge0$ everywhere. In the step model on the first arc $G_y=.27$ and $G_z=\sqrt{1-.27^2}\cos(s/\sqrt{1-.27^2})$. On the second arc $T_z$ is a harmonic function at angular frequency $1/.27$ with negative starting value and zero end value, so $G_z$ decreases to its end value
$$
      \cos\!\left(\frac{L}{\sqrt{1-.27^2}}+\arcsin(.27)\right)>0 .
$$
Here the second arc has angular length $\pi/2$. The value follows from rotation in the plane perpendicular to its circle axis at the join. The angle is below $1.47$. Strict positivity on the compact quadrant passes to the smoothing.

## Thick closure and measured motion

Write $R=.252$ and take any smooth compact convex plane body $K$ in the center rectangle of (4), with bottom edge containing $[.974,1]\times\{R\}$. For instance take
$$
       \left(\frac{y_c-R-.0002}{.0002}\right)^2
       +H\!\left(\frac{|r_c-.987|-.013}{.0003}\right)\le1,\qquad
 H(z)=\begin{cases}z^2\exp(1-1/z)&z>0,\\0&z\le0.\end{cases}
$$
The cutoff is increasing and convex on the active side and the gradient of the defining sum does not vanish on its unit level. Use the profile $\mathcal C=\partial(K+\overline B_R)$ in the $(r,y)$ plane. Define the material torus and its maps by
$$
            M=(\mathbb R/2\pi\mathbb Z)\times\mathcal C,\qquad
                 X_b(s,(r,y))=rG_b(s)+yN_b(s).
$$
Use $b/B$ as normalized time. The planar parallel profile is smooth by its positive outward offset from a smooth convex body. At a profile point $c+R n$ with $c\in\partial K$ and $n$ its outward unit normal, the corresponding space unit normal is $n_1G+n_2N$, since the remaining derivative is along $T$. Its full normal interval of radii below $.251$ has profile coordinates $c+(R+\rho)n$, $|\rho|<.251$. These are in (4) and their unique nearest points on the convex body recover $c,n,\rho$. Thus the complete space normal map is injective on this interval. This proves reach at least $.251$, since every nearest foot is normal. It also proves embedding at every time.

At time zero $G$ is the horizontal unit circle and $N=-e_z$. With center $-R e_z$ every point has radius bounded by
$$
             \sqrt{1.0004^2+.0004^2}+.252<1.253 .
$$
This gives the claimed initial diameter. Use the profile point with outward normal $(.6,-.8)$. At its support point on $K$ the first coordinate is at least 1 by comparison with $(1,R)$. Thus $r\ge 1.1512$, $0\le y\le .0508$. On this fixed material circle compare the two opposite $y$-axis marks, at $s=0$ and its reflection across $y=0$ in space. Their initial half separation is $r$. The terminal half separation is $rG_y(0)+yG_z(0)$ since $N_y(0)=G_z(0)$. The difference exceeds
$$
                      .7299\cdot1.1512-.964\cdot.0508>.791.
$$
Half the change of a chord lower bounds the maximal material displacement even after allowing every rigid motion including reflections.

For the image test, the initial surface contains a horizontal circle of radius at least $1.252$ by the support point in direction $(1,0)$ of the profile. At the terminal time the whole image is contained in
$$
               |y_{\rm space}|<.776,\qquad
                     -.505\le z_{\rm space}\le1.253.
$$
Indeed use (3) and $0\le G_z\le1$ on the center portion $r_c G+y_cN$, then the additional radius $.252$. Here choose the smoothing also so that $N_z<.0001$ everywhere. This is possible because $N_z=G_xT_y-G_yT_x\le0$ in the first step quadrant and the mirrored normals retain the same vertical component. Thus the upper height is at most $1.0004+.2524\cdot .0001+.252$. Every width in the $y,z$ plane is below $\sqrt{1.552^2+1.758^2}<2.346$. For any rigid placement of the initial surface, this plane and the direction plane of the placed circle share a unit direction. Width changes in any direction are at most twice Hausdorff distance. Thus $\delta_{\rm E}\ge (2.504-2.346)/2>.075$ for the two images.

In arclength $w$ along $\mathcal C$ the metric is
$$
                    dw^2+(r-y\kappa_b(s))^2 ds^2 .               \tag{5}
$$
It is the fixed plane annulus metric throughout $y=0$, including the stated interval. It is very far from fixed on the other side. At the top edge with $r=1$, $y\ge .504$ and $s=P$ one has $\kappa_B=-B$, so the final-to-initial angular squared length ratio exceeds $7.8$. On this labeling any comparison metric has relative error above $.77$. The exact motion on the annulus and the geometric bounds on the full torus are simultaneous, with the common metric on the return still missing.

## The band forces the large material displacement after changing the return

Suppose instead that the same marked annulus maps occur in a closed $C^2$ isometric movie with the same initial diameter bound and reach at least $.251$. Continue the outgoing unit radial geodesic at each of the two $y$-axis marks of the outer edge $r=1$ to length $.09$. Use these same two geodesics at both times. Existence suffices: the metric is at least $C^1$, its geodesic equation has a local solution, compactness and constant speed extend it, and every isometric embedding takes it to a unit-speed curve of purely normal acceleration. By reach the acceleration norm is at most $1/.251$. At each of the two times, each new point is within $.09^2/(2\cdot.251)$ of its tangent extrapolation. The initial half chord of the extrapolations is $1.09$ and the final one is at most $.2701\cdot1.09$. Therefore the two new labels force
$$
           \delta_{\rm mat}\ge .7299\cdot1.09-.09^2/.251
                          >.763>.3\cdot2.506 .
$$
This conclusion uses neither a prescribed closing profile nor any chosen displacement on it. The separate image test above uses the actual torus closure.

There is a second way to retain the image change for an exact completion whose initial image is a surface of revolution. A nonplanar open sector of the terminal cone cannot lie in a smooth surface of revolution unless all its nonflat generating lines make the same angle with the axis locally. Indeed the kernel of the shape operator there is the radial direction, whose lines pass through the cone vertex. Small ambient rotations preserving the surface must carry each nearby such line onto another radial line. The intersection of two nonparallel extended lines fixes the vertex, so the axis passes through it and the curve of directions is locally circular. In particular the signed geodesic curvature is locally constant wherever nonzero. The smoothed change from $xB>0$ to $-B$ has an open subinterval of varying nonzero curvature, a contradiction. Thus congruence to such an initial image is impossible. This alternative does not require that the final return still have a small projected width.
