# An exact collar all around the marked planar roll with four noncylindrical departures

We extend an entire moving disk, allowing signed curvature at the exit and keeping the **same metric throughout time**. A quadratic start in Gaussian curvature admits a symmetric system even when the bending curvature of the original directrix varies along a front and through the motion. No analyticity of that curvature is needed.

## Common material domain and actual traces

Use the fifteen vertices in counterclockwise order

```
-4.380391030874  1.353278355773
-4.021258733489  -0.352256017604
-3.822085379506  -0.674939933843
2.085035747717  -3.274135437075
3.179465869006  -2.22644651949
3.273624198051  -2.085528621638
3.361477913999  -1.940750178522
3.442932865683  -1.792277407137
3.517833998975  -1.64039293384
3.586045330205  -1.485370891318
3.701848102705  -1.167205388765
3.749278250175  -1.00447992468
3.848370678005  0.507378368643
-2.314583587518  3.307129812229
-3.931460057338  2.358559529618
```

with zero-based edge indices. Round each corner within arclength $\delta=.0005$ on each side. In terms of original signed boundary arclength $h$ from its vertex $P$ replace it there by
$$
 P+hT_-+2\delta (T_+-T_-)\left(\tfrac52 z^4-3z^5+z^6\right),
 \qquad z=(h+\delta)/(2\delta).
$$
Here $T_\pm$ are the incoming and outgoing unit directions. The derivative is their convex interpolation by the quintic smooth step. Successive edge turns are positive and less than $\pi$ (direct determinants), and the original hull is convex, as is also seen by testing all vertices against each directed edge. Thus the rounded domain $D$ is convex with the listed long straight portions unchanged.

Take the [short roll profile](../computations/20261210-actual-asymmetric-rolled-disk-and-a-single-mirror-to-the-pole.json), with exactly these choices. Use $l=3.88$, the 36 entries of `k`, **set entry 2 to zero and entry 7 to $.9995$**. Keep the first and last values beyond $[-l,l]$. Smooth each interior breakpoint of the equal subdivision across half-width $10^{-5}$ by interpolation with $10z^3-15z^4+6z^5$ on the rescaled interval. Denote the resulting function by $\kappa$. With $\theta'=\kappa$, $\theta(-l)=0$, take the unit-speed plane curve $\Gamma'=(\cos\theta,\sin\theta)$ starting at zero at $-l$. Put
$$
 (x,y)=R_\phi p,\qquad X_\phi(p)=(\Gamma_1(x),y,\Gamma_2(x)),\quad
 p\in D,\quad 0\le\phi\le.86
$$
where $R$ is positive planar rotation. The common material metric on $D$ is Euclidean. The following assertions hold for **some fixed** $\eta>0$.

* On the closed Euclidean $\eta$-neighborhood of $D$ there are $C^2$ embeddings extending $X_\phi$, continuous in $C^2$ in $\phi$, exactly isometric to one common metric. They extend to a neighborhood of this new domain.
* On four disjoint open parts of the new collar the metric has strictly negative curvature. Each part meets the original straight side in its closure along an interval of positive length. Its positions at phases $0$ and $.86$ are not related by a rigid motion at corresponding labels, even if one allows a different motion on each part.
* All distinct pairs on the enlarged disk satisfy the two normal ball inequalities at radius $.87$. These are inequalities for the surface normal, without the extra normal directions of a boundary as a subset in space.

The positive depth is an existence conclusion. It is not a numerical lower bound on the length available for a full cap.

## Four transverse windows

The following fractions refer to original affine edge parameters. The range of $x$ over each interval and the whole phase interval is enclosed as follows. The last two entries bound the normal curvature in the direction of the side at the **midpoint**, at the respective endpoints of the motion. The normal of the rolled surface is $(\sin\theta,0,-\cos\theta)$, with shape convention $dN$.

| edge | fraction | $x$ | $c(0)$ | $c(.86)$ |
|---|---|---|---|---|
| 2 | $.15$ to $.25$ | $[-2.937,-.526]$ | $(.795,.797)$ | $(.813,.815)$ |
| 2 | $.75$ to $.87$ | $[.608,3.085]$ | $(.837,.838)$ | $(.355,.357)$ |
| 12 | $.12$ to $.255$ | $[.559,3.109]$ | $(.361,.363)$ | $(.822,.824)$ |
| 12 | $.74$ to $.82$ | $[-2.911,-.712]$ | $(.828,.830)$ | $(.781,.783)$ |

