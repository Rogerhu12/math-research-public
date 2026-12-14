# Frozen tangent projections of every chord and independent position solves in time

**Proved.** For the [realized metric](./R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md) one can minimize an explicit convex upper bound over position histories by solving a separate convex problem for each single time. There is no additional interpolation loss in the infimum of this bound. It includes the full two-sided normal tube and leaves the original comparison surface fixed. In an $m$-parameter position space the worst value has a certificate at **one time** using at most $m+1$ metric or chord constraints, in addition to the given coefficient domain and landmark requirements. The value is for the convex sufficient test. A lower bound on it need not bound a less restricted nonlinear solve.

Use physical distances, keep $H$ and the material coordinates fixed, and take $R=.29866$. Use the actual first 71 links of the eleven-change motion as the reference $X_t$, followed on $[71,72]$ by its certified affine segment to the embedding inducing $H$. The second half will use the reversed exchange. Every reference pose has reach at least $.298672$.

## One convex inequality for any ordered material chord

First fix a time. For a trial position $Y$ and a pair $p\ne q$ put
$$
 A=X(q)-X(p),\qquad B=Y(q)-Y(p),\qquad
 J=dX_p,\quad L=dY_p,\quad v=J^\dagger A.
$$
Here $v$ is the unique tangent vector minimizing $|A-Jv|$ in the old position. Impose
$$
 c_{pq}(Y):=
 \frac{2R|B-Lv|-2A\cdot B+|A|^2}{|A|^2}\le 0 .                 \tag{1}
$$
The left side is convex in the entire position and the inequality is of second-order cone form. At $Y=X$ the old tangent-ball bound gives $c_{pq}(X)\le R/.298672-1<-40\,10^{-6}$ simultaneously on all pairs.

Include directional limits at the diagonal. In any smooth chart take $q=p+su$ with a unit coordinate direction $u$. Then
$$
 v=su+\tfrac12 s^2J^\dagger D^2X[u,u]+o(s^2).
$$
Consequently the limit of (1) is
$$
 \frac{R|D^2Y[u,u]-LJ^\dagger D^2X[u,u]|-2Ju\cdot Lu+|Ju|^2}{|Ju|^2}.
                                                               \tag{2}
$$
This is the [covariant curvature constraint](./R938-convex-constraints-that-control-the-actual-curvature-and-phase-metric-of-an-affine-position-change.md) with the induced connection of $X$. Taylor remainders are uniform for compact sets in spatial $C^2$. A finite collection of chart disks with compactly contained smaller disks covering the sphere suffices to parametrize pairs near the diagonal by compact sets of $(p,u,s)$ including $s=0$. Outside these neighborhoods the remaining pair set is compact already. Thus $c_t(Y)=\max c_{pq}(Y)$ including (2) is continuous in time and position for continuous $C^2$ families, and convex in $Y$ at a fixed time.

The metric test below gives immersion. A zero chord $B$ would violate (1). For a unit normal $N$ at $Y(p)$,
$$
 2R|N\cdot B|\le 2R|B-Lv|\le 2A\cdot B-|A|^2
                   =|B|^2-|B-A|^2\le |B|^2 .
$$
Hence $Y$ is an embedding and $Y(p)$ is strictly closer than any other image point to $Y(p)+sN$ for $|s|<R$. Every point at distance less than $R$ from the compact surface lies on such a normal. This proves injectivity of the whole tube and reach at least $R$.

### Price of the fixed projection

For an embedded trial $Y$ let $P$ be orthogonal projection to its tangent plane at $p$. Divide (1) by the positive factor $|B|^2/|A|^2$. The exact condition becomes
$$
 \sqrt{w^2+z^2}+a\le1,\qquad
 w=\frac{2R|(I-P)B|}{|B|^2},\quad
 z=\frac{2R|PB-Lv|}{|B|^2},\quad
 a=\frac{|B-A|^2}{|B|^2}.                                    \tag{3}
$$
Thus the costs relative to the true squared chord test are explicit. If $Y$ has reach at least $.298672$, then $w\le R/.298672$. For instance $|B-A|\le .003|B|$ and $z\le .0078$ on every pair suffice for strict (1), since
$$
 \sqrt{(.29866/.298672)^2+.0078^2}+.003^2<.99999925 .
