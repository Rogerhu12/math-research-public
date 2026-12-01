# R1261. A genuinely spatial closed section gives four exact common-metric bands, with a uniform short-center reserve and a joint signed normal tube

**Proved.** Starting from the actual four material stations of R1258, this article gives four genuine embedded annular bands for every phase $0\le t\le\pi/2$. Each band has a full closed transverse circle. All three coefficients of the same original metric are solved exactly on a common positive longitudinal width. The actual eight material witnesses retain their lower bound $>.49$. The mean of each actual section has speed strictly below one throughout the bands at every positive phase, with the explicit reserve
$$
1-|C_q|^2\ge 1.5\,10^{-5}\sin^2t.
$$
This reserve does not contain the extremely small factor $B^2$ in R1259. The four bands together have a regular injective signed normal product for $|\sigma|\le.21$, uniformly in phase. The width is only asserted to be positive; it can be very small for the fixed $B=2^{-128}$.

**The missing longitudinal return remains a real problem.** These are four disjoint annular pieces, not a closed torus. No assertion of a $2\pi$ longitudinal return, a full closed-surface reach bound, or positive unmarked whole-image quotient displacement is made. A completion must physically match the actual positions and all second jets of the bands. It cannot inherit those conclusions merely from the former circular tube.

## 1. Fixed complete data and the intended scope

Use the exact constants and real functions of [R1258](R1258-a-closed-angular-fold-gives-an-exact-saddle-collar-and-a-thick-moving-torus-with-one-metric-row-left.md):
$$
 B=2^{-128},\qquad a=\sqrt{1-B^2},\qquad e=10^{-4},\qquad
 \rho=\frac{23}{100},\qquad q=\theta+\frac e4\sin4\theta.
$$
Use the common $u=0$ Bishop anchor of [R1259](R1259-longitudinal-registration-on-the-thick-moving-torus-preserves-the-eight-witnesses-and-shortens-every-section-center.md). The actual world curve and its directors are denoted by
$$
 \Gamma_t(q),\quad T_t(q),\quad E_{1,t}(q),\quad E_{2,t}(q),
 \qquad E_{1,t}\times E_{2,t}=T_t .
$$
They are the complete periodic objects already defined there, not a new numerical approximation. Let $\gamma_0(q)$ be the two Bishop curvature coefficients at phase zero and put
$$
 H(q,v)=1-\rho\,\gamma_0(q)\cdot(\cos v,\sin v),\qquad
 g_0=H(q,v)^2dq^2+\rho^2dv^2.                                    \tag{1}
$$
In particular $H>.539$ and $\langle H(q,\cdot)\rangle=1$, where angle brackets mean the normalized average over $v\in\mathbb R/(2\pi\mathbb Z)$.

Take the four actual stations
$$
 q_j=j\pi/2,\qquad j=0,1,2,3,
$$
and the single prescribed section-bending amplitude
$$
 \eta(t)=\frac{\sin t}{100}.                                     \tag{2}
$$
There is no adjustable layer count, limiting frequency, finite sampling substitute, or phase-dependent choice of the metric in (1).

At every station the common initial Bishop anchor gives
$$
 \gamma_0(q_j)=(\kappa_c,0),\qquad
 \kappa_c=\frac{k}{1+e}<.018.
$$
Indeed the second component of $T_u$ vanishes at $u=j\pi/2$, the first is $k$, the anchor rotation is zero there, and $\lambda=1+e$. Consequently
$$
 H(q_j,v)=1-\rho\kappa_c\cos v>h_c:=.99586,\qquad
 H_{vv}(q_j,v)=\rho\kappa_c\cos v.                               \tag{3}
$$

The following construction is performed at each $q_j$. A common width will be chosen only after proving existence, periodicity, curvature control and the full normal-product assertion for all four pieces and all phases.

## 2. An explicit spatial closed section with the original transverse length

In an oriented orthonormal coordinate frame $(X,Y,Z)$ define
$$
 r_\eta(v)=
 \left(
   \rho\cos v,\
   \frac{\rho}{\eta}\sin(\eta\sin v),\
   \frac{\rho}{\eta}[1-\cos(\eta\sin v)]
 \right),                                                       \tag{4}
$$
with its analytic value
$$
 r_0(v)=(\rho\cos v,\rho\sin v,0)
$$
at $\eta=0$. The apparent denominators are removable, including every derivative in $\eta$.

