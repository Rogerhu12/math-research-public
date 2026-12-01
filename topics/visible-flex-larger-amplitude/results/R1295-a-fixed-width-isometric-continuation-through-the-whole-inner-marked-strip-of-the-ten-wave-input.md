# R1295. A fixed-width isometric continuation through the whole inner marked strip of the ten-wave input

**Result.** For the single metric $G$ fixed in R1291, the actual finite ruled-annulus family of R1292 extends, after reducing its phase interval once, to the fixed material cylinder
$$
                 \mathbb S^1_q\times[-\pi/4,1].                    \tag{1}
$$
The extension has exactly all three entries of $G$, includes both original inner material labels $(0,0)$ and $(\pi,0)$, and has the complete longitudinal position and frame period. The entire signed normal product of this cylinder, with all pairs of material points included, is regular and injective for $|z|\le .30$. The same nonrigid motion of the original ruled annulus occurs in this extension.

This is a fixed-width result: neither endpoint in (1) approaches a flat rim when the phase approaches zero. The allowed phase interval can be much smaller than the interval $|\lambda|\le10^{-3}$ in R1292. No macroscopic displacement bound follows from this proof. The complementary part of the transverse circle, including the positive-curvature shoulder and its final return, is not constructed here.

The proof uses the actual smooth section, including its infinitely flat curvature zeros. First use the proved analytic-in-$q$ continuation of R1292 across these zeros. At two strictly curved banks, switch to a uniformly symmetrized, full-period hyperbolic system. Its finite-time energy estimate gives the entire fixed interval. An artificial hyperbolicity assumption at a zero of the section curvature is not used.

## 1. The actual coefficient bounds on the fixed strip

Use the fixed initial data of R1291:
$$
 \rho=\frac25,\qquad d=\frac1{2048},\qquad v_*=\frac\pi4,\qquad
 C(q)=(\cos q,\sin q,.005\sin10q).
$$
The coordinate $q$ is $2\pi$-periodic. Write
$$
 u=.05\cos10q,\qquad W=\sqrt{1+u^2},\qquad ds=W\,dq.
$$
The actual periodic Bishop frame is $O=(O_1,O_2)$ and
$$
 T_q=W\gamma_iO_i,\qquad O_{i,q}=-W\gamma_iT.
$$
The section $y(v)$, its single scale $\sigma$, and its tangent angle $\theta$ are those already fixed in R1291:
$$
 y'=i\sigma e^{i\theta(v)},\qquad
 y''=-\sigma p(v)e^{i\theta(v)},\qquad
 \theta(v)=v+\psi(v)+\delta_0.                                      \tag{2}
$$
Here $p=1+\psi'$ is smooth, $0\le p\le5/4$, and its only zero intervals are
$$
 [v_*-d,v_*+d]\quad\hbox{and}\quad[v_*+\pi-d,v_*+\pi+d].
$$
The second interval is outside (1). We retain the actual values
$$
 |\delta_0|<6\,10^{-6},\qquad
 .399<\sigma<.401,\qquad
 |\psi|\le2d,\qquad
 \|y-.4e^{iv}\|_\infty<4.59\,10^{-6}.                               \tag{3}
$$
The support of $\psi$ in (1) is inside $|v-v_*|\le12d$.

The physical initial immersion and its fixed metric are
$$
 X_0(q,v)=C(q)+O(q)y(v),\qquad
 h(q,v)=1-\gamma(q)\cdot y(v),\qquad {\cal E}=Wh,
$$
$$
                         G={\cal E}^2dq^2+\sigma^2dv^2.             \tag{4}
$$
The fixed reference curvature vector satisfies
$$
 \gamma_1>.994,\qquad |\gamma_2|<.506,\qquad
 |\gamma|<1.119,\qquad 1\le W^2\le1.0025.                           \tag{5}
$$
These are bounds for this one initial metric and frame. No later comparison movie is substituted into them.

Construct on a slightly larger fixed interval
$$
 I^+=[-\pi/4-\varepsilon_v,\,1+\varepsilon_v],
 \qquad \varepsilon_v=1/200.                                      \tag{6}
$$
On (1), $|v+\psi(v)|\le1$: this is immediate off the support of $\psi$, and on its support
$$
 |v+\psi(v)|\le \pi/4+14d<1.
