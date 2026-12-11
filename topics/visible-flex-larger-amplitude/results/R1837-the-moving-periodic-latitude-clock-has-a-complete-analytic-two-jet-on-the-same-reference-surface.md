# R1837 The moving periodic latitude clock has a complete analytic two-jet on the same reference surface

## Scope

The reference-preserving latitude construction changes material coordinates on one prescribed physical shoulder. Its clock was previously evaluated independently on neighbouring transverse rows. This record differentiates the same finite clock and the same physical reference through order two.

The identities apply to the high reference of R1833 and to other regular periodic reference families. They introduce no new physical input, amplitude or metric. They do not assert that the outstanding common-metric or reach constraints have been solved.

## The sampled arclength and its transverse derivatives

Let y be the transverse material coordinate. At fixed periodic angle nodes, interpolate the reference positions by a periodic cubic spline C(y,q). The nodes in q are fixed. Consequently C_y and C_yy are the periodic cubic interpolants of the actual position derivatives.

Write

\[
 V=C_q,\qquad a=|V|,
\]
\[
 a_y=\frac{V\cdot V_y}{a},
 \qquad
 a_{yy}=\frac{|V_y|^2+V\cdot V_{yy}-a_y^2}{a}.
\]

These formulas require a positive speed on the interpolation domain. This is an explicit regularity condition.

Let A_i(y) be the cumulative sampled integral of a up to a fixed dense angle node q_i. The fixed composite Simpson operator used by the source is linear in the speed values. Therefore its exact y derivatives are obtained by applying the same operator to a_y and a_yy. With T=A_n, define the normalized arclength nodes

\[
 \alpha_i=2\pi A_i/T.
\]

Their derivatives are

\[
 (\alpha_i)_y
 =2\pi\left(\frac{(A_i)_y}{T}
                 -\frac{A_iT_y}{T^2}\right),
\]
\[
 (\alpha_i)_{yy}
 =2\pi\left(
 \frac{(A_i)_{yy}}T
 -\frac{2(A_i)_yT_y+A_iT_{yy}}{T^2}
 +\frac{2A_iT_y^2}{T^3}\right).
\]

The quadrature rule and all of its nodes remain fixed. These expressions differentiate its actual finite definition.

## The periodic inverse spline

The inverse lift in the existing source is q plus the periodic cubic spline s(y,q) through the moving nodes

\[
 (\alpha_i,f_i),\qquad f_i=q_i-\alpha_i.
\]

Use cyclic indices with alpha_n=alpha_0+2pi and f_n=f_0. Put

\[
 h_i=\alpha_{i+1}-\alpha_i,\qquad
 d_i=(f_{i+1}-f_i)/h_i.
\]

The nodal second derivatives m_i solve the cyclic system

\[
 h_{i-1}m_{i-1}+2(h_{i-1}+h_i)m_i+h_i m_{i+1}
 =6(d_i-d_{i-1}).
\]

Every h_i is positive. The symmetric cyclic matrix is strictly diagonally dominant and positive definite. One factorization therefore supports the value and both transverse derivative solves.

Write this system as M m=b. Its differentiated equations are

\[
 M m_y=b_y-M_y m,
\]
\[
 M m_{yy}=b_{yy}-M_{yy}m-2M_y m_y.
\]

All matrix entries are linear combinations of the h_i. The right-hand side derivatives follow from

\[
 (d_i)_y
 =\frac{(f_{i+1}-f_i)_y-d_i(h_i)_y}{h_i},
\]
\[
 (d_i)_{yy}
 =\frac{(f_{i+1}-f_i)_{yy}
           -2(d_i)_y(h_i)_y-d_i(h_i)_{yy}}{h_i}.
\]

No difference quotient of two separate inverse-spline constructions is needed.

On the interval beginning at alpha_i, write xi=q-alpha_i and

\[
 s=f_i+B_i\xi+C_i\xi^2+D_i\xi^3,
\]
\[
 B_i=d_i-\frac{h_i}{6}(2m_i+m_{i+1}),\qquad
 C_i=m_i/2,\qquad
 D_i=\frac{m_{i+1}-m_i}{6h_i}.
\]

Denote this coefficient polynomial by P_i(y,xi). Ordinary differentiation of these explicit coefficients gives

\[
 s_y=(P_i)_y-(\alpha_i)_y(P_i)_\xi,
\]
\[
 s_{yy}=(P_i)_{yy}
 -2(\alpha_i)_y(P_i)_{y\xi}
 -(\alpha_i)_{yy}(P_i)_\xi
 +(\alpha_i)_y^2(P_i)_{\xi\xi},
\]
\[
 s_{yq}=(P_i)_{y\xi}
             -(\alpha_i)_y(P_i)_{\xi\xi},
 \qquad
 s_q=(P_i)_\xi,\qquad
 s_{qq}=(P_i)_{\xi\xi}.
\]

These identities include the motion of the interval origin. Omitting that motion would change the transverse derivative.

The two sides of each moving knot agree through total order two. Indeed, differentiating continuity of s and s_q along the moving knot gives continuity of s_y and s_yq. Differentiating continuity of s twice gives continuity of s_yy because the jumps of s_q, s_qq and s_yq already vanish. Hence the construction is jointly C2 wherever the reference data are C2 and the nodes remain distinct.

## The boundary-preserving angular lift

Let b(y) be the fixed gate used by the latitude source. It and its first two derivatives vanish at each hard mouth. The actual angular lift is

\[
 Q(y,q)=q+b(y)s(y,q).
\]

Its complete derivatives are