This is the actual circular isometric bending of the plane in its $Y$ coordinate, restricted to the circle $x^2+y^2=\rho^2$. It is not a folded polygon or a change of material speed. Set
$$
 \xi=\eta\sin v,\quad
 Y_\xi=\cos\xi\,Y+\sin\xi\,Z,\quad
 Z_\xi=-\sin\xi\,Y+\cos\xi\,Z.
$$
Direct differentiation of the one world position (4) gives
$$
 \begin{split}
 r_{\eta,v}/\rho&=-\sin v\,X+\cos v\,Y_\xi=:V,\\
 r_{\eta,vv}/\rho&=-\cos v\,X-\sin v\,Y_\xi
                         +\eta\cos^2v\,Z_\xi.
 \end{split}                                                     \tag{5}
$$
Therefore
$$
 |r_{\eta,v}|=\rho,\qquad
 p:=|V_v|=\sqrt{1+\eta^2\cos^4v}\ge1.                             \tag{6}
$$
The section is closed and regular for every indicated phase. It has exactly the original length $2\pi\rho$.

For $\eta>0$, the four points at $v=0,\pi,\pi/2,3\pi/2$ are
$$
 (\rho,0,0),\quad(-\rho,0,0),\quad(0,y,z),\quad(0,-y,z),
$$
where $y=\rho\sin\eta/\eta>0$ and $z=\rho(1-\cos\eta)/\eta>0$. Their affine volume is nonzero. Thus the section is genuinely nonplanar. It is embedded: the cylindrical map of the $Y$ interval $[-\rho,\rho]$ is injective for $|\eta|<\pi/2$, and its restriction to the original circle is injective.

Also
$$
 |r_\eta(v)|^2
 =\rho^2\cos^2v+\frac{4\rho^2}{\eta^2}
                      \sin^2\!\left(\frac{\eta\sin v}{2}\right)
 \le \rho^2.                                                    \tag{7}
$$
In particular the two designated antipodal material labels remain exactly
$$
 r_\eta(0)=\rho X,\qquad r_\eta(\pi)=-\rho X,                      \tag{8}
$$
even though the full curve is no longer centrally symmetric.

Let $Q$ be its oriented Frenet binormal and $N=Q\times V$ its principal normal. A complete formula is
$$
 Q=\frac{Z_\xi+\eta\cos^2v(\cos v\,X+\sin v\,Y_\xi)}
              {\sqrt{1+\eta^2\cos^4v}}.                          \tag{9}
$$
With
$$
 b=\frac{\eta\cos v\sin v\,[3+\eta^2\cos^4v]}
                    {1+\eta^2\cos^4v},                         \tag{10}
$$
the actual closed frame satisfies
$$
 V_v=pN,\qquad Q_v=bN,\qquad N_v=-bQ-pV.                          \tag{11}
$$
For completeness, the spatial curvature and torsion of (4) are
$$
 \kappa=\frac{\sqrt{1+\eta^2\cos^4v}}{\rho},\qquad
 \tau=-\frac{\eta\cos v\sin v\,[3+\eta^2\cos^4v]}
                 {\rho[1+\eta^2\cos^4v]}.
$$
Thus (10) is $-\rho\tau$, with the signs in (11). These formulas follow by differentiating (5); in particular the scalar triple product of the first three position derivatives is
$-\rho^3\eta\cos v\sin v(3+\eta^2\cos^4v)$.

## 3. Why the correct longitudinal evolution is binormal

For any immersion with the entire metric (1), write
$$
 F_q=HQ,\qquad F_v=\rho V,\qquad |Q|=|V|=1,\quad Q\cdot V=0.
$$
Because $|F_v|=\rho$ is constant and $F_q\cdot F_v=0$,
$$
 F_q\cdot F_{vv}
 =\partial_v(F_q\cdot F_v)-F_{qv}\cdot F_v=0.
$$
If $F_{vv}\ne0$, the longitudinal direction is therefore the binormal of the actual closed section, with the selected orientation. This is a geometric restriction on the real position field, not a formal rank count.

Conversely, the condition $F_q=HQ$ along with an initially arc-length-parametrized section suggests a binormal evolution. Writing it naively only as a second-derivative curve equation would obscure its analytic Cauchy structure. The following first-order Gauss--Codazzi system is the precise construction.

## 4. A solved analytic system for all three Gram coefficients

Seek analytic periodic functions $p(q,v,t)>0$ and $b(q,v,t)$. Define
$$
 f=\frac{H b^2-H_{vv}}{\rho p},                                  \tag{12}
