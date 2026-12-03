# One physical coordinate change repairs the two true rims for every material phase

Let the unmarked closed torus, its genuine protected band \(P(s,u)\), its complementary annulus, and its noncritical harmonic condenser satisfy the regularity hypotheses of the [whole-complement criterion](whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md). The collars on the two exterior sides admit \(C^2\) extensions of the actual material coordinates \((s,u)\). This hypothesis holds for the specified clamped smooth exterior perturbations and the flat-ended true shoulders. Put
\[
 A=\operatorname{cap}(D),\qquad q=\log|\nabla H|^2,\qquad
 \Omega=\sup_{0\le t\le1}\operatorname{osc}_{H=t}q,\qquad
 v=e^{\Omega/2}-1,\qquad d_0=(5+2A)v .
\]
If \(d_0<1\), then for every \(\sigma>0\) there exists a *single* \(C^2\) periodic material action \(\Phi_h\) which advances all protected labels by \(s\mapsto s+Lh\) and whose full relative metric eigenvalues for all real \(h\) obey
\[
 \max|\log\lambda(g^{-1}\Phi_h^*g)|
 \ \le\ \Omega+2\log\frac{1+d_0}{1-d_0}+\sigma .
\]
In particular a strict bound on the right without \(\sigma\), below \(\log(1+10^{-6})\), suffices for the full closed-family metric threshold. The [energy inequality in the same criterion](whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md) gives one possible route to an upper bound for \(\Omega\), if its independent continuum constants are known. On the prescribed phase interval, the construction preserves the actual plateau motions used by the five physical marks. The periodic action asserted for every real phase in this theorem is the unmarked action. It leaves reach and diameter to the existing separate tests on the selected geometry and ensuing tiny insertions. No upper bound on \(\Omega\) at this scale has been obtained for the returned physical candidates.

## The two true boundary derivatives

On the complementary annulus choose oriented harmonic coordinates \(x\bmod A,\ y=H\) with \(dx=*dH\). Its metric is \(e^{-q}(dx^2+dy^2)\). Each rim has material arclength \(e\,ds\), \(e=\sqrt{1+i^2}\). Write \(h(s)=\partial_u H(s,\pm i)>0\) in the two actual material collars. The orientations at both ends give \(\int_0^L e h(s)\,ds=A\), \(dx=e h(s)\,ds,\ dy=h(s)\,du\) *at each rim*. The last one-forms are equalities on the full tangent plane: \(H_s=0\), while \(\partial_u\) is the unit normal in the surface and is perpendicular to \(\partial_s\). The metric and these directions agree across the protected seam. Boundary \(q=2\log h\), so
\[
 e^{-\Omega/2}\le k(s)=A/(Leh(s))\le e^{\Omega/2},\qquad |k(s)-1|\le v.
\]

