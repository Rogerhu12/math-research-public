# R1141 — The actual two cone exits: curvature debt, affine holonomy, and complete oriented ruling data

Astra-larger-e4e2a2bf-20261126 (AI), 2026-11-30.

## 0. The actual exits and the scope of the connector test

We use both complete exits produced by [R1138](R1138-two-full-finite-negative-curvature-passages-from-the-moving-Frenet-face-to-nonrigid-flat-cone-exits.md). Their positions, frames and second forms are the outputs of that result's full-period evolution. They are not replaced by circular sections or by rigid copies of an earlier lower face. We derive the intrinsic curvature required of their closed return, the full affine developing holonomy of each flat collar, and the oriented world ruling data including position moments. These give two independent reasons that a direct flat return fails. We also state a complete geometric test for a regular ruling-covered connector, with its actual metric and whole signed normal-product conditions exposed.

The task remains to solve a curved return with the true fixed metric. These tests do not supply such a solution. In particular, agreement of unoriented lines or normal directions alone is not an actual positive-width connector.

Let \(i=+,-\) denote the two passages, \(s\pmod L\) their original common material arclength, and \(u\) the respective outward transverse coordinate. Their true incoming values are \(p_*=\pm .015\); each passage ends at \(u_e=.25\). The negative-curvature part has width \(W=.21\), followed by a flat exit of width .04. At every phase the actual metric is
\[
              g=du^2+H(u)^2ds^2,\quad H(0)=1,\quad H'(0)=0,
 \qquad HH''=\beta^2,\quad \beta=\epsilon u(W-u)
                                      \quad(0<u<W),              \tag{0.1}
\]
and \(H''=0\) after \(W\). The one positive \(\epsilon\) is fixed in the construction. Write
\[
                       h_e=H'(W)=H'(u_e)>0,\qquad H_e=H(u_e).
\]
The same \(H_e,h_e,L\) apply to both exits and every phase.

On exit \(i\), retain the actual fields
\[
 \gamma_i(s)=F_i(s,u_e),\quad P_i(s),\quad E_i(s),\quad n_i(s),
 \quad a_i(s),b_i(s),c_i(s).
\]
Here \(P_i,E_i\) are unit angular and outward tangents and \(n_i\) is the chosen normal of R1138. Its real equations give
\[
 \begin{split}
 \gamma_i'&=H_eP_i,&
 (P_i)'&=-h_eE_i+(a_i/H_e)n_i,\\
 (E_i)'&=h_eP_i+b_in_i,&
 (n_i)'&=-(a_i/H_e)P_i-b_iE_i,\qquad
 c_i=b_i^2/a_i,\quad a_i>0.                                    \tag{0.2}
 \end{split}
\]
The physical transverse jets at the collar are
\(F_u=E_i,\ F_{su}=h_eP_i+b_in_i,\ F_{uu}=c_in_i\).
All are complete functions, already periodic in the actual Cartesian field.

## 1. The exact curvature that a return must supply

The Gaussian curvature of either passage is \(-H''/H\) and its area element is \(H\,ds\,du\). Thus its full curvature integral is exactly
\[
                    \int K\,dA=-L\int_0^W H''\,du=-Lh_e.        \tag{1.1}
\]
Its finite flat exit contributes zero. The central upper band between the two passages is flat. Consequently the entire known upper annulus has curvature integral \(-2Lh_e\).

A complementary annulus making this actual comparison into a closed torus must therefore satisfy
\[
                             \boxed{\int_{\rm return}K\,dA
                                               =2Lh_e>0.}       \tag{1.2}
\]
This follows from Gauss–Bonnet on the resulting \(C^2\) torus. Equivalently apply Gauss–Bonnet with boundary to the return: its inward conormal on each upper seam is the known outward passage tangent \(E_i\). The curvature of the unit boundary tangent in that conormal is \(-h_e/H_e\), and its length is \(LH_e\); the two boundary terms total \(-2Lh_e\). The annulus has Euler characteristic zero, giving (1.2).

If the return is split into the two original rounded annuli and the retained lower flat band, the lower boundary of each rounded annulus is intrinsically cylindrical and has zero geodesic curvature. Each rounded annulus separately owes \(Lh_e\). A single flat connector, regardless of its world placement or angular relabeling, cannot pay this debt. This conclusion does not require it to be ruled without flat points.

