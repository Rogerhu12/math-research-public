# A full exact belt passing into a non-axisymmetric positive shoulder

**Proved.** Use the [wide hyperbolic belt](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md) with its original finite trigonometric waist data, **not** the lower-regularity translated perturbation. Keep the whole exact annulus of half-width $W=.425$ for all times and continue to $W+\delta$ with a single metric for the whole motion, for some $\delta>0$. The continuation can include a smooth change of curvature sign through zero on a full circle, and end with a positive region where the common Gaussian curvature is
$$
                         .18+.008\cos(4s/C).
$$
It can also include an intervening developable strip. The enlarged belts still have reach at least $.29869$ including their edges, initial diameter below $2.978$, and both displacement tests at the original late time. This is a real position continuation with all three metric entries exact. The width $\delta$ is existential and may be very small. There is still an open outer boundary on each side.

## Uniform analytic angular data after the whole negative region

We first detail why angular analyticity survives up to $W$ for this input. Keep the two characteristic angles of the wide-belt proof in a vector $U$, their moving parameter $\xi$, and denote its density by $J$. With $D=J^{-1}\partial_\xi$ the equations have transport operators $L_\pm=\partial_r\pm\lambda D$ and analytic sources $F_\pm(U,r)$. The commutator is $[L_\pm,D]=\psi D$, $\psi=(a_r/a)\tan U_1\tan U_2$, where $a=\cosh(\lambda r)$, $\lambda=.064$. The original angle bounds give a compact analytic range, uniformly in time and radius. At $r=0$, $D=\partial_\xi$. The initial turn functions are finite trigonometric polynomials with a common positive lower bound, so changing from arclength to the normal angle is analytically invertible on neighborhoods of uniform size by the power series inverse theorem and compactness. The original dependence on time may be only continuous.

For $j\ge1$ write $M_j$ for the maximum over the two fields and the circle of $|D^j U_i|/j!$ at a given radius. For any finite truncation $M(z)=\sum_{1\le j\le n}M_j z^j$ use upper derivatives in $r$. For small $M(z)$ and positive $z$ we have
$$
               \partial_r^+ M(z)\le C M(z)+C z M_z(z),          \tag{1}
$$
with $C$ independent of $n$. Indeed differentiation along the characteristics bounds the derivative of each supremum by the source supremum. The positive-order Taylor coefficients for the differentiated $F_\pm$, summed with $z^j$, are bounded by $C_0 M/(1-C_0M)$ by analytic composition in the local variable of $D$. The corresponding estimate for $\psi$, including its constant term, is $C_0/(1-C_0 M)$ after enlarging $C_0$. In the commutator
$$
        [L_\pm,D^j]U_i=\sum_{h=0}^{j-1}D^h(\psi D^{j-h}U_i)
$$
the term with $k$ derivatives on $\psi$ has coefficient $\binom{j}{k+1}$. After division by $j!$ the multiplier of the two normalized derivatives of orders $k,j-k$ is $(j-k)/(k+1)$. This gives the second term of (1). Only nonnegative majorants are used, hence discarding higher orders is valid.

Take $z=z_0 e^{-2Cr}$, with $z_0>0$ sufficiently small that the initial sum times $e^{CW}$ stays within this range. The bound follows for every truncation by (1) and continues to $W$. These uniform factorial estimates give analyticity in the local coordinate $dy=J\,d\xi$ at fixed $r$. The physical $s$ satisfies $ds/dy=1/(ak)$ on this circle, a positive analytic function of the angles bounded away from zero. Thus $k,h$ at $W$ are analytic in the physical $s$ with common radius and analytic bounds. All their real derivatives are continuous in the motion parameter by the original continuation. Passing to slightly smaller analytic radii gives continuous dependence there by the factorial bounds.

## Angular majorant through the parabolic circle

Prescribe the meridional geodesic metric $a(s,r)^2 ds^2+dr^2$ starting with the old $a,a_r$ at $W$. Choose a smooth function $\chi$ of $(r-W)/\delta$ increasing from 0 to 1, constant near both ends and strictly increasing between those constant intervals. Put
$$
 K=-(1-\chi)\lambda^2+\chi(.18+.008\cos(4s/C)).
$$
For a simultaneous entire zero latitude one can instead first interpolate from $-\lambda^2$ to a positive constant $.18$ and then turn on the $.008$ term away from the zero. For a developable interval use two smooth steps separated by a constant zero plateau. In all cases choose the profiles so there is a single separating latitude or interval in the latter two versions. The $s$ analytic bounds for $K,K_s$ are independent of the width.

Use the following equations for $p=a_r$ and the orthonormal-frame entries of $dN\cdot dX$:
$$
 \begin{aligned}
   a_r&=p,&p_r&=-Ka,& L&=(K+h^2)/k,\\
   k_r&=h_s/a+(p/a)(L-k),&
   h_r&=L_s/a-2(p/a)h .
 \end{aligned}                                                     \tag{2}
