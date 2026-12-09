# A real cap's rim-normal geodesic spacing and its response to physical shape changes

Consider a regular $C^3$ patch (or finitely piecewise smooth $C^{2,1}$ patch along transverse crossings). Launch inward unit-speed geodesics from the physical rim, labelled by initial rim arclength $l$. Up to the first failure of regular normal coordinates, their metric has the form $dt^2+J(t,l)^2dl^2$, $J_{tt}+KJ=0$, $J(0,l)=1$, $J_t(0,l)=-k_g(l)$. A positive rotational cap in this same rim/arclength registration has $J$ independent of $l$ until the central collapse. This observation does not by itself imply a small-distortion obstruction under arbitrary changes of the metric or free registrations.

On a geodesic write $T=F_*\partial_t$, $W=N\times T$ with $W(0)$ pointing in the positive rim direction. Let $V$ be a smooth physical variation with zero two-jet on the rim. Differentiating the trajectories in material coordinates gives a Jacobi field $Y=yT+zW$. If $B_V(U,V_0)$ denotes the covariant Hessian of the vector-valued physical displacement, the response at fixed true arclength obeys
$$
y'=-\langle dV(T),T\rangle,\qquad
z''+Kz=-\langle B_V(T,T),W\rangle-\mathrm{II}(T,T)\langle N,dV(W)\rangle.
$$
Here $y(0)=z(0)=z'(0)=0$. In $dV$ and $B_V$, tangent vectors denote their preimages on the material surface. Indeed $\dot g(U,V_0)=\langle dV(U),dF(V_0)\rangle+\langle dF(U),dV(V_0)\rangle$. The perpendicular connection variation is $(\nabla_T\dot g)(T,W)-\tfrac12(\nabla_W\dot g)(T,T)$. Expanding this expression cancels the mixed Hessian terms, leaving precisely the two terms on the right above with opposite sign. The parallel component follows from the unit-speed constraint in the varied metric.

Because $\nabla_W T=(J_t/J)W$ and $\nabla_WW=-(J_t/J)T$, the full spacing derivative at a common traveled arclength is
$$
\delta\log J=\langle dV(W),W\rangle+\frac{\partial_l z+J_t y}{J}.
$$
This formula uses world position and its first two spatial jets, the corresponding jets of each physical column, and one angular derivative of the already transported scalar $z$. It avoids differentiating the physical Gaussian curvature along displaced rays. Subtracting the angular mean removes a freely chosen common radial profile at every depth. Actual new shapes must still be tested for the full three Gram entries, the real pole, both curvatures and all contact inequalities.

The implementation starts from the returned complete static corrected cap with its finite-width polynomial bicollar. It integrates the genuine Christoffel equations, Gaussian curvature and variation loads, saving the last common regular level if the inward native-radius graph becomes badly conditioned or the Jacobi gap reaches its threshold. Finite angular/radial rays are a numerical shape test. The physically distinct analytic microcollar installation has its own [six-jet receipt](R940-the-actual-seventy-fifth-cap-and-its-complete-negative-shoulder-survive-replacing-their-frozen-circle-jet.md). The full candidate and its source coefficients need independent price on whichever physical world is ultimately frozen.
