# A direct curved-material Green problem and an explicit Poincaré bound on the actual hemisphere

The base for this calculation is the single 2048-angle, degree-five shoulder with all fourteen saved ambient maps. Both halves use the same reflected body. The new angular and radial grids refer to this one surface at every evaluation. Earlier positive prices computed on the 1024-angle, degree-three reconstruction have their own separate geometric input.

## A chart from the physical waist to the pole

Let \(x=2\pi s/P\). The flat waist, the short shoulder and the broad cap side use their original meridian parameters. At the outer polar seam solve for the regular material coordinate \(w_0(x)\) of the same world point on the undeformed cap, and differentiate the two horizontal equations to get \(w'_0\). The ambient maps act on both coordinate charts. The first polar annulus contracts \(w_0\) along its ray to radius .18. The second contracts from .18 to .07 and changes its angle from \(\arg w_0(x)\) to \(x\) by the interpolant \(10t^3-15t^4+6t^5\). At the inner cut use the exact native disk coordinate \(w=.07e^{-t+ix}\). The annular coordinates are regular wherever \(\partial_x\arg w_0>0\) and \(|w_0|>.18\) throughout. The program checks registration in position and in angular tangent, checks the angular derivative and checks the rank at the actual sampled sites. Continuous versions remain to be bounded over each interval. Piecewise transverse parameter speeds can differ at chart seams. Continuity of a scalar trace supplies the conforming energy space.

Only derivatives of the existing reciprocal-curvature position factor have been recalculated. On the short shoulder the old six-jet implementation used a periodic 32768-knot interpolant for the two derivatives of \(1/\kappa\). The new calculation differentiates the nominal logistic and polynomial curvature formulas themselves. It leaves all fourteen ambient maps and every input position fixed.

## The primal, period and stream

Write \(a=\sqrt{\det g}\), \(A=ag^{-1}\), and \(J(p,q)=(-q,p)\). The weak Green equation on the portion through the polar cut \(T=8\) is tested with continuous biquadratics vanishing on the waist and constant on the terminal circle. If \(v\) is its solution, extend it by \(v_T+t-T\) into the exact polar disk. The endpoint load is \(2\pi v_T\) when the same function is used as test. The independent period form is \(dx+dq\), with \(q=0\) at the terminal circle and periodic elsewhere, minimizing the Dirichlet energy for that period. Extend \(q=0\) along the tail. The two constructions give a conforming singular primal and a closed, degree-one angular form. They yield the Green gradient error estimator

\[
\delta^2=\int_{t\le T}(dv-JA(dx+dq))^\top A(dv-JA(dx+dq)).
\]

The tail integrand vanishes identically. Equivalently the integral is the sum of the two finite energies minus \(4\pi v_T\), by Stokes on the material annulus. A third scalar stream has zero waist trace, a free constant at the polar cut and constant extension. Its energy distances the normalized, round-weighted field used for the closed-sphere objective. The fourth test is the Neumann Riesz test with its polar constant normalized. The native values and an independent quadrature evaluate the actual curved-coordinate metric. An interval integral or another rigorous bound is still required to turn sampled values into a certificate.

## A computable Dirichlet constant on the same chart

For every waist-zero scalar \(f\), completing the square in the angular derivative gives \(df^\top A\,df\ge |f_t|^2/b\) with \(b=g_{tt}/a=A_{xx}\). Apply Cauchy–Schwarz from the waist to \(t\), then integrate first in \(t\) along the whole fixed angular label. This proves

\[
 \|f\|_{L^2(g)}^2\le C_*^2\|df\|_{L^2(g)}^2,
 \qquad
 C_*^2=\mathop{\rm ess\,sup}_{x}
 \int_0^\infty a(x,t)\left(\int_0^t b(x,s)\,ds\right)dt .
\]

The integrals concatenate the component coordinates and are invariant under monotone changes of their radial parameters with the angular label fixed. At a seam the primitives add. On the polar tail \(b=1\), while \(a\le a_T^2(1+3Ca_T^2)^2e^{-2(t-T)}\), \(a_T=.07e^{-T}\). Thus the contribution beyond \(T\) is bounded by \(a_T^2(1+3Ca_T^2)^2(B_T/2+1/4)\), \(B_T=\int_0^T b\). This supplies an explicit physical quantity for an upper bound in the complete closed-sphere residual estimate. A finite maximum over angular quadrature points alone does not bound the essential supremum.

The geometric requirements remain the continuous global tube and diameter on this same body, and the final common material metric through every phase. These four scalar fields test one static input. They do not establish the existence of a zero-defect member.
