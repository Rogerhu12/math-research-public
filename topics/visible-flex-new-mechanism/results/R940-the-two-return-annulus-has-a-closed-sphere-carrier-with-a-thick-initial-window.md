# The two-return annulus has a closed sphere carrier with a thick initial window

**Proved.** The [exact annulus with both long sleeves and the inner return](R940-an-exact-inner-return-closes-the-two-long-arms-to-an-annulus-with-both-rolling-signs.md) can be retained in one continuous $C^2$ family of embedded **closed spheres** over $0\le q\le .63$. The actual whole first sphere has diameter below $9.9304$. On a fixed interval $0\le q\le q_*$ of positive length the whole sphere has reach greater than one and a fixed material area form, enclosed volume and total mean curvature. The length $q_*$ can be chosen independently of how thin the two exact strips have to be taken. At $.63$ the actual closed surfaces give marked discrepancy above $3.052$ and unmarked discrepancy above $.487$.

Both longitudinal connections and the two full sleeves from $5.90$ have an exact common metric throughout. On the whole sphere this result leaves the metric on two disks to control, and beyond $q_*$ it only gives embeddedness, with no tenth-diameter tube assertion there.

The construction uses two different initial geometries. The guide through the slot has the old length, but already at zero angle it has a different distribution of curvature. We change the central set of the whole initial sphere to match that distribution. The quantitative attachment below allows patches of arbitrarily small width to be inserted when their first jets approximate the reference and the two signs of rolling balls are separated.

## 1. A first sphere adapted to the new geodesic

Use $b=1.005$, $H=2.4$, $h=H-b$, $c=H+b$, $k=c-\pi h/2$, $L=6.30$. In (2) of the annulus proof at $q=p=0$ put
$$
 r=1.19,\quad B=h-r=.205,\quad d=r+b=2.195,\quad
 \xi=k+(\pi/2-1)r+h=3.28798675\ldots .
$$
In the $(n_0,E)$ plane take the compact set $K$ with
$$
  -H\le y\le H,\qquad b\le x\le b+L,\qquad
           \operatorname{dist}((x,y),[\xi,\infty)\times[-B,B])\ge d .
$$
For example, the narrowest part at $y=0$ now has width $\xi-d-b>.087$. The interior slot boundary has a straight bottom in the $E$ direction and two quarter circles of radius $d$. At $y=\pm H$ the terminal line segments continue to $b+L$.

We have $\operatorname{reach}(K)\ge d$. Indeed at each nearest foot every unit proximal normal $\nu$ has
$$
              2d\,\nu\cdot(Q-P)\le |Q-P|^2\quad(Q\in K).
$$
On the curved and straight sides of the slot this follows from the actual excluded radius-$d$ disks. On the top and bottom terminal lines away from the tips the downward or upward direction toward the slot is covered by these same disks and the direction away from the slot has a supporting plane. At the right tips the additional outward $n_0$ component pairs nonpositively, and the left corners have ordinary supporting planes. The line directions at a tangent join give the same alternatives. Components perpendicular to the plane have zero pairing. This proves the inequality at all feet and hence uniqueness below $d$ by expanding squared distances.

Take the boundary $\Sigma$ of $K+\overline B_b$ in three-space. Its two-sided tube has radius at least $\min(b,d-b)=b$, by translating on the unique nearest-point rays to $K$. This is a $C^{1,1}$ sphere. For example the parallel body retracts onto $K$, which contracts horizontally to the left edge. It is a compact three-manifold with boundary, and the relative homology sequence and duality give the homology of a sphere on the boundary. The diameter is
$$
            2b+\sqrt{L^2+4H^2}<9.93023 .
$$
The upper and lower limit guides at zero, the outer meridians, contact axis and complete sleeves all lie on this actual boundary with the required normals. In particular the inner meridian runs horizontally at height $h$ to abscissa $\xi$, turns through a quarter circle of radius $d-b=r$ to abscissa $\xi-r$, and runs straight to the middle. This agrees with pieces 0, 1 and 3 of the upper return, with piece 2 absent. The exact centers at the upper terminal turn are unchanged.

## 2. An attachment estimate with no lower bound on the material width

