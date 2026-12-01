# R1242. A whole characteristic trace is attainable on a thick noncircular mirror band of constant negative curvature

**已证明（限定范围）。** 厚非圆镜像腰带的实际双向特征边值问题可达到一整条入射函数，并给出互补返回与真实非平口。闭比较族的几何余量已付；指定帽的turn、互补全函数和全相共同metric仍须实际匹配。

Take the ellipse of semiaxes $1.8,1$. Let $q$ be its positively oriented arclength divided by $f_0$, where $2\pi f_0$ is its perimeter. Choose $q=0$ at a major vertex. If $\kappa_E(q)>0$ denotes the curvature, put $a_0=1/\kappa_E$. Both functions have period $\pi$, and $f_0\int_0^{2\pi}a_0^{-1}\,dq=2\pi$. Set $h=.60$. On the full annulus $-h\le s\le h$ consider the metrics
$$
 g=ds^2+r(s)^2dq^2,\qquad r=f\cosh(ks),\qquad K=-k^2,\quad k>0 .
$$
Both $f$ and $k$ are fixed across the material movie. Reflection of the arms will be a physical reflection in the plane of the middle circle. The construction reaches a prescribed whole upper-rim characteristic function and its reflected lower-rim partner. It simultaneously computes the complementary upper trace. There is a scalar turning compatibility when the circumference parameter is prescribed too.

## The two-ended equations

Use $X=F_s,\ Y=F_q/r,\ n=X\times Y$, and orthonormal second-form entries $A,M,C$ with $C>0$. Gauss gives $A=(M^2-k^2)/C$. Write $v=r'/r$ and introduce
$$
 P=(M+k)/C,\qquad Q=(M-k)/C,\qquad U=P/k,\quad V=Q/k .
$$
Thus $C=2/(U-V)$ and $M=k(U+V)/(U-V)$. Substitution in $C_s=M_q/r+v(A-C)$ and $M_s=A_q/r-2vM$ gives
$$
 U_s-\frac{kV}{r}U_q=-vV(1+k^2U^2),\qquad
 V_s-\frac{kU}{r}V_q=-vU(1+k^2V^2).                              \tag{1}
$$
Indeed $A-PM=-kP$ and $A_q-PM_q=QC P_q$; the first source before division by $k$ is $-vQ(1+P^2)$. Prescribe
$$
 U(h,q)=a(q),\qquad V(-h,q)=-a(q).                                \tag{2}
$$
Here $a$ is any real $\pi$-periodic positive function in a sufficiently small $C^{10}$ neighborhood of $a_0$. These data enter at opposite ends of a band of fixed length $1.20$.

