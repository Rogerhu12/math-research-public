# Two displacement witnesses survive a real change of the roll, with a six-condition return

Change the physical bending of the [fifteen-sided roll](./R940-four-negative-curvature-departures-and-one-entire-common-collar-of-the-changing-fifteen-edge-roll.md) whose former middle gap is [incompatible with a closed exterior](./R940-four-normal-balls-and-a-projected-bisector-exclude-every-closure-of-the-fifteen-edge-roll.md). Keep that rounded material polygon, including its two curvature entry changes and smoothing convention. Multiply **all** the curvature entries, also in the constant end extensions, by $\lambda=.967$. Use the same angles $\phi\in[0,.86]$. Use $N=(\sin\theta,0,-\cos\theta)$ for the new directrix, in the $X,Y,Z$ world coordinates of the roll.

**Unconditional amplitude.** Every extension respecting the specified positions of the marks below at phases $0,.86$ has $\delta_{\rm mat}>2.8549$ at the latter phase, even with reflections allowed. Thus an initial diameter at most $9.516$ suffices for this part of the comparison. The claim does not prescribe a hypothetical extension's diameter or guarantee its existence.

**Return reduction.** There is an exact common flat metric construction on a fixed annulus with two flaps containing this whole material polygon. More precisely, the construction below reduces existence of its $C^2$ isometric **immersion** in this ansatz to three position and three frame conditions in each phase, with one strict length test. The conditions are on ordinary finite lists of numbers per phase. They have to hold identically through time. This is a reduction, not a claim that sampled solutions give exact closure, separation or caps.

## Weighted marks

Use the two independent lists `positive` and `negative` in `polygons.wider_tube` of the [parameter file](../computations/20261210-nonradial-rounded-material-polygon-with-a-whole-moving-straight-rim.json). Interpret each triple $(r,\alpha,w)$ as $p=3.88r(\cos\alpha,\sin\alpha)$ with weight $w$ divided by the sum in its list. The distance to each directed side line on the inside is greater than $.00149$ for all these labels. This follows by evaluating $\det(B-A,p-A)/|B-A|$ on the fifteen listed consecutive pairs. The rounding stays within $.0005$ of the corner (the local replacement is a convex combination of the two extended side points at equal signed arclength). The marks lie inside the retained polygon.

First omit curvature smoothing. Let $P_i,Q_i$ denote the positions at the two phases, each cloud centered by its own weighted mean. Let $s=1,-1$ respectively in the two lists. Put
$$
 V=\sum w_i(|P_i|^2+|Q_i|^2),\quad
 K=s\sum w_i
 \begin{pmatrix}
 P_i\cdot Q_i &(P_i\times Q_i)^T\\
 P_i\times Q_i&P_i Q_i^T+Q_i P_i^T-(P_i\cdot Q_i) I_3
 \end{pmatrix}.
$$
If an orthogonal transformation has determinant $s$, write it as $s$ times a rotation about a unit axis with quaternion $(a,b)$ of length one, $a$ the cosine of half the angle and $b$ the sine times the axis. The map of a vector $v$ by the rotation is $(a^2-|b|^2)v+2(b\cdot v)b+2a(b\times v)$. Thus, after optimizing translation, the weighted squared error is $V-2(a,b)^TK(a,b)$. It bounds the squared maximum error from below.

Here are reproducible inequalities for the two lists. Set $C=(V-2.855^2)I_4/2-K$ and use successive Schur pivots in the displayed order. Each entry in the following table encloses the corresponding scalar to within $.00002$.

| sign | $V$ | pivot 1 | pivot 2 | pivot 3 | pivot 4 |
|---|---:|---:|---:|---:|---:|
| $+$ | 16.042432 | 1.149811 | 1.048509 | 3.349274 | 1.236775 |
| $-$ | 12.027060 | 4.313753 | .374407 | .519604 | .007342 |

For clarity, one rational arithmetic recipe for these loose intervals follows. Read all decimals as exact. For each list entry use $\beta=\alpha,\alpha+.86$ and $x=3.88r\cos\beta,\ Y=3.88r\sin\beta$. Start at $x=-4.60$ with $X=Z=\theta=0$. For successive clipped lengths $h$ up to $x$ in the angle cells (first and last continued), put $a=.967 k_j$. Add
$$
 \left((\sin(\theta+ah)-\sin\theta)/a,\,
 (\cos\theta-\cos(\theta+ah))/a\right)
$$
to $(X,Z)$ or $h(\cos\theta,\sin\theta)$ for $a=0$, then increment $\theta$ by $ah$. The starting point amounts to a fixed translation. Use the stated centering and sums. At step $j$ report $C_{jj}$, then subtract $C_{ij} C_{jk}/C_{jj}$ from each $C_{ik}$ for $i,k>j$. Sines and cosines in this recipe may use Taylor sums through degree 60 with symmetric error $7^{61}/61!$ at the argument midpoint plus its interval radius. Argument magnitudes are below 7. The side-line test may square the positive determinants to avoid square roots. These instructions also allow evaluating the table without a quaternion eigensolver.

