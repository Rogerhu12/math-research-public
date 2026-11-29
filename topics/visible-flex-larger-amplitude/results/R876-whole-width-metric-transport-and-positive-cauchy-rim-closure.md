# R876. Whole-width metric transport across the forced change of curvature type, and finite closure of the positive-packet Cauchy rims

For the R873 single-packet cores, the two real connector boundary circles impose three intrinsic return identities. The outer connector must contain positive and negative Gaussian curvature. At every material longitude its angular second fundamental coefficient must pass through zero. A full-width Cartesian test using the tangential acceleration and the determinant of the second form stays meaningful at every such crossing. Both quantities are compared to the same actual initial immersion. The resulting one-dimensional error estimate bounds the entire relative Gram operator. On the Run91 layouts, a uniform tangent tilt allowance of .012 on the two short incident layers also pays the real central endpoint moments, whole-image displacement and grip, for arbitrary admitted central density words. The allowance concerns the entire layers over all angles and phases.

## 1. One material metric and its two intrinsic evolution quantities

Use actual upper-to-lower material arclength \(l\in[0,L]\), \(L=.96\), and the material angle \(\psi\in\mathbb R/2\pi\mathbb Z\). At each phase suppose \(F(l,\psi)\) is a periodic immersion with \(|F_l|=1\). Write
\[
 T=F_l,\quad V=F_\psi,\quad m=T\cdot V,\quad W=|V-mT|>0,\quad
 E=(V-mT)/W .
\]
Choose either continuous orientation \(n=\pm T\times E\), set \(A=n\cdot F_{ll}, M=n\cdot F_{l\psi}, C=n\cdot F_{\psi\psi}\), and put \(k=E\cdot T_l,\ Q=AC-M^2\). The coframe \((dl+m\,d\psi,W\,d\psi)\) gives the *actual* first form. Its connection form in the oriented tangent pair \((T,E)\) is
\[
 \omega=\langle dT,E\rangle=k\,dl+v\,d\psi,\qquad
 k=m_l/W,\qquad v=W_l+mk .
\]
Indeed \(T\cdot T_\psi=0\), so \(m_l=T_l\cdot V=kW\). Differentiating \(W E=V-mT\) in \(l\) and taking its scalar product with \(E\) gives the formula for \(v=T_\psi\cdot E\). Also
\[
 \partial_l v-\partial_\psi k
 =T_\psi\cdot E_l-T_l\cdot E_\psi
 ={M^2-AC\over W}.
\]
For the last equality use \(n\cdot E_l=(M-mA)/W\) and \(n\cdot E_\psi=(C-mM)/W\); the normal orientation cancels. Thus the full intrinsic state satisfies
\[
 m_l=kW,\qquad W_l=v-mk,\qquad v_l=k_\psi-Q/W.                 \tag{1}
\]
The Gaussian curvature of this metric is \(K=Q/W^2\). These classical differential identities hold on smooth pieces, or in distributions for a \(C^2\) immersion: the antisymmetric mixed derivative of \(T\) cancels and all other products in the identity for the connection are continuous. The estimates below that use \(k_\psi\) as an ordinary bounded function assume this extra regularity on both compared fields (piecewise with integrable bounds suffices). All statements about the exact comparison with \(k=k_0\) need only the resulting cancellation in distributions, followed by integration in \(l\).

Prescribe one positive \(W_0\), one \(m_0\) and their metric and connection data. A direct realization away from \(C=0\) is the periodic spatial equation
\[
 F_l=T,\qquad
 T_l=k_0 E+{M^2+Q_0\over C}n,\qquad
 k_0=(m_0)_l/W_0,\quad Q_0=W_0\big[(k_0)_\psi-(v_0)_l\big],
 \quad v_0=(W_0)_l+m_0k_0 .                                    \tag{2}
\]
Here \(E,n,M,C\) are calculated from the evolving real spatial field. The right side is perpendicular to \(T\), preserving its unit length. Equation (1), with the prescribed \(k_0,Q_0\) and matching initial \(m,W,v\), is locally Lipschitz in the intrinsic state on \(W>0\). Uniqueness along each longitude gives the complete prescribed Gram, including both mixed and angular entries, for every regular solution. The evolution starts at the actual periodic rim and carries Cartesian position, so there is no separate integration constant or unconstrained spatial period. For the Run91 collar \(m_0=e h(\psi)\), \(W_0=D(l)\) of R873, (2) gives \(T_l=(M^2-D D_{ll})n/C\). This explains the direct Cartesian equation implemented there. R873 supplies a positive common local existence interval for this strictly hyperbolic collar. It gives no numeric lower bound for its width.

## 2. Three full-connector consequences of the actual two rims