$$
Consequently (5), $\cos1>.54$, and $\sin1<.842$ give
$$
 \gamma\cdot e^{i\theta}
 \ge .994\cos1-.506\sin1-1.119|\delta_0|>.11.                       \tag{7}
$$
On $I^+$ the same estimate loses at most $1.119\varepsilon_v$, so
$$
                  \gamma\cdot e^{i\theta}>.10\quad\hbox{on }I^+.
                                                                        \tag{8}
$$
Also $h>.55$ and $h<1.45$ there, by (3)--(5).

Take the outward normal $\nu_0=Oe^{i\theta}$. With
$II_{ij}=\langle X_{ij},\nu\rangle$, the complete reference second form is
$$
 L_0=W^2h\,\gamma\cdot e^{i\theta},\qquad
 M_0=0,\qquad N_0=-\sigma p.                                       \tag{9}
$$
In particular
$$
 .06<L_0<2\quad\hbox{on (1)},\qquad
 .055<L_0<2\quad\hbox{on }I^+.                                    \tag{10}
$$
The determinant prescribed by the metric is
$$
 \Delta=K\det G=-{\cal E}{\cal E}_{vv}
        =-W^2\sigma hp\,\gamma\cdot e^{i\theta}
        =L_0N_0.                                                  \tag{11}
$$
Thus $K<0$ at every point of $I^+$ outside the one flat window. Formula (9), not just the sign of $K$, supplies the sign needed for evolution in the actual $v$ coordinate.

## 2. The two real incoming banks

R1292 constructs the actual family $X_\lambda$ on the whole ruled window and both shoulders. Its fixed metric is (4), its phase satisfies $|\lambda|\le10^{-3}$, and its complete $q$ position and frame periods have already been proved. Let $\delta>0$ be the single width specified by its analytic-Wiener lemma. Retain its bound $\delta\le d/2$.

Put
$$
 v_-=v_*-d,\qquad v_+=v_*+d,\qquad
 \eta=\delta/4,\qquad
 b_-=v_--\eta,\qquad b_+=v_++\eta.                                \tag{12}
$$
These are actual strictly curved banks inside the two already constructed shoulders. Their positions, tangent frames, and second forms are supplied by that same immersion. They are not newly selected boundary data.

The two additional slabs are
$$
 J_-=[-\pi/4-\varepsilon_v,b_-],\qquad
 J_+=[b_+,1+\varepsilon_v].                                        \tag{13}
$$
Their lengths are less than $2$, and they overlap the R1292 construction near the incoming banks.

There is a completely specified positive lower bound for section curvature on both slabs. With the fixed cutoff
$$
 S(x)=\frac{e^{-1/x}}{e^{-1/x}+e^{-1/(1-x)}}\quad(0<x<1),
$$
extended by zero and one, it is
$$
                          p_* = S(\eta/d)>0.                      \tag{14}
$$
Indeed, between distances $d$ and $2d$ from the window center the compensating bump in R1291 is zero and $p=S((|v-v_*|-d)/d)$. Farther away $p\ge1$ until it returns to one. No other zero interval meets (13).

In particular the actual number
$$
 \delta_*=\min_{\mathbb S^1\times(J_-\cup J_+)}(-\Delta)
$$
is positive, and the displayed input gives
$$
                             \delta_*>.021p_*.                    \tag{15}
$$
It may be very small. It is not replaced by an order-one number.

Write the incoming second-form data as
$$
 U_\lambda^\pm(q)=(L_\lambda(q,b_\pm),M_\lambda(q,b_\pm)).
$$
They equal $U_0=(L_0,0)$ when $\lambda=0$. The R1292 strip and phase dependence imply that these data depend continuously differentiably on $\lambda$ in each fixed finite Sobolev space. Choose a closed phase interval about zero within the one proved there and define
$$
 K_{\rm in}
 =1+\max_{\pm}\sup_\lambda
              \|\partial_\lambda U_\lambda^\pm\|_{H^{10}(\mathbb S^1)}.
                                                                        \tag{16}
$$
The compact phase interval and uniform analytic strip make this number finite. Therefore
$$
 \|U_\lambda^\pm-U_0(\,\cdot\,,b_\pm)\|_{H^{10}}
                      \le K_{\rm in}|\lambda|.                    \tag{17}
