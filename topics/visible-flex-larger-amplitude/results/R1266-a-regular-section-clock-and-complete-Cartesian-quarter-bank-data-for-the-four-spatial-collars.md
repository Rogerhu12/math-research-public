# R1266. A regular section clock and complete Cartesian quarter-bank data for the four spatial collars

**What is proved here.** The original terminal clock $\eta(t)=\sin t/100$ of [R1261](R1261-a-spatial-closed-section-gives-four-exact-common-metric-bands-and-a-uniform-short-center-reserve.md) creates a specific incompatibility for a jointly analytic, phase-differentiable bank connecting its prescribed adjacent world ports. At the terminal phase, the section has zero body velocity, while the two prescribed world frames have different infinitesimal rotations. Analytic Cauchy uniqueness then gives a contradiction. This is a statement about that clock and that regularity class. It does not exclude a general $C^2$ spatial completion with merely continuous dependence on phase.

For subsequent bank input, replace only the auxiliary section clock by
$$
                     \eta(t)=\frac{t}{50\pi},
                 \qquad 0\le t\le\frac{\pi}{2}.                 \tag{1}
$$
The actual centers, world frames, eight material labels and original common collar metric are unchanged. The four local exact-metric constructions remain valid. Their center-shortening estimate is now
$$
 1-|C_q|^2\ge .15\left(\frac{t}{50\pi}\right)^2
 \ge \frac4{\pi^2}\,1.5\,10^{-5}\sin^2t.                         \tag{2}
$$
The former stronger coefficient $1.5\,10^{-5}\sin^2t$ is not asserted for the new clock.

The article also gives one complete Cartesian quarter-bank input: actual positions, every first and second boundary derivative, a common coordinate change removing the large purely tangential $H_q$ term, the correct transitions between consecutive quarters, an unrestricted Cartesian interior field, and the exact three shared-metric equations. Every trial field has the prescribed world return and $C^2$ seam matching. Interior immersion, a common metric, and a whole closed-surface normal tube still have to be obtained. The positive collar width in R1261 is not converted into a numerical bank width or into an inverse estimate.

## 1. Fixed actual geometry and the new clock

Use the complete real geometry of [R1258](R1258-a-closed-angular-fold-gives-an-exact-saddle-collar-and-a-thick-moving-torus-with-one-metric-row-left.md) and the common Bishop anchor of [R1259](R1259-longitudinal-registration-on-the-thick-moving-torus-preserves-the-eight-witnesses-and-shortens-every-section-center.md):
$$
 B=2^{-128},\qquad a=\sqrt{1-B^2},\qquad e=10^{-4},
 \qquad \rho=\frac{23}{100},\qquad L=\frac{\pi}{2}.
$$
The material angle is determined by
$$
 q=\theta+\frac e4\sin4\theta,\qquad
 \lambda(\theta)=1+e\cos4\theta.
$$
The actual phase-dependent center, unit tangent and Bishop directors are
$$
 \Gamma_t(q),\quad T_t(q),\quad E_{1,t}(q),\quad E_{2,t}(q),
 \qquad E_{1,t}\times E_{2,t}=T_t,
$$
with $\Gamma_t(0)=0$. They retain their original definitions and complete periods. In particular, if $u=\theta(q)-t/2$, their tangent has vertical component
$$
                        (T_t(q))_z=a\cos(2u).                  \tag{3}
$$
Write $\gamma_0(q)$ for the phase-zero Bishop curvature pair and set
$$
 H(q,v)=1-\rho\,\gamma_0(q)\cdot(\cos v,\sin v),\qquad
 g_0=H^2dq^2+\rho^2dv^2.                                        \tag{4}
$$
This is one metric, independent of $t$. The original bounds give
$$
 .539<H<1.461,\qquad
 H(q_j,v)=H_c(v):=1-\rho\kappa_c\cos v>.99586,
 \qquad q_j=jL,\qquad \kappa_c=\frac{k}{1+e}<.018.               \tag{5}
$$

