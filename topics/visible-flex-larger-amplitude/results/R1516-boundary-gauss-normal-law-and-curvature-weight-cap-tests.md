# R1516 — The complete normal-height law of a positive-curvature cap is constrained by its true boundary

**Exact necessary identities; numerical diagnostic applications.** None of the sampled OSC cap tests below is asserted to be a directed exclusion of its complete metric. A successful new physical input must still solve all three metric equations, spatial closure, the poles, and the global tube.

## 1. A Stokes formula with no Gauss-map injectivity assumption

Let $S$ be a compact oriented $C^2$ immersed surface disk with smooth boundary, first form $g$, Gaussian curvature $K$, oriented unit normal $n$, and area measure $dA$. Choose any fixed unit vector $e$. On the unit sphere write $z=n\cdot e$ and let $\phi$ be longitude about that axis. With the outward sphere orientation, the area form is $d\Omega=d\phi\wedge dz$.

For a smooth real function $f$ on $[-1,1]$, put

$$
m=\frac12\int_{-1}^1 f(t)\,dt,\qquad
a(z)=\int_z^1(f(t)-m)\,dt .
$$

Both endpoint values of $a$ vanish. The one-form $a(z)d\phi$ is globally smooth on the sphere: in oriented Cartesian coordinates perpendicular to $e$ it is

$$
\frac{a(z)}{1-z^2}(n_1\,dn_2-n_2\,dn_1),
$$

and the quotient has smooth removable endpoint values. Direct differentiation gives
$d(a(z)d\phi)=(f(z)-m)d\Omega$. Pull back by the actual Gauss map, using $n^*d\Omega=K\,dA$, and apply Stokes:

$$
\boxed{\int_S f(n\cdot e)K\,dA
=m\int_S K\,dA+\int_{\partial S}a(n\cdot e)\,d\phi .}
$$

This is a global differential-form identity. Longitude need not be monotone along the boundary, and the Gauss map need not be one-to-one or contained in a hemisphere. Smooth approximation in position two-jets proves the same formula at $C^2$ regularity; the continuous curvature integrals and the $C^1$ normal boundary integrals converge. No approximation of a solution of the metric equation is involved in this regularity step.

For a slab indicator $f=1_{[\ell,u]}$, the primitive is explicitly

$$
a(z)=|[z,1]\cap[\ell,u]|-\frac{u-\ell}{2}(1-z).
$$

One may use bounded smooth approximations. If $K>0$, the Gauss map is a local diffeomorphism; the inverse image of each horizontal sphere level has zero measure for $K\,dA$, including a sphere pole. Thus the approximation limit gives the exact mass of every such slab, with the boundary integral interpreted through this Lipschitz primitive. In particular, the boundary normal curve and the intrinsic total curvature determine the entire distribution of $n\cdot e$ under the positive measure $\mu=K\,dA$.

## 2. Curvature weights and a necessary projected-area interval

Assume now $K>0$ and let $M=\mu(S)$. Under that same measure, the distribution of $w=1/K$ is determined by the intrinsic metric. The actual projected area is

$$
V_0\cdot e=\int_S (n\cdot e)w\,d\mu,\qquad
V_0=\frac12\int_{\partial S}X\times dX.
$$

Let $z^\uparrow,w^\uparrow$ be increasing quantile functions on $[0,M]$, and set $w^\downarrow(s)=w^\uparrow(M-s)$. Then every filling with the stated metric and physical boundary must satisfy

$$
\int_0^M z^\uparrow(s)w^\downarrow(s)\,ds
\ \leq V_0\cdot e\ \leq
\int_0^M z^\uparrow(s)w^\uparrow(s)\,ds.
$$

For completeness, shift $z$ by one to make both factors nonnegative and apply their layer-cake representations. The measure of the intersection of two upper-level sets, of respective measures $a,b$, lies between $\max(0,a+b-M)$ and $\min(a,b)$. Integration in both level parameters yields these two bounds. The opposite and identical quantile arrangements attain those extremal intersection laws. Subtracting the fixed integral of $w$ restores $z$. This is a necessary correlation bound, not a prescription for an actual Gauss map or an isometric immersion.

No global Gauss single-sheet property is used. In particular, a nonmonotone boundary longitude cannot justify replacing the full Stokes mass by a single upper-hemisphere graph. The original simple graph diagnostics are retained below but are distinct from this general identity.

## 3. A simpler vector test that permits either sign of curvature

For an arbitrary signed $K$, a second Stokes identity gives

$$
V_2=\frac12\int_{\partial S}n\times dn
=\int_S K n\,dA.
$$

Consequently, for every real number $t$,

$$
\boxed{|V_0-tV_2|\leq\int_S |1-tK|\,dA.}
$$

Indeed $V_0-tV_2=\int_S(1-tK)n\,dA$ and $|n|=1$. This test requires no positivity, convexity, hemisphere condition or Gauss injectivity. In a general orthogonal chart $g=A(x,q)^2dx^2+r(x,q)^2dq^2$, its intrinsic integration measure is $Ar\,dx\,dq$, not $r\,dx\,dq$ unless $A=1$. These identities remain only necessary filling conditions.

## 4. What the four original OSC diagnostic returns establish

The exact original 16,979-byte package b3c6d762c75a1dfe7d16c80b99951f2462dd2e94 contains the proof, two literal Python entry points and all four original returns. The physical input is the old OSC word $(.22,0,.065)$ at upper and lower states $h=0,.5,1$. After the stated reflection of the lower piece, each physical boundary is evaluated in its actual native $q$ order.

The two independent resolutions are $(128,280,600,500)$ and $(256,560,1200,1000)$ for angular count, hard propagation count, intrinsic radial count and normal-height count. The first two returns use a monotone-longitude graph diagnostic. The latter two evaluate the general Stokes bins and the signed-curvature vector inequality. Lower and upper bin endpoints enclose the normal-height bin uncertainty; the code separately reports mass clipping and quadrature discrepancies.

The general diagnostic has negative projected-area slacks at several of the six mouths, and the vector condition also has positive numerical deficits. These observations motivated changing the actual common cap metric and lapse. They are not strict global exclusions: the spatial/Frenet propagation, curvature sampling, quadrature and bin masses have not all been supplied with directed continuous error bounds. A later changed lapse is a different input, not refinement of this one.

All original values, including the earlier graph-only outputs, clipping diagnostics and coarse results, remain in the package. Neither a sufficient filling theorem nor a new whole closed movie is claimed. The two original source parent packages are retained in full. A source-only assembler verifies their byte identities and extracts the six actual modules required by both entry points; it performs zero scientific executions. Only Python standard libraries, NumPy and SciPy remain external runtime dependencies. No original numerical budget is rerun for this publication.
