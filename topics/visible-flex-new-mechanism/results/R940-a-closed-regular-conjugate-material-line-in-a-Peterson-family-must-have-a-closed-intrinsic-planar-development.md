# A closed regular conjugate material line in a Peterson family must have a closed intrinsic planar development

This gives a global test on a single closed material line. It applies to the declared common conjugate coordinates of a family, through the regular regions specified below. The one-parameter deformations with a common conjugate system are classical. A modern primary account of the Peterson setting and references to Peterson and Bianchi are in I. I. Dincă, *Peterson's Deformations of Higher Dimensional Quadrics*, SIGMA 6 (2010), 006, introduction, [DOI](https://doi.org/10.3842/SIGMA.2010.006). The application here concerns the current macroscopic mixed-curvature translation disk and its curved return.

## Local normalization and its scope

Fix real conjugate coordinates \(u,v\), a common metric \(g\), and reference second form \(L\,du^2+N\,dv^2\). On a simply connected nondegenerate patch with \(LN\ne0\), any nearby oriented common-conjugate realization has \(L_c=L\sqrt\rho,\ N_c=N/\sqrt\rho\) by Gauss. Write \(a=\Gamma^2_{11}N/L,\ b=\Gamma^1_{22}L/N\). Subtracting the two Codazzi equations gives
\[
 \rho_v=2a(\rho-1),\qquad \rho_u=2b\rho(\rho-1).
\]
On a changing patch \(T=1/(\rho-1)\) satisfies \(T_v=-2aT,\ T_u=-2b(T+1)\). Comparing mixed derivatives at a continuum of values gives \(a_u=b_v=-2ab\). Integrate \((\log|H|)_v=2a,\ (\log|H|)_u=2b\). This is compatible and \(H_{uv}=0\). Choose \(H=P(u)+Q(v)\) of fixed strict sign locally. The complete scalar solution is
\[
 \rho_c={c+Q(v)\over c-P(u)},\qquad c=\infty\ \hbox{at the reference}.
\]
Common affine changes of the spectral variables give equivalent conventions. In this statement a continued chart at parabolic points is required to satisfy the displayed identities by continuity or by direct verification. The division by \(L,N\) alone supplies no continuation there.

The nonsingular identities \(\Gamma^2_{11}N=aL,\ \Gamma^1_{22}L=bN\) and the reference Codazzi equations give
\[
 \partial_v(L\sqrt{|H|})=\Gamma^1_{12}L\sqrt{|H|},\qquad
 \partial_u(N\sqrt{|H|})=\Gamma^2_{12}N\sqrt{|H|}.
\]
Thus a nonzero initial \(L\) cannot vanish along its \(v\)-line while \(H\) remains separated from zero and the coordinate coefficients remain regular. If \(H\to0\) after a finite regular continuation with integrable connection along that line, the same formula forces \(|L|\) to grow as \(|H|^{-1/2}\). The result with \(u,N\) is identical with the coordinates interchanged. A junction at \(H=0\) requires real control of these amplitudes or a different coordinate system.

## A single closed leaf

Suppose \(u=u_0\) is a closed regular \(v\)-line with periodic material frame and coefficients. Let \(P_0=P(u_0)\). Assume the spectral description above holds along the complete leaf, \(P_0+Q(v)\) has one strict sign on it, and the real three-dimensional moving frame and its marked position return to their initial values around this same line for every parameter in an open physical interval containing or connected to the reference. Smoothness in space sufficient to define the frame ODE and continuity of its coefficients along the leaf suffice. Real analyticity of the surface in its spatial variables is unnecessary.

Then parallel development of this loop in its tangent plane returns both its initial tangent frame and its position. In particular its Levi-Civita holonomy is the identity and \(\int |k_g|\,ds\ge 2\pi\).

