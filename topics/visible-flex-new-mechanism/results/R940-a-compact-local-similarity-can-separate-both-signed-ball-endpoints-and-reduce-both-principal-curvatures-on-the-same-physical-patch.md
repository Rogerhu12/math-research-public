# A positive local similarity at a measured contact pair

Let $E$ be positive definite, let $A,C$ be two points of three-space, and put $s=(X-C)^TE(X-C)$. Choose $0<d<1$. Take $\chi=1$ for $s\le d^2$, $\chi=0$ for $s\ge1$, and $\chi=1-10v^3+15v^4-6v^5$ for $v=(s-d^2)/(1-d^2)$ in between. For $c\ge0$ use
\[
   \Phi(X)=A+(1+c\chi(s))(X-A).
\]
Choosing the fixed point independently of the support center allows a designated hard endpoint outside the ellipsoid to serve as the fixed point of the similarity on the inner ellipsoid.

Write $k=1+c\chi$, $D=X-A$, $g=\nabla\chi$, $H=D^2\chi$. The differential is $kI+cDg^T$ and its determinant is $k^2(k+cD\cdot g)$. With $\Delta=|E^{1/2}(C-A)|$, on the support
\[
  k+cD\cdot g\ \ge\ 1-\frac{15c}{4(1-d^2)}(1+\Delta).
\]
Indeed $D\cdot g=2\chi'(s)[s+(C-A)^TE(X-C)]$, $s\le1$, and the last inner product has magnitude at most $\Delta\sqrt{s}$. A positive right side makes $\Phi$ a global diffeomorphism. Each ray from $A$ maps to itself with strictly positive radial speed $k+cD\cdot g$, and the map agrees with the identity outside a compact set. The lower bound holds for every $0\le c'\le c$.

For two tangent vectors $v,w$ the ambient Hessian is
\[
 c[(g\cdot w)v+(g\cdot v)w+(v^THw)D].
\]
The normal at the image of a point with unit normal $N$ is the unit normalization of $N-c(D\cdot N)g/(k+cD\cdot g)$. The area scales by
\[
 k\,\big|(k+cD\cdot g)N-c(D\cdot N)g\big|.
\]
Thus the same map gives finite changes of the complete material two-jet and the area density through its transition.

There is also a two-by-two formula for the transition. Use the convention $II=-N\cdot X_{ij}$ and write $\gamma_i=g\cdot X_i$, $\beta_i=D\cdot X_i$, $D_\perp=D\cdot N$, $d_*=k+cD\cdot g$, $\nu=|N-cD_\perp g/d_*|$. With $H_T$ denoting $H[X_i,X_j]$, the physical forms in the same material chart satisfy
\[
 I'=k^2 I_s+ck(\beta\gamma^T+\gamma\beta^T)+c^2|D|^2\gamma\gamma^T,\qquad
 \nu II'=k\,II_s-\frac{ckD_\perp}{d_*}H_T
                   +\frac{2c^2D_\perp}{d_*}\gamma\gamma^T .
\]
Indeed the unnormalized new normal $m=N-cD_\perp g/d_*$ satisfies $(D\Phi)^Tm=kN$, $m\cdot D=kD_\perp/d_*$ and $m\cdot X_i=-cD_\perp\gamma_i/d_*$. The two signed curvature pencils follow without subtracting Cartesian second derivative columns. In particular the Hessian of the cutoff couples to curvature through the normal component of $X-A$. A fixed point lying near the tangent plane can reduce the transition cost; the size and sign are read from the displayed expression.

At fixed $c,C,E,d$, the area is a convex function of the pivot $A$, even when the transition intersects more than one part of the surface. At each source point the cofactor times the input normal,
\[
 k\{[k+c(X-A)\cdot g]N-c[(X-A)\cdot N]g\},
\]
is affine in $A$. A positive weighted sum of its norms, including a quadrature on fixed material points, is convex. This produces an exact second-order-cone upper area constraint in the three pivot coordinates. For $\chi>0$ the image of the inner plateau moves by the constant $-c\,\delta A$ under a pivot change. If both endpoints belong to this plateau, their rolling inequality and both principal curvatures there are consequently independent of the pivot. The transition and any chord with an exterior endpoint must still be read at the chosen pivot.

