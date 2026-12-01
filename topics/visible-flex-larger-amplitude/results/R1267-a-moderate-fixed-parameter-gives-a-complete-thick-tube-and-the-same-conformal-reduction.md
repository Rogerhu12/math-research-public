# R1267. A moderate fixed parameter gives a complete thick tube and the same conformal reduction

**Proved.** Fix $B=1/256$, $a=\sqrt{1-B^2}$, $e=10^{-4}$, and $\rho=23/100$ in the closed-curve formulas of R1258. At every phase the actual center curve has diameter less than $1.515$ and reach at least $.445$. Its full radius-$\rho$ tube is an embedded closed torus with diameter less than $1.975$, reach at least $.215$, material displacement modulo all Euclidean motions greater than $.4999$, and positive quotient Hausdorff displacement. These are new bounds on this fixed input. They do not use the $.026$ curve-comparison bound from the much smaller parameter in R1258.

The physical radius and conformal registration of R1262 also work for this input: a unique radius $r(t)\in(.2298,.2302)$ fixes the marked modulus. After equal-area scaling the initial diameter is still $<1.975$, the reach at every phase is $>.214$, and four actual material marks give displacement $>.498$. The two traceless metric equations hold on the whole torus. The remaining factor is still $\mu_t$, with positive values and the correct area mean. No pointwise bound making $\mu_t$ close to one, and no solution of $\mu_t=1$, is claimed.

The improvement comes from comparing each quarter arc in its own centered square coordinates. The transverse bow is of order $k$, while the error along the edge is controlled by a squared heading integral. One does not add four absolute heading errors to estimate the position of every point.

## 1. One fixed input and its exact closed periods

Use the material arclength $q$ of period $2\pi$, with
$$
 q=\theta+(e/4)\sin4\theta,\qquad \lambda=1+e\cos4\theta.
$$
The map is strictly increasing and commutes with shifts by $\pi/2$. At $0\le t\le\pi/2$ set
$$
 u=2\theta-t,\qquad
 H=a\cos u,\qquad V=\sqrt{\sin^2u+B^2\cos^2u}.
$$
Let
$$
 J_B=\int_0^{\pi/2}\frac{du}{\sqrt{\sin^2u+B^2\cos^2u}},
 \qquad k=\frac{\pi}{2J_B},
 \qquad
 \alpha(u)=\frac{k}{2}\int_{\pi/2}^{u}
       \frac{dw}{\sqrt{\sin^2w+B^2\cos^2w}} .
$$
Define
$$
 T_t(q)=(V\cos\alpha,V\sin\alpha,H),\qquad
 \Gamma_t(q)=\int T_t(q)\,dq,                                    \tag{1}
$$
with the additive constant chosen, for example, by zero arclength average. All the parameters, including $B$, are fixed once; $B$ is not a resolution-dependent sequence.

Since $|T_t|=1$, the parameter $q$ is the actual arclength. On shifting $\theta$ by $\pi/2$, the horizontal part of $T_t$ rotates by $\pi/2$ and its vertical part changes sign. The factor $\lambda$ is unchanged. The four corresponding integrals sum to zero, so (1) is an actual closed curve, not only a periodic tangent. Centering its primitive makes the corresponding roto-reflection act without a translation.

A useful elementary bound is
$$
                              0<k<.24.                           \tag{2}
$$
Indeed $V(u)^2\le u^2+B^2$ for $0\le u\le\pi/2$, so
$$
 J_B\ge \operatorname{arsinh}\!\left(\frac{\pi}{2B}\right)
     >\log(\pi/B)>\log768>6.61 .
$$
Here $\pi>3$, $\log2>.69$, and $\log3>1.09$ suffice. The two logarithmic lower bounds follow, for instance, by retaining positive terms in
$\log((1+x)/(1-x))=2\sum_{j\ge0}x^{2j+1}/(2j+1)$ at $x=1/3$ and $x=1/2$. Using $\pi<22/7$ gives (2). The same series gives $\log2<.7$.

All displayed decimal bounds below are strict rational inequalities derived from (2) and $B=1/256$.

## 2. A quarter arc before the small clock perturbation