In a right-handed body frame $(X,Y,Z)$, use exactly the spatial section
$$
 r_\eta(v)=\left(
 \rho\cos v,\
 \frac{\rho}{\eta}\sin(\eta\sin v),\
 \frac{\rho}{\eta}[1-\cos(\eta\sin v)]
 \right),                                                       \tag{6}
$$
with its analytic value at $\eta=0$. Let $V=r_{\eta,v}/\rho$, let $Q$ be its oriented binormal, and let $N=Q\times V$. Its complete scalar data are
$$
 p=\sqrt{1+\eta^2\cos^4v},\qquad
 b=\frac{\eta\cos v\sin v\,[3+\eta^2\cos^4v]}
             {1+\eta^2\cos^4v}.                                \tag{7}
$$
Thus
$$
 V_v=pN,\qquad Q_v=bN,\qquad N_v=-bQ-pV.                          \tag{8}
$$
For explicit evaluation, with $\xi=\eta\sin v$,
$$
 \begin{split}
 Y_\xi&=\cos\xi\,Y+\sin\xi\,Z,\\
 Z_\xi&=-\sin\xi\,Y+\cos\xi\,Z,\\
 V&=-\sin v\,X+\cos v\,Y_\xi,\\
 Q&=\frac{Z_\xi+\eta\cos^2v(\cos v\,X+\sin v\,Y_\xi)}{p}.
 \end{split}                                                     \tag{9}
$$
All removable values in (6)--(9) are genuine analytic values.

At cut $q_j$, put the body frame equal to
$$
 R_j(t):=[E_{1,t}(q_j),E_{2,t}(q_j),T_t(q_j)]\in SO(3)
$$
and prescribe the actual world curve
$$
                        C_j(t,v)=\Gamma_t(q_j)+R_j(t)r_{\eta(t)}(v).
                                                                    \tag{10}
$$
The symbols $Q_j,V_j,N_j$ below mean the actual world versions of (9), not separate fitted directors. The four scalar initial values $p,b$ are the same functions (7).

## 2. The quarter relation is a world isometry, including its translation

Let $S$ be the fixed orthogonal transformation that rotates the horizontal plane by $\pi/2$ and reverses the vertical coordinate. Then
$$
                 \det S=-1,\qquad S^4=I,\qquad
                 I+S+S^2+S^3=0.                               \tag{11}
$$
The last equality follows either directly from its horizontal rotation and vertical sign, or from the fact that none of its eigenvalues equals one.

The complete tangent and common-anchor frame satisfy
$$
 \begin{split}
 T_t(q+L)&=S T_t(q),\\
 E_{1,t}(q+L)&=S E_{1,t}(q),\\
 E_{2,t}(q+L)&=-S E_{2,t}(q).
 \end{split}                                                     \tag{12}
$$
Indeed $\theta(q+L)=\theta(q)+L$; in the original formulas the horizontal tangent direction rotates by $\pi/2$, the vertical tangent changes sign, and the Bishop angle changes sign. The period of $\lambda$ is $L$. These are identities for the actual finite $B$, not for a limiting four-arc picture.

Set
$$
 d_t=\Gamma_t(L),\qquad {\cal S}_t(x)=Sx+d_t.
$$
Integration of (12), with the actual anchor $\Gamma_t(0)=0$, gives
$$
                 \Gamma_t(q+L)={\cal S}_t(\Gamma_t(q)).         \tag{13}
$$
Equation (11) pays the translation as well as the rotation:
$$
                         {\cal S}_t^4=\operatorname{id}.       \tag{14}
$$
There is no fourth-step translation to be discarded. Equivalently, $\mathcal S_t$ has the unique fixed point $(I-S)^{-1}d_t$ and is conjugate by that translation to $S$.

Put $J=\operatorname{diag}(1,-1,1)$ in body coordinates. The section satisfies
$$
                     r_\eta(-v)=Jr_\eta(v),\qquad
                     R_{j+1}=S R_j J.
