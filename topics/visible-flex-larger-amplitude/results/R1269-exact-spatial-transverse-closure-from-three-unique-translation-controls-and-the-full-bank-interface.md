# R1269. A complete spatial transverse curve with exact length, closure, and fixed witness means from three unique translation controls

**Proved input.** This article replaces the single cylindrical section shape of R1261/R1266 by a full local family of genuine closed space curves. A periodic three-component raw tangent is normalized after subtracting one uniquely determined constant vector. A strictly convex three-variable problem pays the entire position period. The resulting actual curve has transverse speed exactly $\rho$, a complete periodic Frenet frame, and exactly the prescribed mean of its two designated material points.

The construction is nonlinear and exact on an explicit neighborhood. It supplies two full angular shape functions, including nonplanar variations, rather than only a section amplitude. Its true curvature and torsion feed the existing Cauchy and Cartesian bank formulas. It does not solve the common-metric quarter bank, prove a whole closed torus embedding, or transfer the old section's numerical reach and shortening constants to arbitrary new curves.

## 1. Fixed actual base and the three controls

Put
$$
 \rho=\frac{23}{100},\qquad 0\le t\le\frac{\pi}{2},\qquad
                         \eta(t)=\frac{t}{50\pi}.
                                                                    \tag{1}
$$
This is the regular auxiliary clock of [R1266](R1266-a-regular-section-clock-and-complete-Cartesian-quarter-bank-data-for-the-four-spatial-collars.md). In one right-handed body frame, define the actual unit tangent of the cylindrical base section by
$$
 U_\eta(v)=
 \bigl(-\sin v,\ \cos v\cos(\eta\sin v),\
                    \cos v\sin(\eta\sin v)\bigr),\qquad v\in S^1.
                                                                    \tag{2}
$$
It has $|U_\eta|=1$ and
$$
 \int_0^{2\pi}U_\eta(v)\,dv=0.
$$
The last assertion follows either by direct primitives or from the complete actual curve in R1261. It is a position-period identity, not a director-period substitute.

Let $Z(t,v)\in\mathbb R^3$ be an arbitrary periodic raw perturbation and put
$$
                              Y=U_\eta+Z.                      \tag{3}
$$
The three closure controls are precisely the components of one constant vector $a(t)\in\mathbb R^3$. They act on the whole transverse circle:
$$
 U(t,v)=\frac{Y(t,v)-a(t)}{|Y(t,v)-a(t)|},\qquad
                        \langle U(t,\cdot)\rangle=0,            \tag{4}
$$
where $\langle\cdot\rangle$ is normalized integration over the complete $2\pi$ circle. These are not controls supported on three unchecked angular patches. They are not translations of the final curve: they are subtracted before normalizing its raw tangent.

For the explicit existence theorem below, assume
$$
                 \|Z\|_\infty\le\epsilon\le10^{-3}             \tag{5}
$$
uniformly in phase. This is a proved neighborhood of initial inputs. It is not a proposed smallness restriction on every possible globally successful bank.

## 2. A unique actual solution of the three full-circle equations

Define the real convex function
$$
                         E_Y(a)=\langle |Y(v)-a|\rangle.        \tag{6}
$$
On the ball $|a|\le1/100$, its denominators are nonzero, since
$$
                  |Y-a|\ge1-\epsilon-|a|\ge.989>.98.
$$
Its gradient and Hessian are
$$
 \begin{split}
 \nabla E_Y(a)&=-\left\langle\frac{Y-a}{|Y-a|}\right\rangle,\\
 D^2E_Y(a)&=\left\langle
             \frac{I-U_aU_a^T}{|Y-a|}
                          \right\rangle,\qquad
 U_a=\frac{Y-a}{|Y-a|}.
 \end{split}                                                     \tag{7}
$$

The proof of uniform strict convexity is quantitative. At the ordinary circular tangent
$$
                         U_0=(-\sin v,\cos v,0)
$$
the averaged matrix is exactly
$$
                      A_0=\operatorname{diag}(1/2,1/2,1).      \tag{8}