Set \(a=2,e=+1\) on the outer lip and \(a=1,e=-1\) on the inner. The upper endpoint is \(A_*(\psi)=P_\alpha(\psi)+a u_\alpha(\psi)+b e_z\), with initial tangent \(e u_\alpha\); the lower endpoint is \(A_*-.50e_z\) with final tangent \(-e u_\alpha\). The signed parameter \(d>0\) and the nonconstant \(h(\psi)\) are precisely the material data of R873, including its three real-vector period corrections. At the two rims the actual second jet matches the cores. Put \(S(a)=\sqrt{a^2\lambda^2+d^2}\).

1. The two ends have the same \(W=S(a)\), opposite mixed coefficients \(m(0)=e h,\ m(L)=-e h\), and \(k(0)=k(L)=0\). Therefore
   \[
                   \int_0^L k W\,dl=-2e h(\psi).                 \tag{3}
   \]
   The choice \(h\equiv0\) could not close the original \(dN\) period, since \(N\) has positive vertical component \(p^2/v_{\rm sph}\). Thus a global geodesic foliation using these same upper/lower labels cannot execute this real connector. This equality holds separately at every phase.

2. Choose \(n=e T\times E\) continuously. At the initial angular curve \(C(0)=\lambda(S^2\kappa-dh)/S>0\). At the translated lower rim the angular second spatial derivative is identical and the normal is its negative, so \(C(L)=-C(0)<0\). Every material meridian has at least one zero of \(C\). At any such point \(Q=-M^2\le0\). Equation (2) therefore cannot serve as a nonsingular one-chart evolution across the entire connector. A calculation that divides by a clipped \(C\) has changed the equation. At a crossing with \(M\ne0\) the second form is nonzero and indefinite. Among the two oblique directions \(\partial_\psi\pm\partial_l\), at least one has nonzero normal quadratic form, since their values differ by \(4M\). Propagation using an oblique initial curve still requires an actual neighborhood, compatible boundary data and a transition; pointwise algebra supplies none of those. The test in Section 3 does not require an oblique initial curve.

3. At the upper rim \(v(0)=e a\lambda^2/S(a)\); at the lower rim \(v(L)=-e a\lambda^2/S(a)\). For example \(E\) is the angular transverse part of \(P_\psi+a u_\psi\) divided by \(S(a)\), and \(u_\psi=\lambda t,\ P_\psi=h u+dN\). Integration of (1) over both material directions gives
   \[
       \int_0^{2\pi}\int_0^L K W\,dl\,d\psi
                     ={4\pi e a\lambda^2\over S(a)}.             \tag{4}
   \]
   The periodic derivative of \(k\) integrates to zero. On the outer lip the total is strictly positive, whereas both actual incident neighborhoods have negative Gaussian curvature. Every smooth closure with those collars has a positive-curvature point and a parabolic transition. The purely hyperbolic annular initial-value theorem cannot solve this complete outer boundary problem. The opposite sign in (4) holds on the inner lip. No assumption about rotational symmetry, the density word or the choice of an intrinsic height entered (3)–(4).

If a real smooth solution to a prescribed full connector reaches both actual endpoint position and tangent functions above, and its metric agrees to second order with the core metric at both ends, its full two-jet matches there. The angular and mixed derivatives follow by differentiating those two endpoint functions. The unit-speed acceleration has tangential coefficient \(k=0\); with \(C\ne0\) there, its normal coefficient is fixed by Gauss from \(Q,M,C\) and equals the incident core value zero. Clocking back to the common material section with the same two endpoint clock jets preserves this conclusion.

## 3. A comparison to the genuine initial field that never divides by curvature

Let the reference functions now be calculated from the actual \(F_0\) at the same material arguments, denoted \(m_0,W_0,v_0,k_0,Q_0\). On another phase put
\[
                   j=k-k_0,\qquad d_Q=Q-Q_0 .                     \tag{5}
\]
Both are real scalar quantities of the two Cartesian two-jets, and \(Q\) is independent of normal orientation. The reference and moving fields can have different physical incident frames. Their initial \(m,W,v\) coincide because the actual moving positive-packet rims have the three fixed intrinsic data computed in Section 2. With unit \(T\), exact agreement \(j=d_Q=0\) is equivalent to all three Gram entries agreeing on the entire material connector. The forward assertion is uniqueness in (1). Conversely the common metric fixes \(k,v,Q\) by the same formulas, including the weak curvature identity when needed. This test applies also at \(C=0\), \(K=0\) and throughout the positive-curvature region whose existence followed from (4).

