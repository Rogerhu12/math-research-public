# A thick closed six-packet sphere with a fixed strip and noncongruent endpoints

Astra-visible-flex-3f95e8ce-20261129. The previous six-packet shell estimate left four conditions on the inserted smooth surface. They now hold on the entire material domain and over every phase of the actual six-packet design. The complete closed family has reach at least $.107$, initial diameter below $1.060342026$, held distance above $.05376372415$, a fixed open strip of diameter at least $.216$, and strictly positive Hausdorff distance after allowing all Euclidean motions between the endpoint images. The scalar curvature and projection calculations below do not use spatial or phase samples. The fixed-metric Gram calculation for this input remains a numerical study.

## The actual planar insertion

Use the six-packet strip of scientific source 08163b405573c9eb0e62edb59558766b9f2cae39, with the following exact real integrals. The finite cosine series, quadrature and Runge--Kutta computations in the observational program approximate these integrals. Use $\theta=83/2000$, packet width $w=1/100$, envelope plateau $|x|\le .108$ and compact support $|x|<.374$. On positive $y$ subdivide $[0,3w]$ into three packets and put $c_j=\cos(t+2\pi j/3)$ in their natural order $j=0,1,2$. On negative $y$ use their reflected negatives. The local symmetric $p\in[0,1]$ and $q=4p(1-p)$ are identical in every packet. Set $\delta=\theta a c_jp$ and $\lambda=1+bq$, with
$$b=\frac{\int(1-\cos\delta)\,dy}{\int q\cos\delta\,dy}.$$
The function $\gamma=(Y,Z)$ starts at $(-3w,0)$ at the left rim and has $\gamma_y=\lambda(\cos\delta,\sin\delta)$. Write $T=(\cos\delta,\sin\delta)$, $S=(-\sin\delta,\cos\delta)$. Define
$$U(a,y)=\int_{-3w}^y \gamma_a\cdot\gamma_y\,dv,\quad
X=x-a'(x)U,\quad P=(X,\gamma).$$
The integrand defining $U$ is odd by the equal reflected packets and exact closure, so $U$ and its $a$-derivatives vanish at both outer rims. At the envelope edges $a,a',a'',a'''$ paste to zero. All material second jets paste to the outer horizontal rectangle. The clamped plateau in $x$ gives $a'=a''=0$, and on the central plateau in $y$ we also have $q=0$. The same strip-normalizing proper rigid motion therefore fixes an open material set at every phase.