First set $\lambda=1$, keeping this same $B$, $a$, and $k$. This step defines a comparison of positions; it does not change the actual input.

For $0\le u\le\pi$,
$$
 V(\pi-u)=V(u),\qquad \alpha(\pi-u)=-\alpha(u),\qquad
 \alpha(0)=-\pi/4,\qquad\alpha(\pi)=\pi/4.
$$
Thus one horizontal quarter chord is parallel to the $x$ axis. Its length is
$$
 d=\int_0^{\pi/2} V(u)\cos\alpha(u)\,du.                          \tag{3}
$$
The four chords form a square of side $d$. Place this square about the origin, and describe its lower edge arc by
$$
 \begin{aligned}
 x_B(u)&=-d/2+\frac12\int_0^u V(w)\cos\alpha(w)\,dw,\\
 y_B(u)&=-d/2+\frac12\int_0^u V(w)\sin\alpha(w)\,dw,\\
 z_B(u)&=(a/2)\sin u .
 \end{aligned}                                                   \tag{4}
$$
The other three arcs are obtained by the horizontal quarter-turn and reversal of the vertical coordinate. The single comparison curve to be used throughout consists of the four radius-$1/2$ semicircles
$$
              x_*(u)=-\tfrac12\cos u,\qquad
              y_*(u)=-\tfrac12,\qquad
              z_*(u)=\tfrac12\sin u                              \tag{5}
$$
and their same three roto-reflected copies.

For $0<u\le\pi/2$ put
$$
 L(u)=\log\cot(u/2).
$$
Because $V(u)\ge\sin u$,
$$
 |\alpha(u)|\le(k/2)L(u),\qquad |\alpha(u)|\le\pi/4.               \tag{6}
$$
The two integral estimates needed here are
$$
 \int_0^{\pi/2}\sin u\,L(u)\,du=\log2<.7,\qquad
 \int_0^{\pi/2}\sin u\,L(u)^2\,du<1.                             \tag{7}
$$
For the first, the substitution $x=\cos u$ gives
$\int_0^1\operatorname{arctanh}x\,dx=\log2$.
For the second, further setting $x=\tanh y$ gives
$$
 \int_0^\infty y^2\operatorname{sech}^2y\,dy
 <4\int_0^\infty y^2e^{-2y}\,dy=1 .
$$

Since $0\le V-\sin u\le B$ on this interval, define the two total error budgets
$$
 \begin{aligned}
 P&=\int_0^{\pi/2}(V-\sin u)\,du
       \le\pi B/2<.0062,\\
 L_0&=\int_0^{\pi/2}\sin u\,(1-\cos\alpha)\,du
       \le(k^2/8)\int_0^{\pi/2}\sin u\,L(u)^2\,du<.0072.
 \end{aligned}                                                   \tag{8}
$$
For
$$
 f(u)=V(u)\cos\alpha(u)-\sin u
$$
the positive part has integral at most $P$, and the negative part has integral at most $L_0$. Therefore (3) gives
$$
                         -.0072<d-1<.0062.                       \tag{9}
$$

The maximum outward horizontal bow occurs at $u=\pi/2$:
$$
 b=-\frac12\int_0^{\pi/2}V(u)\sin\alpha(u)\,du .
$$
Equations (6)--(7) and $1/\sqrt2<5/7$ give
$$
 b\le \frac{k}{4}\log2+\frac{\pi B}{4\sqrt2}
      <.042+\frac{110}{50176}<.0443 .                            \tag{10}
$$
This estimate uses the integral of the heading weighted by $\sin u$. The heading itself need not be uniformly close to zero.

## 3. The complete position comparison, including the clock

The centered edge coordinate has a particularly small error. For $0\le u\le\pi/2$,
$$
 x_B(u)-x_*(u)
   =-\frac12\int_u^{\pi/2} f(w)\,dw .
$$
Any subinterval integral of $f$ has positive and negative parts bounded by $P$ and $L_0$. Thus
$$
 |x_B-x_*|<.0036 .
$$
Reflection about $u=\pi/2$ gives the same bound on the other half of the arc. By (9)--(10),
$$
 |y_B-y_*|<.0036+.0443=.0479 .