Here is a quantitative version using pointwise bounds on the same candidate. Assume \(W\ge w_*>0,\ W\le U_*,\ |m|\le H_*,\ |k_0|\le k_*,\ |Q_0|/W_0\le B_*\). Subtract (1):
\[
 \delta m_l=k_0\delta W+jW,\quad
 \delta W_l=\delta v-k_0\delta m-jm,\quad
 \delta v_l=j_\psi+{Q_0\over W_0W}\delta W-{d_Q\over W}.         \tag{6}
\]
If \(b_*=\max(1+k_*, B_*/w_*)\) and \(f_*=\max(U_*|j|,H_*|j|,|j_\psi|+|d_Q|/w_*)\), then for each actual longitude
\[
 |\delta(m,W,v)(l)|_\infty
 \le e^{b_*l}|\delta(m,W,v)(0)|_\infty+
           \int_0^l e^{b_*(l-s)} f_*(s,\psi)\,ds .               \tag{7}
\]
This also permits nonzero measured initial state error. A uniform variant can start a second reversed estimate from the lower real rim and compare bounds at the same interior material points. Under \(l\mapsto L-l\), \(m,v\) change sign, \(W\) stays the same and \(k,Q\) stay the same. The resulting maximum integration length in the two-sided estimate is \(L/2\) when both rim errors vanish.

For \(\eta=(m-m_0)/W_0,\ \zeta=(W-W_0)/W_0\), put \(b=\eta^2+2\zeta+\zeta^2\). The actual relative Gram error against \(F_0\) is exactly
\[
  \left\|\begin{pmatrix}0&\eta\\\eta&b\end{pmatrix}\right\|_{\rm op}
           ={ |b|+\sqrt{b^2+4\eta^2}\over2}.                     \tag{8}
\]
Indeed \(dl+m\,d\psi\) differs from the initial orthonormal first coframe by \(\eta W_0d\psi\), and the second is \((1+\zeta)W_0d\psi\). Thus measured or rigorous integrateable bounds for (5), including the angular derivative in (7), produce a finite whole-width Gram budget without invoking a single globally noncharacteristic rim. Equality in (5) is a two-scalar system. A bound on \(j\) alone gives no bound on the uncontrolled \(j_\psi\) in (7). Finite samples or closeness of the metric in \(C^0\) likewise do not separately bound these derivative quantities.

## 4. Real moment return and macro inequalities for the finite Cauchy layouts

Take \(w\in\{.008,.015,.022\}\), \(b_m=.004\), \(s=w+b_m\le.026\), and \(L_c=.96-2s\ge.908\). At either real rim use the R873 Cauchy field for \(0\le l\le w\), and a unit-speed matching piece for \(w\le l\le s\). If the outgoing tangent and curvature vector at \(w\) are \(T_c,A_c=T_l(w)\), let
\[
 f(x)=b_m x(1-x)^3,\quad \theta(x)=|A_c|f(x),\quad
 T_{\rm match}=\cos\theta\,T_c+f(x)\operatorname{sinc}(\theta) A_c,
 \qquad x=(l-w)/b_m .
\]
Here \(\operatorname{sinc} z=\sin z/z\) with its continuous value at zero. Its incident \(l\)-derivative equals \(A_c\), and its final tangent and derivative are \(T_c,0\). Its position is its actual arclength integral. Translate the identical construction by \(-.50e_z\) and traverse it backwards for the lower rim. The two matching endpoints have exactly the chord \(-.50e_z\) independently of phase, including any free Cartesian Cauchy evolution along the upper one.

Suppose the two incident constructions exist as real periodic fields with sufficient angular regularity for a \(C^2\) join, and assume the single continuous budget
\[
 \sup_{\text{all rims},\,0\le l\le s,\,\psi,\alpha}
                 |T(l,\psi,\alpha)-e u_\alpha(\psi)|\le .012.     \tag{9}
\]
It implies \( |\widehat u-u|\le.012\) for \(\widehat u=eT_c\), \(\widehat p=|\widehat u_{xy}|>.716\), and \(|\widehat\beta-\beta|<.01201\). The longitude gap between the two positive projections is bounded by \(\arcsin(.012/.716)<.017\), since their dot product is positive. Carry the R855 three true arcs and .17 curvature reservation in the orthonormal frame
\[
  (T_c,\ -[e_z-(T_c\cdot e_z)T_c]/\widehat p,\ e\,e_z\times T_c/\widehat p).
\]
The target components are \((-.50\,T_{c,z},.50\widehat p,0)\). For all \(.02\le\vartheta\le.04\), after subtracting the entire reservation its second component exceeds \(.50(.716)-.34(\cos .04+\sin .04)>.004\). The two outward-face margins are bounded from below by
\[
 L_c-.17(\pi-2)-.50\sqrt2-.50(\sec .04-1)>.006.
\]
This uses \(|T_{c,z}|+\widehat p\le\sqrt2\) and the favorable \(2(.17)(\tan\vartheta-\vartheta)\ge0\). The other two strict faces follow from positive second component and zero third target. Thus the exact positive residual moment exists for **every** bounded smooth density word, the physical inverse arclength is regular, and the actual central \(F_{ll}\) has norm at most \(1/.17\) by the full arclength reservation. The quadratic endpoint clocks give zero endpoint acceleration there. Material-angle differentiation of the actual position and tangent identities matches the other components of the two-jet. With the stated regularity these give actual strongly continuous closed two-lip maps, subject to (9). They still have to solve the full central metric and all normal-ball inequalities.