$$
Also
$$
 |U_\eta-U_0|
 \le|\eta\sin v\cos v|\le\frac{\eta}{2}\le\frac1{200}.
$$
Thus for $z=Y-a$ on the indicated ball,
$$
                    |z-U_0|\le\frac1{200}+\frac1{1000}
                                      +\frac1{100}=\frac2{125}=:d.
$$
For any unit vector $u$ and $|z-u|\le d<1$, the normalization map
$N(z)=z/|z|$ satisfies
$$
 |N(z)-u|\le\frac{2d}{1-d},\qquad
 \|DN(z)-DN(u)\|
 \le \frac{4d}{(1-d)^2}+\frac d{1-d}.                            \tag{9}
$$
For the second estimate, write $DN(z)=(I-N(z)N(z)^T)/|z|$,
use $||z|-1|\le d$, and bound the difference of the two rank-one projections by $2|N(z)-u|$.

At $d=2/125$, the right side of (9) is
$$
                           \frac{1246}{15129}<\frac1{10}.
$$
Averaging (9) and using (8) yields the actual uniform matrix bound
$$
                         D^2E_Y(a)>\frac25 I
                     \qquad (|a|\le1/100).                     \tag{10}
$$

At $a=0$, use the exact mean-zero property of $U_\eta$ and (9)'s first inequality, now with perturbation size $\epsilon$ around $U_\eta$:
$$
                   |\nabla E_Y(0)|\le\frac{2\epsilon}{1-\epsilon}.
                                                                    \tag{11}
$$
On $|a|=1/100$, the radial derivative obeys
$$
 \nabla E_Y(a)\cdot a
 \ge\frac25|a|^2-\frac{2\epsilon}{1-\epsilon}|a|>0.              \tag{12}
$$
The final strict inequality follows already at the largest permitted $\epsilon=1/1000$, since $2/999<1/250$.

The minimum of $E_Y$ on the closed ball therefore lies in its interior. Equations (7) and (10) make it the unique critical point in that ball, and it solves exactly the three equations (4). Since (6) is convex on all of $\mathbb R^3$, this critical point is a global minimum. It is the unique global minimum as well: a second minimizer outside the ball would make the segment between them minimizing, contradicting (10) near the interior minimizer.

Strong monotonicity between $a$ and zero gives
$$
             |a|\le\frac{5\epsilon}{1-\epsilon}<6\epsilon.
                                                                    \tag{13}
$$
In particular, for this actual solution,
$$
                              |Y-a|\ge1-7\epsilon\ge.993.      \tag{14}
$$
No zero of the raw normalization is hidden on the circle.

The Jacobian of the full period map in (4) with respect to $a$ is the negative of (7)'s Hessian. Equation (10), together with the existence and uniqueness just proved, gives smooth dependence of this one selected $a$ on smooth input parameters. For analytic periodic data on a common analytic neighborhood, the ordinary finite-dimensional analytic implicit-function theorem gives analytic dependence. There is no independent branch choice at different phases. These are properties of the complete integral equations, not of a finite sample approximation to them.

## 3. One actual closed curve, with its two material-point mean fixed

Define the actual position in the body frame by
$$
 r(t,v)=\rho\int_0^vU(t,w)\,dw
                     -\frac{\rho}{2}\int_0^\pi U(t,w)\,dw.    \tag{15}
$$
Then all of the following are identities for this same curve:
$$
 \begin{split}
 r_v&=\rho U,\qquad |r_v|=\rho,\\
 r(v+2\pi)&=r(v),\\
 r(0)+r(\pi)&=0.
 \end{split}                                                     \tag{16}
$$
The transverse length is exactly $2\pi\rho$, and the whole position period is zero. The last row fixes the center of the two designated material points; it does not assert that the average of the whole section is zero.

