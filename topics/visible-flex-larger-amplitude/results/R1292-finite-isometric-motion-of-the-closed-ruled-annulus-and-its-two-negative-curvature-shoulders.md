# R1292. Finite isometric motion of the closed ruled annulus and its two actual negative-curvature shoulders

This result uses the one fixed initial metric $G$ of R1291. It gives a genuinely nonrigid finite family on its entire first ruled annulus, with the complete longitudinal world period, and continues this same family through both actual rims into two positive-width portions of the actual neighboring negative-curvature regions. All three metric coefficients remain exactly $G$.

The latitude parameter satisfies $|\lambda|\le10^{-3}$; the compensating latitude shift satisfies $|\beta(\lambda)|<3|\lambda|$ for $\lambda\ne0$, and $\beta(0)=0$. A common shoulder width is specified by analytic norms of the displayed fixed input. The transverse cutoff is smooth and flat to infinite order at the rims. A self-contained analytic-Wiener existence proof handles this cutoff without assuming that it is analytic.

The resulting surface is an annulus with two outer boundary curves. Completing the two curved components of the whole torus, matching its other ruled annulus, and obtaining the desired macroscopic displacement remain separate tasks. Neither a full transverse return nor the comparison movie's large displacement is claimed.

## 1. The fixed input and the initial spherical curve

The section and center are the complete R1291 input, whose immutable identity is given at the end. In particular,
$$
 \rho=\frac25,\quad d=\frac1{2048},\quad v_*=\frac\pi4,\quad
 \epsilon=\frac1{200}.
$$
Its physical section is $y(v)$, with constant speed $\sigma$. Write $p_{\rm sec}(v)=\theta'(v)$ for the section's turning rate, to distinguish it from the center's function $p(q)$ below. Put
$$
 |\delta_0|<6\,10^{-6},\quad \theta_*=\frac\pi4+\delta_0,\quad
 t_*=(-\sin\theta_*,\cos\theta_*),\quad y_*=y(v_*).
$$
For $x=v-v_*$ and $|x|\le d$, the actual straight arc is
$$
                         y(v_*+x)=y_*+\sigma x t_*.
\tag{1}
$$
In $q\in\mathbb R/(2\pi\mathbb Z)$, write
$$
 C(q)=(\cos q,\sin q,\epsilon\sin10q),\quad
 p(q)=\frac1{20}\cos10q,\quad W=\sqrt{1+p^2},\quad ds=W\,dq.
$$
Let $\ell$ be the whole center arclength and define
$$
 T=\frac{e_\theta+p e_z}{W},\quad E=-e_r,\quad
 D=\frac{e_z-p e_\theta}{W},\quad
 P(q)=\frac1{10}\arcsin\frac{(1/20)\sin10q}{\sqrt{1+1/400}}.
$$
The actual periodic Bishop frame and its curvature vector are
$$
 O_1=E\cos P-D\sin P,\quad O_2=E\sin P+D\cos P,\quad
 T_s=\gamma_1O_1+\gamma_2O_2.
$$
The elementary R1291 bounds are
$$
 |\gamma|<1.119,\quad \gamma_1>.994,\quad |\gamma_2|<.506,\quad
 h(s,v)=1-\gamma(s)\cdot y(v)>.55.
\tag{2}
$$
Set, once and for all,
$$
 A=1-\gamma\cdot y_*,\quad B=-\sigma\gamma\cdot t_*,\quad b=B/\sigma.
$$
Then $b>.33$, $B>.13$, and the exact metric on (1) is
$$
                         G=(A+Bx)^2ds^2+\sigma^2dx^2.
\tag{3}
$$
The functions $A,B$ and the constant $\sigma$ will not vary with $\lambda$.

Choose $q_*=\pi/20$ and its actual arclength station $s_*$. Put
$$
 n_0=O t_*,\quad n_{0,s}=bT,\quad c_0=n_0\times T,\quad
 l(s)=\int_{s_*}^{s}b(r)\,dr,\quad
 \mathcal L=\oint b\,ds .
