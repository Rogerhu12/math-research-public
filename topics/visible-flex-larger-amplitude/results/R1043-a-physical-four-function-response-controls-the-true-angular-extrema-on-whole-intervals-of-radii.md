# R1043. A physical four-function response at every nearby wide shell controls the true angular extrema on whole intervals of radii

Use the finite-angle sphere of R1036, with the fixed fourth-order end pulses of R1037 and the fixed outer correcting cone of R1038. Coordinates on the moving part are the original material labels \(r,\psi\). The discussion concerns this one layout. It does not change the prepared Run125 input. We give a **nonlinear** response for the last row of its metric on a compact interval containing all globally worst circles. The data consist of four functions on that interval, not four numbers from a mesh. The resulting closed sphere, including the regions outside the controlled interval, has an exactly computed, strictly smaller full relative metric error. We specify what would be needed to continue this response through a large reduction.

Write \(A=|F_r|^2\). Throughout the central calculation we stay on the space
\[
                F_r\cdot F_\psi=0,\qquad |F_\psi|^2=r^2.                 \tag{1}
\]
For the physical reference \(F^0=r S(r)e(\psi)\), \(A^0=1+v^2\), with \(v=V(r)\cos(\psi-\phi(r))\). The changes at the two flat ends have left the two interior global maxima of \(V\) and their value \(M\) unchanged, \(M^2=343(.595)^2/243\). The additional stationary cone has no phase defect. On every compact central interval away from the short end modifications, \(V>0\) and the reference is smooth. Take one closed interval \(I=[c,d]\) in that smooth part containing a neighborhood of both maximizing radii and of all radii with \(V^2\ge .8M^2\). This is possible by the explicit pulse and the small, bounded end factors of R1037. Allow a little spare space at each end of \(I\). One can also use the construction on any smaller smooth interval with \(\min V>0\). We make no angular truncation.

## The four genuine response channels

Use the oriented actual normal \(N\) and put \(b=\langle F_{\psi\psi},N\rangle,\ c_1=\langle F_{r\psi},N\rangle,\ d_1=\langle F_{rr},N\rangle\). For \(Y=uF_r+yF_\psi+zN\) the exact linearization of (1) at a field satisfying (1) is
\[
 u=bz/r-r y_\psi,\qquad
 y_r=(A/r)y_{\psi\psi}+Lz,\quad
 Lz=\ell_1 z_\psi+\ell_0z,\quad
 \ell_1=-A b/r^3,\quad \ell_0=(2c_1-A b_\psi/r)/r^2.                 \tag{2}
\]
Indeed the first angular variation is \(2ru+2r^2y_\psi-2bz\), and the mixed variation is \(A u_\psi+r^2 y_r-2c_1z\). In the same material coordinates, direct variation of the last row gives
\[
\begin{split}
 \delta A&=P y + (2A b/r) z_r-2Ar\,\partial_\psi(Lz)
                 +[2A(b/r)_r+A_r b/r-2d_1]z,\\
 P&=-2A^2\partial_\psi^3-2AA_\psi\partial_\psi^2
                -(2A+rA_r)\partial_\psi+A_\psi .                       \tag{3}
\end{split}
\]
This follows by substituting (2) in \(u A_r+yA_\psi+2A u_r-2d_1z\). In particular (3) includes the radial derivative of the normal control; it cannot be suppressed by replacing the actual sphere by independent planar rings.

In a fixed sufficiently small smooth neighborhood on \(I\), the four alternating nondegenerate critical points of \(A^0\) continue to exactly four true critical points \(q_i(r)\) of \(A\), each within a fixed small angular distance of its original curve. Uniform lower bounds on the slope off four disjoint strips and on \(|A_{\psi\psi}|\) within them give this conclusion by monotonicity and the implicit function theorem. Their dependence on the field is smooth tame: differentiating the single equation \(A_\psi(r,q_i)=0\) solves with denominator \(A_{\psi\psi}(r,q_i)\); repeated differentiation gives the usual implicit-composition estimates on these bounded strips. All the functions are periodic in the material angle. We choose continuous angular lifts of the four curves on \(I\).

