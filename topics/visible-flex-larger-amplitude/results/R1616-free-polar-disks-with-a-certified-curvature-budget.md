# R1616. Freely prescribed polar disks with a certified curvature budget on the matched sphere

Keep the metric, the zero-time sphere and the two material poles of R1594 and R1599. On the material disk $r\le R=3/4$ write $z=x+iy$ and $D=1+\gamma^2z\bar z$ with $\gamma=3/5$. Its metric is $dx^2+dy^2+\gamma^2(x\,dx+y\,dy)^2$. A convergent power series in one complex variable prescribes a full spatial disk. The following bounds apply uniformly over that entire set of data:
$$
 H(\zeta)=\sum_{j\ge0}H_j\zeta^j,\qquad |H_0|\le 1/11,\qquad
 \sum_{j\ge1}|H_j|(1.52)^j\le .020 . \tag{1}
$$
Every word in (1) gives an actual real analytic isometric immersion on a neighborhood of the closed material disk, unique up to rigid placement in the construction below. The disk is embedded and its full signed normal tube through $|t|\le1.174$ is embedded. The construction admits nonseparable data, including odd angular components. The inequalities concern the physical disk and its tube at finite amplitude.

## The complex equation for the real second form

In Cartesian material coordinates put $A=II_{xx}$, $B=II_{xy}$ and $C=II_{yy}$ and use the normal for which the second form is positive definite. With $s=\gamma/\sqrt D$, its determinant is $s^2$. Directly from $\Gamma^k_{ij}=\delta_{ij}\gamma^2x^k/D$, the two Codazzi equations read
$$
 A_y=B_x-\gamma^2(xB+yC)/D,\qquad B_y=C_x+\gamma^2(xA+yB)/D. \tag{2}
$$
Define $L=(B+is)/A$, so $C/A=L\bar L$. In the expression $A(L_y-\bar L L_x)$, use $AC-B^2=s^2$, differentiate it in $x$, and use $s_x=-\gamma^2xs/D$, $s_y=-\gamma^2ys/D$. Equation (2) gives
$$
 L_y-\bar L L_x=\gamma^2(1+L^2)(x+y\bar L)/D.
$$
Conversely the real and imaginary parts recover both equations (2) because $\operatorname{Im}L>0$. Put $\mu=(L-i)/(L+i)$ and $h=\mu/D$. Complex differentiation gives
$$
 \mu_z+\bar\mu\,\mu_{\bar z}=\frac{\gamma^2}{D}\mu(\bar z-\bar\mu z),
 \qquad h_z+D\bar h\,h_{\bar z}=-2\gamma^2 z|h|^2 . \tag{3}
$$
Both equations are regular at the rotational reference $\mu=0$; the identity follows by rational substitution there as well.

## Convergence over the complete disk

Treat $z,w$ as independent complex variables with $w=\bar z$ on the real surface. Impose $h(0,w)=H(w)$, put $k(z,w)=\overline{h(\bar w,\bar z)}$ and set $D=1+\gamma^2zw$. The complexified equation is $h_z=-Dk h_w-2\gamma^2zhk$ with its coefficient-conjugate, variable-interchanged partner for $k_w$. These data are prescribed on a complex coordinate line; they are not values along a real radius or fitted rim samples.

To see exact coefficient solvability, let $h_d$ be the homogeneous part of total degree $d$. At degree $d-1$ the only appearance of an unknown degree-$d$ coefficient on the right is $-k(0,0)\partial_w h_d$. Starting from the coefficient of $w^d$ in (1), solve in order of increasing $z$ exponent; the factor at the next unknown is the positive integer exponent of $z$. Reflection of the coefficients supplies $k_d$ and satisfies the partner equation. This constructs all orders without dividing by a small curvature component or presupposing any convergence.

Let $S(t)=\sum_{j\ge0}|H_j|t^j$ and take the nonnegative scalar majorant
$$
 F(0)=|H_0|,\qquad
 F'=\frac{S'(t)+2\gamma^2tF^2}{1-(1+\gamma^2t^2/2)F}. \tag{4}
$$
Coefficientwise, $z,w\preccurlyeq z+w$, $zw\preccurlyeq(z+w)^2/2$. The two series $h,k$ are each majorized by $F(z+w)$. Indeed (4) gives the required derivative majorant, while $F(w)\succeq S(w)$ bounds the initial coefficients. Induct first on homogeneous degree and then on the $z$ exponent as above, using $|k(0,0)|$ for the current degree's single transport term. The reflected series has the same majorant. Picard iteration or the positive coefficient recursion for (4) yields its nonnegative power series. On $0\le t<1.52$ its bootstrap $F(t)\le.14$ improves to
$$
 F(t)\le\frac1{11}+
 \frac{.020+\gamma^2(1.52)^2(.14)^2}{1-(1+\gamma^2(1.52)^2/2).14}<.137 .