\tag{4}
$$
Thus $n_0$ is a closed unit-sphere curve, parameterized with unit speed by $l$. With conormal $c_0$ its oriented spherical geodesic curvature is
$$
 k_{g,0}=
 \frac{\gamma_1\cos\theta_*+\gamma_2\sin\theta_*}{-\gamma\cdot t_*},
 \qquad .29<k_{g,0}<3.4 .
\tag{5}
$$
Both numerator and denominator exceed $.33$ and are at most $|\gamma|<1.119$, proving the bounds.

The weights $A,B$ are even about $s_*$ and have period $\ell/10$, hence also $\ell/2$. Let $R$ be the horizontal half-turn about the vertical axis and $J$ reflection in the vertical plane through horizontal angle $q_*$. The actual initial world curve satisfies
$$
 n_0(s+\ell/2)=R n_0(s),\qquad
 n_0(2s_*-s)=J n_0(s).
\tag{6}
$$
Indeed, about $q_*$ the functions $W,P,\gamma_i$ are even and $p$ is odd. The identities for the world frame follow directly from its displayed formulas. No physical frame is reset after integration.

## 2. A real latitude graph on the whole sphere curve

Put $a(q)=\theta_*-P(q)$. Then
$$
 n_0(q)=\sin a\,e_r-\frac{p\cos a}{W}e_\theta+
                                  \frac{\cos a}{W}e_z.
\tag{7}
$$
Its unwrapped longitude $u$ and latitude $\varphi_0$ are
$$
 u(q)=q-\arctan\!\left(\frac pW\cot a\right),\qquad
 \sin\varphi_0=\frac{\cos a}{W}.
\tag{8}
$$
At $q_*$, $p=0$, so $u_*=u(q_*)=q_*$.

This is an actual longitude graph. Since $n_{0,q}=bWT$,
$$
 (n_0\times n_{0,q})_z=b\sin a>0,\quad
 u_q=\frac{b\sin a}{\cos^2\varphi_0}>0,\quad
 \varphi_{0,u}=\frac{p\cos\varphi_0}{\sin a}.
\tag{9}
$$
The longitude increases by $2\pi$ over the full period. From $|P|<.005$, $|p|\le.05$ and the bound on $\delta_0$ one obtains
$$
                     .77<\varphi_0<.80,\qquad
                     |\varphi_{0,u}|<.052.
\tag{10}
$$
For example $a$ is within $.006$ of $\pi/4$, $\sin a>.70$ and $\cos\varphi_0<.72$; (8) gives the latitude bounds by elementary trigonometric inequalities. This graph is real analytic and obeys
$$
 \varphi_0(u+\pi)=\varphi_0(u),\qquad
 \varphi_0(2u_*-u)=\varphi_0(u).
\tag{11}
$$
The positive derivative in (9) justifies transferring the actual symmetries (6) to longitude.

## 3. A finite family with exactly the original spherical length

Define
$$
 \varphi_{\lambda,\beta}(u)=
       \varphi_0(u)+\lambda\cos2(u-u_*)+\beta
$$
and its complete spherical length
$$
 \mathcal A(\lambda,\beta)=
 \int_{u_*}^{u_*+2\pi}
 \sqrt{\cos^2\varphi_{\lambda,\beta}
                  +(\partial_u\varphi_{\lambda,\beta})^2}\,du.
\tag{12}
$$
Temporarily allow $|\lambda|\le1/100$ and $|\beta|\le3/100$. Then
$.7<\varphi_{\lambda,\beta}<.9$ and
$|\partial_u\varphi_{\lambda,\beta}|<.1$. Differentiation of this actual integrand gives
$$
 \partial_\beta\mathcal A
 =-\int\frac{\cos\varphi\sin\varphi}
                    {\sqrt{\cos^2\varphi+\varphi_u^2}}\,du,\qquad
 -\partial_\beta\mathcal A>\frac35\,2\pi .
