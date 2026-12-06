# R471. Averaged-shape transfer for two genuine circular moments

Fix any metric of [the full R422 rectangle](R422-two-pulse-positive-metrics-with-common-whole-cap-budgets.md). For two even, $\pi$-periodic boundary primitives $Q_0,Q_1$ in its common admissible box, let $C_i$ be the circular row of their genuine positive disks. With normalized material averages and $\Delta=\operatorname{osc}(Q_1-Q_0)>0$,
$$
|\langle(C_1-C_0)\cos2\theta\rangle|<54\Delta,\qquad
|\langle(C_1-C_0)\cos4\theta\rangle|<57\Delta.
$$
At $\Delta=0$ both responses agree. In particular the uniform true-input charges for the R427 corrected 192-mode primitive and the fixed complete R407 donor primitive are at most $5.89702086\,10^{-6}$ and $6.22463313\,10^{-6}$. The already verified R445 low strip now has $d_2(0,s)>8.31426\,10^{-6}$ for $0\le s\le1/16$, and the R458 high strip has $d_2(1,s)<-7.51266\,10^{-6}$ for $-1/16\le s\le0$. These are uniform genuine fourth-cosine inequalities on the stated closed strips.

## Mean shape at the rim

Use $L=\pi/2$, $\ell=v(0)=a_y(0)$, $a_*=a(0)$, and the true Darboux frame $(X,T,N)$ in [R452](R452-a-positive-holonomy-weight-controls-the-complete-frozen-mean.md). Here $X$ is the material meridian unit tangent, $T$ is angular and $c=-a_*C$. The physical common box gives $|Q'|\le.237$, $1.14<a_*<1.15$ and $.567<\ell<.568$. The frame equation gives
$$|X_\theta|\le q=\sqrt{\ell^2+(\|Q'\|_\infty/a_*)^2}<.605,\qquad qL<.951.$$
For each genuine disk $T(0),T(L)$ are orthogonal by the two reflections at the pole. The true quarter lift of the projected tangent about $X(0)$ has modulus $L$. To see that the R452 lift argument applies with the present box, let $z$ be the intersection axis of the two mirror planes, oriented by $z\cdot X(0)>0$. Such a choice is possible since $|X(0)\cdot T(L)|\le\sin(qL)<1$ and $X(0)\perp T(0)$. The true-end latitude estimate in R452 gives
$$z\cdot X(\theta)\ge\big[\sqrt{d(1+d)}-(1-d)\big]/\sqrt2>0,\qquad d=\cos(qL)>.58.$$
The actual positive disk then has the positive unit winding about $z$ as in that proof: height has strictly inward gradient at the boundary, every interior critical point is a definite nondegenerate extremum, and the index sum is one. Its lifted horizontal tangent turns by a quarter period on the material quadrant. Move the projection axis $p_r$ along normalized positive combinations of $z$ and $X(0)$. Both have positive scalar product with every $X(\theta)$, so $p_r\cdot X(\theta)>0$ prevents any tangent projection from vanishing. Both axes belong to the first mirror plane, hence $p_r\cdot T(0)=0$. The projection of $T(0)$ stays $T(0)$ and remains perpendicular to the projection of $T(L)$ because $T(0)\cdot T(L)=0$. The continuously lifted end angle therefore remains the initial quarter turn, including its winding. These arguments require only the common angular bound and genuine positive disk with regular pole.

Now use the projection axis $p=X(L/2)$ and put $u=qL/2<.476$. Move the axis from $X(0)$ to $p$ along $X(r)$ for $0\le r\le L/2$. Every tangent projection remains nonzero because $X(r)\cdot X(\theta)\ge\cos(qL)>0$. Also $z\cdot X(r)>0$, so the two end projections have nonzero oriented sine throughout this motion. The continuously lifted difference of their angles stays on the branch of magnitude between $0$ and $\pi$. At the final axis the modulus of the cosine of their angle is at most $\tan^2u$: the two unprojected end tangents are orthogonal, $|p\cdot T(0)|,|p\cdot T(L)|\le\sin u$, and both projections have norm at least $\cos u$. If $\alpha$ denotes the lifted projected tangent angle, this gives
$$|\alpha(L)-\alpha(0)|\le L+\arcsin(\tan^2u).$$

Projecting $T_\theta=-\ell X-a_*C N$ and using the scalar triple product formula for $\alpha'$ yields, with either orientation convention,
$$a_*\int_0^L C\frac{p\cdot X}{1-(p\cdot T)^2}
 \le|\alpha(L)-\alpha(0)|+\ell\int_0^L\frac{|p\cdot N|}{1-(p\cdot T)^2}.$$
The first weight is at least $\cos u$. For $r=|\theta-L/2|$ the second integrand is at most $\sin(qr)/\cos^2(qr)$. Its quadrant average is at most $(\sec u-1)/u$, an increasing function by convexity of $\sec$. Reflection identifies the quadrant average with the material average for $C$. Consequently
$$
\langle C(0)\rangle\le
\frac{1+\arcsin(\tan^2u)/L+.568(\sec u-1)/u}{1.14\cos u}<1.31.
$$
This applies to both genuine solutions of every metric. Each midpoint axis is defined by that solution; independent rigid rotations can place both such axes on the same fixed Euclidean axis. Their scalar curvatures and material averages are invariant under these rotations.

Set $H=7.27$. Positivity and the uniform shape bound imply $0<A,C\le H$ in the positive orientation. The averaged Codazzi equation gives $(a\langle C\rangle)'=v\langle A\rangle$. Since $a$ is concave, the integral of the positive part of $v$ is at most $\max a-a_*$. By R427, $\max a<1.31$. Hence, for either actual solution and its arithmetic midpoint,
$$
a(y)\langle C(y)\rangle
 <H(1.31)-1.14(H-1.31)<2.73. \tag{1}
$$

## Positive radius and curvature mass

Let $T=.72$ and $M=\int_0^T K$. R427 proves $M>1.1796$ throughout the full rectangle. Indeed $v'=-aK$, $v(T)=-\sqrt{1-.025a(T)^2}$ by regular shooting and $\max a<1.31$. The maximum estimate there uses $K>2.494$ throughout $[.18,.43]$.

The R422 bisection bracket gives $0<A_{\rm pulse}<3.817$. The delayed frequency lies in $[5.3,6.1]$, the delay is at most $.0623$, and the two positive-part smoothing supports have combined radius below $.050001$. Thus the pulse is globally at most one; its delayed part is at most $.051+6.1y$. The initial part satisfies $J_0(\omega y)\le\omega y$. On $[0,T]$,
$$K(y)\le\min(4.23,\ .221+25.29y).$$
In the exact formula $a(Y)=a_*+v(0)Y-\int_0^Y(Y-y)a(y)K(y)\,dy$, take $Y=.37$, the linear bound through $.16$ and the constant bound thereafter. The upper weighted integral of $K$ is $.18877006$, before multiplication by $1.31$. This gives $a(.37)>1.1025012$. Concavity, $a_*>1.14$ and $|v|\le1$ give
$$
a(y)>.972\quad(0\le y\le .5),\qquad a(y)>.752\quad(0\le y\le T). \tag{2}
$$

For $y\ge.5$ both phases exceed $\pi/2$. The pulse at phase $z$ is bounded by $(\pi+.051-z)_+$. Before $\pi$ use $\sin z\le\pi-z$. For $z=\pi+x$ with $0\le x\le.051$ use $\sin x\ge x-x^3/6$ and $.050001+.051^3/6<.051$. For later phases the smoothed pulse is zero, including its defined extension. Put $b_*=(\pi+.051)/5.3$. Integrating the two triangular majorants and the floor gives
$$
\int_{.5}^T K\le .025(.22)+(b_*-.5)^2+
 \tfrac12(3.817)(5.3)(b_*+.0623-.5)^2<.291 .
$$
With $m(y)=2.73/a(y)$, (2) implies
$$
\frac1M\int_0^TKm
<2.73\left(\frac1{.972}+
   \left[\frac1{.752}-\frac1{.972}\right]\frac{.291}{1.1796}\right)
<3.011345,\qquad
I=\int_0^T a^{-2}<.918255. \tag{3}
$$

## Shape-weighted energy

Use the actual midpoint second form $S_m=(A_m,B_m,C_m)$, the positive quadratic energy density $P$ and $F=-a(C_1-C_0)$ of [R414](R414-interior-energy-transfer-of-the-full-weak-circular-response.md). Its pointwise dual estimate is $|F|\le C_m\sqrt{P/K}$, since $\det S_m\ge K$. Center the primitive difference between its boundary extrema to have $|w|\le\Delta/2$ throughout both disks in the common metric coordinates. Write $b=v/a$, $\eta(y)=\sin(\pi\int_0^yK/M)$ and $h=2K\eta^2/M$. The R427 integration by parts gives
$$
E=\int_0^T\eta^2\langle P\rangle
 \le\Delta A_0\sqrt E+\Delta^2 D/8,\qquad
 D=\int_0^T |b'|+2\sup|b|\int_0^T\eta|\eta'|.
$$
The term linear in $\sqrt E$ is bounded by Cauchy--Schwarz using $\int\eta'^2\langle C_m^2\rangle/K$. By (1), $\langle C_m^2\rangle\le H\langle C_m\rangle\le Hm(y)$. If $J_c=\int K m\cos^2(\pi\int_0^yK/M)$, a valid constant is $A_0=\pi\sqrt{HJ_c}/M$. The root cutoff and passage to the finite energy are those of R427. Since $b'=-K-b^2<0$ and $\int\eta|\eta'|=1$, one has $D<.5+3/.752$.

For $\phi=\cos(n\theta)$, $n>0$, one also has $\langle C_m^2\phi^2\rangle\le Hm$. The $h$-weighted flux therefore satisfies
$$
\left|\int h\langle F\phi\rangle\right|\le B_0\sqrt E,\qquad
 B_0=2\sqrt{HJ_s}/M,\qquad J_s=\int K m\eta^2 .
$$
The quadratic bound gives $\sqrt E\le\Delta(A_0+D/(8A_0))$. Both weighted masses are positive. Since $J_c+J_s=\int Km$, (3) and $2\sqrt{J_cJ_s}\le J_c+J_s$ give $A_0B_0<58.305698$. The unweighted $K$-integrals of $\cos^2$ and $\sin^2$ are both $M/2$, by change of variable to cumulative curvature mass. Thus $J_s/J_c\le\max m/\min m<1.31/.752<1.321^2$ and $DB_0/(8A_0)<.471931$.

Finally use the R414 averaged transport identity as in R427. The two endpoint drift terms cost at most $(.5+1/.752)\Delta/\pi$. The $-b'=K+b^2$ integral costs the same by monotonicity. The angular derivative costs $n^2I\Delta/\pi$, using $\|\phi\|_1=2/\pi$. Division by $a_*>1.14$ gives multipliers below $53.607$ at $n=2$ and $56.684$ at $n=4$. This proves the two assertions.

The R427 oscillation from the exact corrected 192-mode input to the complete $Q_*$ is at most $.000000090968+.00000001823609$. Replacing the old fourth multiplier 97 by 57 saves $4.3681636\,10^{-6}$ in the already established sign computations for [R445](R445-a-true-fourth-cosine-sign-on-a-closed-interval-of-genuine-positive-caps.md) and [R458](R458-a-genuine-first-moment-zero-on-a-strip-of-strictly-negative-fourth-moment-defect.md). Their characteristic, annular and sphere proofs are unchanged inputs to this deduction. These improved endpoint signs are still at different frequencies; the common zero of the two genuine rows remains to be established.

The [exact rational scalar checker](R471-averaged-shape-scalars.mjs) verifies the arithmetic and SHA-256 identities of the R427 selector, fixed 384-mode comparison input, frozen donor table and both old strip receipts. It uses the alternating sine and cosine bounds on $[0,.951]$ and $3.14159<\pi<3.14160$. Its [short receipt](../notes/2026-12-06-e68bc6c3-matching-full-sides/averaged-shape-transfer-receipt.json) uses outward units of $10^{-12}$.