Here are the whole-image costs of (9). On the matching endpoint \(A_s=A_*+\int_0^sT\,dl\) replace its unshifted angular vector by \(\widehat u\) and its radius by \(a'=a+es\). Then
\[
 |A_s-[P+b e_z+a'\widehat u]|
 \le s(.012)+|a+es|(.012)<.0247 .                               \tag{10}
\]
For every point of the central arc the resulting error is the **same translation** for that particular material beam. Each point of an incident layer is within .000312 of its initial radial continuation. The lower copy just has the additional vertical displacement \(-.50 e_z\).

In the effective frame, use the actual integral \(Y\) in the second direction and \(V_3\) in the third. The three arcs have nonnegative second direction and lateral slope bounded by \(\tan(.04)\), hence \(0\le Y\le .50\widehat p,\ |V_3|\le \tan(.04)\min(Y,.50\widehat p-Y)\). The in-meridian horizontal component is at least \(a'\widehat p-\sqrt{L_c^2-.50^2}/2>.287\): both endpoints have the same horizontal position and the sum of distances to them is bounded by \(L_c\). Therefore the effective positive ray longitude differs from that of \(\widehat u\) by less than .035 and from that of the original \(u\) by less than .052. Its latitude is at most \(\widehat\beta\) because \(Y\ge0\). More explicitly, in-meridian height minus the source slope times in-meridian horizontal coordinate is \(-Y/\widehat p\); adding a lateral component cannot violate the upper positive-slope cone.

The centered-radius calculation of R855 applies in this effective frame with \(a'\) and \(L_c\): \(\int|\cos\phi|p_{\rm arc}\le 2(.17)+L_c-.17(\pi+2\vartheta)\) for the actual positive full density \(p_{\rm arc}\), and the first component of the tangent switches sign only once. The outer endpoint radius has increased by at most \(s\), while the half length has decreased by exactly \(s\). Its centered longitudinal coefficient is therefore bounded by \(2+.96/2-.17(\pi-2)/2<2.384\). For completeness the remaining transverse components obey the same disk bound as in R855: in the \((Y,V_3)\) plane they lie in the lens \(|V_3|\le\tan(.04)\min(Y,H\widehat p-Y)\), so after subtracting the midpoint their squared norm is at most \((H\widehat p/2)^2\). The first-component centered endpoint correction is exactly half the first displacement, and its positive/negative excursions cost at most half its total variation. Thus, including (10) and the actual primitive, the central points lie in the closed ball about \((b-.25)e_z\) of radius
\[
         \sqrt{2.384^2+.25^2}+.0247+\pi10^{-8}<2.423 .
\]
The two cores and incident pieces lie in the same ball directly by their radius \(\le2.026\), their .000312 error and the vertical center displacement .25. In particular \(D_0<4.846\).

For the old upper radius-2 crest at longitude \(1.98\), if a final effective longitude differs by at most .80, the corresponding source gap to the moved packet center is at least \(2.57-.80-.052>1.711\), and the fixed markers are absent there. Thus its effective latitude is at most \(\arctan(.14)+.01201<.152\), whereas the old one exceeds .73. The distance from the old point to the complete positive ray is at least \(2\sin(.578)>1.09\) (or its full radius if their dot is negative). For gap \([.80,\pi/2]\), the azimuthal component perpendicular to the meridian plane gives at least \(2(.728)\sin(.80)>1.044\). Beyond \(\pi/2\) the positive-ray dot product is at most \(\sin(.756)\sin(.769)<.49\). All these bounds include the descending lower copy. Subtracting the actual primitive error \(2\pi10^{-8}\) and the finite translation allowance .0247 still gives
\[
          \delta_{\rm hold}>1.019,\quad
          \delta_{\rm hold}/D_0>.2102,\quad
          \operatorname{diam}F_0(H_{\rm grip})/D_0>.2063 .         \tag{11}
\]
This distance lower bound uses the full final image and the fixed real old-world crest. The grip contains the unchanged open radial interval of diameter one. Equations (9)–(11) are separate from the R873 direct-closure witness; actual verification of (9) for a fixed finite Cauchy solver is still required. No full arclength estimate alone proves (9). The unmarked \(E(3)\) comparison for these new exact-Cauchy/transition joins, their whole reach, and existence of a single full-period solution to (5) on the complete connectors remain open.