At $Z=0$, the unique vector in (4) is $a=0$, and (15) gives precisely
$$
 r_\eta(v)=
 \left(
  \rho\cos v,\ \frac{\rho}{\eta}\sin(\eta\sin v),\
                  \frac{\rho}{\eta}[1-\cos(\eta\sin v)]
 \right).                                                       \tag{17}
$$
Thus the explicit nonplanar base is included without an approximation or a change of its material registration.

This representation covers every nearby closed unit-speed tangent field. Indeed, let $\widetilde U$ be any unit periodic field with zero complete mean and $\|\widetilde U-U_\eta\|_\infty\le\epsilon$. Put $Z=\widetilde U-U_\eta$. Then $a=0$ solves (4), and uniqueness makes it the chosen solution. Formula (15) recovers its actual curve after the unique translation that centers the two marked points. Thus the construction is not restricted to an affine image, a plane, a centrally symmetric loop, or a rigidly swept fixed profile.

## 4. Full-section embeddedness and a nonzero curvature denominator on an explicit neighborhood

The previous identities do not rely on a curvature lower bound. For the Cauchy interface, it is useful to verify such a bound as well.

First, (13) and (14) give
$$
 |U-U_\eta|\le\frac{14\epsilon}{1-7\epsilon}.
$$
Together with the estimate following (8), this implies
$$
                  \|U-U_0\|_\infty
                \le\frac{14}{993}+\frac1{200}<\frac1{50}.       \tag{18}
$$
Let $r_0(v)=\rho(\cos v,\sin v,0)$. Formula (15) and (18) yield
$$
       \|r-r_0\|_\infty<\frac{\pi\rho}{20}<\frac{\rho}{6},
       \qquad \|r_v-r_{0,v}\|_\infty<\frac{\rho}{50}.            \tag{19}
$$
The factor in the first estimate is the complete primitive bound
$\rho(2\pi+\pi/2)/50$.

Write $r^{xy}$ for the projection onto the first two body coordinates. It stays away from the origin by (19). Its oriented polar numerator satisfies
$$
 \det(r^{xy},r^{xy}_v)
 >\rho^2\left(1-\frac16-\frac1{50}-\frac1{300}\right)
                         =\frac{81}{100}\rho^2>0.             \tag{20}
$$
The projection is homotopic to the original circle through curves avoiding the origin, so its winding number is one. Its polar angle is strictly increasing by (20); hence it traverses the angle circle exactly once and is injective modulo $2\pi$. The actual space curve is therefore embedded. This is a full transverse-loop argument, not just local regularity.

Now suppose, in addition to (5), that
$$
                         \|Z_v\|_\infty\le\epsilon.             \tag{21}
$$
The constant $a$ has no $v$ derivative. Apply the second estimate in (9) with $u=U_\eta$ and $d=7\epsilon\le.007$. Its right side is less than $.04$. Also $|(U_\eta)_v|=\sqrt{1+\eta^2\cos^4v}<1.01$ and
$\|DN(Y-a)\|\le1/.993<1.01$. Therefore
$$
 \left|U_v-(U_\eta)_v\right|
 \le .04(1.01)+1.01\epsilon<.05.
$$
Consequently the actual curvature parameter obeys
$$
                          p:=|U_v|>.95.                       \tag{22}
$$
An upper bound $p<1.06$ follows from the same estimates. In particular, the Frenet frame used below is a genuine periodic frame with no vanishing-curvature denominator.

These explicit bounds are a neighborhood theorem for the input. They are not the old R1261 shape-operator or normal-product bounds. Arbitrary new $Z$ changes torsion and the longitudinal second form. A whole surface using it needs its own corresponding curvature and separation estimates.

## 5. Actual curvature, torsion, and complete frame period

For sufficiently smooth $Z$, all of the following are obtained by differentiating the one actual curve (15):
$$
 V=U,\qquad p=|U_v|,\qquad N=\frac{U_v}{p},\qquad Q=U\times N,
 \qquad b=Q_v\cdot N
              =-\frac{\det(U,U_v,U_{vv})}{p^2}.                \tag{23}
