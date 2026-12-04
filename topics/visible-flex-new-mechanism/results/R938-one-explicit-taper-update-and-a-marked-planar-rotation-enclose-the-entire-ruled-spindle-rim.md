# One explicit taper update encloses the full position, frame and second jet of the marked spindle rim

**Proved.** Fix the original $h=.94$, $S=.35$ spindle, its placement, and the symmetric smooth transition of width $\delta=2^{-38}$ used for its first ruled continuation. For every receiving radius $.43\le P\le .70$ and every original material angle $u$, the formulas below give the true position to $1.5\cdot10^{-11}$, its orthonormal frame to $4.3\cdot10^{-11}$ in operator norm, and each of its three second spatial derivatives to $1.6\cdot10^{-9}$ in Euclidean norm. These bounds hold before choosing the discrete angular labels or either mirror. The quantities on the right can all be evaluated from the original spindle formula, one explicit update, and one scalar monotone angular inversion. [Original spindle](R938-three-genuinely-different-spatial-polar-caps-on-one-round-metric-and-their-complete-receiving-traces.md) · [Full taper and ruled continuation, including the specified dyadic width](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md)

## Uniform error at the end of the transition

Use outward physical arclength $t$, measured from the original rim. Set $P_b=.21$, $v_b=.8$, $v=p'$, $A=1/\ell$, $\beta=m/\ell$, and $Z=(A,\beta)$ in the positive $dN$ convention. The angular variable at this rim is $\alpha$. The reciprocal Codazzi system in the cited proof is $Z_t=F(p,v,K,Z,Z_\alpha)$ with
$$
 pF=
 \begin{pmatrix}
 \beta A_\alpha-A\beta_\alpha-vA(KA^2+\beta^2-1)\\
 KA A_\alpha+\beta\beta_\alpha-v\beta(1+\beta^2+KA^2)
 \end{pmatrix}.
$$
The specified smooth step obeys $\chi(1-\tau)=1-\chi(\tau)$. Thus the mean of $K=S^{-2}(1-\chi(t/\delta))$ is $\bar K=1/(2S^2)$. Define
$$
 \widehat Z=Z_0+\delta F(P_b,v_b,\bar K,Z_0,Z_{0,\alpha}),\qquad
 \widehat P_*=P_b+v_b\delta,\qquad
 \widehat v_*=v_b-P_b\bar K\delta .
$$
The first update equals the integral of the frozen right side because that side is affine in $K$. For $P_*=p(\delta)$, $v_*=p'(\delta)$, integrating $p''=-Kp$ gives
$$
 |P_*-\widehat P_*|<\delta^2,\qquad
 |v_*-\widehat v_*|<3.6\delta^2 .
$$
Indeed $p<.211$, $0\le K<9$, and $0<v\le .8$ along the transition.

Use the sum of the angular Fourier Wiener norms for the two components with exponential weight $e^{\rho |j|}$. The preceding taper proof gives $\|Z(t)\|_{.02}\le20$ and $\|Z(t)-Z_0\|_{.02}\le801000t$. Losing $.01$ of strip costs at most $37$ for one derivative. At width $.01$, both $Z_\alpha$ and $Z_{0,\alpha}$ are bounded by $740$. The transport numerator is bilinear with norm coefficient at most $10$. The undifferentiated drift has norm at most $20+10\cdot20^3=80020$ and Lipschitz coefficient at most $1+30\cdot20^2=12001$ on this ball. At fixed $p,v,K$, writing $D=\|Z(t)-Z_0\|_{.02}$, the difference of the two right sides at width $.01$ is bounded by
$$
 5[10(740+20\cdot37)+.8(12001)]D<125000D .
$$
Also $|1/p-1/P_b|\le20t$ and $|v/p-v_b/P_b|\le26t$. The extra error rate from freezing these coefficients is at most $(20\cdot148000+26\cdot80020)t<5.1\cdot10^6t$. Integration and one more strip loss give
$$
 \|Z(\delta)-\widehat Z\|_{.01}
 \le(125000\cdot801000+5.1\cdot10^6)\delta^2/2<7\cdot10^{-13},
 \qquad
 \|\partial_\alpha(Z(\delta)-\widehat Z)\|_0<2.6\cdot10^{-11}.
$$
For the terminal position and frame at a fixed $\alpha$, use $\widehat\gamma=X_0+\delta T_0$ and $(\widehat T,\widehat e,\widehat N)=(T_0,e_0,N_0)$. The true radial frame equations bound each frame derivative by $4$ throughout this taper. Each frame column then has error at most $4\delta$, and $|\gamma-\widehat\gamma|\le2\delta^2$.

## Marked inversion and frame rotation

In the following equations use first the true terminal data and then their hatted approximations to define the two sets of quantities. Put $r_*=P_*/v_*$, $\tau=P/P_*$ and take $w=\sigma/r_*\ge0$ from
$$
 (1+w)^2+\beta^2w^2=\tau^2,\qquad
 \phi=-\arctan\frac{\beta w}{1+w},\qquad
 u=\alpha+\phi/v_* .
$$
The true ruled position and unit vectors, with $T^R$ pointing out from the pole, are
$$
 X=\gamma+\sigma(T-\beta e),\quad
 T^R=\cos\phi\,T+\sin\phi\,e,\quad
 E^R=-\sin\phi\,T+\cos\phi\,e,\quad N^R=N.
