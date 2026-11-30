# R1226. A finite bending of one thick flat space annulus with congruent nonplanar exits

This is a new fixed metric following R1225. Its width is $L=3$, and both end clocks vary. The whole annulus has a continuous family of genuinely different embedded images. Every member realizes the same full metric, and every member has a two-sided signed normal product of radius $.467$ on the annulus. Its diameter is less than $4.64$. A quarter shift combined with a small physical change has material displacement greater than one fifth of its initial diameter and strictly positive unlabelled displacement **on the annulus**. One explicit ambient isometry exchanges the two exits, including the parameter transition and both position jets. A closed isometric cap has yet to be supplied.

## 1. Symmetric clocks and a physical parameter

Write $f=\operatorname{length}(\text{ellipse with semiaxes }2,1)/(2\pi)\in(1.541,1.543)$, $h(u)=\sqrt{4\cos^2u+\sin^2u}$, $\rho=4/h^3$, $W(u)=\int_0^u(h-f)$, $J=W+h'$. Then $J'=\rho-f$. Let $\bar u=u+\pi/2$. For $0\le t\le1$ put
$$
 q_0(u)=u+tJ(u)/f,\quad q_1(u)=u+tJ(\bar u)/f,\quad
 p=f(q_1-q_0)/L,\quad\psi=\arctan p,\quad
 q=(1-w/L)q_0+(w/L)q_1 .
$$
All $q$'s have degree one. Both $q_i'$ are positive. The two physical end densities $\rho_0=fq_0'=(1-t)f+t\rho$, $\rho_1=(1-t)f+t\rho(\bar u)$ have the same integrals. The metric is fixed once for all as $dw^2+f^2dq^2$ on $[0,3]\times S^1$. It is independent of $t$.

In the first quadrant let $c=\cos2u$, $s=\sin2u$. The difference $W(u)-W(\bar u)$ is symmetric about $\pi/4$, and its derivative is $3\cos2u/(h(u)+h(\bar u))$. Integrating on its increasing half gives
$$
 .474s \le W(u)-W(\bar u)\le .5s.
$$
Indeed $3\le h(u)+h(\bar u)\le\sqrt{10}$ and $s'=2\cos2u$. Thus
$$
 .465t s\le p\le t k(|c|)s,\quad
 k(x)=\tfrac13[1.5(1/\sqrt{2.5+1.5x}+1/\sqrt{2.5-1.5x})-.474],\quad k(1)=.592 .
 \tag{1}
$$
The right side is increasing in $|c|$. The positive lower bound uses the minimum of the sum of reciprocal square roots at $c=0$. The function $p$ is odd under $u\mapsto-u$, invariant under $u\mapsto\pi/2-u$, and changes sign under $u\mapsto\bar u$.

Solve on the quadrant
$$
 \phi(0)=\phi(\pi/2)=0,\qquad
 (\operatorname{atanh}\phi')'=-\tan(\psi+\phi).
 \tag{2}
$$
There is a unique solution in $0\le\phi\le .20s,\ |\phi'|\le.40$. For existence, clamp a trial Lipschitz function to this interval in the undifferentiated right hand side, integrate once, and choose the unique additive constant making the integral of the hyperbolic tangent zero. Integrating the hyperbolic tangent gives a continuous compact self-map of the sup-norm compact convex set of endpoint-zero functions of Lipschitz constant at most one. Schauder yields a concave nonnegative fixed point. Its upper obstacle is a strict supersolution in the open quadrant. With $B=.20s$, we need $4B>(1-B'^2)\tan(\psi+B)$. Convexity gives $\tan B\le.203s$ and (1) reduces the assertion to
$$
 k(|c|)(1.1624-.3224c^2)<.597+.03248c^2 .
$$
For $|c|$ in $[0,.55],[.55,.80],[.80,1]$, evaluate $k$ at the right endpoint and the remaining decreasing factor at the left. The barrier beats the fixed point at any positive interior maximum of $\phi-B$. It is therefore inactive, and concavity plus the endpoint slopes of the barrier give the asserted derivative bound.

