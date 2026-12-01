# R1286. Four terminal material marks force a quantitative image gap on the thick sinusoidal torus

**Proved for the fixed initial metric and four marks specified below.** Let the initial surface be the circular tube about $C(q)=(\cos q,\sin q,\epsilon\sin nq)$, $\epsilon=1/200$. The principal case has $(n,\rho)=(2,2/5)$. All estimates below also apply to $(n,\rho)=(2,23/50)$ and to the different initial metric $(n,\rho)=(10,2/5)$. Give its material torus the induced metric $g_0$. Consider any $C^2$ embedding $Y$ of this same material torus. Assume throughout that its complete pointwise metric satisfies
$$
 (1-10^{-6})g_0\le I_Y\le(1+10^{-6})g_0.
\tag{1}
$$
Use the two opposite meridian stations $q=0,\pi$, and the two material angles $v=0,\pi$ at each. If the distance between the **world midpoints** of these two pairs in $Y$ is at most $7/4$, its image is incongruent to the initial image under all of $E(3)$. If in addition $\operatorname{reach}(Y)\ge 3/10$, then for every Euclidean isometry $A$, including the orientation-reversing ones,
$$
 \sup_p \operatorname{dist}(Y(p),A F_0(M))>10^{-4}.
\tag{2}
$$
Consequently the Hausdorff shape discrepancy modulo $E(3)$ is at least $10^{-4}$ in these world units, greater than $0.000035D_0$ for either radius-$2/5$ input and greater than $0.000034D_0$ for the radius-$23/50$ input, where $D_0=\operatorname{diam}F_0(M)$. The revised R1285 comparison with $(n,\rho)=(2,2/5)$ prescribes the four terminal positions $\{\pm(73/100)e_x\pm\rho e_z+\epsilon e_z\}$, with each vertical pair at one station. Their midpoint distance is $73/50$. An earlier proposal with $(n,\rho)=(2,23/50)$ and midpoint distance $8/5$ obeys the same conditional image estimate. The independent short inner-loop obstruction for that earlier proposal prevents treating it as a viable whole-metric, thick terminal candidate. The third input increases the positive total Gauss curvature, as quantified in Section 5. The four marks alone enter this certificate. The diameter of the terminal image can vary. This is a conclusion about any actual embedding meeting the stated hypotheses. The joint existence of a movie with the requisite metrics, thickness and material motion remains open.

## 1. The initial closed tube

Write $s$ for arclength along $C$ from $q=0$, $L$ for its period, $p=n\epsilon\cos(nq)$ and $W=ds/dq=\sqrt{1+p^2}$. Then $2\pi\le L<6.292$, $q=\pi$ occurs at $s=L/2$, and $C(s+L/2)$ has opposite horizontal components and equal vertical component to $C(s)$. Use the periodic parallel normal frame $U,V$. One explicit choice starts from $T=C_q/W$, $E=-e_r$, $G=T\times E$, and sets
$$
 P(q)=\tfrac1n\arcsin\!\left(\frac{n\epsilon\sin(nq)}{\sqrt{1+n^2\epsilon^2}}\right),
 \qquad U=E\cos P-G\sin P,\quad V=E\sin P+G\cos P .
$$
Indeed $E_q\cdot G=p/W=P_q$. Thus for $T_s=k_1U+k_2V$ one has $U_s=-k_1T$ and $V_s=-k_2T$. Put
$$
 X(s,v)=C(s)+\rho(U\cos v+V\sin v),\qquad
 H=1-\rho(k_1\cos v+k_2\sin v).
$$
Here $X=F_0$, $g_0=H^2 ds^2+\rho^2dv^2$ and $dA_0=\rho H\,ds\,dv$. The curvature of $C$ is bounded by $|C_{qq}|/W^2\le\sqrt{1+n^4\epsilon^2}$. One has $\rho\sqrt{1+n^4\epsilon^2}<0.461$ in each of the three stated cases, including the ten-wave curve for which $\rho\sqrt{1+n^4\epsilon^2}=\sqrt{5}/5$. In particular
$$
 0.539<H<1.461,\qquad \int_0^{2\pi}\rho H(s,v)\,dv=2\pi\rho .
\tag{3}
$$
The actual initial diameter satisfies $D_0\le 2\sqrt{1+\epsilon^2}+2\rho$, hence $D_0<2.801$ if $\rho=2/5$ and $D_0<2.921$ if $\rho=23/50$.