$$
In the flat developed chart the straight line starts at radius $r_*$ with velocity $e_r-\beta e_\varphi$. The two world derivatives are the same combinations of $T,e$ as the planar derivatives are of $e_r,e_\varphi$. At the current planar radius the polar basis rotates through exactly $\phi$, which proves the frame formula. Differentiating the marked inversion at fixed $P$ gives
$$
 u_\alpha=
 \frac{P_*+\sigma[v_*(1+\beta^2)-\beta_\alpha]}
 {v_*[r_*+(1+\beta^2)\sigma]} > .54 .
$$
For both inputs $v_*>.798$, $|\beta|<.108$, $|\beta_\alpha|<.354$, by the preceding strip and original rim estimates. The ratio is a convex combination of $1$ and $1-\beta_\alpha/[v_*(1+\beta^2)]$. The periodic correction to $\alpha$ and this lower bound give a unique real inverse modulo the marked full circle.

Here are explicit errors from inversion. On the displayed range $0\le w<2.34$, $|w_\beta|<.60$, $|w_\tau|\le1$, $|\phi_\beta|<1.07$, $|\phi_\tau|<.108$, $|\phi|<.108$; the partial derivatives of $\phi$ include the dependence through $w$. These follow directly from the positive denominator $1+(1+\beta^2)w$ in the derivatives of $w$. At the same initial $\alpha$, $|\Delta\tau|<2.2\cdot10^{-22}$ and the marked $u$'s differ by less than $9.6\cdot10^{-13}$. Consequently at the same final $u$ the two initial labels differ by less than $1.8\cdot10^{-12}$. At those corresponding labels,
$$
 |\Delta\phi|<1.5\cdot10^{-12},\quad
 |\Delta\beta|<1.4\cdot10^{-12},\quad
 |\Delta\sigma|<3\cdot10^{-13}.
$$
For the first bound use $\phi=v_*(u-\alpha)$ with the continuous lift through $\sigma=0$.

The initial angular frame derivatives have magnitudes at most $.8+.21(3.68)(.107)<.884$ for $T_0$, $.8+.21(3.68)<1.573$ for $e_0$ and $.21(3.68)<.773$ for $N_0$. Thus at the inverse labels each terminal frame column differs from its proxy by less than $4\delta+1.58(1.8\cdot10^{-12})<1.75\cdot10^{-11}$. Including the label difference in $\gamma$ costs less than $3.9\cdot10^{-13}$ in total. The ruling vector error is less than $2.1\cdot10^{-11}$ and $\sigma\le(.70-.21)/.798<.615$. The position error is therefore less than $1.5\cdot10^{-11}$. The rotation gives separate errors below $2.7\cdot10^{-11}$ for $T^R,E^R$ and $1.75\cdot10^{-11}$ for $N^R$. The Frobenius bound then gives the claimed frame operator error.

## Full second form and physical second derivatives

At fixed $\alpha$ along the ruling the shape is rank one. Its nonzero unit principal vector and curvature are
$$
 M=\frac{\beta T+e}{\sqrt{1+\beta^2}},\qquad
 k=\frac{1+\beta^2}{A[1+w(1+\beta^2-\beta_\alpha/v_*)]} .
$$
Indeed $N_\alpha=P_*(e+\beta T)/A$, while at fixed $\sigma$ the world tangent is $X_\alpha=v_*\beta\sigma T+[P_*+\sigma(v_*-\beta_\alpha)]e$. Projection onto $M$ gives the quotient, and $N$ is constant along the perpendicular ruling. The components of $M$ in $(T^R,E^R)$ are $(\beta\cos\phi+\sin\phi,\cos\phi-\beta\sin\phi)/\sqrt{1+\beta^2}$.

For the estimates at matched $u$, Cauchy's bound for the original analytic data $|A_0|<2.2$, $|\beta_0|<.34$ on the $.08$ strip gives $|A_{0,\alpha}|\le27.5$, $|\beta_{0,\alpha\alpha}|\le106.25$. The taper adds less than $.000055$ to the first derivative of $A$ and less than $.0041$ to the second derivative of $\beta$, using the multiplier $[2/(e\cdot.02)]^2$ and the $3\cdot10^{-6}$ strip difference. Hence $|\Delta A|<5.1\cdot10^{-11}$ and $|\Delta\beta_\alpha|<2.18\cdot10^{-10}$. Treat $k$ as a function of $A,\beta,\beta_\alpha,v_*,\tau$. On the whole comparison box $A>.27$, $1+\beta^2-\beta_\alpha/v_*>.55$ and $w/(1+.55w)^2\le1/(4\cdot.55)$. Differentiating yields respective absolute partials below $13.9,4.7,2.15,1.0,5.6$. Thus $|\Delta k|<1.3\cdot10^{-9}$. The change of angle of the two-component principal vector is at most $|\Delta\beta|+|\Delta\phi|<3\cdot10^{-12}$; the norm of the difference of the corresponding line projections is at most this angle. Since $k<3.75$, the two material-frame shape matrices differ in operator norm by less than $1.4\cdot10^{-9}$.

Write their entries in outward order $(T^R,E^R)$ as $n,m,\ell$. In arriving material coordinates $s$ points toward the pole, so the six true traces are
$$
 X,\quad X_s=-T^R,\quad X_u=P E^R,\quad X_{ss}=-nN^R,\quad
 X_{su}=-v_* E^R+P m N^R,\quad X_{uu}=-P v_* T^R-P^2\ell N^R .
$$
Substitution of the hatted quantities in these expressions therefore has Euclidean error less than $1.6\cdot10^{-9}$ in each second derivative. This estimate applies to the six analytic traces evaluated at the same $P,u,H$. To transfer a strict inequality from a previously stored finite field, separately enclose that field's difference from these explicit hatted expressions and add the corresponding bound. Neither the other end of the bridge nor its intermediate surface is determined by this comparison.