$$
and solve
$$
 \boxed{\quad
 p_q=\frac{H b_v+2H_v b}{\rho},\qquad
 b_q=f_v-\frac{H_vp}{\rho}.
 \quad}                                                         \tag{13}
$$
The initial values at $q=q_j$ are exactly (6) and (10), with $\eta=\eta(t)$. Once $f_v$ is expanded, the right sides of (13) are analytic functions of
$$
 q,v,t,p,b,p_v,b_v
$$
on $p>0$. The first-order system is solved for both $q$ derivatives. The ordinary analytic Cauchy--Kowalevski theorem therefore applies directly; no unsupported use of that theorem for a first-time/second-space equation is needed.

The parameter interval $[0,\pi/2]$, the $v$ circle and the four stations are compact. The initial data, the coefficient $H$, and their analytic continuations have a common positive local neighborhood after taking finitely many charts. Initial $p\ge1$ leaves an open denominator margin. Parameter-dependent analytic existence and uniqueness give one positive width for all four stations and all phases. The local solutions in overlapping angular charts agree by uniqueness; the same argument at the angular deck gives full $2\pi$ periodicity in $v$. Shrink the common width once so $p>1/2$.

Now solve the linear frame equations in $q$:
$$
 \begin{split}
 Q_q&=-\frac{H_v}{\rho}V+fN,\\
 V_q&=\frac{H_v}{\rho}Q+\frac{Hb}{\rho}N,\\
 N_q&=-fQ-\frac{Hb}{\rho}V.
 \end{split}                                                     \tag{14}
$$
At the cut, use the actual closed frame (9)--(11), in the world orientation specified in the next section. The coefficient matrix is skew, so the frame remains oriented and orthonormal. Equations (12)--(13) are exactly the compatibility conditions between (14) and
$$
 Q_v=bN,\qquad V_v=pN,\qquad N_v=-bQ-pV.                           \tag{15}
$$
For example comparing $V_{qv}$ and $V_{vq}$ gives
$$
 \rho pf=Hb^2-H_{vv},\qquad \rho p_q=Hb_v+2H_vb,
$$
and comparing the normal components of $Q_{qv}$ and $Q_{vq}$ gives the second equation in (13). Thus (15) is preserved, not independently postulated.

The frame is periodic in $v$: its $q$ equations have periodic coefficients and its entire initial frame is periodic. Its vector and position periods cannot be discarded as mere local flatness conditions.

## 5. Actual world positions, both closed transverse periods, and all second jets

At the $j$th cut, put the coordinates $(X,Y,Z)$ of (4) equal to the actual world directors
$$
 (E_{1,t}(q_j),E_{2,t}(q_j),T_t(q_j)).
$$
Prescribe the complete initial position
$$
 F^j_t(q_j,v)=\Gamma_t(q_j)+r_{\eta(t)}(v)                         \tag{16}
$$
in that frame. Its initial frame for (14) is exactly the Frenet frame already computed from (16).

Define the actual position throughout the band by
$$
 F^j_t(q,v)=F^j_t(q_j,v)+\int_{q_j}^{q}H(s,v)Q(s,v,t)\,ds.        \tag{17}
$$
It is a single world field. The first derivative in $q$ is $HQ$. From (14)--(15),
$$
 \partial_v(HQ)=H_vQ+HbN=\rho V_q.
$$
Since the initial derivative in (16) is $\rho V$, equation (17) gives
$$
 F_q=HQ,\qquad F_v=\rho V.                                       \tag{18}
$$
Both the frame and the integrand in (17) are periodic in $v$, and the complete initial curve closes. Hence the complete position closes in $v$ as well. There is no unrecorded translational period or director holonomy around a transverse loop.

All three Gram coefficients are now identities:
$$
 |F_q|^2=H^2,\qquad F_q\cdot F_v=0,\qquad |F_v|^2=\rho^2.          \tag{19}
$$
The corresponding actual second derivatives, all from (17), are
$$
 \begin{split}
 F_{qq}&=H_qQ-\frac{HH_v}{\rho}V+HfN,\\
 F_{qv}&=H_vQ+HbN,\\
 F_{vv}&=\rho pN .
 \end{split}                                                     \tag{20}
$$
These formulas specify the full second-jet boundary data for a later matching problem. They are not independently fitted arrays.

At phase zero $\eta=0$, the solution of (13) is $p=1,b=0$. Indeed $H_{vvv}+H_v=0$, and (12) becomes $f=-H_{vv}/\rho$. The original phase-zero tube has precisely the same world Cauchy position and frame. Uniqueness therefore gives
$$
 F^j_0=X_0