We state the form used here. Let a compact $C^{1,1}$ reference surface without boundary have reach $b>1$. Use oriented compact $C^2$ patches, varying continuously in $C^2$ over a compact interval with fixed material domain. They can include several components or a whole annulus. Suppose that for some fixed $w>1$ all pairs satisfy
$$
                      |P+wN_P-Q+wN_Q|\ge2w                              \tag{1}
$$
in both orders. Suppose also that for every point $P$ of the patches there is a point of the reference at distance at most $\eta$ whose oriented unit normal differs from $N_P$ by at most $\eta$. If $\eta$ is sufficiently small, these patches, restricted to a compact subdomain of their relative interior, can be retained on a continuous $C^2$ family of closed surfaces of the reference topology and reach greater than one. The surfaces can be made arbitrarily close in first jets to the reference by choosing $\eta$ small. The required upper bound on $\eta$ is independent of the patch widths, collars and higher derivatives.

Here is a proof. First make a scalar function with the exact zero jets on the assigned set. Put $\mathcal A=\{P-wN_P\}$ and
$$
 G(X)=\sup_Y\left[-\frac{|X-Y|^2}{2w}-\frac w2+
                           \frac{\operatorname{dist}(Y,\mathcal A)^2}{4w}\right].
$$
After removing $-|X|^2/(2w)$ the expression being maximized is affine in $X$, and the dependence on $Y$ is a negative quadratic $-|Y|^2/(4w)$ plus a concave function. There is a unique maximizer $Y_X$, continuous jointly in position and the parameter, since on compact sets one can restrict the maximization to a fixed ball. The same comparison with the maximizing values at $X$ and $X'$ gives
$$
       (X-X')\cdot(Y_X-Y_{X'})\ge \tfrac12|Y_X-Y_{X'}|^2 .
$$
Indeed strong concavity gives a loss of at least $|\Delta Y|^2/(4w)$ at each of the two maxima. Therefore $\nabla G=(Y_X-X)/w$ has Lipschitz constant $1/w$. At $P$ the trial point $P+wN_P$ gives value zero by (1), and keeping just the center $P-wN_P$ in the distance gives the opposite bound. Thus $G(P)=0$ and $\nabla G(P)=N_P$.

Use a fixed smooth closed base approximating the reference in $C^1$, with a smooth transverse field nearly normal to the reference. Its coordinate lines can be taken straight on a uniform thin neighborhood. One construction is to approximate the signed distance of the reference by convolution on a fixed tube, take its zero level and use a fixed smooth field close to the gradient there. By transversality and compactness the reference is a graph $z_0$ in this neighborhood. All graph estimates below use a finite fixed atlas. Projection along the transverse field is injective on the assigned patches for small $\eta$. Indeed (1) implies $|N_P\cdot(Q-P)|\le |Q-P|^2/(2w)$ by comparing $P\pm wN_P$ with $Q$. Two different points on one transverse line would be arbitrarily close with chord direction having normal component bounded below. Transversality also gives local graph charts.

Let $D$ be the compact projected patch and $a$ the distance to $D$ in the smooth base. The equation $G=0$ defines a single graph $z_1$ near $D$. In detail on a fixed small neighborhood in base and height about each assigned point, the derivative in the transverse direction is bounded below by a fixed positive constant, by the Lipschitz bound for $\nabla G$. Thus on a fixed small base neighborhood of $D$ a unique root exists close to the reference height, with consistency on overlaps from the same monotonicity. This graph has a uniform $C^{1,1}$ bound. Its principal curvatures in absolute value are at most
$$
                   \frac{1}{w}\big(1+O(a+\eta)\big)
$$
almost everywhere. This follows by differentiating the restricted normalized gradient along curves on the graph, using $|\nabla G|\ge1-O(a+\eta)$ there. In particular it does not require a three-dimensional almost-everywhere Hessian bound to hold on a prescribed two-dimensional level. At the projected patch the graph jets are the assigned ones, with value and slope differences from $z_0$ at most $C\eta$. Taylor estimates give
$$
 |z_1-z_0|\le C(a^2+\eta),\qquad |D z_1-D z_0|\le C(a+\eta).            \tag{2}
$$

Choose $0<\tau\ll1$ and $\eta<\tau^6$. Interpolate from $z_1$ for $a<\tau^2/4$ to $z_0$ for $a>4\tau$. A smooth cutoff $\chi$ equal to one on the inner region and zero on the outer one can satisfy
$$
                 a|D\chi|+a^2|D^2\chi|\le C/|\log\tau|.
$$
For instance average over $\tau^2\le s\le\tau$ with normalized measure $ds/s$ the smoothings at scale $s/10$ of a continuous cutoff of $a/s$ equal to one up to $1/2$ and zero from 2. Local convolutions may use charts with distortions less than two and a fixed partition. For a given point only scales comparable to $a$ contribute derivatives since the other smoothings are locally constant. This construction varies continuously with the compact projected sets in the Hausdorff metric, with all spatial cutoff derivatives continuous.

For $z=\chi z_1+(1-\chi)z_0$, the terms of its Hessian involving cutoff derivatives are $O(1/|\log\tau|)$ by (2). Its first jet is uniformly $O(\tau)$ close to that of the reference. In fixed graph coordinates the second form is affine in the Hessian with coefficients smooth in the lower jets. Thus up to $O(\tau+1/|\log\tau|)$ the second form is a convex combination of those of the two graphs, relative to metrics differing by $O(\tau)$. This gives a uniform bound strictly below one for the absolute principal curvatures almost everywhere.

To get $C^2$, smooth the graph functions by a fixed sufficiently small spatial convolution on the finite atlas and a partition of unity. The same curvature margin persists: metric and lower jets change uniformly little, the leading second derivative is averaged, and the partition derivative terms of the differences tend uniformly to zero. On the compact assigned subpatch put the original graph back by a cutoff supported strictly inside the projected patch. Here the unsmoothed graph was already $C^2$ and the smoothing converges in $C^2$ on an intermediate collar. One can use cutoffs transported from the patch parametrizations by the transverse projection, with uniform bounds for this fixed family by compactness. Only this last smoothing scale can depend on the collar widths and the higher derivatives. All choices are continuous in the parameter in spatial $C^2$: the large graph before smoothing is continuous in $C^1$ by the formula for $G$ and the monotone root, and on the restoration collars the old patches have their prescribed $C^2$ continuity.

Finally the strict curvature bound on uniform small graph neighborhoods and the first jet proximity ensure a uniform reach greater than one. For nearby points integrate the graph Hessian along line segments in a tangent plane chart with uniformly small slope to get the two strict ordinary normal ball bounds. For pairs with a fixed positive separation use the reference tube and first jet closeness. The chart sizes in the first argument can be fixed using the smooth transverse base, the first jet closeness and continuity of the reference tangent planes. This finishes the attachment proof.

## 3. Applying it to the two strips

The preceding annulus construction can be taken with (1) for a fixed $w>1$ as its approximation parameters go to zero. To detail the uniformity, the old piece has a uniform strict tube by the curvature and first jet bounds of the axial installation and the taper adjustment. We use the version without the optional curvature oscillations. On the new return the guide radius in the checks is $1.001$, and the strip proof and the flat-seat joins work at any fixed smaller radius still greater than one. Use a common smaller radius. On separated pairs the strict guide margins on compact sets persist, and at the joints the fixed smaller radius provides the positive product margin in Section 7 of that proof. For the small annular trims needed in Section 2 first leave both flat seams and both whole terminal sleeves in the interior of the assigned region. This can use a slightly earlier sleeve cut and a slightly longer outer connecting patch at the tips: the signed comparisons across to the return have a strict gap there by $5.90-5.80=.10$. Along the rest of the strip boundaries it suffices to shrink the widths.

At zero angle all these annuli approach the reference in the sense of Section 2. The strips can have arbitrarily small widths, and their first jets uniformly approach the framed limiting lines. The terminal sleeves approach the actual cylinder and hemisphere with their normals. The outer meridians and the axial contact line have the limiting jets of the reference of Section 1. In taking the annulus thin, all nonvanishing-width regions before $5.90$ except a vanishing excess collar of that sleeve can be omitted. First choose the small tolerance in Section 2. Then by uniform continuity of the limiting data in the pose, the same tolerance holds on a fixed interval $0\le q\le q_*$ for all sufficiently accurate constructions. In particular the interval is chosen before the final strip widths. The result is a closed $C^2$ sphere with a uniform tube of radius greater than one throughout this interval. The initial diameter can be taken below $9.9304$ by Section 1.

## 4. Exact integral corrections on the initial window

We can preserve the two disk areas separately as well as total volume and total mean curvature on this interval. We explain why the correction patches exist even as the strip widths decrease. At zero angle the limiting unassigned surfaces are the two sides of the planar slotted body, cut at the two complete sleeves. On the first side take a plane patch over $x=b+.03$, $y=0$ on the face with transverse coordinate $b$. On each side take an open cylindrical patch about the upper terminal rod before the sleeve, near $x=4.5$ with normal $e_0$ on the first side and $-e_0$ on the second. A spherical patch can be taken on the first side about the upper root, with normal $(-2n_0+e_0+2E)/3$. All are a fixed positive distance from the prescribed pieces. These side identifications persist for thin annuli and small motions: the boundary of each free disk runs along its own side of each sleeve and its respective side of each strip. Equivalently, within each open side of the limiting shell use fixed compact paths to the indicated patches from an interior point of the corresponding semicircle at the sleeve cut, keeping the paths on the free side and away from its ends. The two semicircles belong to distinct boundary components of the annulus.

These four patches can be left unchanged as smooth reference patches in the above smoothing, by restoration on smaller neighborhoods away from the interpolation. Use compactly supported smooth normal variations there with integral one. In the order volume, first area, second area, total mean curvature the first variation columns for the plane, first cylinder, sphere and second cylinder are
$$
       (1,0,0,0),\quad(1,1/b,0,0),\quad
       (1,2/b,0,1/b^2),\quad(1,0,1/b,0).
$$
The area entries use the trace of $dN$ and the last entry uses its determinant. These formulas follow by applying first variation of volume on the parallels as in [the fixed parallel volume construction](R940-all-parallel-volumes-the-whole-area-form-and-the-exact-tip-to-tip-disk-on-one-smooth-long-arm-sphere.md). The matrix is invertible with fixed patch choices. The four quantities are uniformly close to their initial values for small tolerance, small $q_*$ and small approximation scales. Indeed the volume and total mean curvature converge by the tube and parallel volumes. For the two individual areas use first jet convergence away from arbitrarily small neighborhoods of the limiting strip lines and sleeve boundaries, and the fixed side identifications there. These neighborhoods have vanishing area, uniformly by the graph bounds. The inverse function theorem gives small amplitudes continuous in $q$, zero at the initial pose. The tube and diameter margins persist.

Register the closed surfaces keeping the annulus pointwise prescribed in material coordinates. This can be done in small parameter steps by transverse identification on the closed surfaces, correcting the near-identity change on the annulus by a cutoff within its larger assigned collar. Then apply the relative area construction of Section 5 of the fixed parallel volume proof on each free disk separately. The area differences have compact support there and zero integral by the preceding correction. The embeddings and restorations may be taken in $C^3$ before this area registration, using the $C^3$ strips and smooth pieces in the annulus proof. This gives a continuous $C^2$ family with a stationary material area form on the stated interval.

## 5. Completing the time interval topologically

Beyond $q_*$ extend the motion of the retained annulus to the whole embedded sphere by ambient diffeomorphisms. For instance on small time steps use a tubular neighborhood of the slightly larger smooth annulus at the beginning of the step. Extend the small prescribed displacement by transverse projection, with a cutoff in distance and across the spare collar. The resulting near-identity ambient map is a diffeomorphism and moves the annulus with its given registration. Finitely many steps suffice by compactness of the fixed family. This keeps the time continuity in $C^2$ and the exact annular metric.

The diameter estimates for the beginning and the actual pair of terminal tips at the end now apply to the whole closed surfaces. The difference of the two lengths of that marked pair is a lower bound for twice the marked discrepancy. The increase beyond the initial whole diameter is a lower bound for twice the Hausdorff discrepancy. They give the stated bounds. This topological extension supplies no prescribed metric on the two free disks or quantitative tube on the rest of the clock.
