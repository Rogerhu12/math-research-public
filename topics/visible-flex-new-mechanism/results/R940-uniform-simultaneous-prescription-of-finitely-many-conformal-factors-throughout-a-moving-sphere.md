# Uniform simultaneous prescription of finitely many conformal factors throughout a moving sphere

**Proved.** Use the [three-mirror conformal normalization](./R940-a-failure-of-finite-conformal-control-forces-a-planar-disk-which-supplies-the-missing-second-variations.md) and fix $m$ distinct observation orbits on the round sphere. Fix $R>0$, $M<\infty$. For any continuous path of smooth conformal embedded spheres
$$
         F_t^*e=e^{2w_t}\sigma,\qquad \|w_t\|_\infty\le M,\qquad
                              \operatorname{reach} F_t\ge R,
$$
equivariant under the three reflections, one can prescribe arbitrary continuous changes $d(t)\in\mathbb R^m$ of the logarithms at these orbits, of supremum norm $\delta$ sufficiently small. There are equivariant ambient diffeomorphisms, continuous in $t$, within $C\sqrt\delta$ of the identity in $C^2$, giving **exactly** the requested changes after restoring the conformal normalization. The constants and smallness threshold depend only on $R,M$ and the observations. No time modulus, material strain derivative bound or nonflatness hypothesis is needed. Smooth path here means smooth in space with continuity in the spatial smooth topology. There is no differentiability requirement in time.

One can require the updates to be the identity wherever all the requested changes are zero. If the path has quarter exchange symmetry about the middle, the observations are invariant as a set, and the prescribed changes vanish at the middle and respect that symmetry, one can preserve it by solving on the first half and reflecting.

## Compactness before choosing any directions

Use the class with larger bounds $M+1,R/2$. On fixed compact plane charts write $G=e^{2u}|dz|^2$. The bound on reach gives bounded second form and $|K|\le4/R^2$. Thus $\Delta u=-Ke^{2u}$ has a uniform bounded right side. The interior $W^{2,p}$ estimate, with any finite $p$, gives a uniform $C^{1,\beta}$ bound on $u$ for each $\beta<1$. The tangential part of $\partial^2 F$ now has a uniform bound by the Christoffel formula and the normal part by reach. The maps themselves have bounded positions by their bounded diameters and the reflection symmetry. The lower metric bound and reach give common separation of points away from the material diagonal, by the [chord comparison](./R940-constructing-a-thick-C2-motion-from-finite-three-dimensional-distance-inequalities-with-no-derivative-data.md) on the physical image. Hence for fixed $1/2<\alpha<\beta<1$ the closure of pairs $(F,w)$ in $C^{1,\alpha}\times C^{1,\alpha}$ is compact and consists of $C^{1,1}$ conformal embeddings with $w$ at least $C^{1,\alpha}$. Denote it by $\mathcal K$. The assertion about $C^{1,1}$ here concerns the immersions.

We first obtain an improvement step uniform over this larger class. For any continuous desired vector $b(t)$ of norm at most one, and any sufficiently small $\tau>0$, produce ambient maps
$$
                        I+\tau W_t+\tau^2 U_t
$$
for which the observation change differs from $\tau^2 b(t)$ by at most $\tau^2/2$. The fields belong to bounded subsets of fixed finite-dimensional spaces of smooth compactly supported equivariant fields. Norms on observation vectors below are Euclidean.

## The quantities to cancel at first order

At a pair in $\mathcal K$ and for a small smooth ambient field $Z$, form the metric of $(I+Z)F$. Write $\phi_Z$ for the forward normalizing map and $r_Z=w_{\rm new}\circ\phi_Z$ as in (1) of the linked proof. Relative to the old data use $\exp_x^{-1}\phi_Z(x)$ and $r_Z-w$ as a pair in $C^{1,\alpha}\times C^{0,\alpha}$. On any fixed finite list of fields these data have uniform Taylor expansions in their coefficients through second order with $O(\|Z\|^3)$ remainder, and continuous coefficients on $\mathcal K$. This follows from the implicit equation in the preceding proof, using compactness, and smooth dependence of the perturbed metric in $C^{0,\alpha}$.

