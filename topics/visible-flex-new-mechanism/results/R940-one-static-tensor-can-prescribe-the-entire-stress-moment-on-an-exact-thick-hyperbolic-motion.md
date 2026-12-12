# An exact thick annulus whose stress moments cover a full interval of time

**Proved.** There exists a new exactly isometric motion on the entire [wide hyperbolic belt](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md) of half-width $.425$, with the same metric, reach at least $.29869$ including both edges, initial diameter below $2.978$, and simultaneous marked distance above $.897$ and positive unmarked distance. The inward balls on half-width $.36$ still fit strictly inside radius $1.49$ at the beginning. The new motion also has the following property, using the cofactor tensor density $S_t$ of the [midpoint stress equations](./R940-midpoint-stresses-constrain-every-doubling-and-force-large-inverses-on-smooth-isometric-motions.md).

For every smooth real function $f$ on $[-1/2,1/2]$ there is **one time-independent** symmetric tensor $H$, supported in an arbitrarily thin open neighborhood of the waist, such that
$$
                       \langle S_t,H\rangle=f(t) .             \tag{1}
$$
It can be taken smooth, zero to all orders on the waist, with only its radial-radial component nonzero. For any fixed nonnegative integer $k$ there is also a bounded linear right inverse from $H^{14+3k}$ of the time interval to $C^k$ spatial tensors with the same support property and vanishing jets through order $k$. The motion here has finite differentiability, more than $C^2$. The temporal loss is intentional. This does not invert an arbitrary smooth-in-time family with a fixed finite loss, which would contradict the density-grid mechanism in the midpoint result.

## Genuine waist and fixed-width extension

