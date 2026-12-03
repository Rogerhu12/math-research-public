# A single physical shape functional for the whole complement of the genuine ribbon

Use the unmarked torus, a positive-width genuine protected ribbon \(P(s,u)=\gamma(s)+uB(s)\), \(|u|\le i,\ s\bmod L\), and its connected complementary annulus \(D\). The two rims have the same arclength element \(\sqrt{1+i^2}\,ds\) and the protected metric is \(du^2+(1+u^2)ds^2\). The earlier [complete material flow](a-global-periodic-material-flow-on-the-actual-closed-torus-with-prescribed-ribbon-phase.md) gives the material phase and the five separate image labels. The present shape functional changes the geometry outside this protected set when selecting the initial carrier. Its period-one material isometry criterion uses a *single* condenser on all of \(D\), including both shoulders. Applied only to the complement of the larger \(u=\pm .11\) rims, the same functional measures the harmonic middle. In that application it does not settle the missing shoulders or their joins.

## The phase-independent functional and its exact zero

Let \(H=0\) on the positive protected rim and \(H=1\) on the negative protected rim, with \(\Delta_g H=0\) inside \(D\). As in the cited theorem, the boundary point lemma and the negative index of interior critical points in isothermal coordinates, applied on the double, give \(Q=|\nabla H|^2>0\). The regular leaves are connected circles. Choose the orientation so \(\beta=*dH\) points along increasing boundary arclength on the positive rim. Then \(A=\int_{\{H=t\}}\beta>0\) is constant and equals the capacity. Let \(p\) be a harmonic conjugate divided by \(A\), with period one. The absolute area in these coordinates satisfies
\[
 Q\,dA_g=A\,dp\,dt,\qquad g=Q^{-1}(dt^2+A^2dp^2),\qquad t=H .
\]
For a nonnegative \(C^1\) weight \(W\) put
\[
 J(X)=\min_\ell \frac12\int_D W(H)Q[\log Q-\ell(H)]^2\,dA_g .
\]
On positive-weight leaves its unique minimizing value is \(\ell(t)=\int_0^1\log Q(p,t)\,dp\). For \(W>0\) on the open height interval, \(J=0\) is equivalent to \(\log Q\) constant on every leaf, by continuity. It then holds on both rims by their one-sided limits. On any harmonic subannulus this is equivalent to *all* translations of \(p\) being metric isometries there. Smoothness of the chosen logged density and of the minimizing profile is required where it is differentiated. It follows locally from smooth harmonic coordinates in smooth regions, and the stated formulas also hold by approximation for the regularity below.

