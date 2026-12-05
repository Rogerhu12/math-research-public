# R434. Three independent true waist conditions on a finite negative collar

**Proved, intermediate.** A fixed fourfold polar disk with the macroscopic support and normal-ball margins of [the fourfold construction](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-polar.md) admits a fixed positive-width annulus of negative Gaussian curvature. Three radial curvature controls in that annulus give a submersion onto the terminal meridian radius derivative $u=w'$ and the sine Fourier coefficients $M_4,M_8$ of the actual orthonormal mixed second form. All three components may therefore be prescribed in an open neighborhood of the attained triple, while retaining $K<0$ in the controlled portion, the whole-disk $.16$ ordered normal balls, and the whole-image $\pi/4$ support difference $>.3208$. The widths and negative curvature are fixed independently of any later small-pole surgery. This local neighborhood has no certified radius reaching a reflected-waist zero. Higher Fourier modes and both closed-surface operations remain open.

## Full nonlinear endpoint map

Set $g=ds^2+w^2d\theta^2$, $u=w'$, with $s$ outward meridian arclength. Write $C,M,L$ for the angular, mixed and meridional orthonormal second form entries, with $L=(K+M^2)/C$. The unrestricted Gauss--Codazzi system is an affine evolution $y'=F(y)+K V(y)$, $y=(w,u,C,M)$, where, for $q=1/C$ and $L_0=M^2q$,
$
 F=(u,0,[M_\theta+u(L_0-C)]/w,\ [(L_0)_\theta-2uM]/w),\qquad
 V=(0,-w,uq/w,q_\theta/w).
$
All angular functions are retained as real analytic functions on the circle. A nonvanishing lower bound on $C$ holds at the actual fourfold aperture, and the Cauchy equations have analytic coefficients there. Local solutions with analytic radial controls and full angular data follow by analytic Cauchy existence, with the small-time uniform majorant of [R429](../results/R429-finite-flat-collar-on-the-visible-exact-polar-disk.md) also allowing compact control parameters as analytic variables. Radial integration of the frame preserves the original Euclidean monodromy by the displayed compatibility equations. Embedding, strict convexity of projected parallels and $N_z>0$ persist on sufficiently small widths; the second form of the *surface* is indefinite on $K<0$.

For $n=4,8$, let $M_n=\pi^{-1}\int_0^{2\pi}M(\theta)\sin(n\theta)\,d\theta$, and write $P(y)=(u,M_4,M_8)$. The terminal reflection conditions include $u=0$ and $M_n=0$ for every $n$. Indeed $\partial_\theta F_s=u e_\theta+wMN$, so $u=0,M\equiv0$ makes the unit meridian direction spatially constant. Fourfold symmetry then makes it vertical. The middle parallel is a plane curve with $F_s$ perpendicular to its plane, giving $C^2$ reflection as in the fourfold disk proof.

## Lie derivatives of the three observed outputs

Use $[X,Y]=DY\,X-DX\,Y$. With $B=[F,V]$, direct differentiation gives
$
 B_w=w,\quad B_u=-u,\quad
 B_C=L_0-C+w^{-2}\{-q_{\theta\theta}-u(Mq^2)_\theta+u^2q\},
$
$
 B_M=w^{-2}\{-(Mq^2)_{\theta\theta}+2u q_\theta\}-2M.
$
For example, the $M$ component uses $\delta q=-q^2\delta C$; the two terms in $ML_0$ cancel, and
$q^2 M_\theta+2Mq q_\theta=(Mq^2)_\theta$.
For $J=[V,B]$, the needed components are
$
 J_u=2w,\qquad
 J_M=\frac{(M^2q^3)_\theta-4q_\theta}{w}
 +\frac{1}{w^3}\!\left\{
 -\tfrac23(q^3)_{\theta\theta\theta}
 +2(q q_\theta^2)_\theta
 +u(Mq^4)_{\theta\theta}
 +2u(Mq^3q_\theta)_\theta-u^2(q^3)_\theta\right\}.
$
These follow by substituting $Vq=-u q^3/w,\ VM=q_\theta/w,\ Vu=-w$ in $B_M$ and subtracting $(Bq)_\theta/w-(Bw)q_\theta/w^2$. Integrating by parts leaves only first angular derivatives inside the Fourier integrands. Thus calculation of $PV,PB,PJ$ requires no differencing of second or third derivatives.

The certified input is the limiting ruled outer rim $w=1.55,u=1/\sqrt{3.4}$. Label a generator by the initial angle $\theta_0$. All its quantities $D,\cos\beta,\sin\beta,\ell,\psi',J_0,J_{\mathrm{area}},N_z$ are the closed formulas of the fourfold disk. To distinguish the area Jacobian from the bracket $J$, use $J_{\mathrm{area}}=\cos\beta+\ell\psi'$. The final material angle is $\theta_1=\theta_0+\sqrt{3.4}\,\delta$, $\delta=\arg(\sqrt{3.4}+\ell e^{i\beta})$. At the controlled entry,
$
 c_1=\cos(\beta-\delta)=\sqrt{\cos^2\beta+w^2-1}/w,\quad
 \sin(\beta-\delta)=\sin\beta/w,\qquad
 \frac{d\theta_1}{d\theta_0}=\frac{J_{\mathrm{area}}}{w c_1}.
