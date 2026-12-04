# The two hard rims constrain every registered meridian

Let an oriented $C^2$ immersion of a closed spherical carrier contain the regular material annulus $0\le s\le L$ with the prescribed metric $ds^2+p(s)^2du^2$, $p>0$ and $p\in C^2$. The endpoint curves $Q_i(u)$, their meridian tangents $T_i(u)$ and their consistently chosen normals are given with the **same material labels**. Write $e=X_u/p$, $T=X_s$, $N=e\times T$ and $F=(e,T,N)\in SO(3)$. Use $II(V,W)=\langle D_V W,N\rangle$, and write the components of $II$ in $(e,T)$ as $\ell,m,n$. Fix $B>0$ satisfying $\|II\|_{\rm op}\le B$ and put $K=-p''/p$.

On each component of $K>0$ choose the sign $\sigma$ of the definite second form using a registered nonzero meridian curvature, or retain both signs until the boundary data select one. A component has one sign on its entire connected latitude band. The candidate is excluded immediately if $|K|>B^2$ or if its registered signs disagree at a positive-curvature latitude. Define
$$
(h,d)=
\begin{cases}
(\sigma(B+K/B)/2,(B-K/B)/2),&K>0,\\
(0,B),&K\le0.
\end{cases}
$$
The eigenvalues on a definite band have absolute values in $[K/B,B]$. Hence $(n-h)^2+m^2\le d^2$. This inequality also holds where $K\le0$, by the full operator bound. The following construction works for any measurable choice $h,d$ for which that disk containment holds at every longitude. If signs are unknown the **same** choice must serve every $u$.

### One planar reference and two endpoint quantities

Let $e_1,e_2,e_3$ be the coordinate vectors in the moving frame. Let $R(s)$ be the right-handed rotation about $e_1$ through $\int_0^s h(t)\,dt$ and set
$$
P(s)=\int_0^s R(t)e_2\,dt,\qquad W=\int_0^L d(t)\,dt.
$$
Both quantities use only the candidate metric, signs and curvature budget. For each longitude set $G_0=F(0,u)$, $G_L=F(L,u)R(L)^T$ and
$$
A=G_L-G_0,\qquad C=Q_L-Q_0-G_L P(L).
$$
When $W>0$ write $\bar P=W^{-1}\int_0^L d(s)P(s)\,ds$ and $V=W^{-1}\int_0^L d(s)|P(s)-\bar P|^2\,ds$. Every realized meridian satisfies
$$
\boxed{\quad
\left\|\left[A,\frac{C+A\bar P}{\sqrt V}\right]\right\|_{\rm op}\le W.
\quad} \tag{1}
$$
At $W=0$ the required equalities are $A=0$ and $C=0$. Independently $|Q_L-Q_0|\le L$ at every longitude. All these endpoint tests apply after any rigid pose of a donor using its transformed positions, tangents and normals.

To prove (1), use $\nabla_T e=\nabla_T T=0$, which holds in this metric in the sense needed for the $C^1$ orthonormal frame. Thus $F'=F[(n,-m,0)]_\times$. For $G=FR^T$,
$$
G'=F[(n-h,-m,0)]_\times R^T,\qquad \|G'\|_{\rm op}\le d,\qquad Q'=G P'.
$$
Integration by parts gives $A=\int G'$ and $C=-\int G'P$. For $x\in\mathbb R^3$ and $y\in\mathbb R$,
$$
|Ax+yC|\le \int_0^L d(s)|x-yP(s)|\,ds
\le W\sqrt{|x-y\bar P|^2+y^2 V}.
$$
Changing variables in this last inequality gives (1). The first integral also provides directional tests before the final Cauchy–Schwarz bound. If $W>0$, then $V>0$. In fact $P'=R e_2$ is continuous and has unit length, so $P$ is locally injective. A fixed value's preimage on the compact interval is finite and carries zero $d(s)\,ds$ mass. The proof allows jumps in $h$ at a curvature sign change and uses absolutely continuous $R$ and $G$.

### The same choice of lifted endpoint sign on the whole rim

The body angular speed of $G$ has Euclidean norm at most $d$. Thus the ordinary rotation distance from $G_0$ to $G_L$ is at most $W$. There is a stronger condition when both rims are registered as continuous loops. Over $0\le u\le2\pi$ select continuous quaternion lifts $a(u)$ of $F(0,u)$ and $b(u)$ of $F(L,u)R(L)^T$, using any initial branch for either lift. There must be **one** $\epsilon\in\{-1,1\}$ such that at every longitude
$$
2\arccos\big(\epsilon\,a(u)\mathbin{\cdot} b(u)\big)\le W. \tag{2}
$$
Indeed the path strip $G(s,u)$ lifts on the rectangle with the initial edge lift $a$. Its terminal edge differs from $b$ by a continuous sign, hence a constant. The norm of the lifted velocity on the unit quaternion sphere is half the angular speed. This proves (2), which is vacuous for $W\ge2\pi$. If either edge has a nontrivial frame winding around its closed latitude, the other edge must have the same winding by the annulus homotopy; both chosen lifts then change sign after one circuit. Their scalar product is periodic. A known lift on one actual meridian can determine $\epsilon$. Without it, both possible global signs must be tested. Taking an absolute scalar product separately at each longitude would discard this coupling.

These conditions pair the two **ends of each meridian**, in addition to pairing two meridians at each fixed latitude as in [the quarter-frame and world-displacement bound](R938-one-spatial-rotation-error-pays-the-entire-quarter-frame-and-the-world-displacement-of-the-same-latitude.md). They are necessary endpoint conditions. Finite donor coefficients, quadrature and material labels require their own error bounds for a directed exclusion. Passing the endpoint conditions supplies neither an interpolating immersion nor its normal tube.