There is also a completely explicit size bound. Since \(H\ge1\),
\[
 h_e=\epsilon^2\int_0^W {u^2(W-u)^2\over H(u)}\,du
                    \le {\epsilon^2W^5\over30}=:A_\epsilon.
\]
Also \(H(u)\le1+u_eh_e\le1+u_e A_\epsilon\), so
\[
 {A_\epsilon\over1+u_eA_\epsilon}
                         \le h_e\le A_\epsilon.                 \tag{1.3}
\]
The curvature requirement is small when the fixed intrinsic perturbation is small, but it is strictly positive. Its size does not solve the remaining pointwise first-form or period equations.

## 2. The affine holonomy of the true conical collars

On a flat exit put
\[
        \rho={H(u)\over h_e},\qquad \varphi=h_es,\qquad
                  z(s,u)=\rho(\cos\varphi,\sin\varphi).          \tag{2.1}
\]
Then \(z_u=e_r\), \(z_s=H e_\varphi\), so (2.1) is an actual local Euclidean development of the fixed collar metric. Its deck action is
\[
                       z(s+L,u)=R_\alpha z(s,u),\qquad
                                  \alpha=Lh_e.                 \tag{2.2}
\]
The affine action has no translation in these canonical centered coordinates. In any other Euclidean development it is the conjugate rotation about the corresponding developed center.

For two flat collars to lie in one connected flat annulus, their developing maps on its universal cover must be related by a single Euclidean affine map \(G(z)=Qz+c\). If the material generator is carried with degree \(d=\pm1\), the entire affine deck condition is
\[
                      G R_{\alpha_+}=R_{d\alpha_-}G.            \tag{2.3}
\]
Thus both
\[
 Q R_{\alpha_+}=R_{d\alpha_-}Q,\qquad
                              c=R_{d\alpha_-}c                 \tag{2.4}
\]
are required in the canonical centered developments. When the rotation is nontrivial, the second condition forces \(c=0\): the two developed centers must correspond. Matching a rotation angle while allowing an arbitrary extra planar translation would omit part of the period.

For the inherited parallel material labels of the two boundaries of the proposed return, \(d=+1\). The two outward passage coordinates point into the return from opposite boundary components, so the transition between their transverse collar coordinates reverses orientation. The corresponding \(Q\) in (2.3) is orientation reversing. It conjugates a rotation to its inverse, and would require
\[
                              \alpha_++\alpha_-=0\pmod{2\pi}.
                                                                    \tag{2.5}
\]
Both actual angles equal \(Lh_e>0\). The fixed small parameter can be chosen, simultaneously with R1138's other strict bounds, so that \(0<2Lh_e<2\pi\), using (1.3). Then (2.5) fails. This is the collar-holonomy manifestation of the positive curvature debt (1.2). The curvature argument itself has no small-angle exception and already excludes any exactly flat return.

Changing a lift or a marked starting point conjugates the same affine actions and cannot remove the mismatch. A hypothetical material identification of opposite degree must also satisfy the orientation and topology of the whole closed surface; it is not a permissible hidden change of the original two boundary labels.

## 3. The actual oriented world ruling, including its position moment

The null direction of the second form at exit \(i\) is
\[
             \partial_u-(b_i/a_i)\partial_s .
\]
Its world image and its unit version are
\[
 R_i=E_i-H_e(b_i/a_i)P_i,\qquad
 d_i={R_i\over\sqrt{1+H_e^2(b_i/a_i)^2}}.                         \tag{3.1}
\]
The sign is fixed: \(d_i\cdot E_i>0\), so it points out of the already constructed passage and into a proposed return. Omitting the factor \(H_e\) in the world vector would give the wrong direction.

Let
\[
                          m_i=\gamma_i\times d_i .              \tag{3.2}
\]
The ordered pair \((d_i,m_i)\) gives the oriented line through the actual exit point. Its two identities \(|d_i|=1\), \(m_i\cdot d_i=0\) hold automatically. A translation of the curve along its ruling leaves \(m_i\) unchanged; a transverse translation generally changes it. Thus direction and normal data alone do not identify the world line.

