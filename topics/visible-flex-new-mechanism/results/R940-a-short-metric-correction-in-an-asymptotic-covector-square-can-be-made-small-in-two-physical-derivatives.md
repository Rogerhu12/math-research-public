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

## The leading resonant component has an explicit characteristic derivative

In the same flow box choose a unit tangent \(v\) to the leaves and \(e=Jv\) so \(d\phi=h e^\flat\), \(h>0\). Put \(m=b(v,e)=\pm\sqrt{-K}\), \(n=b(e,e)\), \(k_g=\langle\nabla_v v,e\rangle\). The tangential field used above is
\[
                   W=(2m v+n e)/h .
\]
At the carrier frequency the order-\(\delta/\lambda^2\) linear metric remainder is the cosine times \({\cal L}_{A W}g/\lambda^2\). Only its \((v,v)\) entry lies outside the range of the two leading tangential columns. Half of that entry, omitting the common oscillatory factor, equals
\[
 v(2m A/h)-k_g n A/h
 =\frac{2m}{h\sqrt{|m|}}\,v(\sqrt{|m|}A).
\]
Indeed \(d(d\phi)=0\) gives \(v(\log h)=-\operatorname{div}v\), and Codazzi in the moving \((v,e)\) frame gives \(k_g n=v(m)+2m\operatorname{div}v\). When \(\sqrt{|m|}A\) is constant on each leaf, the whole carrier remainder is in the tangential symbol range. Add \(\lambda^{-3}\sin(\lambda\phi)dX(Z)\), with \(d\phi\otimes Z^\flat+Z^\flat\otimes d\phi=-{\cal L}_{A W}g\), to remove this order. With all input derivatives fixed this improves that linear term to \(O(\delta/\lambda^3)\); the other quadratic remainders and the doubled-frequency perturbation must still be accounted separately. An envelope abruptly or smoothly cut across a leaf need not satisfy this transport. Its actual derivative above measures that cost.

For a separate, scalar transport problem, an explicit finite-length right inverse is available on a compact invariant set of smooth oriented unit asymptotic leaves. Let \(\Phi_u\) be the unit flow. If the whole image has diameter \(D\), every complete segment of length \(L>D\) has
\[
 \int_{-L}^0 k_g(\Phi_u p)^2\,du
 \ge \frac{\pi^2}{L}(1-D^2/L^2).
\]
Along this spatial unit curve the acceleration norm is \(|k_g|\). Apply the interval mean-zero Wirtinger inequality to its three-component unit tangent: its mean has norm at most \(D/L\). Choose \(c\) strictly between zero and the lower bound and a smooth cutoff \(\chi\) with \(\chi(0)=1\), zero for arguments at least \(c\). Define \(I_u(p)=\int_u^0 k_g(\Phi_\tau p)^2d\tau\) and
\[
 h_0(p)=\int_{-L}^0 f(\Phi_up)\chi(I_u(p))du,\qquad
 b_0(p)=k_g(p)\int_{-L}^0 f(\Phi_up)\chi'(I_u(p))du.
\]
Differentiating with respect to the moving upper endpoint shows \(v(h_0)-k_g b_0=f\) exactly. Thus \(V=h_0v+b_0e\) satisfies \(({\cal L}_Vg)(v,v)=2f\). Finite flow time gives smooth estimates when the leaf field is smooth on a neighborhood of the entire flow segment. Patches with shorter characteristics require their genuine boundary values. This acts on one scalar row, with the other metric components free. In the full spherical system those other rows and their derivatives must be solved simultaneously.


## Two simultaneous phases and a slow normal displacement

On one relatively compact double asymptotic coordinate patch \((x,y)\), write \(b=B(dx\otimes dy+dy\otimes dx)\). Shrink the patch so \(|B|\ge b_*>0\). Let \(A_1=\delta a_1,\ A_2=\delta a_2,\ d=\delta^2 d_0\), with fixed smooth compactly supported profiles. The actual perturbed immersion realizes
\[
 G+\tfrac12 A_1^2 dx^2+\tfrac12 A_2^2dy^2+d(dx\otimes dy+dy\otimes dx)
\]
with a uniform smaller-order error and a physical two-derivative change tending to zero. Thus the mixed entry is independently free. An intended target needs nonnegative diagonal increments on the two asymptotic tangent directions, with smooth signed square roots at the chosen scale. Positive semidefiniteness of the whole increment is unnecessary.

Add the two displacements of the single-phase formula to the same \(X\), using \(\phi=x,y\) respectively. Their leading normal derivatives are \(A_1\cos(\lambda x)N\,dx\) and \(A_2\cos(\lambda y)N\,dy\). Their quadratic mixed contribution therefore has coefficient \(A_1 A_2\cos(\lambda x)\cos(\lambda y)\). Add the following *physical* normal displacement to that sum:
\[
 wN,\qquad w=\frac{d-A_1 A_2\cos(\lambda x)\cos(\lambda y)}{2B}.
\]
Its linear metric contribution against \(X\) is exactly \(2wb\), including when \(dw\) is large relative to \(w\). It supplies \(d\) and cancels the leading mixed coefficient. Each diagonal correction retains its previous bound. To bound all cross terms left in the metric, write each wave differential as its leading \(O(\delta)\) normal carrier plus a normal part \(O(\delta/\lambda)\) and a tangential part \(O(\delta/\lambda+\delta^2)\). Here and below \(0<\delta\le1,\ \lambda\ge1\), and constants depend on the fixed profiles and chart. The two waves' remaining cross terms cost \(O(\delta^2/\lambda+\delta^4)\) by normal/tangent orthogonality. The differential of \(wN\) has norm \(O(\delta^2\lambda)\); its quadratic cross terms with the waves cost \(O(\delta^3\lambda)\) and its square \(O(\delta^4\lambda^2)\). Consequently the actual uniform metric error is bounded by
\[
 C\big[\delta/\lambda^2+\delta^2/\lambda+\delta^4+
       \delta^3\lambda+\delta^4\lambda^2\big].
\]
The extra normal displacement costs \(O(\delta^2\lambda^2)\) in \(C^2\). With \(\lambda=\delta^{-2/3}\) the total metric error is \(O(\delta^{7/3})\) and the total physical \(C^2\) displacement is \(O(\delta^{1/3})\). The formulas give an actual smooth perturbation after extension by zero. They also give continuity in time on a fixed compact family of such patches when the maps, selected charts and profiles vary continuously in the required smooth norms and the same lower bound for \(|B|\) holds.

For finitely many uniformly saddle poses close to a fixed comparison tensor, a smooth positive enlargement of that comparison on the patch can put both asymptotic diagonal increments strictly above zero at every pose. In the interior strict region the square roots then vary smoothly. Compact cutoff construction must also preserve the stated smooth square roots on its boundary. A finite numerical cone calculation restricted to the two bare wave squares omits the slow normal component and can overestimate the true one-step defect. Neither calculation by itself supplies a transition at \(K=0\), a numerical error constant for a particular fixed surface, or a convergent iteration on that surface.