$$
The complete curve and frame have period $2\pi$. They satisfy
$$
          V_v=pN,\qquad Q_v=bN,\qquad N_v=-pV-bQ.               \tag{24}
$$
Their actual spatial curvature and torsion are
$$
                             \kappa=\frac p\rho,\qquad
                             \tau=-\frac b\rho.               \tag{25}
$$
For example, (24)'s second equation follows because $Q_v$ is perpendicular to $Q$ and to $V$, while its component along $N$ is exactly the definition of $b$. The determinant formula in (23) follows by differentiating $Q=(U\times U_v)/p$.

Thus a later solver is not free to prescribe $p$ and $b$ independently and ignore their periods. The initial position, its actual tangent, its actual curvature, and its full frame period have all been supplied together. At $Z=0$, (23) reduces to the complete R1261 formulas
$$
 p=\sqrt{1+\eta^2\cos^4v},\qquad
 b=\frac{\eta\cos v\sin v(3+\eta^2\cos^4v)}
                  {1+\eta^2\cos^4v}.
$$

## 6. Four actual world ports and the unchanged witness means

Use either the complete original background of R1258/R1259 or a new complete background whose real world fields and common metric have been fixed beforehand. For the moderate-$B$ background of R1267, its actual curvature and metric constants must be used; the old estimate $k<.018$ is not imported.

Let $S$ be the horizontal quarter-turn combined with vertical reversal and let
$$
 {\cal S}_t(x)=Sx+d_t,\qquad
 d_t=\Gamma_t(\pi/2)-S\Gamma_t(0).
$$
This formula permits either an initial-point anchor or a zero-mean center curve. When $\Gamma_t(0)=0$ it reduces to the former $d_t=\Gamma_t(\pi/2)$. The relevant backgrounds have the actual identities
$$
 \Gamma_t(q+\pi/2)={\cal S}_t(\Gamma_t(q)),\qquad
                         {\cal S}_t^4=\operatorname{id}.
$$
Let $R_0(t)$ be the actual first-port Bishop frame. Define the first world curve and all its copies by
$$
 \begin{split}
 C_0(t,v)&=\Gamma_t(0)+R_0(t)r(t,v),\\
 C_j(t,v)&={\cal S}_t^{\,j}\bigl(C_0(t,(-1)^jv)\bigr),
                         \qquad j=0,1,2,3.
 \end{split}                                                     \tag{26}
$$
The new raw curve need not possess any reflection symmetry. In particular one must not replace the second row by applying the same unsymmetrized body function in all four different Bishop frames.

By (16), the means of the two designated actual points are exactly
$$
                   \frac{C_j(t,0)+C_j(t,\pi)}2
                         =\Gamma_t(q_j).                      \tag{27}
$$
This uses the real affine translation in $\mathcal S_t$, not just its linear part. Hence the original alternating-center witness proof applies to these same eight points. It gives the actual material lower bound $>.49$ for the original background, and its stated stronger bound for a moderate-$B$ background when that background's full estimates are used. No statement about the mean of the entire transverse curve, or about the unmarked whole-image displacement, is substituted for (27).

The actual frame transformations are
$$
 \begin{split}
 Q_j(t,v)&=S^jR_0(t)Q(t,(-1)^jv),\\
 V_j(t,v)&=(-1)^jS^jR_0(t)V(t,(-1)^jv),\\
 N_j(t,v)&=S^jR_0(t)N(t,(-1)^jv),\\
 p_j(t,v)&=p(t,(-1)^jv),\\
 b_j(t,v)&=(-1)^j b(t,(-1)^jv).
 \end{split}                                                     \tag{28}
$$
For arbitrary raw curves, $p$ is not assumed even and $b$ is not assumed odd. Those accidental symmetries of the cylindrical seed cannot be imposed on the free curve.

## 7. The two whole angular shape functions and the six genuine linear periods

The nonlinear construction above already pays the periods. Its linearization explains exactly which local curvature functions it releases, and why one must not create extra independent low-mode variables.