$$
Consequently the actual port curves and frames obey
$$
 \begin{split}
 C_{j+1}(t,v)&={\cal S}_t(C_j(t,-v)),\\
 Q_{j+1}(t,v)&=S Q_j(t,-v),\\
 V_{j+1}(t,v)&=-S V_j(t,-v),\\
 N_{j+1}(t,v)&=S N_j(t,-v).
 \end{split}                                                     \tag{15}
$$
The minus sign in $V$ is the material reversal; the improper determinant of $S$ is essential to the displayed signs of $Q$ and $N$.

Similarly, the common metric coefficient satisfies
$$
                         H(q+L,v)=H(q,-v).                     \tag{16}
$$
For the R1261 scalar Cauchy solution the quarter transformation is
$$
 p(q+L,v,t)=p(q,-v,t),\qquad
 b(q+L,v,t)=-b(q,-v,t),\qquad f(q+L,v,t)=f(q,-v,t),              \tag{17}
$$
where
$$
 f=\frac{Hb^2-H_{vv}}{\rho p}.
$$
To verify this, substitute (16)--(17) into
$$
 p_q=\frac{Hb_v+2H_vb}{\rho},\qquad
 b_q=f_v-\frac{H_vp}{\rho}.                                    \tag{18}
$$
At a cut, $p$ is even in $v$ and $b$ is odd, so the transformed initial data agree. Analytic Cauchy uniqueness and the frame and position equations then establish the corresponding relations for the actual local collars and all their jets.

Thus the four collars are four specified copies of one local input. This reduces the unknown return to a single quarter. It does not solve that return.

## 3. Why the old terminal section clock is incompatible with an analytic bank

The following proposition has explicit regularity assumptions.

**Proposition.** Suppose a connected bank joins the cuts $q_0=0$ and $q_1=L$, has the world positions and first Cauchy derivatives prescribed in R1261, and realizes one phase-independent metric. Suppose its immersion is jointly real analytic in the spatial variables and in a neighborhood of the terminal phase $t_*=\pi/2$. In particular its phase derivative is real analytic in the spatial variables. Then the R1261 choice $\eta(t)=\sin t/100$ cannot give these two endpoint data on that bank.

The same conclusion holds if joint analyticity is replaced by the stated local analytic Cauchy uniqueness and spatial analyticity of the phase derivative on the whole connected bank. No conclusion about a merely continuous family of $C^2$ immersions follows from this proposition.

**Proof.** At $t_*$, the old clock has $\eta'(t_*)=0$. In the first port's body frame, the whole curve (6), its frame (9), and the complete initial Cauchy data therefore have zero phase derivative. All of their world velocity comes from $R_0(t)$, since $\Gamma_t(0)=0$. Define
$$
                  \Omega_0=R_0'(t_*)R_0(t_*)^T.
$$
On the cut, and in the uniquely developed small analytic collar, the actual phase velocity is
$$
                              W(x)=\Omega_0x.                  \tag{19}
$$

Here the local uniqueness is a true Cauchy statement. For (4) it is the solved first-order system (18), followed by its frame and position equations. More generally, for any analytic fixed metric near the cut, write the second form as
$$
                     h=\begin{pmatrix}\ell&m\\m&n\end{pmatrix}
$$
in coordinates $(q,v)$. Since
$$
 n=N\cdot F_{vv}=\rho p>0
$$
at the cut, the Gauss equation solves
$$
                    \ell=\frac{K\det g+m^2}{n}.
$$
The two Codazzi equations solve for $n_q,m_q$ with analytic right sides involving $m_v,n_v$ and the given metric. This is a first-order analytic Cauchy system on $n\ne0$. The entire initial position and conormal determine the initial frame, $n,m$, and the integration constants. Thus a zero body variation of these Cauchy data cannot create an additional analytic velocity in the first collar.

Subtract the fixed Euclidean Killing field (19) from the phase velocity of the proposed bank. This difference vanishes on a nonempty open collar. It is real analytic on the connected bank, so the identity theorem makes it zero throughout the bank.

