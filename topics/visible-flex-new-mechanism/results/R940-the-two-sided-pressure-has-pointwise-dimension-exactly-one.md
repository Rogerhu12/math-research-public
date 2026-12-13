# The two-sided pressure has pointwise dimension exactly one

**Proved.** On a relatively open patch of the [$C^{1,1}$ pressure identity](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md) suppose both signs dominate fixed positive multiples of the combined position measure $\mu$, as in the [localized saddle estimate](./R940-a-local-quadratic-bound-for-the-saddle-deficit-around-mutually-dominating-pressures.md). General finite value and tangent stresses are allowed. Then at $\mu$-almost every point of the patch
$$
             \lim_{r\downarrow0}\frac{\log\mu(B_r(x))}{\log r}=1.
$$
The upper bound here concerns **all** sufficiently small radii on the logarithmic scale. We also obtain concentration near two lines on a set of dyadic scales of density one for any fixed accuracy. We do not deduce positive one-dimensional density, rectifiability or isolation of individual branches from this exponent.

## Extending the two-line result to growth strictly below cubic

Use the [pressure magnification theorem](./R940-a-pressure-magnification-has-at-most-one-line-of-each-characteristic-direction.md), replacing the growth exponent $2$ in its hypothesis by **any** $2<p<3$ in (5) of the localized estimate. This change is needed to sum the bad-scale probabilities below. The construction of the limiting measures $\nu,\sigma$, the product inequality (6) of the localized estimate, and the construction of $d_1,d_2$ in the magnification proof hold unchanged. Indeed local weak compactness there only uses finite polynomial growth, and the wave equation and the argument on each fixed disk have no growth requirement at infinity. With its notation
$$
     \partial_{22}d_1+\partial_{11}d_2=2\,dz,\qquad 0\le d_i\le C\sigma.
$$
In the wave decomposition, for either transverse parameter measure $\rho$ the growth is now $O((1+R)^{p-1})$ by dividing the disk mass bound by the length of the crossing segments.

For the family $ds\,d\rho(t)$ in orthonormal coordinates $(s,t)$ aligned to it, the very same strip covering in (5) of the magnification proof gives, for $t_0$ in the support and $\rho_b=\rho([t_0-b,t_0+b])$,
$$
 \frac1R\sigma\{|s|\le R,\ |t-t_0|\le b\}
 \le \frac{C b^3}{\rho_b}
       \sum_{k\ge0} c_k\left[L_k\rho_{L_k b}
                    +C_{t_0}L_k^2 b\frac{(R+1+L_k b)^{p-1}}R\right].
                                                                    \tag{1}
$$
Here $R\ge1$, $0<b\le1$, $L_k=16\cdot32^k$ and $c_k$ decay faster than any geometric sequence. In fact a transverse line has total length at most $C L_k^2 b$ counted with multiplicity in the enlarged covering disks. Its parameter has magnitude at most $C(R+1+|t_0|+L_k b)$. For fixed larger strip widths one uses the same covering, with constant depending on width. Hence on every fixed compact transverse interval the strip mass is $O(R^{p-1})$. For $\rho$-almost every $t_0$ take $b_j\downarrow0$ with $\rho_{b_j}\ge c b_j$ and $\rho_{L b_j}\le C L^2\rho_{b_j}$ for $L\ge1$ as in that proof, since $p-1<2$. At **fixed** $R$, the left side of (1) is $O_R(b_j^3)$.

