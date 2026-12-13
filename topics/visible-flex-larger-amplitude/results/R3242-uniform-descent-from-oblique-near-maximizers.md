# R3242. Uniform descent using only near-maximizing directions

**Uniform relative descent without compactness of the normalized tensors.** Retain the spatial $C^2$ compactness, strict geometric margins and initial curvature test of R3186. Its conclusion still holds under the following condition on near-maximizers. The limiting direction fields in the test need not be orthogonal.

Use the fixed unit tangent bundle of the initial metric times $\{+,-\}$. For an individual frame $X$ of a movie with true positive peak $E$ in ordinary units take the compact set
$$
 H_\eta(X,E)=\{(p,w,\sigma):\ \sigma (|dX_p w|^2-1)\ge (1-\eta)E\}.
$$
For every sequence of such frames with $E_j\to0$ and $\eta_j\downarrow0$, take any Hausdorff limit $H$ of the nonempty sets $H_{\eta_j}$. Write $K$ for the intersection of the two signed base projections of $H$. Require the following.

* $K$ has empty interior.
* Locally near each point of $K$ the two signs of $H$ follow two transverse $C^1$ line fields, one per sign. That is, each mark of a given sign over the neighborhood belongs to the corresponding line.

There is no condition on the number of directions away from these neighborhoods. Even if the individual normalized tensors oscillate without a uniformly convergent subsequence, the compact marked sets always have subsequential limits. The statement does not require taking a union over frames with different movie times.

## Oblique version of the R2942 test

Pass to a further subsequence with one limiting immersion $X$. This immersion is isometric to the fixed metric. Suppose there is no variation $W$ with
$$
 2\sigma\,dX(w)\cdot dW(w)<0\quad\text{on }H.
$$
By R2902 separation on this compact set, there is a nonzero nonnegative measure on the marks annihilating all signed variations. The two unsigned stresses have a common ambient divergence $D$ supported on $K$. Testing with $X$ gives equal positive total masses, hence nonzero $D$.

Take a small simultaneous flow box about a point of its support, with physical unit fields $u=a\partial_s,v=b\partial_r$ and positive continuous $a,b$. Write $m,n$ for the positive and negative masses pushed to that box, and $\nu$ for a physical unit normal. In place of the orthogonal frame of R2942 use
$$
 \partial_u u=\alpha u+\beta v+L\nu,\qquad
 \partial_v v=\gamma u+\delta v+N\nu .
$$
Here derivatives are ambient, all coefficients are continuous, $\alpha=-\beta(u\cdot v)$ and $\delta=-\gamma(u\cdot v)$. The dual basis is $C^1$ in material coordinates. Testing the divergence identity against this basis times scalar cutoffs gives
$$
 \partial_s(am)=\gamma n-\alpha m,\qquad
 \partial_r(bn)=\beta m-\delta n,\qquad Lm=Nn.
$$
The coefficients of $D$ in the basis $u,v,\nu$ are $\gamma n,\beta m,Lm$. This uses no differentiation of the measures along the other field.

If $\beta m\ne0$, shrink and orient $v$ so $\beta$ is strictly positive and bounded below in a rectangle meeting the support of $m$. The first equation still has a measure on the right. Exactly as in R2942, for some nonnegative compactly supported $\phi(r)$ the projection of $\phi am$ on $s$ is a nonzero locally BV density, bounded below almost everywhere on some open interval. Choose $C$ so $Cb\ge\delta$ throughout the rectangle. Then
$$
 \partial_r(e^{Cr}bn)\ \ge\ e^{Cr}\beta m .
$$
The nondecreasing projection argument of R2942 now applies to $e^{Cr}bn$, giving full support of $n$ on an open strip above the support of $\phi$. On an open subbox disjoint from $K$ this forces $m=0$ by the sign condition and closedness of the marked projections. Thus $\gamma=N=0$ there by full support, and consequently $\delta=0$. This is a patch foliated by physical straight segments. Interchanging the fields handles $\gamma n\ne0$.

If both transverse components vanish, then also $\alpha m=\delta n=0$. Hence $am=ds\,d\mu(r)$ and $bn=d\lambda(s)\,dr$. Since $D\ne0$ on this box, choose a subrectangle with nonzero normal force and $|L|,|N|$ bounded away from zero. Such rectangles cover the common variation measure up to a null set by $Lm=Nn$. The two relative supports coincide there. Their product descriptions force both supports to fill the rectangle, contradicting the empty interior assumption.

Finally, the ruled patch alternative is impossible by the Jacobi calculation of R3186 for an isometric limiting frame. This proves the existence of the variation. In fact that step only needs that no open set be ruled in a simple active direction.

## From sets to a common improvement

Normalize the successful variations in spatial $C^2$ and use a countable dense list in its unit ball. If no finite list works with some common strictly negative variation bound on some common positive band width for all sufficiently small positive peaks, choose for each $j$ a frame with $0<E_j<1/j$ on which none of the first $j$ works at width $1/j$ and bound $-1/j$. The marked sets are nonempty. Pass to a converging subsequence of frames and compact marked sets as above. A member of the list works on the limit with a strict margin by density and compactness. Continuity of the first variation in frame and direction and Hausdorff convergence contradict the choice for large $j$.

Use half the resulting margin for open time neighborhoods, include the zero variation near the initial frame and interpolate as in R3186. The near-mark and off-band estimates there give the same uniform $c>0$ and all sufficiently small steps $\tau E$ with final peak at most $(1-c\tau)E$. The list can be approximated in $C^1$ by a sufficiently fine fixed collection of smooth spatial fields before normalization. This proof gives no bound on the smallest band width and does not ensure persistence of the near-mark condition under iteration.