$$
on each band. At later phases, the off-cut continuation is the new field (17); it is not assumed to equal $X_t$ or the registered field of R1259.

## 6. Uniform initial second-form bounds

Use $N=Q\times V$, which at $\eta=0$ is the inward normal of the original tube. In the orthonormal tangent frame $(Q,V)$ the shape operator is
$$
 {\cal S}=
 \begin{pmatrix}
   f/H & b/\rho\\
   b/\rho & p/\rho
 \end{pmatrix}.                                                  \tag{21}
$$
The choice of the opposite normal reverses all signs and leaves the operator norm unchanged.

At the four cuts, $0\le\eta\le1/100$ gives
$$
 1\le p\le1.00005,\qquad |b|\le3\eta/2\le.015.
$$
Using (3) and (12),
$$
 \left|\frac fH\right|
 \le\frac{.015^2}{.23}+\frac{.018}{.99586}<.0191,\qquad
 \left|\frac b\rho\right|<.0653,\qquad
 \frac p\rho<4.3481.                                            \tag{22}
$$
Also $p/\rho\ge100/23$. For a symmetric matrix with entries $(A,B;B,C)$ and $C>A$, its upper eigenvalue is at most $C+B^2/(C-A)$ and its lower eigenvalue is at least $A-B^2/(C-A)$. Here $C-A>4.328$ and $B^2/(C-A)<.001$. Thus
$$
 \|{\cal S}(q_j,v,t)\|_{\rm op}<4.35                              \tag{23}
$$
for every cut, every transverse point and every phase. By continuity and compactness, choose a smaller common positive width on which
$$
 \|{\cal S}\|_{\rm op}<4.4,\qquad H<1.01.                         \tag{24}
$$
The large coordinate derivatives that the original very small $B$ can produce do not invalidate (23); tangential terms such as $H_qQ$ in (20) are not principal curvatures. They do mean that no numerically large width is being asserted.

## 7. A center-shortening reserve independent of $B^2$

Let $C^j_t(q)=\langle F^j_t(q,\cdot)\rangle$. Equations (18) and $\langle H\rangle=1$ give
$$
 C_q=\langle HQ\rangle,\qquad
 1-|C_q|^2
 =\frac12\left\langle
     H(v)H(w)|Q(v)-Q(w)|^2
   \right\rangle_{v,w}.                                         \tag{25}
$$
This is the actual mean of the new spatial sections, not an assigned center-line label.

At a cut, the $X$ component in (9) is
$$
 Q_X(v)=\frac{\eta\cos^3v}{\sqrt{1+\eta^2\cos^4v}},
 \qquad \langle Q_X\rangle=0.
$$
Use $H(q_j,\cdot)>h_c$ in (25) and retain only this one component. Since $\langle\cos^6v\rangle=5/16$,
$$
 1-|C_q(q_j,t)|^2
 \ge \frac{5h_c^2\eta(t)^2}{16[1+\eta(t)^2]}
 >.30\,\eta(t)^2.                                               \tag{26}
$$
This supplies a finite reserve without the small horizontal tangent factor $B$.

The same type of lower bound holds on the full common bands, including a width uniform down to phase zero. Here is the detail needed at $t=0$. At $\eta=0$, the analytically continued frame $Q(q,v,0)$ is independent of $v$, because it is the rotated original phase-zero tube tangent. Therefore
$$
 \frac{Q(q,v,\eta)-Q(q,w,\eta)}{\eta}
$$
has an analytic extension across $\eta=0$. Substituting this difference quotient into (25) shows that the quotient $(1-|C_q|^2)/\eta^2$ extends continuously to $\eta=0$, on each entire band. At the cut (26) bounds that extension from below by a number greater than $.30$, uniformly for $0\le\eta\le.01$. Compactness again supplies a single smaller positive width, for all four pieces, on which the quotient is at least $.15$. Thus
$$
 \boxed{\quad
 1-|C_q(q,t)|^2\ge .15\,\eta(t)^2
                 =1.5\,10^{-5}\sin^2t
 \quad}                                                         \tag{27}
$$
throughout every band. At phase zero this permits equality, as it must.

The prescribed trace (16) has actual mean
$$
 \Gamma_t(q_j)+
 \frac{\rho}{\eta}\left\langle1-\cos(\eta\sin v)\right\rangle T_t(q_j).
