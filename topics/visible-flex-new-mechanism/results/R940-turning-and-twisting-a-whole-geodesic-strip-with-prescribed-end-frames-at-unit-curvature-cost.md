# Turning and twisting a whole geodesic strip with prescribed end frames at unit curvature cost

**Proved.** Here is a way to replace a family of controlled space curves by strips with one exact metric, including when the curves have nonzero torsion. It gives a sufficient condition for building transverse connections between moving pieces, such as the two sides of the [wide U](R940-every-path-between-two-marked-points-of-a-wide-U-passes-the-chord-test-in-every-other-pose.md). It permits the connection to leave the old solid's exterior, as required by the [two-mark test](R940-the-wide-U-must-release-its-core-or-enter-the-central-gap-even-with-two-marks.md) if one retains the old source length and avoids the central gap.

Let $Y$ be a family of length $L$ unit speed curves with orthonormal frames $(E,T,N)$ satisfying
$$
       Y'=E,\quad E'=aN,\quad T'=mN,\quad N'=-aE-mT .                          \tag{1}
$$
The curves, frames and controls are continuous jointly on $0\le u\le L$ and a compact pose interval. Assume $a$ is not identically zero at any pose. A first sufficient condition at prescribed cost $B>0$ is
$$
                  a\ge0,\qquad a^2+m^2<B^2 .                               \tag{2}
$$
In particular (2) works with ordinary curvature and signed torsion of curves of positive curvature. A broader condition below permits changes of sign.

For every $\delta>0$ there is a **fixed** width $2w>0$ and a family of $C^3$ immersions on $[0,L]\times[-w,w]$, continuous in $C^3$, with the following properties.

* The metric $H^2 du^2+dx^2$ is independent of pose. The middle $x=0$ is a unit speed geodesic. More than $1-\delta$ of the area has strictly negative Gauss curvature.
* On the whole strip the position and the two first derivatives are within $\delta$ of $Y,E,T$ respectively, evaluated at the same $u$. All absolute principal curvatures are less than $B$.
* Near each end $u_j=0,L$ the strip is exactly
$$
               Y(u_j)+(u-u_j)E(u_j)+xT(u_j).                               \tag{3}
$$
  The pose of each flat end is exact. Thus matching ends can also be identified to form a periodic strip.
* If the curves are embeddings of reach uniformly greater than $1/B$, the strips can be taken embedded with reach greater than $1/B$, including the edges. The same assertion applies to periodic data on a circle with the corresponding reach hypothesis on the closed curves.

Here is the more general hypothesis. Put
$$
  D_\pm=\{(v,z):v^2+z^2\le B^2,\ \pm v\ge0\}.
$$
It suffices that some continuous $p(u)\in(0,1)$, independent of pose, satisfy
$$
                     (a,m)\in {\rm int}\,[pD_++(1-p)D_-] .                \tag{4}
$$
Condition (2) implies (4) by taking a constant $p$ sufficiently close to one. Indeed for $M=\sqrt{B^2-m^2}$ one can use first coordinates $a+(1-p)M$ and $a-pM$ with second coordinate $m$ in both halves. They have the required strict signs and lie strictly inside the disk when $0\le a<pM$. This also proves (4) whenever $-(1-p)M<a<pM$. In particular all families with $4a^2+m^2<B^2$ are allowed, regardless of the signs of $a$, subject to the nonstraightness requirement.

## 1. Uniform freedom in the six endpoint equations

Fix the initial frame and position at each pose. Vary $(a,m)$ on the open interval. Infinitesimal changes of the two controls rotate the remaining curve and frame about the two tangent-plane axes through $Y(u)$, in directions $T(u)$ and $E(u)$ up to signs. This follows by inserting the generator of the frame ODE at $u$ and transporting the rest by the resulting rigid motion. In spatial infinitesimal rotation and translation coordinates the columns therefore have the form
$$
                      (v,Y\times v),\qquad v=T,E
$$
up to signs. These give an invertible change of endpoint differential coordinates since the endpoint displacement is the translation plus the rotation crossed with the endpoint position.

Suppose $(A,C)$ annihilates the columns on a nonempty open arc where $a\ne0$. Then
$$
                           A+C\times Y=\lambda N .
$$
Differentiate and take the scalar product with $E$. This gives $\lambda a=0$, so the field is zero there. A nonzero rigid velocity cannot vanish on this nonstraight arc. Hence the two columns over the interval span six-space. Multiply their transpose by a fixed continuous weight, positive on the interior and zero at the two ends, and use the resulting six paired variations of the controls. Their differential in these coordinates is the positive definite weighted Gram matrix. It is uniformly invertible by compactness. Denote the six coefficients by $c$ and the varied controls by $b_c=(a_c,m_c)$. On a fixed small ball of $c$ they still satisfy (4) strictly, uniformly over all poses and stations. The endpoint map is smooth in $c$ with continuous derivatives jointly with pose.

## 2. A fixed curvature profile with arbitrary prescribed mean controls