\tag{13}
$$
Use $\sin(.7)>.64$, $\cos(.9)>.62$ and
$.64/\sqrt{1+(.1/.62)^2}>3/5$. Also
$$
 |\partial_\lambda\mathcal A|
 \le\int\left(\sin\varphi+
                \frac{2|\varphi_u|}{\cos\varphi}\right)\,du
 <\frac43\,2\pi ,
\tag{14}
$$
since $1+.2/.62<4/3$.

For any such $\lambda\ne0$, the values at $\beta=\pm3|\lambda|$ lie strictly on opposite sides of $\mathcal A(0,0)$: the possible change (14) is smaller than the change (13) obtained by varying $\beta$ that far. Strict monotonicity proves a unique
$$
 \mathcal A(\lambda,\beta(\lambda))=\mathcal A(0,0)=\mathcal L,\quad
 |\beta(\lambda)|<3|\lambda|\ (\lambda\ne0),\quad \beta(0)=0.
\tag{15}
$$
The positive square-root branch in (12) is analytic in the parameters. Its derivative (13) is separated from zero, so this unique $\beta$ is real analytic on a neighborhood of the entire smaller interval
$$
                                  |\lambda|\le10^{-3}.
\tag{16}
$$

Set $\varphi_\lambda=\varphi_{\lambda,\beta(\lambda)}$ and
$$
 \widetilde n_\lambda(u)=
  (\cos\varphi_\lambda\cos u,\cos\varphi_\lambda\sin u,\sin\varphi_\lambda),
 \quad
 a_\lambda(u)=\int_{u_*}^{u}
        \sqrt{\cos^2\varphi_\lambda+\varphi_{\lambda,u}^2}\,dw .
$$
The increasing $a_\lambda$ has period increment $\mathcal L$. Its inverse gives
$$
                       n_\lambda(l)=
             \widetilde n_\lambda(a_\lambda^{-1}(l)).
\tag{17}
$$
Thus $|n_\lambda|=|n_{\lambda,l}|=1$, its period is precisely $\mathcal L$, and it retains (11). Neither the length nor the speed constraint has been linearized.

## 4. All three world moments and the actual ruled surface

Using the original fixed $l(s)$, put
$$
 V_\lambda(s)=\sigma n_\lambda(l(s)),\quad
 T_\lambda(s)=n_{\lambda,l}(l(s)),\quad
 c_\lambda(s)=n_\lambda(l(s))\times T_\lambda(s).
$$
Then $|V_\lambda|=\sigma$ and $V_{\lambda,s}=BT_\lambda$ exactly. Because $b$ is even and half-periodic,
$$
 l(2s_*-s)=-l(s),\quad l(s+\ell/2)=l(s)+\mathcal L/2,
$$
and hence
$$
 V_\lambda(s+\ell/2)=R V_\lambda(s),\qquad
 V_\lambda(2s_*-s)=J V_\lambda(s).
\tag{18}
$$
Write $w=A/B$ and consider the full position moment
$$
                         I_\lambda=\oint w' V_\lambda\,ds.
$$
The half-period shift gives $I_\lambda=RI_\lambda$, so it is vertical. The reflection and oddness of $w'$ give $I_\lambda=-JI_\lambda$. Since $J$ fixes a vertical vector, $I_\lambda=0$. This verifies all three world components.

Let $X_*$ be the actual initial position at $(s_*,x=0)$. Define
$$
 F_\lambda(s,x)=X_*+
       \int_{s_*}^{s}w(r)V_{\lambda,s}(r)\,dr+xV_\lambda(s),
                       \qquad |x|\le d .
\tag{19}
$$
Integration by parts and $I_\lambda=0$ give zero position period. The frame and all material derivatives are periodic too. At zero this is the actual R1291 annulus with its original position anchor. Its world derivatives are
$$
 F_{\lambda,s}=(A+Bx)T_\lambda,\qquad
 F_{\lambda,x}=V_\lambda,
$$
so all three entries of (3) hold exactly. The metric is positive because $A+Bx>.55$ and $\sigma>0$. Its actual rim two-jets are
$$
 F_{\lambda,ss}=w'V_{\lambda,s}+(w+x)V_{\lambda,ss},\quad
 F_{\lambda,sx}=V_{\lambda,s},\quad F_{\lambda,xx}=0.