$$
These are the [annular frame equations](./R940-an-actual-full-width-augmented-annulus-and-a-pressure-potential-at-fixed-waist-time.md) with radial speed one. They apply to $a$ depending on $s$ as well, since the connection of $(a\,ds,dr)$ is $-p\,ds$, independently of $a_s$. They are regular at the sign change since $k>0$. They involve $K_s$, but **no** $K_r$.

Here is a local construction uniform in these profiles. At any $s_0$ put $x=s-s_0$, $\tau=r-W$ and subtract the values of the four unknowns at $(s_0,W)$. In the system $Y_\tau=B(x,\tau,Y)Y_x+D_0(x,\tau,Y)$, absolute Taylor coefficients of the initial centered functions are majorized by
$w_0(x)=C_1 x/(1-C_1 x)$. The right side is majorized, when the unknowns are majorized by $w$, by
$$
               \frac{C_1(1+w_x)}{1-C_1(x+w)} .
$$
Indeed the rational denominators $a,k$ at the initial center are bounded away from zero, and all coefficients in $x,Y$ have uniform geometric bounds, including after the finitely many component sums are taken. Here $C_1$ is a new sufficiently large constant. The estimates are pointwise at every $\tau$ in the proposed interval; no Taylor expansion in $\tau$ of those coefficients is required.

The scalar equation for $w$ with this positive right side has a convergent Taylor majorant on a fixed small bidisk. For $Z=x+w$ it is $Z_\tau=C_1 Z_x/(1-C_1 Z)$, so
$$
             Z= Z_0\left(x+\frac{C_1\tau}{1-C_1 Z}\right),
             \qquad Z_0=x+w_0 .
$$
The implicit function theorem gives the analytic solution near $(0,0)$, and the integral recurrence for $w$ gives nonnegative coefficients. To see convergence of (2) explicitly, iterate the integral equation in $\tau$, beginning at the initial functions. The first increment is majorized in the $x$ coefficients for $\tau\ge0$ by the first increment of the scalar iteration. Inductively the difference of the right sides is bounded by the difference of the corresponding scalar majorants: expand the analytic products and telescope one changed factor at a time, also for $Y_x$. Integration gives the next increment estimate. The monotone scalar iterates are bounded coefficientwise by the convergent scalar solution. Thus the increments and their first $x$ derivatives converge absolutely in smaller disks. The construction is periodic by iteration on the real circle and uniform bounds around each point. The solutions depend continuously on the initial data in the indicated parameter range and differ from their initial values by $O(\delta)$, including any fixed number of angular derivatives on shrinking the disk. This proves existence throughout $[W,W+\delta]$ for all sufficiently small $\delta$, even with arbitrarily large radial derivatives of the prescribed transition.

Integrate the orthonormal frame and the position with the initial values at $W$, as in the cited annular equations. Their compatibility is (2), and periodic initial data and radial uniqueness give periodic positions and frames. Thus there is no seam period to impose. Since $K$ starts with its old value, $L$ also matches and all position two-jets agree. Reflect to the lower side. This gives spatial $C^2$ continuity in time and exact common first forms, without any assertion of pressure control for these new data.

## Geometry, including the two moving edges

On the original belt $k\ge .064/.84375$, $k\le3.285$, $|h|\le.064$. By taking $\delta$ small (2) gives $.075<k<3.286$, $|h|<.065$, $|L|<2.57$ on the new region since $(.188+.065^2)/.075<2.57$. Both $3.31 I\pm\left(\begin{smallmatrix}k&h\\h&L\end{smallmatrix}\right)$ are positive definite since $.024(3.31-2.57)>.065^2$. In particular the turn of the image of a unit speed geodesic is bounded by $3.31<1/R$ with $R=.29869$. Also $a_r>0$ for $r>0$ and $1\le a<1.0004$ on the upper half, since these strict upper and derivative bounds hold at $W$. Reflect for $r<0$.

For clarity the intrinsic short and long chord argument of the wide-belt proof still works when $a$ depends on $s$. Extend $a$ a little past the boundary and then to a complete cylinder, maintaining increase with $|r|$. A minimizing geodesic with ends on the belt stays there by $\ddot r=aa_r\dot s^2$. For intrinsic distance $0<d<\pi R$ the midpoint tangent projection gives a chord component at least $2R\sin(d/(2R))$, and a pair of closest points to a common center of distance $\eta<R$ would have component at most $2\eta\sin(d/(2R))$ by one-sided optimality. For $d\ge\pi R$ the same straight parameter segment and unchanged waist give the same comparison-cylinder separation $B(b_*)$ of that proof. The difference from $O_t+r e_3$ throughout the larger domain is at most $.027W^2+2\delta$ by the original bound and unit radial speed. Thus the separation exceeds $.5987-4\delta>2R$ for small enough $\delta$. This proves embedding and reach including both edges.

The initial diameter increases by at most $2\delta$, so for sufficiently small $\delta$ it remains below $2.978$. Marked displacement on the original labels cannot decrease. The waist is still intrinsically distinguished since $a>1$ everywhere else. Its curvature at the cited late time still distinguishes the images from the initial one, giving positive unmarked distance as in the original proof. This finishes the exact transition. An outer positive strip of this size need not close to a regular disk. That larger continuation and the global geometry of any completed caps remain open.