$$
Finally,
$$
 |z_B-z_*|\le(1-a)/2<B^2/2<.000008 .
$$
Consequently the Euclidean position error on each full quarter arc is
$$
 |\Gamma_B-\Gamma_*|
 <\sqrt{.0036^2+.0479^2+.000008^2}<.0481 .                        \tag{11}
$$
The same centered comparison is compatible with all four roto-reflected arcs, so (11) holds on the entire closed curve. It is not multiplied by four.

For a general phase, the unclocked curve is the same curve with a shifted material starting station. The preceding comparison therefore applies at every phase. Restore the actual clock while keeping the two primitives equal at one station. The difference of their position integrals over any subinterval of a full period is at most
$$
 e\int_0^{2\pi}|\cos4\theta|\,d\theta=4e=.0004 .
$$
Thus, after an allowed translation at each phase, the actual curve in (1) satisfies the uniform full-period position estimate
$$
                       |\Gamma_t-\Gamma_*|<.05.                 \tag{12}
$$
The comparison associates the same values of $\theta$ (and the same phase shift) to the two curves. Translating a whole curve has no effect on the chord, reach, or quotient estimates.

Here are the chord facts about $\Gamma_*$ needed below. Its diameter is $\sqrt2$. Points on a single semicircle have distance at most one. Points on opposite arcs have squared distance
$$
                     1+\cos^2((u_1+u_2)/2),
$$
between one and two. For points on consecutive arcs the squared distance is
$$
               1+\tfrac12(\cos u_1-\cos u_2+\sin u_1\sin u_2).    \tag{13}
$$
Its upper bound is two: for $z=\cos u_2$, maximization in $u_1$ gives
$\sqrt{2-z^2}-z\le2$.

Moreover, if the smaller circular arclength gap of the two reference points is at least $\pi/2$, their chord is at least one. For consecutive arcs this gap means $u_2\ge u_1$ in their cyclic order, making the parentheses in (13) nonnegative. Opposite arcs already have the stated lower bound, and on one arc the only eligible pair is its two endpoints.

The actual clock satisfies
$$
 q(\theta+\pi/2)=q(\theta)+\pi/2,\qquad
 q(\theta+\pi)=q(\theta)+\pi.
