# R2152. A signed radial integral of the Darboux defect controls the physical polar metric

**Proved for the fixed R2151 metric wherever the chosen height is a graph.** Let $g$ be that initial metric, $Z$ a trial height, and $\gamma=1-|dZ|_g^2>0$. Use a material polar disk starting at a regular pole, with coordinates $(r,q)$. It may include an adjoining shoulder annulus after a radial reparametrization matching both seam derivatives. Let $\widetilde g=g-dZ^2$, with coframe
$$
 \widetilde g=(a\,dr+b\,dq)^2+c^2\,dq^2,\qquad a,c>0 \quad(r>0).
$$
A prescribed height produces an actual position defined by one radial frame development and one radial position integration. Its entire angular derivative error is given by a signed moment. Consequently a uniformly small *first radial primitive* of the scalar Darboux residual controls all three physical metric components, even if the residual changes sign rapidly.

Set
$$
 \omega_r=(b_r-a_q)/c,\qquad \omega_q=(c_r+b\omega_r)/a,\qquad
 {\cal D}=\det(g^{-1}\nabla^2_g Z)-K_g\gamma .
$$
Choose an orientation-preserving linear Euclidean realization of $\widetilde g$ on the tangent plane at the pole. Let $\theta(0,q)$ be the angle of its image of the unit material radial direction, extend by $\theta_r=\omega_r$, and set $e=(\cos\theta,\sin\theta)$, $Je=(-\sin\theta,\cos\theta)$. Develop $Y_r=ae$ from a single horizontal pole position, and put $F=(Y,Z)$. For the angular discrepancy $A=Y_q-be-cJe$, one has the exact formula
$$
 A(r,q)=-\int_0^r a(s,q)Je(s,q)
    \left[\int_0^s {\cal D}(u,q)
    \frac{\sqrt{\det g(u,q)}}{\gamma(u,q)^{3/2}}\,du\right]ds .
$$
The densities in this identity use the ordinary $(r,q)$ coordinate determinant. Evaluation in the polar orthonormal reference frame includes its factor $r$.

Indeed Cartan's structure equations for the stated coframe give $\partial_r\omega_q-\partial_q\omega_r=-K_{\widetilde g}ac$. If $\beta=\theta_q-\omega_q$, then $\beta_r=K_{\widetilde g}ac$. At the pole the leading coframe comes from the same linear Euclidean realization as the initial angle; hence $\beta(0,q)=0$. Explicitly for a constant metric on the polar tangent plane with realization $L$, the angular derivative of $\arg L(\cos q,\sin q)$ is $\det L/|L(\cos q,\sin q)|^2$, the limiting value of $\omega_q$. Direct differentiation gives $A_r=a\beta Je$ because $b_r-c\omega_r=a_q$. Also $A(0,q)=0$. To evaluate the curvature, realize the spacelike graph of $Z$ in the product $(M,g)\times(\mathbb R,-dz^2)$. The tangential ambient curvature numerator is $K_g\det g$ and the contribution of its timelike normal to Gauss is $-\det(\nabla^2_g Z)/\gamma$. With $\det\widetilde g=\gamma\det g$ this gives $K_{\widetilde g}=-{\cal D}/\gamma^2$. Substitution proves the identity. The argument applies piecewise across matched seams with continuous connection and integrable curvature. A regular Cartesian pole has $b,c=O(r)$ and $a$ bounded. All integrations therefore converge at the origin.

Exactly $I_{rr}=g_{rr}$; moreover the changes of $I_{rq},I_{qq}$ are $ae\cdot A$ and $2(be+cJe)\cdot A+|A|^2$. Thus the full relative Gram error is at most $2\eta+\eta^2$ with $\eta=|A|\sqrt{g_{rr}/\det g}$. For example, it suffices to bound only the inner signed integral in absolute value by an envelope $b_1(s,q)$ and use $|A|\le\int_0^r a b_1\,ds$. For uniformly bounded defect and uniformly positive $\gamma$ in regular polar data, $A=O(r^3)$ and $\eta=O(r^2)$ at the pole. The construction fixes the radial Gram identically at every refinement of $Z$. The continuum estimate still requires its signed primitive to be bounded for the actual height used. A polar disk alone does not supply the remaining hemisphere shoulder.