For all sufficiently small fixed $k$, uniformly for $f$ in a neighborhood of $f_0$, (1)–(2) have a unique solution in a bounded Lipschitz neighborhood of $(a,-a)$. Starting from $(a,-a)$, freeze both transport velocities and both right sides at the preceding iterate. Integrate the first scalar equation backwards from $h$ and the second forwards from $-h$, on the circle. On a fixed zeroth-order ball the sources have size at most $Bk^2$, since $|v|\le hk^2$. On a first-derivative ball of size $B_1$ their angular derivatives are at most $B k^2 B_1$, and the velocity derivatives are at most $BkB_1$. With $L=2h$, the new uniform bounds are therefore $\|a\|_\infty+LBk^2$ and $e^{LBkB_1}(\|a'\|_\infty+LBk^2B_1)$. Use fixed bounds larger than $2+2\|a\|_{C^1}$ and then choose $k$ small. Subtract two successive solves along the same new characteristics. The velocity difference is bounded by $Bk$ times the preceding zeroth-order difference and multiplies a bounded first derivative. The source difference is bounded by $Bk^2$ times the preceding difference. The uniform-norm contraction factor is at most $LB(kB_1+k^2)<1/2$ after one reduction of $k$.

For each fixed $2\le j\le9$, differentiate the frozen equations $j$ times. The highest frozen velocity derivative multiplies a bounded first derivative of the new iterate with coefficient $O(k)$. The first derivative of that velocity multiplies the new derivative of order $j$ with coefficient $O(jkB_1)$. The other transport products use orders at most $j-1$. The highest frozen source derivative has coefficient $O(k^2)$. Thus, for a constant depending on the previously fixed lower bounds,
$$
 B_j^{\rm new}\le e^{C_j kL}
 \big(\|a\|_{C^j}+LC_j+LC_j(k+k^2) B_j^{\rm old}\big).
$$
Choose bounds and decrease $k$ successively for this finite list. Interpolation with the uniform contraction gives convergence with at least seven angular derivatives. Equation (1) gives station derivatives. For parameter derivatives the linearized equations have the same two left transports. The changes in velocity multiply the bounded first derivatives of the solution with coefficients $O(k)$, and the changes in the two unknowns inside the source have coefficients $O(k^2)$. Thus integration along the fixed characteristics gives a contraction for the coupled zero-boundary linear source problem. Subtract this differentiated solution from a difference quotient. The remainder tends uniformly to zero by the uniform higher bounds, the Taylor formula, and convergence of first spatial derivatives on each slightly lower order. The contraction absorbs the unknown error. This works recursively, spending at most one spatial derivative at each differentiation. It gives the first $f$ and first two $k$ derivatives used below, with at least two angular derivatives left. All these estimates are on the complete real material interval.

Uniqueness gives $V(s,q)=-U(-s,q)$ and half-periodicity in $q$. Uniformly $U=a+O(k), V=-a+O(k)$ in $C^2_q$, so $U-V>0$. At the middle $M=0$ and $C_m=1/U(0,q)>0$. For a closed plane middle curve require
$$
 f\int_0^{2\pi} C_m(q)\,dq=2\pi.                                  \tag{3}
$$
At $k=0$ the left side is $f\int a^{-1}dq$, with strictly positive $f$ derivative. Thus the implicit theorem determines $f$ near $f_0$ for every $a,k$ above. At fixed $f=f_0$ one can instead achieve $U(h)=\lambda a$ by solving for the single positive multiplier $\lambda$ near one: its turning derivative at the reference is $-2\pi$. A cap which specifies both its radius $r(h)$ and the absolute function $U(h)$ must still satisfy (3) with $f=r(h)/\cosh(kh)$.

Develop the middle plane curve from curvature $C_m$, speed $f$, and an initial tangent. Its tangent angle increases by exactly $\pi$ per half period. Its translation over the second half cancels the first. The curve is strictly convex since its tangent turns monotonically once; alternatively it is $C^2$ close to the ellipse. Take $X=e_z$ there, with $n=e_z\times Y$ pointing to the convex side. Since $r'=M=0$, the angular Gauss–Weingarten equations are precisely the frame equations of this plane curve. The metric, (1), and the algebraic Gauss equation give a flat Euclidean frame-and-position connection. Develop it from the given curve and frame on the universal cover. Its Euclidean monodromy is the identity by the actual middle data. Spatial reflection across the middle plane realizes $s\mapsto-s$ by uniqueness. The angular half period acts by a half rotation about the vertical axis through the plane-curve center. The solution extends to a fixed slight enlargement of the band: take the two computed functions at each edge as ordinary simultaneous Cauchy data and integrate both characteristic equations outward. The same iteration estimates suffice on that extension. As $a\to a_0,\ k\to0$, we have $C\to1/a_0,\ M\to0,\ A\to0$ and $f\to f_0$. The frame equations and the Cartesian second-derivative formulas give $C^2$ convergence on the enlarged band to the vertical ellipse cylinder.

## The complementary physical output

Differentiating (1) at $k=0$, with the upper input $a$ fixed, gives throughout the band
$$
 U(s)=a+\frac{k(h-s)}{f}\,aa'+O(k^2),\qquad
 V(s)=-a-\frac{k(h+s)}{f}\,aa'+O(k^2).
$$
Using the selected $f(k)$ in the first-order terms changes only the remainder. Both remainders are uniform, for example in $C^2_q$ on the bounded input class above. Therefore
$$
 V(h)=-a-\frac{2kh}{f}aa'+O(k^2),\qquad
 C(h)=\frac1a-\frac{kh}{f}\frac{a'}a+O(k^2),\qquad
 M(h)=-\frac{k^2h}{f}a'+O(k^3).                                  \tag{4}
$$
The exact complementary function is the one returned by (1)–(2).

The physical rim departs from a plane. Along each fixed material angle, $X_s=A n$ with $A=-k^2a+O(k^3)$ and $n_s=-AX-MY=O(k^2)$. Since $X(0)=e_z$, its horizontal part is $-k^2sa n(0)+O(k^3)$. The exact identity $|X|=1$ and the positive vertical sign give, with the middle plane at height zero,
$$
 F_z(h,q)=h-\tfrac16 k^4h^3 a(q)^2+O(k^5).                        \tag{5}
$$
The oscillation of $a^2$ is bounded away from zero near $a_0$, so this height varies for small positive $k$. Any plane containing the rim would be uniquely determined by three noncollinear points and invariant under its vertical-axis half-turn. Such a plane is horizontal or vertical. The horizontal projection of the rim contains three noncollinear points near those of the original ellipse. This excludes a vertical plane and the varying heights exclude a horizontal one. Both physical exits are consequently nonplanar.

## A closed geometric comparison

Let $E$ be the convex ellipse body, $\rho=.44$, and let $E_i$ have planar support function $h_E-\rho$. Its radius of curvature is the original one minus $\rho$, and the original minimum is $1/1.8>\rho$. Thus $E_i$ is smooth strictly convex, its greatest radius from the center is $1.8-\rho=1.36$, and $E_i+\rho B^2=E$. Choose fixed small $\eta,\zeta>0$ with $\eta+\zeta<.010$. Choose a smooth nonnegative convex defining function $\Phi$ with $\{\Phi\le1\}=E_i$, nonzero gradient at level one, and $\Phi=0$ on a small central disk. For example compose the convex gauge with a smooth nondecreasing convex function zero near zero, strictly increasing near one, normalized to equal one at one. Define
$$
 K_0=\{(x,z):\Phi(x)+\eta^{-4}[(|z|-h-\zeta)_+]^4\le1\},\qquad
 B=K_0+\rho B^3 .
$$
The boundary of $K_0$ is $C^3$: the horizontal or vertical gradient is nonzero along the level. Its cylindrical portion for $|z|\le h+\zeta$ parallels outward to exactly the desired ellipse cylinder on $\partial B$. The outward parallel map $x\mapsto x+\rho n_{K_0}(x)$ gives a closed $C^2$ boundary. Its two-sided reach is at least $\rho$. For offsets of $\partial B$ by a signed distance $\sigma>-\rho$, the normal feet in $K_0$ lie at positive distance $\rho+\sigma$ from the offset points and are unique by convexity. Distinct offset levels are distinct distance levels of $K_0$, and the differential has positive principal stretches. This proves the full product assertion across the side and both caps, including the flat cap interiors. Its diameter satisfies
$$
 D\le 2\rho+\sqrt{(2\cdot1.36)^2+4(h+\eta+\zeta)^2}<3.87.
$$

Use the true development on $|s|\le h$, first continuing it within $|s|<h+\zeta$ as above. On those actual cylindrical coordinates multiply its Cartesian difference from the reference by a smooth cutoff equal to one through a neighborhood of $[-h,h]$ and zero before leaving the reserve. Keep the rest of $\partial B$. The complete resulting field is $C^2$ close to $\partial B$ and is an embedding. Its normal map on $[-.405,.405]$ is $C^1$ close to the nonsingular compact normal product of the reference. Finitely many uniformly invertible coordinate neighborhoods give injectivity for nearby footpoint–offset pairs, and compact positive separation controls the other pairs. Thus the new closed surface has two-sided reach $>.400$ and diameter $<3.90$ after restricting $a,k$ once.

Carry the material clock $q\mapsto q+\pi t/2$ over the entire exact band, $0\le t\le1$. Extend it as a smooth material diffeomorphism using a station cutoff for the angular shift in the cylindrical reserve. On a small disk interior to the unaltered flat upper cap add an arbitrarily small smooth nonnegative outward bump with coefficient $t$, positive on a smaller disk and disjoint from the material cutoff. Its volume increase at time one is strictly positive by integrating the height on the flat cap. Hence the endpoint images have positive Hausdorff distance modulo all Euclidean motions: isometries preserve enclosed volume, and a sequence of registrations with error tending to zero admits a convergent subsequence by boundedness of the translations and compactness of the orthogonal part. Uniformly small choice of the bump keeps the tube and diameter margins at all phases. Relabeling does not affect the image tube.

The two midsection labels $0,\pi$ move to $\pi/2,3\pi/2$. Their initial and final pair distances tend to $3.6$ and $2$ as $a\to a_0,\ k\to0$. The maximum paired error after any rigid motion, including a reflection, is at least half the absolute distance change. Thus $\delta_{\rm mat}>.79$, $D_0<3.90$, and the reach is $>.400$ at all phases. The metric on the complete band is the same at every phase. These closed comparisons have unrestricted cap metrics.

For an actual recipient cap one inputs $a=P(h)/k$ in absolute units; its radius fixes $f=r(h)/\cosh(kh)$. The turning condition (3) and the complementary function $Q(h)/k=V(h)$ must then hold. For a compatible geodesic-polar collar its $r,r'$ at the seam must agree. Its angular connection then recovers the matching frame and position from a single common frame and point once the entire $C,M$ functions agree. Equality of $K$ gives the matching $ss$ entry by Gauss. The cap must itself close and preserve one metric through all phases. Equations (1)–(5) give an actual full-function nonlinear trace selection, an independently determined complementary output, and a test on proposed cap traces. The global cap equation and a common metric there remain open.