At the second cut, however, the prescribed frame is
$$
                         R_1(t)=S R_0(t)J.
$$
Its angular velocity is
$$
                  \Omega_1=R_1'(t_*)R_1(t_*)^T
                           =S\Omega_0S^T.                     \tag{20}
$$
The phase velocity on its whole curve is
$$
           \Gamma_t'(L)\big|_{t_*}
             +\Omega_1\,[x-\Gamma_{t_*}(L)],
$$
where the prime on $\Gamma_t(L)$ in this display denotes its phase derivative. If this agreed with (19) on the complete curve, the difference of the two rigid velocity fields would vanish there. A nonzero skew matrix in three dimensions has a one-dimensional kernel. The differences of points on this curve span at least a plane, so equality forces $\Omega_1=\Omega_0$.

The only skew matrices commuting with $S$ generate rotations about the vertical axis. This follows directly from (11), or by writing $\Omega x=\omega\times x$: $S\Omega S^T=\Omega$ is equivalent to $S\omega=-\omega$, whose solution space is the vertical line. Such a rotation gives no vertical component to $\Omega T_0$ when $T_0$ is horizontal.

But (3) at the first cut is
$$
                       (T_t(0))_z=a\cos t.
$$
Therefore $T_{t_*}(0)$ is horizontal and
$$
                       \partial_t(T_t(0))_z\big|_{t_*}=-a\ne0.
$$
Since $R_0'e_3=\Omega_0T_0$, where $e_3=(0,0,1)$ is the third body axis, this contradicts the required commutation. The bank cannot have all the stated properties. $\square$

This proposition identifies a defect of the old auxiliary phase parametrization for this analytic matching class. It is not a general rigidity theorem. For example, the analytic identity theorem used above is not available for an arbitrary $C^2$ spatial field, and the problem only requires continuity in the $C^2$ topology, not a differentiable phase velocity. No such missing hypothesis is silently added to the problem.

## 4. The corrected clock and exactly what carries over

Use (1) from now on. It has
$$
 \eta(0)=0,\qquad \eta(\pi/2)=.01,\qquad
                    \eta'(t)=\frac1{50\pi}>0.                 \tag{21}
$$
Thus the terminal body variation is not forced to vanish. This removes the particular contradiction in Section 3. It is not a sufficiency theorem for a global return.

The R1261 construction and all estimates that use only $0\le\eta\le.01$ apply to this new prescribed family: the exact closed section, all three local Gram identities, its curvature and torsion, full transverse position and frame periods, the initial bound $\|{\cal S}\|<4.35$, a common positive collar width with $\|{\cal S}\|<4.4$, the section normal radius $>.227$, and the joint four-collar signed normal product for $|\sigma|\le.21$. The same proofs allow one common positive width after the new phase has been fixed. No numerical lower bound for that width is obtained.

The actual eight labels are unchanged, since (6) still gives $r_\eta(0)=\rho X$ and $r_\eta(\pi)=-\rho X$. Their paired centers are precisely the original $\Gamma_t(q_j)$ at every phase. In particular their rigid-quotient displacement between the two endpoint phases remains $>.49$.

For the actual section mean, the quantitative argument gives $.15\eta^2$, so the correct estimate is exactly (2). The second inequality there follows from $t\ge\sin t$ on the phase interval. At a cut the stronger estimate remains
$$
                         1-|C_q(q_j,t)|^2>.30\,\eta(t)^2.
$$
The numerical constant multiplying $\sin^2t$ has changed; neither the old stronger coefficient nor a numerical common width is inherited by relabeling the clock.

At phase zero, the actual collars still equal the original $X_0$. The full periodic curve $X_t$ at other phases remains only a comparison surface outside those collars.

## 5. A common quarter coordinate that removes the large tangential second jet

Work first on the original quarter $0\le q\le L$. Define actual common functions
$$
 U(q,v)=\int_0^qH(s,v)\,ds,\qquad
 A(v)=U(L,v),\qquad x=\frac{U(q,v)}{A(v)}.                      \tag{22}
