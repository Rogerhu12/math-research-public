# R3266. Removing negatively curved patches without differentiating marked directions

Here is a local alternative to the $C^1$ direction assumption of R3242. It puts extra regularity on the **limiting immersion**, with no rates at all on the limiting marks. In the Hausdorff limit of near marks one needs to control branching of lines separately.

Use R3262 and suppose $K$ has empty interior. Write $S$ for the support of the common divergence in a putative equilibrium. Then $S$ misses every open patch with the following properties.

1. The immersion is $C^{2,\alpha}$ for some $\alpha>1/2$, its Gaussian curvature $k$ is $C^1$ and strictly negative, and there is no open part foliated by straight line segments with $C^1$ material coordinates.
2. At each point of the patch each sign marks at most one line. At double points the two lines are orthogonal.

In condition 1 the Hölder assumption can be replaced by a local modulus $o(\sqrt h)$ on the second derivatives. In condition 2 the restriction on single contacts can be confined to a neighborhood of each double point. It holds for the normalized continuous tensors of R3186, since their two eigenvalues are simple near simultaneous opposite extrema. For general Hausdorff limits this must be checked. The following proof treats those limits directly.

## Two coordinates

By R3262, $S$ is contained in the double points at which both lines are asymptotic. In the proof of R3262 we also showed that neither mass charges the double points at which both curvatures are nonzero if $K$ has empty interior. On the rest of the patch, equality of the normal curvature measures and the single-line condition force each mass onto its own asymptotic directions.

Suppose a point of $S$ lies in the patch. Work close to it. Orient the normal $\nu$ locally, put $Q=\sqrt{-k}$ and use the two continuous vector-valued one-forms
$$
 \beta_\pm=d\nu\pm Q\,\nu\times dX.
$$
They have rank one and independent kernels, the two asymptotic lines. Indeed on the tangent plane the shape operator is symmetric of determinant $-Q^2$, and adding or subtracting $Q$ times a right-angle rotation gives a rank-one matrix. Its kernel is null for the second fundamental form. Each exterior derivative is continuous in the distributional sense, directly by the formula. By compactness of the marks and continuity of the two distinct null lines, all positive mass follows one of these kernels and all negative mass the other, on a sufficiently small box.

For clarity a nonvanishing continuous scalar component of either form defines a foliation by a $C^1$ submersion. In coordinates write it $P\,dx+R\,dy$ with $R>0$ and $R_x-P_y=f$ continuous. Smooth locally by convolution. The graphs from $y(0)=z$ satisfy $y'=-P/R$ with the smoothed coefficients and
$$
 y_z(x,z)=\frac{R(0,z)}{R(x,y(x,z))}
 \exp\left(\int_0^x(f/R)(t,y(t,z))\,dt\right).
$$
This follows by differentiating $R y_z$ along the graph. On a common small rectangle the slopes and $y_z$ are bounded uniformly, with $y_z$ bounded below. Pass to a uniformly convergent subsequence. Both derivative formulas then converge uniformly to continuous limits. The inverse function theorem gives the submersion. Use the two submersions together as $C^1$ coordinates $s,r$ adapted to the positive and negative lines respectively, with unit fields
$$
 U=X_s/|X_s|,\qquad V=X_r/|X_r|.
$$
In these coordinates $U_r,V_s$ exist and are continuous. In fact the form annihilating $\partial_r$ takes value $\pm2Q\,\nu\times X_s$ on $\partial_s$. Its continuous exterior derivative supplies the $r$ derivative of this expression. Recover $X_s$ by crossing again with $\nu$ and dividing. Exchange $s,r$ for the other derivative. Pullback of the exterior derivative under the $C^1$ coordinate map follows by smoothing the form and approximating the coordinate map in $C^1$. The unit lines themselves retain the stated modulus of the second derivatives, by the nonzero rank and the local Lipschitz bound for the coordinate maps.

## Getting scalar derivatives of measures

Absorb the positive coordinate speeds into the two masses, now denoted $m,n$. Locally
$$
 D=\partial_s(U m)=\partial_r(V n)
$$
up to the common sign convention for divergence. On rectangles off $S$, $m$ is a product of $ds$ with a transverse measure and $U$ is constant on each corresponding support line. This follows by independence of $Um$ from $s$ and taking total variation. The corresponding statement holds for $Vn$. On $S$, $U\cdot V=0$.