If there are two such points $t_0<t_1$, take a nonnegative piecewise linear tent supported on $[t_0,t_1]$ of slopes $1,-1$. Round its three corners by symmetric smooth convolution in disjoint neighborhoods, independently choosing the two endpoint scales from their respective sequences $b_j$. Equivalently write it as a sum of three translated positive parts with coefficients $1,-2,1$ and smooth each separately. The resulting function $\psi$ has $|\psi'|\le1$, fixed positive lower integral for sufficiently small smoothings, bounded size, and positive second derivative only within the endpoint intervals with respective bounds $C/b_j$. Test the last differential identity with $\phi(s/R)\psi(t)/R$, where $\phi$ is a nonnegative smooth function of integral one supported in $(-1,1)$. The terms with at least one longitudinal derivative are $O(R^{p-3})$ by the fixed strip bound, uniformly in the endpoint smoothings. The pure transverse second derivative acts against a nonnegative combination of $d_i$. Its positive contributions tend to zero at fixed $R$ by (1), and negative ones can be dropped for an upper estimate. Now send $R$ to infinity. The right side stays bounded below by a positive number, a contradiction. Thus the two-line conclusion holds under the enlarged growth hypothesis.

## Pointwise frequency of controlled radii

Normalize $\mu$ to a probability on the compact surface if nonzero. For $r_j=2^{-j}$ say the radius is controlled at $x$ with constant $D\ge1$ if
$$
           \mu(B_{2^k r_j}(x))\le D\,2^{pk}\mu(B_{r_j}(x))
                      \quad(0\le k\le j).
$$
The harmless choice of outer cutoff one suffices here. We show for almost every $x$ that the upper frequency of uncontrolled $j$ is at most $C_p/D$. Interpolation at intermediate radii costs only another fixed factor.

Use the 27 nested grids of ambient dyadic cubes translated by vectors with entries $0,1/3,2/3$ and half-open boundary convention. For $k\le j-4$ one grid has an ancestor of side $2^{k+4}r_j$ containing $B_{2^k r_j}(x)$, since at each such mesh the three translates in one coordinate have boundary sets spaced by one third of the side. Its descendant of side $r_j/4$ through $x$ lies in $B_{r_j}(x)$. Each ancestor meets the surface in at most $C\,2^{2k}$ such occupied descendants, by bounded-slope graph charts on finitely many patches: projection to the chart plane lies in a disk of radius comparable to the ancestor size, and each small planar square lifts into a bounded number of small cubes. If control fails at $k$, in some grid the descendant has conditional probability inside its ancestor below $D^{-1}2^{-pk}$. In any fixed grid this event has conditional probability at most
$$
                          C D^{-1}2^{-(p-2)k}.                       \tag{2}
$$
The last four possible $k$ have summable failure probabilities by the global count $C2^{2j}$ of occupied descendants and total mass one.

Here are details for passing to pointwise frequencies despite overlap. First discard $k>L\log_2(j+2)$ where $L(p-2)>3$. The failure probabilities are summable by (2). For fixed $k$, group the indices $j\le n$ in residue classes modulo $k+6$ so the preceding descendant partition is no finer than the next ancestor partition. In each class subtract the conditional probabilities given those ancestors from the indicators. The sums are martingales with increments bounded in absolute value by one. The chance a given sum exceeds $n^{3/4}$ is at most $\exp(-c\sqrt n)$: the conditional exponential moment of a centered increment in $[-1,1]$ is at most $\cosh t\le e^{t^2/2}$ by convexity, so multiply the estimates and use $t=n^{-1/4}$. The number of classes over the retained $k$ and grids is $O(\log^2(n+2))$. The exceptional probabilities sum over $n$. Thus all deviations needed for an upper bound total $o(n)$ almost surely. Sum (2) over the grids, $k$ and $j$, giving the stated upper frequency simultaneously for integer $D$.

At almost every site in the given patch and for any fixed $D$, along all controlled scales tending to zero the normalized restriction to a fixed bounded rescaled ball is concentrated to arbitrary fixed accuracy in narrow tubes around at most two lines. To see this with any prescribed positive tube width and allowed mass loss relative to $\mu(B_{r_j}(x))$, a failing subsequence would have a two-line limit just proved. On a closed ball outside the open tubes of that limit the upper limit of masses is zero by weak convergence. This contradiction also works on balls of any fixed larger radius. Since $D$ can be arbitrarily large, failure at any fixed accuracy has zero upper frequency.

