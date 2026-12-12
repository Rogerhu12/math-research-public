# R2882. Sharp reach under normal-sphere corrections and convex timewise tests on R2151

**A sharp tube bound.** Let $F$ be a closed connected $C^2$ embedded surface in three-space with outward normal $n$ and reach at least $R$. For $h\in C^2(S^2)$ put
$$
 A(u)=h(u)u+\nabla h(u),\qquad Q(u)=\nabla^2 h(u)+h(u)I,\qquad H=\sup\|Q\|_{\rm op}<R .
$$
Then $Z=F+A(n)$ is a $C^1$ embedding with the **same normal field and reach at least $R-H$**. Inward constant offset of a sphere gives equality. With $S=-dn$ on the physical tangent plane,
$$
 dZ=(I-Q(n)S)dF .
$$
Indeed differentiating on the round sphere cancels the radial terms and gives $dA=Q$.

For a unit vector $v$ follow the shortest spherical arc from $v$ to $u$ of length $\theta$. The tangent projection of $v$ at distance $s$ has norm $\sin s$, hence
$$
 |v\cdot A(u)-h(v)|\le H(1-v\cdot u).
$$
Applying this twice, with opposite signs, gives $|\pm(A(u)-A(w))+H(u+w)|\le2H$ by taking the supremum over $v$. Squaring and averaging yields the exact chord estimate $|A(u)-A(w)|\le H|u-w|$.

The normal segments of length less than $R$ project to their base points. To see this, map the open distance tube to the product of the surface and $(-R,R)$ by nearest label and signed normal parameter. This continuous injection has open image by invariance of domain and relatively closed image by continuity of distance and unique projection. Hence the two open tangent balls of radius $R$ are on opposite sides. The inner ball at $x$ misses the outer one at $y$ and conversely. Squaring and adding the center separation inequalities gives $R|n_x-n_y|\le |x-y|$, also bounding $\|S\|$ by $1/R$.

For $|s|<R-H$ the surface $Z_s=Z+s n$ therefore has every chord bounded below by the original chord times $1-(H+|s|)/R$. The differential formula gives an immersion and the outward normal stays $n$ by the embedded linear homotopy. Distinct levels are disjoint. Indeed at every crossing of a fixed world point the local normal speed is one. By the inverse function theorem the crossing is isolated and goes from exterior to interior. On any compact parameter subinterval there are only finitely many crossings. Between them inside status is constant, for instance by the degree of the radial projection about that point. Thus there is at most one. Normal coordinates are injective, proving the reach bound since every nearest point gives a normal representation.

**Convex correction tests for the actual R2151 input.** Keep the exact original $F_t,g$ and let $\tau=10^{-11}$. Optionally fix any spatially $C^2$ diffeomorphisms $\phi_t$ continuous in that topology, starting at identity, with $\sup_p|F_1(\phi_1(p))-F_1(p)|<.0019$. The identity suffices to state the test. For a $g$-unit direction $\xi$ set
$$
 v=d(F_t\circ\phi_t)\xi,\qquad w=(I-Q(n)S)v
$$
using $n,S$ at the relabelled point. Fix a continuous world vector field $c$ on this unit bundle over time, for example $c=v$. It suffices for the full geometry and tolerance that **at each time independently** there be a scalar $h$ as above with
$$
 H<.00014,\qquad
 2c\cdot w-|c|^2>1-\tau,\qquad |w|^2<1+\tau
$$
everywhere, taking $h=0$ at zero. These are convex conditions. The lower constraint follows as a sufficient test by adding $|w-c|^2$. For any fixed strictly feasible continuous family of corrections a suitable center always exists by taking $c$ equal to its corrected derivative.

The inequalities persist on a time neighborhood by compactness. Use finitely many such neighborhoods and a continuous subordinate partition, using only the zero correction near zero. Combine the **functions** $h$ by this partition. The inequalities hold with uniform slack by convexity and compactness. Translations let us set $A(u_*)=0$ at one fixed unit normal, by subtracting a linear spherical harmonic without changing $Q$. The position cost is below $.00028$ by the chord estimate.

For spatial $C^2$ regularity, approximate the finitely many spherical functions smoothly in $C^2$, retaining the zero one. Smooth the original maps spatially in fixed material charts by a partition of unity, uniformly in $C^2$ by compactness of the time family. Blend back to the exact original on a smaller initial time neighborhood, completing this blend where the correction is still zero. Thus the composed corrected movies are continuous in spatial $C^2$, with the exact initial map. For any fixed $\rho<.3308$ the original normal maps on the closed parameter tube of radius $\rho$ are embeddings with nonsingular differential by R2245 and the argument above. This remains true uniformly for sufficiently small $C^2$ changes, by openness of compact embeddings in $C^1$ and compactness in time. Hence the smoothed base has reach at least $\rho$. Take $\rho=.330799$. After correction the reach is above $.330659>.1D_0$. The derivative tests persist by uniform convergence of the two base jets. R2151 and R2194 give $D_0<3.30655$. The material displacement exceeds $.6636545-.0019-.00028-o(1)>.6614>.2D_0$, and the image displacement exceeds $.0653545-.00028-o(1)>.06507$, since relabelling preserves the image.

This supplies a geometric allowance and a sufficient system of pointwise-in-time problems. Feasibility, computed refinement and mesh export for such a new motion remain open.
