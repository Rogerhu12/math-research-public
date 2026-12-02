# A finite analytic moving-frame restriction and how the physical search releases it

This calculation applies to a restriction of the native material ansatz. Actual material reparameterizations and physical deformations with additional nonanalytic or world-coordinate degrees of freedom are available.

Let a closed Frenet reference of period \(L\), unit torsion and signed curvature \(\kappa(s)\) have at least one material interval on which \(\kappa(s)=P(s)\) for a nonconstant ordinary polynomial in physical arclength. Every corrected cubic Hermite piece in the addressed true core is a polynomial in physical arclength. At least one is nonconstant: otherwise continuity would make \(\kappa\) globally constant, and the curve would advance along its fixed nonzero-pitch screw axis (or be a straight line), contradicting the verified closure.

Consider \(Y=\gamma+C T+A N+B_1 B\). Fix a transverse label \(v\) and suppose that the three relative coefficients and their needed \(s\)-derivatives are real analytic and \(L\)-periodic in \(s\). Finite trigonometric series, including a fixed trigonometric seed and any fixed transverse cutoff, have this property. In frame coordinates,
\[
 Y_s=S_0+\kappa R,\quad S_0=(1+C_s,A_s-B_1,(B_1)_s+A),\quad R=(-A,C,0).
\]
If the **native** Gram entry \(|Y_s|^2\) is constant on this entire material circle, then \(A=C=0\) on it. Indeed on the Hermite interval
\[
                       |S_0(s)+P(s)R(s)|^2=E(v).
\]
The left minus right is a real analytic function on the whole real line upon extending only the polynomial \(P\) by its usual polynomial formula. The other terms were assumed real analytic on that line. The identity theorem extends this auxiliary equality to all real \(s\). No extension of the actual \(\kappa\) past its polynomial interval is assumed. At each fixed \(s\), evaluate at \(s+nL\). The two vectors stay fixed by periodicity while \(|P(s+nL)|\to\infty\). This is possible only if \(R(s)=0\). The argument even dispenses with the constant-curvature plateau.

If this condition is imposed on every circle of a prospective smooth immersed closed torus, its image is everywhere locally parametrized by the original ruled surface \((s,u)\mapsto\gamma(s)+uB(s)\). Immersion requires \((B_1)_v\ne0\). This ruled surface has Gaussian curvature \(-1/(1+u^2)^2<0\) everywhere. The compact torus would have negative total curvature, contrary to Gauss–Bonnet. This proves a restriction of the chosen analytic relative-frame realized ansatz, not a rigidity statement for arbitrary closed carriers.

In the genuine longitudinal arclength coordinate the native \(E(v)\) requirement disappears. A related algebraic restriction can still arise if \(V=Y_v=(C_v,A_v,(B_1)_v)\) is also analytic in \(s\). Constancy on the leaf of the transverse normal speed \(h=|Y_v-(Y_v\cdot Y_s)Y_s/|Y_s|^2|\) leads to
\[
 (|V|^2-h^2)|S_0+zR|^2-[V\cdot(S_0+zR)]^2=0
\]
for every real \(z\), at each fixed \(s\). The same auxiliary analytic continuation and the infinitely many distinct \(z=P(s+nL)\) prove the polynomial identity. When \(S_0,R\) are linearly independent this requires \(V\perp S_0,R\): the restriction of the rank-at-most-one form \(w\mapsto(V\cdot w)^2\) to their two-plane cannot be a nonzero multiple of its rank-two Euclidean norm. This secondary observation does not rule out every reparameterized solution.

A physical triangulated skin with a verified material chart imposes none of the periodic real-analytic relative-frame identities. Direct world-coordinate perturbations and compactly supported \(C^2\) spline controls can preserve the full open core, its joint half-turn, and positive metric while varying shapes beyond this restriction. A physically self-intersecting seed still requires replacement before any such geometric optimization.
