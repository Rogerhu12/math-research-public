# R1265. A finite spatial flattening of every section strictly lowers the whole-film Gram maximum

**Proved.** For the initial R1263 tube metric, a physical shortening of its moving centers and a noncircular cross-section of the same perimeter reduce the supremum of the actual relative Gram operator error over the entire film from $>6.18$ to $<5.78$. The comparison uses the same initial surface, metric, labels and phases, including the physical initial value. After the change both the mixed and transverse coefficients are still exact everywhere. The resulting closed embedded surfaces have all-phase reach at least $.195$, initial diameter $<1.927$, material quotient displacement $>.47$, and positive unmarked quotient displacement. This is one finite decrease on a fixed input. Its bound is far from one part per million.

## 1. Fixed coordinates and a true world ellipse

Use the R1263 curve $\mathcal T(l)$, $L,\delta(t)=-\bar j t/2$, $c(l)=ds/dl$, $\rho=.23$, $B=2^{-128}$ and $0\le t\le\pi/2$. Denote its actual sphere-parallel Bishop pair at $l+\delta$ by $E_t=(E_{1,t},E_{2,t})$. The coordinate $v$ is the angular label with respect to these Bishop frames at every time. Relative to the Frenet labels of R1263 this is precisely its registered version (3) followed by the fixed initial conversion of angle. Both fields in the present comparison use this identical choice. In the Bishop pair let
$$
 k_t(l)=(\cos\chi(l+\delta),\sin\chi(l+\delta)),\qquad
 \chi=\arctan(g/k)-\psi .
$$
Here $k$ without a subscript is the small constant of R1258, $g=-2a\sin2u/V$, $\psi=-(k/2)\operatorname{arsinh}(a\sin2u/B)$. In particular $k_{t,1}>0$: the two terms being subtracted in $\chi$ have the same sign, with magnitudes $<\pi/2$ and $<\pi/4$. The derivative of either director with respect to $l$ is $-k_{t,i}\mathcal T_t$. The circular comparison and its initial metric have lengths
$$
 H_t=c-\rho k_t\cdot e_v,\quad H_0=c-\rho k_0\cdot e_v,\qquad
 g_0= H_0^2dl^2+\rho^2dv^2,\qquad e_v=(\cos v,\sin v).
$$
Throughout $c>.499$; no upper bound on its value near the weak curvature stations will be needed.

Choose a smooth nondecreasing $\zeta(t)$, zero at and before $0$, equal to one at and after $B^4$, with values in $[0,1]$ (integrate a standard flat positive bump on the open interval and normalize). For $d=.04\zeta$ set
$$
 m_d=\frac1{2\pi}\int_0^{2\pi}\sqrt{(1+d)^2\sin^2z+(1-d)^2\cos^2z}\,dz,\quad
 A=\frac{\rho(1+d)}{m_d},\qquad b=\frac{\rho(1-d)}{m_d}.
$$
The inequalities $1\le m_d\le\sqrt{1+d^2}$ follow respectively from the norm of the average after rotating the vectors $((1+d)\sin z,(1-d)\cos z)$ back to the unit reference direction, and from concavity of the square root. Equivalently the lower bound follows by taking their scalar product with $(\sin z,\cos z)$ and integrating. Thus $A\le.2392$, $b>.2206$, and at full activation $b\le.2208$. Let
$$
 v(\theta)=\rho^{-1}\int_0^\theta\sqrt{A^2\sin^2z+b^2\cos^2z}\,dz,\qquad
 Y_d(v)=(A\cos\theta(v),\,b\sin\theta(v)).
$$
This is a smooth positive circle clock of winding one. It takes the quadrant endpoints to the same labeled endpoints, preserves both axis reflections and commutes with the antipodal shift. It gives $|Y_d'|=\rho$ exactly.

The *world* field, written in those fixed labels, is
$$
 F_t=(1-d)\widehat\Gamma_t(l)+E_t(l)Y_d(v),\qquad
 (F_t)_l=H\,\mathcal T_t,\quad H=(1-d)c-k_t\cdot Y_d,\qquad
 (F_t)_v=E_t Y_d'(v).                                                \tag{1}
$$
The R1263 center is physically shortened, and its transverse section is changed to an actual ellipse. This construction preserves both position periods and is smooth in both material variables and time. At $t=0$, (1) is exactly the initial circular surface with metric $g_0$. Positivity follows from $H\ge .96c-.2392>0$. The future metric is exactly $H^2dl^2+\rho^2dv^2$. The full relative operator error is $|(H/H_0)^2-1|$, with no discarded off-diagonal contribution.

## 2. A uniform worst-case estimate after the change

First consider $t\ge B^4$. If $\cos v\ge0$, then $Y_{d,1}\ge0$ by the ellipse clock, so $k_t\cdot Y_d\ge-b$. The denominator satisfies $H_0\ge c-\rho$. If $\cos v<0$, write $z=1-|\sin v|$. Positivity of $k_{0,1}$ gives $H_0\ge c-\rho+\rho z$. There is a uniform bound
$$
 |Y_d|\le b+C_1 z,\qquad C_1<.11<\rho.
$$
Indeed $|Y_d|-b\le(A^2-b^2)\cos^2\theta/(2b)$. Measure angles to the closest endpoint on the minor axis, within the relevant quadrant. Since the arclength clock speed is at least $b/\rho$, and $x\le(\pi/2)\sin x$ for $0\le x\le\pi/2$, we get $|\cos\theta|\le(\pi\rho/(2b))|\cos v|$. Now $\cos^2v\le2z$, and the preceding explicit $A,b$ bounds give $C_1\le ((.2392)^2-(.2206)^2)/.2206\,(\pi\cdot.23/(2\cdot.2206))^2<.11$. Thus
$$
 \frac H{H_0}\le\frac{.96c+b+C_1z}{c-\rho+\rho z}
 \le\frac{.96c+b}{c-\rho}
 \le\frac{.96(.499)+.2208}{.499-.23}<2.603 .                       \tag{2}
