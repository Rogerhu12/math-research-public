# A nonplanar spatial geodesic waist on the thick endpoint spheres

**Status: proved within the stated scope.** Each of the four R1736 material metrics has two explicit families of spatial waist curves joining its actual endpoint waists. Each family extends on a fixed positive material width to embeddings with the full prescribed metric. The central waist is nonplanar. Its nonzero torsion determines a mixed second fundamental coefficient. Throughout a sufficiently small common ribbon the absolute principal curvatures are below $2.40$ and the outward weighted support exceeds $.45$. The two full annular fits in each resolution have substantial meridional metric error.

## The physical boundary and its development

Use the four metrics, endpoint poses and material coordinates $(x,q)$ of R1732, R1736 and R1756. Put $e=.332$, $k=3e/2$, $v=\sqrt{1+k^2\sin^2(2q)}$, $A=3e\cos(2q)/v^2$. On the equator the metric is $\operatorname{diag}(L^2,v^2)$ and $K=-a(1-A^2)/L^2$, where $0<a<.00515$ and $L>.24$. Its equator is geodesic by the intrinsic reflection. For time $t\in[0,1]$ write $s=1-2t$. Use either $(b,s_*)=(.060,1/8)$ or $(.038,1/4)$ and set

$$
 \beta=b\max(0,1-(s/s_*)^2)^3,\qquad
 \theta=q+\pi/2+s\arctan(k\sin2q),\qquad
 \varphi=\arctan(\beta\cos3q).
$$

For $d=(\cos\theta,\sin\theta)$ let $T=(\cos\varphi\,d,\sin\varphi)$. The primitive $\gamma_q=vT$ with zero position mean is periodic and antiperiodic under a half turn, since $T$ is antiperiodic and $v$ is periodic under this shift. Its horizontal speed $\sigma=v\cos\varphi$ and its turning $\nu=\theta_q=1+sA\ge.004$ are positive. The horizontal tangent makes exactly one turn, so its projection is strictly convex and the space curve is embedded. At $s=0$, a plane containing the curve would give a nonzero vector orthogonal to $(\cos(q+\pi/2),\sin(q+\pi/2),b\cos3q)$ for all $q$. Independence of the first and third harmonics excludes any such vector. At both endpoints the actual $F_{\pm,q}$ and the zero-mean positions agree with the R1736 waists.

Put $\mathcal B=T\times T_q/|T_q|$ and $N=\mathcal B\times T$. The true geodesic condition forces $F_x$ to be parallel to the binormal since it is orthogonal both to $T$ and to $T_q$. The oriented endpoint branch gives $F_x=L\mathcal B$. With arc length increasing with $q$, write

$$
 \kappa=|T_q|/v,\qquad
 \tau=\det(T,T_q,T_{qq})/(v|T_q|^2).
$$

In the order $(x,q)$ the normal coefficients must be
$$
 n=v^2\kappa,\quad m=-Lv\tau,\quad \ell=L^2(K+\tau^2)/\kappa .
$$
Indeed $\mathcal B_q=-v\tau N$ and the third coefficient follows from $\ell n-m^2=K L^2v^2$. The equatorial metric reflection gives $\Gamma^x_{qq}=\Gamma^q_{xq}=0$ there, and $E_q=0$ gives $\Gamma^x_{xq}=0$. Thus the prescribed $F_q,F_x,N$ already satisfy the angular frame equations with their actual connection. The coefficient $n$ is uniformly strictly positive. Solve Gauss algebraically for $\ell$ and the two Codazzi equations in their noncharacteristic $x$-evolution form, as in R1732. The data are real analytic and periodic in $q$, and all coefficients and the reciprocal of $n$ have uniform bounds on a common smaller complex angular strip. Cauchy–Kowalevski on this strip supplies a uniform positive two-sided width. Parameter dependence on the smooth finite variables $(s,\beta)$ followed by the displayed $C^2$ time clock gives strong spatial $C^2$ continuity. Periodicity and the Gauss–Weingarten development with the actual periodic waist frames give a single position on the annulus. At both endpoints uniqueness gives the original physical germs. Each central curve is embedded and its transverse derivative is independent of its tangent. The local embedding bounds and the positive separation of pairs of central points outside those local neighborhoods are uniform on the compact time interval. Reducing the width therefore yields embeddings throughout.