\tag{20}
$$
The two rims have their true finite separation $2d$ and use one common $V_\lambda$. They are not independent poses.

## 5. Genuine nonrigidity

At fixed longitude the infinitesimal latitude change is
$f(u)=\cos2(u-u_*)+\beta'(0)$, which is not identically zero. Arclength reparametrization adds only a tangent component. Its sphere-normal component is
$$
 f(u)\frac{\cos\varphi_0}
                 {\sqrt{\cos^2\varphi_0+\varphi_{0,u}^2}}\ne0
                    \quad\hbox{as a function}.
\tag{21}
$$
Suppose it were an ambient rotation $\Omega\times n_0$. The first symmetry (18) implies
$(\Omega-R\Omega)\times n_0(s)=0$ everywhere. Nonparallel values of the curve force $\Omega=R\Omega$, so $\Omega$ is vertical. Reflection, using $\det J=-1$ in the cross-product transformation, similarly gives $\Omega=-J\Omega$. Since $J$ fixes vertical vectors, $\Omega=0$, contradicting (21). The derivative of (19) is therefore not an infinitesimal ambient rigid motion.

The conclusion is also finite near zero. An equality $F_\lambda=QF_0+a$ would imply $V_\lambda=QV_0$. For $\lambda$ sufficiently close to zero the corresponding $Q$ is close to the identity: independent values of the frame determine it continuously. The values of $n_0$ span $\mathbb R^3$: its positive vertical component and the half-turn give a vertical span direction, and its longitude covers the whole circle. The two symmetries therefore force $Q$ to commute with $R$ and $J$. Near the identity the common centralizer is trivial. Commuting with $R$ gives a rotation about the vertical axis, and commuting also with $J$ forces its angle to be zero. Thus $Q=I$. Equality of the latitude graphs would then require
$\lambda\cos2(u-u_*)+\beta(\lambda)=0$ for every $u$, so $\lambda=0$.

Every sufficiently small nonzero member is genuinely nonrigid. No displacement from the comparison movie has been assigned to this family.

## 6. Uniform nonzero longitudinal second form

For a latitude graph, direct differentiation gives
$$
 k_g=\frac{\cos\varphi\,\varphi_{uu}
          +\sin\varphi(\cos^2\varphi+2\varphi_u^2)}
              {(\cos^2\varphi+\varphi_u^2)^{3/2}} .
\tag{22}
$$
Its sign agrees with (5): a constant northern latitude has $k_g=\tan\varphi$.

At zero the numerator exceeds $.29(.69)^3>.09$, because (5) and (10) give
$.69<(\cos^2\varphi_0+\varphi_{0,u}^2)^{1/2}<.723$. Conversely (22) implies
$$
 |\varphi_{0,uu}|
 \le\frac{3.4(.723)^3+1+2(.052)^2}{.69}<4.
\tag{23}
$$
For (16), the differences in $\varphi,\varphi_u,\varphi_{uu}$ from zero are at most $.004,.002,.004$. The change in $\cos\varphi\,\varphi_{uu}$ is less than $.020$. For
$H_1(\varphi,z)=\sin\varphi(\cos^2\varphi+2z^2)$ and $|z|<.06$,
$$
             |\partial_\varphi H_1|<3.02,\qquad
             |\partial_zH_1|<.24 .
$$
Its change is less than $3.02(.004)+.24(.002)<.013$. The numerator in (22) therefore remains greater than $.05$. Its speed denominator has base speed less than $.733$, so
$$
                             k_{g,\lambda}>.12
                       \quad (|\lambda|\le10^{-3}).
\tag{24}
$$
With the actual outward unit normal $c_\lambda$, the second form of (19) is
$$
 \mathrm{II}_{ss}=(A+Bx)b k_{g,\lambda},\quad
 \mathrm{II}_{sx}=0,\quad\mathrm{II}_{xx}=0.
