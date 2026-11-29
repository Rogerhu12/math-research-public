# R880. A two-arc reach test on the actual R860 and R862 materials

R877 gives a necessary inequality for a closed embedded \(C^2\) isometric realization containing the complete marked Enneper disk of radius \(T=3/4\). Here the input is the material of R860, also used in R862 and R876. Its marked outer radius is the real lift of binary64 \(1.05\). The R858 application used the lift of binary64 \(1.02\). These circumferences differ even after any of the allowed central design changes, whose multipliers vanish on the outer collar. The strict R858 decision consequently requires a separate evaluation for each of the materials considered here.

### Material and signed latitude

Let \(t_0=\operatorname{fl}(.82)\). On the central interval use the registered true functions \(m_0>0,\ D_0>0\) from the R860 Bernstein construction. The radius polynomial is evaluated at the normalized primitive of \(m_0\). For design vectors \(a,b\) let \(A,B\) be their complete clamped Chebyshev log-designs from R860, as functions of the original \(t\). On this interval set
$$
  m=m_0e^A,\qquad D=D_0e^B,\qquad
  s(t)=\int_0^t m(x)\,dx,\qquad U=D_t/m .
$$
At a positively curved latitude, the necessary two-arc test from R877 uses \(V=DU\). The intrinsic sign and the physical values are obtained independently of any trial surface:
$$
 K=-{D_{tt}m-D_t m_t\over Dm^3},\quad
 D_{tt}=e^B[D_{0,tt}+2B_tD_{0,t}+(B_{tt}+B_t^2)D_0],
 \qquad m_t=e^A(m_{0,t}+A_t m_0).
$$
In particular the primitive used in the radius polynomial is fixed as \(m_0\) varies through its own representation. The physical arclength in the two-arc test uses the full multiplier \(e^A\).

Every tested radius is a true dyadic material label. On each integration cell, evaluate the range of the entire log-design polynomial \(A\) and multiply its exponential enclosure by the increment of the original exact Bernstein primitive of \(m_0\). Positivity of \(m_0\) gives both bounds for the integral. For the zero design the increments telescope directly. Named R862 stages keep their original coordinate vectors, signed checks and costs. If two design polynomials have identical rational coefficients (ignoring trailing exact zeros), the curvature and length tests concern the same material and may refer to the same stored arithmetic. R860's actual final vector of length 439 is read separately. Its final ten controls enter its own \(A,B\). Neither the R860 endpoint nor the three original R862 centers froze a material.

The only deep coefficient entering these central controls in addition to the genuine nine-scalar donor is the coefficient \(c\) normalizing the positive full tail. The actual collar defines \(c=60(M-I_{\rm end}-I_{\rm deep})/(C-d_0)\). Its paid strict positivity, the positive endpoint integral and the nonnegative deep integral imply \(0<c\le60M/(C-d_0)\). Substituting that interval in the existing R860 interval constructor encloses every true central control, including the occurrence of \(2c/(C-d_0)^2\) in the outer speed second derivative. This bound permits the present test without evaluating any original weighted moment, position column, spectrum or trial. A wide enclosure can leave a comparison undecided.

### Two prescribed stationary points

The hard outer circle alone supplies a diameter lower bound of \(2\,\operatorname{fl}(1.05)\). A stronger pair is available on the first bend of the prescribed stationary wall. Put \(r_0=\operatorname{fl}(\operatorname{fl}(1.05)+\operatorname{fl}(.001))\), \(a=\operatorname{fl}(.070)\). For \(0\le\theta\le\pi/2\) its radius is at least \(r_0+a\sin\theta\), since the remaining improper integral has nonnegative integrand. At \(\theta=\pi/2\) the antipodal points of the entire prescribed wall have diameter at least \(2(r_0+a)\).

The receiver also takes two actual stationary nodes from each retained R860 work and independent phase-zero mesh. For \(n\) angular labels and \(s\) subdivisions of the first turn choose the ring \(k=\lfloor 2s/3\rfloor\), and the two labels \(0,\lfloor n/2\rfloor\). Both indexed points must be in the same tagged stationary ring and belong to actual faces. Their archived Cartesian coordinates give an exact rational squared chord for the literal finite entity. For the continuous wall at these material labels, \(\theta=3\pi k/(4s)\), and the half angular chord is \(\sin(\Delta\phi/2)\). Using \(\cos x\ge1-x^2/2\), directed bounds for \(\pi\), and the two original binary angular labels bounds this second chord from below. A common lower bound is the minimum of the two independently certified chord lengths. A test based on the full analytic antipodal pair is also reported separately.

### Decisions and search use

Write \(f_j,p_j\) for R877 (2), \(0<h\le1\), \(a_0=2T/(1+T^2)\), and \(M\) for an upper bound on the greatest absolute principal curvature imposed by the required reach. The two possible normal signs at a connected positive-curvature latitude use opposite marked arcs of the entire hard disk. If
$$
K(t)>0,\quad Ms(t)+a_0h<\pi/2,\quad
2\sum_{j=1}^3(1-\cos jh)\,[f_j+s(t)p_j-Vp_j/j^2]
  > M\,[2s(t)^2+|V|s(t)h^2],
$$
then a closed embedded \(C^2\) isometric realization satisfying that reach is impossible for this specific material with these prescribed pieces. Only strict interval comparisons on the indicated signs give a rejection. The witness contains the material label, arc width, curvature interval, \(s,D,U,V\), the two upper budgets, the signed excess, and both possible fixed arc centers. A search over finitely many radii can find a rigorous counterexample because the necessary condition holds at every positive-curvature latitude. Exhausting the search without a strict witness leaves the material undecided.

The code distinguishes the requested relative reach \(0.03D_{\rm ref}\), using the published exact static pair as well as the common archived/continuous pairs, from the additional fixed-radius \(0.068\) test. A strict material rejection applies to every genuine isometric spatial realization of that material, including any angular or radial reparametrization. Changing a design coefficient changes \(m,D\) and requires recomputing this small test for the new material. A finite metric residual alone does not give derivative control of its intrinsic curvature. The receipt therefore preserves all original finite trials and supplies no universal residual floor for approximately isometric fields.

