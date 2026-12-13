# R3262. Localizing the common force without regularity of the marked lines

Use the fixed-metric signed marks of R3242 at a single frame, actual or limiting. Let $X$ be a $C^2$ embedding. At every point of the double projection $K$ assume just **one world line per sign there**, the two lines distinct. No line field is required on a neighborhood. Write $u,v$ for their unit representatives and $L=II(u,u), N=II(v,v)$ for the two normal curvatures. The lines as unoriented lines are continuous on $K$ by compactness of the marks. Put
$$
 B=\{p\in K: LN>0\},\qquad
 Z=\overline{\operatorname{int} B}\ \cup\
 \{p\in K:L=N=0\}.
$$
Interior is taken in the material surface. A sufficient condition for strict descent is the following test.

For **each nonempty compact subset** $S$ of $Z$, there is a linear height $a\cdot X$ with a unique highest point on $S$ and neither marked line there perpendicular to $a$.

In particular one may use any of these easier sufficient conditions.

* $Z$ is empty. For example, $K$ has empty interior and nowhere on $K$ are both lines asymptotic.
* The union of the two sets of unit world directions over $Z$ has zero one-dimensional Hausdorff measure. Countable $Z$ suffices, with no control of direction moduli of continuity.
* $Z$ is covered by a finite successive removal of open caps. At each step remove $a\cdot X>c$ from the remainder, with both lines transverse to the level planes at every removed point. The vector $a$ can change at each step.

For the second assertion the exceptional $a$ on the unit sphere form a null set by the band argument of R3250. For any given $S$ almost every $a$ also has a unique maximum by differentiability almost everywhere of the support function of $\operatorname{conv}X(S)$, using homogeneity and injectivity. For the third assertion take the first cap hitting $S$. All maximizers lie in that cap and transversality persists there at the maximizers under small perturbations, by compactness. Use such a perturbation for uniqueness.

In the orthogonal case of an actual positive peak or of R3186, the second part of $Z$ lies in the zero mean curvature locus.

## Localization of the common divergence

Suppose strict descent fails. Separate on the compact marks as in R3242. Normalize the two nonnegative measures by including $|dX(w)|^2$ in their masses for a marked direction $w$. Thus a test $V$ acts on an unsigned stress by integrating $U\cdot dV(\tilde U)$, where $U$ is the unit world direction and $dX(\tilde U)=U$. The two functionals agree, with common value denoted by $D(V)$. Testing with $X$ gives equal positive masses. In particular $D$ is nonzero, and its closed support $S$ lies in $K$. This works for distributions of order one. Tests of class $C^1$ are allowed by approximation.

Test by a scalar times a local surface normal. Only the scalar times the normal curvature remains. Thus the two normal curvature measures agree. Near a double point at which both curvatures are nonzero each sign has curvature bounded away from zero with constant sign on **all its marks**, by compactness. Each projected mass there must therefore live on $K$. With opposite curvature signs neither mass is present. With matching signs the positive projected mass $m$ determines the negative one by $n=(L/N)m$.

We claim that in this latter neighborhood the relative support of $m$ is open. For scalar tests $\phi$ and a constant world vector $b$ the signed equation is
$$
 \int d\phi\!\left((b\cdot u)\tilde u-(L/N)(b\cdot v)\tilde v\right)\,dm=0.
$$
In local coordinates the indicated linear map from $b$ to a tangent vector is onto, because the two lines are independent. It is continuous on the relative support. At a boundary of that support take an exterior point $y$ sufficiently close in a coordinate ball, with a nearest support point $x$ in its interior at distance $r>0$. The open disk of radius $r$ is empty of support. One may replace this disk by the internally tangent disk with half the radius and with center halfway to $x$. Its closure now meets the support only at $x$. Use the new center and radius below.

Take $b$ such that the differential of squared distance to the center applied to the displayed vector is strictly positive at $x$. This remains true on all the support in the disk of slightly enlarged radius, by compactness and the unique contact. Use a smooth decreasing cutoff of squared distance supported in this larger disk, with derivative strictly negative near the contact value. The integral is strictly negative, a contradiction. This proves the claim. In particular the relative support here lies in $\operatorname{int} B$.

Consider any point of $K$ outside $\overline{\operatorname{int}B}$ with $N\ne0$. On a small open patch the negative marks all have normal curvature bounded away from zero. Their mass can only be on $K$, and on $K$ it vanishes wherever $L=0$ by the normal equation. The preceding proof excludes mass everywhere else on this patch, using a countable cover. Thus the negative stress vanishes locally and so does $D$. Exchange signs if $L\ne0$. This proves $S\subset Z$. There was no singular and absolutely continuous splitting and no need for derivatives of the directions or of the second form.

## Why a single exposed point of this support suffices

Both unsigned projected masses are carried in $X^{-1}(\operatorname{conv} X(S))$, as in R2902. Indeed for any plane strictly above $X(S)$ test each stress with the gradient of the fourth power of the positive part of the excess height, now taking the height to be $a\cdot X+\epsilon|X|^2$ for sufficiently small $\epsilon>0$. Here the gradient is in ambient space before composition with $X$. The test vanishes near $S$ and the ambient Hessian is positive definite above the level. Use a countable cover of the complement of the hull.

Consequently the unique maximizer given by the test on $S$ is also the unique maximizer on the combined mass support. At that point choose $b$ with
$$
 (a\cdot u)(b\cdot u)>0,\qquad (a\cdot v)(b\cdot v)<0.
$$
Independence and transversality suffice. These strict signs persist on all corresponding marks in a neighborhood. The whole mass above a sufficiently high level is in this neighborhood. Test the signed equation by $b$ times the cube of the positive height excess above that level. Its integral is strictly positive, since the maximizer belongs to the mass support. This contradicts the signed equation.

## Application to the whole motion

For the actual maximum, apply this result to the exact marks at each peak frame, then use open time neighborhoods and a finite partition as in R2902. For the small-error limit apply it to every nonempty Hausdorff limit of near marks in R3242, keeping its compact spatial family and geometric margins. Its finite-list argument gives a common relative decrease for sufficiently small errors. In either case the projection is now needed only on the possible support of the common divergence. Neither the intrinsic resultant nor neighborhood regularity of marked lines is used here. Verifying the residual sets for successive physical motions and controlling the starting threshold and cumulative geometric costs are still required.