$$
The middle inequality holds because $C_1<.11$ while $\rho(.96c+b)/(c-\rho)>.96\rho$. The same final bound was already obtained in the case $\cos v\ge0$.

On the interval $0\le t\le B^4$, the R1263 bound $|\chi_l|=|\eta|\le a(k^2+4)/(Bk^2)\le5/B^3$ follows from $k\ge B$ and $k<.018$. Also $\bar j<2.001$, so $|\chi(l+\delta)-\chi(l)|<6B$ there. The ellipse clock differs from its unit-angle reference by less than $.067$ radians: the magnitude of its derivative minus one is bounded by $.042$, and one can integrate from a quadrant endpoint within $\pi/2$. Hence $|Y_d-\rho e_v|<.01+.23(.067)<.026$. The center shortening contributes a nonpositive term to $H-H_0$, whence
$$
 H/H_0\le1+\frac{.026+6\rho B}{c-\rho}<1.11 .
$$
All ratios are positive. Negative normalized errors have magnitude $<1$, so (2) proves that the whole-film Gram supremum is $<2.603^2-1<5.78$. No narrowing of the included times or of the spatial domain takes place in this estimate.

## 3. A true comparison mark in the original field

Choose $0<u<\pi/4$ with $\sin2u=16B$, set $l=l(u)$ and choose the positive time $t=4l(u)/\bar j$. It is in $[0,\pi/2]$, since $u<.001$, $j<2.001$ and $\bar j>1.99$. Then $l+\delta=-l$ exactly. Here $|g|=32a/\sqrt{1+256a^2}>1.99$, $c<(1+e)/1.99<.503$ and $|\psi|\le .009\operatorname{arsinh}(16)<.0315$. Also $|\arctan(g/k)|>\pi/2-.01$. It follows that $\chi(l)<0$ and $\sin|\chi(l)|>.999$. For instance $0<\pi/2-|\chi|<.0415$ and $\cos x\ge1-x^2/2$. Oddness gives $\chi(-l)=-\chi(l)$. At $v=-\pi/2$, $k_0\cdot e_v=\sin|\chi|$ and $k_t\cdot e_v=-\sin|\chi|$. Thus in the actual R1263 circular comparison,
$$
 H_t/H_0>(.503+.23\cdot.999)/(.503-.23\cdot.999)>2.68 .
$$
Its whole Gram supremum exceeds $2.68^2-1>6.18$. Together with (2) this proves a strict finite reduction in the supremum of the same initial-metric error over the same compact phase and material domain. The comparison is with the fully angle-registered circular field and does not rely on the huge raw Frenet shear in the other chart.

## 4. The full closed normal product

The center reach for (1) is at least $(1-d).455\ge.4368$. This follows by uniform spatial scaling of the actual centers in R1263. Its normal-frame coordinates are the same. Each elliptical section has all positive curvature with minimum radius of curvature $b^2/A>(.2206)^2/.2392>.203$. The full signed planar normal product of the section on $|\sigma|<.195$ is injective and regular. One direct justification uses its support $p$ in plane normal angle: the support of the signed parallel is $p+\sigma$ and its radius of curvature is $p+p''+\sigma>.203-.195>0$. Thus at each distance it is a regular strictly convex embedded loop (integrating the tangent projections gives its unique support contacts), and different distances give strictly nested convex bodies by addition of a positive constant to the support. This handles same-section near and far pairs, for either sign.

The space normal of (1) is the planar section normal in the director plane, because $F_l$ is parallel to the center tangent and $F_v$ is the section tangent. Every signed product point has vector from its section center in that normal plane of length at most $A+.195\le .4342<.4368$. Thus the center foot is unique in space for *all* pairs from different sections and all different product distances. The longitudinal derivative of a parallel has nonzero tangent component as well: its normal-plane offset has norm $<.4368$ and lies inside the center's regular focal tube (the scaled center curvature is at most $2.001/.96$). Altogether the side is embedded and has reach at least $.195$. Initially $D_0<1.927$, so this uniform lower bound exceeds $.1D_0$. No curvature derivative or Frenet-torsion estimate for the long direction was used as a substitute for the nonlocal normal product.

For the four longitudes $s=j\pi/2$ use the opposite labels $v=0,\pi$. Their average is $(1-d)\widehat\Gamma_t(s)$ in (1). Initially the alternating average is zero; R1263's terminal center comparison gives magnitude at least $a(1-e/3)/2-.00331$ before scaling. Hence
$$
 \delta_{\rm mat}\ge .96\,[a(1-e/3)/2-.00331]>.47
$$
for every Euclidean alignment including reflections. The solid elliptical disks in these same normal planes form an embedded closed disk bundle by the true center-foot inequality, and their union fills the bounded side. Each of its interior points is in one of those elementary disks and has distance at most $b$ to the spatial boundary, by moving in its own plane to the ellipse. Indeed no inscribed planar disk has radius exceeding the smaller semiaxis. Initially the solid circular tube has inradius exactly $\rho$, as established in R1262 or directly on the center. Terminally $b\le.2208<\rho$. The endpoint compact unmarked images are noncongruent under all Euclidean motions; their quotient Hausdorff distance is positive by compactness of bounded alignments.

This deformation leaves a substantial longitudinal metric error. A single finite reduction does not prove that repeated flattening will preserve the normal tube, eliminate the remaining coefficient, or converge on the fixed input.