$$
For each $v$, this is a strictly increasing analytic map from $[0,L]$ to $[0,1]$. It is independent of phase. Its inverse is denoted by $q=\chi(x,v)$. From (5) and $|\gamma_0|<2.001$,
$$
 .539L<A(v)<1.461L,\qquad |A_v(v)|<.461L.                       \tag{23}
$$
These estimates involve integrals of the actual bounded curvature, not derivatives of the narrow transition in the original $B$ geometry.

The quantities in (22) can also be recorded by two complete scalar integrals:
$$
 I_i=\int_0^L\gamma_{0,i}(q)\,dq,\qquad
 A(v)=L-\rho(I_1\cos v+I_2\sin v),\qquad
 A_v(v)=\rho(I_1\sin v-I_2\cos v).                              \tag{24}
$$
These are definitions from the full real source; no sampled values are being substituted for them.

Put
$$
                         Z(x,v)=xA_v(v)-U_v(\chi(x,v),v).
$$
Then
$$
 q_x=\frac A H,\qquad q_v=\frac ZH,
$$
and the complete transformed common metric is
$$
             g_0^\#=A(v)^2dx^2+2A(v)Z(x,v)\,dx\,dv
                         +[\rho^2+Z(x,v)^2]dv^2.               \tag{25}
$$
Its determinant is $A^2\rho^2>0$. At both actual cuts, $Z=0$. This common coordinate change does not remove a physical shear by assertion; it displays the actual mixed coefficient.

On any exact R1261 collar written in these coordinates,
$$
                         F_x=AQ,\qquad F_v=\rho V+ZQ.
$$
At either cut the complete first and second jets are therefore
$$
 \begin{split}
 F&=C_j,\\
 F_x&=AQ_j,\qquad F_v=\rho V_j,\\
 F_{xx}&=A^2K_j,\\
 F_{xv}&=A_vQ_j+AbN_j,\\
 F_{vv}&=\rho pN_j,
 \end{split}                                                     \tag{26}
$$
where at that cut
$$
                 K_j=-\frac{H_{c,v}}{\rho H_c}V_j
                               +\frac{f_c}{H_c}N_j,\qquad
                 f_c=\frac{H_cb^2-H_{c,vv}}{\rho p}.            \tag{27}
$$
The factor $A(v)$ in (26) is the normalization of this one quarter, at both its ends.

The cancellation of $H_q$ is exact. Indeed
$$
 q_{xx}=-\frac{A^2H_q}{H^3},
$$
so
$$
 F_{xx}=F_{qq}q_x^2+F_q q_{xx}
       =A^2\left(-\frac{H_v}{\rho H}V+\frac fH N\right).
$$
It uses the complete R1261 formula
$F_{qq}=H_qQ-HH_vV/\rho+HfN$. No term has been discarded and no scientific value has been altered.

At the cuts, $|H_{c,v}|/(\rho H_c)<.018/.99586$ and $|f_c/H_c|<.0191$. Thus the vector $K_j$ and every displayed boundary second derivative in (26) have finite bounds using (7), (23), and these constants, with no $B^{-1}$ factor. The derivatives in phase can still be stiff, and the interior metric and inverse map retain their actual fine structure. This change of coordinates is not a uniform analytic-radius estimate or a proof of solvability of a finite-width bank.

## 6. The quarter charts have a nontrivial transition

It would be incorrect to treat four copies of $x\in[0,1]$ as a single uniform periodic coordinate without their transition factors.

For the $j$th original quarter let
$$
 A_j(v)=\int_{q_j}^{q_{j+1}}H(s,v)\,ds,\qquad
 x_j(q,v)=\frac{\int_{q_j}^qH(s,v)\,ds}{A_j(v)}.
$$
By (16),
$$
                 A_{j+1}(v)=A_j(-v),\qquad
                 A_j(v)=A((-1)^jv).