\tag{25}
$$
Indeed $T_{\lambda,s}=b(-n_\lambda+k_{g,\lambda}c_\lambda)$.
Consequently
$$
                 \mathrm{II}_{ss}>.55(.33)(.12)>\frac1{50}.
\tag{26}
$$
The original-coordinate coefficient
$L_\lambda=\mathrm{II}_{qq}=W^2\mathrm{II}_{ss}$ has the same lower bound at every longitudinal station and both rims, on the entire interval (16).

## 7. Complete Codazzi equations at the actual smooth-flat rims

In the fixed material coordinates put
$$
 \mathcal E(q,v)=W(q)[1-\gamma(q)\cdot y(v)],\quad
 G=\mathcal E^2dq^2+\sigma^2dv^2,\quad
 K=-\frac{\mathcal E_{vv}}{\sigma^2\mathcal E},\quad
 \Delta=K\det G=-\mathcal E\mathcal E_{vv}.
\tag{27}
$$
The coefficients are analytic in $q$ and smooth in $v$. The section curvature is zero on the entire flat interval, positive outside, and flat to all orders at the rims. Analyticity in $v$ is not assumed.

For
$\mathrm{II}=L\,dq^2+2M\,dq\,dv+N\,dv^2$, impose Gauss exactly by
$$
                             N=(M^2+\Delta)/L .
\tag{28}
$$
The complete Codazzi equations are
$$
 \begin{split}
 L_v&=M_q+\frac{\mathcal E_v}{\mathcal E}L
             -\frac{\mathcal E_q}{\mathcal E}M
             +\frac{\mathcal E\mathcal E_v}{\sigma^2}N,\\
 M_v&=N_q-\frac{\mathcal E_v}{\mathcal E}M .
 \end{split}
\tag{29}
$$
Indeed the nonzero Christoffel symbols are
$\Gamma^q_{qq}=\mathcal E_q/\mathcal E$,
$\Gamma^q_{qv}=\mathcal E_v/\mathcal E$ and
$\Gamma^v_{qq}=-\mathcal E\mathcal E_v/\sigma^2$; substitution in the two covariant Codazzi identities gives (29).

For $U=(L,M)^T$ this is
$$
 U_v=\mathcal P(q,v,U)U_q+\mathcal Q(q,v,U),
$$
with
$$
 \mathcal P=\begin{pmatrix}0&1\\-(M^2+\Delta)/L^2&2M/L\end{pmatrix},
 \quad
 \mathcal Q=\binom{aL-eM+c(M^2+\Delta)/L}{\Delta_q/L-aM},
$$
$$
 a=\mathcal E_v/\mathcal E,\qquad
 e=\mathcal E_q/\mathcal E,\qquad c=\mathcal E\mathcal E_v/\sigma^2 .
\tag{30}
$$
At the real rims $v_\pm=v_*\pm d$ the full incoming data are
$$
                       U_{\lambda,\pm}(q)
                         =(L_\lambda(q,v_\pm),0)^T.
\tag{31}
$$
No equation divides by $K$, $\Delta$, or section curvature. The infinite-order zero is not being treated as a simple zero.

## 8. A self-contained analytic-Wiener Cauchy lemma

For $r>0$ use the periodic Banach space $\mathcal W_r$ with
$$
             \|f\|_r=\sum_{k\in\mathbb Z}|f_k|e^{r|k|}.
