# A single short-metric correction along an asymptotic covector with vanishing two-derivative cost

**Proved as a single local correction.** Let \(X\) be a smooth immersion on a regular relatively compact patch with \(K<0\). A small positive prescribed metric component in the square of a real asymptotic phase can be added to the *actual physical immersion*, with smaller-order uniform metric residual and a physical \(C^2\) perturbation tending to zero. This construction leaves the curvature expenditure small on a fixed phase and fixed smooth envelope. It does not, by itself, iterate at successively smaller scales to an exact closed isometry.

## The physical formula

Take a real phase \(\phi\) with \(d\phi\ne0\) whose level curves follow one asymptotic family, so \(b(v,v)=0\) for \(v\in\ker d\phi\), where \(b=dN\cdot dX\) and \(g=dX\cdot dX\). Such phases exist in a local flow box for either smooth line family. The map from a one-form \(W^\flat\) to \(d\phi\otimes W^\flat+W^\flat\otimes d\phi\) has image exactly the symmetric forms vanishing on \(\ker d\phi\) squared. Choose \(W\) so this form equals \(2b\), and put \(U=\nabla_g\phi\). For \(A=\delta A_0\), with \(A_0\) a fixed smooth compactly supported envelope, set
\[
 Y=X+\frac A\lambda\sin(\lambda\phi)\,N
     +\frac A{\lambda^2}\cos(\lambda\phi)\,dX(W)
     -\frac{A^2}{8\lambda}\sin(2\lambda\phi)\,dX(U).
\]
The leading change of the metric from the first two terms in the linearization is
\(\lambda^{-1}A\sin(\lambda\phi)[2b-d\phi\otimes W^\flat-W^\flat\otimes d\phi]=0\).
The squared leading normal derivative is \(A^2\cos^2(\lambda\phi)d\phi^2\). The doubled-frequency tangential term has linearized metric
\(-A^2\cos(2\lambda\phi)d\phi^2/2\) up to \(O(\delta^2/\lambda)\). The other linear remainder is \(O(\delta/\lambda^2)\), by differentiating \(A_0dX(W)\). In the quadratic metric terms the leading \(O(\delta)\) normal derivative is orthogonal to the leading tangential derivatives of sizes \(O(\delta/\lambda)\) and \(O(\delta^2)\); the normal part of the remaining derivative is \(O(\delta/\lambda+\delta^2/\lambda)\). The squared tangential corrections cost \(O(\delta^4+\delta^2/\lambda^2)\). Together these give, uniformly for \(0<\delta\le1,\lambda\ge1\),
\[
 \|Y^*e-g-\tfrac12 A^2d\phi^2\|_{C^0}
 \le C(\delta/\lambda^2+\delta^2/\lambda+\delta^4),\qquad
 \|Y-X\|_{C^2}\le C(\delta\lambda+\delta^2\lambda+\delta).
\]
The constants depend on the fixed chart, immersion, envelope and phase. Choosing \(\lambda=\delta^{-3/4}\) gives \(O(\delta^{5/2})\) metric residual for a component of size \(O(\delta^2)\), with \(O(\delta^{1/4})\) physical two-jet change. Compact support gives a globally smooth change by extension by zero. On a previously closed thick surface with strict geometric margins the open geometric conditions persist as \(\delta\) tends to zero. Finite chosen amplitudes require their actual checks.

## Which positive tensors can use the two directions

At a hyperbolic point use a \(g\)-orthonormal principal frame with \(k_1>0>k_2\). Up to scale the two covectors annihilating the asymptotic lines are
\(\xi_\pm=(\sqrt{k_1},\ \pm\sqrt{-k_2})\). Nonnegative linear combinations of their two squares are exactly
\[
                   D\succeq0,\qquad \operatorname{cof}(b):D=0 .
\]
Indeed the linear relation fixes \(D_{11}/k_1=D_{22}/(-k_2)\); semidefiniteness bounds the remaining off-diagonal component by the allowed difference of the nonnegative coefficients. The relation is invariant under coordinate change. For several poses and a free common target \(H\), each perturbation \(D_i=H-G_i\), after any separately accounted smooth tangential changes, can be tested on its own actual \(b_i\). This is a condition on actual areas of the surface and poses; the existence of a saddle somewhere does not supply it.

At a ray \(v\) shared by the asymptotic lines of two poses, the wave in a phase annihilating \(v\) has zero leading effect on the missing metric entry evaluated on \((v,v)\). Choose the *other* asymptotic family at each pose to change that entry. If the other phase direction is separated from all simultaneous characteristic covectors, its carrier and doubled frequencies lie in the elliptic part of the [joint symbol](./R940-simultaneous-asymptotic-directions-locate-the-loss-of-ellipticity-for-a-common-spherical-metric.md). A possible joint correction can use that separation only where it holds, and must still handle lower frequencies and transport through overlaps.

## The elementary iteration does not close

If the previous residual has carrier scale \(\lambda_{j-1}\), differentiating a new envelope at this scale costs a factor \(\lambda_{j-1}\); the displayed first linear residual can therefore cost \(\delta_j\lambda_{j-1}/\lambda_j^2\), even before phase derivatives or overlap losses are counted. With the power choices \(\delta_{j+1}=\delta_j^q,\ \lambda_j=\delta_j^{-\gamma}\), \(q>1\), a bound of this generic size by \(O(\delta_{j+1}^2)\) would require \(1+2\gamma-\gamma/q\ge2q\), or \(\gamma\ge q\). Vanishing physical curvature expenditure requires \(\gamma<1\). Thus feeding the entire new residual back into the same unrestricted envelope estimate does not prove convergence. Frequency-separated linear transport, extra cancellations or suitable controlled envelopes would be additional mathematical input. This one step proves no complete all-time fixed-metric refinement.