Let \(h_i\) be four desired variations of the actual extremal values, flat at \(c\), where the incoming entire field is fixed. At a critical point the variation of its position makes zero contribution to the variation of its value. Prescribe \(z=z_\psi=z_{\psi\psi}=0\) at each \(q_i\). Its radial derivative vanishes there as well by the chain rule on \(z(r,q_i(r))=0\). Thus (3) gives \(\delta A_i=(P y)(r,q_i)\). Differentiating this identity along the true curve gives
\[
 (\delta A_i)'=S_i y+
     U_{i,3}\,\partial_\psi^3z(r,q_i)+U_{i,4}\,\partial_\psi^4z(r,q_i),
 \qquad
 S_i y=[P_r y+q_i'\partial_\psi(Py)+P((A/r)y_{\psi\psi})]_{q_i},
                                                                            \tag{4}
\]
where \(P_r\) differentiates its coefficients, and
\[
 U_{i,4}=-2A_i^2\ell_{1,i},\qquad
 U_{i,3}=-2A_i^2(3\ell_{1,\psi}+\ell_0)_i
                     -2(AA_\psi)_i\ell_{1,i}.
\]
The final term is zero on these actual curves; the formula indicates its origin. Equation (4) uses the complete third and fourth angular jets of one actual scalar \(z\). At the reference, taking the normal with body components \((-v e(\psi),1)/\sqrt{1+v^2}\), one gets \(b=rv/\sqrt{1+v^2}\) and \(c_1=v_\psi/\sqrt{1+v^2}\). At the maxima \(b\ne0\). At the minima \(\ell_1=0\), but \(3\ell_{1,\psi}+\ell_0=-2v_\psi/r^2\ne0\). Compactness of \(I\) gives
\[
          \min_{i,r\in I} (U_{i,3}^2+U_{i,4}^2)^{1/2}>0.               \tag{5}
\]
Half this positive bound works throughout a fixed neighborhood. In particular a zero of the actual transverse normal curvature at a minimum costs no division by that curvature.

Use four disjoint periodic bump charts centered at the true \(q_i\). On the \(i\)-th use
\[
 B_i(r,\psi)=\frac{\chi(\psi-q_i)}
                    {U_{i,3}^2+U_{i,4}^2}
       \left[U_{i,3}(\psi-q_i)^3/3!+U_{i,4}(\psi-q_i)^4/4!\right],
\]
using the local angular difference and a fixed cutoff identically one near zero. Take
\[
 z=\sum_i B_i(h_i'-S_i y),\qquad
 y_r=(A/r)y_{\psi\psi}+\sum_i(LB_i)(h_i'-S_i y),\quad y(c,\cdot)=0.   \tag{6}
\]
The rows \(S_i\) have angular order at most five, evaluated at a point. The added operator is finite rank in the angular variable. These are simultaneous controls of all four entire functions. Once (6) has been solved, (4) gives the desired value variation, with its scalar integration constants fixed by \(y(c)=0\) and \(h_i(c)=0\). Equations (2) give the physical periodic \(Y\), including its absolute translation. Because \(h\) is flat at \(c\), differentiation of (6) shows inductively that every jet of this variation is zero there.

## Estimates on a common open chart

Here we justify using (6) for a nonlinear response. A positive gain in (5) at one shape alone would not suffice. The norms below are for functions on the fixed compact cylinder. Straighten the four moving angle curves to four fixed material *test* coordinates \(\gamma_i\) by a smooth family of angular diffeomorphisms \(\psi=\Psi(r,\gamma)\). First subtract the common reference phase \(\phi(r)\), then use four disjoint translated cutoffs for the small remaining displacements. Keep the neighborhood small enough that \(\Psi_\gamma\) is bounded above and below. These are coordinates only for estimating (6); \(Y\), \(h_i\), the true positions and the final metric are evaluated in the original labels. In these coordinates (6) has the form
\[
   y_r=a y_{\gamma\gamma}+a_1 y_\gamma+T y+f,\quad
   T y=\sum_i p_i(r,\gamma)\sum_{k=0}^5 c_{ik}(r)
                       (\partial_\gamma^k y)(r,\gamma_i),\qquad a\ge a_*>0.  \tag{7}
\]
Smooth lower terms may be included, and \(f=\sum_i (LB_i)h_i'\) in transformed coordinates. Angular reparametrization leaves the rank finite and introduces only the displayed first-order drift. In particular repeated radial differentiation in (7) does not differentiate the point of evaluation.

Some linear estimate details are useful because the evaluated rows have order five. Put \(m=7\). Point evaluation through order five is bounded on \(H^m(S^1)\), so \(T\) acts boundedly on \(H^m\), with bound given by the finitely many \(\|p_i\|_{H^m}|c_{ik}|\). For the zero-incoming problem the fixed low-level estimate is
\[
 \|y\|_{C_r H^{m+1}}+\|y_r\|_{L^2_r H^m}
             +\|y\|_{L^2_r H^{m+2}}\le C\|f\|_{L^2_r H^m}.              \tag{8}
\]
For example differentiate up to \(m\) times in angle, test against the same derivative and its negative second angular derivative. The leading second-order term controls the squared \(H^{m+2}\) norm after absorbing lower derivatives, since \(a\ge a_*\). Commutators use bounded angular derivatives of the coefficients through \(m+1\) and interpolation of one lower angular order; \(Ty\) is bounded by the \(H^m\) norm of \(y\). Cauchy's inequality and integration on the fixed interval give (8) by Gronwall, using the equation itself for \(y_r\). Fourier Galerkin approximation with zero initial datum gives existence: the same estimates are uniform since Fourier projection commutes with the angular tests; compactness in \(L^2_r H^{m+1}\) passes the fixed point traces in \(T\), and uniqueness follows from the homogeneous estimate. For smooth data flat at \(c\) all differentiated equations have zero incoming trace.

For clarity, the loss in this argument does not grow with the differentiability index. Use norms of \(D_r^iD_\gamma^j f\) in \(L^2_r H^m\), \(i+j\le n\), and sum the three left norms of (8) on the same derivatives of \(y\), writing these sums \(F_n,Y_n\). These graduations differ from the usual isotropic smooth norms by fixed shifts, by compact Sobolev embedding and the bounds \(m=7\), one time derivative in (8). For \(j=0\) keep \(T D_r^i y\) in (7) when differentiating; all remaining rank terms have at least one coefficient derivative. For \(j>0\) apply (8) with \(T\) omitted to the differentiated field. Angular derivatives on the right of \(D_\gamma^j(Ty)\) then all hit the displayed smooth \(p_i\). The highest radial derivative of the five-jet trace has order \(i\le n-1\), with its five angular derivatives already covered by \(H^m\). For the differential terms every commutator is a sum of derivatives of order at most \(n-1\) distributed between one differentiated coefficient and \(y_{\gamma\gamma}\) or \(y_\gamma\). The ordinary product estimate bounds it by a fixed low coefficient norm times \(Y_{n-1}\) plus a fixed low norm of \(y\) times a coefficient norm of order \(n\) with a fixed Sobolev shift. The same estimate applies to the rank terms after taking the fixed bounded trace \(H^m\to\mathbb R\); for products only depending on \(r\) one additional time derivative suffices for \(L^\infty_r\). Equivalently apply Leibniz and the tame product inequality separately in the \(H^m\) algebra and on the compact cylinder; one can take an extra \(m+4\) derivatives of each coefficient for all these comparisons. For \(j>0\), terms where no derivative hits the traces and all hit \(p_i\) are bounded by this high coefficient norm times a low solution norm. Terms where \(j\) hits only \(p_i\) and all \(i\) derivatives hit the trace are bounded by the same product estimate applied to \(D_\gamma p_i\) and \(y\), of total order \(n-1\). Thus on a fixed low-norm neighborhood the estimates followed by induction imply
\[
    Y_n\le C_n[\,F_n+(1+\|\mathrm{coeff}\|_{C^{n+m+5}})F_{m+5}\,].    \tag{9}
\]
Initial low indices may be enlarged by a fixed amount. To see the induction explicitly, apply (8) at the finitely many low indices with coefficient bounds included in the chosen fixed neighborhood. At each subsequent \(n\) the commutator terms as above add \(C_nY_{n-1}\) and \(C_n\|\mathrm{coeff}\|_{C^{n+m+5}}Y_{m+4}\); incorporate the preceding estimate and the low-index estimate. High coefficient norms thus enter linearly. Smooth dependence of this inverse follows by differentiating (7): each derivative solves the same zero-initial equation with sources equal to differentiated coefficients applied to already constructed variations. Difference quotients converge by (8) and (9); iteration with the same product estimates gives smooth tame parameter dependence. This proof only bounds the constants on a low-norm bounded neighborhood with uniform positive \(a_*\), gain and angular separation.

The coefficients of (7) are built from finitely many derivatives of \(F\), the implicit simple roots \(q_i\), products, composition by \(\Psi\), and the fixed reciprocals in (5) and in the angular coordinate change. Therefore (9), (6) and (2) give a smooth tame family of right responses with finite loss. For example, at the level of the state, forming \(A,b,c_1,d_1\), the coefficients of (3), the single radial differentiation and the three angular differentiations in (4) uses at most six Cartesian derivatives before the fixed Sobolev shifts. Evaluation, the implicit angle and the coordinate change add only fixed shifts in the basic estimates. The datum uses its first radial derivative in (6). Enlarging all low norms and shifts by forty is harmless for the zeroth parameter derivative. Subsequent parameter derivatives have their own fixed shifts. The full chart is smooth on \(I\); this assertion does not presume infinite regularity of the modified pulse across its two distant physical end seams.

## The nonlinear map is defined on real spheres

Use the R1038 moving-plane height coordinate on \(I\), starting with its true fixed incoming circle and frame. A height increment \(\zeta\) is smooth, flat at \(c\), otherwise arbitrary up to \(d\). It is extended by zero on the left. On the right use a fixed smooth one-sided extension with a cutoff becoming zero on a short interval beyond \(d\) inside the smooth central region. The extension matches every jet at \(d\). The support space on the left is tame: extend flat functions there by zero to a larger cylinder; in that cylinder the kernel of restriction to the full left collar is a tame direct summand by extending the entire collar and subtracting. The explicit extension and all its seminorm bounds are in R1038. The same construction applies to the four target functions, with no vanishing requirement at \(d\).

On \(I\), R1038 equations (1) determine the actual angular tangent and the horizontal mean position from the prescribed height and the true incoming data, and prove the angular position period by a differentiated vector identity. They define a smooth tame chart near this reference height. Here are details of this last regularity on \(I\). With height fixed, the angle equation for a variation has positive second-order coefficient; other differential angle terms have order at most one. Terms arising through the mean-zero angular primitive of \(e t\) are integral operators of order zero or less, including their angular derivatives already present in the formula for the first-order terms. Indeed \(X_\psi=e t-\langle e t\rangle\) and \(X_{\psi\psi}\) contains at most \(\varphi_\psi\). Thus after separating the leading term \(\varphi_{\psi\psi}\) the coefficients depend only on \(\varphi,\varphi_\psi,X,P\), heights and their finitely many prescribed derivatives. The mean-position variation is a finite-dimensional ordinary equation forced by the angle and its first derivative. Its energy estimate is added to (8); the angular primitive and mean are bounded on \(H^m\), and derivatives commute with them except for the indicated harmless zero mode. Differentiating at higher order uses the same commutator estimate leading to (9), with order-one lower terms absorbed in (8) and treated by the \(Y_{n-1}\) estimate in the commutators. This gives a smooth tame inverse to the derivative in the unknown angle and position of the full parabolic residual at every nearby state, with zero incoming differences. The residual itself is a smooth tame finite-differential/integral map. The tame inverse theorem applied to (prescribed height, residual), or the low-index Banach solution of R1038 followed by these differentiated estimates, gives the asserted smooth tame chart. These facts concern the actual full finite interval \(I\), with strict positivity retained there.

Define the nonlinear output
\[
  \mathcal P(\zeta)_i(r)=
   |(F_\zeta)_r(r,q_i(F_\zeta,r))|^2
           -|(F^0)_r(r,q_i(F^0,r))|^2 .                               \tag{10}
\]
It maps an open neighborhood in the above height space into the four flat-at-\(c\) functions. All four roots and their second-derivative signs are taken on the actual field. Given \(h\) at an arbitrary nearby state, construct \(Y\) by (2) and (6). Supply \(\dot\zeta=(S(r)^TY)_3\), the **body vertical component** of the full spatial \(Y\), as the input tangent to the chart. It is flat at \(c\). Its recovered variation is precisely \(Y\). To verify this, use the angular tangent angle of the horizontal projection: its speed is positive, so for any \(Y\) preserving (1) infinitesimally its angular speed variation equals that prescribed by \(\dot\zeta\). Hence it determines an angular direction variation and a mean position variation. Differentiating \(X_\psi=e t,\ X_r=W\) as in R1038 gives exactly the chart's linear angle/mean equations, with the same zero true incoming data. Alternatively these identities follow directly by differentiating the two Gram entries and the angular primitive identity at the current field. Uniqueness of the linear initial problem proves the claim. In particular treating the normal scalar \(z\) in (6) as if it were the input height would give an incorrect response. We now have \(D\mathcal P(\zeta)\dot\zeta=h\) and a smooth tame family of these solutions on an open neighborhood.

Apply Hamilton, *The inverse function theorem of Nash and Moser*, Bull. Amer. Math. Soc. 7 (1982), Part III Theorem 1.1.3, p.172, DOI 10.1090/S0273-0979-1982-15004-2. The hypotheses are the smooth tame map and the smooth tame family of right inverses at all nearby states just proved. It gives a local smooth right section through the reference for (10). Every sufficiently small four-function target in this one common neighborhood therefore has an actual field on \(I\). The extension of its *height*, forward two-row propagation through the rest of the donor and the R1038 genuinely conical correction produce the sewn closed sphere. No end location was adjusted in (10). The right cone receives all actual solutions with their real, possibly nonzero translations and angular origins; its one rigid yaw is extended over the entire eccentric outer body. On the fixed region after the support of the extended height the R1038 forward argument applies, with small incoming data. At positive radial distance in the stationary part its planar heat formula provides the complete smooth incoming object for that cone. In this application the increment at the cone can be first order in the target; the local section is used on that full increment, not on a presumed quadratic remainder. This correction has no effect back on \(I\).

## Exact continuum descent and the unpaid large continuation

Choose a fixed smooth \(0\le\chi_I\le1\) supported in the interior of \(I\), identically one on a neighborhood of \(\{V^2\ge .8M^2\}\). On the two maximum curves prescribe \(h_i=-s\chi_I V^2/2\), on the two minima \(h_i=s\chi_I V^2/2\). The four functions tend to zero in every fixed seminorm as \(s\to0\). For all \(0\le s\le s_0\), with one \(s_0>0\) fixed using the section and the strict physical margins, the **actual** two maxima and two minima at every \(r\in I\) have values
\[
       A_{\max}=1+V^2-s\chi_I V^2/2,\qquad
       A_{\min}=1+s\chi_I V^2/2.                                     \tag{11}
\]
There is no \(O(s^2)\) remainder in (11). The two original min-to-max quarter turns perturb by less than a fixed small angle, so a positive-ratio extremal ordered pair is realized by the allowed physical phase interval \([0,\pi]\). Both minima and both maxima have their equal prescribed values. The reverse ratio error is at most this positive one. On \(I\) the actual full relative orbit error at radius \(r\) is exactly \((1-s\chi_I)V^2/(1+s\chi_I V^2/2)\). The whole held-frame registration is a rigid motion for each phase and changes none of these Gram entries.

On radii outside \(\{\chi_I=1\}\) the baseline deficit from the global maximum is at least \(.2 M^2\). This includes the parts outside \(I\), the real cone and its overlaps, and the rigid pieces; on the rigid pieces the orbit error vanishes identically. On the whole shell the section followed by the physical sewing tends to the reference in \(C^2\), uniformly over phase. Positive minimum eigenvalues in the finitely many smooth charts give uniform convergence of the actual relative errors. Shrink \(s_0\) once so the margin off the plateau is larger than the change of the worst value. On the plateau the ratio is strictly increasing in \(V^2\) for \(s<1\). We obtain the real global identity
\[
       J(s)=\frac{(1-s)M^2}{1+sM^2/2},\qquad 0\le s\le s_0 .          \tag{12}
\]
Arbitrarily many intermediate steps in this interval use a *single* right section on a segment compactly contained in its target neighborhood. In particular neither the norm constants in (5)–(9) nor a separate collar and geometric allowance have to be guessed afresh and added at each step there.

At \(s=0\) the actual full normal radius exceeds .477, the diameter is \(<15.732\), and the original macro and held margins are strict (R1036–1038). The compact one-parameter interval in (12) may be shortened to preserve a uniform radius \(>.03D_0(s)\), the true held displacement \(>.2D_0(s)\), and the fixed open disk diameter \(3.30>.2D_0(s)\) for every phase. The all-pairs justification is the compact \(C^2\) openness of the strict ordered normal-chord inequality with any slightly smaller strict radius, as in R1036–1038: local diagonal pairs follow by the uniform charts, speed lower bound and continuous curvature, and far pairs by compactness. The eccentric exterior retains its same distinguishing marks under its one yaw, and the two nonparallel disk planes retain their original inclination. Hence the reflection-allowed shape distance is positive for each sufficiently small chosen \(s\). All these statements concern the same real sphere as (11). For any fixed such \(s\), its actual initial metric is \(F_s^*e_{\rm Eucl}\); the orbit tested in (12) is measured against this very metric at all physical phases. Moving along the design parameter \(s\) is not fixed-input refinement.

The interval obtained here is a genuine open interval of function targets, but no lower bound in the proof takes \(s\) close to one. At the flat physical ends the gains in (5) vanish at the reference with \(V\) and the angular Hessians vanish with \(V^2\); they have explicitly been excluded from the inverse and included in the **global** slack comparison. On a continued path the neighborhood additionally requires separation and nondegeneracy of all four angular critical points, the two-control gain, forward parabolicity, sufficiently small physical cone displacement and the full geometry margins. Controlling the extrema alone does not give bounds on those derivatives or on the unused radii. In particular (12) supplies neither a summable uniform geometry cost through the entire reduction to \(10^{-6}\), nor a limiting exact metric on a fixed selected input. These are precisely the remaining radial and continuation conditions.
