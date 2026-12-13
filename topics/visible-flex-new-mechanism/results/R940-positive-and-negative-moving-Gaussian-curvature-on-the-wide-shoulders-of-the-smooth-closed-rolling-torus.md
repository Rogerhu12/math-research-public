# Both signs of moving curvature on the wide shoulders of the closed torus

**Proved.** Modify the [expanded through arms on the closed rolling torus](R940-the-through-arms-and-fixed-shoulders-of-the-closed-rolling-torus-carry-more-than-84-square-units-of-one-exact-metric.md). There is a smooth closed torus moving continuously in $C^2$ with the same bounds
$$
 D_0<9.996,\qquad \operatorname{reach}\ge1.0005,\qquad
 \delta_{\rm mat}>3.003,\qquad \delta_{\rm E}>1.046.
$$
It carries one exact material metric on area greater than $84$. Within the connected part with this exact metric, there are fixed material subsets with

* $K>.38$ on area greater than $3.7$,
* $K<-.38$ on area greater than $3.7$.

On **both** subsets the magnitudes of the principal curvatures in the two material principal directions change by factors greater than $1.70$ and less than $.59$, respectively, from the first to the last time. This includes sectors of all four flaring $x$ arms, with both signs of the transverse coordinate. The metric is exact at every phase for each sufficiently large **fixed** frequency in the construction. The outstanding parts of the surface remain smooth filled disks without a common metric estimate.

The local curved strip uses the classical molding formula used in the [moving lower rim bands](R940-eight-nonflat-bands-of-both-Gaussian-curvature-signs-continue-the-moving-eccentric-lower-boundary-on-one-complete-fixed-material-metric.md). The issue on the present closed surface is matching the arclength, both actual attachment positions and the whole tube under a large motion. A separate compensated longitudinal bend makes this possible.

## A planar region with a changing pose

Write $j=T_x-u$ as in the preceding construction, so $j$ increases from the upper shoulder toward the outside of the $x$ arm. Use the same coordinates on the reflections. There is a full flat region for every time, with
$$
 .505\le j\le1.440,\qquad |w|\le W_x(j),
$$
where the half-width, now expressed in $j$, is
$$
 W_x(j)=\max(.009,\min(1.585,1.772-.48j,3.92-2.49j)).
$$
The interval lies strictly inside the straight slope. Here are checks from the [closed solid](R940-a-smooth-closed-rolling-torus-keeps-the-inner-shoulders-both-waists-and-four-complete-through-arms-exactly-isometric.md). Drop the axial subscript on $\beta,\phi,X,Z,h$. The slope occupies
$$
 s(\pi/2-\phi)\le j\le s(\pi/2-\phi)+\sqrt{(X-A)^2+(H-Z)^2}.
$$
One has $X>3.46$ and $A=2.0142$, so the right endpoint exceeds $1.445$. The angle $\beta$ decreases by the derivatives of the length equation. The radius $X$ increases, since its derivative times $1-\cos(\beta+\phi)$ equals
$$
 3.004(1-\cos\beta\cos\phi)-.62\sin\beta(1-\cos\phi)>0.
$$
In each successive tenth of time, bound $(H-Z)/(X-A)$ by taking $h,X$ at the left endpoint and $\beta$ in $Z=h+C\sin\beta$ at the right. Upper bounds are respectively
$$
 .169,\ .168,\ .178,\ .197,\ .225,\ .268,\ .309,\ .366,\ .439,\ .538 .
$$
For direct checks the angle roots at times $0,.1,\ldots,1$ are within $.00001$ of
$$
 1.274282,\ 1.181717,\ 1.086872,\ .989111,\ .887501,\ .780712,\
 .666800,\ .542771,\ .403589,\ .239525,\ .026509
$$
by substitution in the length equation. Thus $s(\pi/2-\phi)<.500$ since $\tan(.500/s)>.545$. All these tests can use the alternating Taylor bounds through degrees 18 and 19. The flat interval persists on the smoothed meridians by the strict inequalities. We use the positive extra transverse room in the width proof, so the prescribed region has a slightly larger open planar chart. Each such chart has a rigid pose depending on time, with orthonormal directions $T,E,N$ longitudinal, transverse and normal. Denote its original position map by $P^0_t(j)+wE$, with $(P^0_t)'=T$. We suppress the phase subscript on the frame.

## Compensating the added length inside the slope

