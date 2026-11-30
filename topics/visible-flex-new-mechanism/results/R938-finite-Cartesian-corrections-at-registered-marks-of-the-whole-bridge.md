# Finite Cartesian corrections at registered marks of the pose-blended R924 bridge

Use the same measured 32-coordinate raw ray, both analytic Enneper open collars, fixed metric $ds^2+D(s)^2d\phi^2$, and registered Cartesian bridge $Y$ from the angular-connection calculation. The actual input retains the 36 scalar pose-blend coefficients. They are supplemented by 24 independent Cartesian coefficients. The other two shoulders, marked hard pieces, moving amplitudes and insertion remain free in the complete shell solve as before.

## Finite correction at a movable mark

Write $\epsilon=1/2048,\ L=47/40,\ h=L-2\epsilon$, and $x=(s-\epsilon)/h$ clipped to $[0,1]$. The bump $b=64x^3(1-x)^3$ vanishes together with its first two derivatives on both hard collars. Choose any interior mark $m=(s_0,\phi_0)$ with $0<x_0<1$, and let $D_0=D(s_0)$, $b_0=b(x_0)>0$. For arbitrary Cartesian vectors $A,B$ use
$$
 W(s,\phi)=b(x)\{A(x-x_0)+B\sin(\phi-\phi_0)\}.
$$
This single smooth periodic change fixes $Y(m)$; the extended field is $C^2$ on both closed collars and is identically zero there. Its normalized differential at $m$ is exactly
$$
 [W_s,W_\phi/D_0]=[b_0 A/h,\ b_0 B/D_0].
$$
Thus every desired finite change of both registered columns can be prescribed there, including column directions transverse to the scalar right-pose correction. No linearization in the amplitude was used.

Suppose the true $3\times2$ differential $J=[Y_s,Y_\phi/D_0]$ has rank two. Write its thin singular value decomposition as $U\Sigma V^T$. The nearest orthonormal two-frame is $J_*=UV^T$: expanding the squared Frobenius distance reduces it to maximizing $\operatorname{tr}(\Sigma U^T Z V)$ over frames $Z$, and each diagonal entry of the contraction $U^TZV$ is at most one. Prescribe $J_*-J$ in the last display. At amplitude one the new first fundamental form at $m$ is exactly the fixed target. At every amplitude $t\in[0,1]$ the two singular values are $(1-t)\sigma_i+t$. If the initial spectral Gram error is positive it is strictly reduced for each $t>0$. A sufficiently small positive step preserves immersion on any compact originally regular region, by uniform continuity of the first differential and its minimum singular value. Curvature, self-contact, and global Gram can change elsewhere for arbitrarily small steps. They are measured independently before accepting a whole-shell state.

For an existing coefficient box, the exact step above may lie outside the box. Along the chosen ray use the minimum of one, its actual one-sided coefficient slack divided by the magnitude of each nonzero outward increment, and the requested trust radius divided by the maximum increment. The resulting scale can be zero at a box face. This is a genuine limit of that trial. No positive feasible scale or global descent is inferred solely from the one-point construction.

## Representation and two-mark measurements

The implemented 24 new directions are the Cartesian basis vectors times
$$
 .22\, b(x)\,(1,\ 2x-1)\otimes(1,\cos\phi,\sin\phi,\cos2\phi).
$$
They contain every $W$ above. Physical first and second derivatives follow by differentiating these tensor products. For example $b_s=192u^2(1-2x)/h$, $b_{ss}=384[u(1-2x)^2-u^2]/h^2$ with $u=x(1-x)$. The six Cartesian material/radial derivatives are added to the exact same represented pose-blended world. A change of material time multiplies $Y_s$ by $s_t$, $Y_{s\phi}$ by $s_t$, and changes $Y_{ss}$ to $s_t^2Y_{ss}+s_{tt}Y_s$.

One can stack the two measured first-jet evaluation matrices for independently selected marks, along with zero displacement rows at both marks. A finite least-squares solve gives a simultaneous correction if its residual vanishes. Distinct marks do not by themselves imply full row rank. The calculation records all singular values, rank, residual, pre- and post-step local strains, both ordered ball signs and actual independent meshes. The construction otherwise guarantees only the individually chosen mark. The coupled search includes the scalar weights and Cartesian fields together; the unchanged R924 target is re-read on the full material. Full-shell acceptance requires the genuine four model/mesh comparisons. No continuous shell qualification follows from a sampled exact mark.