$$
In a true overlap across their common cut the coordinates obey exactly
$$
                 x_{j+1}=\frac{A_j(v)}{A_{j+1}(v)}(x_j-1).
                                                                    \tag{28}
$$
The material angle is unchanged in this atlas transition. The reversal of angle occurs when a bank is copied by its specified world symmetry, not when the underlying material manifold is crossed.

In particular, for a single bank in its normalized rectangle,
$$
 \begin{split}
 C_1(t,v)&={\cal S}_t(C_0(t,-v)),\\
 D_1(t,v)&=\frac{A(v)}{A(-v)}S D_0(t,-v),\\
 E_1(t,v)&=\frac{A(v)^2}{A(-v)^2}S E_0(t,-v),
 \end{split}                                                     \tag{29}
$$
where $D_j=F_x|_j=AQ_j$ and $E_j=F_{xx}|_j=A^2K_j$. The symbols $E_j$ in (29)--(32) denote second position jets, not Bishop directors. Differentiating the second row of (29) in $v$ also differentiates the ratio $A(v)/A(-v)$. That derivative is part of the mixed second jet. Equations (26) and (28) include it exactly.

Thus the entire world position, first jets and second jets return in the actual material atlas. Equality of scalar curvature data alone would not establish (29).

## 7. A complete Cartesian bank field with these actual endpoint data

The following formulas define a genuine position field, rather than independent first- and second-form variables.

For $0\le x\le1$, define the six quintic Hermite polynomials
$$
 \begin{array}{ll}
 h_{00}=1-10x^3+15x^4-6x^5,&h_{01}=10x^3-15x^4+6x^5,\\
 h_{10}=x-6x^3+8x^4-3x^5,&h_{11}=-4x^3+7x^4-3x^5,\\
 h_{20}=(x^2-3x^3+3x^4-x^5)/2,
   &h_{21}=(x^3-2x^4+x^5)/2 .
 \end{array}                                                     \tag{30}
$$
For $h_{rj}$, the derivative of order $r$ at endpoint $j$ is one; all its other derivatives of orders zero through two at both endpoints are zero. Let
$$
 \begin{split}
 P_t(x,v)={}&h_{00}C_0(t,v)+h_{01}C_1(t,v)\\
            &+h_{10}D_0(t,v)+h_{11}D_1(t,v)\\
            &+h_{20}E_0(t,v)+h_{21}E_1(t,v),\\
 \beta(x)={}&x^3(1-x)^3.
 \end{split}                                                     \tag{31}
$$
All coefficient curves in this formula are the actual explicit data (6)--(10), (22), (26)--(27), with the new clock (1).

A reference preserving version uses the original actual initial tube in the same coordinates,
$$
                         X_0^\#(x,v)=X_0(\chi(x,v),v),
$$
and sets
$$
             F_t^\#(x,v)=X_0^\#(x,v)+P_t(x,v)-P_0(x,v)
                                      +\beta(x)W_t(x,v).        \tag{32}
$$
Here $W_t$ is an unrestricted three-component real Cartesian field, periodic in $v$. It is the genuine unknown interior position correction. There is no planar-section, fixed-profile, central-symmetry, radial-normal-graph, or separate rigid-motion restriction on it. It can be represented by complete trigonometric functions in $v$ and polynomial or other complete smooth functions in $x$ and phase; increasing a numerical representation is a refinement of this single fixed input.

For example a finite representation can use all three world components of
$$
 W_t(x,v)=
 \sum_{r=0}^{n_x}\sum_{m=0}^{n_v}\sum_{h=0}^{n_t}
 x^r\,b_h(2t/\pi)
       [\,c_{rmh}\cos(mv)+d_{rmh}\sin(mv)\,],                   \tag{33}
$$
where $b_h$ is a specified complete polynomial phase basis and the redundant sine coefficient for $m=0$ is omitted. The coefficient vectors belong to $\mathbb R^3$. There is no claim that a particular finite choice of these degrees solves the equations. Formula (32), not separately fitted derivative arrays, defines every derivative used in a solve.