$$
It is increasing, so a smaller actual arclength gap at least $\pi/2$ has the same gap classification in $\theta$. Applying (12) to both points proves
$$
 \begin{gathered}
                    \operatorname{diam}\Gamma_t<\sqrt2+.1<1.515,\\
 |\Gamma_t(q')-\Gamma_t(q)|>.90
   \quad\hbox{if the smaller actual arclength gap is at least }\pi/2 .
 \end{gathered}                                                   \tag{14}
$$

## 4. All normal chords, including near pairs

Put
$$
 E_\perp=(-\sin\alpha,\cos\alpha,0),\qquad
 N=T_t\times E_\perp .
$$
The exact derivatives of (1) give
$$
 T_t'\cdot E_\perp=k/\lambda,\qquad
 T_t'\cdot N=-2a\sin u/(\lambda V).
$$
Therefore, in the true arclength variable,
$$
 |\Gamma_t''|
 \le\frac{\sqrt{k^2+4}}{1-e}<2.016=:K_* .                         \tag{15}
$$

We give the remaining pair estimates to establish a full center-curve reach, rather than only a focal radius. Let $\ell$ be the smaller arclength gap of two points. For $0<\ell\le1.5$, put $\beta=K_*\ell/2<\pi/2$. Projection onto the midpoint tangent gives the lower chord bound
$$
                         |d_{\rm ch}|\ge2\sin\beta/K_* .
$$
The chord makes angle at most $\beta$ with the initial tangent $T_0$. To verify this, for any unit $n_0\perp T_0$ the tangent at arclength $v$ has dot product with
$n_0\cos\beta-T_0\sin\beta$ at most $\sin(K_*v-\beta)$. The tangent angle from $T_0$ is at most $K_*v$, and $K_*v-\beta$ ranges in $[-\beta,\beta]$. Integration from zero to $\ell$ gives zero as the upper bound. The same argument with every choice of $n_0$ proves the assertion. It follows that
$$
               2|d_{\rm ch}\cdot n_0|\le K_*|d_{\rm ch}|^2.       \tag{16}
$$

For $1.5\le\ell\le\pi/2$, projection onto the midpoint tangent is still valid and gives
$$
 |d_{\rm ch}|\ge2\sin(K_*\ell/2)/K_*>.98 .                        \tag{17}
$$
For example $K_*\ell/2$ is between $1.512$ and $1.584$, where the elementary cosine bound about $\pi/2$ makes the last rational lower bound strict. Gaps at least $\pi/2$ use (14).

Take any normal vector $v_0$ to the curve at a foot, with $|v_0|\le.445$. For another curve point with chord $d_{\rm ch}$, the local case satisfies
$$
 |d_{\rm ch}-v_0|^2-|v_0|^2
 \ge (1-.445K_*)|d_{\rm ch}|^2>0 .
$$
For the intermediate and far cases, (17) and (14) give $|d_{\rm ch}|>.90>2(.445)$, and the same strict difference follows from
$$
 |d_{\rm ch}|^2-2d_{\rm ch}\cdot v_0
 \ge |d_{\rm ch}|\big(|d_{\rm ch}|-2|v_0|\big).
$$
Every such normal ball has a unique curve foot. Conversely any point at distance less than $.445$ from a compact regular curve has a nearest foot, and its displacement is normal. The argument also proves injectivity of the curve itself. Hence, at every phase,
$$
                         \operatorname{reach}(\Gamma_t)\ge.445. \tag{18}
$$
All signs of the curve normal direction and all pairs have been included.

## 5. The actual closed tube, all phases, and the eight labels

Use a full periodic Bishop frame $(E_1,E_2)$ of the normal plane. Such a frame is explicit here. With the common coordinate $w=\theta-t/2$, so that $u=2w$, put
$$
 \psi(w)=-\frac{k}{2}\operatorname{arsinh}
                    \left(\frac{a\sin2w}{B}\right),\quad
 E_1=\cos\psi\,E_\perp+\sin\psi\,N,\quad
 E_2=-\sin\psi\,E_\perp+\cos\psi\,N .
$$
Differentiation gives $\psi_q=-E_\perp'\cdot N$, so
$E_j'=-\gamma_jT_t$. The displayed functions are periodic, with no residual frame holonomy. Let
$$
 Z_t=E_1\cos v+E_2\sin v,\qquad
 X_t(q,v)=\Gamma_t(q)+\rho Z_t(q,v),\qquad \rho=.23.               \tag{19}
$$
Both $q$ and $v$ have their true period $2\pi$. Its metric is
$$
 dX_t^2=h_t^2dq^2+\rho^2dv^2,\qquad
 h_t=1-\rho(\gamma_1\cos v+\gamma_2\sin v)>0.                     \tag{20}
$$

Every point in (19) has its unique center-curve foot by (18), and then a unique normal angle. Thus (19) is an embedding. Its outward normal is $Z_t$. For $|\sigma|<.215$, the full signed parallel map is
$$
 X_t+\sigma Z_t=\Gamma_t+(\rho+\sigma)Z_t,\qquad
                      0<\rho+\sigma<.445 .
$$
This map is injective on its entire product domain by the same center-foot uniqueness. It is regular because $(\rho+\sigma)K_*<1$. A nearest point on the compact torus has a normal displacement, so the injective regular normal product proves
$$
 \operatorname{diam}X_t<1.515+.46=1.975,\qquad
                         \operatorname{reach}(X_t)\ge.215       \tag{21}
$$
for every phase. In particular the reach exceeds one tenth of either the initial diameter or the common upper bound $1.975$.

For the material displacement take the same eight actual labels
$$
                 (q_j,0),(q_j,\pi),\qquad q_j=j\pi/2,\quad0\le j<4 .
$$
Their two-point averages are the true center points $\Gamma_t(q_j)$, regardless of the Bishop frame. The four initial horizontal points form a quarter-rotation orbit and their alternating sum is zero. Their initial vertical heights also have zero alternating sum. The terminal alternating center average has vertical absolute value
$$
                               a(1-e/3)/2 .
$$
One may check these claims directly from the global height primitive
$$
 a\left[\frac12\sin(2\theta-t)
       +\frac e{12}\sin(6\theta-t)+\frac e4\sin(2\theta+t)\right].
$$
At $q_j$ one has $\theta_j=j\pi/2$. The displayed values are zero at $t=0$ and alternate as $-a(1-e/3)(-1)^j/2$ at $t=\pi/2$. Additive constants cancel in the alternating sum.

Translations cancel from the initial alternating average, and every orthogonal map, including a reflection, preserves its zero value. Averaging the eight material errors therefore gives the exact lower bound
$$
                      \delta_{\rm mat}\ge a(1-e/3)/2>.4999.       \tag{22}
$$
For example $a>1-B^2>.99998$ and $1-e/3>.99996$ suffice. This is larger than $.2(1.975)=.395$.

The positive shape displacement also survives this change of $B$. The center bending integral is
$$
 \int|\Gamma_t''|^2\,dq
 =\int_0^{2\pi}\frac{k^2+4\Phi(2\theta-t)}
                         {1+e\cos4\theta}\,d\theta,\qquad
 \Phi(z)=\frac{a^2\sin^2z}{1-a^2\cos^2z}.
$$
For every $0<B<1$, $\Phi$ decreases strictly with $\cos^2z$. Hence the difference
$\Phi(2\theta)-\Phi(2\theta-\pi/2)$ has sign
$-\operatorname{sign}(\cos4\theta)$ except at its zeros. Pairing $\theta$ with $\theta+\pi/4$ makes the difference of the endpoint energies strictly positive, because the paired weight difference is
$-2e\cos4\theta/(1-e^2\cos^24\theta)$.
Thus the center curves are not congruent. The radius-$\rho$ tube determines its center as $X-\rho N_{\rm out}$, so its two endpoint images are not congruent either. For compact images, a zero infimum of Hausdorff distances over Euclidean motions would have a convergent subsequence of bounded translations and orthogonal parts and would give an exact congruence. Therefore $\delta_E>0$.

As in R1258, (20) pays the transverse and mixed rows of a fixed metric, while the longitudinal row still varies.

## 6. The complete R1262 radius adjustment with the new constants

This section uses the global marked harmonic-coordinate construction of R1262. Only the input bounds that change with $B$ are recalculated here.

For any $.229\le r\le.231$, let
$$
 h=1-r\gamma_t(q)\cdot e_v,\qquad
 C(r,t)=\min_{x=q+\mathrm{periodic}}
       \left\langle (r/h)x_q^2+(h/r)x_v^2\right\rangle ,
                                                                    \tag{23}
$$
where the average is on the material square. By (15),
$$
                         .534<h<1.466 .
$$
The trial $x=q$ and the exact angular average of $1/h$ give $C<1.14r$. The longitudinal part of the minimizing energy is at least $r$ by Cauchy--Schwarz and $\langle h\rangle=1$. Hence
$$
                       \left\langle x_v^2/r^2\right\rangle
                           <.14/.534<.263 .
$$
Differentiating the minimized energy, as in R1262, gives
$$
 C_r=\left\langle x_q^2/h^2-x_v^2/r^2\right\rangle .
$$
Here $\langle x_q\rangle=1$ and
$$
 \langle h^2\rangle
 \le1+\tfrac12(.231\cdot2.016)^2<1.1085,\qquad 1/1.1085>.902 .
$$
It follows that
$$
                              C_r>.639 .                         \tag{24}
$$

In the common coordinate $w=\theta(q)-t/2$, the energy coefficients are $r/H_t,H_t/r$, where
$$
 H_t(w,v)=1+e\cos(4w+2t)-r\,{\bf K}(w)\cdot e_v,\qquad
 {\bf K}=(T_w\cdot E_1,T_w\cdot E_2).
$$
Only the displayed clock depends on phase. The estimates above give $H_t>.534$ and $|H_t-H_0|\le.0002$. Thus the ratio of either energy coefficient at the two phases, in either order, is less than $1.00038$. The minimized energies satisfy the same comparison, so at $r_0=.23$,
$$
                |C(r_0,t)-C(r_0,0)|<.00038(1.14)(.23)<.000101 .
$$
Since $.639(.0002)>.000101$, (24) gives one unique smooth
$$
                     r(t)\in(.2298,.2302),\qquad
                     C(r(t),t)=C(r_0,0).                         \tag{25}
$$

The quarter glide $(q,v)\mapsto(q+\pi/2,-v)$ is an actual isometry of the new tube metric as well: the position is its world roto-reflection, $E_1$ transforms by that reflection, and $E_2$ by its negative. Therefore the harmonic-coordinate periods and degree-one proof in R1262 apply without change. Let $\Xi_t$ be those centered marked harmonic coordinates. With the same endpoint mark choice described in the next paragraph, put
$$
 \Phi_t=\Xi_t^{-1}\circ((x,y)\mapsto(x+b(t),y))\circ\Xi_0,\qquad
 F_t=\ell(t)X_{r(t),t}\circ\Phi_t,\qquad
 \ell(t)=\sqrt{r_0/r(t)} .                                        \tag{26}
$$
Then this is a true closed embedded family and
$$
 F_t^*e=\mu_tg_0,\qquad \mu_0=1,\qquad
 g_0=X_{r_0,0}^*e,\qquad\int_M(\mu_t-1)\,dA_0=0 .                \tag{27}
$$
The area identity follows from the actual tube area $4\pi^2r$ and the scale in (26), not from a formal rescaling of a metric.

For the four-label choice of R1262, take the terminal point $(q,v)=(0,\pi)$. Choose an initial point $(0,v_*)$ with the same harmonic $y$ coordinate, and choose the terminal $x$ translation to match the two points. The whole initial transverse circle maps onto the harmonic $y$ circle, so such a point exists. Equivariance matches the four quarter-glide labels at the endpoint.

The initial alternating average has norm at most $r_0B<.0009$: the center heights are zero and a unit normal at that initial station has vertical component at most $B$. At the terminal station the center height is $-a(1-e/3)/2$ and $E_{1,z}>0$. Indeed the explicit phase there is
$$
 \psi(-\pi/4)=\frac k2\operatorname{arsinh}(a/B)\in(0,\pi/4);
$$
the upper bound follows from
$\operatorname{arsinh}(a/B)=\int_0^{\pi/2}a\cos u\,du/V(u)<J_B$.
Thus the terminal $v=\pi$ offset adds a negative vertical displacement. Since $\ell>.9995$, the same alternating-mark inequality proves
$$
               \delta_{\rm mat}\ge
                 \ell(\pi/2)a(1-e/3)/2-r_0B>.498 .               \tag{28}
$$

Finally $.9995<\ell<1.0005$, and the full curve tube in (18) gives
$$
 \operatorname{reach}(F_t)
 \ge\ell(t)\min(r(t),.445-r(t))
 >.9995(.2148)>.214 .
$$
The initial image is unchanged, with $D_0<1.975$; even the diameters of all phases are $<1.977$. Equation (28) exceeds one fifth of either bound. The shape quotient remains positive by the same alternative used in R1262: if the terminal radius differs from $r_0$, the scaled solid tubes have different maximal inscribed-ball radii; if it equals $r_0$, their center bending energies differ. The full center-foot certificate above supplies the needed exact interior-distance formula.

## 7. What this input supplies for a full solve

The fixed values
$$
                 B=1/256,\qquad e=10^{-4},\qquad r_0=.23,
                 \qquad 0\le t\le\pi/2
$$
supply a new, complete geometrical input with both material circles closed, full all-pair normal-radius bounds, the required macroscopic material witness, and a noncongruent pair of images. The elliptic parameter $1-B^2=1-2^{-16}$ retains its complement as an ordinary exactly representable binary number; no vanishing complement has to be recovered by subtracting numbers that round to one.

Either the original tube representation (19) or the whole conformally registered representation (26) may be used as the initial world field of a new full solve. The latter reduces the entire metric discrepancy to $|\mu_t-1|$. Equations (25)--(27) do not solve that scalar equation, do not bound it by the required tolerance, and do not provide its refinement. In particular neither the exact local two-height collar of R1258 nor its potentially large second form is being substituted for the real side of this torus. A physical common-metric correction must still preserve the complete geometry and the actual material witness.
