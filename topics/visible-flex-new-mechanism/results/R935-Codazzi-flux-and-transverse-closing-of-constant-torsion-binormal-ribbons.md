# A conserved flux for closing a constant-torsion binormal ribbon

An isometric circle action on a closed carrier imposes a global compatibility condition on every orbit. The constant-torsion ribbons used in the orbit scan have nonzero flux. An embedding that preserves their intrinsic circle action can therefore extend across nonseparating orbits only. This leaves a transverse period problem on a torus. The calculation applies to \(C^2\) embeddings, independently of the sampled material and reach bounds.

## A periodic annulus

Let \(s\in\mathbb R/P\mathbb Z\), with fixed period \(P>0\), and let \(u\) measure signed distance along geodesics orthogonal to the orbits of the action \(s\mapsto s+\alpha\). Write the first fundamental form on a regular interval as
\[
g=du^2+a(u)^2\,ds^2,\qquad a(u)>0 .
\]
Thus the circumference of the orbit at \(u\) is \(P a(u)\). These coordinates exist on regular subannuli of a circle-invariant metric by taking the circle translates of a unit-speed orthogonal geodesic. The global transverse coordinate on a torus may have a shift in \(s\) after one circuit.

Let \(F\) be a \(C^2\) immersion of this annulus, with a continuous choice of unit normal \(n\). The normal is \(C^1\). Define \(M=\langle F_{su},n\rangle\) and \(N=\langle F_{uu},n\rangle\). The following number is independent of \(u\):
\[
J(u)=\int_0^P a(u)M(s,u)\,ds
     =\int_{\{u=\mathrm{const}\}}\mathrm{II}(\partial_s,\partial_u)\,d\ell .
\]

Indeed, the weak derivative identity
\[
\partial_u M-\partial_s N
=\langle F_{su},\partial_u n\rangle-\langle F_{uu},\partial_s n\rangle
\]
follows by integrating against a smooth test function \(\varphi\). The terms involving the third derivatives cancel because \(\partial_u F_{su}=\partial_s F_{uu}\) in distributions. These first derivatives of continuous functions act on compactly supported \(C^1\) functions by integration by parts. They can be tested against \(n\varphi\), by density in the \(C^1\) norm. The metric gives
\[
F_{su}=(a'/a)F_s+Mn,\qquad F_{uu}=Nn,\qquad
\langle F_s,\partial_u n\rangle=-M .
\]
Consequently \(\partial_u(aM)=a\partial_sN\) in distributions. Integrating round one period in \(s\) gives \(J'=0\) in distributions. The continuity of \(aM\) gives the asserted equality at every regular orbit. This derivation only needs \(a\in C^1\).

## Value on the binormal ribbon

Let \(\gamma\) be a closed unit-speed space curve of length \(L\) with a periodic positively oriented orthonormal frame \(T,N_0,B\) satisfying
\[
\gamma'=T,\qquad T'=\kappa N_0,\qquad
N_0'=-\kappa T+\tau B,\qquad B'=-\tau N_0 ,
\]
where \(\tau\ne0\) is constant and \(\kappa\) may be signed or zero. The periodic frame formulation includes inflections without invoking a singular Frenet frame. On \(X(s,u)=\gamma(s)+uB(s)\), take \(P=L\). Then
\[
X_u=B,\quad X_s=T-\tau uN_0,\quad
a(u)=\sqrt{1+\tau^2u^2},\quad
n=(N_0+\tau uT)/a.
\]
It follows that \(M=-\tau/a\) and \(J=-\tau L\). This value is independent of the ribbon width and of the choice of the curvature function \(\kappa(s)\). Reversing the surface normal changes its sign.

## Consequences for an extension

1. **A smooth pole has zero flux.** If the orbits collapse to a fixed point, \(a\to0\). Bounded second fundamental form gives \(|M|\le a\|\mathrm{II}\|_{\mathrm{op}}\) and
   \[
   |J|\le Pa^2\sup_{\{u=\mathrm{const}\}}\|\mathrm{II}\|_{\mathrm{op}}\longrightarrow0 .
   \]
   Thus no \(C^2\) pole can close this ribbon through a circle-invariant metric with the stated longitudinal action. The argument permits any signs and any sign changes of Gaussian curvature along the extension.

2. **A collar that is a surface of revolution has zero flux for its axial action.** On a regular collar write \(F(s,u)=(r(u)\cos(\omega s),r(u)\sin(\omega s),z(u))\) with \(u\) meridional arclength. Then \(F_{su}=(r'/r)F_s\), so \(M=0\). A constant-torsion ribbon cannot join any complete such collar while preserving that action. Even a single entire regular orbit with \(M=0\) is enough to contradict its flux.

3. **Match generators, transverse directions, and normals before gluing.** Along two ends, identify the same period and the same primitive action generator \(W=\partial_s\). Choose a global surface normal and transport a common transverse unit vector \(\nu\) across the seam. The integrals of \(\mathrm{II}(W,\nu)\,d\ell\) on the two sides then agree as signed numbers. Reversing \(W\), \(\nu\), or the surface normal changes the sign once per reversal. If both pieces use their own outward transverse conormals, these conormals face opposite ways and their outward fluxes sum to zero. An angular shift of the origin does not affect the integral. Changing a generator's speed rescales the flux, so the orbit parameter must be normalized consistently. Equality of this number is only one necessary matching condition.

4. **A separating orbit has zero flux.** More intrinsically, let \(h=\mathrm{II}\) on a closed oriented \(C^2\) immersion with smooth fixed metric and a global Killing field \(W\). Set \(T=h-(\operatorname{tr}_g h)g\). Contracted weak Codazzi gives \(\operatorname{div}T=0\), and symmetry of \(T\) with the Killing equation gives \(\operatorname{div}(T(W,\cdot)^\sharp)=0\). Weak Codazzi follows locally from the same mixed-derivative computation above with the general metric connection. On the boundary of an orbit-bounded region, \(W\perp\nu\), so the flux of this continuous divergence-free vector field is precisely \(\int h(W,\nu)\,d\ell\). It vanishes on a separating orbit by the divergence theorem. Equivalently, test the weak equation against cutoffs converging to the indicator of the enclosed region in a tubular neighborhood of the smooth orbit. Continuity gives the same boundary integral in the limit.

Every orbit circle on a sphere separates. On a connected closed orientable surface a nontrivial effective isometric circle action with no fixed points gives a torus. For completeness, an orientation-preserving isometry that fixes a regular point and preserves the nonzero tangent vector \(W\) has identity derivative there and hence is the identity. Thus the effective action is free. Its orbit space is a compact connected one-manifold without boundary, hence a circle. A principal circle bundle over a circle is trivial since it admits a section, obtained by lifting the base interval and correcting the endpoint rotation along that interval. If the action has a fixed point instead, the quotient is a compact interval with endpoint fixed points, and the pole calculation forces zero flux. Therefore the nonzero-flux ribbon can only occur in the torus case of this closure strategy. One still needs a transverse return with matching position, tangent plane, and second fundamental form, global embeddedness, and the diameter and reach bounds for the entire closed surface.

The identity \( |J|\le Pa(u)^2\sup \|\mathrm{II}\|_{\mathrm{op}} \) also quantifies how narrow a possible return orbit could be. For the arclength-normalized binormal ribbon, a closed extension of reach at least \(\rho\) would satisfy \(a(u)^2\ge|\tau|\rho\) on every orbit because each absolute principal curvature is at most \(1/\rho\).
