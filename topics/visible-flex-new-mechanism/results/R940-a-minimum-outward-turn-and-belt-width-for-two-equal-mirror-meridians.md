# A minimum outward turn and belt width for two equal mirror meridians

**Proved for the indicated three-mirror geometry.** Suppose the two vertical quarter meridians of an initial embedded sphere are to have equal lengths in the comparison metric. This includes a rotational comparison with the given material meridians, and a comparison invariant under their exchange. The relative Gram tolerance in this result can be as large as $.001$.

Assume the following conditions.

* The $C^2$ sphere has the three coordinate reflection symmetries, diameter $D$, and reach at least $.1D$. Its positive axis intercepts are $(X,0,0),(0,Y,0),(0,0,Z)$. Use the usual single simple mirror sections, each cut by its two axes into four congruent arcs lying in their respective quadrants. Assume $X-Y\ge .30D$.
* On the short-axis meridian from $(Y,0)$ to $(0,Z)$ in the $yz$ plane the tangent turns first outward and then inward. More precisely, in the notation below its angle $\alpha$ first decreases from $0$ to $-A$ and then increases to $\pi/2$, with weak monotonicities permitted. No monotonicity is needed on the long-axis meridian.

Then the short-axis meridian must satisfy
$$
           A>.20,\qquad
   \operatorname{length}\{\alpha'<0\}>.020D.
$$
Angles are in radians and the derivative is in arclength. Below we also give bounds depending on $X,Y,Z$ and the actual reach. The explicit [two positive caps with a single negative belt](./R940-positive-curvature-on-two-whole-caps-with-a-single-negative-belt-and-unequal-polar-curvatures.md) have an initial relative error **greater than .715** for every comparison giving the two meridians equal lengths.

The half-chord difference is a particular method of obtaining a large displacement in an axis-exchanging motion. We do not infer the half-chord condition from a displacement threshold. General material changes need not preserve the named arcs. The result allows a wider negative belt or other turning patterns and gives no obstruction to a comparison assigning unequal lengths to these arcs.

## Angle convention and curvature signs

Write $L_X,L_Y$ for the two physical arclengths. In either vertical plane, from waist to pole take
$$
 T(\alpha)=(-\sin\alpha,\cos\alpha),\qquad n(\alpha)=(\cos\alpha,\sin\alpha).
$$
The outward surface normal on the arc is $n$. Indeed the reflection fixes this normal, so it lies in the plane, and the section has its outward normal on the positive coordinate axis at the first endpoint. The lifted turning angle starts at $0$ and ends at $\pi/2$ by the turning theorem on the simple closed planar section and its two symmetries. Each quarter contributes the same signed turn when the boundary orientation is used on all four quarters.

The signed rate $\alpha'$ is a principal curvature in the convention $dn=S\,dX$. The mirror diagonalizes $S$ along the section. In particular the turning assumption holds if on the short-axis meridian there is a connected initial region of negative Gaussian curvature, a single change to positive curvature followed by a positive cap, and the other principal curvature at the waist is positive. The meridional rate starts negative, remains negative until the sign change and must be positive on the cap by the total turn. In this case the lower bound on length applies to the meridian crossing of the negative belt in **one** hemisphere. The proof below uses just the turning assumption.

## Inner centers and a first necessary inequality

Take $0<R\le {\rm reach}$ and put $P=D/2-R$, $x=X-R$, $y=Y-R$, $z=Z-R$, $H=\pi/2$. The three lower-case intercepts are nonnegative since opposite axis points have opposite normals and their open normal segments of length $R$ cannot meet. Central symmetry puts the body in the ball of radius $D/2$ about zero. Every inward tangent ball of radius $R$ is contained in the body, by first using smaller radii and passing to the limit. Thus the plane curve of centers
$$
        c=\gamma-Rn,\qquad c'=(1-R\alpha')T
$$
stays within the disk of radius $P$. Here $\gamma$ is the physical meridian. Since $|\alpha'|\le1/R$, the center curve has length $L-RH$ even if stationary on subintervals. The chord on the long-axis side gives
$$
             L_X\ge RH+\sqrt{x^2+z^2}.                         \tag{1}
$$
If $A<\pi/2$, let $q=(1+\sin A)/\cos A$. For $-A\le\alpha\le H$ one has $(-1,q)\cdot T(\alpha)\ge1$, with equality at both ends. On the descending part $1-R\alpha'\ge 2R(-\alpha')$. Integrating the excess of the projection over length gives
$$
 L_Y-RH\le U_0(A)=y+qz-2R(q-1-A).                              \tag{2}
$$
In fact the excess on that part alone is at least
$$
  2R\int_{-A}^0 (\sin\alpha+q\cos\alpha-1)\,d\alpha
       =2R(q-1-A).
$$
With exact equality of meridian lengths and $A=0$ we get $\sqrt{x^2+z^2}\le y+z$. For $X>Y$ this requires $y>0$ and
$$
            Z\ge X+\frac{(X-Y)^2}{2(Y-R)} .