For two solutions in this interval subtract (2), test by their difference, and apply the Dirichlet Wirtinger inequality $\int V^2\le\frac14\int V'^2$. The left derivative in $\phi'$ is at least one; the right derivative in $\phi$ has magnitude at most $\sec^2(\arctan(.592)+.20)<1.85$. Thus the difference vanishes. The same coercive Dirichlet inequality for the linearized scalar two-point equation gives a bounded inverse from $C^{0,\alpha}$ to $C^{2,\alpha}$ for any fixed $0<\alpha<1$: the regular scalar equation has a unique initial-value solution, and its missing initial derivative has nonzero terminal response by coercivity. The analytic implicit function theorem on this interval gives real-analytic dependence on $t$, also locally across its two endpoints. By uniqueness the solution is symmetric about $\pi/4$. Extend $\theta=-\phi$ by odd reflection at both axes. The smooth ODE with the same initial slope gives the analytic joins. Thus $\theta(\bar u)=-\theta(u)$ and $\theta''=(1-\theta'^2)\tan(\psi-\theta)$ on the entire period.

A useful lower estimate on the true slopes follows from the midpoint symmetry. For $0\le u\le\pi/4$, integrating (2) backwards gives $\phi'(u)\ge\tanh(.2325t c)\ge.228t c$. Integrating from zero first improves $\phi\ge.114t s$, and using (2) once more yields $|\phi'|\ge\tanh(.2895t |c|)$ on the quadrant. In particular, with $Z=-\theta'$ and $\ell=\sqrt{1-Z^2}$,
$$
 \sqrt{.84}\le\ell\le\operatorname{sech}(.2895t|c|).
 \tag{3}
$$

## 2. Actual Cartesian periods and reciprocal exits

Use $n=(\cos u,\sin u,0)$, $T=(-\sin u,\cos u,0)$, $P=-Zn+\ell e_z$, $N=\ell n+Ze_z$. Define
$$
 Y=\cos\theta\,T+\sin\theta\,P,\quad
 X=-\sin\theta\,T+\cos\theta\,P,\quad R=X+pY .
$$
They satisfy $Y\times X=N$, $Y'=aN,\ X'=-paN,\ R'=p'Y$ with $a=-\ell/(\cos\theta+p\sin\theta)<0$, by direct differentiation and (2). Integrate $\Gamma_0'=\rho_0Y$ and put $\mathcal F(w,u)=\Gamma_0(u)+wR(u)$. The horizontal integrand changes sign after a half-turn; the vertical integrand is odd about the quadrant axes. All Cartesian positions and frames are truly periodic. With $d=q_u$ the actual material derivatives are
$$
 F_q=fY,\quad F_w=X,\quad
 F_{qq}=faN/d,\quad F_{wq}=-paN/d,\quad F_{ww}=p^2aN/(fd).
 \tag{4}
$$
In particular the three metric entries equal $(f^2,0,1)$ for all $t$, including both rims. At $t>0$ the two boundary curves are nonplanar: their horizontal projections are strictly convex of turning number one because $\det(Y_{xy},Y'_{xy})=-a\ell\cos\theta>0$. The half-turn has equal opposite heights; a containing plane would have to be horizontal. Its height derivative $\rho_i\ell\sin\theta$ is nonzero in the open quadrant.

Set $A(x,y,z)=(-y,x,-z)$. Then $N(\bar u)=AN(u)$, $Y(\bar u)=AY(u)$, $X(\bar u)=-AX(u)$, $R(\bar u)=-AR(u)$. Since $\rho_0(\bar u)=\rho_1(u)$ and $\Gamma_1'=\rho_1Y$ for $\Gamma_1=\Gamma_0+LR$, there is a constant translation with $\Gamma_0(\bar u)=A\Gamma_1(u)+b$. The affine isometry has a unique fixed point because $1$ is not an eigenvalue of $A$. Taking this as origin, smoothly in $t$, yields the exact identity
$$
 F(L-w,q+\pi/2)=AF(w,q).
 \tag{5}
$$
Here $q(L-w,\bar u)=q(w,u)+\pi/2$ as degree-one lifts. This is a true transition law for all six jets, including the sign of the mixed derivative. It halves the cap boundary-value problem. Identifying these boundaries in the material atlas alone would not build an embedded torus.

## 3. All signed normal products on the whole annulus

Fix $r=.467$. The actual inner normal centers are $F-rN$. Let $k_0(0)=0$ and $k_0'=pa$. This primitive is periodic by the reflection symmetries; it decreases from zero to its minimum in the first quadrant, and $k_0(\bar u)=k_0(\pi/2)-k_0(u)$. For a constant $v$ extend the affine ruling to $w=v+r k_0(u)$. Then the true inner-center ring has derivative
$$
 \frac{d}{du}\{\mathcal F(v+r k_0(u),u)-rN(u)\}
 =[\rho_0+w(\rho_1-\rho_0)/3 +r a(1+p^2)]Y .
 \tag{6}
$$
Indeed $N'=-aY+paX$. The parameter $v$ of every actual center lies in $[0,3-r k_0(\pi/2)]$. We prove positivity of the bracket on the *full* extended ring for every $v$ in this interval. This is stronger than the local focal test on the physical portion.

By the quarter-turn symmetry it suffices to take $c=\cos2u\in[0,1]$ in the first quadrant and $v=0$: there $\rho_1-\rho_0\ge0$, and the opposite quadrant exchanges the two extremal $v$'s. Let $j=1-c^2$, $m=4/(2.5+1.5c)^{3/2}$, $M=4/(2.5-1.5c)^{3/2}$, $D(c)=.020+.20k(c)$. The bounds $\cos\phi\ge1-.020s^2$, $|\sin\phi|\le.20s$ give
$$
 |a|(1+p^2)\le\frac{\ell[1+k(c)^2j]}{1-D(c)j},\qquad
 |k_0(u)|\le\frac{.296(1-c)}{1-D(1)j}.
$$
The second inequality integrates $|pa|\le .592\sin(2u)/(1-D(1)j)$ on $[0,u]$, where $\sin2x$ increases. Hence the needed sufficient scalar inequality is
$$
 (1-t)f+tm >
 .467\left[
 \frac{e[1+k(c)^2j]}{1-D(c)j}
 +\frac{(M-m).296(1-c)}{3[1-D(1)j]}
 \right].
 \tag{7}
$$
For $.90\le t\le1$ take $e=(1+.26^2c^2/2)^{-1}$ by (3) and lower-bound the left side by $m$. For $t\le.90$ take $e=1$ and the lower bound $.90m+.10(1.541)$. For transparency, the following is a finite rational verification of (7) with uniform intervals of width $.001$. The square root lower rounding $l(x)$ and upper rounding $h(x)$ mean respectively $\lfloor 10^8\sqrt{x}\rfloor/10^8$ and $l(x)+10^{-8}$. The floor is the integer square root of $\lfloor 10^{16}x\rfloor$. Every other operation in the displayed bounds is rational. For $i=0,\ldots,999$ set
$$
 A=i/1000,\quad B=(i+1)/1000,\quad j_0=1-A^2,\quad U=2.5+1.5B,\quad V=2.5-1.5B ,
$$
$$
 m_0=4/[U h(U)],\quad M_1=4/[V l(V)],\quad
 k_1=[1.5(1/l(U)+1/l(V))-.474]/3 ,
$$
$$
 C=\frac{1+k_1^2j_0}{1-(.020+.20k_1)j_0},\qquad
 T_0=\frac{(M_1-m_0).296(1-A)}{3[1-(.020+.20\cdot.592)j_0]} .
$$
The two comparisons are $1000m_0>467[C/(1+.0338A^2)+T_0]$ and $1000(.90m_0+.1541)>467(C+T_0)$. For an alternate reproducible check the complete loop is
```python
from fractions import Fraction as Q
from math import isqrt

def lo(x):
    return Q(isqrt(x.numerator * 10**16 // x.denominator), 10**8)

for i in range(1000):
    a, b = Q(i,1000), Q(i+1,1000)
    j = 1-a*a
    u, v = Q(5,2)+Q(3,2)*b, Q(5,2)-Q(3,2)*b
    m, M = 4/(u*(lo(u)+Q(1,10**8))), 4/(v*lo(v))
    k = (Q(3,2)*(1/lo(u)+1/lo(v))-Q(474,1000))/3
    C = (1+k*k*j)/(1-(Q(20,1000)+k/5)*j)
    T = (M-m)*Q(296,1000)*(1-a)/(3*(1-Q(1384,10000)*j))
    assert 1000*m > 467*(C/(1+Q(338,10000)*a*a)+T)
    assert 1000*(Q(9,10)*m+Q(1541,10000)) > 467*(C+T)
```

These are interval bounds on the analytic functions, not point samples of the immersion. We now use the strict bracket in (6) to control every pair of points in space. For any $u_*$,
$$
 N(u_*)\cdot N(v)=\ell(u_*)\ell(v)[\cos(v-u_*)+\tau(u_*)\tau(v)],\quad \tau=Z/\ell .
$$
Here $|\tau|\le.40/\sqrt{.84}<.437$. By (2), $|\tau'|=|\tan(\psi-\theta)|/\ell<1.01$. Possible zeros have $|\cos(v-u_*)|<.192$; in each of the two such angular windows the derivative of the cosine has constant sign and magnitude greater than $.98$ while $|\tau(u_*)\tau'(v)|<.442$. Hence there are exactly two simple zeros, one on either side of $u_*+\pi$. The derivative of $N(u_*)\cdot Y(v)$ is $a(v)N(u_*)\cdot N(v)$. Thus this function has exactly one maximum and one minimum. It vanishes with negative derivative at $u_*$, so its sign in the following full turn is first negative and then positive. Any of the complete closed center rings (6), whose speed coefficient is strictly positive, has its unique maximum in the direction $N(u_*)$ at $v=u_*$ (here $v$ denotes its angular variable). The supporting value is common to *all* rings: it is $N(u_*)\cdot\Gamma_0(u_*)-r$, since $N\cdot R=0$.

Let $K$ be the closed convex hull of the actual inner centers at this phase. It follows that every center $P=F(w,u)-rN(u)$ lies in its supporting plane with normal $N(u)$. Every point of the associated ray $P+dN(u)$ for $d>0$ has $P$ as its unique nearest point of $K$, by the supporting half-space inequality. If two signed products $F(w,u)+\sigma N(u)$ and $F(w',v)+\sigma' N(v)$ coincide with $\sigma,\sigma'>-r$, project this same point onto $K$. Its distance is both $r+\sigma$ and $r+\sigma'$, its nearest point is both centers, and its normal is both unit directions. The horizontal longitude of $N$ then forces $u=v$ and the nonzero ruling forces $w=w'$. In particular the annulus is embedded, including the boundary, and its whole two-sided open normal product of radius $r$ is injective. The strict physical part of (6) yields the nonsingular differential as well, since the absolute nonzero principal curvature in (4) is $|a|(1+p^2)/(fd)$. Equivalently, every point has a real exterior supporting half-space and an interior tangent ball from $K+r\overline B$, establishing the complete signed normal-chord inequality between any two materials of the annulus. This concerns its surface normal, including the boundary limit; it does not assert a bound for the additional conormal directions of a manifold with boundary.

## 4. Diameter and the two displacement witnesses

Write $H_t(e)=(1-t)f+t h(e)$ for the support of the planar convex curve with the same first-exit angular density. The upper exit uses its quarter-turn. At each end the actual horizontal support in unit direction $e$ is at most $H_t(e)+.064$ with the corresponding rotation. In detail set $g=\cos\theta-1$. Then $Y_{xy}=\cos\theta\,T-g'n$ and $|g|\le .020\sin^2 2u$. On the first quadrant integrate the first component from the $y$ axis and the second from the $x$ axis, as in R1225 §4. At the first exit the positive excesses over the reference point of the same $u$ obey
$$
 \delta x\le.020\{(1-t)f+t(.89+1.5)\}<.048,\qquad
 \delta y\le.020\max(f,2.06)<.0413 .
$$
Here $\max\rho\cos u<.89$, $\int\rho'\cos u=1.5$ and $\rho\sin u\sin^22u\le16\cos^2u/(1+3\cos^2u)^{3/2}<2.06$ as in R1225. Convexity, symmetry and $\sqrt{.048^2+.0413^2}<.064$ give the support bound in every direction. At the rotated end use (5). Vertical variation of either end is at most $.20[(1-t)f+4t/3]$, since $\int_0^{\pi/2}\rho\sin2u=4/3$. The ruling height obeys $0<R_z=\ell(\cos\theta+p\sin\theta)\le1$ (the two terms in the product $p\sin\theta$ have opposite sign). For two points on opposite ends the horizontal separation is therefore at most $2(1-t)f+t\sqrt{10}+.128$, by $h(u)+h(\bar u)\le\sqrt{10}$, and the vertical separation is at most $3+.20[(1-t)f+4t/3]$. The norm of this affine pair of bounds is convex in $t$; at $0$ and $1$ it is less than $4.64$. Two points on the same end have separation at most $\sqrt{4.128^2+.309^2}<4.15$. The annulus lies in the convex hull of its two end curves, so these bounds control *every oblique diameter* and $D_{\rm ann}<4.64$. In particular $.467>.1D_{\rm ann}$ at every phase.

At $t=1$ the lower exit still has the ellipse density $\rho$ and its two axes carry the original labels $0,\pi/2$. Its two semiwidths satisfy $x_0-y_0>.992$ by exactly the lower-exit integral in R1225 §4:
$$
 (x_0-y_0)-1=\int_0^{\pi/2}g[2\rho(\sin u-\cos u)-\rho'(\sin u+\cos u)]\,du.
$$
The possible negative contribution is confined to $\pi/2-u<.18$ and bounded by $4(.18)^3/3$. Half-turn pairs have equal heights. A pure material quarter shift on this member has optimal rigid-motion material displacement at least $x_0-y_0$ by the triangle inequality for the two opposite chords. This strict margin exceeds $.20D_{\rm ann}$.

To obtain an actual change of image as well, let $I(t)=\int_{\Gamma_0}|\partial_s^2\Gamma_0|^2 ds$. It is real analytic by the physical construction, including at $t=0,1$, and has the same value on both boundary components by (5). At zero it equals $2\pi/f$ for a round circle. For every $t>0$ the exit is nonplanar and its length is $2\pi f$. Its arclength derivative has mean zero. The vector-valued periodic Wirtinger inequality gives $I(t)\ge f^{-2}\int |\Gamma_0'|^2ds=2\pi/f$, where the prime in this inequality is the arclength derivative. Equality would leave only the first sine and cosine in the tangent and, upon integration, would put the whole curve in an affine plane. Hence $I(t)>2\pi/f$. Consequently $I$ is nonconstant and $I(1-\eta)\ne I(1)$ for every sufficiently small $\eta>0$, by isolation of the zeros of a nonconstant analytic function. An ambient congruence of two compact embedded annuli must carry their topological boundary curves to one another, even allowing reflections and exchange of the two curves. Their computed energies rule out such congruence at these two amplitudes. The infimum of their Hausdorff distance over ambient rigid motions is then strictly positive: translations in a minimizing sequence are bounded, and the orthogonal part is compact.

Explicitly use movie parameter $s\in[0,1]$ and the same fixed material metric with embeddings
$$
 (w,q)\longmapsto F_{1-\eta s}(w,q+\pi s/2).
$$
By strong $C^2$ continuity and the strict chord margin at $\eta=0$, for all sufficiently small fixed $\eta>0$ the optimal material displacement at the two endpoints still exceeds $.20D_0$. The image displacement just proved is strictly positive for these same $\eta$. The bound $.467>.10D_0$ for the two-sided normal product holds throughout the movie. The parameter is chosen once, not sent to zero in a metric refinement. The metric is exact before any refinement on this annulus.

## 5. The remaining cap problem

For this band the two boundary positions, both differential frames, and all second derivatives are exactly paired by (5), at every amplitude and every material phase. A cap on one side with the common fixed intrinsic metric and actual matching $C^2$ data yields its second copy by $A$ and the prescribed quarter deck. They still must avoid each other and the side, give a global signed normal product on the closed surface, and preserve the required diameter and material bound. The boundary energy in §4 detects shape for the annulus. For the closed surface its two seams cease to be topological boundary components; a geometric way of identifying them or another closed-image witness is needed. The convex parallel body in §3 supplies the stated supporting balls. Its unprescribed remaining boundary generally has only $C^{1,1}$ regularity and does not supply an isometric bending cap. In particular no ordinary round cap is attached to the nonplanar boundary by a rigid motion here.

## 6. Actual complete public rational certificate

The entire rational loop above was executed on public Actions in [run46524890123](https://github.com/Rogerhu12/math-research-public/actions/runs/46524890123), attempt1, from the immutable complete source commit `f01fb0cf7e8529deede1ad98a8b7b027a7d7ddc3`. The original process PID was3163. Its actual summary returned at2026-11-30T22:13:45.319140+00:00:1000 requested and1000 completed intervals,2000 exact comparisons, all strictly positive, zero failures. The exact minimum margins occur at interval769 for the upper parameter range and interval758 for the lower parameter range. Both complete rational numerators and denominators are retained in [the unchanged original small result](../notes/2026-11-30-r1226-complete-rational-normal-product-actual.json).

The complete original rational report is `r1226-proof-output/complete-original-rational-intervals.json`,682419 bytes, Git blob `97dca9f28cadd01399964a45745a9824da500fcc`, SHA256 `3c8f30d0366ab8008786322bf31ef256aa3f4d218daed15dcaa461e7cb53d718`. It retains every original interval, both exact margins and the source identities. It is preserved without splitting or content truncation in the actual [complete artifact15429730126](https://github.com/Rogerhu12/math-research-public/actions/runs/46524890123/artifacts/15429730126),252366 bytes, archive digest SHA256 `4e47921341389710998af95220d1b1c7702e6b3be67ea3dd1a6a91efbd1cb15d`. This large raw original and its binary archive were not read back through the small-file interface.

The full reproducible source and parameters are public at that original source commit under `.github/publication/visible-larger-r1226-proof/`: `complete_rational_certificate.py`9214B/Git83359b8d6d937af7e26c39573d006cf005d5fe03, `parameters.json`748B/Gite5a6e3105285deca42b8c824d9043f79a029e859 and `request.json`2007B/Git0a524933b30d5cf1767e41a75f07ed9e0dda3a7d. The pinned complete workflow is `.github/workflows/visible-larger-r1226-full-rational.yml`,2797B/Git70ffe76412bdb41afc4ccb5dced3bb8ca0dd7d3e. The unchanged17583B original manuscript used for this execution is also there, Git67b5fa4d43c639704aac7aa4ca19fd0f5f5dee9c; this section only adds the actual execution record.

The producer performed an actual ordinary main pull at2026-11-30T22:13:48.802628+00:00 to92e933013c97ab68b55c614bf32f97054c8d5bf6 and verified both original README blobs unchanged. Its complete4468B status is fixed on the independent control branch at commitd2a40216d7ed7f4eb15e8e4991aa84b8dc0c7f26, Git4531e589941d9f9d85c84e709d22d8e477c84398. The calculation verifies the full analytic interval inequalities of section3. It does not supply the still-missing closed cap, closed-image witness, or a whole closed-surface refinement, and it does not change Run156.