Choose a fixed smooth function $Q$ on $[0,1]$, even about $1/2$, identically zero near both ends, of mean zero, bounded by one in absolute value. Take it equal to each sign $+1,-1$ on a finite union of intervals of total length greater than $.49$ for each sign. For example use one flat-topped bump on the first quarter, symmetric about the quarter midpoint with plateau longer than $.245$, and repeat it with signs $+,-,-,+$. Set
$$
 F(v)=\int_0^v Q,\qquad G(v)=\int_0^v F .
$$
Then $F$ is odd about $1/2$ and has mean zero. Both primitives vanish near the ends, so we can repeat all these functions smoothly with period one.

Take an integer $n$ divisible by 32, $\epsilon=.80/n$ and $\lambda=.55+.40t$. Define the shortening per unit length
$$
 D(b)=\int_0^1 \big(1-\cos(.85 b\epsilon F(v))\big)\,dv .
$$
For large $n$ this is strictly increasing on $[0,3]$. There is a unique $b_t$ in $(0,3)$ satisfying
$$
 .80D(\lambda)+.10D(b_t)=.80D(1)=:\Delta .
$$
Indeed $D(3)/D(1)\to9>8$, and $0<\lambda<1$. The solution is smooth in time and $\Delta=O(n^{-2})$ is fixed in time.

Use a new coordinate $\sigma$ of arclength on $[.505,1.440+\Delta]$. Identify it with the old material station by
$$
 j=\sigma-\Delta\eta(\sigma),
$$
where $\eta$ is a fixed smooth nondecreasing cutoff from zero to one on $[1.428,1.434]$. This is an increasing chart for large $n$. Prescribe a longitudinal angle $\theta$ by
$$
 \theta(\sigma)=
 \begin{cases}
 .85\epsilon\lambda F((\sigma-.515)/\epsilon),&.515\le\sigma\le1.315,\\
 .85\epsilon b_t F((\sigma-1.325)/(4\epsilon)),&1.325\le\sigma\le1.425,\\
 0&\text{elsewhere}.
 \end{cases}
$$
There are $n$ and $n/32$ full cycles. Set
$$
 P_t(.505)=P^0_t(.505),\qquad
 P_t'(\sigma)=\cos\theta\, T+\sin\theta\, N,\qquad
 V_t(\sigma)=-\sin\theta\,T+\cos\theta\,N .
$$
By oddness of $F$ the integral of the normal component vanishes on each complete cycle. The combined longitudinal loss is exactly $\Delta$. Hence $P_t(\sigma)=P^0_t(j)$ near **both** ends, with the original frame there. The two ends and the same arclength chart fit simultaneously at every phase. The signed curvature in the first zone is $\lambda k(\sigma)$, with
$$
 k(\sigma)=.85 Q((\sigma-.515)/\epsilon),
$$
and the curvature magnitude in the second is bounded by $.85(3/4)$.

## Transverse motion and the common metric

Let $\tau=1.50/n$ and use the fixed smooth even function
$$
 f(w)=
 \begin{cases}
 .46\tau^2 G((|w|-.03)/\tau),& .03\le |w|\le1.53,\\
 0&\text{elsewhere}.
 \end{cases}