Write $s=C\phi$, $C=1.0477$, and $r$ for signed meridian distance. Use the exact initial eight entries $A$ of the [waist data](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md#actual-data-and-the-curvature-adjustment) and put
$$
 k_-(s)=\frac{1+\sum_{j=1}^8 A_j\cos(2j s/C)}{C},
 \qquad k_+(s)=k_-(\pi C/2-s).
$$
Use their affine interpolation $(1/2-t)k_-+(1/2+t)k_+$ as a starting curvature law. It has strict bounds $.0763<k<3.285$ from the original waist estimates. Its quarter integral is $\pi/2$. The two end values coincide at $s_0=\pi C/4$. Set $z=s-s_0$ in the first quadrant. On $|z|\le4l$ prescribe instead the periodic profile
$$
    k_-(s_0)+\eta \sum_{n\ge1}n^{-10}\cos(n(2\pi z/l-t)),      \tag{2}
$$
where $l,\eta>0$ are small and fixed. Blend to the starting interpolation by a smooth even cutoff before $|z|=5l$. Restore the integral on the quadrant by adding the required scalar multiple of a fixed smooth function of integral one, even about $s_0$ and supported away from the patch and the quadrant endpoints. Extend by the two planar mirrors. This gives central symmetry and the reversed clock acts by the quarter shift. Positive curvature and the quarter integral give a closed strictly convex waist of the required perimeter via integration of its unit tangent with the standard axis origins.

The perturbation in $C^0$ is $O(l+\eta)$ by equality of the two starting curvatures at $s_0$. Its first time derivative is also $O(l+\eta)$ in spatial supremum since the differentiated series is absolutely convergent. These estimates include the integral restoration. In particular the strict curvature bounds remain valid. The first nonconstant angular harmonic of $Ck$ has derivative close to $-2 A_1<0$ and crosses zero at the middle by symmetry. The initial radius bound $|O_0|<1.421$ of the wide belt persists by continuity of tangent integration, with the subscript here denoting the beginning of the motion. The original initial axial half-chords differ by more than $.8977$ by the two quadrature bounds of the waist data. Thus for sufficiently small perturbation they still differ by more than $.897$, and are exchanged at the end. At nearby interior times the two opposite marked points therefore give the required lower bound. The absolute first harmonic is then strictly different from its initial value. The waist is intrinsically singled out by the length of an essential closed curve on the annulus, so the images are incongruent as in the wide belt proof.

Use exactly $dr^2+\cosh^2(.064 r)\,ds^2$. The [transport construction](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md#a-fixed-material-evolution-for-all-the-times) uses just the preceding two bounds on initial curvature for its magnitude estimates and continuation. For clarity, truncate (2) at finite order with the same smooth transitions and restore the integral for each truncation. For fixed $l,\eta$ these initial curvatures converge in $C^8$ in angle, uniformly in time. The transport estimates there through order eight are uniform, since only derivatives through that order enter and the initial curvatures are bounded below. The first order equations give the corresponding mixed derivatives by induction. Compactness through order seven and uniqueness give the same fixed-width solution for (2), continuous in time. Parameter differentiation through first order follows also by using difference quotients in the diagonal transport system: the differentiated speeds multiply the bounded spatial derivatives of the solution, so the differences of quotients obey a linear sup estimate with vanishing initial and source discrepancies by the convergence in $C^1$. The label changes have positive Jacobian bounded away from zero and preserve this regularity. The clearance and radius arguments of the cited proof depend only on the curvature bounds, strict convexity, the initial radius and the metric, so apply unchanged.

## Exact shifted functions off the initial curve

On a smaller rectangle $|z|<2l$, $|r|<d$, the quantity $S_t^{rr}$ in coordinates $(s,r)$ is a translated periodic function
$$
                S_t^{rr}(s,r)=P(2\pi z/l-t,r),\qquad
                P(x,0)=k_-(s_0)+\eta\sum_{n\ge1}n^{-10}\cos(nx).
                                                               \tag{3}
$$
Use the sign $b=dN\cdot dX$ with outward waist normal. At zero the coordinate density has $S^{rr}=b_{ss}=k$. For positive $r$, uniqueness and finite propagation of the equations with $s$-independent metric give (3) by comparison with the periodic extension of the local data. In detail, in the moving labels of the cited system the speeds are $0,\pm .064/J$, hence in $s$ they are $-u/a$ and $(-u\pm .064 m)/a$, with the cited notation $m=1/k$, $u=h/k$, $a=\cosh(.064r)$. All stay bounded on a short strip. Translation in $s$ amounts to translation of initial labels up to a constant in the normal angle. The characteristic uniqueness estimate restricted to shrinking intervals therefore applies before any signal from the transitions can enter. Take $d$ this small. The periodic profile is even in $x$ by reflection symmetry of its own initial data, and $S^{rr}$ is even in $r$ by the waist reflection. Only the intrinsic frame coefficients enter this statement. The actual position at the start of a patch can depend on all earlier angles.

## A bounded tensor synthesis

Let $p_n(r)$ denote the cosine coefficients of $P$ with $p_0$ the mean. By (3), $p_n(0)=\eta n^{-10}$ for $n\ge1$. The mixed derivative $\partial_x^5\partial_r^2 P$ is bounded. Integration by parts five times, followed by evenness in $r$, gives
$$
                  |p_n(r)-p_n(0)|\le C r^2 n^{-5}.
$$
Choose $d_n=d_0(1+n)^{-3}$ with $d_0<d$ so small that $p_n(r)\ge p_n(0)/2$ for $|r|\le d_n$, for every $n$ including zero. Use even nonnegative smooth functions $\rho_n(r)=d_n^{-1}\rho(r/d_n)$ of integral one, supported where $d_n/3<|r|<2d_n/3$. Set $a_n=\int\rho_n p_n\,dr$. Thus $a_n^{-1}=O((1+n)^{10})$.

Take smooth nonnegative $\psi$ supported in $|z|<2l$ with $\sum_{j\in\mathbb Z}\psi(z+jl)=1$, obtained by dividing a bump positive on $[-l,l]$ by its periodic sum. With $x=2\pi z/l$, take only the $rr$ component of each of the following tensors:
$$
    H_0=\frac{\psi(z)\rho_0(r)}{l a_0},\qquad
    (H_n^c,H_n^s)=\frac{2\psi(z)\rho_n(r)}{l a_n}(\cos nx,\sin nx).
$$
Extend by zero. One can also include the three reflected copies in the other quadrants, dividing all four by four. Orthogonality over one period, exactly realized by the partition, gives the outputs $1,\cos nt,\sin nt$ under (1), respectively. Their tensor $C^k$ norms are at most $C_k(1+n)^{13+3k}$.

Extend $f$ to a $2\pi$-periodic function of the same indicated regularity. For a fixed integer Sobolev order $m$ this can be done linearly by reflecting finitely many rescaled copies at each end with weights $c_j$ solving $\sum_{j=1}^{m}c_j(-j)^b=1$ for $0\le b<m$, then cutting off on a small outer neighborhood. Matching the traces through order $m-1$ gives the bounded extension, first on smooth data, then by density. For smooth data use any smooth extension, for example by attaching the endpoint jets as Taylor monomials with smooth cutoffs of successively smaller support. For the monomial of degree $j\ge1$ choose the width making each norm through $j-1$ below $2^{-j}$ outside the interval. This gives smooth matching by uniform convergence at every fixed derivative order.

Replace each Fourier function of the extension by its displayed tensor. Cauchy–Schwarz and $\sum (1+n)^{-2}<\infty$ give absolute convergence in $C^k$ at $m=14+3k$. All derivatives through that order $k$ vanish on the waist, since every individual tensor is supported away from it. Smooth input with smooth extension gives a single smooth tensor by this same argument at all orders. The width $d_0$ may be reduced as desired. For even or odd $f$ one can average under the material quarter shift with the corresponding sign.

In particular one may choose a fixed smooth $Q$ with $\langle S_t,Q\rangle=t$ and realize any prescribed smooth value of $\langle\partial_t S_t,H\rangle$ by taking a primitive in (1). These are full time-interval scalar equations using genuine smooth material tensors, with no line measures at the waist. They are still valid on any extension agreeing on the support of the tensors. They do not assert that $g+H$ is induced by some closed extension, or that the complementary equations of an isometry solve have bounded inverses. The estimates do not supply a smooth clock of arbitrary differentiability for the constructed positions.