$$
This estimates the actual Cauchy data; it does not replace them by a truncated series.

## 3. The complete nonlinear equations and an explicit symmetrizer

For $L\ne0$, Gauss gives
$$
                              N=\frac{M^2+\Delta}{L}.              \tag{18}
$$
Set
$$
 a={\cal E}_v/{\cal E},\qquad
 e={\cal E}_q/{\cal E},\qquad
 c={\cal E}{\cal E}_v/\sigma^2.
$$
The complete Codazzi equations are
$$
               L_v=M_q+aL-eM+cN,\qquad M_v=N_q-aM.                 \tag{19}
$$
Substitution gives
$$
 U_v={\mathsf A}(q,v,U)U_q+{\mathsf Q}(q,v,U),\qquad U=(L,M),        \tag{20}
$$
where
$$
 {\mathsf A}=
 \begin{pmatrix}
 0&1\\
 -(M^2+\Delta)/L^2&2M/L
 \end{pmatrix},\qquad
 {\mathsf Q}=
 \begin{pmatrix}
 aL-eM+c(M^2+\Delta)/L\\
 \Delta_q/L-aM
 \end{pmatrix}.                                                   \tag{21}
$$
Every coefficient is the actual one of (4).

Let
$$
 r_{\rm pt}=
 \min\left\{\frac1{100},\frac{\sqrt{\delta_*}}4\right\}.
$$
In the pointwise neighborhood
$$
                      |L-L_0|\le r_{\rm pt},\qquad |M|\le r_{\rm pt}
                                                                        \tag{22}
$$
we have $L>.045$, $L<3$, and
$$
 M^2+\Delta\le-\frac{15}{16}\delta_*<0.
$$
Put
$$
 \alpha(q,v,U)=-\frac{M^2+\Delta}{L^2},\qquad
                  {\mathsf S}(q,v,U)=
                     \begin{pmatrix}\alpha&0\\0&1\end{pmatrix}.   \tag{23}
$$
Then $\alpha\ge\delta_*/10>0$ and
$$
              {\mathsf S}{\mathsf A}
               =\begin{pmatrix}0&\alpha\\\alpha&2M/L\end{pmatrix}  \tag{24}
$$
is symmetric. All upper and derivative bounds on this pointwise neighborhood are finite. Choose fixed bounds $0<s_*\le s^*<\infty$ for the eigenvalues of $\mathsf S$ there.

For leftward continuation use the increasing time $\tau=b_--v$; for rightward continuation use $\tau=v-b_+$. The principal matrices are $-\mathsf A$ and $\mathsf A$, respectively. The same positive matrix (23) symmetrizes both actual directions.

## 4. Finite-time energy and existence on the whole circle

We give the required argument to specify the regularity and the phase interval.

On either oriented slab set
$$
 Z(q,\tau)=U(q,v(\tau))-U_0(q,v(\tau)).
$$
Since $U_0$ is the reference solution, its difference equation is
$$
 Z_\tau=\epsilon\,{\mathsf A}(q,v,U_0+Z)Z_q+
                         {\mathsf F}(q,v,Z),\qquad \epsilon=\pm1, \tag{25}
$$
where
$$
 {\mathsf F}=\epsilon
 \left[
 ({\mathsf A}(U_0+Z)-{\mathsf A}(U_0))(U_0)_q+
 {\mathsf Q}(U_0+Z)-{\mathsf Q}(U_0)
 \right].
$$
Thus $\mathsf F(q,v,0)=0$. It is smooth in its indicated finite-dimensional variables while (22) holds.

Use
$$
 \|Z\|_{H^m}^2=\sum_{j=0}^m\int_0^{2\pi}|\partial_q^jZ|^2\,dq,
 \qquad m=10.
$$
Let $C_{\rm emb}\ge1$ satisfy
$\|Z\|_{C^2}\le C_{\rm emb}\|Z\|_{H^{10}}$, and put
$$
                  r_H=\frac{r_{\rm pt}}{4C_{\rm emb}}.            \tag{26}
$$
For $\|Z\|_{H^{10}}\le r_H$ all pointwise coefficients stay strictly inside (22).