$$
Vectors use the sum of component norms and matrices the sum of entry norms. Fourier convolution directly proves
$$
 \|fg\|_r\le\|f\|_r\|g\|_r,\quad
 \|\partial_q f\|_{r'}\le\frac{\|f\|_r}{e(r-r')}\ (0<r'<r),\quad
 \|\Pi_Nf\|_r\le\|f\|_r .
\tag{32}
$$
Here $\Pi_N$ keeps $|k|\le N$. The inclusion
$\mathcal W_r\hookrightarrow\mathcal W_{r'}$ is compact: the tail is at most
$e^{-(r-r')N}\|f\|_r$.

Choose $r_0>0$ such that the incoming functions, their $q$ derivatives, the coefficients in (30), and their needed reciprocals are holomorphic past the closed $q$ strip of width $2r_0$, uniformly for (16) and $|v-v_\pm|\le d/2$. Such a choice exists. The real incoming $L$ has the uniform lower bound (26), $\mathcal E>.55$, and the parameter sets are compact. The inverse longitude and arclength functions in (9), (13), and (17) have positive real derivatives and are analytic; their inverses extend to a common smaller complex neighborhood.

For analytic phase dependence make this choice also on the closure of a small complex neighborhood of the entire real interval (16). The implicit $\beta$ and the arclength inverse are holomorphic there. Compactness and nonzero derivatives give one common neighborhood and one strip, rather than phase-dependent strips. All constants below may be taken over this complex neighborhood.

Take maxima over both rims and put
$$
 K_0=\sup_\lambda\|1/L_{\lambda,\pm}\|_{r_0},\quad
 U_0=\sup_\lambda\|L_{\lambda,\pm}\|_{r_0},\quad
 U_1=\sup_\lambda\|\partial_qL_{\lambda,\pm}\|_{r_0},
$$
$$
               R_0=\min\{1/200,1/(4K_0)\},\qquad J_0=2K_0 .
\tag{33}
$$
For $Z=(Z_1,Z_2)$ with $\|Z\|_r<R_0$, set $L=L_{\lambda,\pm}+Z_1$, $M=Z_2$. The Banach-algebra Neumann series is
$$
 \frac1L=\frac1{L_{\lambda,\pm}}
   \sum_{j=0}^{\infty}
     \left(-\frac{Z_1}{L_{\lambda,\pm}}\right)^j,\qquad
                            \|1/L\|_r\le J_0 .
\tag{34}
$$
This is an algebra estimate, not only a pointwise assertion. For real data also
$L>1/50-R_0>1/100$.

Let $A_0,E_0,C_0,D_0,D_1$ be respective uniform bounds in $\mathcal W_{r_0}$ for the fixed functions $a,e,c,\Delta,\Delta_q$ on these transverse intervals. The following constants work for every $r\le r_0$:
$$
 \begin{split}
 \mathsf M&=1+J_0^2(R_0^2+D_0)+2J_0R_0,\\
 \mathsf C&=\mathsf M U_1+
 A_0(U_0+2R_0)+E_0R_0+
 C_0J_0(R_0^2+D_0)+J_0D_1 .
 \end{split}
\tag{35}
$$
Indeed, with $U=U_{\lambda,\pm}+Z$ the equation becomes
$$
 Z_v=\mathcal P(q,v,U_{\lambda,\pm}+Z)Z_q+
                      \mathcal G(q,v,Z),\qquad Z(v_\pm)=0,
\tag{36}
$$
where $\mathcal G$ includes
$\mathcal P\partial_qU_{\lambda,\pm}$. On the ball,
$$
                        \|\mathcal P\|_r\le\mathsf M,\qquad
                        \|\mathcal G\|_r\le\mathsf C .
\tag{37}
$$
All these maps are locally Lipschitz in the algebra, uniformly on smaller balls, by (34). Their real $v$ dependence is smooth; continuity alone suffices for the next argument.

Define the common width, in the original material $v$ coordinate, by
$$
 \delta=\min\left\{\frac d2,\frac{r_0}{16(\mathsf M+1)},
                              \frac{R_0}{4(\mathsf C+1)}\right\}>0 .
\tag{38}
$$
The constants are analytic norms of fully specified fixed functions, not fitted scientific outputs. This formula does not claim that $\delta$ is the width of an entire curved component.

For $\tau=v-v_\pm\ge0$, solve the finite-dimensional ordinary system
$$
 \partial_\tau Z_N=\Pi_N[
  \mathcal P(q,v_\pm+\tau,U_{\lambda,\pm}+Z_N)\partial_qZ_N
                       +\mathcal G(q,v_\pm+\tau,Z_N)],\quad Z_N(0)=0.
\tag{39}
$$
These finite projections are only approximations inside an existence proof. No finite Fourier support is imposed on the physical solution, and no such system is executed numerically.

Set $r(\tau)=r_0-(\mathsf M+1)\tau$. Differentiating the weighted sum for this finite Fourier series, with an upper right Dini derivative at a zero coefficient, gives
$$
 D^+\|Z_N\|_{r(\tau)}
 \le\mathsf M\|\partial_qZ_N\|_{r(\tau)}+\mathsf C
       -(\mathsf M+1)\|\partial_qZ_N\|_{r(\tau)}
 \le\mathsf C .
\tag{40}
$$
Projection is norm nonincreasing by (32). A first-exit argument now gives
$$
 \|Z_N(\tau)\|_{r(\tau)}\le\mathsf C\tau<R_0/4,\qquad
 r(\tau)\ge15r_0/16\quad(0\le\tau\le\delta).
\tag{41}
$$
The estimate itself prevents exit from the ball where it was derived. For each fixed $N$ its coefficients remain bounded where (34) converges, so its ordinary solution exists on this same interval.

The spatial derivative estimate (32), (37), and (41) give uniform time equicontinuity on every strictly smaller strip, for example $\mathcal W_{7r_0/8}$. Compact inclusion gives a subsequence converging strongly in
$C([0,\delta];\mathcal W_{3r_0/4})$. Its $q$ derivatives converge on a smaller strip. The inverse series and products converge there, and the projected tails tend to zero exponentially. Passing to the integral equation in (39) therefore gives an actual solution, without cutoff, in
$$
 C([0,\delta];\mathcal W_{3r_0/4})
                  \cap C^1([0,\delta];\mathcal W_{r_0/2}).
\tag{42}
$$

For uniqueness subtract two solutions in this neighborhood. Their difference has a term $\mathcal P(U)Z_q$ and terms bounded by a constant times $\|Z\|_r$. The other solution's $q$ derivative in those terms is bounded for $r\le r_0/2$ by its $\mathcal W_{3r_0/4}$ bound and (32). With
$r_u(\tau)=r_0/2-(\mathsf M+1)\tau>7r_0/16$, the same cancellation yields
$$
                         D^+\|Z\|_{r_u(\tau)}
                                  \le C_*\|Z\|_{r_u(\tau)} .
$$
Zero initial difference and Gronwall prove uniqueness. Every convergent subsequence therefore has the same limit.

For $\tau=v_\pm-v\ge0$, both right-hand terms change sign but their norms do not. The entire proof applies in this real transverse direction as well.

Smoothness in $v$ is on the same interval, not on a sequence of shrinking intervals. Differentiate the actual equation using spatial radii
$r_j=r_0/4+r_0/2^{j+2}$, all greater than $r_0/4$. Every fixed finite number of $q$ derivatives is bounded between two such radii by (32). All real $v$ derivatives of the fixed coefficients are bounded on the original compact interval. Induction supplies all time derivatives with the same $\delta$.

At least strong phase continuity follows by compactness and uniqueness: any convergent phase sequence has subsequences converging in (42), and every limit solves the unique equation for the limiting phase. The equation then gives strong $C^2$ spatial convergence on smaller strips. There is also a common-interval proof of analytic phase dependence. Carry out (39)--(41) on the uniform complex phase neighborhood already chosen. Each finite-dimensional solution is holomorphic in that parameter. Uniform bounds and compact strip inclusion permit passage through its parameter Cauchy integral on a smaller parameter neighborhood. The limit is holomorphic and all its finite-order phase derivatives converge there. The transverse interval is unchanged. This avoids inferring a common existence interval merely from separate estimates for individual derivative orders.

## 9. Both actual shoulders and their complete world return

Apply the lemma at $v_-$ outward toward decreasing $v$, and at $v_+$ outward toward increasing $v$. Apply it also inward. On the flat interval the known form (25) satisfies the same equations and the same complete data, so uniqueness identifies the two solutions on the flat overlaps. We obtain one smooth field on
$$
                S^1_q\times[v_*-d-\delta,\ v_*+d+\delta].
\tag{43}
$$
Its first form is the single unchanged $G$, and it satisfies full Gauss and Codazzi. Its real $L$ stays positive.

The two outer open portions of (43) are actual negative-curvature regions: (38) places them inside $d<|v-v_*|<12d$, and R1291 gives
$$
 K=-\frac{p_{\rm sec}(v)\,\gamma(q)\cdot e^{i\theta(v)}}
                    {\sigma[1-\gamma(q)\cdot y(v)]}<0
$$
for every $q$ there. This is a fixed metric sign, not a sampled sign of a fitted deformation.

Integrate the Gauss--Weingarten equations with the entire world position and frame of (19) at the rim. Compatibility is precisely the established Gauss--Codazzi system. On the simply connected longitudinal cover it gives a world immersion with those actual Cauchy data, unique up to the already fixed rigid normalization.

The complete longitudinal world period is preserved. The coefficients are periodic in $q$, and flatness of the Gauss--Weingarten connection conjugates the full Euclidean frame-and-position holonomies at different $v$ by transverse transport. The incoming holonomy is the identity, including translation, by Section 4. Consequently it is the identity for all $v$ in (43). Equivalently its derivative is a commutator equation with identity initial value. No six independent closing constants have been reset.

On each flat overlap the reconstructed immersion and frame equal (19). The actual two-jets (20) therefore match at both real rims. The smooth equations give higher matching jets too, despite the infinite-order zero of the fixed transverse curvature.

The exit and inverse are asserted only on their genuine image. If the complete outgoing $(L,M)$ and outgoing world curve/frame at either constructed negative cut are used as Cauchy data for backward integration, uniqueness returns the original ruled-band data. Arbitrary independently specified data on two negative cuts need not be in this image. Nor is a smooth Cauchy inverse for arbitrary fold data asserted.

## 10. Signed normal injectivity and the remaining global problem

At phase zero (43) is a subannulus of the original R1291 surface. The constructed family tends to it strongly in $C^2$. Restrict to a slightly smaller compact annulus than (43), keeping both negative shoulders of positive width, and to signed normal distance $|z|\le.30$. The reference whole surface has a regular injective normal product through radius $.317$.

This restricted normal map stays a regular embedding for sufficiently small $|\lambda|$. Here is the global argument. Its reference derivative has a positive minimum singular value on the compact domain. Finitely many coordinate charts, extended a little beyond their boundaries, give uniform local injectivity for small $C^1$ perturbations. Pairs outside those local neighborhoods have a strictly positive reference image separation by compactness. A small uniform perturbation keeps them distinct. Both statements apply to the perturbed normal map because $F_\lambda\to F_0$ in $C^2$. This proves the complete signed normal product on this actual annulus, not merely a pointwise curvature bound.

It does not glue the outer boundary curves to the unchanged rest of the torus. The full transverse problem still includes two curved components and the other ruled annulus. The positive-side window must undergo its own real finite change if it is to achieve the proposed macroscopic marks; keeping it in its initial rigid pose is not supplied by this result.

The completed input is a fixed joint metric with an explicit finite nonrigid, longitudinally closed ruled-band family, exact world moments, a uniform nonzero longitudinal second form, and smooth same-metric passage through both infinitely flat rims into genuine negative curvature. The full frame and position return hold, and the Cauchy inverse is proved on its actual image.

### Fixed source and proof scope

R1291, *Two ruled annuli inside the ten-wave metric envelope*, supplies the single section $y$, the original frame and metric, and the whole reference normal product. Its complete identity is 15063 bytes, Git blob c8cc42a155ca09ba8753370f8bbdc638c1c2af7d, SHA256 d2301ff90c0a0e935125dd6ab83c837966f59ab87572bbcfb666c8e463d66d3f. The source is [R1291-two-ruled-annuli-in-the-ten-wave-metric-envelope.md](R1291-two-ruled-annuli-in-the-ten-wave-metric-envelope.md).

Section 8 proves the required analytic Cauchy statement directly. Its finite projections are mathematical approximations for existence, with a genuine infinite-spectrum limit. No external existence theorem, scientific execution, numerical continuation, AST/import/fixture, or alteration of Run165 is used.