$$
For example, iterate the integral form with the denominator expanded in nonnegative powers of $F$; this same bound holds for every iterate on the real interval and their coefficientwise limit. Thus $h,k$ and all derivatives converge on compact subsets of $|z|+|w|<1.52$. This includes an open neighborhood of the material disk. The construction depends continuously in every smaller analytic norm on $H$ in the weighted norm in (1).

On the real disk $k=\bar h$, $|\mu|\le(1+.36R^2).14=.16835$. The positive matrix
$$
 II=\frac{\gamma}{\sqrt D(1-|\mu|^2)}
 \begin{pmatrix}|1-\mu|^2&-2\operatorname{Im}\mu\\
 -2\operatorname{Im}\mu&|1+\mu|^2\end{pmatrix}
$$
has determinant $\gamma^2/D$ and solves (2). The disk is simply connected, so integration of the Gauss–Weingarten system gives the real isometric immersion after prescribing a frame and position at the center. The largest eigenvalue of this covariant matrix in the Euclidean $x,y$ chart is $s(1+|\mu|)/(1-|\mu|)$. The smallest eigenvalue of the actual first form in the same chart is one. Both physical principal curvatures are consequently positive and bounded by $.6(1+.16835)/(1-.16835)<.844$.

## Tubes, two poles and finite rigidity witnesses

Every pair of points in the material disk is joined within it by a minimizing unit-speed geodesic of length $L\le 2(.776)$. For this assertion extend the reference paraboloid smoothly and completely; along a geodesic its intrinsic distance to the pole is convex, since the Hessian in the unit angular direction is $r_s/r>0$. A segment crossing the pole also satisfies the disk bound. The upper length estimate follows from the path through the pole.

Set $c=.844$. Under the constructed immersion the tangent of such a geodesic turns by at most $c|u-v|$ between any two arclength values. Writing $\Delta$ for its endpoint chord and integrating the tangent pairings yields $|\Delta|^2\ge 2(1-\cos(cL))/c^2>0$ for $L>0$. For either unit normal $N$ at its starting point, $|\langle N,T(u)\rangle|\le\sin(cu)$ because $cL<\pi/2$. Therefore $|\langle N,\Delta\rangle|\le(1-\cos(cL))/c$. Every normal offset at distance $|t|\le1.174<1/c$ is strictly closer to its own foot than to every other disk point. The immersion is an embedding, its differential on the signed tube is nonsingular, and different signed offsets never coincide. This proof uses only the finite curvature bound and the given intrinsic cap distances.

Take two independently chosen paths of data in (1), starting at $H=0$ on both disks. Prescribe their pole separation by the R1599 physically macroscopic stroke, increasing by $4.71$, always retaining the R1599 bound $d(t)>4.24$. The pole-centered balls of radius $.776+1.174$ contain the complete respective signed tubes, so the tubes are disjoint for arbitrary cap poses. As in R1599 the true initial whole diameter satisfies $11.386<D_0<11.74$. Any whole completion earns material displacement at least $4.71/2>.2D_0$ by the two material poles. If the lower terminal constant coefficient is real and nonzero, its curvature eigenvalues at the pole are $\gamma(1-H_0)/(1+H_0)$ and $\gamma(1+H_0)/(1-H_0)$. Their product is $.36$ and they differ. R1599 proves that the only initial points with this Gaussian curvature are the two umbilic poles. The terminal cap therefore forces positive image displacement for every embedded whole completion, including arbitrary Euclidean reflections in the image comparison. Continuous paths of coefficients give strong spatial $C^2$ continuity by the uniform analytic margin and frame integration.

The linear coefficient $H_1\ne0$ already distinguishes these data from the centered, axis-aligned separable R1599 disk or any material rotation of it: that disk's Cartesian second form is invariant under the material half-turn, while the first derivative of the tensor at the pole in the construction has a nonzero odd part. In fact $h_{\bar z}(0)=H_1$ and $h_z(0)=-\overline{H_0}H_1$. The first differential is nonzero whenever $H_1\ne0$. This also excludes a rigid congruence respecting the half-turn registration.

These results supply exact freely variable two-dimensional rim fields while keeping the original material metric, time interval and macroscopic pole labels fixed. They do not assert that a complete intervening annulus realizes those boundary fields, or that a completed annulus has the same signed tube.

[Physical upper and lower cap developments through the two slope drops](../notes/2026-12-10-r1616-free-polar-disks-through-the-second-drop.md) measure the remaining annular and waist errors for the same finite inputs.
