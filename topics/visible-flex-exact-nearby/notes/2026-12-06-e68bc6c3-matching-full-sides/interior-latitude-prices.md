# The true averaged circular shape on interior latitude circles

Fix a metric and two genuine positive solutions from [the R422 rectangle](../../results/R422-two-pulse-positive-metrics-with-common-whole-cap-budgets.md), as in [R471](../../results/R471-averaged-shape-transfer-for-the-genuine-double-pulse-family.md). Denote the meridian coordinate by $y$, the positive angular radius by $a$, its derivative by $v$, the positive circular curvature by $C$ and the complete boundary primitive by $Q$. The common box has $\|Q'\|_\infty\le .237$.

### The same disk on an interior circle

For each $h$ the angular translate $q(y,\theta+h)$ is a genuine solution on the same metric by rotational covariance. The primitive maximum principle bounds its difference from $q(y,\theta)$ between the extrema of $Q(\cdot+h)-Q$. Therefore $|q_\theta|\le .237$ everywhere by dividing by $h$ and letting $h$ tend to zero. The two translated functions themselves suffice for comparison.

At each interior radius, let $X,T,N$ denote the positively oriented Darboux frame. The meridian and angular tangents are $X,T$. The axial reflections remain the same for all radii. With $L=\pi/2$, the reflection planes have a common oriented axis $z$. On $v\in[-.7,v(0)]$ the entire inward path to that circle lies in the same range because $v'=-aK<0$. The frame equation now gives
$$
 |X_\theta|\le \nu=\sqrt{v^2+(.237/a)^2}<.770,
 \qquad d=\cos(L\nu)>1/3 .
$$
Here $a>.752$ for $0\le y\le T=.72$ by R471. On each such circle $X(0)$ and $X(L)$ belong to their respective mirror planes by reflection. The R452 geometric latitude inequality gives the lower bound $[\sqrt{d(1+d)}-(1-d)]/\sqrt2>0$ for the oriented component $z\cdot X(\theta)$. To justify that the sign agrees with the original disk, $|X(0)\cdot T(L)|\le\sin(L\nu)<1$ shows that $X(0)\cdot z$ cannot vanish; start with its R471 orientation at the rim and continue inward. Thus all horizontal tangent projections remain nonzero. At both ends of the material quadrant $T$ is normal to the corresponding fixed mirror plane and horizontal. Each of these end directions stays fixed by continuity. Hence the lifted quarter turn of the projection about $z$ remains that of the genuine rim, of modulus $L$. The projection-axis continuation from $z$ to $X(0)$ and from $X(0)$ along $X(r)$ to $X(L/2)$ has the same nonvanishing and end-angle properties proved in R471. In particular the last end-angle stays on its branch of modulus between $0$ and $\pi$.

Write $w=|v|$, $u=L\nu/2$. Projecting $T_\theta=-vX-aCN$ about the middle axis gives the direct interior-circle estimate
$$
 a\langle C\rangle\le\Gamma(w,a):=
 \frac{1+2\arcsin(\tan^2 u)/\pi+w(\sec u-1)/u}{\cos u}.
$$
The same proof as at the rim uses the positive curvature and the quadrant reflection. The right side increases with $w$ and decreases with $a$. In particular this transfer uses real interior coordinates for each of the two genuine solutions separately. For $v<-.7$ retain the R471 bound $a\langle C\rangle<2.73$.

### Curvature-weighted energy and the numerical constants

Let $m_{\rm old}=2.73/a$ and $m_{\rm new}=\min(2.73,\Gamma)/a$ inside the latitude range, with $m_{\rm new}=m_{\rm old}$ elsewhere. Then $\langle C_m^2\rangle\le7.27m_{\rm new}$ for the arithmetic mean shape $C_m$, and $1/1.31\le m_{\rm new}\le2.73/.752$. Regular shooting and the R471 outer mass bound give
$$
 v(.5)=v(T)+\int_{.5}^T aK
 \le-\sqrt{1-.025(1.31)^2}+1.31(.291)<-.59 .
$$
For $v\ge0$, $a\ge a(0)>1.14$. For $v\ge-.59$ the circle lies before $.5$, whence $a>.972$. Throughout $[0,T]$, $a>.752$. With $dv=-aK\,dy$, these imply
$$M=\int_0^T K
 <.568/1.14+.59/.972+.41/.752<1.650455.$$
Partition $[-.7,.55]$ into subintervals of width $.05$ and append $[.55,.567]$. For a cell $[e,f]$ use $w=\max(|e|,|f|)$. Choose $a_j=1.14$ if $e\ge0$, $.972$ if $-.59\le e<0$, and $.752$ otherwise. The [exact scalar checker](interior-latitude-prices.mjs) obtains an upper endpoint $\Gamma_j$ at $(w,a_j)$ from rational sine/cosine bounds and monotonicity. In every cell $\Gamma_j<2.73$. The variable transformation gives a true saving
$$
 \int_0^T K(m_{\rm old}-m_{\rm new})\,dy
 \ge \sum_j (f-e)(2.73-\Gamma_j)/(1.31)^2>1.081848978498.
$$
R471 has $\int K m_{\rm old}/M<3.011345$ and $M>1.1796$. Thus $\int Km_{\rm new}/M<2.355859416$. Use R471's same energy argument with this weight. The leading term is bounded by $\pi(7.27)\,(2.355859416)/1.1796$. For the quadratic correction use
$$J_s/J_c\le\max m_{\rm new}/\min m_{\rm new}\le2.73(1.31)/.752.$$
The drift, $I=\int a^{-2}$, and root-radius factors are exactly those of R471. If $\Delta=\operatorname{osc}(Q_1-Q_0)>0$ and $g=C_1-C_0$ on the rim, the resulting whole-rectangle estimates are
$$
 |\langle g\cos2\theta\rangle|<43\Delta,\qquad
 |\langle g\cos4\theta\rangle|<46\Delta .
$$
For the actual corrected 192-mode primitive and the complete frozen donor, the fees are below $4.695776\,10^{-6}$ and $5.023389\,10^{-6}$. R445's low closed strip now satisfies $d_2>9.515508\,10^{-6}$, and R458's high closed strip has $d_2<-8.713912\,10^{-6}$. Both signs still refer to distinct frequencies.

The [short receipt](interior-latitude-prices.json) records the 26 outward bounds and the final gains $42.743249827642$ and $45.819985526846$. Its bound on each projection angle uses the smallest rational upper grid point of step $10^{-7}$ satisfying $x-x^3/6>\tan^2u$. Its positive lower bound on $\cos u$ uses the alternating expansion through degree six and its upper bound on $\sin u$ uses degree five.