Indeed choose a periodic orthonormal frame of the material tangent bundle restricted to the loop. The Euclidean frame and position equations along the loop have intrinsic coefficients from \(g\), and the only extrinsic entries are evaluations of
\[
 {\rm II}_c(\partial_v,\cdot)=N(v)\sqrt{ {c-P_0\over c+Q(v)}}\,dv.
\]
In particular \(L_c\), which could blow up transversely, does not enter this ODE. Its Euclidean group period is real analytic on the connected admissible arc of the real projective \(c\)-line containing \(\infty\). Use \(1/c\) as a coordinate there. This follows, for example, by the uniformly convergent integral series for a linear system on a compact loop, after complex extension on a sufficiently small neighborhood of each interior parameter. Since the actual period is the identity on an open interval, it is the identity on this entire arc.

The endpoint \(c=P_0\) can be approached on that arc from below if \(P_0<\min_v(-Q)\), and from above if \(P_0>\max_v(-Q)\). The displayed coefficient tends uniformly to zero. The limiting rotation and translation are still the identity by continuous dependence of this one-dimensional system. Now the surface normal in the developed equations is constant. Tangent transport and position integrate in a single Euclidean plane and give exactly the intrinsic planar development of the original material curve. Its total absolute curvature is the intrinsic \(\int|k_g|\,ds\). Fenchel's inequality for a regular closed plane curve gives the stated bound. The same argument applies to \(v=v_0\), with the limit \(c=-Q(v_0)\) killing \(L_c\).

The calculation needs spectral admissibility only *on the one loop*. Other leaves can become singular at earlier parameters. No closed immersion away from the loop is used at the auxiliary endpoint. On an annulus foliated by such closed material lines, the intrinsic curvature integral on the annular region between any two leaves is zero. Indeed the \(SO(2)\) connection holonomy around the two boundary curves is trivial. The integral on the annulus is consequently an integer multiple of \(2\pi\), continuous under variation of one boundary and zero for the degenerate annulus. This gives a test for regions combining positive and negative Gaussian curvature as well as for one-sign belts.

## Actual donor and the length-1.08 return

Use the material \(x,y\), slopes \(p(x),q(y)\) and the marked phase \(\lambda\) from [the disk construction](R940-a-finitely-bending-thick-translation-disk-has-a-complete-flat-outer-annulus-and-four-moving-planar-open-seats.md). Put \(t=\lambda^{-2}\), \(c=1/(t-1)\). Directly from the two generating curves,
\[
 {L_t^2\over L_1^2}=
 {1-p^2\over t-p^2}\,{1-tq^2\over1-q^2},
 \qquad P(x)=-{1\over1-p^2},\quad Q(y)=-{q^2\over1-q^2}.
\]
At vanishing \(p'\) or \(q'\), the second forms themselves satisfy the same multiplier identities by continuity. At \(x=0\), \(p=0,\ p'\ne0\), so \(P'(0)=0\) and \(L(0,0)\ne0\). Any regular periodic continuation of this particular \(y\)-line using the same spectral description and a single periodic conjugate frame would keep \(L\ne0\) everywhere by the preceding transport identity. Then \(\Gamma^1_{22}L=P'N/(2H)=0\), so this regular line is a geodesic. The intrinsic planar development of a positive-length geodesic has nonzero endpoint separation. Such a periodic continuation is therefore impossible. This excludes a single preserved material line within the stated regular construction independently of the behavior or extrema of the spectral functions elsewhere. It leaves open a junction where the line terminates, the spectral coordinates degenerate, or a different conjugate system carries the deformation.

On the actual [curved return](R940-a-curved-generating-edge-locks-the-axis-of-a-finite-translation-grid-and-a-profile-affine-strip-transports-the-whole-changing-edge.md), the longitudinal second form at phase \(t\) is its reference value times \((m_1/m_t)(b'_t/b'_1)\). This follows by taking the normal projection of \(Y_{\sigma\sigma}=(1-m_1af)\kappa_t n +\) a multiple of the longitudinal unit tangent. The normal component of \(n\) is \(b_t'/\sqrt{1-p_*^2q^2}\). Here \(m_t^2=t-p_*^2,\ \kappa_t/\kappa_1=m_1/m_t\). Thus the same displayed ratio holds on the whole return with \(P=-1/(1-p_*^2)\) constant, including its parabolic lines by the known explicit formulas. This identifies precisely which part of the closed-line test survives the passage to the curved shoulder. The shoulder's established finite turn, macroscopic marked motion and hard normal radius all concern this same material family.