On the *whole* complementary annulus the zero implies that the magnitude of the normal derivative of \(H\) is constant along each boundary circle. On each it equals \(A/(L\sqrt{1+i^2})\) by the common total flux. Both \(\partial_u H\) have the positive sign, since the exterior points towards increasing \(u\) at the positive rim and decreasing \(u\) at the negative rim. On the central ribbon set
\[
 \widehat H(u)=(A/L)(\operatorname{arsinh}u-\operatorname{arsinh}i)
   \pmod {1+(2A/L)\operatorname{arsinh}i}.
\]
This matches both boundary values modulo its period and both normal derivatives, since \(\widehat H'(u)=A/(L\sqrt{1+u^2})\). Its tangential derivatives are zero at the rims. On the ribbon it is harmonic and \(*d\widehat H=(A/L)ds\) in the same orientation. Gluing the scalar lifts in neighborhoods of the rims gives a global harmonic differential. Indeed its values and normal flux match, so the boundary terms in the two weak integrations by parts cancel. The gradient is nonzero across each seam.

For regularity, suppose the unmarked geometry and rims are \(C^{2,\alpha}\) in a common collar atlas, \(0<\alpha<1\), with its induced metric \(C^{1,\alpha}\). This holds for the actual flat-ended grafts in the genuine smooth surface charts. The signed Hermite curvature is globally \(C^{1,1}\) owing to finitely many cubic pieces with continuous first derivative and bounded one-sided second derivative. The Frenet frame is \(C^{2,1}\), and the vertical implicit height has that regularity locally from the smooth potential, flat cutoffs and strict transverse derivative. Use coordinate lifts of \(\widehat H\) across the join for elliptic regularity of the single weak equation. Interior Schauder estimates give \(C^{2,\alpha}\) potentials on these neighborhoods. Their conjugates defined by \(d p=*d\widehat H/A\) are \(C^{2,\alpha}\) there too. The coordinate map is locally nonsingular because \(d\widehat H\ne0\), and its changes of chart differ by translations. The conjugate need not have zero transverse period. Its \(\partial_p\) translation therefore defines a global period-one \(C^2\) flow, continuous in \(C^2\), with no assumption on transverse twist. On the protected ribbon it advances \(s\) by \(Lh\) at fixed \(u\). In the complement it is isometric by the displayed formula, and on the ribbon it is isometric by the known metric. The two pieces agree in the common charts. The actual five screw-transported marks can then be inserted on their plateaux after checking the full reach and diameter margins for the selected carrier.

Conversely suppose an orientation-preserving period-one isometric action advances the known ribbon by \(s\mapsto s+Lh\) for every \(h\). It preserves the complementary annulus and both boundary components. Uniqueness of the condenser solution gives \(H\circ\Phi_h=H\), hence also \(\Phi_h^*\beta=\beta\). The difference \(p\circ\Phi_h-p\) is constant modulo one on the connected exterior. Its value is \(h\) modulo one. On the positive rim use the degree-one lift \(p(s+L)=p(s)+1\); the integral over one \(s\)-period of \(p(s+Lh)-p(s)\), divided by \(L\), is \(h\). Equivalently the continuous one-parameter boundary translations have this period and degree. Now \(Q\circ\Phi_h=Q\), so \(Q\) is constant along each whole leaf, and \(J=0\). This exact equivalence concerns the static carrier route extending all genuine material phases. A general through-family of changing images may solve the original problem another way.

## The actual physical shape derivative

Use a fixed material domain and vary \(X\) through regular immersions. All shape variations considered for this interface preserve the original protected band and both full boundary 2-jets. One may take \(V=v n\) smoothly compactly supported inside smooth free patches, with zero extension to a neighborhood of the protected ribbon. At a clamped interface inside a smooth normal chart it suffices that \(v,\nabla v,\nabla^2v\) vanish there. For movement across other low-regularity seams one can use a smooth ambient velocity vanishing with its first two jets on the protected set; its composition with \(X\) is \(C^2\). Keep the same boundary material labels and constant Dirichlet values. A sufficiently small finite step retains embedding by \(C^2\) openness. A reach threshold or a macro diameter reserve needs its own strict quantitative margin and a post-step test.

Set \(k=\dot g\), \(T=\tfrac12\operatorname{tr}_g k\), \(Z_0=\nabla H\), with \(k(U,V)\) the covariant tensor on tangent vectors. Then
\[
 \dot{dA}=T\,dA,\qquad \dot Q=2\langle Z_0,\nabla\dot H\rangle-k(Z_0,Z_0).
\]
For the normal motion convention \(II_{ij}=\langle X_{ij},n\rangle\), \(k=-2vII\) and \(T=-2vH_m\), where \(H_m=\tfrac12\operatorname{tr}_g II\) is mean curvature. The material derivative \(\dot H\) vanishes on both boundary circles and obeys, for every zero-trace \(w\),
\[
 a(\dot H,w)=\int_D \{ k(Z_0,\nabla w)-T\langle Z_0,\nabla w\rangle\}\,dA,\qquad
 a(u,w)=\int_D\langle \nabla u,\nabla w\rangle\,dA .
\]
This follows by differentiating the original weak Dirichlet equation using the inverse metric derivative. Coercivity on zero-trace functions supplies the derivative and eliminates additive constants.

Write \(r=\log Q-\ell(H)\), and define
\[
 B=\tfrac W2(r^2+2r),\qquad C=\tfrac{W'}2Qr^2-WQr\ell'(H),\qquad U=\tfrac W2 Qr^2 .
\]
Although the *optimal* profile \(\ell\) moves, its separate derivative has integral zero against \(WQr\,dA\) since \(r\) has zero \(p\)-mean at each level. The term \(\ell'(H)\dot H\) stays in \(C\). Solve once on the same entire free domain for a zero-trace adjoint \(z\),
\[
 a(z,w)=\int_D\{ 2B\langle Z_0,\nabla w\rangle+Cw\}\,dA.
\]
Inserting \(w=\dot H\) here and \(w=z\) in the linearized state yields
\[
 \dot J=\int_D\left[
 T\{U-\langle Z_0,\nabla z\rangle\}
 -B k(Z_0,Z_0)+k(Z_0,\nabla z)\right]\,dA .
\]
In particular the scalar normal-speed density for the stated second-form convention is
\(-2H_m(U-\langle Z_0,\nabla z\rangle)+2BII(Z_0,Z_0)-2II(Z_0,\nabla z)\).
For arbitrary ambient material velocity the coordinate identity \(k_{ij}=\partial_iV\cdot\partial_jX+\partial_iX\cdot\partial_j V\) suffices. These formulas give the derivative for all clamped shape directions with one transpose solve. A large derivative, a linearized improvement, and a finite nonzero decrease of \(J\) each have different force from exact closure.

## The all-level finite reads and comparison with the actual metric gate

On each triangle with constant \(Q_j>0\), let \(d_j(t)\) be the derivative of its physical area below height \(t\). It is the [one-sided triangular hat](whole-analytic-exterior-harmonic-flux-and-material-phase-on-the-projected-physical-mesh.md). Define \(M_k(t)=\sum_j Q_j d_j(t)(\log Q_j)^k\), \(k=0,1,2\). These are piecewise affine on the complete sorted height subdivision. For a regular finite level with positive total flux one has the exact finite optimum \(\ell=M_1/M_0\) and the integrand \(W(t)(M_2-M_1^2/M_0)/2\). A maximally spread pair of active face logarithms gives \(\Omega(t)=\max_{a_j<t<c_j}\log Q_j-\min_{a_j<t<c_j}\log Q_j\), where \(a_j,c_j\) are the extreme heights of that face. Its maximum, and the responsible positive-height interval, can be found from two heaps over the sorted add/remove events. If every regular level under comparison is a single circle and \(0<h_*<1\), the supremum of finite \(Q\)-displacement over \(0\le h\le h_*\) lies between \(\sup_t\Omega(t)/\lceil1/(2h_*)\rceil\) and \(\sup_t\Omega(t)\). For the lower bound use the shorter of the arcs between two maximizing locations, divide into the indicated number of steps, and telescope; absolute changes permit reversing an arc. Piecewise constant values at endpoint traces may be approached on open faces. A multiple-component level requires separate ranges on each component. This is the \(Q\)-part of the finite Gram reading; the PL shear need not vanish. A re-triangulation or an unconstrained potential change during optimization requires a new finite evaluation.

For a smooth harmonic middle on a compact normalized cylinder \(\mathbb R/\mathbb Z\times[t_0,t_1]\), an *independent* regularity bound can turn a genuine continuum energy into an explicit uniform estimate. Suppose \(W\ge W_0>0\), \(|\partial_p\log Q|\le K_p,\ |\partial_t\log Q|\le K_t\) in harmonic coordinates \(dp=\beta/A\). Let \(m=\sup|r|\). Then \(|r_p|\le K_p,\ |r_t|\le2K_t\). About a maximizer take the two-sided periodic \(p\)-interval of radius \(a=\min(1/2,m/(4K_p))\) and at least one one-sided \(t\)-interval of length \(b=\min((t_1-t_0)/2,m/(8K_t))\). Interpret a zero derivative bound by taking its full allowed coordinate width. On the product rectangle \(|r|\ge m/2\), giving
\[
 J\ \ge\ \tfrac14 A W_0\,a b\, m^2 .
\]
Consequently a certified continuum upper on \(J\) strictly below this right-hand side at \(m_0>0\) implies \(\sup|r|<m_0\) and every leaf logarithmic \(Q\)-change is \(<2m_0\). The required relative error is \(10^{-6}\), so even in the exact smooth harmonic middle one needs \(2m_0\le\log(1+10^{-6})\) or a sharper direct sup bound. Replacing the exact zero in the whole-complement gluing argument by a small energy additionally requires a quantified correction of both boundary phase traces and derivatives, or an independently verified material flow across the seams. A mesh energy and sampled derivatives do not supply those continuum inequalities.
