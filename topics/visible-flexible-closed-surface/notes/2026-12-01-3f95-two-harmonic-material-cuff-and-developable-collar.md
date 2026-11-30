# A two-harmonic waist inlet with material motion above .208 and a developable inner collar

On the original R395 polar material shoulder choose the fixed tangent latitude
$v(\xi)=\tfrac3{10}\sin(2\xi)+\tfrac3{400}\sin(6\xi)$ and $R=51/50$.
Set $T=\cos v\,e_\theta(\xi)+\sin v\,e_z$, $w=|T_\xi|=\sqrt{\cos^2v+(v')^2}$, $k=\operatorname{mean}w$, and $\lambda=\sqrt{k^2-1}$. Define $du=w\,d\xi/k$ with $u(0)=0$ and $\gamma_u=RT$. Use the center fixed by the quarter-turn of the horizontal coordinates and reversal of the vertical coordinate. Symmetry of $v$ gives a closed horizontal and vertical curve and carries $u$ to $u+\pi/2$ under that roto-reflection. The certificate below is for this exact quadrature definition.

**Material orbit.** Suppose a family carries this circle at phases $0$ and $\pi/4$ to $\gamma(u)$ and $R_z(\pi/4)\gamma(u-\pi/4)$, up to a common rigid placement at each time. The four-label orthogonal Procrustes formula applies for both determinant choices. For a point of this orbit the horizontal radius satisfies
$\rho\ge R(\min w)(\min\cos v)/k>.87967$. In fact integrate the planar derivative of $\gamma$ from $\xi$ to $\xi+\pi$, use antipodality, and project onto $e_r(\xi)$. The positive integral of $\sin(s-\xi)$ is 2. The height obeys $|z|\le R(\pi/4)\max|\sin v|<.24635$ by quarter-turn symmetry. The two equal horizontal singular values $\rho_0\rho_1/2$ exceed $|z_0z_1|$. The corresponding material orbits starting at $u=3\pi/8$ and $\pi/8$ yield the lower bound $2|z(\pi/8)|$ for proper and improper motions respectively. This gives the following inequality against every Euclidean motion for any complete family retaining the two prescribed material circles:
$$
\delta_{\rm mat}>.2084228780 .
$$
This meets $.05D$ whenever such a family has $D\le4.16845$. Its complete diameter, endpoint image separation, and normal tube depend on its remaining surface. [Four-label covariance and both determinant choices](2026-12-01-3f95-twofold-inlet-material-motion.md)

**Developable collar.** Put $N=T_\xi/w$, $B=T\times N$, $e=(-N+\lambda B)/k$, $n=e\times T$, and $\beta=-kU/(\lambda w^3)$ with
$$
U=(\cos^2v+2(v')^2)\sin v+\cos v\,v''.
$$
For a ruling labelled by $u$ write the developed and physical positions as $(R+l)e_r(u)-l\beta e_\theta(u)$ and $\gamma(u)+l(e-\beta T)$. Their induced metrics agree: $e_u=T-\Omega n$, $T_u=-e+\lambda n$ and $\Omega=-\lambda\beta$ give identical first fundamental forms. The material radius $1\le r\le R$ fixes
$$
l=\frac{r^2-R^2}{R+\sqrt{R^2+(1+\beta^2)(r^2-R^2)}}.
$$
Writing $D_r=R+l(1-\beta_u+\beta^2)$, the positive inverse radial derivative at fixed ruling label is $\sqrt{R^2+(1+\beta^2)(r^2-R^2)}/r$. The developed Jacobian in $(l,u)$ is $D_r> .85413$. Thus at fixed $r$ the material polar angle is strictly increasing in $u$, with degree one. Both physical polar principal curvatures are determined by the rank-one shape form, namely $0$ and $\lambda(1+\beta^2)/D_r$. On the full collar their absolute values are below **2.324427**, and on the outer circle they are below **2.036574**. This is an exact Euclidean annulus. It represents the unmarked portion of the original metric, in particular $1.014\le r\le1.02$. Any original nonzero marker inside $r<1.013$ still requires its separate normal graph.

The physical collar is embedded. Its unit normal has $n_z=\cos v(\cos v+\lambda v')/(kw)>.54859$ throughout because it is constant on each ruling. Relative to its boundary point $\gamma(u)$, the displacement stays below .05052, and the developed angular difference $\delta$ satisfies $|\delta|<.04598$. At fixed material radius, the unit polar derivative has horizontal components from $-\sin\delta\,e+\cos\delta\,T$. The previous radial support estimate implies
$$
\det(P_{xy},P_{\theta,xy}/r)\ \ge\
(1-\delta^2/2)(\min\cos v)\frac{R(\min w)(\min\cos v)}k
-|\delta|R\pi/2-.05052>.7172 .
$$
Here $|\gamma_{xy}|\le R\pi/2$ by the half-circuit integral. The circle has horizontal winding one because its projection has positive support against $e_r(\xi)$; the .05052 displacement preserves this winding for every interior parallel. Each parallel therefore has a single point in each horizontal direction. Positive $n_z$ gives a positive planar Jacobian, so at a fixed horizontal direction the projected radius increases strictly with the material radius. This proves injectivity of the whole collar.

**Interval calculation.** The generating eighth-circuit $[0,\pi/4]$ is split into 4,096 closed cells. The rational interval algorithm uses the arithmetic of the four-label certificate at scale $10^{26}$, its Machin enclosure of $\pi$, and alternating sine bounds. The triple-angle identities express $v,v',v'',v'''$ as polynomials in $\sin2\xi,\cos2\xi$ on this interval. Reflections preserve $\beta^2$ and can reverse $\beta_u$, so both signs are enclosed. For $c=\cos v,h=\sin v,d=v'$ the derivative inputs are
$$
U'=cd(c^2-2h^2+2d^2)+3hdv''+cv''',\qquad
w'/w=d(v''-ch)/w^2,\qquad
\beta_u=-\frac{(k/w)^2}{w^2\lambda}\big(U'-3U w'/w\big).
$$
Exact cumulative speed bounds put $\xi(\pi/8)$ in the panels numbered 1904 through 1905. All omitted partial panels in its lower height integral have nonnegative integrand. The integer output brackets the unrounded material witness in $(.20842287803,.20856635023)$ and $k$ in $(1.0630493266,1.0631081622)$. The complete STDOUT SHA-256 including its final newline is 91d933bb91397196a9f367147c396082d580edcd85437d5be90ee4de581a93cb. Run `node scripts/3f95_r262_waist_dual_harmonic_cuff.cjs 4096` at aa234bb3b851413797e5428f08043b767178d32e. [Integer checker](../scripts/3f95_r262_waist_dual_harmonic_cuff.cjs)

**Positive-curvature shoulder input.** Commit c591064c78156c376415e17248a9f883d143512b exports the same exact generating definition, the full physical collar's six jets, and the compensated Fourier-Hermite continuation on $R\le r\le28/25$. Reproduction parameters are `--out /tmp/twoharm --modes 72 --angles 304 --step .00032 --cells 144 --observation 289 457`. The numerical field has a separate file identity on each runner. For the positive-curvature shoulder the evaluator uses the same original $g$ as R395; the bounds above concern the generating ring and exact flat collar. [Physical field and both material angle derivatives](../scripts/3f95_r262_waist_dual_harmonic_shoulder.py)