Evaluate both components at the $m$ representatives. Call their linear part $P_X Z\in\mathbb R^{3m}$ and their symmetric quadratic part $Q_X(Z,Z)$, where $X=(F,w)$ and quadratic includes the factor $1/2$. In fixed tangent bases set
$$
       B_X(v,r)=(r_i-dw(a_i)v_i)_{i=1}^m,\qquad
       L_X=B_XP_X,\qquad T_X=B_XQ_X.
$$
For $Z=\tau W+\tau^2 U$ with $\|P_X W\|\le C\tau^2$ and uniformly bounded coefficients, the true change at the fixed new labels is
$$
               \tau^2\big(L_X U+T_X(W,W)\big)+o(\tau^2)            \tag{1}
$$
uniformly. Indeed the forward shifts at the marks are $O(\tau^2)$ and the derivative of the forward map differs from identity by $O(\tau)$. The inverse shifts there are the negatives of the forward ones up to $O(\tau^3)$ in local coordinates. In composing $r_Z$ with the inverse, the old function $w$ has a uniform first-order expansion. The increment $r_Z-w$ has $C^{0,\alpha}$ norm $O(\tau)$, so the shift applied to it costs $O(\tau^{1+2\alpha})=o(\tau^2)$. Cancelling the shifts as well as the log changes at first order avoids any need for a continuous second derivative of the old factor.

## Uniform alternatives near one pose

At $X_0$ where $L_{X_0}$ is onto, choose a fixed linear right inverse on a finite set of fields. Taking $U$ to be this right inverse applied to $b$, and $W=0$, gives $\|L_X U-b\|\le1/10$ on a neighborhood, uniformly in $b$.

At any other $X_0$ take the planar disk and disjoint families of the [double-pole proof](./R940-a-failure-of-finite-conformal-control-forces-a-planar-disk-which-supplies-the-missing-second-variations.md). Take ideal vectors $v_j$ positively spanning $\mathbb R^m$. Fix continuous nonnegative coefficients $c_j(b)$ with
$$
      \sum_j c_j(b)v_j=b,\quad \sum_j c_j(b)\le C_0|b|,
                       \qquad c_j(0)=0.
$$
For instance preselect nonnegative representations of both signs of every coordinate vector and use positive and negative parts. For each $j$ take $4m+1$ disjoint copies $Z_{jl}$ with second responses arbitrarily near $v_j$. At the base pose $P_{X_0} Z_{jl}=0$ and all mixed $T_{X_0}$ between distinct copies vanish by disjoint supports and zero linear metric increments. Hence on a sufficiently small neighborhood of $X_0$, **for arbitrary unit vectors** $u_j\in\mathbb R^{4m+1}$, the field
$$
                 W=\sum_j\sqrt{c_j(b)}\sum_l u_{jl}Z_{jl}
$$
satisfies $\|T_X(W,W)-b\|\le 1/10$. Indeed at the base the squares of the $u_{jl}$ sum to one in each block; choose the approximations within $1/(20(1+C_0))$ and then use continuity on compact coefficient sets. Set $U=0$ here. No rank stability near the planar disk is assumed.

Take a finite subcover of $\mathcal K$. This fixes all the fields once and for all.

## Continuous choices without singular value gaps

For a continuous $d\times n$ matrix $A(t)$ on an interval with $n>d$, and any $\rho>0$, there is a continuous unit vector $u(t)$ with $|A(t)u(t)|\le\rho$. In fact
$$
                 P=\eta(A^t A+\eta I)^{-1}
$$
has $\|AP\|\le\sqrt\eta/2$ by singular values, and $\operatorname{tr}P^2\ge n-d$. At each time a column has length at least $c=\sqrt{(n-d)/n}$. Use a fine finite subdivision so on each closed subinterval some one column has length at least $0.9c$. At transitions give the next column a sign with nonnegative inner product at the transition, proceeding in order. On sufficiently small disjoint transition intervals both lengths are at least $0.85c$ and inner product at least $-c^2/8$. Linear blending then has length at least $c/2$. Normalize the resulting continuous field and choose $\sqrt\eta/c\le\rho$.