Indeed $y$ is negative on the two intervals of edge 2 and positive on the other two. Check just the endpoint angles and fractions for the sign since the intermediate rotated vector is a positive linear combination of its two endpoint rotations. Thus $x_\phi=-y$ has one sign. For the directed edge tangent $T$, $|(R_\phi T)_x|>.902$ on 2 and $>.907$ on 12 by the same endpoint test (the combination weights sum to at least one). Use $c=\kappa(x)((R_\phi T)_x)^2$. All these decimal bounds follow using Taylor polynomials through degree 14 for sine and cosine with error $1/15!$ at $.86$. Throughout the displayed $x$ ranges $\kappa>.00093$ by the specified entries, including their transitions. Thus these four windows stay transverse to the straight rulings even though their directrix curvatures need not stay constant.

In each window take a smooth graph **outside or on** its edge, zero on its middle half and a small positive constant $b$ on its two outer sixths, positive off the middle half. Use a fixed smooth transition multiplied by $b$ so slopes tend uniformly to zero with $b$. Orient by the original edge. For sufficiently small fixed $b$ the four graphs remain separated and their normal curvatures $c_0$ in the given roll are uniformly positive. Near each graph let $s$ be graph arclength and $d$ signed distance outward. With unit tangent and outward normal $T,U$ in the material plane, write $T_s=-h_0U$. The flat metric has coefficient $1+h_0 d$ for tangential length. Keep the roll and this metric through $d=0$. On $d>0$ prescribe instead
$$
 (\mathrm{d}d)^2+J(s,d)^2 (\mathrm{d}s)^2,\qquad J_{dd}=d^2J,\quad J(s,0)=1,\quad J_d(s,0)=h_0(s).
$$
In particular $K=-d^2$. The metric is independent of phase. The lifted graphs are essential for matching a full annulus. In a thin enough neighborhood of $D$ the new metric never reaches either endpoint of a graph, so it can be left Euclidean off the four constructions, including all corners.

## A symmetric evolution issuing from a parabolic front

Write $E=J^{-1}\partial_s$, $V=\partial_d$, $h=J_d/J$. The three coefficients of the desired shape matrix in this frame are $c,m,a$ in that order. The intrinsic connections are $\nabla_VE=0,\ \nabla_EE=-hV,\ \nabla_EV=hE$. Thus it suffices to solve
$$
 c_d=m_s/J+h(a-c),\qquad m_d=a_s/J-2hm,\qquad ca-m^2=-d^2.
$$
At zero put $A=(R_\phi T)_x,\ B=(R_\phi U)_x$. The initial shape matrix is the outer product of $(A,B)$ times $\kappa(x)$. Define
$$
 w=1/c,\qquad z=m/c,\qquad a=(z^2-d^2 w^2)/w,\qquad
 z_0=B/A,\quad w_0=1/(\kappa(x)A^2).
$$
The equations for $d>0$ become
$$
 w_d=(zw_s-wz_s)/J+h w(1-z^2+d^2w^2),\quad
 z_d=(zz_s-d^2ww_s)/J-hz(1+z^2-d^2w^2).
$$
At first sight their principal matrix becomes defective at $d=0$. The following cancellation uses the *actual* cylinder data on a generally curved front.
$$
 (z_0)_s=h_0(1+z_0^2)
$$
since $A_s=-h_0 B$ and $B_s=h_0 A$. Substitute $z=z_0+dZ$, $W=(w,Z)^\top$. The new system is
$$
 W_d=\frac1J
 \begin{pmatrix}z&-dw\\-dw&z\end{pmatrix} W_s
 +\binom{-w(z_0)_s/J+h w(1-z^2+d^2w^2)}
 {z\big[(z_0)_s/J-h(1+z^2-d^2w^2)\big]/d}
 -\binom{0}{Z/d}.
$$
The second component in the middle column is smooth through zero as a function of $(s,d,w,Z)$, because its numerator vanishes there for **every** $w,Z$. All coefficients apart from the displayed final damping term are smooth on bounded state sets for small $d$. The principal matrix is symmetric with no degenerating energy norm. No derivative of $w_0$ enters the initial $Z$, taken to be zero.

