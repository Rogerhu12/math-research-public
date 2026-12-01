# A complete same-initial-metric family with exactly constant physical area

Let $X_\tau$ be the literal R453 family with 6c751 controls, and let $A_\tau$ be its physical area, including all four marked disks. For $0\le\tau\le1$, define
$$
s_\tau=\sqrt{A_0/A_\tau},\qquad Y_\tau=s_\tau X_\tau.
$$
The six seam-matched charts are compact and immersed for every phase by R453. Their area elements are positive. Thus $s_\tau$ exists, is continuous, equals one at zero, and inherits the time differentiability of the area integral. Multiplication by the same scalar on all charts preserves their seams and the injectivity of each surface. The induced form at time zero is still the literal complete metric 03bc, and $\operatorname{area}(Y_\tau)=A_0$ at every phase. Each reach scales by $s_\tau$, and the initial diameter is unchanged. At the two endpoints the positions coincide with the endpoint-balanced family in [the endpoint proof](2026-12-01-3f95-r456-physical-endpoint-area-balance.md). Its material lower bound and its distinguished endpoint chord inequalities therefore apply without knowing any interior scale factors.

## Uniform numerical evaluation

In the rotating variable $\phi=u-h$, the unmarked physical radial and angular tangents have degree at most two in normalized time. The initial Legendre controls are combined exactly over binary rationals. For $V=X_v$ and $U=X_\phi$ form
$$
d_\tau=|V_\tau\times U_\tau|^2=\sum_{k=0}^8 d_k\tau^k .
$$
Radial derivatives of its coefficients use the two actual radial second derivatives $V_v$ and $U_v$. The rotation and azimuth shift preserve the angle integral. At each point the identity
$$
\sqrt{d_\tau}-\sqrt{d_0}=
\frac{d_\tau-d_0}{2\sqrt{d_0}}
-\frac{(d_\tau-d_0)^2}{2\sqrt{d_0}(\sqrt{d_\tau}+\sqrt{d_0})^2}
$$
makes the first term a polynomial in time after integrating over the common spatial domain. The remainder is nonpositive. Using a positive lower bound $m$ for $d_0$ and a uniform upper bound $b$ for $|d_\tau-d_0|$, the source encloses the remainder between zero and
$$
-\frac{b^2}{2m^{3/2}(1+\sqrt{\max(0,1-b/m)})^2}.
$$
All eight nonconstant Bernstein coefficients of $d_\tau-d_0$ at each angular node contribute to $b$. Each has angular degree bounded by $D=4(1+\max(4,k_{\mathrm{native}},k_{\mathrm{XYZ}}))$. Applying trigonometric Bernstein to its second derivative encloses its absolute maximum from the nodes by division by $1-(\pi D/n)^2/2$.

For every radial interval choose a fixed positive $\lambda$ with $|d_0/\lambda-1|\le r<1$ on the entire angle circle. In the angular integral of $d_k/(2\sqrt{d_0})$, multiply the degree-$D$ numerator by the inverse-square-root expansion through $p=\lfloor(n-1)/D\rfloor-1$. The resulting trigonometric polynomial has degree below $n$. Its normalized integral is its average on the uniform $n$ nodes. All omitted coefficients of the binomial series have magnitude at most one, so both the exact angular mean and the nodal mean pay a tail bounded by the geometric sum $r^{p+1}/(1-r)$ times the appropriate leading norm. The same argument evaluates the unperturbed initial area with the square-root expansion. At the angular nodes radial integration intersects a direct interval with the interval-midpoint mean plus $\Delta v$ times the range of its first derivative divided by eight. Each coefficient includes its own outward angular allowance. For the four actual disks, an upper bound $L$ for the unmarked differential at all times comes from the sum of the norms of its three time powers; the absolute perturbation of area in planar units is at most $2L\eta+\eta^2$ where $\eta=0.000696$. Disk radii are below 0.0099, and both phase contributions are paid in the area difference.

The integrated eight-degree polynomial uses 32 exact rational time subintervals and outward Bernstein control intervals on each. If $a_-,a_+$ enclose $(A_\tau-A_0)/A_0$ for the whole time interval and $e$ is the R453 whole fixed-form bound, the source returns
$$
\operatorname{reach}(Y_\tau)\ge .367/\sqrt{1+\max(0,a_+)},\qquad
\frac{1-e}{1+a_+}g_*\preceq I_{Y_\tau}\preceq\frac{1+e}{1+a_-}g_* .
$$
This source compares the new physical family with the original complete fixed form. Exact equality of the total areas supplies one integral condition. The size of the remaining metric and geometry errors requires the bounds for this same physical family.

The local independent check used the separate actual exterior 7ea073bc and a nonzero three-time-control field. At five Gauss radial points, 512 independent azimuths and six times on each smooth chart, all direct area differences lay within the coefficient and concavity enclosure. The six observed endpoint changes on the tested subinterval ranged from -4.862e-6 to +3.103e-6. The production entry first checks the exact R453 exterior, reference, discovery archive, full field, and initial metric. A whole-family number for that input requires its actual run.