For completeness the initial reach is at least $\rho$. For an angular difference $w$ write $z=\exp(iw)$, $D=|z-1|$. Subtract $\sin w\,C_q(q)$ from the center chord. Its horizontal remainder has norm $D^2/2$. The vertical remainder has modulus at most $(n^2\epsilon/2)D^2$. Indeed $z^n-1-n(z-1)=(z-1)^2\sum_{j=0}^{n-2}(n-1-j)z^j$ and $z-1-i\sin w=(z-1)^2/(2z)$ on the unit circle, so $|z^n-1-in\sin w|\le n^2D^2/2$. Thus the normal component of the chord has norm at most $(D^2/2)\sqrt{1+n^4\epsilon^2}$ while the chord norm is at least $D$. Federer's tangent-chord characterization of reach gives $\operatorname{reach}(C)\ge1/\sqrt{1+n^4\epsilon^2}>2\rho$ for the three listed inputs. Alternatively the bound says that every open tangent normal ball to the curve of smaller radius is disjoint from its other points. Every point at distance strictly less than $\rho$ from the tube surface lies at positive distance less than $2\rho$ from the centerline. It has a unique nearest center point, and the continuation along that normal ray to radius $\rho$ gives its unique closest surface point. For uniqueness use equality in the $1$-Lipschitz bound for distance to the centerline. For the outer side equality forces the same unique nearest center to the outer point, and for the inner side it forces the same unique nearest center to the inner point. This also constructs the closed embedded initial surface. The later estimates use only the weaker reach bound $0.30$ on both surfaces.

## 2. Turning a small Hausdorff distance into a material comparison

Fix any rigid placement of $Y$ relative to $X$. Suppose for contradiction that every point of $Y$ has distance at most $d=10^{-4}$ from $X(M)$ and that $\operatorname{reach}(Y)\ge0.30$. The nearest-point projection $\pi$ onto $X(M)$ is defined on this entire neighborhood. We give concrete distortion bounds for its restriction to $Y$.

For $x\in Y$ put $x_0=\pi(x)$ and take either unit normal $n_0$ of $X$ at $x_0$. For every unit tangent $u$ of $Y$ at $x$ take a unit-speed surface geodesic in that direction through intrinsic length $\ell=0.01$. Compactness and $C^2$ regularity suffice for existence. The extrinsic acceleration is bounded by $1/0.30$ by the focal curvature bound for reach. Write $x_\ell$ for its endpoint, $y=\pi(x_\ell)$. Then $|x_\ell-x-\ell u|\le\ell^2/(2\cdot0.30)$, $|y-x_0|\le\ell+2d$, and the two tangent normal balls at $x_0$ give $|(y-x_0)\cdot n_0|\le |y-x_0|^2/(2\cdot0.30)$. Hence
$$
 |u\cdot n_0|
 \le \frac{2d+(\ell+2d)^2/0.60+\ell^2/0.60}{\ell}<0.055 .
\tag{4}
$$
Differentiating the initial normal map, the singular values of $d\pi$ on $TY$ lie between $\sqrt{1-0.055^2}/(1+d/0.30)$ and $1/(1-d/0.30)$. Thus this projection is a local diffeomorphism. It is proper and its image is both open and closed in the connected $X(M)$, so it is a finite covering. In the oriented normal line bundle of $X$, finitely many distinct graph values above each point are totally ordered by signed height. The local sheets of a given rank in this ordering fit into an open and closed subset of the total cover. The connectedness and embeddedness of $Y$ therefore make the degree of the covering one. In particular
$$
 \Psi=X^{-1}\pi Y:M\longrightarrow M
$$
is a diffeomorphism. Combining (1) and (4), with $e=0.0007$, gives
$$
 0.996\,g_0\le\Psi^*g_0\le (1+e)g_0 .
\tag{5}
$$
For example the lower factor before rounding is at least $(1-10^{-6})(1-0.055^2)/(1+1/3000)^2$, and the upper one is at most $(1+10^{-6})/(1-1/3000)^2$. The same two bounds apply to the positive area dilation in dimension two. Also $|Y-X\Psi|\le d$ pointwise. For an exact congruence of the two images, the diffeomorphism furnished directly by their parametrizations satisfies (5) by (1) with $d=0$ in the position comparison, without any terminal reach assumption.

## 3. Length saturation on a complete meridian

Write $\Psi(s,v)=(S(s,v),Z(s,v))$ in the initial arclength and angular coordinates. A full $v$-loop in its image has length at most $2\pi\rho\sqrt{1+e}$. A loop winding nontrivially in $S$ has length at least $0.539 L$ by (3), strictly larger than that upper bound. The $S$ winding of each such image meridian vanishes. Its $Z$ degree must then be $\eta=\pm1$ because a torus diffeomorphism maps primitive homology classes to primitive classes. This sign is constant. On each meridian use lifts with $S$ periodic and $Z(v+2\pi)=Z(v)+2\pi\eta$. From the pointwise upper bound in (5),
$$
 \int_0^{2\pi}\left[0.539^2 S_v^2+\rho^2(Z_v-\eta)^2\right]dv
 \le 2\pi\rho^2 e .
$$
In particular
$$
 \int_0^{2\pi}|S_v|\,dv\le (2\pi\rho/0.539)\sqrt e<0.143=:\Delta .