$$
It is not the old center point $\Gamma_t(q_j)$ when $\eta>0$. Nor may one differentiate (16) in an off-cut $q$ direction as though the new field continued to be the old tube. The longitudinal derivative is (18). These distinctions explain why (27) does not contradict the unit-center saturation statement of R1259.

## 8. A whole-section normal-radius bound

We first prove a full chord estimate for the actual section (4). Let
$$
 \Phi_\eta(x,y)=
 \left(x,\frac{\rho}{\eta}\sin(\eta y/\rho),
             \frac{\rho}{\eta}[1-\cos(\eta y/\rho)]\right).
$$
Its derivative at a point is an isometry of the plane into its tangent plane. For two points of the original radius-$\rho$ circle, let their original chord be $d_0$ and their bent chord be $d$. Along the $y$ line, the curvature of $\Phi_\eta$ is $|\eta|/\rho$, so Taylor's integral remainder gives
$$
 |d-D\Phi_\eta\,d_0|\le\frac{|\eta|}{2\rho}(\Delta y)^2.
$$
The original circle satisfies
$$
 \|P_{\tau_0^\perp}d_0\|=\frac{|d_0|^2}{2\rho}.
$$
Writing $\tau_\eta$ for the actual bent unit tangent, it follows that
$$
 2\|P_{\tau_\eta^\perp}d\|
 \le\frac{1+|\eta|}{\rho}|d_0|^2.
$$
The actual cylindrical chord also satisfies
$$
 |d|^2=(\Delta x)^2+
       \left[\frac{2\rho}{\eta}
              \sin\!\left(\frac{\eta\Delta y}{2\rho}\right)\right]^2
 \ge \operatorname{sinc}(|\eta|)^2|d_0|^2,
$$
because $|\Delta y|\le2\rho$ and $|\eta|\le.01$. Hence every nonzero actual chord obeys
$$
 2\|P_{\tau_\eta^\perp}d\|
 \le \frac{1+|\eta|}{\rho\,\operatorname{sinc}(|\eta|)^2}|d|^2.   \tag{28}
$$
For any normal vector $\nu$ of length smaller than
$$
 R_c(\eta)=\frac{\rho\,\operatorname{sinc}(|\eta|)^2}{1+|\eta|},
$$
equation (28) gives $|d-\nu|^2>|\nu|^2$. Thus the base point is the unique nearest point of the complete section. This proves the full Euclidean normal-disk assertion, including nonlocal pairs, rather than only a curvature estimate. Since $\operatorname{sinc}x\ge1-x^2/6$ on this interval,
$$
 R_c(\eta)>.227 \qquad (|\eta|\le.01).                            \tag{29}
$$
The value at zero is interpreted continuously.

In particular the cut map
$$
 (v,\sigma)\longmapsto F^j_t(q_j,v)+\sigma N(q_j,v,t)
$$
is injective for $|\sigma|\le.21$, uniformly in phase and in $j$.

## 9. The four bands have one joint signed normal product

For the actual new field put
$$
 {\cal P}^j_t(q,v,\sigma)=F^j_t(q,v)+\sigma N(q,v,t).
$$
At the cut, and subsequently on (24), its Jacobian in $(q,v,\sigma)$ is
$$
 H\rho\,\det(I-\sigma{\cal S}),
$$
up to the fixed orientation. It is nonzero for $|\sigma|\le.21$, since $.21\cdot4.4<1$.

Here local regularity is upgraded to actual whole-band injectivity. At $q=q_j$ the complete cylinder $(v,\sigma)$ is embedded by (29). Work briefly with a slightly larger $\sigma$ interval still contained in $(-.227,.227)$. If there were no uniform positive longitudinal width on which the normal product is injective, there would be two different points with the same image for widths tending to zero. Pass to a subsequence in the compact phase, angular and normal variables. Both longitudinal coordinates approach $q_j$; injectivity at the cut makes their limiting angular and normal variables identical. The augmented map $({\cal P}^j_t,t)$ has invertible differential at that limiting point. The inverse-function theorem then contradicts the two equal images for the same nearby phase. This argument covers the angular deck and the normal-interval endpoints by ordinary overlapping charts. It supplies a common positive width for each entire band and all phases.

Different bands require a separate estimate. The four actual center points have smaller circular gaps at least $\pi/2$, so R1258 gives
$$
 |\Gamma_t(q_j)-\Gamma_t(q_\ell)|>.94799\qquad (j\ne\ell).