At phase zero the original $X_0^\#$ has precisely the endpoint data $P_0$. Since $\beta$ and its first two derivatives vanish at the ends, (32) has exactly the prescribed complete two-jets (26) for every $W_t$. Its $v$ derivatives are the derivatives of these same entire endpoint curves; mixed derivatives are not independent controls.

For any smooth bank with the same endpoint jets, subtracting (31) and dividing by $\beta$ produces a smooth interior correction extending smoothly to both endpoints. This follows twice from the elementary division lemma for a smooth function with its first three Taylor coefficients zero. Thus (31) with arbitrary smooth $W$ omits no smooth Cartesian bank satisfying these jets. The reference preserving rearrangement (32) has the same property.

Neither the quintic interpolant nor an arbitrary correction is asserted to be an immersion. These are complete nonlinear position inputs for the unsolved bank, not a rank calculation or an approximate claim of isometry.

## 8. Exact full world return for every trial field

Define the position on the original material torus, for $q=jL+s$ with $0\le s\le L$, by
$$
 F_t(q,v)={\cal S}_t^{\,j}
       \left[
          F_t^\#\!\left(
           \frac{U(s,(-1)^jv)}{A((-1)^jv)},\,(-1)^jv
                   \right)
       \right],\qquad j=0,1,2,3.                               \tag{34}
$$
The affine action on the bracket is its actual action on a world point.

At a seam, the value equation in (29) gives equality of the two actual positions. Recovering the derivatives in the original $q$ chart from (26) gives
$$
 F_q=H_cQ_j,\qquad
 F_{qq}=H_q(q_j,v)Q_j
           -\frac{H_cH_{c,v}}{\rho}V_j+H_cf_cN_j.              \tag{35}
$$
Relations (15)--(16) give exactly the same derivatives from the adjacent quarter. Differentiating the entire seam value and first-derivative equations gives equality of $F_v,F_{vv},F_{qv}$. This verifies all second jets. Equivalently, one may use the complete transition (28); simply equating unscaled rectangle derivatives would be wrong.

The last seam returns to the first by (14), and four material reversals return $v$ to itself. The field is periodic in $v$ from the outset. Thus (34) is a real $C^2$ map of the whole material torus, continuous or smooth in phase according to the chosen $W$. It is not merely a locally flat moving frame. Its world translational and rotational periods have both been paid at the level of the actual map.

This assertion does not say that the map is a $C^2$ embedding or that its induced metrics are shared. Those are separate, still outstanding properties.

## 9. One common metric, and the exact equations left to solve

There are two honest choices.

**Keep the original metric.** Impose $W_0=0$ in (32). Then $F_0=X_0$ on the whole torus and its metric is exactly the already specified $g_0$. On the quarter, the equations for every phase are
$$
 \begin{split}
 |F^\#_{t,x}|^2&=A^2,\\
 F^\#_{t,x}\cdot F^\#_{t,v}&=AZ,\\
 |F^\#_{t,v}|^2&=\rho^2+Z^2 .
 \end{split}                                                     \tag{36}
$$
All coefficients on the right are the common functions (22), (25). The boundary jets of (32) satisfy these equations and their first spatial derivatives at the cuts. They are not claimed to satisfy them on an uncomputed interior.

**Design one new common metric in the bank.** Allow $W_0$ to be an unknown during a single design step. Define, once that design has been chosen,
$$
          g^\#=(D F_0^\#)^T D F_0^\#,