\[
 Q_y=b's+bs_y,\qquad
 Q_q=1+bs_q,
\]
\[
 Q_{yy}=b''s+2b's_y+bs_{yy},
\]
\[
 Q_{yq}=b's_q+bs_{yq},\qquad
 Q_{qq}=bs_{qq}.
\]

At a fixed y, Q_q is a piecewise quadratic polynomial. Its minimum is found from the two interval endpoints and its interior critical point when present. This recovers the exact finite-spline monotonicity check already used by the source.

A uniform material-coordinate certificate also requires this minimum to stay positive for every y and time. A list of successful sampled checks is not a proof of that uniform statement.

## The physical position two-jet

Let R(y,Q) denote the actual registered shoulder before the latitude clock. Its spatial derivatives can be obtained from the actual world jet, the implicit hard-port inverse, and the transverse world map. The true belt derivatives through order four needed by the port data are recorded in R1821.

For F(y,q)=R(y,Q(y,q)), the complete material two-jet is

\[
 F_y=R_y+R_QQ_y,\qquad
 F_q=R_QQ_q,
\]
\[
 F_{yy}=R_{yy}+2R_{yQ}Q_y+R_{QQ}Q_y^2+R_QQ_{yy},
\]
\[
 F_{yq}=(R_{yQ}+R_{QQ}Q_y)Q_q+R_QQ_{yq},
\]
\[
 F_{qq}=R_{QQ}Q_q^2+R_QQ_{qq}.
\]

Here R_Q denotes the first derivative and R_QQ the second derivative. Each right-hand side is evaluated at the same physical point (y,Q(y,q)).

The hard two-jets survive because the gate has zero two-jet at the mouths. These formulas retain the mixed material row throughout the free annulus.

## The median primitive requires no third spatial derivative

The finite reconstruction obtains its angular tangent data by differentiating the discrete Fourier interpolant of the reference positions. Let D_q be this fixed linear Fourier operator. Then

\[
 v=D_qF,\qquad v_y=D_qF_y,\qquad v_{yy}=D_qF_{yy}.
\]

Thus the reconstruction's transverse two-jet needs only the position two-jet already obtained above. It does not require a third derivative of the physical shoulder.

The mean speed and its two derivatives follow from the same norm identities used earlier. The geometric median equation for the unit tangent can then be differentiated twice through its positive definite derivative matrix. The existing median_fields implementation performs these solves. The Fourier primitive and the pose formulas are linear or smooth operations on those two-jets.

For literal finite Fourier differentiation, the derivative of the primitive is the unit-tangent sample minus its discrete mean. Retaining that mean subtraction avoids silently replacing the finite primitive by an exact-closure idealization. The median closure residual is reported separately.

The reference-preserving position and its derivatives are finally

\[
 F_{\rm actual}+F_{\rm reconstruction}(x)
                     -F_{\rm reconstruction}(0),
\]

with the same subtraction applied through order two. Hence the zero state retains the exact physical reference, and the perturbation keeps the true mouth jets.

## Consequence and limitations

The finite latitude construction has a complete analytic material two-jet under explicit open regularity conditions. This removes the need for finite differences across the moving inverse clock. It also separates the numerical accuracy of the hard implicit inverse, the median solve and the Fourier quadrature from the physical definition of the input.

## Native same-position audit

The independent native audit completed all twelve prescribed rows on the actual four-turn belt. It used t equal to 0, .5 and 1, and transverse coordinates u equal to .015, .31, 1.1 and 1.985, with original belt Y=u-1. The two near-mouth rows exercise the nonconstant gate. Each row uses 512 seed intervals, 2,048 dense Simpson intervals and 257 shifted query angles.

The maximum discrepancy with the literal independent periodic lift is below 8.89e-16. The corresponding physical position discrepancy is below 7.33e-15. Every queried lift has minimum angular derivative above .999932, and the largest residual in the three cyclic solves is below 1.12e-16.

The audit also differentiates the literal position function independently at four step sizes. At step 1.25e-5, the absolute discrepancies over all twelve rows are bounded by the following rounded-up values.

| Component | Maximum discrepancy |
|---|---|
| F_y | 1.48e-9 |
| F_q | 5.19e-10 |
| F_yy | 5.75e-4 |
| F_yq | 2.75e-5 |
| F_qq | 7.66e-5 |

These checks exhibit the expected sensitivity to crossing an angular transition and to subtraction error in second differences. At t=1 and u=.31 the independent mixed-derivative discrepancy decreases from .613689 at step .0002 to .102471 at .00005 and .00002398 at .0000125. It increases again to .00032150 at .000003125. The analytic expression itself contains no finite-difference step.

This is an audit on a known exact physical belt. It does not evaluate any free shoulder coefficients or consume the latitude optimization budget. The complete free-shoulder application requires its own same-position comparison.

The successful native trigger is 543bb5e3959df8649f0d356f699404d63cac7799, run 48744726866, job 149845377911. Artifact 16500692596, spatial-analytic-clock-105, has 432,002 bytes and ZIP SHA256 561e2e1f68d7182539435b1ecf8993fd24a6b378264ccae21c8d1d2b2de8f22b. It contains all twelve clock and position two-jet arrays, all stepwise comparisons and the exact Python sources. The first launcher at run 48744566174 stopped at C++ compilation before any Python calculation. Only its outer source-literal delimiter was changed.

The immutable source manifest notes/r1837-native-sources.json is read by scripts/r1813/restore_cpp_workflow_sources.py. The included source restorer verifies the two original physical producers by Git blob SHA. The native pull read main 55deeac4383c580a1c1e40e62cead0c1d49b9b23 at 2026-12-11T08:25:47Z, with all three governing README blobs unchanged.

The common-metric equations, the uniform positive-coordinate margin and the full closed reach estimate remain substantive requirements.