$$
At $R=.1D$ and $X-Y\ge .30D$ the right hand side is at least $.95D$ by minimizing $Y+.30D+.045D^2/(Y-.1D)$ over $.1D<Y\le .20D$.

## Using the intermediate centers inside the diameter ball

Fix $0<B<H$ and put
$$
 t=\tan((B+A)/2),\quad u=\tan((H-B)/2),\quad
 h=T(B)+t n(B)=(-a,b),\quad j=T(B)-u n(B)=(-1,u).
$$
Then $h\cdot T\ge1$ on $[-A,B]$ and $j\cdot T\ge1$ on $[B,H]$. In each case the vector is the unit tangent at the midpoint of the angle interval divided by the cosine of the half-width. Split the short-axis center curve at a point $c_B$ where the increasing angle reaches $B$. The intermediate contribution in the projection sum is $(h-j)\cdot c_B\le (t+u)P$. Subtracting the descending excess again gives
$$
 \begin{aligned}
 L_Y-RH&\le U_B(A)=a y+u z+(t+u)P-2R I_B(A),\\
 I_B(A)&=\int_{-A}^{0}(h\cdot T(\alpha)-1)\,d\alpha
       =b\sin A-a(1-\cos A)-A .                                 \tag{3}
 \end{aligned}
$$
There is one sign convention to note here. The first component of $h$ is $-a$, so $h\cdot T=a\sin\alpha+b\cos\alpha$.

For the numerical conclusion divide all lengths by $D$ and take $R=.1$, $P=.4$, so $0\le y\le .1$. Suppose $0\le A\le .20$, and take $B=1.13$. The split bound is increasing since
$$
   U'_B=t'\big[P-y\cos B-2R(\cos B-\cos(B+A))\big]>0.
$$
For (2) we have $U_0'=q'(z-2R)+2R$. If $z<.2$ this need not be positive. In that case we could discard the excess entirely and use
$$
 L_Y-RH\le y+q(.20)z,\qquad
 \sqrt{x^2+z^2}\ge\sqrt{(y+.30)^2+z^2}.
$$
The difference between the latter square root and $y+q(.20)z$ decreases in $y,z$ and remains above $.10$ at $(.1,.2)$. This already contradicts $L_X\le 1.001002 L_Y$.

For $z\ge .2$, both bounds may be evaluated at $.20$. Their convex combination gives
$$
 \begin{aligned}
 L_Y-RH&\le .448 U_0(.20)+.552 U_{1.13}(.20)\\
       &< .76256 y+.67160 z+.21897 .
 \end{aligned}
$$
For example, the values of $(q,t,u,a,b)$ are within $.00000001$ of $(1.22304888,.78414788,.22403753,.56984780,1.13585271)$. These bounds follow by writing tangents as ratios of sine and cosine and using their Taylor polynomials through degree 16 with error bounded by the first omitted term, with $3.14159265358<\pi<3.14159265360$.

Since $.7402^2+.6723^2<1$, (1) gives
$$
 L_X\ge RH+.7402(y+.30)+.6723z.
$$
Subtracting $1.001002$ times the upper bound on $L_Y$ leaves more than $.0004$ over the rectangle $0\le y\le .1,\ 0\le z\le .4$, by direct substitution of its endpoints. A common comparison length and relative Gram tolerance $\epsilon\le .001$ require
$$
        L_X\le\sqrt{(1+\epsilon)/(1-\epsilon)}\,L_Y
                     <1.001002 L_Y.
$$
This contradiction proves $A>.20$, and integrating $|\alpha'|\le 1/R$ proves the length claim.

## Evaluation for the explicitly curved caps

Take the initial sphere of the linked proof. In its units $R=.287$, $X>1.344$, $Y<.42751$ by the [waist estimates](./R940-explicit-closed-caps-and-both-flat-poles-in-a-large-three-mirror-motion.md#turns-and-half-chords), and $Z\le .001+.303+.303(\pi/2)(.01)/.99<.309$. The polar map fixes the center and the waist correction leaves all three intercepts unchanged.

The unique change of curvature sign on the short meridian occurs by original meridian coordinate $.0015$. Its physical speed in that coordinate is below $1.001$ there. Indeed that axis has $q=\theta-\phi=0$ in the notation of the waist proof, and the added velocity is bounded by $.0002(1.362)$. The planar waist curvature is positive. Thus the descending angle has size $A<.00151/.287<.0053$. Equations (1) and (2) imply
$$
         L_X>1.5078,\qquad L_Y<.6135,\qquad
         \epsilon\ge\frac{L_X^2-L_Y^2}{L_X^2+L_Y^2}>.715.
$$
This last obstruction concerns the unchanged initial geometry and the specified comparison of arcs. An optimization changing the actual meridians needs a new evaluation.