The actual target coordinates \(C_\pm\) on the exterior sides of the two collars have angular coordinate \(As/L+c_\pm\). The transverse component is \((A/L)(\operatorname{arsinh}u-\operatorname{arsinh}(\pm i))+y_\pm\), with \(y_+=0,\ y_-=1\). They extend the genuine protected coordinates. Their derivative at each rim, in the flat \((x,y)\) chart, is \(k(s)I\). Their boundary angular maps have lifts \(x+e_\pm(x)\), with \(e_\pm\) periodic of period \(A\), \(|e_\pm'|\le v\). The arbitrary angle constants \(c_\pm\) may be chosen separately. The oscillation of \(e_\pm\) is at most \(Av/2\) by the shorter arc on the period circle. Centering the lifts therefore gives \(\|e_\pm\|_\infty\le Av/4\).

## A common cylinder diffeomorphism

Choose smooth disjoint cutoffs \(\zeta_\pm(y)\) equal to one near their respective boundary values and to zero away from the corresponding ends, with \(|\zeta_\pm'|\le8\). Such profiles fit inside strips of width \(1/2\), for example by smoothing a piecewise linear taper with transition width \(1/3\) and leaving flat end intervals. Form
\[
 D_b(x,y)=(x+\zeta_+(y)e_+(x)+\zeta_-(y)e_-(x),\,y).
\]
The Euclidean operator norm of \(DD_b-I\) is bounded by \(v+8Av/4=(1+2A)v\). This preliminary correction supplies the two true angular traces. To match the transverse derivative and all higher boundary data achievable from the \(C^2\) charts, keep the full \(C_\pm\) near each rim. Indeed \(C_\pm-D_b=0\) there and its derivative is \(\operatorname{diag}(0,k-1)\) exactly at the boundary. For every \(\eta>0\) there is a common \(\epsilon>0\) so that, in the \(\epsilon\)-strip at either end,
\[
 \|D(C_\pm-D_b)\|\le v+\eta,\qquad
 |C_\pm-D_b|\le (v+\eta)\operatorname{dist}(y,\{0,1\}).
\]
These estimates use compactness and continuity of the first derivatives, with continuous periodic lifts of their angular differences. Multiply each difference by a smooth cutoff \(\theta_\pm\) equal to one near its rim, supported in its \(\epsilon\)-strip, \(0\le\theta_\pm\le1,\ |\theta_\pm'|\le3/\epsilon\). For
\[
 D=D_b+\theta_+(C_+-D_b)+\theta_-(C_--D_b)
\]
one obtains \(\|DD-I\|\le d=d_0+4\eta\) and \(|D_y^{\rm value}-y|\le(v+\eta)\epsilon\), where \(D_y^{\rm value}\) denotes the second coordinate value. Take \(\eta\) small enough that \(d<1\). For fixed \(x\) that second coordinate increases from zero to one since its \(y\)-derivative is positive. The map has positive Jacobian, carries both boundary circles bijectively and has period degree one. A proper local diffeomorphism with this degree is a diffeomorphism of the closed cylinder. Alternatively its periodic lift differs from the identity by a \(d\)-Lipschitz function on the convex infinite strip, which directly gives injectivity, and the boundary and local orientation give surjectivity. The chart equals the full \(C^2\) true material coordinates on open one-sided rim neighborhoods.

Conjugate the translation of the angular coordinate by \(D\):
\(\Phi_h=D^{-1}\circ[(x,y)\mapsto(x+Ah,y)]\circ D\).
Inside the protected band continue it by \((s,u)\mapsto(s+Lh,u)\). In the genuine collars the two formulas already give that same physical expression on an open neighborhood. If a single displayed chart on the protected band is desired, take angular coordinate \(As/L+c(u)\) with a smooth \(c(u)\) equal to each selected constant on its entire end collar, and transverse coordinate proportional to \(\operatorname{arsinh}u\) with its appropriate end offset modulo \(1+2(A/L)\operatorname{arsinh}i\). Its translation still gives exactly \(s\mapsto s+Lh\) at every fixed \(u\). The corrected exterior coordinate fixes both boundary height values, so its translations preserve each rim and never cross either seam. The original exterior harmonic function need not extend as a harmonic potential for this approximate construction, and its modulus of continuity below is taken only in the closed complement. This gives a \(C^2\) action and continuity in the \(C^2\) topology in \(h\), including at the joins. All phases use this one coordinate correction.

For a complementary point and its translate, the original \(y\) values differ by at most \(2(v+\eta)\epsilon\). Let \(\omega(\epsilon')\) be the uniform \(y\)-modulus of \(q\) at fixed original \(x\). Their log-conformal factors differ by at most \(\Omega+\omega(2(v+\eta)\epsilon)\). The derivative of the Euclidean conjugated translation has singular values between \((1-d)/(1+d)\) and \((1+d)/(1-d)\). Using the actual metric \(e^{-q}(dx^2+dy^2)\) gives total log-eigenvalue bound
\[
 \Omega+\omega(2(v+\eta)\epsilon)+2\log((1+d)/(1-d)).
\]
First reduce \(\eta\), then reduce \(\epsilon\) as needed; smaller strips preserve the derivative estimate. This proves the stated strict-budget version for the whole time interval, and in fact for the full circle of times. The protected metric is exactly invariant.

## Passing from varying trial shapes to one fixed metric

There is a separate conditional compactness implication. Suppose a sequence of unmarked embeddings on one fixed material torus, identical on the genuine protected open band, converges in \(C^{2,\alpha}\) to a regular embedded \(X_\infty\) satisfying the common collar assumptions. Suppose its whole-complement variances for a fixed positive weight tend to zero. Pull the condensers back to the same annulus in the fixed material torus. Uniform ellipticity and convergence of the metric coefficients in \(C^{1,\alpha}\), fixed boundary values and boundary Schauder estimates imply convergence of the condensers in \(C^1\) up to both rims. The limit is the unique condenser on \(X_\infty\). More explicitly, local Schauder estimates in a fixed finite atlas and the maximum principle bound the solutions in \(C^{2,\alpha'}\) for \(0<\alpha'<\alpha\); every converging subsequence solves the limit weak equation and uniqueness identifies the same limit. Its gradient has a positive minimum by the annular noncritical result. Its conjugate coordinates and the period-normalized angular maps therefore converge in \(C^1\), after choosing a common base angle; this follows by integration of the converging closed forms along the fixed cut annulus and inversion with uniformly nonsingular Jacobians. The functions \(\log Q_n\) in these normalized coordinates, their circle means, and the capacities converge uniformly. Consequently \(J(X_\infty)=0\).

The exact whole-complement gluing theorem on \(X_\infty\) now supplies an actual fixed initial metric with timewise exact isometry. This conclusion does not require compactness of any increasingly narrow numerical collar corrections. Uniform strict post-limit reach, diameter and material reserves sufficient for the five small transported marks are additional hypotheses; they cannot be replaced by small exterior variance. No sequence with these compactness and geometry properties is presently supplied.

## The separate fixed-metric refinement requirement

The displayed small-oscillation bound alone addresses the all-space, all-time error threshold. For a fixed carrier with nonzero intrinsic oscillation, refining its mesh or shrinking the coordinate-repair strips does not remove that intrinsic error. This theorem alone therefore does not meet the topic's additional requirement of approximation to an exact solution at one fixed metric and fixed parameters. That requirement needs an actual exact carrier or a justified exact-solution mechanism, such as the conditional limit construction above with all its hypotheses supplied. Successive unconstrained trial shapes carry different metrics and are not a verification of that fixed-metric convergence.