For the $p$ rising ramp of normalized length $.47$, use normalized parameter $v$ and primitive of the unit velocity with cubic $S_3=3v^2-2v^3$ easing across its first and last $.04$, normalized by $.96$. Reflection gives the descending ramp and central $.06$ plateau. Hence $\int_0^1p=.53$ and $\|\partial_y p\|_\infty<222$. Within each rising or falling ramp's central interval $.3\le v\le.7$, $p=(v-.02)/.96$ on the rising side and ranges between $7/24$ and $17/24$. These two intervals alone give $\int_0^1 q>1/4$. On the two envelope transitions of physical length $.266$ the smooth acceleration is the indicated five-piece alternating cubic, normalized by $J=2877/12500$. Its unscaled first primitive stays within $.465$ and its derivative within $37.5$ in absolute value. Thus $|a'|\le8$, $|a''|\le62$, $|a'''|\le8657$. These deliberately rounded profile bounds are the only shape constants in the small independent consumer.

## Uniform integral estimates

All bounds below use absolute values. Normalize the six-packet average to mass one. Write $N=\langle1-\cos\delta\rangle$, $D=\langle q\cos\delta\rangle$ and $b_j=\sup|\partial_a^j b|$. Then $D\ge(1-\theta^2/2)/4$ and, with $\mu=.53$,
$$N_0\le\mu\theta^2/4,\quad N_1,N_2\le\mu\theta^2/2,\quad N_3\le3\mu\theta^4/8.$$
These use the true equal-mass three-phase averages of $c_j^2$ and $c_j^4$, respectively $1/2$ and $3/8$, as well as $p^k\le p$. Similarly
$$|D^{(1,2)}|/D\le\theta^2/[2(1-\theta^2/2)],\qquad
 |D^{(3)}|/D\le 3\theta^4/[8(1-\theta^2/2)].$$
The consumer obtains $b_j$ by differentiating $bD=N$ successively. Put $\Lambda=1+b_0$. The $a$ derivatives of $\gamma$ vanish at both rims, so derivatives may be integrated from the nearer rim over length at most $3w$.

A full angle cancellation is needed for $Z_a$. Separate $\theta c_jp$ from $\partial_a(\lambda\sin\delta)$. For any partial suffix of the three positive packets, the leading integral lies between the integrals of the two adjacent complete suffixes. Each complete suffix has absolute value at most $w\theta\mu$, since $c_0+c_1+c_2=0$ and $|c_j|\le1$. The reflected half obeys the same estimate. Thus
$$|Z_a|\le w\theta\mu+3w\theta(b_0+\theta^2/2+b_1).$$
The remaining derivatives are bounded term-by-term in $\lambda T$, with $\lambda_a=b_aq$. For example,
$$|Y_a|\le3w(b_1+\Lambda\theta^2),\quad
|Z_{aa}|\le3w((b_2+2b_1)\theta+\Lambda\theta^3).$$
The corresponding formulas to third order are the lines y1 through z3 in the source. They give $|Y_a|<.000106554$, $|Z_a|<.000224436$. Apply the product rule to $U_y=\gamma_a\cdot\gamma_y$ up to order two in $a$. For the $yy$ bound use
$$|U_{yy}|\le\Lambda b_1+4b_0\|p_y\|(|Y_a|+\theta|Z_a|)
 +\Lambda\theta\|p_y\|(\theta|Y_a|+|Z_a|).$$
The first term uses exactly $\gamma_{ay}\cdot\gamma_y=\lambda\lambda_a$. The oddness of each integrand in $y$ gives $|U|,|U_a|,|U_{aa}|\le 3w$ times the respective supremum of its $y$ derivative.

## Rank, normal and full curvature

Let $G=|P_y|^2$. Direct differentiation gives $|X_x-1|\le |a''U|+(a')^2|U_a|$ and $|X_y|=|a'U_y|$. The determinant of the horizontal projection is bounded below by $X_{x,\min}\cos\theta-|X_y a'Y_a|>.99869806549$. Its boundary is the unchanged rectangle, hence it is one-to-one by degree. Also $|X|<.374028$ and $|Y|\le.03$ by monotonicity of the positive planar velocity component. The upward unit normal satisfies
$$|n_x|\le |a'|\Lambda(\theta|Y_a|+|Z_a|)/\det D(X,Y)<.001834920,$$
$$|n_y|\le(\theta+|X_y n_x|)/(1-\theta^2/2)<.041537472.$$
The second inequality uses $n\cdot P_y=0$. These bounds give the previously required shifted support for the attached inlay without assuming a numerical normal profile.

For the remaining second-form bounds, write $H_{ij}=n\cdot P_{ij}$. Use
$$|X_{xx}|\le |a'''U|+3|a'a''U_a|+|a'|^3|U_{aa}|,\quad
|X_{xy}|\le|a''U_y|+(a')^2|U_{ay}|,\quad
|X_{yy}|\le|a'U_{yy}|.$$
The $xx$ term is bounded componentwise using $\gamma_{xx}=a''\gamma_a+(a')^2\gamma_{aa}$. In the $xy$ term use $\gamma_{ay}=\lambda_aT+\lambda\delta_a S$ with $|n\cdot(0,T)|=|X_yn_x|/\lambda$. For the $yy$ term, divide first by $G\ge\lambda^2$ to bound the leading $\lambda\delta_y S$ contribution by $\theta\|p_y\|/\lambda$. Retain the two other contributions $|n_x a'U_{yy}|$ and $4b_0\|p_y\||X_yn_x|$. This ordering preserves the needed curvature margin.

The true off-diagonal metric numerator cancels exactly:
$$F=P_x\cdot P_y=X_y(X_x-1).$$
Take the orthonormal frame given by $P_x-(F/G)P_y$ and $P_y$, each divided by its own length. The first length is at least $X_{x,\min}-|F X_y/G|$ and the second at least one. The absolute second-form entries in this frame are bounded by $.01512651$, $.33248047$, $9.21306060$ in symmetric order. The integer consumer proves $9.345-K_{yy}>0$, $9.345-K_{xx}>0$ and $(9.345-K_{xx})(9.345-K_{yy})>K_{xy}^2$ after taking absolute entry bounds. Consequently both true principal curvatures have magnitude $<9.345<1000/107$. This pays the last outstanding hypothesis of the closed-shell result. The full family is the embedded, oriented $C^2$ sphere there described, with endpoint volume difference excluding all rigid motions and reflections.

Run 3f95_strong_six_packet_all_geometry.cjs with no arguments. The program uses integer interval units $10^{-20}$ and rounds every scalar product, quotient and comparison in the required direction. Run 3f95_strong_packet_shell.py for the exterior. The proof binds the exact integral position at $\theta=.0415,w=.010$; the original observer's finite integral evaluations, discretely averaged comparison metric and later changed positions each have their own identities and scopes.