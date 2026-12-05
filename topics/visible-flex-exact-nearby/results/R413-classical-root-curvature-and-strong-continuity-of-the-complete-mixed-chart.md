# R413. Classical root curvature and strong continuity of the complete mixed-boundary chart

**Proved.** On the fixed R395 metric, every actual R399 positive disk with an even, $\pi$-periodic $C^{1,1}$ primitive $Q$ in either of its two boundary boxes has a classical root. Its unique circular trace satisfies
$$
 C[Q]\in C^{2/3}(\mathbb R/\pi\mathbb Z),\qquad
 C[Q]\ge .20/a_* >0.                                      \tag{1}
$$
The normalized material immersion extends in $C^{2,\beta}$ through its entire boundary for every $0<\beta<2/3$. At the root its physical rows are
$$
 B^{\rm out}=-Q'/a_*^2,\qquad
 A=(B^{\rm out})^2/C[Q].                                   \tag{2}
$$
The estimates for the $C^{2/3}$ norm in (1), and the $C^{2,\beta}$ estimates for each fixed $\beta<2/3$, are uniform on either complete R399 box. The constants here are finite qualitative constants; they are not numerical inverse radii.

For two inputs in these boxes, with $\Delta=\operatorname{osc}(Q_1-Q_2)$, there is a common finite constant $C_{\rm box}$ such that
$$
 \|C[Q_1]-C[Q_2]\|_\infty\le C_{\rm box}\Delta^{1/4}.
                                                               \tag{3}
$$
In particular this is strong continuity of the entire returned circular row, including the axes where $B=0$. The theorem applies to the genuine frozen negative primitive of R407. It does not assert that its returned $C$ equals the negative donor's $C_*$.

The proof first obtains a positive lower bound on circular curvature **inside the same limiting cap**. It then derives a boundary Airy relation in a curvature-mass coordinate and proves its regularity across every zero of the mixed row. Neither the interior bound nor the boundary relation is inferred by differentiating an order comparison between Hamilton–Jacobi barriers.

## 1. The actual cap and its nondegenerate circular collar

Write the metric as $dy^2+a(y)^2d\theta^2$, with $y=0$ at the root and $y>0$ toward the pole. Set
$$
 a_*=a(0),\qquad b=a_y/a,\qquad
 K(y)=\kappa y+O(y^2),\qquad \kappa>0 .
$$
In the inward frame use $A,B,C$ for the positive second form; thus $B=-B^{\rm out}$. The actual primitive and Codazzi identities from R399 are
$$
 \begin{split}
 q_y&=aA,&p:=q_\theta&=a^2B,&P:=aC,\\
 P_y&=p_\theta/a^2+bq_y,&
 q_y&=(a^2K+p^2/a^2)/P.                         \tag{4}
 \end{split}
$$
The complete shape bound $H=7.33$ gives a $C^{1,1}$ immersion and Lipschitz frame on the closed material collar. The limiting immersion is smooth on $y>0$. Its boundary primitive is $Q$ up to a constant. R399 supplies a unique weak-* circular trace, and the lower bounds on the *own boundary* of its approaching disks give
$$
                   .20\le a_* C[Q]\le4 \quad\hbox{a.e.}          \tag{5}
$$
(The first box has the stronger lower bound $.215$.) The extension to $C^{1,1}$ inputs is the symmetric-convolution and uniqueness construction in R399. All constants and cut thresholds used here are uniform on these boxes.

We use the following actual-collar consequence of (5):
$$
       0<c\le P(y,\theta)\le C_0
                   \quad (0<y<Y,\ \theta\in\mathbb R/\pi\mathbb Z).
                                                               \tag{6}
$$
Here $Y,c>0$ can be chosen uniformly on the boxes. The full geometric proof is in the [interior tangential-collar lemma](../notes/2026-12-05-a95a6ced-positive-interior-tangential-collar.md). We describe the hypotheses and the uniformity needed in the present application.

Let $T,X,N$ be the root tangent, inward conormal and positive normal. The unit-speed root curve has weak acceleration $k_gX+C[Q]N$, with smooth bounded $k_g$ and the strict positive lower bound (5). At each basepoint choose a tilted graph plane with inward planar direction $\cos\gamma X+\sin\gamma N$, where $0<\gamma<\pi/2$ and
$$
             k_g\cos\gamma+(.20/a_*)\sin\gamma>0.