## Curvature and support on the genuine ribbon

Here $K\le0$, $|K|<.09$ and $1\le v<1.118$. Where $\beta=0$, the two principal curvatures are $\nu/v$ and $Kv/\nu$. The first is at most $1.996$. The second has magnitude at most $2av/L^2<.201$ because $1+sA\ge1-|A|$.

For the active interval put $u=\nu\cos\varphi$ and $w=\varphi'$. Using the positive quarter turn $J$ of the horizontal plane,
$$
 T_q=u(Jd,0)+w(-\sin\varphi\,d,\cos\varphi),\qquad
 \tau=\frac{uw'-wu'+\nu\sin\varphi(u^2+w^2)}
               {v(u^2+w^2)} .
$$
For $b=.060$ one has $.8755\le\nu\le1.1245$ and $|\nu'|<.373$. For $b=.038$ the bounds are $.751\le\nu\le1.249$ and $|\nu'|<.746$. They use $|A|\le.996$ and $|A'|<2.982$, directly from the displayed rational trigonometric function. For each pair of bounds $(\nu_-,\nu_+,D)$,
$$
 |u|\ge\nu_-/\sqrt{1+b^2},\quad |u'|\le D+3\nu_+b^2,\quad
 |w|\le3b,\quad |w'|\le9b+18b^3 .
$$
Consequently
$$
 |\tau|\le
 \frac{\nu_+(9b+18b^3)+3b(D+3\nu_+b^2)}{\nu_-^2/(1+b^2)}
 +\nu_+b<.964 .
$$
Both words have $\kappa>.6709$ and $\kappa<1.26$ using $\kappa=\sqrt{u^2+w^2}/v$. The absolute row sums of the symmetric shape matrix in the orthonormal material frame are bounded by $\max(\kappa+|\tau|,|\tau|+|K+\tau^2|/\kappa)$. As $K\le0$, $|K+\tau^2|\le\max(.09,\tau^2)$, so this gives $|S|<2.36$.

Take $W=\operatorname{diag}(1,1,.12)$, outward unit normal $n_o=-T_q/|T_q|$ and $p_W=F\cdot W n_o/(n_o\cdot W n_o)$. Write $\gamma=(H,Z)$ and $p_H=-H\cdot Jd$. Antipodality gives
$$
 p_H(q)=\frac12\int_q^{q+\pi}\sigma(y)\sin(\theta(y)-\theta(q))\,dy
       \ge\frac{\min\sigma}{\max\nu}.
$$
Where $\beta=0$ this yields $p_W=p_H\ge1/1.996$. On each active interval $|H|\le\pi\,1.118/2<1.757$ and $|Z|\le\pi\,1.118\,b/2$. Since $n_o\cdot W n_o\le1$, the positive numerator is bounded below by
$$
 \frac{p_H-(|w|/u)(1.757b+.12\,\pi\,1.118\,b/2)}
      {\sqrt{1+(w/u)^2}} .
$$
Substitution of the two bounds above gives $p_W>.46$ over all times and angles. The strict curvature and support inequalities persist on a fixed positive collar with $|S|<2.40$ and $p_W>.45$. The proof does not set this collar width equal to either of the finite widths used in the computations.

## The finite two-sided connection test

The companion note records the separate physical attempts to hold this moving waist fixed and fit a complete position outside it. They use the changed meridians of R1768 with their own fixed starting metrics. Direct world derivatives reproduce the prescribed mid-waist and yield minute errors on the sampled inner belts. At every resolution the transition to the outer motion prevents a full-metric or quantitative tube conclusion. The construction above applies directly to the four original geometrically certified mothers.