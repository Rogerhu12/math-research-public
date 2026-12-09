# Scaling a centered graph donor while keeping its complete planar ports

Take a complete disk in its Euclidean material coordinates, $E=dx^2+dy^2$. Let $u$ be radial with $du=w(r)dr$ and let $z$ be an actual nonradial donor height. Assume both are constant near the outer port and that the original horizontal map $P$ agrees with the identity there, with
$$
DP^TDP=h_{1,1}=E+du^2-dz^2>0.
$$
Here a square denotes a symmetric tensor product. This is the planar-development step of the [centered Hu donor](R940-two-quantitative-profile-and-port-screens-for-the-full-smooth-Hu-phase-mechanism.md). The following statements apply to the same actual pair $(u,z)$ on its fixed domain. A newly solved height is a different input.

**No common multiplier of the two profiles.** Put $h_t=E+t(du^2-dz^2)$. There is no $t>0$, $t\ne1$, for which $h_t>0$ and a positively oriented planar development has the same outer port. Indeed its area would be the area $A_0$ of the original disk, by the boundary formula for the signed Jacobian. This equality already holds at $t=0,1$. Write
$$
Q=|Du|^2-|Dz|^2,\qquad S=|Du\wedge Dz|^2.
$$
On an interval of positive definiteness the area integrand and its second derivative are
$$
f(t)=\sqrt{1+tQ-t^2S},\qquad f''(t)=-\frac{Q^2+4S}{4(1+tQ-t^2S)^{3/2}} .
$$
Three equal area values contradict strict concavity unless $Q=S=0$ everywhere. In that case $du^2=dz^2$; the height is constant on each circle, including the flat subregions. Positive definiteness at the endpoints suffices by convexity. An oriented rigid motion of the whole outer port has the same boundary area.

The same proof quantifies the planar area error. If $h_s>0$ on $[0,\max(1,t)]$, set $M(x)=\max_s\det h_s(x)$ there. The departure of the area of $h_t$ from $A_0$ has sign $1-t$ and magnitude at least
$$
\frac{t|1-t|}{8}\int\frac{Q^2+4S}{M^{3/2}}\,dx\,dy .
$$
For $0<t<1$ this follows from the concavity gap between $0$ and $1$; for $t>1$ use $1$ as the intermediate point between $0$ and $t$. This integral needs the actual height before it can give a numerical ppm bound.

**Two independent scales.** Assume smooth data. Let $a,b>0$ scale the squared radial and donor heights separately and set $h_{a,b}=E+a\,du^2-b\,dz^2$. There is an exact test for a second development. Put $A=\det D^2u$, $B=\det D^2z$ in the Euclidean material coordinates and assume $A$ is not identically zero. The Gauss equation gives
$$
K(h_{a,b})\det(h_{a,b})^2=aA-bB+abW,\quad
W=-|Dz|^2 A-|Du|^2 B+(Du\cdot Dz)\operatorname{cof}(D^2u):D^2z .
$$
One verification uses the graph $(x,y,\sqrt a\,u,\sqrt b\,z)$ with spacelike first form in signature $(3,1)$. The normal-pairing matrix on its two vertical coordinates, after orthogonal projection away from the graph tangent, is
$$
\frac{1}{\det h_{a,b}}
\begin{pmatrix}1-b|Dz|^2&\sqrt{ab}\,Du\cdot Dz\\ \sqrt{ab}\,Du\cdot Dz&-1-a|Du|^2\end{pmatrix}.
$$
Contracting with the two scaled Hessians gives the formula. The original development has $W=B-A$. Thus a second flat pair must satisfy $a(1-b)A=b(1-a)B$ at every point.

For a nonradial original height the exceptional possibility has a completely determined number $0<k<1$:
$$
B=kA,\qquad
k=\frac{\int |Dz|^2}{\int |Du|^2}
 =1-\frac{\int|DP-I|_F^2}{\int|Du|^2},
\qquad b=\frac{a}{k+(1-k)a}.
$$
To see the first equality for $k$, extend each gradient by zero past the outer port and integrate the Hessian determinant against $|x|^2$. Twice integrating by parts gives $\int |x|^2\det D^2f=-\int|Df|^2$. The energy identity for $P$ follows by taking the trace of its prescribed metric and integrating $\operatorname{tr}(DP-I)$, whose integral is zero by the outer data. Equality $k=1$ would force $P$ to be the identity and hence $dz^2=du^2$. The exceptional case $B\equiv0$ forces $Dz=0$ by the same weighted identity. If $a=1$, the flatness equation and $A\not\equiv0$ give $b=1$.

Conversely, if the pointwise proportionality $B=kA$ holds for the original nonradial donor and the given $a,b$ satisfy this relation, flatness of $h_{a,b}$ follows exactly. Positivity can be checked by
$$
 b\left[\frac{z_r^2}{1+a w^2}+\frac{z_\theta^2}{r^2}\right]<1
$$
off the center and by its smooth Cartesian limit at the center. A flat positive metric on the simply connected disk has a single-valued oriented development, normalized on the outer flat collar. Its local diffeomorphism with the identity boundary is a global disk diffeomorphism by degree. The lifted graph is therefore embedded as a disk. For half-turn symmetric data, uniqueness of the normalized development implies the same half-turn equivariance and a centered inner port.

This exceptional family has $b<1/(1-k)$ and supplies a direct nonlinear construction test on an actual donor. No pointwise Hessian proportionality has been established for the published Hu profile. Even if it holds, a usable closed installation still requires the material amplitude, unmarked motion and tube of the same complete movie. Changing the shape of $u$ or $z$ lies outside the scaling test.

## The complete flat inner port excludes the exceptional proportionality

For the centered Hu donor assume also that $Du=Dz=0$ on the inner flat disk and that $w^2$ becomes positive arbitrarily close to its outer radius $r_->0$. These are the port and active-interval conditions here. Only $(a,b)=(1,1)$ gives a flat positive horizontal development for the same nonradial $z$.

Indeed the mean value theorem gives radii $r_j\downarrow r_-$ with $w(r_j)w'(r_j)>0$. This permits infinitely many type changes near the port. On such a circle $U=D^2u$ is definite with the sign of $w$: its two eigenvalues are $w'$ and $w/r$. Under the exceptional proportionality, $Z=D^2z$ would also be definite all around that circle with one sign. But
$$
\int_0^{2\pi} Z(e_\theta,e_\theta)\,d\theta
=\int_0^{2\pi}\left(\frac{z_r}{r}+\frac{z_{\theta\theta}}{r^2}\right)d\theta
=\frac1r\int_0^{2\pi} z_r\,d\theta .
$$
Consequently some point has $z_r$ of the sign of $Z$. At that point $w z_r\operatorname{tr}(U^{-1}Z)\ge0$, including when $U$ is negative definite. Dividing the original flatness equation by $\det U$ and inserting $\det Z=k\det U$ gives
$$
0<1-k=|Dz|^2+k w^2-w z_r\operatorname{tr}(U^{-1}Z)
\le |Dz|^2+k w^2.
$$
The right side tends uniformly to zero at the inner flat boundary. The contradiction uses only a sequence of complete definite circles. It therefore covers the accumulating type changes in the published profile. [Hu, abstract and Proposition 2.3](https://hexagonmath.org/pdf/2611.00534v1).

Re-solving the nonlinear equation with a new angular height or a changed radial profile shape remains available.