$$
This is an example of the margin, without claiming these two inequalities for any computed update. Locally in $C^2$ near the reference, $a$ and $z^2$ are uniformly quadratic in $\|Y-X\|_{C^2}$. Indeed the reference gives a uniform lower bound on $|A|$ divided by auxiliary material distance by compactness and immersion. The same holds for $B$ near it. For $D=Y-X$, the expression $D(q)-D(p)-dD_pv$ is $O(\|D\|_{C^2}|A|^2)$ by the expansion above and compactness away from the diagonal. The projection of $A-Jv$ to the new tangent plane is also $O(\|D\|_{C^2}|A|^2)$ by the old ball test and the smooth dependence of tangent projections on full-rank matrices.

## Spectral objective and physical landmarks

For $|u|_H=1$ define the two costs and their maximum over all material unit vectors by
$$
 |Lu|^2-1,\qquad 1-2Ju\cdot Lu+|Ju|^2,\qquad
 E_t(Y)=\max_{p,u}\max\{ |Lu|^2-1,\ 1-2Ju\cdot Lu+|Ju|^2\}.     \tag{4}
$$
This uses the same affine lower estimate as [the quartic matrix test](./R940-exact-time-blocks-and-finite-spectral-witnesses-for-physical-quartic-updates.md). The second cost equals $1-|Lu|^2+|(J-L)u|^2$. Thus $E_t(Y)<1$ implies immersion and bounds the true relative spectral error. Both costs are convex functions of position.

Let $Y_t(x)=X_t+\sum_{i=1}^m x_i U_{i,t}$ where the fields are continuous into spatial $C^2$ and preserve the three material reflections. Let $C$ be a compact convex coefficient domain containing zero. Use $C_t=C$ except that the following additional convex constraints apply at the stated times. Denote by $a_t,b_t$ the signed coordinates along the positive first and second axes at the two fixed waist labels of $Y_t(x)$. Use superscript $X$ for the reference.

- At zero require $\max|Y_0(x)|\le1.49325$, $a_0-b_0\ge .89638$ and $|a_0-a_0^X|\le .0002$.
- At one require $|a_1-a_1^X|\le .0002$.
- At 72 require $x=0$.

