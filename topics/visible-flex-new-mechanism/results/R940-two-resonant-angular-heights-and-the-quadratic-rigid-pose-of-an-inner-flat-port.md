# Two resonant angular heights and the quadratic rigid pose of an inner flat port

Hu's Proposition 4.2 provides one radial eigenfunction at angular frequency $2$ and a scalar border. The nonlinear problem is posed with reflection and half-turn symmetry. Its solution has a centered horizontal inner port. Odd modes require an enlarged inverse problem. [Hu, §§2–4 and 9](https://hexagonmath.org/pdf/2611.00534v1).

## An explicit simultaneous central resonance

In the solvable central oscillator of §4.5, take $A=7/5$ and $a^2=18/5$. Then $a^2-A=11/5>0$. The positive increasing radius in Lemma 4.5 applies with the new constants by the same integral formula. The energies on the complete $X$ line are
$$
E_{m,j}=j(2m+1)+(18-7j^2)/5.
$$
At a zero, $j$ divides $18$. Checking its six positive divisors gives exactly $(j,m)=(2,0),(3,1),(18,12)$. Every other eigenvalue at positive integer frequency has absolute value at least $1/5$.

One can preserve the first two zero eigenvalues while moving the third on the untruncated central model. Keep its coefficient $P=e^{-2aX}$ fixed and change its potential $\rho=A-X^2$ by three smooth compactly supported functions. The derivative of the simple eigenvalue in sector $j$ is the integral of the perturbation against $-j^2|\phi_j|^2$. For the three zero eigenvalues these three functions are independent on every interval. Indeed their analytic continuations are nonzero polynomials times $e^{-2X^2},e^{-3X^2},e^{-18X^2}$, respectively. Choose three points giving an invertible evaluation matrix and use sufficiently narrow normalized bumps at these points. The inverse function theorem now prescribes the three eigenvalues $(0,0,\delta)$ for sufficiently small $\delta$. This finite statement supplies no uniform spectral gap at the remaining frequencies after perturbation. To obtain an actual donor one still needs the two accumulating tails, matching and parameter transversality there, estimates for all odd frequencies and a nonlinear inverse respecting both chosen amplitudes.

The unperturbed central travel angle is rational in units of $\pi$, since $T=\int_{-\sqrt A}^{\sqrt A}\sqrt{A-X^2}\,dX=7\pi/10$. The same finite construction can impose an irrational travel angle. Choose the first three bumps outside the closed turning interval and a fourth strictly inside it. The derivative of $T$ on the first three is zero. On the fourth it is $\int \delta\rho/(2\sqrt{\rho})\,dX$, which is nonzero for a positive bump. The resulting four-by-four derivative is invertible. One may prescribe $(E_{0,2},E_{1,3},E_{12,18},T)=(0,0,\delta,\pi(7/10+\eta\sqrt2))$ for small nonzero rational $\eta$ and small $\delta$. No turning endpoint moves under these supported perturbations. This supplies one central travel angle with a quadratic-irrational Diophantine bound. It does not supply the all-frequency matching inverse on the complete annulus.

For direct quadrature before perturbation choose $a=\sqrt{18/5}$ and $\alpha=8/5$. The radial coordinate and profiles in Hu's Lemmas 4.3 and 4.5 are
$
r(X)=e^{aX-X^2/2}\int_0^\infty t^{\alpha-1}e^{-t^2/2+\sqrt2Xt}\,dt,\quad w(r(X))=\lambda e^{-2aX}r_X,\quad u_X=\lambda e^{-2aX}r_X^2,
$
with $\lambda>0$, together with $f_2=e^{aX-X^2}$ and $f_3=Xe^{aX-3X^2/2}$ up to constant factors. The full central model has limiting radii zero and infinity. Only an actual bounded radial subinterval followed by the two matched tails supplies the finite flat ports.

## A quadratic port test that uses only the two first-order world fields

Use Cartesian material on an annulus $r_-<r<r_+$. Write the reference embedding as $(x,u(r))$ with $w=u'>0$ on the active interval and a flat extension at each end. Suppose a two-parameter isometric construction is twice differentiable in its parameters at this reference. It may vary the radial target metric. Both angular frequencies below are measured in a fixed material chart. Fix the outer rigid pose. Take real reflection-even first variations with vertical components $f_j(r)\cos j\theta$, $j=2,3$. Compact endpoint data eliminate exterior rigid motions. Their complete first-order world fields are
$$
Y_j=A_j\cos j\theta\,e_r-(A_j/j)\sin j\theta\,e_\theta+ f_j\cos j\theta\,e_z,\qquad
A_j=\frac{rw f_j'-j^2w f_j}{j^2-1}.
$$
The linear metric equation yields the displayed formula and $A_j'=-wf_j'$. Their consistency is exactly $(wf_j')'=j^2w'f_j/r$. Define $E=-\operatorname{sym}((DY_2)^TDY_3)$, with $\operatorname{sym}M=(M+M^T)/2$ and the material derivatives in the Euclidean orthonormal polar frame. Denote its frequency-one components by $E_{rr}^{(1)}=P\cos\theta$, $E_{r\theta}^{(1)}=Q\sin\theta$ and $E_{\theta\theta}^{(1)}=T\cos\theta$. This tensor is computed from the first variations alone. The mixed derivative of a radial target has zero frequency-one component.

Let the corresponding mixed variation of world position be $a\cos\theta\,e_r+b\sin\theta\,e_\theta+h\cos\theta\,e_z$ in this sector, with no factorial in the mixed derivative. Differentiating the three metric components gives
$$
 a'+wh'=P,\qquad a+b=rT,\qquad b'=2Q+T+wh/r.
$$
In particular $(h/r)'=(P+2Q-rT')/(rw)$. With $P,Q,T$ vanishing at the ends and outer pose fixed, the inner plate has a linear height $\tau r\cos\theta$ and horizontal displacement $c\,e_x$ in this mixed derivative. Its two coefficients are
$$
\tau=-\int_{r_-}^{r_+}\!\frac{P+2Q-rT'}{rw}\,dr,\qquad
c=\int_{r_-}^{r_+}\!\left[2Q+T-\frac{u(r)-u(r_-)}{rw}(P+2Q-rT')\right]dr .
$$
Integrate $(h/r)'$ from the fixed exterior and then integrate $b'$, using $b(r_-)=-c$. Absolute integrability of the quotients suffices. Otherwise use limits on truncated intervals from the original differential identities when justified by the actual end data. A horizontal inner port requires $\tau=0$. Allowing the inner planar face to tilt makes its relative axis another physical pose variable. Proving existence of a true asymmetric nonlinear donor, a nonzero coefficient for its actual matched profiles and sufficient finite amplitude and reach are three further requirements.

## A quantitative bound on an eccentric horizontal port

For a genuine donor with both plates horizontal let $P_0$ denote the normalized planar development, equal to $x$ outside radius $r_+$ and to $R_\gamma x+c_0$ inside radius $r_-$. The circular mean of $P_0-x$ is $c_0$ on the inside and zero on the outside. Cauchy–Schwarz with radial weight $r$ and the trace of the pullback metric give
$$
\frac{2\pi|c_0|^2}{\log(r_+/r_-)}\le\int |D(P_0-x)|_F^2
=\int (|Du|^2-|Dz|^2).
$$
At angular phase $\phi$ the compensated displacement of this horizontal plate is $(R_{-\phi}-I)c_0$, since $R_\gamma$ commutes with a planar rotation. This concerns the material displacement of this plate. The entire installed closed body still needs both signed material comparisons, unmarked image motion and its own uniform tube.