$$
and require
$$
                   (D F_t^\#)^T D F_t^\#
                         =(D F_0^\#)^T D F_0^\#                \tag{37}
$$
for every point and every phase. A proposed design must have $F_0^\#$ an immersion, so that this tensor is positive definite. This is still three exact equations for the same genuine Cartesian field. There is one metric, not a metric fitted separately at each phase. A numerical refinement after this design would keep the whole chosen $F_0^\#$ and therefore $g^\#$ fixed. Changing $W_0$ at each refinement would change the geometric problem and is not a convergence argument for a fixed metric.

Because $S$ is orthogonal and its translation is constant in the material variables, (36) or (37) on the full quarter implies the same common-metric identity on all four copies in (34). At the seams the metric and its first derivatives match by the genuine position two-jets. In particular the full cut metric jet is independent of phase:
$$
 \begin{gathered}
 g^\#_{xx}=A^2,\quad g^\#_{xv}=0,\quad g^\#_{vv}=\rho^2,\\
 \partial_xg^\#_{xx}=0,\quad
 \partial_vg^\#_{xx}=2AA_v,\quad
 \partial_xg^\#_{xv}=AA_v-A^2H_{c,v}/H_c,\quad
 \partial_vg^\#_{xv}=0,\quad
 \partial_xg^\#_{vv}=\partial_vg^\#_{vv}=0 .
 \end{gathered}                                                   \tag{38}
$$
These follow directly from (26); they do not depend on unknown normal curvatures.

There is an important scope difference between a cut-jet input and the retention of a complete positive-width collar. Formula (32) prescribes the complete two-jets at the four cuts. With (37), a new common metric may differ from $g_0$ immediately off a cut. Such a solution is a new bank using the explicit port data; it must not be described as retaining an entire old R1261 collar. To retain those full collars, fix the original metric on them and use their actual developed boundary traces in place of (26) at the outer edges. The same coordinate and Cartesian construction applies there, but the actual common width and those actual traces must be supplied. No numerical width is inferred from the qualitative Cauchy theorem.

## 10. Material amplitude and the remaining whole-surface work

Every map (32)--(34), regardless of its interior correction, retains the eight fixed material labels from (10). Their two-point means are exactly $\Gamma_t(q_j)$. Their alternating four-center mean is zero initially and has terminal vertical component of absolute value
$$
                        \frac a2(1-e/3)>.49.
$$
The sum of the absolute coefficients of these eight position values is one, translations cancel, and every orthogonal image of the initial zero vector is zero. Hence any successful embedding from this input has actual material displacement $>.49$ after quotienting by all Euclidean rigid motions. This amplitude is carried by the same prescribed world positions in (34); it is not taken from a different comparison field.

If $W_0=0$, the initial full surface is the original $X_0$ with its stated diameter bound. If $W_0$ is co-designed, its whole initial diameter has to be measured or bounded anew. No bound on the correction in (32) has been imposed here, so no whole diameter or whole normal-tube estimate for an arbitrary trial field follows.

A completion must still solve (36) or (37) on the whole quarter and whole phase interval, establish immersion and full embedding, and establish the signed normal-product or reach bound including pairs on different quarters. The separate collar tube from R1261 cannot substitute for this global check. Positive unmarked image displacement also remains a property of the actual completed images, not a consequence of the eight material labels alone.

The result of this article is therefore a corrected analytic input and a complete actual-world quarter-bank representation with exact seam return. It removes a definite endpoint-clock inconsistency and a large coordinate-only second jet, while keeping the remaining metric and geometry questions explicit.

## Source identities and execution record

The complete R1261 source is 24134 B, Git b58c900173e60d2f55c16bd5142ec74d7ad1abfb, SHA256 756c4d29a11455fefb3c86d107f117f7fa17023979f78343753693c093101891.

The complete R1258 source is 19025 B, Git 1a82381ad3f5209c688e416b9f7334bd2e20f8fe, SHA256 bddcd56570efb6034d948ce12d82525eeb4e7448dc5b86915ba78948122159ec. The complete R1259 source is 10509 B, Git 083ab5ab2472869e4f713aa544a42ee7dfbc47eb, SHA256 403f030ebbe091d3cf9705f076ba614924b9d9eca16bdd136ffd816babdfa0d9.

This is pure proof and a complete mathematical position-input specification. No scientific program, numerical integration, fixture, finite sample, AST check, convergence run or numerical replay was executed. No active source, original parameter, genuine input, prepared packet or repository ref was changed.