All three domains still contain zero by the [direct diameter](./R940-tight-initial-diameter-and-a-wider-tube-test-for-the-complete-quartic-motion.md) and the [initial axial estimates](./R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md#simultaneous-displacement). Copy the first half by time reversal and the original exchange of horizontal axes and labels. The endpoint at 72 has that symmetry and induces $H$, which is invariant under the exchange. Spatial $C^2$ continuity, the comparison and the tube extend across the join for any continuous feasible controls with maximum cost below one.

Indeed $D_0\le2.9865$ and $R>.1D_0$. The first coordinate stays positive at its fixed axial label by continuity and injectivity at the opposite pair, and the same holds for the second. The recorded $a_0^X-a_1^X>.00079821520517$ implies $a_0-a_1>.000398$. In the reversed copy the short-axis half-chord therefore takes every value in $[a_0-.0001,a_0]$. Its difference from $b_0$ is at least $.89628>.3D_0$. Both axial endpoints are critical for squared radius by their reflection symmetries and immersion. Sard's theorem applied to the initial squared radius gives a half-length in this interval whose square is absent from its critical values. A congruence of the images would preserve the unique inversion center and these critical values. The [same simultaneous displacement argument](./R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md#simultaneous-displacement) gives $\delta_{\rm mat}>.3D_0$ and $\delta_{\rm E}>0$ at one time.

## Equality of the static and time-dependent values

Set
$$
 b(t)=\min\{ E_t(Y_t(x)): x\in C_t,\ c_t(Y_t(x))\le0\}.
$$
Then
$$
 \boxed{\ \max_{0\le t\le72} b(t)=
 \inf_{x(\cdot)}\ \max_t E_t(Y_t(x(t)))\ } .                  \tag{5}
$$
The infimum on the right can be taken over continuous piecewise linear controls satisfying $x(t)\in C_t$ and **strict** $c_t(Y_t(x(t)))<0$ at every time. One may require the knots to be a uniform subdivision of each unit interval by a common power of two. Allowing arbitrary continuous controls with weak inequalities gives the same infimum.

The static minima exist by compactness, with zero always feasible. For any $e>b(t)$ choose a minimizer and mix it slightly with zero. Its cost remains below $e$ and its tube constraint becomes strict since the reference has strict slack. The same coefficient vector works on a relative neighborhood of $t$ by continuity, shrinking to exclude any other exceptional time. This proves upper semicontinuity of $b$ and existence of its maximum. If $e$ exceeds that maximum, the neighborhoods just obtained cover the compact interval. Choose the uniform mesh so fine that the two intervals adjacent to each node together lie in one member of that cover, using just the one incident interval at the ends. Assign to the node the constant vector for this member. At every intermediate time both adjacent vectors work at that time, including any applicable coefficient constraints. Their linear interpolation preserves strict feasibility by convexity. This proves the upper bound in (5). The opposite bound holds at each time separately.

In particular a procedure that lowers every single-time minimum with strict room can be carried out without matching the successive minimizing positions. The proof only uses the reference at each time, including its full secant data. If $U_i$ are constant fields in time then the new positions on each subdivided link still have time degree at most four. They can be verified by the same whole-time polynomial methods.

### A single worst time and at most $m+1$ tests

Choose a maximizing time $t_*$. Keep $C_{t_*}$ fixed. A test is one ordered chord inequality, one limiting inequality (2), or one of the two costs in (4) for a specified unit tangent vector. At most $m+1$ tests suffice to recover the value in (5) from that time alone, using the common variable upper bound for the selected costs.

To prove this, let $e_n$ increase strictly to $b(t_*)$ from below. No coefficient in $C_{t_*}$ satisfies all the tests at level $e_n$. By compactness a finite subfamily already has empty intersection. Applying Helly's theorem to the individual constraint sets intersected with the coefficient domain gives at most $m+1$. At least one test is a cost constraint, since zero passes the tube constraints. Repeat a test to bring the count up to $m+1$. After passing to a subsequence the types are fixed and all tests converge by compactness of the parameter sets, including the diagonal limits. If the limiting tests could be met at a level strictly below $b(t_*)$, mix that solution slightly with zero. Then all the limiting cost tests are still strictly below $b(t_*)$ and all selected tube tests are strict. Continuity gives feasibility of the finite subfamilies for large $n$, a contradiction. The full optimum meets the limiting tests. This proves the assertion.

### Fixed comparison versus a fixed linearization

The comparison $H$ stays unchanged. For any $H$-unit vector put $s=|Ju|$. A cost cap $e$ in (4) requires
$$
   1+s^2-e\le2s\sqrt{1+e}\le 2s+se,
   \qquad e\ge\frac{(s-1)^2}{1+s}.
$$
This explains why the guide $X$ in (1) and (4) should be updated in a sequence aiming at zero. Even if an exact isometric answer exists, a single inaccurate guide gives a positive floor to this convex problem. Replacing the guide by a previously verified trajectory leaves the target unchanged. When doing so keep the same physical landmark constraints, and check strict tube slack and feasibility of zero anew. Formula (5) does not imply that such updates converge. The present reference is already feasible at zero with its [certified bound](./R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md), so this gives an initialized convex test for improvements, without claiming a new measured error.
### Exact differential relaxation on the actual input

In (4) relax only the metric problem by allowing any independent trial differential $L$ at each time and point, without requiring integration to positions or the other constraints. For fixed $H$ and $0\le e<1$, this is feasible exactly when every singular value $s$ of $J$ in the $H$ frame satisfies
$$
                 |s-\sqrt{1+e}|\le\sqrt{2e}.                         \tag{6}
$$
Necessity follows by completing the square in the first inequality above. For sufficiency set $L$ to $\sqrt{1+e}$ times the isometric factor of the polar decomposition of $J$. In the right singular frame both forms in (4) are diagonal, and (6) gives the two scalar inequalities. This construction varies continuously whenever $J,H$ do. No integrability is implied.

Even if a new comparison may be selected, one frozen guide still costs a definite amount. Denote by $b$ the original guide's best relative error against an arbitrary single comparison. For any comparison class invariant under uniform positive scaling the relaxed infimum is
$$
   e_*=\frac{r^2}{2-r^2},
       \qquad r=\frac{b}{1+\sqrt{1-b^2}} .
$$
Indeed the two squared endpoints in (6) have midpoint $1+3e$ and half-width $2\sqrt{2e(1+e)}$. After scaling the comparison by $1+3e$ this is exactly the original comparison test with tolerance
$2\sqrt{2e(1+e)}/(1+3e)=2r/(1+r^2)$ for $r=\sqrt{2e/(1+e)}$. The transformation is strictly increasing on $[0,1)$, giving the formula also for infima.

For the [original eleven changes](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#two-actual-times-nearly-attain-the-bound-before-a-twelfth-change), the verified interval $74.74843790<10^6 b<74.75$ gives
$$
             .0006984161 < 10^6 e_* < .0006984454 .
$$
In particular the first figure is a lower bound for (4) even with the two inserted segments, the prescribed $H$, arbitrarily many position variables and no curvature constraints. It concerns one unchanging guide. It is well below the one ppm target and has no force as an obstruction after updating the guide.