$$
On the first zone $.515\le\sigma\le1.315$ replace the planar map by
$$
 Y_t(\sigma,w)=P_t(\sigma)+I_t(w)E+\frac{f(w)}{\lambda}V_t(\sigma),\qquad
 I_t(w)=\int_0^w\sqrt{1-(f'(\xi)/\lambda)^2}\,d\xi . \tag{1}
$$
Differentiation gives
$$
 Y_\sigma=(1-kf)P_t',\qquad
 Y_w=I_t'E+(f'/\lambda)V_t,\qquad
 g=(1-kf)^2d\sigma^2+dw^2.
$$
This is independent of time and positive definite. The directions are principal since $Y_{\sigma w}$ is tangent. For a consistent choice of sign the two curvatures are
$$
 \kappa_\sigma=\frac{\lambda k I_t'}{1-kf},\qquad
 \kappa_w=\frac{f''}{\lambda I_t'},\qquad
 K=\frac{k f''}{1-kf}.
$$
Use $P_t(\sigma)+wE$ on the remaining longitudinal region, except in two thin transition strips. Its metric is $d\sigma^2+dw^2$.

More precisely take a fixed smooth cutoff in $\sigma$ equal to one on $[.515,1.315]$ and zero outside $(.514,1.316)$, between zero and one. Multiply the addition $(I_t(w)-w)E+(f(w)/\lambda)V_t(\sigma)$ by this cutoff. In the two transition strips retain the metric prescription for $|w|\le.03$, where this addition vanishes identically. Leave the two outer parts of each transition strip to the open disks. Thus a longitudinal arm still crosses the entire region. The newly uncovered parts reach the free edge of the arm. They only indent the disk boundaries, with no new component. All other previous prescribed charts stay as they were. There is still a single connected common metric region, and the agreement holds on the fixed material surface by the same $\sigma$ chart for every phase.

## Closing and retaining reach

Apply the modification on all four planar slope patches. Extend it into the available open planar chart by multiplying the entire difference from the original map by a smooth cutoff between zero and one, equal to one on the prescribed width and supported strictly inside the larger chart. Such a cutoff can be fixed in the old material coordinates since the extra widths hold uniformly in time. At the longitudinal ends the difference is already zero on neighborhoods. Elsewhere leave the previous closed embeddings unchanged.

We verify that no tube is lost in this extension. The map changes by $O(n^{-1})$ in $C^1$ uniformly. In particular $I_t(w)-w=O(n^{-2})$ on the bounded chart. The second derivatives of the added map in the original orthonormal chart have the following estimates. In the longitudinal direction the leading term is $\theta' V_t$, of magnitude at most $.85$. In the transverse direction the leading term is the longitudinal cutoff times $f''V_t/\lambda$, of magnitude at most $.46/.55$. The mixed derivative is $O(n^{-1})$. Indeed $f=O(n^{-2})$, $f'=O(n^{-1})$, $I_t''=O(n^{-1})$, $\theta'=O(1)$ and $\theta''=O(n)$, with the same bounds for the respective contributions in both zones. The change from $\sigma$ to $j$ alters the first two derivatives of the coordinate by $O(n^{-2})$. Derivatives hitting either fixed cutoff contribute $O(n^{-1})$. The two diagonal leading terms are multiplied by cutoffs of absolute value at most one. Consequently in the changed chart the principal curvatures have magnitudes at most $.85+o(1)$.

Choose the original smoothing with reach at least $1.0007$, allowed by the earlier strict shrinkage from $1.001$ and the curvature bound $1/1.001+o(1)$ there. On all unchanged parts keep that curvature bound. The new closed maps are embeddings for large $n$ by uniform $C^1$ closeness to the compact family of embeddings. At separated feet the two radius-$1.0005$ tangent ball comparisons have strict margins before the change and persist. At nearby feet the uniform small-slope graphs and the principal curvature bounds give Hessian norm less than $1/1.0005$, giving both local tests as in the closed construction. This proves the claimed reach. Time continuity in $C^2$ follows for every fixed $n$ by the explicit construction. The original waist marks are unchanged. The strict initial diameter and unmarked displacement inequalities persist by uniform convergence.

## Quantitative portions of each sign

In the first zone the area density tends uniformly to one. For one sign of $w$ the available rectangle with a varying upper edge has area
$$
 \int_{.515}^{1.315}\left(\min\{1.53,1.772-.48j,3.92-2.49j\}-.03\right)\,dj>.980.
$$
Here $\sigma=j$. Tile the plane of these coordinates by the period rectangles of sides $\epsilon,\tau$. The cells meeting the boundary of this finite polygon have total area tending to zero. In each interior cell the relative area with each specified sign of $Q((\sigma-.515)/\epsilon)Q((|w|-.03)/\tau)$ and with both factors equal to $1$ in magnitude exceeds $2(.49)^2$. Counting four patches and two signs of $w$, the limiting lower bound for either prescribed sign is at least
$$
 8(.980)\,2(.49)^2>3.76.
$$
On these sets $|K|=.85(.46)/(1-kf)>.38$ for large $n$. Since $I_t'\to1$ uniformly, the endpoint ratios of the two absolute principal curvatures tend uniformly to $.95/.55$ and $.55/.95$. This proves the asserted changes on area greater than $3.7$ of each sign.

Finally the loss of prescribed area from the two transition strips on the four patches is at most $4(2)(.001)(3.170)<.026$ in the original metric. All changed densities converge uniformly to the old density. Starting from the strict $84.10$ bound gives the new bound $84$. Neither the area nor the curvature assertions require any common metric on the complementary disks.