## Entropy on a nested grid

Choose one translated dyadic grid so that, for $\mu$-almost every $x$, the frequency of $j$ with $x$ within $\delta 2^{-j}$ of a cell face is at most $6\delta$, simultaneously for $\delta=2^{-a}$, $a\ge2$. Indeed for uniform translation in a unit cube and any fixed $x$, each coordinate of the relative position uses successive binary digits of a uniform number. The event for a coordinate is that a block of $a$ digits is all zeros or all ones. Grouping by residue modulo $a$ gives independent blocks with that frequency $2\delta$ by the law of large numbers. Use the union bound and Fubini.

Let $Q_j(x)$ denote the current grid cube and $m\ge1$ a fixed number of subdivision levels. At interior times $B_{\delta 2^{-j}}(x)\subset Q_j(x)$. Use the two-line concentration assertion at scale $j+a$ on the ball of rescaled radius $2/\delta$, with width $2^{-m}$ there and exceptional mass at most $\epsilon\mu(B_{\delta 2^{-j}}(x))$. Outside a zero-frequency set this covers a fraction at least $1-\epsilon$ of the mass of $Q_j(x)$ by at most $C2^m$ descendants at level $j+m$: in original units a pair of line segments of length $O(2^{-j})$ thickened by less than one descendant width meets at most this number. The constant is independent of $\delta,m$. Thus with base-two logarithms the conditional entropy $H_{j,m}$ of the descendant probabilities satisfies
$$
                  H_{j,m}(x)\le 1+\log_2 C + m+3m\epsilon .
$$
Split by membership in the covering family, bounding binary entropy by one and using at most $2^{3m}$ descendants overall. At the other times use $3m$.

For completeness the actual information $I_{j,m}=\log_2(\mu(Q_j)/\mu(Q_{j+m}))$ satisfies
$$
                \frac1n\sum_{j=1}^n(I_{j,m}-H_{j,m})\longrightarrow0
                           \quad\text{almost surely}.
$$
Group into residues modulo $m$. In each group the centered variables are martingale differences with bounded second moment for fixed $m$, since the conditional tail of $I$ at $t$ is at most $2^{3m-t}$. The partial sums have variance $O_m(n)$. On successive dyadic ranges the probability of a maximum through $2^h$ exceeding $\epsilon 2^h$ is $O_m(\epsilon^{-2}2^{-h})$, by stopping at the first crossing and using orthogonality with the remaining differences. This proves the limit by summability. Summing $I_{j,m}$ telescopes to the final $m$ negative log masses minus the initial $m$ such terms. Consequently
$$
 \limsup_{n\to\infty}\frac{-\log_2\mu(Q_n(x))}{n}
       \le 1+\frac{1+\log_2 C}{m}+3\epsilon+18\delta.
$$
Use countably many choices tending to the limiting parameters. Since $Q_n(x)\subset B_{2^{1-n}}(x)$, this proves upper pointwise dimension at most one.

## Lower exponent

Every set of zero one-dimensional Hausdorff measure has zero $\mu$ measure here. Indeed the [one-dimensional projection argument](./R940-releasing-an-entire-normal-tube-at-zero-first-order-metric-price.md) gives zero restriction there for the tensor measure $\int \sigma N\otimes u\otimes u\,dF$. Its density with respect to $\mu$ is nonzero almost everywhere: at overlapping sites the two unoriented directions are perpendicular by rolling-center orthogonality and their positive proportions sum to one. Hence the asserted absolute continuity with respect to length null sets. The set where $\limsup_{r\downarrow0}\mu(B_r(x))/r=\infty$ has zero length by taking arbitrarily small balls of ratio above $L$, selecting disjoint balls whose fivefold expansions cover the set and letting $L\to\infty$. At the remaining sites the lower pointwise dimension is at least one. This completes the proof.