$$
Its graph direction is $\cos\gamma N-\sin\gamma X$. On a uniform smaller patch this gives a convex planar domain with a $C^{1,1}$ boundary and an interior tangent ball of fixed radius. The graph height $u$ is convex, $C^{1,1}$, and smooth in the interior. After subtracting the tangent plane at any rim basepoint, its boundary height, as a function of tangential planar coordinate, has weak second derivative between two positive uniform constants. The positivity follows from the normal component of the root acceleration; changes of frame and parameter produce uniformly small errors on the chosen patch.

The material defining function $y$ is $C^{1,1}$ in these planar coordinates. If $d$ denotes distance to the rim, its quotient with $d$ is positive Lipschitz. Indeed, writing $x=z+d\nu(z)$ in the tubular neighborhood gives
$$
 \frac{y(x)}d=\int_0^1 Dy(z+td\nu(z))\cdot\nu(z)\,dt.              \tag{7}
$$
The nearest-point map and normal are Lipschitz, as is $Dy$. Thus
$$
 \det D^2u=K(y)(1+|Du|^2)^2=g(x)d,\qquad
                 0<c_g\le g\le C_g,\quad \|g\|_{\rm Lip}\le C_g. \tag{8}
$$
These are the assumptions H1–H4 of Savin's localization theorem, after scaling $g$ at the basepoint and taking a uniformly small patch. The boundary comparison in H3 is the actual uniformly convex $C^{1,1}$ boundary height. No continuity of its second derivative is required at this step.

For clarity, the use of the localization theorem does not presuppose (6). It gives bounded slidings $A_z(\xi,\eta)=(\xi+\tau_z\eta,\eta)$ and
$$
 c(\xi^2+\eta^3)\le u(A_z(\xi,\eta))\le C(\xi^2+\eta^3),          \tag{9}
$$
after subtraction of the tangent plane at $z$. To obtain an interior derivative bound, for an interior point $x$ choose the rim point $z$ minimizing $u-\ell_x$, where $\ell_x$ is its affine tangent plane. In the coordinates at $z$, the derivative condition gives $\nabla u(x)=p\,e_\eta$, with $p>0$. The test point $(0,k\sqrt p)$ in (9), together with its lower inequality, gives
$$
 -\min(u-p\eta)\asymp p^{3/2},\qquad
 \eta(x)\asymp\sqrt p,\qquad |\xi(x)|\le C p^{3/4}.
$$
Set $h=p^{3/2}$ and $U(t,s)=h^{-1}u(A_z(h^{1/2}t,h^{1/3}s))$. A section of $U-s$ containing its minimizer has bounded eccentricity, contains a fixed interior ball and remains a fixed distance above $s=0$. Its determinant is $h^{-1/3}gd$, with positive uniform bounds and a uniform Lipschitz norm. The normalized section has constant boundary data after subtracting its level and $s$. The interior Hessian bound for positive Hölder Monge–Ampère density therefore gives $D^2U\le CI$, and the determinant gives $U_{tt}\ge c$. One precise form of this interior estimate is Cheng–O'Neill, Theorem 1.1, (1.5), or Corollary 1.2, after affine normalization; its constants do not require a separately assigned modulus of convexity. Since $U_{tt}=u_{\xi\xi}$, this is the needed lower bound in the direction tangent to the rim at $z$. The actual circular direction differs by $O(|x-z|)$, and the original unscaled Hessian is bounded. Hence the same lower bound, reduced by a fixed factor, holds in the actual circular direction.

All localization constants are uniform here. In particular the artificial side of each local graph domain has a uniform separation from its base tangent plane. Near the rim this follows from the positive quadratic separation just proved. In the interior it follows from (8) and the existing upper Hessian bound: the smaller eigenvalue is at least a constant times $d$, and integration along an inward segment gives a positive cubic separation. The fixed metric, common shape bound, root trace bounds and fixed patch sizes therefore supply all the parameters in (9) and in the normalized interior estimate. A finite number of patches proves (6).

