# R3322. Exclude minimal patches and allow open double contacts of opposite curvature signs

R3274 holds with a weaker condition on each limiting near-mark set of R3242. Keep its assumptions on spatial compactness, geometric margins, simplicity near the double set $K$ and orthogonality at double points. For the limiting isometric embedding let $L,N$ be the normal curvatures along the two marked lines. It suffices that
$$
 B=\{p\in K:L(p)N(p)>0\}
 \quad\text{has empty interior.}
$$
In particular this works when a whole open region of double contacts is allowed, provided the two normal curvatures there have opposite weak signs. The condition is imposed separately on each limiting marked set. It applies to the actual initial metrics in R3274. For continuous normalized limiting tensors only the condition on $B$ is additional to the compactness and geometric assumptions.

## A second intrinsic test on the physical metrics

Use the initial metric $g$, its Gaussian curvature $k$ and the Laplacian with Euclidean sign $\sum\partial_i^2$. On the analytic patches of each initial metric the scalar
$$
 J=k\Delta_g k-|\nabla k|_g^2-4k^3
$$
is nonzero almost everywhere. Indeed this remains true for additional piecewise radial position polynomials of degrees at most 22 and 42 on shoulder and disk respectively with angular coefficients of class $C^4$ in the rectangles of R3194.

Use R3194's $x,\theta,w,n,G,K$ notation in this calculation only, so $k=w^{2n}K$. In the geodesic derivative recurrence there, use $a=2n$ throughout. Let $D_i v^i$ and $E_{ij}v^iv^j$ be the first and second derivatives of $k$ along a geodesic after removing $w^{2n}$. Then
$$
 w^{-6n}J=K G^{ij}E_{ij}-G^{ij}D_iD_j-4K^3.
$$
In taking the trace with the inverse of $G$, multiply the mixed coefficient of the velocity polynomial by $G^{01}$ just once. That coefficient already contains the factor two. This is precisely the covariant Hessian contraction, because the derivative is taken along geodesics. No subtraction of radial orders occurs in the recurrence.

At longitude $1/3$ radian, rigorous intervals for coefficients of $w^{-6n}J$ are

Chart | Index | Interval
---|---:|---:
Shoulder | 2 | $(5.1398,5.1399)10^{21}$
Disk | 4 | $(-5.3555,-5.3554)10^{-11}$

[Run 49093739270 source](https://github.com/Rogerhu12/math-research-public/commit/cbdb4616fd20c1bc25512563c312ac748cf377c1), part 0, both RICCI_CALC lines. Use the R3194 precision, lengths, original words, inverse recurrence and polar conventions. Report SHA-256

    2521c72c1e740b10faa10c4813eaba8cdac6b7c1dcf508f5e32a6e3ff4fdcd27

The coefficients use only degrees at least $25-2=23$ and $47-4=43$, respectively. Thus the high-coefficient functions are the same on every patch of a chart. Apply the denominator clearing, finite exceptional longitudes and radial rationality argument of R3194 to $J$. This proves the assertion, and $k$ is nonzero on a dense open set on each patch as well.

There can be no open minimal patch of any isometric $C^2$ immersion on the fixed spheres. Otherwise restrict to an analytic metric patch with $k<0$, possible by the Gauss equation and the preceding test. The coordinate functions of the immersion are harmonic in the given metric by the vanishing mean curvature vector, hence smooth by interior elliptic regularity. The shape operator has square $(-k)I$. Thus the Gauss map is a local isometry of $(-k)g$ to the unit sphere. Applying the conformal curvature formula gives
$$
 1=(-k)^{-1}\big(k-\tfrac12\Delta_g\log(-k)\big).
$$
It follows that $\Delta_g\log(-k)=4k$, contradicting the computed nonvanishing of $J$.

## How to exclude the new double regions

Assume failure of strict descent on a limiting set of marks. In the notation of R3262 let $S$ be the support of the common divergence. At a double point with $LN>0$, that result makes the local support of either projected mass open and contained in $B$. It is therefore absent. At double points with $LN<0$ the normal equation excludes both masses locally. At points with just one zero curvature the other sign has no mass locally, by the same normal equation and the absence of common mass on the nonzero-curvature pairs. Thus
$$
 S\subset\{p\in K:L=N=0\}.
$$
This time $S$ itself has empty interior by orthogonality and the no-minimal-patch proof. Also, near $S$ each sign of mass follows its own asymptotic lines, since the common normal measure vanishes.

Here the last step of the negative-curvature argument needs some care. On a negative-curvature analytic chart at a point of $S$, use the two submersions of R3266. Its argument up through the strip conclusion uses only the asymptotic support, $U\cdot V=0$ on $S$, and the complementary product description off $S$. The two scalar identities hold by R3270 even for a $C^2$ limiting immersion. If one of the source measures in those identities is nonzero, the opposite transported mass, say $n$, has full support on an open rectangle. Choose a smaller open rectangle disjoint from $S$, possible by the preceding paragraph. There
$$
 \partial_r(Vn)=0 .
$$
Taking total variation of the constant vector-valued slices gives product measure with length in $r$, and $V$ is constant along each carried line. The transverse measure has full support, so continuity makes every such line in the rectangle straight in space. This contradicts R3194. This replacement of the subrectangle selection does not require absence of the other marked sign. Both scalar source measures vanish, and the last horizontal-line argument in R3266 excludes the chosen point of $S$.

The remaining seams and flat points are excluded exactly as in R3274. Its straight-line argument off $S$ and the exposure at the finitely many remaining vertices require no change. The finite-list argument of R3242 now gives the uniform relative decrease once the errors are sufficiently small. The result does not exclude all open same-sign regions, bound the starting threshold or guarantee compactness through the numerical iteration.