At the same fixed coefficient the two signed bending inequalities also admit finite convex sufficient tests in all three components of $A$. Put $m_* = d_*N-cD_\perp g$, let $P'$ have the two new material tangent columns, and set $D_{II}=k d_* II_s-ck D_\perp H_T+2c^2D_\perp\gamma\gamma^T$. Each of $m_*,P',D_{II}$ is affine in $A$. The exact signed tests are $B|m_*|\,P'^TP'\pm D_{II}\succeq0$. Choose a fixed unit normal $n_0$ and a fixed $3$-by-$2$ matrix $C_0$, and require $\alpha=n_0\cdot m_*>0$. Both affine matrix inequalities
\[
 \begin{pmatrix}
 B(C_0^TP'+P'^TC_0)\ \pm D_{II} & \sqrt B\, C_0^T\\
 \sqrt B\,C_0 & \alpha I_3
 \end{pmatrix}\succeq0
\]
suffice. This follows by taking the Schur complement and expanding the positive matrix $(\sqrt{\alpha}P'-C_0/\sqrt{\alpha})^T(\sqrt{\alpha}P'-C_0/\sqrt{\alpha})$. At a chosen pivot $A_0$, the choices $n_0=m_{*,0}/|m_{*,0}|$ and $C_0=|m_{*,0}|P'_0$ give equality of the true and supporting pencils through first order there. This specialization uses the finite bending support inequality already established for single-direction fields. The cancellation making $D_{II}$ affine for a free three-dimensional pivot is the identity $m_*\cdot D=kD_\perp$.

The area derivative in the coefficient at zero is $\int_S [\,2\chi+(X-A)_T\cdot(\nabla\chi)_T\,]\,dA$. A first-order area-preserving pivot is thus a linear condition in three variables; the finite upper bound uses the cofactor formula. If the speed bound is needed simultaneously while the pivot moves, bound $\Delta$ by a prescribed ellipsoidal radius about $C$. The admissible pivots for that bound form a convex set.

On the inner ellipsoid the first fundamental form changes to $k^2 I_s$, the second fundamental form to $k\,II_s$, and each principal curvature to $\kappa_i/k$, where $I_s,II_s$ are the original forms. For an ordered pair let $D_{PQ}=Q-P$, fix $r>0$, and write $B=2\sigma r N_P\cdot D_{PQ}-|D_{PQ}|^2$ for $\sigma=\pm1$. If both points are in the inner ellipsoid, or one equals $A$ on an open set fixed by $\Phi$ and the other is in the inner ellipsoid, the new signed violation is exactly
\[
 kB-k(k-1)|D_{PQ}|^2.
\]
The formula holds for either order and either sign. With the convention that stores a positive radial penetration $r-|Q-P-\sigma rN_P|$, first multiply the penetration by $r+|Q-P-\sigma rN_P|$ to obtain $B$. Pairs incident on the transition use the full position and normal formulas above.

A sampled ordered ball with its source in the transition also gives a convex finite row in the pivot. Denote the baseline unit normal by $n_0=m_0/|m_0|$. For a proposed pivot change $u$, the change in $m_*$ is
\[
  h=c[(u\cdot N)g_T-(u\cdot g_T)N].
\]
Require $n_0\cdot (m_0+h)\ge m_{\min}>0$ and $|m_0|\ge m_{\min}$. Then the same lower bound on the norm holds along the whole line between the two pivots. For any fixed nonzero separation direction $v$, the inequality
\[
 v\cdot[Q'-P'-\sigma r(n_0+(I-n_0n_0^T)h/|m_0|)]-r|v|
 \ \ge\ \frac{r|v|}{\sqrt{3}\,m_{\min}^2}|h|^2
\]
guarantees $|Q'-P'-\sigma rN'_P|\ge r$. Here $P',Q'$ are the actual finite endpoint positions, both affine in the pivot (a fixed hard point contributes a constant). To verify the remainder, differentiate $n(x)=m(x)/|m(x)|$ twice along $m(x)=m_0+xh$. With $h_T=h-(h\cdot n)n$ this gives
\[
 n''=[-2(n\cdot h)h_T-|h_T|^2 n]/|m|^2,\qquad
 |n''|\le(2/\sqrt3)|h|^2/|m|^2 .
\]
The squared scalar factor for unit $h$ is $1+2w-3w^2$ with $w=(n\cdot h)^2$. Taylor's integral remainder supplies the factor $1/2$. The row is affine on the left and convex quadratic on the right, and remains exact in its normal term whenever $g_T=0$.

For the upper half of a waist-reflected sphere, a cutoff supported strictly between the two hard neighborhoods extends to the lower half by reflection. If a pair crosses the reflection plane, a common fixed point in that plane gives the same chord identity when the corresponding upper points are both on the plateau. A time-continuous scalar coefficient, zero outside its assigned window and bounded by its positive-speed certificate, yields continuity in the spatial $C^2$ topology.
