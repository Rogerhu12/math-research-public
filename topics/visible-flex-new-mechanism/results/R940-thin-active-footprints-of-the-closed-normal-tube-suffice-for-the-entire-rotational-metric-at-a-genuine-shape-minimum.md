# Thin active footprints of the closed normal tube suffice at a genuine shape minimum

Let $F:M\to\mathbb R^3$ be a $C^2$ embedding of a closed oriented smooth surface with $\operatorname{reach}F(M)\ge r>0$ and $\operatorname{diam}F(M)\le d$. Suppose a material circle action $R_\theta$ and a union of invariant hard regions are fixed. The induced metric $G=dF^\top dF$ is already invariant on the whole hard regions. The target here is a single closed carrier with invariant metric. In the seated construction its material action must agree with the prescribed unit clock on the open cylinder. The moving rigid panel, simultaneous macroscopic displacement and thickness of the resulting family retain their own hypotheses.

## Active pairs on a compact space

Replace the diagonal of $M\times M$ with the unit tangent directions of a smooth auxiliary metric. This gives a compact pair space. For distinct points let $D=F(q)-F(p)$ and use both signs in

$$
b_\pm(p,q)=1\mp \frac{2rN(p)\cdot D}{|D|^2}.
$$

Their limits at a diagonal direction $v$ are $1\mp r\,II_p(v,v)/G_p(v,v)$, with $II=N\cdot d^2F$. Taylor's formula with the uniform modulus of continuity of the second derivatives gives a continuous extension. Small $C^2$ changes of an immersion change the extended functions uniformly. This follows in each of finitely many charts by factoring one chord length out of each first difference and two out of the normal remainder; the positive lower bound for the tangent singular values controls the denominator. On the complement of a diagonal neighborhood the original chord length is uniformly positive. The two inequalities $b_\pm\ge0$ are the standard two-point characterization of reach for closed smooth embedded surfaces.

Let $Z$ be the union of the projections of **both feet** of every zero of either function and every pair at distance $d$. A diagonal zero projects to its one base point. The set $Z$ is compact. Every sufficiently small $C^2$ change supported in a compact set disjoint from $Z$ preserves these same non-strict radius and diameter bounds. Indeed, the pairs with either foot in that support are compact and all their inequalities have a positive minimum before the change. The other pairs are unchanged. Embeddedness also persists in a small $C^1$ neighborhood of a compact embedding. This proves local admissibility even when the global minimum of a focal or rolling inequality is exactly zero.

For a static change used at many times, take the projections over **all** relevant times and pairs first. Sweeping a thin set through time can fill an open region. A uniformly separated protected panel allows its inactive pairs to be omitted after that separation has been proved. Other constraints, including macroscopic constraints which are saturated, need the same admissibility check.

## Geometric interpretation of an open active footprint

The focal footprints satisfy $\det(I\mp r S)=0$ for one sign, where $S=-dN$ in tangent coordinates. Consider an off-diagonal zero. The center $C=F(p)\pm rN(p)$ is at distance $r$ from both feet. All surface points lie outside its open ball, so the radius vector at $q$ is normal there too. Thus either foot can serve as the first foot with the appropriate sign. Differentiation of the nonnegative slack $|D|^2\mp2rN(p)\cdot D$ at a minimum gives $(dF\pm r\,dN)_p^\top D=0$. At a foot with invertible offset differential this forces $D$ normal to the original surface. Its length is then $2r$. A foot that has no focal zero at either sign and has an active partner must therefore have $F(p)+2rN(p)$ or $F(p)-2rN(p)$ on the same surface. At that partner the normal line agrees with the first normal line. At a diameter pair the chord is likewise normal at both ends and has length $d$.

These are closed sets of candidate footprints: the two focal determinant zero sets and the sets $F(p)\pm L N(p)\in F(M)$ for $L=2r,d$. The latter sets may include inactive pairs. If they all have empty interior in the soft region, their finite union is nowhere dense there. In particular, an open active footprint entails, on a smaller open set, a focal identity for one fixed sign or a fixed signed normal offset which meets a second sheet. When the differential of that normal offset is nonsingular, its restriction to a sufficiently small open patch parametrizes an open piece of the second sheet. The closed-set test itself also covers singular offsets. No near-contact sampled on a finite grid decides an identity on an open set.

## The static full-tensor consequence

Let $d\mu$ be a positive smooth circle-invariant measure and let

$$
\mathcal E(F)=\inf_{R_\theta^*h=h}\frac12\int_M
 \operatorname{tr}\!\left[\log^2(h^{-1/2}Gh^{-1/2})\right]\,d\mu .
$$

The square root notation denotes the coordinate-independent affine-invariant squared distance for positive tensors. A minimizing continuous invariant $h$ exists: at each point take the affine-invariant Fréchet mean of the circle of pulled-back tensors $R_\theta^*G$. The positive cone is complete with nonpositive sectional curvature in this metric, so the strictly convex squared-distance average has a unique minimizer. The circle data are continuous, stay in a compact positive set in local frames and depend continuously on the base point. Compactness and uniqueness give continuity of the mean. Change of frame and circle reindexing give equivariance, including at each fixed pole. On an invariant hard region the mean equals its prescribed metric.

Suppose $F$ is a genuine $C^2$ local minimum for this reduced energy, all sufficiently small two-sided physical changes with compact support off the active and hard sets are admissible, and $Z$ is nowhere dense in the open soft region. Freeze the minimizing $h$ at this $F$. Every nearby admissible physical change also has energy at least the present value when tested against this fixed $h$, because the reduced energy is a lower bound on its fixed-$h$ value. Write $S$ for the continuous derivative of the fixed-$h$ integrand with respect to $G$. It is positive semidefinite on the free soft region. Here is the physical test: for a chosen covector $\xi$ and smooth cutoff $\chi$ in a free chart take $\chi\sin(k\xi\cdot x)/k$ times a smooth vector field approximating $N$ there in $C^1$ to $o(1/k)$. For fixed $k$ both signs of sufficiently small amplitude are admissible. The first derivative of $G$ is uniformly $O(1/k)$, whereas the quadratic coefficient converges weakly to $\chi^2\xi\otimes\xi/2$ as $k\to\infty$. The smooth fixed-$h$ integrand has bounded second derivative on the local compact positive tensor interval. Adding the second variations of the two signs therefore yields $\int\chi^2 S:(\xi\otimes\xi)\,d\mu\ge0$. Localizing gives the assertion, with continuity extending it over the thin active footprints. On the hard region $S=0$.

Finally $S:G=\log(\det G/\det h)$ for the displayed normalization. Scaling the unconstrained orbit mean by a common positive constant is an admissible comparison in its defining minimization, so $\int_M S:G\,d\mu=0$. The positive definiteness of $G$ implies $S=0$ everywhere. In the $h$ frame the derivative has eigenvalues $\log(\lambda)/\lambda$, whence $G=h$. One can likewise minimize with the hard metric locked and use invariant scale variations in the soft orbit region.

This gives a precise alternative to an everywhere strict geometric margin at a local shape minimum. The existence of such a minimum in the full physical $C^2$ class remains open. A Hessian budget active on the soft region can block these variations, a $C^{1,1}$ subsequential limit alone gives insufficient regularity, and an actual open neighborhood of parallel sheets or a prescribed focal patch requires a separate analysis. A finite-dimensional critical point need not allow the oscillations in the proof. The result is compatible with the previously recorded physical second-variation principle and supplies the active-footprint criterion for the global geometric constraints.