We give the details of attaining both averages with a single material curvature function. Use some $\rho<B$ close to $B$. For each sign choose finitely many vectors of length $\rho$ in the corresponding **open** half-plane, with full-dimensional convex hull $P_\pm$. They can be chosen to satisfy
$$
                          b_c\in{\rm int}\,[pP_++(1-p)P_-] .                \tag{5}
$$
In fact (4) has uniform positive support-function slack on the compact set of parameters and unit test directions. The convex hulls of the open half-circle samples approximate the half-disks in support function by taking a fine mesh and $\rho$ close to $B$.

Write the sample vectors as
$$
           v^\pm_j=\rho(\pm\cos\theta^\pm_j,\sin\theta^\pm_j),
                      \qquad |\theta^\pm_j|<\pi/2 .
$$
There exist positive weights $\alpha^\pm_j$, summing to one for each sign, smoothly dependent on $(p,b_c)$, such that
$$
                   b_c=p\sum_j\alpha^+_j v^+_j+
                              (1-p)\sum_j\alpha^-_j v^-_j .
$$
Indeed minimize over $z\in\mathbb R^2$
$$
 p\log\sum_j\exp(z\cdot v^+_j)+(1-p)\log\sum_j\exp(z\cdot v^-_j)-z\cdot b_c .
$$
The support slack gives coercivity, and the Hessian is positive definite since each positive-weight covariance has full rank. Its minimum supplies the normalized exponential weights by the gradient equation and smooth dependence by the implicit function theorem. On the compact parameter set all weights have a common positive lower bound.

Divide $[0,L]$ into many small equal cells. Freeze $p,b_c$ at the midpoint in each cell. Split the cell into two subintervals of relative lengths $p,1-p$ fixed in the material. In each subinterval leave equal short flat gaps at the ends with total relative length $\mu$, taking $0<\mu<\delta/2$. On the remaining interval, called a pulse, use the increasing affine coordinate $s\in[0,1]$. Set
$$
      d=s(1-s),\qquad D=d/(d+\xi),\qquad \xi>0 .
$$
For that sign use a smooth angle $\theta(s)$ obtained from the successive constant values $\theta^\pm_j$ on lengths $\alpha^\pm_j$. Round each jump by a fixed smooth step on a short interval centered at the moving break. Choose one common width of rounding, well below the lower bound on the weights. The range stays strictly inside $(-\pi/2,\pi/2)$.

Prescribe on the middle of each pulse the second form entries
$$
       k=\pm\rho D^2\cos\theta,\qquad m_*=\rho D^3\sin\theta,\qquad
                         n=\mp\rho D^4\cos\theta .                          \tag{6}
$$
Their determinant is $-\rho^2 D^6$, independent of **both** the controls and $c$. The shape norm is at most $\rho$ since the matrix is the product on the left and right by $\operatorname{diag}(D,D^2)$ of a symmetric matrix with eigenvalues $\pm\rho$. Set all three entries to zero in the gaps.

The cell averages of $(k,m_*)$ approximate the two prescribed midpoint controls arbitrarily accurately, including the first derivatives with respect to $c$. To check the derivative assertion first take $D=1$. Replacing a jump by the translated smooth step contributes a fixed integral correction independent of the break location. The resulting derivative in the weights is exact. At fixed rounding width the derivatives of the integrands with respect to the weights are bounded. Taking $\xi$ small gives the approximation also for $D^2,D^3$ by their convergence to one in $L^1$. The gap factor $1-\mu$ can be made arbitrarily close to one. All three choices are uniform over cells and poses. In particular the active sign intervals and all gap edges are pose independent.

## 3. Exact endpoint recovery

Integrate (1) with controls $(k,m_*)$ and the original initial data. For sufficiently small fixed mean errors, followed by sufficiently short cells, the positions, frames and their derivatives in $c$ are as close as desired to those for $b_c$, uniformly over $u$, the poses and the small $c$ ball. Indeed the ODE is affine in the controls. Freeze the solution at the beginning of a cell of length $l$. The increment differs from $l$ times the vector field there using the cell means by $O(l^2)$, by uniform bounds on the controls and on the solution. For the comparison ODE with $b_c$ one also pays $l$ times the modulus of continuity of the controls on that cell. The same proof applies to the enlarged ODE of parameter derivatives since it is affine in the controls and their parameter derivatives together. At fixed pulse choices all those coefficients are bounded independently of the cell count. The sums of the mean errors times $l$ are at most $L$ times their uniform bound. In comparing the enlarged equations the propagation matrices at the cell starts can use the bounded prescribed means and mean derivatives there, with the $O(l^2)$ remainders allowed to depend on the fixed rounding. Iteration gives the asserted uniform convergence with the stated order of choices.

Take endpoint coordinates by the displacement and a local logarithm of the frame difference relative to the desired endpoint. By Section 1 the derivative of the comparison map at $c=0$ has a uniformly bounded inverse. On a sufficiently small fixed ball, preconditioning by that inverse leaves the derivative of the new map within $1/2$ of the identity, and the residual at zero smaller than half the ball radius. The contraction theorem gives a continuous choice of $c$ with the exact endpoint. Its norm can be made arbitrarily small. Thus the actual positions and frames are close to those of the prescribed curves, and the two ends have exactly the required poses. At this stage the metric data $-\rho^2D^6$ and the lengths of the cells, pulses and gaps have not changed at all.