$
The last identity is the determinant of the unfolded material endpoint tangent and its ruling direction. The actual angular and mixed fields are
$
 C=\frac{D c_1^2}{N_z\cos\beta\,J_{\mathrm{area}}},\qquad
 M=-C\,\frac{\sin\beta}{w c_1}.
$
In particular the closure coefficients are taken in the terminal material angle $\theta_1$. The integer program integrates over $t=4\theta_0\in[0,\pi]$ by the reflections, with the exact Jacobian above. It differentiates
$q=N_z\cos\beta J_{\mathrm{area}}/(D c_1^2)$ using its logarithmic derivative in $t$ and $q_{\theta_1}=4q_t/(d\theta_1/d\theta_0)$. All real azimuths are covered by 16384 closed cells; the strict denominator and seed-period bounds come from the [polar certificate](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-polar.mjs). The arctangent series in each cell uses $|\tan\delta|<1/2$ and a uniform Taylor remainder. The code gives, rounded out,
$
 522<\det\begin{pmatrix}V_{M_4}&B_{M_4}\\ V_{M_8}&B_{M_8}\end{pmatrix}<707,\qquad
 -2986837<\det(PV,PB,PJ)<-1342413 .
$
The third-bracket sine entries satisfy $ -51430<J_{M_4}<-49097$, $-97666<J_{M_8}<-82886$. All these strict signs pass to one actual small positive-width transition in the original polar construction; the required angular derivatives converge there on smaller complex neighborhoods. This choice is made once.

## Fixed negative curvature and a three-dimensional range

At the resulting actual flat aperture, for a real constant $k$ write $A=F+kV$. Then
$
 [A,V]=B,\qquad [A,[A,V]]=[F,B]+kJ .
$
Consequently $\det(PV,PB,P[A,[A,V]])$ is an affine function of $k$ with the nonzero certified slope. Some arbitrarily small $k<0$ gives a nonzero determinant. Fix one such $k$, small enough that the sectional curvature bound $k_*/N_z<6.25$ persists for $k\le K\le0$ at this aperture. This is possible because the limiting flat aperture has $k_*/N_z<5.8493$, the true positive-width aperture retains strict slack, and $C,N_z$ have positive minima.

Glue a short connector with $K=k(3\xi^2-2\xi^3)$, $0\le\xi\le1$, to the initial flat shoulder. In the scaled Cauchy time the change of the data and their finitely many needed angular derivatives is $O(\epsilon)$ as the physical length $\epsilon$ tends to zero. The determinant for this *fixed* $k$ remains nonzero at the new entrance for a sufficiently small fixed positive $\epsilon$. Both ends have matching $K$; metric and shape Cauchy data give a $C^2$ spatial join. On the controlled interval of length $T>0$ use
$
 K(s)=k+\sum_{j=0}^2 p_j\,\phi_j(s/T),\qquad
 \phi_j(t)=t^{j+1}(1-t).
$
At $p=0$ the control is constantly negative. It remains negative for all sufficiently small control parameters. The Cauchy construction gives the full exact endpoint at $T$.

For completeness, linearizing this true flow gives the $j$-th endpoint column before projection as
$
 T\,D\Phi_A^T\!\left\{\int_0^1\phi_j(t)
 \left(V+Tt[A,V]+\tfrac12T^2t^2[A,[A,V]]+O(T^3)\right)\,dt\right\}
$
at the entrance data. This is variation of constants pulled back by the autonomous local flow $\Phi_A$; two time derivatives of its pulled-back field give the displayed brackets by the chain rule. All estimates use the common local analytic Cauchy solution on slightly smaller angular charts. Alternatively the same expression follows by differentiating its time Taylor recursion with the control parameters included. The $3\times3$ moment matrix $G_{ij}=\int_0^1 t^i\phi_j(t)\,dt$, $0\le i,j\le2$, is the Gram matrix of $1,t,t^2$ with weight $t(1-t)>0$. Applying its inverse to the columns isolates their respective leading orders $T,T^2,T^3/2$; $D\Phi_A^T=I+O(T)$ on these fixed smooth columns. Thus the projected determinant is
$
 \frac{T^6}2\det G\ \det(PV,PB,P[A,[A,V]])+O(T^7).
$
For a fixed sufficiently small $T>0$ it is nonzero. The ordinary three-variable inverse function theorem now proves the stated prescription of the three actual terminal quantities. The new parallels stay strictly convex after horizontal projection, and $k_*/N_z<6.25$ on both appended pieces by small width, small $|k|$, and small parameters. The all-pairs vertical-section proof applies on the resulting convex projected domain. The strict support estimate persists by uniform convergence of the appended disks to the old disk as the two fixed widths are chosen sufficiently small.

The [standalone integer certificate](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-waist-moments.mjs) imports only previously checked R424 interval arithmetic. Its Git blob is `6e4173a3107f32aedd8f741a277be818e8cd3849` and SHA-256 is `f3bf38944579c16e438195bc92599ec5e433038abd95bd8418f69e23e17a6555`.

Successful native stdout SHA-256: `acc0f7f034ded6c3ec0306f5bff692db6f211406c6f450b077a1184ea19684a6`. The strict integer determinant signs are stated above; no existing successful disk certificate is repeated.