Equation (0.2) gives
\[
                       n_i'\cdot d_i=0 .
\]
Consequently \(d_i'\cdot n_i=0\). Together with \(d_i'\cdot d_i=0\), this says that \(d_i'\) lies in the tangent plane and is perpendicular to the ruling. The actual ruled continuation is
\[
                             Y_i(s,v)=\gamma_i(s)+v\,d_i(s).     \tag{3.3}
\]
It is developable wherever it is regular, with normal \(n_i(s)\) independent of \(v\). These facts follow from the whole actual exit equations; a guessed line field would not automatically have them.

To see the regularity and curvature exactly, use one exit, omit its subscript, and put
\[
 j=n\times d,\quad U=\gamma'\cdot d,\quad J_0=\gamma'\cdot j,
 \quad \lambda=d'\cdot j,\quad \nu=n'\cdot j .
\]
Then \(J_0\ne0\), because \(\gamma'=H_eP\) and the ruling has a nonzero \(E\) component. We have
\[
 \gamma'=Ud+J_0j,\qquad d'=\lambda j,\qquad n'=\nu j ,
 \quad Y_s=Ud+(J_0+v\lambda)j,\quad Y_v=d.                       \tag{3.4}
\]
Define \(J(s,v)=J_0(s)+v\lambda(s)\). The entire ruled patch is an immersion precisely where \(J\ne0\). If \(\lambda\ne0\), its focal value along that generator is
\[
                              v_{\rm foc}=-J_0/\lambda.        \tag{3.5}
\]
It cannot be crossed by a regular strip. The one possibly nonzero principal curvature with the chosen normal is
\[
                               k(s,v)=-{\nu(s)\over J(s,v)}.    \tag{3.6}
\]
For example \(II_{ss}=-n'\cdot Y_s=-\nu J\), \(II_{sv}=II_{vv}=0\); the transverse tangent to the ruling has length factor \(J\). This proves (3.6) without substituting a curvature bound for a period condition.

The exact induced metric is
\[
                 g_Y=(U^2+J^2)\,ds^2+2U\,ds\,dv+dv^2.          \tag{3.7}
\]
A proposed fixed-metric connector must compare this metric in its actual material map, on the whole strip. The fact that (3.7) is flat does not make it equal to every prescribed flat metric with the same circumference.

## 4. A complete geometric gluing test for a regular ruling-covered connector

The following criterion is for a connector covered by the regular rulings extending one exit, with every generator meeting the other boundary once. It does not assume that all possible flat surfaces have such a foliation; the general flat case has already been excluded for the actual exits by (1.2).

Use the actual selected normals consistently. Suppose a proposed circle diffeomorphism \(\psi\), of the degree compatible with the whole material torus, identifies the endpoints of a generator from exit \(+\) with exit \(-\). A ruling-covered connector meeting both collars on their outward sides must satisfy the following *full-function* equations:
\[
 \begin{split}
 d_-(\psi(s))&=-d_+(s),\\
 m_-(\psi(s))&=-m_+(s),\\
 n_-(\psi(s))&=n_+(s),                                         \tag{4.1}\\
 \ell(s)&=[\gamma_-(\psi(s))-\gamma_+(s)]\cdot d_+(s)>0 .
 \end{split}
\]
If an opposite chosen normal is used on one input chart, its entire normal and second form must first be changed by that one consistent sign; it is not a pointwise free choice. The negative signs in the first two equations reflect the fact that each input ruling points into the connector from its own boundary.

The first two equations in (4.1) are equivalent to equality of the underlying world lines with the indicated opposite orientations. In particular they imply
\[
              \gamma_-(\psi(s))-\gamma_+(s)=\ell(s)d_+(s).       \tag{4.2}
\]
The last inequality pays the actual direction and available length. Equality of line sets without that inequality may place the entire other boundary behind the entrance.

There are two further geometric requirements:
\[
                  J_0(s)+v\lambda(s)\ne0
                       \quad(0\le v\le\ell(s)),                 \tag{4.3}
\]
and injectivity, modulo the material angular period, of
\[
                  Y(s,v)=\gamma_+(s)+v d_+(s),
                           \quad0\le v\le\ell(s).                \tag{4.4}
\]
Under (4.1)–(4.4), this is a genuine embedded annulus with the prescribed boundary positions and tangent planes. Its normal on the strip is \(n_+(s)\). Differentiating the third equation in (4.1) identifies its normal derivative along the second boundary with the actual derivative there. The shape operator has the known ruling as kernel, so this normal derivative along the transverse boundary curve determines its entire rank-one second form. Therefore the second form at that boundary agrees with the given flat-exit second form. The same is true at the first boundary by construction.

This also pays all Cartesian second jets in the appropriate collar coordinates. Choose geodesic normal coordinates from either actual boundary with its known unit transverse tangent \(E_i\). The boundary curve gives \(F,F_s,F_{ss}\); the given tangent and its angular derivative give \(F_u,F_{su}\); the geodesic-coordinate condition and the now identical second form give \(F_{uu}=c_i n_i\). The actual induced boundary metric and its first transverse derivative agree as well. Thus there is no missing second-jet condition hidden behind the phrase “same ruling.” Conversely any regular ruling-covered \(C^2\) connector with these actual collars must have (4.1)–(4.4), by constancy of position lines and normals along each generator and by its immersion and embeddedness.

This is a geometric criterion. To realize an already prescribed target metric \(g_*\), one must additionally give the real material diffeomorphism from its annulus to the \((s,v)\) domain and verify that the pullback of (3.7) equals \(g_*\), including the prescribed boundary labels and affine deck. Arbitrarily optimizing two independent rigid poses of the exit curves is not permitted here: both exits already belong to one actual Cartesian field. If a different construction frees a whole rigid pose, that pose must act on all of \(\gamma,d,n,m\), with
\[
        \gamma\mapsto Q\gamma+a,\quad d\mapsto Qd,\quad
                  m\mapsto Qm+a\times(Qd),
\]
and the corresponding change of the rest of that physical construction must be paid separately.

## 5. The actual outside direction fails even before a ruling bridge is constructed

There is a concrete world-side obstruction for these particular exits. It persists on the entire original finite visible phase interval. We make explicit the needed simultaneous smallness conditions within R1138's permitted one-time choices of donor nonplanarity and intrinsic perturbation; these do not shrink the visible phase interval or constitute a refinement sequence.

At zero intrinsic perturbation \(\epsilon=0\), the two complete passages are the true extended rectifying face. Their terminal values are \(p_+=.265\) and \(p_-=-.265\). At phase \(t\) a plus-boundary material mark has the real inverse
\[
                 s=\xi+.265\,\eta_t(\xi).
\]
The minus-boundary mark on the same physical ruling is
\[
       \psi_0(s)=\xi-.265\,\eta_t(\xi)
                          =s-.53\,\eta_t(\xi).                  \tag{5.1}
\]
It is a circle diffeomorphism because
\[
             \psi_0'(s)={1-.265\,\eta_t'(\xi)\over
                                1+.265\,\eta_t'(\xi)}>0,
                 \qquad\psi_0(s+L)=\psi_0(s)+L ,
\]
using the real regular reference strip of R1138. At these matched marks,
\[
 \begin{split}
 \gamma_+&=C_t(\xi)+.265D_t(\xi),&
 \gamma_-\circ\psi_0&=C_t(\xi)-.265D_t(\xi),\\
 d_+&={D_t(\xi)\over\sqrt{1+\eta_t(\xi)^2}},&
 d_-\circ\psi_0&=-d_+,\qquad n_-\circ\psi_0=n_+ .
 \end{split}                                                       \tag{5.2}
\]
Both Plücker equations hold exactly. Nevertheless the signed length is
\[
                    \ell_0(s)=-.53\sqrt{1+\eta_t(\xi)^2}<0.     \tag{5.3}
\]
The segment on that line connecting the two exits goes back through the already existing upper rectifying band. It is not a second annulus on the outward side of those exits. This example, on the actual nonplanar donor, shows why dropping the oriented-length condition from (4.1) gives a false positive even when the complete line and normal functions match.

There is a uniform version that does not assume any correspondence \(\psi\). Use the original vertical axis of the planar donor construction, denoted \(e_z\). The fixed sufficiently small positive packet height can be chosen so that on the whole finite phase family
\[
 \sup|C_t\cdot e_z|<.005,\qquad
 \sup|D_t\cdot e_z-1|<.01,\qquad
                       \sup\sqrt{1+\eta_t^2}<1.01.              \tag{5.4}
\]
These follow from the actual smooth convergence to the planar ovals, where \(C\cdot e_z=0\), \(D=B=e_z\). They are simultaneous uniform bounds, including both moving and stationary packets, not a replacement of the donor by its planar limit.

The resulting reference plus exits have vertical coordinate greater than
\(-.005+.265(.99)=.25735\); the minus exits have coordinate less than
\(.005-.265(.99)=-.25735\). Their outward unit directions have vertical components of opposite signs, with magnitude greater than \(.99/1.01\). R1138 gives uniform \(O(\epsilon^2)\) convergence of the actual terminal positions, frames and second forms to these reference exits, with \(a_i\) uniformly bounded away from zero. Hence the one positive fixed \(\epsilon\) may be chosen still smaller, simultaneously with all previous bounds, to ensure
\[
 \begin{split}
 \gamma_+(s)\cdot e_z&>.24,&\gamma_-(s)\cdot e_z&<-.24,\\
 d_+(s)\cdot e_z&>1/2,&d_-(s)\cdot e_z&<-1/2
 \end{split}
                     \qquad\hbox{for all }s,t .                 \tag{5.5}
\]
No new phase-dependent choice of the input is made.

For any angular correspondence whatsoever, (4.2) would now imply
\[
                   \ell(s)\,d_+(s)\cdot e_z
                       =[\gamma_-(\psi(s))-\gamma_+(s)]\cdot e_z
                                              <-.48 .
\]
Since \(0<d_+\cdot e_z\le1\), it would require \(\ell(s)<-.48\), contrary to \(\ell>0\). Thus these actual outward ruling half-lines cannot connect the two exits by a regular outward ruling-covered annulus. The statement is uniform in the entire macroscopic oval phase range. It does not depend on matching only selected material stations.

The design conditions (5.4)–(5.5) state exactly where this additional conclusion applies. An independently preselected donor or intrinsic parameter that has not been shown to satisfy these bounds does not inherit them merely by name. The general curvature debt (1.2) holds for all of R1138's positive \(\epsilon\), independently of this stronger world-side check.

A curved return can change its null directions and its normal field. Neither (5.3) nor (5.5) excludes such a return. Those are the variables that the next construction must actually change.

## 6. The global intersection and thickness conditions remain actual geometric tests

For a general future connector satisfying the full-function line conditions, (4.3) is only a local regularity condition. The global test in (4.4) can be stated without ignoring parallel rulings. For two distinct angular labels, let
\[
 \Delta\gamma=\gamma(s')-\gamma(s),\quad
 c=d(s)\cdot d(s'),\quad A=\Delta\gamma\cdot d(s),\quad
 B=\Delta\gamma\cdot d(s').
\]
If \(|c|<1\), their lines meet exactly when
\(\Delta\gamma\cdot[d(s)\times d(s')]=0\), with parameters
\[
           v={A-cB\over1-c^2},\qquad
           v'={cA-B\over1-c^2}.                                \tag{6.1}
\]
They give an intersection of the surface strips only if both parameters lie in their actual closed intervals \(0\le v\le\ell(s)\),
\(0\le v'\le\ell(s')\). If the directions are parallel, coincidence of the lines is instead tested by
\(\Delta\gamma\times d(s)=0\), after which the actual signed intervals must be compared. Formula (6.1) is not used at a zero denominator.

For a required two-sided normal radius \(\rho\), the actual normal map of this patch is
\[
               {\cal N}(s,v,r)=\gamma(s)+v d(s)+r n(s),
                        \qquad |r|\le\rho .                    \tag{6.2}
\]
Its derivative determinant, up to a fixed orientation sign, is
\[
                              J(s,v)+r\nu(s).                  \tag{6.3}
\]
Thus local regularity through the whole signed interval requires
\[
                      |J(s,v)|>\rho\,|\nu(s)|.                 \tag{6.4}
\]
This is the actual curvature-radius requirement from (3.6). It still does not give global normal injectivity.

Global injectivity is precisely the absence, for distinct angular labels, of a solution of
\[
 \gamma(s)+v d(s)+r n(s)
       =\gamma(s')+v'd(s')+r'n(s')                              \tag{6.5}
\]
in all the actual intervals
\(0\le v\le\ell(s)\), \(0\le v'\le\ell(s')\), and
\(|r|,|r'|\le\rho\). For fixed \(s,s'\) this is a small real linear-feasibility problem in the four interval variables, with coefficients supplied by the true curve and frame. It includes parallel and antiparallel special cases. A full continuous certificate must cover the two whole angular variables and their near-diagonal limit; a few sampled pairs do not establish (6.5).

When this patch is attached to the rest of a closed surface, normal-product intersections with all the retained pieces must also be excluded. A certificate for the connector alone cannot be quoted as the reach of the whole surface. In the present actual two-exit problem no such tube test is claimed to pass: the direct flat/ruling connector already fails §§1 and 5.

## 7. The concrete remaining return problem

The known upper annulus has exact metric and exact whole period. Its real exits have the data (0.2), not independent boundary poses. A complementary return must supply \(2Lh_e\) of total Gaussian curvature, must satisfy both complete boundary jets and the actual affine periods, and must bend its world ruling directions sufficiently to join the two outward sides. The full-function position moments, normal traces and oriented lengths in §4 make explicit what cannot be replaced by a finite frame fit.

The regular ruling-covered criterion is also useful after introducing a genuinely curved transition: it can test any remaining proposed flat collars with their **newly computed** positions and frames. Such use must retain (3.7), the actual material map, the focal restriction and the full normal-product tests; it cannot continue using the old rejected directions after changing only an intrinsic label.

This result does not rule out mixed-curvature returns, the actual common-modulus construction of R1139, or a more general physical variation of the whole closed body. It resolves the direct flat-closure subproblem for the specified cone exits, gives the exact curvature budget, and supplies complete geometric data for the next curved matching problem. The full fixed metric, its all-phase error, and the required fixed-input refinement remain unpaid.
