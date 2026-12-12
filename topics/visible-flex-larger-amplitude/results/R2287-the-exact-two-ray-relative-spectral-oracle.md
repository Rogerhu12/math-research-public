# R2287. The exact two-ray relative spectral oracle for an asymptotic physical correction

**Proposition.** At a material point use an orthonormal frame for the fixed reference metric. Let $R$ be the symmetric residual and $C_+,C_-$ the trace-one matrices of the two characteristic covector squares of the actual moving second form at a strictly negative curvature point. Write $D=C_+-C_-$. Then
$$\min_{a,b\ge0}\|R+aC_++bC_-\|_{\rm op}=\|R+a_*C_++b_*C_-\|_{\rm op},$$
where $\tau=(-\operatorname{tr}R)_+$,
$$a_*=\min\{\tau,\max\{0,-\langle D,R+\tau C_-\rangle_F/\langle D,D\rangle_F\}\},\qquad b_*=\tau-a_*.$$
At the complement of the chosen negative-curvature set, keep the original residual.

**Proof.** On any ray with fixed relative mix, the correction is $sC$, $C\succeq0$, $\operatorname{tr}C=1$. Both eigenvalues are nondecreasing in $s$. While the trace is negative the norm equals minus the smaller eigenvalue, and once the trace is positive it equals the larger eigenvalue. An optimum on every ray is therefore obtained at $s=\tau$. When $\tau>0$ the resulting matrix is traceless, hence its spectral norm equals its Frobenius norm divided by $\sqrt2$. Euclidean projection onto the segment gives the displayed formula. Distinct asymptotic directions give $D\ne0$.

**A supporting covector for the physical normal equations.** If $\tau>0$ and the minimized residual $E$ has norm $f>0$, put $Z=E/(2f)$ and take $Y=Z-\langle Z,C\rangle_F I$ with $C$ an active endpoint generator (use either for an interior mix). Then $\langle Y,E\rangle=f$, $\|Y\|_*\le1$, and $\langle Y,C_\pm\rangle\ge0$ with equality on every generator taking positive mass. Indeed $Z$ has eigenvalues $\pm1/2$, $|\langle Z,C\rangle|\le1/2$, and the one-dimensional optimality condition supplies the other endpoint sign. These three properties prove $Y$ supports the minimized value as a function of $R$. For a nonnegative starting trace, a top-eigenvector projector supports the norm and both allowed positive additions. The zero residual permits the zero supporting covector.

The physical world-spline measurements in R2291 use this proposition. The pointwise positive masses alone need not be attainable at a prescribed finite frequency and curvature bound.