At the circular reference $\eta=0$, write the oriented frame as
$$
 V_0=(-\sin v,\cos v,0),\qquad
 N_0=(-\cos v,-\sin v,0),\qquad Q_0=(0,0,1).
$$
Every first variation of a unit tangent has the form
$$
                            \delta U=A(v)N_0+B(v)Q_0.         \tag{29}
$$
The linearized full position period is exactly
$$
                  \int_0^{2\pi}A(v)\cos v\,dv
                 =\int_0^{2\pi}A(v)\sin v\,dv=0,\qquad
                  \int_0^{2\pi}B(v)\,dv=0.                    \tag{30}
$$
These are the derivative of the three actual equations (4).

Differentiate (23) using (29). Since $(V_0)_v=N_0$ and $(N_0)_v=-V_0$, one obtains
$$
                 \delta p=A_v,\qquad
                 \delta Q=-BV_0-B_vN_0,\qquad
                 \delta b=-(\partial_v^2+1)B.                 \tag{31}
$$
Thus the zero and first Fourier modes of each of $\delta p,\delta b$ vanish. They are six real constraints in total: one mean and two first-harmonic coefficients for each scalar. They are the actual linear position/frame return restrictions at this reference, not removable bookkeeping variables.

Conversely, every smooth pair $\widetilde p,\widetilde b$ with precisely these six coefficients zero is realized by a variation of actual curves. Take the periodic zero-mean primitive $A$ of $\widetilde p$, and solve
$$
                         -(\partial_v^2+1)B=\widetilde b
$$
with zero mean and zero first harmonics. On frequency $m\ge2$, this is simply division by $m^2-1$. Equations (30) hold. Choose the actual raw path
$Y_s=U_0+s(A N_0+B Q_0)$ and apply the nonlinear construction (4)--(15) for sufficiently small $s$. Its closure correction has derivative $a'(0)=0$, because (30) already makes the derivative of its complete mean zero. Hence its actual tangent variation is (29), and its actual curvature variations are the required pair by (31).

The unused constant in $A$ and the two first harmonics of $B$ are the three ambient rotation variations. Translation was already fixed by the two-point centering in (15). Higher-order return conditions are paid by the nonlinear curve construction, not by declaring the six linear conditions sufficient for arbitrary finite $p,b$.

This gives two full angular functions of physically realized local freedom at all frequencies $m\ge2$. It is useful for the bank problem, but is not a surjectivity or inverse theorem for that remaining longitudinal boundary problem.

## 8. Exact local metric development and the Cartesian bank interface

Suppose the raw inputs are analytic in $v$ and the chosen phase parameters, satisfy the proved neighborhood assumptions, and use one complete common analytic coefficient
$$
                  H(q,v)=1-\rho\,\gamma_0(q)\cdot(\cos v,\sin v)>0.
$$
At cut $q_j$, take the actual position and frame (26)--(28), with the actual scalar $p_j,b_j$. Solve
$$
 f=\frac{Hb^2-H_{vv}}{\rho p},\qquad
 p_q=\frac{Hb_v+2H_vb}{\rho},\qquad
 b_q=f_v-\frac{H_vp}{\rho}.                                    \tag{32}
$$
Because (22) leaves a positive denominator and this is a solved first-order analytic system, the same Cauchy construction as R1261 supplies a genuine positive-width collar. The closed initial curve and frame, not just the scalar initial values, are used in the frame equations and the position integral. As there,
$$
                         F_q=HQ,\qquad F_v=\rho V,
$$
and all three entries of $H^2dq^2+\rho^2dv^2$ are exact. Compact parameter ranges give a common positive width. No numerical lower width, large analytic radius, or tame inverse for a whole quarter follows from this local theorem.

For the normalized reference quarter coordinate of R1266, put
$$
 U_H(q,v)=\int_0^qH(s,v)\,ds,\qquad
 A_H(v)=U_H(\pi/2,v),\qquad x=U_H/A_H.
