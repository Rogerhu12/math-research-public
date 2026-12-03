# The metric on the entire quarter-phase path of a single fixed wide-waist position

Let \(X(t,u)\) be the upper half of a closed, doubly mirror-symmetric regular position in the [wide-waist angular chart](R938-a-single-closed-wide-waist-position-with-exact-circumferential-speed-and-free-mirror-axes.md), with the lower cap its reflection and the intervening true waist cylinder. Put \(X_\alpha(t,u)=X(t,u+\alpha)\), \(0\le\alpha\le\pi/2\). Write the initial first form in the material basis \((\partial_t,p^{-1}\partial_u)\) as \(\mathcal G_u=\bigl(\begin{smallmatrix}E_u&F_u\\ F_u&G_u\end{smallmatrix}\bigr)\); throughout a formula at a fixed latitude, subscripts denote angular labels. The exact angular chart has \(G_u=1\), but the formulas also allow independent measured position derivatives. The metric error norm is the largest absolute relative change of squared tangent-vector lengths.

## All phases with respect to the actual initial metric

Take \(v=u+\alpha\) and let \((\Delta E,\Delta F,\Delta G)\) denote the entries at \(v\) minus those at \(u\). Set \(h=F_u/G_u,\ q=E_u-F_u^2/G_u>0\). The relative difference is orthogonally similar to
\[
 \begin{pmatrix}A&B\\B&C\end{pmatrix},\quad
 A=\frac{\Delta E-2h\Delta F+h^2\Delta G}{q},\quad
 B=\frac{\Delta F-h\Delta G}{\sqrt{qG_u}},\quad
 C=\frac{\Delta G}{G_u}.
\]
Indeed the vectors \((1,-h)/\sqrt q,\ (0,1)/\sqrt{G_u}\) form an orthonormal basis for the initial metric. The desired scalar for this pair is
\[
 d(u,v)=\tfrac12\bigl(|A+C|+\sqrt{(A-C)^2+4B^2}\bigr).
\]
For \(G=1\), this reduces to \(C=0,\ A=[\Delta E-2F_u\Delta F]/(E_u-F_u^2),\ B=\Delta F/\sqrt{E_u-F_u^2}\).

The maximum over *all ordered pairs* on each latitude equals the maximum for the entire quarter-phase path. In fact every entry is \(\pi\)-periodic by the half-turn. Subtract a multiple of \(\pi\) from \(v-u\) to obtain a displacement in \([-\pi/2,\pi/2]\). When it is negative, replace \((u,v)\) by \((-u,-v)\). Reflection fixes \(E,G\) but changes the sign of each \(F\). It conjugates both metric matrices by the same orthogonal diagonal matrix; all generalized eigenvalues are preserved without exchanging the initial and final labels. This also works on a uniform finite angular grid of size divisible by four if the reflected data obey the symmetries exactly. Numerical readings can compare the two actual discrete maxima and report their symmetry difference. The reflected lower cap has identical relative readings. The belt metric is phase-invariant; at the regular poles the Cartesian tangent metric is Euclidean and the phase acts by a plane rotation.

For a different proposed common metric the same pair gives an input-independent necessary lower bound. Write \(R(u,v)=\lambda_{\max}(\mathcal G_v,\mathcal G_u)\). If some single positive form \(g\) at material label \(u\) encloses the initial and shifted forms with relative error at most \(\epsilon<1\), their ratio is at most \((1+\epsilon)/(1-\epsilon)\), by the two Loewner inequalities. Thus the maximum \(R\) on the quarter-phase path gives \(\epsilon\ge(R-1)/(R+1)\). This applies even if \(g\) itself is permitted to vary with \(u\). Each use of the mirror symmetry in locating a witness concerns the two actual metric forms.

## The optimal common radial time scale on a latitude

A chosen competitor \(g_*=\lambda(t)^2dt^2+p(t)^2du^2\) is independent of phase. At a fixed latitude and \(0<\epsilon<1\), suppose \(\epsilon>\max_u|G_u-1|\). All phase forms have relative error at most \(\epsilon\) with respect to this competitor precisely when the interval
\[
 \max_u\frac{E_u+F_u^2/(1+\epsilon-G_u)}{1+\epsilon}
 \ \le\ \lambda^2\ \le\
 \min_u\frac{E_u-F_u^2/(G_u-1+\epsilon)}{1-\epsilon}
\]
contains a positive number. This is the Schur complement of the upper and lower Loewner bounds. At a zero denominator the corresponding mixed term must vanish; the positive-margin form above suffices for bisection and for taking an infimum. Feasibility is monotone in \(\epsilon\). If \(G=1\) and \(F=0\), the optimum is \((E_{\max}-E_{\min})/(E_{\max}+E_{\min})\), attained at \(\lambda^2=(E_{\min}+E_{\max})/2\). A common meridional speed different from one therefore incurs no phase error if it is the same at every angular label. Under a strict uniform margin the continuous lower and upper bounds permit a continuous positive choice; on a compact subband there is a smooth choice by uniform approximation in that margin. Where a preceding fixed collar prescribes \(\lambda=1\), it must satisfy the actual inequalities there. The pole is handled in its own Cartesian chart.

These tests use the actual position and give exact criteria in continuous variables. Maxima over only finitely many saved radii and angles are readings and lower-bound witnesses for their corresponding exact maxima when the positions are exact. A floating-point estimate of the best clock on a finite grid supplies neither a continuum error certificate nor a normal tube.