All pivots are positive, which gives a maximum displacement greater than $2.855$ before smoothing. On a completed smoothing interval the change of turning is exactly zero by the symmetry of the smooth step. On an incomplete one the angle difference is less than $.00002$. There are only 35 intervals of length $.00002$, so displacement of any label at either phase due to the directrix smoothing is at most $35(.00002)^2$. The triangle inequality, uniformly over all rigid transformations, proves the stated bound.

## Closing in the material coordinate

Take $t=\phi-.43$, $c=\cos t$, $d=\sin t$ and $(u,v)=R_{.43}p$. Use the Euclidean metric on the union of this material polygon with $u\bmod 24,\ |v|\le W=.055$. The polygon is contained in one period without self-overlap. It meets both boundary components along intervals by convexity and the presence of the origin in its interior with clearance greater than $W$. Thus the union has annular topology. Corners of the union can be trimmed within the available flat coordinate charts.

On the polygon, and on the part of the strip with $a\le x=cu-dv\le b$ for $a=-4.59,\ b=3.89$, use the new directrix with axial coordinate $y=du+cv$. For every polygon vertex, the range of $x$ lies in $[-4.585,3.882]$ by testing the endpoints of the angular interval and the stationary angles where $y=0$. This suffices by convexity. For the rest of the strip the reference midline interval in the universal cover is $b/c\le s\le 24+a/c$.

Start at the right roll frame, where $X$ is now the position vector and $T,V$ are the two material derivatives at $v=0$. Set $q_0=-\tan t$. Evolve
$$
 X'=T,\quad T'=-kN,\quad V'=-qkN,\quad N'=k(T+qV),\qquad N=-T\times V .
$$
The frame equations preserve all inner products. They hold on the original strip with $q=q_0$ and $k=c^2\lambda\kappa(cs)$, where $\kappa$ is the unscaled smoothed curvature. At the far end require $X$ and the entire frame to equal those at the left roll endpoint $s=a/c$. Frame matching is three scalar equations, for instance vanishing skew part of the relative rotation on the branch with trace greater than $-1$. The frame equations on both sides use the same orientation.

Use the following lengths and controls. In the first length $e=.00072$ taper $k$ from its right endpoint value to zero by the same quintic step with $q=q_0$. Choose 18 pairs of real numbers $(k_j,q_j)$ and set $q_{19}=q_0$ with indices starting at 1. Insert before, between and after the 18 curved portions flat gaps of lengths
$$
 f_j=W\sqrt{.04^2+(q_{j+1}-q_j)^2}+.002,\qquad 0\le j\le18.
$$
On a gap $k=0$ and $q$ interpolates linearly. For each curved portion put
$$
 L=\big(24-(b-a)/c-e-\sum f_j\big)/18,\qquad L>2e.
$$
Use constant $q_j$. Ramp from zero to $k_j L/(L-e)$ in length $e$, keep this value, then ramp down to zero in the last length $e$. Each ramp uses the quintic step, giving integral $L k_j$ over the portion. On the left roll the endpoint curvature vanishes.

Now define the parametrization by
$$
 F(s-q(s)v,v)=X(s)+v(V(s)-q(s)T(s)).
$$
The map $s\mapsto s-q(s)v$ has derivative $h=1-vq'>0$ on each piece because of the gap lengths. It is continuous, strictly increasing, and covers exactly the remaining period between the two slanted interfaces. On the roll this same formula gives $x=cs$, $y=ds+v/c$. Differentiating in $s,v$ and using the frame equations gives $F_u=T,\ F_v=V$ at fixed material coordinates. The normal derivative in these coordinates has matrix
$$
 \frac{k}{h}
 \begin{pmatrix}1&q\\q&q^2\end{pmatrix}
$$
in the basis $T,V$. The second derivatives of $F$ are the negatives of these entries times $N$. Jumps of $q'$ occur only at $k=0$, where both second jets have the same limits. This proves $C^2$ regularity across all joins, including both interfaces. The first fundamental form is exactly $du^2+dv^2$. The maximum absolute curvature on each curved portion is $|k_j|(1+q_j^2)L/(L-e)$.

Continuous choices of the controls satisfying the conditions on a compact time interval give continuity in $C^2$. Indeed the finitely many interval endpoints and both coordinate maps move continuously with uniformly positive one-sided lower derivative bounds. The formulae agree through two jets at each moving interface. For imposing reflection only on the return one can solve for $t\ge0$, put $q_j(-t)=-q_j(t)$ and $k_j(-t)=k_j(t)$, and require all $q_j(0)=0$. Reflection in the axial coordinate with $v\mapsto-v$ then preserves the equations and endpoint matches. The two attached polygonal flaps need not be symmetric.

No claim is made here for the intrinsic metric on either missing complementary disk. In particular even a closed, well separated strip must pass the cross-time path tests for a full closed surface.
