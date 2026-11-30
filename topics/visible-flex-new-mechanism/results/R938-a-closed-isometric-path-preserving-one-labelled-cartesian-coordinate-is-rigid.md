# A closed isometric surface cannot bend continuously while one labelled Cartesian coordinate stays fixed

Let $M$ be a connected compact surface without boundary. Let $F_t:M\to\mathbb R^3$ be $C^2$ immersions with the same first fundamental form $g$, starting at $F_0$, with $t\mapsto dF_t$ continuous. Suppose a fixed unit vector $v$ satisfies
$$
v\cdot F_t(p)=v\cdot F_0(p)=h(p)
$$
for every material point and every time. Then for each $t$ there is a global rigid motion carrying $F_0$ to $F_t$ at every label. Its rotation fixes $v$ and its translation is perpendicular to $v$. No convexity, nonzero Gauss curvature, injectivity or preferred surface topology is required.

Identify the oriented plane perpendicular to $v$ with $\mathbb C$, and write $W_t$ for the projection of $F_t$ to that plane. At each point the real Gram forms of $dW_t$ and $dW_0$ agree because both equal $g-dh^2$. Their common rank is at least one by immersion. Where it is two, the planar isometry relating the differentials preserves orientation: its determinant cannot change sign along the path, since the rank at this material point is independent of time. Where it is one, there is a unique **rotation** matching the two differentials, since they have the same kernel and the same length on a nonkernel vector. At fixed $t$ this gives
$$
dW_t=\zeta\,dW_0,\qquad |\zeta|=1 .
$$
The coefficient $\zeta$ is a globally defined $C^1$ function. Locally choose a smooth tangent field $V$ with $dW_0(V)\ne0$ and take the complex quotient $dW_t(V)/dW_0(V)$.

Exterior differentiation gives $d\zeta\wedge dW_0=0$. On the open subset $U=\{d\zeta\ne0\}$ choose a local real argument for $\zeta$. Its differential is a nonzero real form and both real components of $dW_0$ are proportional to it. Thus $dW_0$ has rank one throughout $U$. The constant rank theorem makes its local image a regular planar arc $\gamma(s)$, parametrized by planar arclength. On $\ker dW_0$ the differential $dh$ cannot vanish by immersion. Consequently $(s,h)$ are local coordinates, in which
$$
F_0=(\gamma(s),h),\qquad g=ds^2+dh^2,\qquad W_t=\Gamma(s).
$$
The last identity follows from $dW_t=\zeta\,dW_0$ on the $h$ direction. Hence $\zeta=\Gamma'(s)/\gamma'(s)$ and the positive number $|d\zeta|_g$ is locally constant along any vertical coordinate line inside $U$.

The $C^1$ tangent vector field $\nabla_g h$ is complete on compact $M$. Start one of its integral curves at any putative point of $U$. On the whole connected time interval spent in $U$, the product coordinates show that $|d\zeta|_g$ stays equal to its strictly positive initial value and $h$ increases at unit speed. A finite endpoint of that interval would still lie in $U$ by continuity of $|d\zeta|_g$. The interval extends forever, contradicting boundedness of $h$. Therefore $U$ is empty. On connected $M$, $\zeta$ is a constant unit complex number and $W_t=\zeta W_0+b$. Together with the fixed $h$, this is the claimed rigid motion.

More generally a common time-dependent rigid alignment can be made **before** the hypothesis, provided the aligned path and its differentials are continuous. Any nontrivial exact family in the labelled quotient must then change all three Cartesian coordinates after every such global choice of a fixed coordinate. The argument does not exclude a single fixed-height correction of an intermediate strained shape, different height directions on different material subsets, or approximate solutions with nonzero metric error. For the [weakly bent sphere](R938-a-weak-initial-bend-with-one-direction-of-strain-on-the-complete-turned-back-sphere.md), a shape of the form $(X_1(u,h),y,X_3(u,h))$ keeps the old $y$ label. The complete spatial search must permit material motion in that direction as well as in the generating plane.

## A curvature-bounded approximate path on an embedded initial surface

