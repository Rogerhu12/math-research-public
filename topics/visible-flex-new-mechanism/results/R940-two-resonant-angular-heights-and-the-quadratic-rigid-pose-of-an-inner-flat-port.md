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

## Exact cancellation of the horizontal products

Write $a=A_2$ and $b=A_3$ for the two radial coefficients of the first-order horizontal fields. Their equations give $a''=(w'/w)(a'+3a/r)$ and $b''=(w'/w)(b'+8b/r)$. For the contribution from the horizontal dot products alone, angular projection of the two polar derivatives gives
$$
P_h=-7a'b'/12,\quad 2Q_h=(4a'b/3-3ab'/4)/r,\quad T_h=-2ab/r^2.
$$
For $S=(-4a'b/3+3ab'/4)/(rw)+2ab/(r^2w)$, differentiation using the two preceding equations yields
$$
(P_h+2Q_h-rT_h')/(rw)=S',\qquad 2Q_h+T_h=-wS .
$$
Thus this entire contribution to $(\tau,c)$ on a truncated interval $[a_0,b_0]$ is $(S(a_0)-S(b_0),-[u(b_0)-u(a_0)]S(b_0))$. On true flat ends $S$ tends to zero if $f_j,f'_j$ are bounded: both $A_j$ and $A'_j$ are $w$ times bounded factors. The only surviving terms come from the vertical products:
$$
 P_v=-f'_2 f'_3/2,\qquad 2Q_v=(3f'_2f_3-2f_2 f'_3)/(2r),\qquad T_v=-3f_2 f_3/r^2 .
$$
Consequently replacing $w$ by $\lambda w$ at the radial **linearized reference** gives $\tau(\lambda)=\tau(1)/\lambda$ and $c(\lambda)=c(1)$ for these normalized height variations. These identities give coefficients of a possible two-parameter branch. They do not grant an interval of nonlinear amplitudes.

## A lever limit independent of the size of the attached rigid cap

For a genuine inclined inner plate with unit normal $n$ at angle $\alpha\le\pi/2$ to the outer axis $e$, let $b_0$ be its center and $c_0$ the horizontal component of $b_0$ relative to the axis. Under the compensated angular phase $\phi$ the relative rigid rotation is $R_e(-\phi)R_n(\phi)$. Its quaternion has scalar part $1-2\sin^2(\phi/2)\sin^2(\alpha/2)\ge0$. Its angle $\delta$ therefore satisfies $\sin(\delta/4)=|\sin(\phi/2)|\sin(\alpha/2)$. The center translates by a distance $2|c_0\sin(\phi/2)|$. Choose as a comparison rigid motion the half-angle rotation about $b_0$ followed by half the center translation. Every inner and outer rigid material point lies within initial diameter $D$ of $b_0$, since this center is in the convex hull of its joining circle. If $\eta_\phi$ bounds the actual compensated material displacement on the active annulus, then
$$
 \frac{\delta_{\mathrm{mat}}(\phi)}D\le
 \frac{\eta_\phi}D+
 |\sin(\phi/2)|\left[\frac{|c_0|}D+2\sin(\alpha/2)\right].
$$
This upper bound uses one actual ambient rigid comparison. It applies with an arbitrarily large rigid cap. In the limit of negligible relative eccentricity and active-annulus displacement, a relative tilt of at least $2\arcsin(0.15)$ is necessary for the required material ratio.

## A central model with a spectral gap at every other integer frequency

There is also a central profile with the two desired kernels, an irrational travel angle and a uniform spectral gap on their complement in **all** positive integer sectors. This concerns the whole-line central operator. The finite-radius flat tails and the nonlinear inversion remain separate.

Set $B=a^2=18/5$ and take $N=25k^2$ for a sufficiently large positive integer $k$. Let $A_N=\sqrt{49/25+1/N}=\sqrt{49k^2+1}/(5k)$. The square lies strictly between successive integer squares after multiplication by $25k^2$, so $A_N$ is irrational. The unperturbed operator is
$$
H_{j,N}=-\partial_X^2+B+j^2(X^2-A_N).
$$
Place the three independent bumps used above in one compact interval in $X>2$, strictly outside the two turning points. The three-by-three derivative at $A=7/5$ is invertible there by the same analytic independence. With $A_N-7/5=O(1/N)$, the smooth implicit function theorem gives a potential perturbation $v_N$ with every fixed smooth norm $O(1/N)$, supported on these bumps, such that the three specified eigenvalues of $H_{j,N}-j^2v_N$ are $0,0,1/N$. The turning interval is unchanged and its travel angle is $\pi A_N/2$. A quadratic irrational has the required Diophantine lower bound. The radius solves $r''=2ar'-(A_N-X^2+v_N)r$. Before the supported perturbation it is the positive increasing radius of Lemma 4.5, since $B-A_N>0$. On $X>2$ the coefficient $X^2-A_N-v_N$ is positive. Its solution preserves $r,r'>0$ thereafter.

Here is the all-frequency check. For $j\le N^{1/4}$, the min-max change from the rational central model, including both $A_N-7/5$ and $v_N$, is at most $Cj^2/N$. For sufficiently large $N$ every previously nonzero energy remains separated from zero. The three previously zero energies were set individually.

For $j>N^{1/4}$, the unperturbed energy $e=j(2m+1)+B-j^2A_N$ cannot vanish. For $|e|\le1$, the nonzero rational number $(j(2m+1)+B)^2-j^4A_N^2$ has denominator dividing $25N$. Dividing by the positive sum of its two square roots gives $|e|\ge c/(Nj^2)$, with an absolute $c>0$ here. To control the entire path $H_{j,N}-t j^2v_N$, take a smooth bounded nonnegative function $d$ which is zero up to a point strictly to the right of the right turning point, positive on the bump interval, and constant after it. Choose its increasing part in the fixed forbidden region and $|d'|$ small enough that $X^2-A_N-tv_N-(d')^2$ has a fixed positive lower bound there. For a normalized eigenfunction with $|e(t)|\le1$, the exact integration-by-parts identity is
$$
0=\int |(e^{jd}\psi)'|^2+
\int [B+j^2(X^2-A_N-tv_N)-e(t)-j^2(d')^2]e^{2jd}|\psi|^2 .
$$
The negative contribution is bounded by $Cj^2$ where $d=0$. On the bump interval this proves $\int |\psi|^2\le C e^{-c_1j}$. The eigenvalue derivative along the path has absolute value at most $Cj^2e^{-c_1j}/N$. This is smaller than half $c/(Nj^2)$ for all $j>N^{1/4}$ once $N$ is large. A branch starting outside $[-1,1]$ also cannot reach zero because it must travel from an endpoint of that interval with the same derivative bound.

Finally, for each fixed chosen $N$ the unperturbed large-$j$ gap is uniform. The number $A_N^2 j^2-(2m+1)^2$ belongs to $(25N)^{-1}\mathbb Z$. If a sequence of energies tended to zero with $j\to\infty$, it would converge instead to $2A_N B$, by writing $2m+1=jA_N+(e-B)/j$. The limiting number is irrational, at positive distance from this fixed lattice. The exponentially small large-$j$ perturbation preserves the uniform gap. The finitely many remaining sectors have discrete simple spectra, including the selected $1/N$ at frequency eighteen. Removing the two specified zero eigenfunctions therefore leaves a bounded inverse in the direct sum of the positive integer angular sectors of the central line model.