Here are existence and parameter details for this singular start. Enlarge the graph periodically with horizontal ends, for example by inserting a segment of constant height between two copies. Then $h_0,z_0$ have smooth periodic extensions satisfying the same identity. Extend $w_0$ positively by interpolating to a fixed positive constant on the outer sixths, using a cutoff outside the active portion. The unchanged initial interval can include a neighborhood of the middle two thirds. The data $w_0$ are bounded in $H^3$ of the circle uniformly in $\phi$ and vary continuously there. Indeed $\kappa$ is $C^2$ with bounded piecewise third derivative. The argument $x$ has nonvanishing derivative on the extended data interval, so composition gives bounded weak third derivatives, continuous in $L^2$ by dominated convergence, and reciprocation is on a uniformly positive range. All graphs and periods are fixed independently of $\phi$.

Replace $1/d$ in the damping **only** by $1/(d+\epsilon)$ for $\epsilon>0$ and project the right side and data onto Fourier modes of absolute order at most $n$. The real initial data are $(w_0,0)$. On a fixed $H^3$ ball of radius $L$ larger than twice the uniform initial norm plus one, the truncated ODE satisfies
$$
 \tfrac12\partial_d\|W\|_{H^3}^2
 \le C_L-\|Z\|_{H^3}^2/(d+\epsilon).
$$
Use the sum of the squared norms of derivatives of orders 0 through 3. The projector commutes with all those derivatives and disappears from the inner products. For a symmetric matrix $M$, the top term with $Y=\partial_s^j W$ is $\int Y^\top M Y_s=-\tfrac12\int Y^\top M_sY$. The commutator terms have at most three derivatives on any factor, with at most one factor needing an $L^2$ estimate, by the one-dimensional $H^1$ supremum bound. The smooth column is bounded in $H^3$ by the same product rule. These estimates are uniform in $n,\epsilon,\phi$ and hold on a common positive interval by the ODE continuation criterion.

In $H^2$ the entire right side except damping has norm bounded by another uniform $C_L$. Direct integration of the second equation with factor $d+\epsilon$ gives $\|Z(d)\|_{H^2}\le C_L d$. Thus also $\|W_d\|_{H^2}$ is uniformly bounded and $w$ stays positive on a possibly shorter interval (for all sufficiently large $n$). Fourier tail control from the $H^3$ bound and equicontinuity give a subsequential limit in $C_d H_s^2$ as $n\to\infty$, $\epsilon\downarrow0$. This solves the original singular system on every compact interior interval by passage in the integrated equations, and has the specified trace. To prove uniqueness for a fixed phase, subtract two solutions, take the $L^2$ energy, integrate the common symmetric principal term by parts, and bound the coefficient difference times the other solution's first derivative by $C\|W-\widetilde W\|_2$. The damping term has favorable sign. Gronwall from positive $d_0$ and then $d_0\downarrow0$ gives uniqueness. The same compactness with varying $\phi$ now gives continuous phase dependence in $C_dH_s^2$. In particular $w,z$ have jointly continuous tangential derivatives, and their original two equations extend the distance derivatives continuously to zero. All this is local in depth, with a single depth valid throughout the motion.

## Realizing the positions

Initialize position and orthonormal frame by the roll on each actual graph. Integrate in $d$ by
$$
 X_d=V,\quad E_d=-mN,\quad V_d=-aN,\quad N_d=mE+aV
$$
where frame letters now stand for their spatial images. The other equations are
$$
 X_s=JE,\quad E_s=-J_d V-JcN,\quad V_s=J_d E-JmN,\quad N_s=JcE+JmV.
$$
These hold at zero on the unchanged interval. The residuals satisfy a homogeneous linear system in $d$ by commutation of derivatives and the two Codazzi equations and $J_{dd}=-J(ca-m^2)$. More explicitly, writing the three frame columns as $Q$, the two frame laws as $Q_d=Q L,\ Q_s=Q H$, one has $L_s-H_d+HL-LH=0$ by the displayed equations. Hence $(Q_s-QH)_d=(Q_s-QH)L$, and $(X_s-JE)_d=V_s-J_d E+JmN$. Thus all residuals vanish. The two position derivatives give exactly the prescribed metric. The full shape matrix and both connection coefficients coincide at depth zero with the initial side, so the position has all common two-jets. Integration and the uniform dependence proved above give continuity in spatial $C^2$. Each central trace in the table has a different normal curvature magnitude at the two phases, proving the claimed failure of rigidity on each open part by continuity up to its edge.