References used in this step are Ovidiu Savin, *A localization theorem and boundary regularity for a class of degenerate Monge–Ampère equations*, J. Differential Equations **256** (2014), 327–388, Theorem 2.1 and Remark 2.3, [preprint pp. 4–5](https://arxiv.org/pdf/1303.2897); and Bin Cheng and Thomas O'Neill, *Interior Estimates for Monge–Ampère Equation in Terms of Modulus of Continuity* (2020), Theorem 1.1 and Corollary 1.2, [pp. 2–3](https://arxiv.org/pdf/2005.02542). The latter applies to the square root of the positive determinant in dimension two, which has the same uniform Lipschitz bound on these interior sections.

## 2. A fixed-period mass coordinate on this same cap

On the collar (6), put
$$
 \alpha(y,\theta)=\int_0^\theta P(y,t)\,dt,\qquad
 G(y,\theta)=\int_0^\theta q_y(y,t)\,dt.
$$
Use the reflection axis at $\theta=0$, where $p(y,0)=0$. The functions may be viewed on their lifted real variables. From (4),
$$
 \alpha_\theta=P,\qquad \alpha_y=p/a^2+bG.                      \tag{10}
$$
Write $\vartheta(y,\alpha)$ for the inverse angular coordinate, and regard $G$ also as a function of $(y,\alpha)$. With $V=1/P$ and $E=p/P$, one has
$$
 \begin{split}
 \vartheta_y\big|_\alpha&=-E/a^2-bGV,&
 q_y\big|_\alpha&=a^2KV-bGE,\\
 G_\alpha&=a^2KV^2+E^2/a^2.                                  \tag{11}
 \end{split}
$$
The bounds (6), (4) and $II\le H$ make $G_\alpha$ uniformly bounded and nonnegative; $G$ itself is bounded on one angular period. The coordinate maps are uniformly Lipschitz through the root.

Now follow the scalar flow
$$
 \partial_y\alpha(y,\beta)=b(y)G(y,\alpha(y,\beta)),
                  \qquad \alpha(0,\beta)=\beta,
$$
and set $J=\partial_\beta\alpha$. This is a Carathéodory flow with a uniform spatial Lipschitz coefficient. Its derivative exists almost everywhere and obeys
$$
 J_y=bG_\alpha J,\qquad J(0,\beta)=1,\qquad
                   J=1+O(y).                                 \tag{12}
$$
It is bi-Lipschitz for sufficiently small $Y$. Define, in this fixed label,
$$
 v=\frac{J}{P}=\partial_\beta\vartheta,\qquad
 e=\frac{Jp}{P}=\partial_\beta q .
$$
Equations (11) give the exact equations
$$
 \vartheta_y=-\frac{e}{a^2J},\qquad
 q_y\big|_\beta=\frac{a^2K}{J}\,v,\qquad
 v_y=-a^{-2}\partial_\beta(e/J),\qquad
 e_y=a^2K\,\partial_\beta(v/J).                                \tag{13}
$$
These hold classically away from the root wherever the coordinates are differentiable and in distributions on the entire collar. Moreover
$$
       J_y=\frac bJ\left(a^2K v^2+\frac{e^2}{a^2}\right).         \tag{14}
$$
No angular derivative of a root curvature occurs in (12) or (14).

Let $T(y)=\int_0^\pi P(y,\theta)\,d\theta$. The increment of $G$ over a period is $\int_0^\pi q_y\,d\theta$; by (10), $T_y=b\int_0^\pi q_y\,d\theta$. Consequently the flow sends an increment $T(0)$ in $\beta$ to an increment $T(y)$ in $\alpha$. Thus $v,e,J$ are periodic in the **fixed** period $T_*:=T(0)$, and $\vartheta(y,\beta+T_*)=\vartheta(y,\beta)+\pi$. The lower and upper bounds in (5) put $T_*$ in a compact positive interval.

The uniform coordinate convergence and the weak trace in R399 identify
$$
 \begin{split}
 \alpha_0(\theta)&=\int_0^\theta a_* C[Q](t)\,dt,\qquad
 \vartheta_0=\alpha_0^{-1},\\
 v_0&=\vartheta_0'=\frac{1}{a_* C[Q](\vartheta_0)},\\
 e_0&=\partial_\beta Q(\vartheta_0)
            =m(\beta)v_0,\qquad m=Q'(\vartheta_0).              \tag{15}
 \end{split}
$$
Here derivatives and equalities initially mean almost everywhere. Both $\alpha_0$ and $\vartheta_0$ are bi-Lipschitz, $v_0$ is bounded above and below by positive constants, and $m$ is a real Lipschitz periodic function since $Q\in C^{1,1}$. The functions $v(y),e(y)$ converge weak-* to these values: this follows by differentiating the uniformly convergent $\vartheta(y),q(y)$ in distributions and using their bounded derivatives. This identifies the trace without commuting reciprocals with weak limits.

## 3. The genuine Airy boundary relation and its remainder

Let
$$
 A_0=a_*^{-2},\qquad B_0=a_*^2\kappa,\qquad c=\kappa^{1/3}.
$$
The exact system (13) becomes
$$
 v_y=-A_0 e_\beta+\partial_\beta U,\qquad
 e_y=B_0y\,v_\beta+\partial_\beta W,                            \tag{16}
$$
where
$$
 U=(A_0-a^{-2}J^{-1})e,\qquad
 W=(a^2KJ^{-1}-B_0y)v .
$$
Its errors satisfy
$$
                  \|U(y)\|_\infty\le Cy,\qquad
                  \|W(y)\|_\infty\le Cy^2.                    \tag{17}
$$
Indeed (12) gives $J-1=O(y)$, and the fixed metric gives $a=a_*+O(y)$ and $a^2K=B_0y+O(y^2)$. This is an estimate on the actual nonlinear solution on a complete collar.

For a nonzero frequency $\xi=2\pi n/T_*$, let
$$
 h_\xi(y)=\operatorname{Ai}(c|\xi|^{2/3}y),\qquad
 g_\xi(y)=i\,\operatorname{sgn}(\xi)\frac{c}{A_0}
              |\xi|^{-1/3}\operatorname{Ai}'(c|\xi|^{2/3}y).
$$
The Airy function is the positive decaying solution of $h''=x h$, with its customary fixed normalization. Its scale is immaterial below. Direct differentiation gives
$$
 h_\xi'+i\xi A_0g_\xi=0,\qquad
 g_\xi'=i\xi B_0y\,h_\xi.
$$
Consequently the Fourier coefficients of (16) satisfy the exact identity
$$
 \frac d{dy}(h_\xi e_\xi-g_\xi v_\xi)
                 =i\xi(h_\xi W_\xi-g_\xi U_\xi).               \tag{18}
$$
Integrate to a fixed $Y>0$ within the collar and take the weak trace at zero. With
$$
 d_A=-\operatorname{Ai}'(0)/\operatorname{Ai}(0)>0,\qquad
                         c_0=d_A\kappa^{1/3}a_*^2,
$$
this proves on every nonzero mode
$$
 e_0+i\,c_0\operatorname{sgn}(D)|D|^{-1/3}v_0=R.               \tag{19}
$$
The value of $R$ at the zero mode can be fixed to be zero, since $e_0$ has mean zero. The remainder consists exactly of the terminal expression at $Y$ and the integral on the right of (18), divided by $\operatorname{Ai}(0)$ with the corresponding sign.

Here is a whole-function estimate for this remainder. Choose smooth dyadic Fourier projections $\Delta_N$ on $|\xi|\asymp N$. For each fixed number of scale derivatives in $\xi$, the Airy multipliers obey polynomial multiples of $\exp(-c_1N y^{3/2})$. Their periodic convolution kernels therefore have $L^1$ norms bounded by the same multiplier scales. This kernel assertion follows by rescaling $\xi=N\zeta$ on a fixed compact annulus, integrating by parts twice in its inverse Fourier transform, and periodizing. The elementary Airy bounds needed here follow by comparison with $\exp(-c_2x^{3/2})$ for $x\ge1$ and then from $h''=xh$ and $h'(x)=-\int_x^\infty t h(t)\,dt$. Polynomial factors can be absorbed by decreasing the exponential constant. On $0\le x\le1$ all derivatives are bounded by the ordinary differential equation.

Applying these kernels to (17) gives
$$
 \begin{split}
 \|\Delta_N R\|_\infty
 &\le C e^{-c_1NY^{3/2}}(1+N)^C\\
 &\quad+C N\int_0^Y y^2 e^{-c_1Ny^{3/2}}(1+N^{2/3}y)^C\,dy\\
 &\quad+C N^{2/3}\int_0^Y y e^{-c_1Ny^{3/2}}
                                      (1+N^{2/3}y)^C\,dy\\
 &\le C N^{-2/3}.                                             \tag{20}
 \end{split}
$$
The two integral scales are $N^{-1}$ and $N^{-2/3}$. Thus
$$
                              R\in C^{2/3}.                   \tag{21}
$$
This is the noninteger Hölder class, equivalently the dyadic class $B_{\infty,\infty}^{2/3}$. No finite Fourier truncation and no differentiability of the unknown response map has been used.

## 4. Crossing every zero of the mixed row

We prove the one-dimensional estimate needed for (19). Let $T$ be the real skew Fourier multiplier
$$
 \widehat{Tf}(\xi)=-i c_0^{-1}\operatorname{sgn}(\xi)
                        |\xi|^{1/3}\widehat f(\xi)\quad(\xi\ne0),
 \qquad \widehat{Tf}(0)=0.
$$
Suppose $v\in L^\infty$, $m$ is real Lipschitz, and
$$
                           v+T(mv)=f.                         \tag{22}
$$
If $f\in B_{\infty,\infty}^s$ for $0<s\le2/3$, then
$$
 \|\Delta_N v\|_\infty
 \le C N^{-s}\|f\|_{B_{\infty,\infty}^s}
           +C N^{-2/3}\operatorname{Lip}(m)\|v\|_\infty.        \tag{23}
$$
In particular $v\in C^s$ for the noninteger exponents used here.

To prove it, fix the point $x$ where the projected value is evaluated and put $a=m(x)$, a real number. For this one constant $a$, (22) is identically
$$
 (I+aT)v=f-T((m-a)v).
$$
Let $K_N^a=\Delta_N(I+aT)^{-1}$ and $L_N^a=K_N^aT$, regarded as periodic convolution kernels. On the frequency annulus,
$$
 |1+a(-ic_0^{-1}\operatorname{sgn}\xi|\xi|^{1/3})|
             \ge 2^{-1/2}(1+|a|c_0^{-1}|\xi|^{1/3}).
$$
Every fixed scale derivative of the reciprocal multiplier is uniformly bounded for **all real** $a$. The same derivatives of the multiplier defining $L_N^a$ are bounded by $C N^{1/3}$. Rescaling and integrating by parts at least three times gives
$$
 \|K_N^a\|_{L^1}\le C,\qquad
 \int_{\mathbb R/T_*\mathbb Z}
       \operatorname{dist}(z,0)|L_N^a(z)|\,dz\le C N^{-2/3}.
                                                               \tag{24}
$$
One can first prove the weighted bound on the real line; periodization can only reduce the distance weight. Insert a slightly wider annular projection on $f$. At the chosen point, $|(m(x-z)-m(x))v(x-z)|$ is at most $\operatorname{Lip}(m)\operatorname{dist}(z,0)\|v\|_\infty$. Convolution with (24) proves (23). The argument never divides by $m$.

Applying $T$ to (19), and restoring the harmless mean, gives (22) with
$$
                    f=TR+\langle v_0\rangle,\qquad v=v_0,
                    \qquad m=Q'(\vartheta_0).
$$
From (21), $f\in C^{1/3}$. Thus (23) first gives
$$
 v_0\in C^{1/3},\quad \vartheta_0\in C^{1,1/3},
                         \quad C[Q]\in C^{1/3}.               \tag{25}
$$
The inverse coordinate in (15) is $C^{1,1/3}$ because its derivative stays positive. This verifies the assertion on all axes, including any additional zero of $Q'$.

## 5. Classical boundary regularity and a second gain

The limiting angular Darboux equations have their known metric coefficients, the given $B=-B^{\rm out}$ and the just obtained $C[Q]$. They hold distributionally by the weak-trace and frame-convergence argument from R399. With (25) their right sides are $C^{1/3}$, so the root frame is $C^{1,1/3}$ and its spatial curve is $C^{2,1/3}$. The same tilted convex graphs used in Section 1 now have $C^{2,1/3}$ boundary and boundary height. Their quadratic tangential separation remains strict, and the coefficient $g$ in (8) remains positive Lipschitz.

Nam Q. Le and Ovidiu Savin, *Schauder estimates for degenerate Monge–Ampère equations and smoothness of the eigenfunctions* (2015, revised 2016), [Theorem 1.2, p. 2](https://arxiv.org/pdf/1504.00912), applies with degeneracy exponent one and Hölder exponent $1/3$. Its coefficient requirement is $g\in C^{1/2}$, already supplied by (8). Hence the actual graph, and then the actual material immersion, is $C^{2,1/3}$ on a complete collar. For the latter assertion pull the now Hölder second form back by the existing Lipschitz first derivative of the material map and use the distributional Gauss–Weingarten equation
$$
              F_{ij}=\Gamma_{ij}^k F_k+II_{ij}N.
$$
Its right side is Hölder. This also proves that the classical boundary rows equal their previously established weak traces. Gauss, by continuity, gives (2).

This first upgrade supplies a further gain in (20). The interior quantities $A,B,C$ are uniformly $C^{1/3}$ on the closed collar. In the mass variables their compositions have the same angular Hölder bounds, because the coordinate changes are uniformly Lipschitz. The derivative of the flow coefficient in (12) is $bG_\alpha=b\,aA/P$, also uniformly $C^{1/3}$ in its spatial variable. The scalar flow formula, or its difference quotients followed by Gronwall, therefore gives
$$
               \|J(y)-1\|_{C^{1/3}_\beta}\le Cy.                \tag{26}
$$
Using the exact expressions after (16) now yields
$$
       \|U(y)\|_{C^{1/3}_\beta}\le Cy,\qquad
       \|W(y)\|_{C^{1/3}_\beta}\le Cy^2.                        \tag{27}
$$
In (20) insert a wider dyadic projection on these errors. Their Hölder norm contributes an additional $N^{-1/3}$. Consequently
$$
             \|\Delta_N R\|_\infty\le C N^{-1},
 \qquad R\in B_{\infty,\infty}^{1},\qquad
                       TR\in C^{2/3}.                         \tag{28}
$$
The class at the middle of (28) is the Zygmund class; no classical first derivative is inferred at this integer exponent. Apply (23) a second time with $s=2/3$. It gives
$$
                    v_0\in C^{2/3},\qquad C[Q]\in C^{2/3},
$$
which proves (1). In this step $m$ still only needs to be Lipschitz.

The angular frame and root curve now have regularities $C^{1,2/3}$ and $C^{2,2/3}$. For every $\beta<2/3$, the same Le–Savin theorem applies with the smaller exponent $\beta$: the required coefficient exponent is $3\beta/2<1$, again available from the Lipschitz coefficient (8). The actual immersion is therefore $C^{2,\beta}$ up to the root, with its complete second form. We do not use the excluded endpoint $\beta=2/3$ in this theorem.

All constants in these steps depend only on the fixed metric, the common shape and rim bounds, and the uniform Lipschitz bound for $Q'$. The coordinate period $T_*$ remains in a compact positive interval. The geometry, localization, kernel estimates, flow estimates and the first application of the boundary Schauder theorem consequently give a common finite bound
$$
                 \sup_Q\|C[Q]\|_{C^{2/3}}\le M_{\rm box}<\infty.
                                                               \tag{29}
$$

## 6. Strong full-row dependence

The independent [R414 interior energy estimate](R414-interior-energy-transfer-of-the-full-weak-circular-response.md) gives
$$
 |\langle g\rangle|\le328\Delta,\qquad
 \|Jg\|_\infty\le121\Delta,\qquad g=C[Q_1]-C[Q_2].
$$
Here $J=(-\partial_\theta^2)^{-1}$ kills the mean, in the original material angle. Let $\eta_r$ be a fixed smooth periodic approximate identity at scale $r$. Equation (29) gives
$$
 \|g-\eta_r*g\|_\infty\le C M_{\rm box} r^{2/3}.
$$
Since $\eta_r*g=\langle g\rangle-(\eta_r'')*(Jg)$,
$$
 \|g\|_\infty\le328\Delta
                +C M_{\rm box}r^{2/3}+C(121\Delta)r^{-2}.
                                                               \tag{30}
$$
For $0<\Delta\le1$ choose $r=\Delta^{3/8}$, with a fixed truncation at a small admissible scale if necessary. This proves (3); at $\Delta=0$ use R399 uniqueness. The same interpolation gives continuity in every $C^\beta$ with $\beta<2/3$. This estimate concerns the full function, not only a list of observed moments.

The proof also applies uniformly to a compact family of smooth positive radial metrics with regular poles, a uniform simple root, common shape and positive weak-rim bounds, and uniform metric bounds in regular material charts. Whenever the actual disks for such a family are already constructed, weak continuity of all root moments and (29) imply strong continuity of their entire circular responses. This is a regularity and compactness statement; it supplies no missing existence or signed comparison for an unverified metric family.

For the frozen true R407 primitive the positive cap therefore already has a classical complete boundary second form, with exactly its prescribed physical mixed curvature. Equality with the same negative donor's remaining circular row, or an actual sequence forcing that equality, is still required for the closed flexible family. The nonlinear mass-coordinate identity (19) is available on this genuine cap. Differentiating its remainder as a map of inputs, a complete conormal symbol expansion, and a full matching inverse are separate questions.