Test with a scalar times the local convolution $U_\epsilon$ in these coordinates. The contribution of $U\cdot\partial_s U_\epsilon$ tends uniformly to zero. Indeed differentiating the kernel permits subtraction of $1$ in the integrand, and the dot product of two unit vectors minus $1$ is minus half their squared distance. The bound is $C\omega(\epsilon)^2/\epsilon=o(1)$ for the modulus $\omega$ of $U$. On the other side $\partial_r U_\epsilon\to U_r$ uniformly. Thus
$$
 \partial_s m=\partial_r((U\cdot V)n)-(U_r\cdot V)n
             =-(U_r\cdot V)n|_S,\qquad
 \partial_r n=-(V_s\cdot U)m|_S. \tag{1}
$$
For the second equality in the first formula restrict the product inside the derivative to the complement of $S$, since it vanishes on $S$. Along each open complementary vertical interval carrying the product mass, $V$ is constant. Interior boundary terms vanish because $U\cdot V=0$ on $S$. Formally disintegrate $n$ over $s$ on a smaller rectangle. On a countable basis of subrectangles off $S$ its conditional measures on the vertical intervals are constant multiples of length with $V$ constant when the multiple is positive, for almost every label. Glue these intervals and integrate by parts on each. The integrals of the differentiated test and the bounded derivative $U_r$ are absolutely summable by local finiteness. The other identity follows by exchange.

## A nonzero source fills a strip

Suppose the second measure in (1) is nonzero. Orient $V$ and its coordinate so $d=-V_s\cdot U$ is positive and bounded below throughout a box with $m|_S$ nonzero. Disintegrate $m$ over $r$ using as dominating transverse measure the projection of $m+|\partial_s m|$ on a compactly contained rectangle. The conditional $s$ measures have locally BV densities. Indeed testing the derivative identity against products and using a countable dense list of tests in $s$ identifies their derivatives with the conditional signed measures. A one-dimensional measure with measure derivative has a BV density by taking a primitive.

On almost every horizontal line the open set where the density is locally bounded below almost everywhere by a positive constant carries its entire mass, since BV representatives have at most countably many discontinuities. On any interval of this open set the section of $S$ is relatively convex. In a gap between two points of $S$ the vector $U$ would be constant by the complementary product formula. Then $U\cdot V$ would have derivative $-d$ across the gap yet vanish at both endpoints. This is impossible.

It follows that on a positive transverse measure of labels the section of $S$ contains a common open interval $J$ with density bounded below by a common positive constant there. Use countably many rational intervals and lower bounds, discarding the endpoints of the interval sections. Restrict this family of labels to a closed interior range leaving room above. Projecting (1) against each nonnegative test in $s$ supported in $J$ gives a nonnegative nondecreasing density in $r$ which, above that range, dominates a fixed positive multiple of the integral of the test. Thus $n$ has full support on an open strip. The closed negative projection fills that strip. Since $K$ has empty interior a smaller open rectangle misses the positive projection. The complementary product description now makes every vertical line there straight in space, contradicting condition 1.

By exchange both source measures in (1) vanish. Now $m=ds\,d\tau(r)$ locally. On almost every carried horizontal interval $U$ is constant on each gap of $S$ and is $\pm\nu\times V$ on $S$ with one consistent sign. This latter field has continuous $s$ derivative. Hence $U$ is Lipschitz on the interval, by comparing the first and last points of the closed section between any two points and using constancy on the intervening end gaps. Its derivative vanishes almost everywhere. Indeed on the section the derivative agrees almost everywhere with that of the indicated field. Its components along $U,\nu,V$ vanish respectively by unit length, asymptoticity and the vanishing of the second measure in (1). Thus $\partial_s(Um)=0$, contradicting the chosen support point.

## Use on the fixed spheres

In R3242 with orthogonal double marks and empty interior of $K$, only potential support points with both normal curvatures zero need testing by R3262. Remove all the above open patches before that test. On the analytic charts of R3194 the required absence of a straight foliation follows by R3186 applied to a $C^1$ family of straight lines. Their unit-speed parametrization is $C^1$ transversely by taking the direction from two fixed sections. No spatial derivative of a marked eigenline has been used. In particular for continuous normalized limiting tensors and the indicated modulus on the immersion in all negative-curvature chart interiors, only flat points of the limiting second form and the remaining seams require the exposure test. At zero Gaussian curvature two orthogonal null lines force the whole form to vanish. The finite-list conclusion and its limitations are those of R3242. This gives no uniform modulus for the limiting immersions of the numerical approximations.