Suppose now that $M$ is orientable, $F_0$ is an embedding, $g=F_0^*e$, and the positive numbers $\tau$ and $m$ are fixed. Consider $C^2$ paths which start at $F_0$, hold the above single coordinate at every label, have both principal curvatures of magnitude at most $1/\tau$ at every time, and at some time have labelled uniform displacement at least $m$ after **every** ambient rigid alignment. Then their uniform relative Gram errors, taken over the whole path, have a strictly positive infimum. This qualitative assertion gives no numerical lower bound at $10^{-6}$. A uniform positive reach is sufficient for the curvature hypothesis.

First consider a $C^{1,1}$ isometric endpoint $F$ for which the orientation of the two-dimensional projected differential agrees with the initial orientation wherever its rank is two. As above $dW=\zeta dW_0$; the local quotient shows $\zeta$ is Lipschitz. The real form $\lambda=\operatorname{Im}(\bar\zeta\,d\zeta)$ is locally the weak differential of a Lipschitz argument and is therefore weakly closed. The product rule gives $\lambda\wedge dW_0=0$ almost everywhere. Give $M$ either orientation. For any compactly supported smooth $\varphi$ on ambient space, closedness and Stokes give
$$
0=\int_M d(\varphi\circ F_0)\wedge\lambda
  =\int_M (\partial_v\varphi)(F_0)\,dh\wedge\lambda .
$$
The weak identity also allows these $C^1$ test functions by smoothing in charts. The finite signed measure $\mu=(F_0)_*(dh\wedge\lambda)$ is compactly supported and has distributional derivative zero in direction $v$. It vanishes: for any smooth compact test function, take its antiderivative along $v$ and multiply by a smooth compact cutoff equal to one on a neighborhood of the supports under consideration. The directional derivative on the support of $\mu$ is the original test function. Since $F_0$ is an embedding, pullback by its inverse on its compact image gives $dh\wedge\lambda=0$. The two horizontal coordinate differentials and $dh$ span every cotangent space by immersion. Hence $\lambda=0$ almost everywhere, and the Lipschitz unit function $\zeta$ is constant on connected $M$. This proof does not require any bound on the number of regular projection components.

For contradiction take paths with uniform Gram errors tending to zero and select a macroscopic-displacement time on each. Translate in the horizontal plane to fix a reference point. The selected positions $F_j$ are equi-Lipschitz from the metric bound. The Weingarten formula and the curvature cap likewise bound the material derivatives of the oriented normals $N_j$. Take uniform limits $F,N$ on the compact surface. The local oriented area vectors converge uniformly to $\sqrt{\det g}\,N$. The corresponding two-by-two minors converge distributionally to the minors of $dF$, by writing each minor as a divergence using uniform position convergence and bounded first derivatives. The limiting two singular values relative to $g$ are at most one, by the weak gradient bound, and their product is one. Thus $F$ is exactly isometric almost everywhere.

For clarity, the local compactness argument of [R915, section 3](R915-a-height-index-obstruction-for-the-entire-R910-cone-family.md) applies also in general positively oriented coordinates. There
$$
\sqrt{\det g}\,g^{1j}F_j=F_2\times N,\qquad
\sqrt{\det g}\,g^{2j}F_j=N\times F_1
$$
with subscripts now denoting coordinate derivatives of the limit. Taking divergence cancels the mixed derivatives, leaving $F_2\times N_1+N_2\times F_1$ in $L^\infty$. The identity follows in distributions by the product rule for Lipschitz $N$ and approximation of $F$. Local uniformly elliptic regularity for the $C^1$ metric coefficients gives $F\in W^{2,p}_{\rm loc}$ for finite $p$. Differentiating the metric and orthogonality then gives the tangential part of each second derivative as the Christoffel combination and its normal component as $-F_i\cdot N_j$. Both are bounded. Thus $F$ has a $C^{1,1}$ representative.

At any point where the initial horizontal projection has rank two, $g-dh^2$ is strictly positive definite. Because the vertical coordinate is held exactly and the metric error is uniformly small on the **entire path**, the horizontal differential there remains nonsingular at every time for sufficiently large $j$. Its determinant keeps its initial sign. Uniform convergence of oriented area vectors passes this sign to the limit, which has the same strictly positive determinant magnitude. The preceding measure argument makes the selected limit a rigid image of $F_0$. Uniform position convergence contradicts the prescribed labelled displacement after this very alignment (including the translations used for compactness). This proves the gap. There is no bound here on paths which release this coordinate.