Take a common positive $\eta$ sufficiently small. In the affected graph strips a point of the enlarged domain beyond the graph has $d$ at most $\eta$ (its distance from the original supporting line is at least $d$ for a flat graph, and in general distance to the graph is at most that distance by vertical comparison). For small enough $\eta$ its nearest foot is inside the unchanged initial interval because off the middle two thirds the front has a strictly positive minimum outward height. Graph normal coordinates exist uniformly by compactness and smoothness. The four active pieces thus fit the full enlarged domain with the unchanged roll in between.

## Both orders of the ball inequalities

For clarity this estimate can be obtained on the original moving disk directly, independently of any closure. Its full $x$ range is inside $[-4.6,3.9]$. The lower bound follows from the vertex norms, which are below $4.585$. For the upper one all vertices of norm above $3.9$ stay in $x<0$ by their endpoint rotations. Convexity and inward rounding preserve these statements.

For a directrix subarc of length $L\le\pi$, orient it starting at either end, reflecting the coordinate plane if needed so turning is nonnegative. From the initial tangent its angle $\alpha(t)$ satisfies $0\le\alpha(t)\le t$. The chord length is at least $2\sin(L/2)$ by projecting on the midpoint tangent and integrating $\cos(t-L/2)$ as a lower bound. The angle from the initial tangent to the chord is in $[0,L/2]$. Indeed its transverse component is nonnegative and the component along the normal to angle $L/2$ is at most $\int_0^L\sin(t-L/2)\,dt=0$, by monotonicity on $[-\pi/2,\pi/2]$. These give radius at least one in the tangent-ball inequality at either endpoint.

For larger separations use this small finite estimate. First take constant entries without smoothing. On the 426 labels $x_i=-4.6+.02i$, every chord with $j-i\ge156$ has squared length greater than $3.1604$. Here is complete reproducible rational pseudocode for the strict comparison. Set $S,C$ to the Maclaurin sums for sine and cosine through degree 34, $K$ to the modified decimal entries above, and start all angles and coordinates at the leftmost label.

```
for i = 0,...,425:
    b = -4.6
    t = u = v = 0
    for j = 0,...,35:
        if b >= x[i]: break
        e = min(x[i], 3.9 if j == 35 else -3.88 + 7.76*(j+1)/36)
        h = t + K[j]*(e-b)
        if K[j] == 0:
            u += (e-b)*C(t)
            v += (e-b)*S(t)
        else:
            u += (S(h)-S(t))/K[j]
            v += (C(t)-C(h))/K[j]
        b = e
        t = h
    P[i] = (u,v)
for i = 0,...,269:
    for j = i+156,...,425:
        assert squared_distance(P[i],P[j]) > 3.16043
```

The least value occurs for $(0,425)$. All angles are below $4.2$ by summing cell lengths times entries. Each sine or cosine error is bounded by $4.2^{35}/35!$ and the smallest nonzero denominator exceeds $.00093$, so each coordinate error is below $10^{-11}$. The unsmoothed grid bound follows. Smoothing alters an angle by at most $.00002$ since each completed transition has the exact same integral and at most one partial transition contributes. The chord change is thus at most $8.5(.00002)$. Rounding each endpoint to the nearest grid label costs at most $.02$ in total and retains index separation at least 156 for $L\ge\pi$. The true chord is therefore longer than $1.757$, more than twice $.878$. This alone proves both ball inequalities at $.878$ in this range.

For the surface, differing axial coordinates add a squared difference to the denominator of the ball quotient and nothing to its numerator. This proves the initial embedding and a uniform upper bound $1/.878$ for $2|N(p)\cdot(X(q)-X(p))|/|X(q)-X(p)|^2$. On the enlarged domains as $\eta\downarrow0$, any putative failures at radius $.87$ have convergent subsequences of labels and phases. Distinct limiting labels contradict the initial bound. Coincident labels contradict the uniform bound $.9995$ on the initial absolute normal curvature, by the second-order integral formula along their material segments and continuity of the common extension in $C^2$. Injectivity for small $\eta$ follows in the same way from the initial embedding and its nonsingular differential. This proves the assertions.

One may also glue the construction to a preexisting geometric completion if it contains an open strip of this very roll, has strict uniform geometric margins and admits the unchanged material coordinates there. In a band between widths $\eta$ and $2\eta$ within the extension multiply the difference from the original roll by a smooth switch back to zero. The difference and its first and second derivatives are uniformly $o(\eta^2),o(\eta),o(1)$ there by the common two-jets. The switched change is consequently $o(1)$ in $C^2$. The strict geometric margins persist, while the metric assertion above stops at width $\eta$. Neither that switch nor the rest of a closed exterior has been made isometric by this lemma.