Pull the finite pose cover back to the time interval. Subdivide sufficiently finely so the closed star of each vertex lies in a single member and use piecewise linear hat functions $\lambda_i$ summing to one. Color vertices alternately red and blue. At each vertex use the local rule with the actual $b(t)$, multiplying $U$ by $\lambda_i$ and $W$ by $\sqrt{\lambda_i}$. First handle the red stars. Choose each unit vector in the planar rule continuously on its star by the preceding lemma, taking the matrix with columns $P_X Z_{jl}$ for its block and $\rho=\tau^2$. Weighted fields extend continuously by zero. Let $W_r$ be their sum. For each blue star with a planar rule append the $m$ rows with columns $T_X(W_r,Z_{jl})$ to the corresponding matrix and apply the same lemma. There are at most $4m$ rows and $4m+1$ columns. Thus the total $W=W_r+W_b$ has $\|P_X W\|\le C\tau^2$ and $\|T_X(W_r,W_b)\|\le C\tau^2$ with uniform constants. Within each color at most one hat function is positive, and the local quadratic responses carry weights $\lambda_i$. Consequently
$$
        \|L_X U+T_X(W,W)-b(t)\|\le 1/10+C\tau^2.
$$
Equation (1) gives the desired uniform improvement step. The number of subintervals needed for a given path has no effect on the spatial norms. In particular a rapidly rotating nearly null direction costs no spatial derivative.

## Exact prescriptions by summable ambient changes

Apply the step with $\tau=\sqrt\delta$ and $b=d/\delta$, omitting any zero residual. Restore the conformal coordinates and repeat on the residual with its own supremum norm. The successive norms are at most $2^{-j}\delta$, so the ambient increments have summed $C^k$ norms at most $C_k\sqrt\delta$ for each fixed $k$, by the finite field list. Each ambient map is a global diffeomorphism by the small derivative bound. Compositions and their inverses converge uniformly in time in each $C^k$ on compact sets. Indeed the first derivatives are bounded by a product of $1+O(\tau_j)$; the higher derivative chain rule bounds the new top derivative by the same factor times the old bound plus $O_k(\tau_j)$ using bounded lower derivatives. The differences are then summable, and the common inverse first derivative bound gives the inverse assertion by differentiating the identities.

The larger pose bounds used above hold throughout for small initial $\delta$. The logarithms change in supremum by $O(\tau_j)$ by the uniform implicit estimates and the common $C^1$ bound on the old factors. For the tube, an ambient change $I+Z$ with $\|Z\|_{C^2}\le c$ takes a chord $v$ to $(I+DZ)v+O(c)|v|^2$, with length at least $(1-c)|v|$, and the unit normal transforms by the normalized inverse transpose. Hence the two-point normal inequality gives a common reach bound at least $R/2$ from the **total** $C^2$ distance to identity, as in the [ambient stability argument](./R940-a-fixed-arbitrarily-small-weight-on-the-two-annuli-reduces-positive-plateaux-to-loss-of-compactness-or-thickness.md). This is an induction using constants from the larger class and the geometric series. The total $C^2$ distance is $O(\sqrt\delta)$.

The limiting physical path is still smooth in space and continuous in the smooth topology. The normalized conformal coordinates on smooth three-mirror spheres depend continuously in that topology by the [scalar normalization construction](./R940-one-common-conformal-class-on-the-entire-66-chord-motion-and-the-optimal-scalar-window.md), or locally by the implicit equation at every higher Hölder order. For the latter, the order-$k$ linear inverse follows from the same Cauchy transform estimate with $k$ derivatives; uniqueness near the identity identifies the local solutions. One can use the global scalar construction to choose the axes throughout. In particular normalization of the limiting images gives the limits of the observation values. At zero desired change all local formulas give zero fields and this persists throughout the iterations. This proves the theorem.

The constants can depend very strongly on the number and placement of observations. The argument does not transfer finite-point prescription with a uniform $C^2$ price to infinitely many observations.