Define the variable-coefficient energy
$$
 E_m(Z)=\sum_{j=0}^m\int_0^{2\pi}
       (\partial_q^jZ)^T{\mathsf S}(q,v,U_0+Z)\partial_q^jZ\,dq.   \tag{27}
$$
Then
$$
                 s_*\|Z\|_{H^m}^2\le E_m(Z)
                           \le s^*\|Z\|_{H^m}^2.                 \tag{28}
$$
A finite constant $C_E$, depending only on the two closed slabs, the displayed coefficients through finitely many derivatives, and $r_H$, gives
$$
                              \frac{dE_m}{d\tau}\le C_E E_m       \tag{29}
$$
for every smooth solution in this ball.

Here are the details of the derivative count. The top derivative in (25) contributes
$$
 2\epsilon\int Z_j^T{\mathsf S}{\mathsf A}\partial_q Z_j\,dq
 =-\epsilon\int Z_j^T\partial_q({\mathsf S}{\mathsf A})Z_j\,dq,
$$
because (24) is symmetric and the circle has no boundary. The commutators satisfy
$$
 \|[\partial_q^j,{\mathsf A}]Z_q\|_{L^2}
 \le C_j\big(\|{\mathsf A}_q\|_\infty\|Z\|_{H^j}
                +\|{\mathsf A}\|_{H^j}\|Z_q\|_\infty\big).
$$
Expand by the ordinary product rule, put the highest derivative in $L^2$, and apply the one-dimensional Sobolev embedding to the remaining factors. Composition with the rational functions (21) is bounded on (22). Its nonconstant part is Lipschitz in $H^m$; its reference part is a fixed smooth coefficient. Thus the commutator and the term $\mathsf F$ are bounded by $C\|Z\|_{H^m}$ on (26). The time derivative of $\mathsf S$ is bounded by the equation and the $C^1$ norm of $Z$. This proves (29) without an uncontrolled extra $q$ derivative.

To obtain existence, add $\zeta Z_{qq}$ to (25), with $0<\zeta\le1$, on each strictly curved slab. Extend the coefficients outside (22) by a smooth cutoff for this auxiliary equation only. For fixed $\zeta$, the heat integral formula and
$$
 \|e^{\zeta t\partial_q^2}f\|_{H^{10}}
       \le C(1+(\zeta t)^{-1/2})\|f\|_{H^9}
$$
give a local solution by Picard contraction. The time singularity is integrable, and the nonlinear first-order part is locally Lipschitz from $H^{10}$ to $H^9$. The same contraction argument continues it as long as its $H^{10}$ norm is bounded.

The estimate is uniform in $\zeta$. Integration by parts in the added term gives the nonpositive leading contribution
$$
 -2\zeta\sum_j\int Z_{j,q}^T{\mathsf S}Z_{j,q}.
$$
Terms with $\mathsf S_q$ are absorbed into half of this dissipation plus $CE_m$. The extra $\zeta Z_{qq}$ in $\mathsf S_\tau$ is bounded in $L^\infty$ by the $H^{10}$ ball, uniformly for $\zeta\le1$, and gives at most another $CE_m$. Enlarge $C_E$ once for these terms. This viscosity is only an analytic existence approximation, not part of the claimed second form or a scientific calculation.

Both travel times are less than two. Equations (17), (28), and (29) imply
$$
 \|Z(\tau)\|_{H^{10}}
 \le \sqrt{\frac{s^*}{s_*}}\,e^{C_E}
                        K_{\rm in}|\lambda|,\qquad 0\le\tau\le2. \tag{30}
$$
Choose a positive phase radius within the interval in (16) and satisfying
$$
 0<\lambda_H\le
 \min\left\{10^{-3},
       \frac{r_H}{4K_{\rm in}}
          \sqrt{\frac{s_*}{s^*}}\,e^{-C_E}\right\}.                \tag{31}
$$
For every viscosity and both directions (30) stays strictly inside the bootstrap ball on the whole of (13). A first exit is impossible. The true coefficient formulas, rather than the auxiliary cutoff, therefore apply.

The solutions are uniformly bounded in $L^\infty_\tau H^{10}_q$, with time derivatives uniformly bounded in $H^8$. Compactness of the circle embedding and interpolation give a subsequence converging strongly in $C_\tau H^9_q$. The rational coefficients and products converge with the required one-derivative loss, and $\zeta Z_{qq}\to0$ uniformly in $H^8$. The limit solves exactly (25) with the original full Cauchy data. All angular modes are retained.