\tag{6}
$$
The lift stays within $\Delta$ of $S(s,0)$. Moreover $|Z_v|\le\sqrt{1+e}$ everywhere. On any half-circle the integral of $\eta Z_v$ is at most $\pi\sqrt{1+e}$ and at least $2\pi-\pi\sqrt{1+e}$ by the bound on its complementary half-circle. In particular the angular separation of the two marked points at a single station differs from $\eta\pi$ by less than $0.00111$.

## 4. The area of a complete half-annulus

On $[0,L/2]\times S^1$ a real lift of $S$ exists by the zero meridional winding. The angular coordinate $Z$ remains circle-valued, with globally defined differential $dZ$. On the lifted target cylinder the following primitive retains the dependence of the true area element on both coordinates:
$$
 \alpha=\rho S\,dZ+\rho^2(k_1(S)\sin Z-k_2(S)\cos Z)\,dS,\qquad
 d\alpha=\rho H(S,Z)\,dS\wedge dZ .
$$
Set $s_0=0$, $s_1=L/2$, $S_i=S(s_i,0)$, using the same lift. For either boundary circle oriented by increasing material $v$, (6) gives
$$
 \left| \frac1{2\pi\rho}\oint\Psi^*\alpha-\eta S_i\right|
 \le\Delta\sqrt{1+e}+\frac{0.461}{2\pi}\Delta<0.154 .
\tag{7}
$$
The original half-annulus has area $2\pi\rho L/2$. The diffeomorphism has single orientation sign. Stokes' theorem, (5) and (7) yield
$$
 \left|\, |S_1-S_0|-L/2 \,\right|
 \le 2(0.154)+0.004 L/2<0.321 .
\tag{8}
$$
This proof admits multiple graph crossings within each station strip and arbitrary material orientation. Since $|dq/ds|\le1$ and $q(s+L/2)=q(s)+\pi$, the horizontal center chord between $S_0$ and $S_1$ has length at least $2\cos(0.321/2)>1.974$. The full spatial center separation is at least this large.

Write $m_i=[Y(s_i,0)+Y(s_i,\pi)]/2$. The two $X$ points corresponding to these labels under $\Psi$ are within $d$ of the two true $Y$ points. Replacing the second point's $S$ coordinate by $S_i$ costs at most $1.461\Delta$ in position, and replacing its $Z$ angle by the first point's angle plus $\eta\pi$ costs at most $0.00111\rho$. These opposite initial tube points have world midpoint exactly $C(S_i)$. Therefore
$$
 |m_i-C(S_i)|\le d+\tfrac12(1.461\Delta+0.00111\rho)<0.105,\qquad
 |m_1-m_0|>1.974-2(0.105)>7/4 .
$$
This contradicts the specified terminal midpoint distance, independently of any relative poses. It proves (2). Infimizing over the rigid group preserves the stated non-strict lower bound. A shape discrepancy defined as the supremum along a movie includes its terminal time.

## 5. An independent initial metric with excess positive curvature

In the ten-wave case the increase comes from the real center curve, independently of any final embedding. On the initial circular tube,
$
 K\,dA=-\frac{H_{vv}}{\rho}\,ds\,dv
 =-(k_1\cos v+k_2\sin v)\,ds\,dv.
$
It follows that $\int K_+\,dA=2\int\kappa_C\,ds$. In the original angular variable the tangent indicatrix has speed $\sqrt{1+p^2+(p')^2}/(1+p^2)$. When $n=10$ one has $|p|\le 1/20$ and $p'=-(1/2)\sin(10q)$. The chord bound for the concave function $x\mapsto\sqrt{1+x/4}$ on $[0,1]$ gives
$
 \int K_+\,dA\ \ge\
 4\pi\,\frac{1+(\sqrt{5/4}-1)/2}{1+1/400}
 >4\pi+0.70.
$
Here the strict last bound follows, for instance, from $\sqrt{5/4}>1.118$, $4\pi>12.56$ and $12.56(1.059/1.0025-1)>0.70$. The complete fixed-metric area and four-mark proof in Sections 1–4 was made with this alternative actual surface included in every bound. No terminal construction or refinement for the ten-wave metric is being claimed.

The argument uses the entire material metric, the topology of the two periodic coordinates, and the reach of the terminal surface when proving a positive numerical Hausdorff gap. A finite grid bound for (1) or for reach does not supply either of these continuous hypotheses. In particular no available scientific coefficient word is assigned this certificate without the applicable proofs. Run164 has different physical parameters and two other anchors. Its input and its outcomes are independent of this statement.

The normal-ball estimates used here are the positive-reach inequalities of H. Federer, *Curvature measures*, Trans. Amer. Math. Soc. 93 (1959), 418–491, Theorem 4.18. The geodesic estimate and covering and area arguments above are proved directly for these data.