## 4. Integrating across the width

For completeness use the [transverse transport argument](R940-a-longitudinal-twist-between-two-flat-seats-has-sharp-unit-curvature-cost.md) with (6). On each pulse put
$$
       H=1+\tfrac12 \rho^2 x^2D^6,\qquad g=H^2du^2+dx^2,
       \qquad K=-\rho^2D^6/H ,
$$
and take $H=1$ in every gap. For pulse length $l_p$ set $Y_*=x/l_p$, and write the unknown orthonormal second form as
$$
 k=d^2 A,\quad m_*=d^3 F,\quad n=d^4 G,\qquad
 G=(F^2-\Lambda^2/H)/A,\quad \Lambda=\rho/(d+\xi)^3 .
$$
At $Y_*=0$ take the values from (6), using the continuous quotients at the ends. In particular $|A|=\rho\cos\theta/(d+\xi)^2$ is bounded below. The Codazzi equations $(Hk)_x=(m_*)_u+H_x n$, $(H^2m_*)_x=H n_u$ reduce to
$$
\begin{split}
 A_{Y_*}&=(3d'F+dF_s)/H+(H_{Y_*}/H)(d^2G-A),\\
 F_{Y_*}&=(4d'G+dG_s)/H-2(H_{Y_*}/H)F .
\end{split}
$$
The two variables $(F\pm\Lambda/\sqrt H)/A$ are distinct and diagonalize the derivative matrix. Indeed in $(A,F)$ the matrix is
$$
              \frac dH\begin{pmatrix}0&1\\-G/A&2F/A\end{pmatrix}
$$
with eigenvalues $d/H$ times those two variables. Each new variable has the other one's speed factor. Terms from explicit differentiation of $\Lambda,H$ are smooth. The factor $d$ keeps both endpoint stations fixed along characteristics.

Here the initial data on each closed pulse lie in a compact smooth family, even as the pose varies, since the rounding width was fixed. The short-time transport construction in the cited proof gives a common positive interval of $Y_*$ on both sides. Briefly, restrict to a compact neighborhood with the two variables separated and $A$ away from zero. Iterated linear transports freezing the preceding speeds and sources stay there with common bounds through three station derivatives on a short interval, by differentiating along the characteristics. The supremum difference contracts by a constant times the interval length using the common first derivative bound. Interpolation and the transport equations give existence and continuous dependence through two derivatives. Either sign of $A$ is allowed. With finitely many positive pulse lengths we obtain a fixed positive physical width.

Integrate the transverse frame and position equations from (1) on the middle, with $E$ longitudinal, $T$ transverse and $N$ the normal. Explicitly the equations are
$$
    X_x=T,\quad E_x=m_*N,\quad T_x=nN,\quad N_x=-m_* E-nT.
$$
The Gauss and Codazzi equations propagate $X_u=HE$, $E_u=-H_xT+HkN$, $T_u=H_xE+Hm_*N$, $N_u=-HkE-Hm_*T$ from $x=0$. The second form and first derivatives vanish at each pulse end, and $H-1$ vanishes through order five there. Thus integration joins in $C^3$ to the flat gaps and gives (3). Shrinking the width preserves the curvature bound and gives the stated approximation on the whole strip. Its negative curvature area fraction tends to $1-\mu$ as the width shrinks.

## 5. The optional reach assertion

The metric tends to the Euclidean metric through its first derivatives as the width decreases at any fixed pulse choice. We may use a sequence of approximations with errors tending to zero and widths tending to zero. In the width choice at each stage require the full Euclidean second derivative in any unit parameter direction to have norm at most $B'<B$, with $B'$ fixed strictly between $\rho$ and $B$. This is possible by (6), the small connection coefficients and continuity. Consequently for nearby labels the chord length is at least $(1-o(1)-O(l))l$ for parameter distance $l$. At a nearest label of a center at distance $b_*$ the one-sided derivative condition along the label segment toward a second nearest label and Taylor's formula give squared chord at most $b_* B'l^2$. This holds up to the boundary of the rectangle and also on local lifts in the periodic case. It excludes two sufficiently close distinct nearest labels whenever $b_*$ is at most some fixed number greater than $1/B$, chosen below both $1/B'$ and the uniform lower reach bound of the curves.

For labels staying apart, a failure along this sequence gives, by compactness, two distinct longitudinal stations at one limiting pose with the same image, or two distinct nearest points of the limiting curve at distance no greater than that fixed number. Indeed the entire narrow strips converge in position to the corresponding curves. Both alternatives contradict the hypotheses. This proves the assertion for sufficiently accurate approximations.

This construction supplies a positive width at a fixed metric. The widths need not stay bounded below as the approximation error in position and frame tends to zero. Conditions on the free sides of a strip used on a closed surface remain separate.