The same symmetrized estimate at order eight applied to two solutions gives uniqueness. The difference of principal matrices multiplies the bounded $q$ derivative of one solution and is a lower-order Lipschitz term in this estimate. Gronwall with zero initial difference proves equality. It also gives continuous dependence on the actual incoming data. The equation supplies two continuous derivatives in $v$ in lower Sobolev spaces, leaving more than the regularity needed for continuous second material derivatives.

There is no extra high-order lifespan restriction. Differentiation to any fixed order $m'>10$ gives
$$
 E_{m'}'\le C_{m'}E_{m'}+C_{m'}E_{10},
$$
with constants depending on the already bounded low norms and fixed reference derivatives. The product expansion places a highest solution derivative in one factor, with the other factors controlled at low order. Consequently the high norm does not enter the low-order continuation criterion. Smooth data give smooth spatial solutions on these same closed slabs, not on an intersection of shrinking intervals.

The difference quotient in $\lambda$ satisfies the linearization of (25) with the same symmetrizer. At order eight its remainder tends to zero by the smooth finite-dimensional coefficients and the uniform order-ten bounds. The corresponding linear estimate proves continuous differentiability in $\lambda$ with values in $C^2$ in the material variables. No claim about a highest-order Sobolev diffeomorphism action is required.

## 5. Actual gluing and complete world return

Each new solution agrees with the R1292 solution near its incoming bank. Both solve the same strictly curved system there with the identical $L,M$ data; the difference estimate applies in either orientation.

Together with the middle window and shoulders they give a single smooth second form on $\mathbb S^1\times I^+$ satisfying Gauss and Codazzi for (4). It has the same phase and the same fixed metric. Its ruled portion has not been re-chosen.

Solve the Gauss--Weingarten system with the actual R1292 position and tangent frame at one incoming point. Gauss and Codazzi are the zero-curvature conditions for the Euclidean frame-and-position connection. On a simply connected lifted rectangle they give a unique frame and position. No independent placement of the two shoulders is made.

The entire $q$ period follows as well. The frame and position holonomy at the incoming bank is the identity by R1292. At another $q$ circle it is conjugate to that identity under transverse transport of the flat connection. It is therefore the identity for every $v$ in $I^+$. This statement is in the Euclidean group and includes translation; periodic second forms alone would not have proved it.

All three Gram entries are exactly
$$
                |X_q|^2={\cal E}^2,\qquad
                X_q\cdot X_v=0,\qquad |X_v|^2=\sigma^2.            \tag{32}
$$
The complete second material jets satisfy
$$
 \begin{split}
 X_{qq}&=eX_q-cX_v+L\nu,\\
 X_{qv}&=aX_q+M\nu,\\
 X_{vv}&=N\nu .
 \end{split}                                                       \tag{33}
$$
The normal derivatives are
$$
 \nu_q=-\frac{L}{{\cal E}^2}X_q-\frac{M}{\sigma^2}X_v,\qquad
 \nu_v=-\frac{M}{{\cal E}^2}X_q-\frac{N}{\sigma^2}X_v.              \tag{34}
$$
Thus positions, both first jets, normals, and all second jets match on the two true seams. Equality on an open overlap gives the higher jets too. These equations specify actual complete outgoing banks at $v=-\pi/4$ and $v=1$.

In particular $X_\lambda(0,0)$ and $X_\lambda(\pi,0)$ are actual values of this same immersion with their complete jets. They are not prescribed target positions or values borrowed from the comparison movie. Restriction to the ruled annulus is exactly the R1292 family, so its proved nonrigidity is retained.

## 6. The entire signed normal product

The energy and parameter estimates, followed by the frame equations, give a finite $C_X$ such that
$$
 \|X_\lambda-X_0\|_{C^2(\mathbb S^1\times I^+)}
                 \le C_X|\lambda|,\qquad |\lambda|\le\lambda_H.   \tag{35}
$$
The rigid normalization is the one at the incoming point used in R1292. Indeed (30) and (20) control the second form and its first material derivatives. The frame equations control the change of frame along fixed paths of uniformly bounded length. Integration of the tangents controls position; (33) controls its second derivatives. The incoming positions and frames already differ from their reference values by $O(|\lambda|)$. No separate rigid motion at each transverse station is introduced.

At zero phase the entire surface is the R1291 initial torus, whose signed normal product is regular and injective for $|z|\le.317$. On the compact parameter set
$$
 {\cal D}=\mathbb S^1\times[-\pi/4,1]\times[-.30,.30]
$$
consider
$$
                 \Phi_\lambda(q,v,z)=X_\lambda(q,v)+z\nu_\lambda(q,v).
                                                                        \tag{36}
$$
The radius margin gives a positive minimum singular value of $D\Phi_0$. The buffer (6) supplies ordinary charts through the material boundary, and (35) gives
$\|\Phi_\lambda-\Phi_0\|_{C^1}\le C_\Phi|\lambda|$.

For the global injectivity argument, choose finitely many lifted parameter boxes with slightly larger boxes around them. Uniform continuity of $D\Phi_0$ gives $r_N>0$ such that pairs in a common box at distance less than $r_N$ satisfy a lower Lipschitz bound for $\Phi_0$. Compare derivatives along the joining straight segment with the derivative at its first point and use its minimum singular value. A sufficiently small $C^1$ change preserves half of this bound.

For all other pairs compactness and reference injectivity give
$$
 \mu_N=\min\{|\Phi_0(P)-\Phi_0(Q)|:
            P,Q\in{\cal D},\ {\rm dist}(P,Q)\ge r_N\}>0.
$$
A uniform perturbation less than $\mu_N/3$ prevents their collisions. Choose one $\lambda_*>0$, with $\lambda_*\le\lambda_H$, so that (35) implies both smallness conditions for all $|\lambda|\le\lambda_*$. The derivative bound also preserves regularity. This proves injectivity for all material pairs and all signed normal distances in (36).

For this surface with boundary the conclusion is the complete signed normal product. It is not a claim about the reach of a not-yet-constructed closed surface. Both the local derivative estimate and the far-pair separation have been paid; separately thick pieces were not presumed to glue.

## 7. The outgoing data and the unpaid full return

The result supplies:

- one fixed metric $G$ on the entire interval (1);
- a nonzero common phase interval $[-\lambda_*,\lambda_*]$;
- both full-period outgoing triples $L,M,N$ from the actual solution;
- their actual positions, frames, normals, and all jets (33)--(34);
- both real inner marked values at $v=0$;
- the complete signed normal product on this whole fixed-width piece.

Backward continuation from either outgoing bank recovers the incoming data on the actual image of this continuation map, by uniqueness. It is not surjectivity for arbitrary independently chosen banks.

The geometric width is fixed, but the phase radius can be very small. In particular the small number $p_*$ has not disappeared from (31). No lower bound useful for a macroscopic amplitude is claimed.

The complementary transverse interval from $v=1$ to $v=-\pi/4$ modulo $2\pi$ still contains curvature transitions and the positive window. R1294 has its own actual positive-window contraction for the same initial input. Its outgoing Cauchy data are not asserted to agree with these data. That nonlinear matching problem, with the single fixed $G$ and all world periods, remains to be solved. An independently selected phase or rigid placement does not fill the gap.

### Fixed source identities and proof scope

R1291 is the complete 15063-byte original, Git blob
c8cc42a155ca09ba8753370f8bbdc638c1c2af7d, SHA-256
d2301ff90c0a0e935125dd6ab83c837966f59ab87572bbcfb666c8e463d66d3f.

R1292 is the complete 26752-byte original, Git blob
bce4d9b5ffde16ff1f14280b540f30598e6adf0b, SHA-256
8ac72c0548bc24d0a95af034ccc2f8e99ac31c25e1c29f99033e6dfe0bcb5b99,
actually published at commit 64ff613e63329f27730d321ecc5f5beafdb94ba3.
Its analytic-Wiener construction is used only to cross the two true flat rims and supply the complete incoming banks (12).

The finite-time existence, uniqueness, regularity, complete longitudinal world return, and whole signed normal-product arguments beyond those banks were proved above. No numerical science, finite-mode acceptance test, replay, or sampled-curvature check was performed. Existing scientific runs, budgets, source inputs, and actual parents are unchanged.