$$
At a cut, (7) puts the position inside the radius-$\rho$ ball about its center. Thus any two cut normal-product points with $|\sigma|\le.21$ have separation greater than
$$
 .94799-2(.23+.21)=.06799.                                      \tag{30}
$$
Inside a band, (18), (21) and (24) give
$$
 |\partial_q{\cal P}^j_t|
 \le H(1+|\sigma|\|{\cal S}\|_{\rm op})
 <1.01(1+.21\cdot4.4)<2.
$$
Choose the common half-width $w<1/200$, as well as every previous positive-width requirement. Movement from a cut then changes each normal-product point by at most $2w$. Equation (30) leaves separation greater than $.06799-4w>0$ between all different bands. Together with the previous paragraph this proves the claimed joint regular injective signed normal product
$$
 \coprod_{j=0}^3
 (q_j-w,q_j+w)\times S^1\times[-.21,.21]\longrightarrow\mathbb R^3
$$
at every phase.

This is an assertion about the entire union, including points on different bands. It is not obtained by merely placing four local tube statements next to each other. Because the union is not a closed surface, it is stated as a signed normal-product assertion, not as the reach of a missing closed completion.

## 10. Diameter and the same eight genuine material witnesses

The initial field on the bands is a restriction of the actual $X_0$, so its diameter $D_{0,\mathrm{bands}}<1.927$. At any phase the cut positions lie within $\rho$ of the actual four centers by (7); R1258 bounds their diameter by $1.467$. Since $|F_q|=H<1.01$ on the chosen bands, their entire phasewise diameter is less than
$$
 1.467+2\rho+2(1.01)w<1.94.                                    \tag{31}
$$

The points at the eight fixed labels $(q_j,0)$ and $(q_j,\pi)$ have average in each pair exactly $\Gamma_t(q_j)$, by (8) and (16). Their alternating four-center average is zero initially. At the terminal phase its vertical component has absolute value
$$
 \frac a2(1-e/3)>.49,
$$
as computed from the actual primitive in R1258. Translations cancel in this alternating average, and every orthogonal image of the initial zero vector is still zero. The sum of the absolute coefficients of the eight points is one. Consequently, for every Euclidean rigid motion, including reflections, the largest error among these eight true material labels is greater than $.49$.

This lower bound is paid by these same new exact-metric bands. It is not borrowed from the amplitude of a comparison family. Any later completion retaining their material labels retains this displacement lower bound. Its own full diameter still has to be controlled before applying a normalized whole-surface threshold.

## 11. What is now available to a real matching construction

The data are complete: the fixed initial metric (1), all four actual world cut poses, the analytic spatial section (4), the phase (2), its full curvature and torsion, the solved Cauchy system (12)--(13), the frame equations (14), and the position integral (17). Equations (18)--(20) give every real first and second position derivative. The same positive width works over the whole phase interval and all four stations. Full transverse closure and director closure have both been proved.

One may keep the original metric $g_0$ in the unfilled longitudinal gaps and attempt its actual global return. Alternatively one may design a different single common metric on those gaps, matching the exact band metric at their boundaries, if that is the chosen new geometric input. In either case the unknown banks must meet the actual positions, normals and all second jets from (20) for the entire phase interval. A separate metric for each phase is not a completion. Independent rigid alignment of the four solved pieces after matching would change their prescribed world labels and is not permitted.

The width is not a claim of a macroscopic return. No lower numerical width follows from the proof, especially in the original $B=2^{-128}$ geometry. The explicit shortening reserve is likewise not an inverse estimate for the remaining boundary problem. The original whole-torus image noncongruence argument of R1258 does not automatically transfer to a newly completed surface. The outstanding work is still the actual physical connection of all four gaps, whole longitudinal periodicity, and the complete closed-surface geometry.

## Source identities and execution status

The complete R1258 source used here is 19025 B, Git 1a82381ad3f5209c688e416b9f7334bd2e20f8fe, SHA256 bddcd56570efb6034d948ce12d82525eeb4e7448dc5b86915ba78948122159ec. The complete R1259 source is 10509 B, Git 083ab5ab2472869e4f713aa544a42ee7dfbc47eb, SHA256 403f030ebbe091d3cf9705f076ba614924b9d9eca16bdd136ffd816babdfa0d9. Both were read in full before this derivation. R1227's fixed-profile material-slide obstruction is not being reused as a construction.

This is a pure analytic derivation and complete Cauchy-input specification. No scientific program, numerical integration, finite fixture, AST check, sample-based certificate or replay was executed. No active scientific source, original parameter, run, parent, or repository ref was changed.