$$
The complete real endpoint jets are
$$
 \begin{split}
 F&=C_j,\qquad F_x=A_HQ_j,\qquad F_v=\rho V_j,\\
 F_{xx}&=A_H^2
       \left[-\frac{H_v}{\rho H}V_j+\frac fH N_j\right],\\
 F_{xv}&=(A_H)_vQ_j+A_Hb_jN_j,\qquad
 F_{vv}=\rho p_jN_j.
 \end{split}                                                     \tag{33}
$$
Here $H$ and its angular derivatives are evaluated at the actual cut, and $f$ uses the actual $p_j,b_j$. The right-end quantities use (28), not a false even/odd assumption on the free raw field.

These jets enter the full quintic Cartesian boundary interpolant and the unrestricted interior correction $x^3(1-x)^3W_t$ of R1266. The quarter chart ratio remains
$$
             x_{j+1}=\frac{A_j(v)}{A_{j+1}(v)}(x_j-1).
$$
All position, director and translation periods are therefore retained in the same actual-world representation. Its three Gram equations, and its full embedding and normal-product conditions, remain to be solved.

For a once-designed metric, one can choose the entire $F_0$ jointly with the other phases and then freeze its complete induced metric before refinement. A different metric for every phase is not an isometric bank. Nor does prescribing only (33) retain a complete previously developed positive-width collar when the new metric is changed immediately beyond the cut.

## 9. What does and does not transfer to a new free section

The curve equations (4), (15), the whole periods, the two-point means (27), and the actual identities (23)--(25) transfer exactly to every input in the proved neighborhood. For analytic data, the local Cauchy construction in Section 8 does as well.

The previous numerical bounds for a cylindrical seed do not automatically transfer to arbitrary $Z$. The actual shape operator at a geodesic cut is
$$
 \begin{pmatrix}
      f/H&b/\rho\\ b/\rho&p/\rho
 \end{pmatrix},
$$
so its entries must use the newly generated $p,b$ and the actual background $H$. The mean-section identity is still
$$
 1-|C_q|^2=\frac12
   \left\langle H(v)H(w)|Q(v)-Q(w)|^2\right\rangle_{v,w}
$$
when $\langle H\rangle=1$. It is strictly positive for a genuinely nonplanar regular section, because a constant binormal would put the whole curve in one plane. But no uniform $.15\eta^2$ lower bound is claimed for arbitrary free $Z$: the perturbation could cancel the seeded nonplanarity.

Likewise, the transverse embeddedness proved in Section 4 is not a whole-surface reach bound. Different longitudinal quarters and different phases require the complete actual geometry checks or proofs. The explicit small neighborhood here provides an exact, regular starting family; it is not evidence that the remaining large bank return has been solved.

## Source identities and execution status

The complete source R1261 is 24134 B, Git b58c900173e60d2f55c16bd5142ec74d7ad1abfb, SHA256 756c4d29a11455fefb3c86d107f117f7fa17023979f78343753693c093101891. The complete source R1266 is 29474 B, Git f87435770f92e3808d9137d2295d46f2fd79f577, SHA256 5dad639edfeb64c3c70e9fd5b97534b1f2784cadf7bd81f9efa0a54731065a7a.

The world-background identities used in (26)--(28) are those proved from the complete R1258 source, 19025 B, Git 1a82381ad3f5209c688e416b9f7334bd2e20f8fe, SHA256 bddcd56570efb6034d948ce12d82525eeb4e7448dc5b86915ba78948122159ec, and the complete R1259 source, 10509 B, Git 083ab5ab2472869e4f713aa544a42ee7dfbc47eb, SHA256 403f030ebbe091d3cf9705f076ba614924b9d9eca16bdd136ffd816babdfa0d9. A moderate-$B$ input is a separate complete parameter choice and must retain its own verified constants.

This is a pure proof and an exact mathematical curve-input construction. No scientific calculation, numerical quadrature, fixture, AST check, replay, solver or convergence test was executed. No active scientific source, original input, parameter packet, recovery parent, publication ref or working tree was changed.
