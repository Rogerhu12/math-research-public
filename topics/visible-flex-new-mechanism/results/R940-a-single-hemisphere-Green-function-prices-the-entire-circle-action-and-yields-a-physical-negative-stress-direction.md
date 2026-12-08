# A single hemispherical Green function tests the entire circle action

Let a compact oriented Riemannian disk \(D\) have a registered interior pole \(p\), and take an identical reflected disk on the other side of its geodesic equator. On an equatorial open collar the metric is exactly \(ds^2+dy^2\), with material \(s\) of period \(P\). The complete closed physical embedding and its rolling panel have separate geometric requirements. This argument tests the metric of the carrier.

Normalize \(u|_{\partial D}=0\) and \(-\Delta_g u=2\pi\delta_p\) in the weak sense with respect to area. Disk uniformization taking \(p\) to zero gives \(u=-\log|z|\). Thus all finite positive levels are simple closed regular curves. If \(L(t)\) is their length and \(A(t)=|\{u>t\}|_g\), the flux and coarea identities give
\[
 \oint_{u=t}|\nabla u|\,ds=2\pi,\qquad -A'(t)=\oint_{u=t}|\nabla u|^{-1}\,ds.
\]
Consequently
\[
 J(g)=2\pi |D|_g-\int_0^\infty L(t)^2\,dt
     =\int_0^\infty[2\pi(-A'(t))-L(t)^2]\,dt\ge0.
\]
Equality is equivalent to \(|\nabla u|\) constant along every level. A harmonic conjugate \(v\bmod 2\pi\) then gives \(g=|\nabla u|^{-2}(du^2+dv^2)\) with coefficient depending only on \(u\). The boundary limit and the curl-free conjugate determine \(v=\pm 2\pi s/P+\mathrm{constant}\) on the equator. By reflection the two rotations fit, with lower angle conjugated where necessary. Conversely a metric with this circle action gives the same Green function by uniqueness, hence \(J=0\). This criterion tests both the conformal registration and the actual area density of a complete hemisphere. On a finite partition, replacing \(\int L^2\) on each cell by \((\int L)^2/\Delta t\) gives an upper bound on \(J\) that decreases under nested refinement if the integrals are exact. The uncomputed positive-defect tail beyond \(t=T\) is bounded by \(2\pi A(T)\).

## A physical stress with one more real Dirichlet solve

Let \(T\) be the unit tangent of a Green level, \(U=\nabla u/|\nabla u|\) and \(h=\dot g\) a smooth variation supported away from pole and boundary. Take zero boundary values for the real adjoint \(a\), with
\[
 \int \langle\nabla a,\nabla v\rangle\,dA
     =2\int L(u)\operatorname{div}(U)v\,dA .
\]
The right side is locally bounded near the pole in a smooth isothermal chart since \(L(u)=O(e^{-u})\). Differentiating the coarea representation, the two terms containing \(L'(u)\) cancel after integrating \(L(u)U\cdot\nabla\dot u\) by parts. Differentiating the Green equation with its fixed point source then yields
\[
 DJ(h)=\int_D\left[
  (\pi-\tfrac12\langle\nabla u,\nabla a\rangle)\operatorname{tr}_g h
 -L(u)|\nabla u|\,h(T,T)+h(\nabla u,\nabla a)\right]\,dA .
\]
The trace of this stress equals \(2\pi-L(u)|\nabla u|\), whose arclength integral over each level is exactly zero. If any full level contained in the interior of the freely variable material has nonconstant \(|\nabla u|\), the stress has a strictly negative eigenvalue on a small freely variable open patch. It can be tested by a smooth compactly supported covector direction in a coordinate patch. Disjoint copies under a finite symmetry group preserve the sign by covariance.

The following local nonminimality statement assumes a smooth underlying metric and immersion, smooth on the supported patch, with a smooth unperturbed pole and strict room in every geometric constraint affected by this patch. It also holds with the same local estimates and a \(C^{1,1}\) background metric away from the pole. Write \(f_n=\eta\cos(n\xi\cdot x)/n\) with a compact bump in the negative patch. For \(F_\epsilon=F+\epsilon f_n N\) the first-order metric is \(h_n=-2 f_nII\). Its high-frequency differential does not enter at first order. The true second-order coefficient in the metric is \(df_n\otimes df_n+f_n^2\,dN\cdot dN\). The paired second variation of the physical energy contains \(2DJ(df_n\otimes df_n)\), tending to \(\int \eta^2 S(\xi,\xi)dA<0\); the second term with \(f_n^2\) tends to zero.

Here is the control on the other second-variation term. Fix \(0<\alpha<1/2\). For straight metric variation \(g+\epsilon h\) supported away from boundary and pole, the fixed-source divergence equation and Schauder estimates give \(\|\dot u\|_{C^{1,\alpha}}\le C\|h\|_{C^\alpha}\), \(\|\dot u\|_{C^{2,\alpha}}\le C\|h\|_{C^{1,\alpha}}\), and \(\|\ddot u\|_{C^{1,\alpha}}\le C\|h\|_{C^\alpha}^2\). The logarithmic singularity is fixed on a neighborhood of the pole and cancels from both derivatives. On a compact regular level cylinder use the unperturbed coordinates \((u,v)\), and write a varied level as \(u=r_\epsilon(t,v)\). At zero \(r=t,\ \dot r=-\dot u,\ \ddot r=-\ddot u+2\dot u\,\partial_u\dot u\). Differentiating its length twice uses \(\dot r,\partial_v\dot r,\ddot r,\partial_v\ddot r\); the only second derivative of \(\dot u\) is multiplied by \(\dot u\). A differentiated \(h\) is likewise multiplied by \(\dot r\). Thus the bound for the metric Hessian on this cylinder is
\[
 C\big(\|h\|_{C^\alpha}^2+\|h\|_{C^\alpha}\|h\|_{C^{1,\alpha}}\big).
\]
In the unperturbed pole chart \(z=e^{-u+iv}\), the Green variations are smooth harmonic functions on a fixed smaller disk. Their angular and logarithmic radial derivatives are uniformly controlled there by the interior estimates; the circumference and its derivatives carry the factor \(e^{-t}\), giving an integrable \(Ce^{-2t}\) weight for the squared lengths. The boundary annulus is regular with Dirichlet boundary. The same global estimate follows. For \(h_n\) the two norms above have orders \(n^{\alpha-1}\) and \(n^\alpha\), so \(D^2J(h_n,h_n)=o(1)\). For each sufficiently large fixed \(n\), one of the two true physical signs strictly decreases \(J\) for sufficiently small amplitude. For lower immersion regularity one must justify the same stress/Hessian estimates and genuine \(C^2\) admissible variations separately. All global tube, diameter, embedding and hard-collar conditions must remain feasible for both signs.

This argument gives a descent condition. It does not furnish a positive uniform size of decrease, room for a high-frequency step along a minimizing sequence, attainment of the infimum, regularity of a weak limit, or access to every defective level when only part of the hemisphere is variable. A sequence can approach an active global geometric constraint. These are outstanding requirements for an exact thick smooth circle-action carrier.

## An actual entire mixed-curvature hemisphere

The complete rounded sphere with the original material waist, a true negative-curvature strip, reach at least .89 and initial diameter below 8.856 is defined in the preceding [complete geometric construction](R940-the-unchanged-moving-panel-waist-has-an-explicit-complete-mixed-curvature-cartesian-disk-carrier-of-reach-089-and-diameter-below-8856.md). Native run 47966164190, job 147140416373, solves one real Dirichlet problem on each of three independently discretized curved hemispheres. Source blob c6111e3f96bf944dbfdb037a2f0e5ea1e4c273f2 evaluates the actual metric on the circular strips and on a full planar cap. Artifact 16125996204 has 4808058 bytes and SHA-256 d3691951f9489303aed4ff608a9ab906201045f628535a11f7c6d00e4f69541a.

| Unknown vertices | Positive level quadrature | Direct area-minus-length quadrature | Maximum level flux error, .1 to 3 |
|---:|---:|---:|---:|
| 22237 | 43.7084617 | 43.525729 | .1513 |
| 81038 | 43.6213559 | 43.573168 | .06619 |
| 177378 | 43.6067929 | 43.579081 | .03850 |

The finest numerical hemisphere area is 50.981082327 and its outer flux is 6.283185307180348. At middle-grid level .65664346 the circumference is 12.59446, the flux is 6.28240465, and the range of the level speed is approximately [.33858,.67003]. The corresponding stress trace takes both signs, with minimum −2.15543. The three computations are finite Green/coarea diagnostics. They do not certify continuous stresses or prove the existence of a zero-defect cap.