# Whole-sphere material registration by conformal transport and area centering

Let $g$ be the material metric on a smooth sphere. A time-dependent registration changes the correspondence of the material points. It therefore changes the labelled displacement even when each spatial image and its reach stay fixed. The two orthogonal groups below have different meanings. One acts on a unit sphere used for material coordinates. The other acts on Euclidean positions in the definition of the task's displacement.

## Removing the two shear components along a physical path

For a smooth curve of positive definite metrics $h_t$ define
$$
 {\cal P}_h V=\tfrac12{\cal L}_Vh-\tfrac12(\operatorname{div}_hV)h .
$$
Given $h_t=X_t^*e$ from an actual smooth closed immersion, solve, at each time,
$$
 {\cal P}_{h_t} V_t=-\tfrac12(\dot h_t)^0,\qquad
 \dot\Phi_t=V_t\circ\Phi_t,\quad\Phi_0=\mathrm{id}.                 \tag{1}
$$
The superscript takes the trace-free part for the current metric. This first-order elliptic operator is onto on the sphere. In a local isothermal coordinate its formal adjoint on trace-free symmetric tensors is minus divergence. Trace-free divergence-free tensors have holomorphic quadratic differentials for their two real coefficients. In the complex plane coordinate of the sphere such a coefficient is entire and is $O(|z|^{-4})$ at infinity, hence is zero. The Fredholm alternative and elliptic regularity give a smooth solution for smooth data. The kernel consists of the six real conformal Killing fields. For smooth positive metrics depending smoothly on time choose the solution perpendicular to this kernel. Smooth dependence follows by inverting the elliptic normal operator on the perpendicular space: on compact time intervals its first positive eigenvalue is separated from zero locally, and the zero eigenprojection is smooth there by the resolvent formula. Adding any smooth path of kernel fields is also permitted. The flow exists globally on the compact sphere.

Write $\gamma_t=\tfrac12\operatorname{tr}_{h_t}\dot h_t+\operatorname{div}_{h_t}V_t$. Differentiating the pullback in (1) gives the following identity at the actual material labels:
$$
 \Phi_t^* h_t=\exp\!\left(\int_0^t\gamma_s\circ\Phi_s\,ds\right)h_0 .       \tag{2}
$$
In particular, when $h_0=g$, every metric error in this family is a scalar multiple of $g$. Testing the supremum of the absolute scalar change tests the full relative Gram operator, also in coordinates with a nonzero mixed term. The images, rolling radii and unlabelled rigidity distances of $X_t\circ\Phi_t$ are those of $X_t$. The labelled motion is computed afresh from $X_t(\Phi_t(p))$ and $X_0(p)$. A prescribed different $g$ can be handled first by applying (1) to the positive metric segment from $g$ to $h_0$ and keeping the resulting initial scalar factor and initial registration. An independently fixed initial labelled pose must agree with that registration.

For a numerical velocity $\widetilde V$, define $R=(\dot h+{\cal L}_{\widetilde V}h)^0$ and use the corresponding $\widetilde\gamma,\widetilde\Phi$. If $\|h^{-1/2}R h^{-1/2}\|_{\rm op}\le e(t)$ everywhere, then for every initially unit material vector the ratio of its squared lengths is between
$$
 \exp\!\int_0^t(\widetilde\gamma_s\circ\widetilde\Phi_s-e(s))\,ds
 \quad\text{and}\quad
 \exp\!\int_0^t(\widetilde\gamma_s\circ\widetilde\Phi_s+e(s))\,ds .
$$
Indeed the logarithmic derivative of this squared length is its scalar rate plus the Rayleigh quotient of $R$. This bound requires a cover of the actual space-time domain. A globally smooth fitted velocity yields a diffeomorphism independently of any discrete matrix rank. Its finite residual and the direct three Gram readings measure the accuracy. The smooth argument for (1) imposes no extra regularity prerequisite on a direct $C^2$ candidate with an independently constructed smooth material map. R213 already treats the exact linearized tangential and normal equations on a marked rotational annulus. The present construction uses the whole genus-zero material manifold and permits moving every label.

## An intrinsic area gauge for the remaining global degrees of freedom

For two smooth metrics on the whole sphere choose round conformal coordinates by uniformization and write the resulting metrics as $g_j=\lambda_j g_*$, with positive scalar $\lambda_j$. Set $d\sigma=dA_*/(4\pi)$ and let $\mu_j=dA_{g_j}/A_{g_j}$ in these coordinates. Postcompose the coordinates with a Möbius map so that
$$
 \int_{S^2}p\,d\mu_j(p)=0 .
$$
This normalization exists and is unique up to round rotations for oriented charts, or orthogonal maps if their orientations are free. Apply the conformal barycenter theorem to the smooth positive area probability. Sending its hyperbolic barycenter to the origin gives zero ordinary Euclidean first moment at infinity. The stabilizer of the origin acts by rotations. This use of conformal barycenters and their numerical computation is established in [Douady and Earle, §2](https://doi.org/10.1007/BF02392590) and [Cantarella and Schumacher](https://doi.org/10.1137/21M1449282).

Every exact isometry between the two surfaces is a conformal or anticonformal map in the round charts. It preserves the normalized areas, so it preserves their centered barycenters and reduces to a single $Q\in O(3)$ in these charts. Conversely a material $Q$ is an exact isometry precisely when $\lambda_1(Qp)=\lambda_0(p)$ everywhere. The total areas are included in the unnormalized $\lambda_j$. Any chosen material rotation gives an actual candidate, with relative metric error exactly $\sup_p|\lambda_1(Qp)/\lambda_0(p)-1|$. A path starting at the identity uses a continuous path of material rotations in consistently oriented charts. Finite, unrelated pose selections need not have that continuity. Registration by a time-dependent rigid motion in the *ambient* space is still minimized independently at each time.

For smoothly changing centered measures, the three boost parameters have an explicit instantaneous solve. If $\dot\mu=s\mu$ with $\int s\,d\mu=0$ and the new coordinate is pushed forward with velocity $b-(b\cdot p)p$, differentiating its first moment gives
$$
 \left(I-\int pp^T\,d\mu\right)b=-\int ps\,d\mu .
$$
The matrix is positive definite for a positive area density on the full sphere. Rotation velocities contribute zero to this first moment. This formula can enforce centering during a genuine material flow.

## A quantitative reduction for arbitrary near-isometric registrations

Let $\phi:S^2\to S^2$ be any $C^1$ diffeomorphism between the two centered charts, with $(1-\eta)g_0\le\phi^*g_1\le(1+\eta)g_0$, $0\le\eta<1$. It may have shear and either orientation. Define
$$
 K=\sqrt{(1+\eta)/(1-\eta)},\quad
 d=\tfrac12\sqrt{K+K^{-1}-2},\quad
 E=d\sqrt{1+\tfrac52(1+\sqrt3)^2},
 \quad c=1-\lambda_{\max}\!\int pp^T\,d\mu_1>0.
$$
Put $w_0=d\mu_0/d\sigma$, $s=(\eta+\|w_0\|_2 E)/(1-\eta)$. If $s<c/2$, set $r=s/(c-s)$. There exists a *single* material $Q\in O(3)$ with
$$
 \|\phi(p)-Qp\|_{L^2(\sigma)}
 \le E+\frac{2r}{1+\sqrt{1-r^2}}=:\varepsilon .                    \tag{3}
$$
All point differences here are Euclidean chord differences on the unit sphere.

To prove (3), choose a target Möbius map $L$ which centers $\phi_*\sigma$, and put $w=L\circ\phi$. The round singular value ratio of $dw$ is at most $K$, because both endpoint metric factors and $L$ are conformal. The absolute Jacobian of a diffeomorphism integrates to one with the round probability measure. Consequently
$$
 \int|dw|^2\,d\sigma\le K+K^{-1},\qquad \int w\,d\sigma=0,\qquad |w|=1.
$$
The orthogonal projection onto the first spherical harmonics is $Ap$ for a real matrix $A$. The eigenvalues of the round negative Laplacian on the first and later nonconstant harmonics are $2$ and at least $6$. Therefore $\|w-Ap\|_2\le d$. Moreover $\|A\|_{\rm op}\le\|A\|_F\le\sqrt3$ since $\int|Ap|^2=\|A\|_F^2/3\le1$. The unit-length constraint gives
$$
 \|p^T(A^TA-I)p\|_2\le(1+\sqrt3)d,\qquad
 \int (p^TSp)^2\,d\sigma=\big[(\operatorname{tr}S)^2+2\|S\|_F^2\big]/15
$$
for symmetric $S$. The moment identity follows from rotational symmetry and $\int p_3^4\,d\sigma=1/5$. A nearest orthogonal matrix $Q_0$ to $A$ has $\|A-Q_0\|_F\le\|A^TA-I\|_F$ by singular values, also for singular $A$. Orthogonality of the first-harmonic residual gives $\|w-Q_0p\|_2\le E$.

Let $J=dA_{\phi^*g_1}/dA_{g_0}\in[1-\eta,1+\eta]$. Its $\mu_0$ mean is at least $1-\eta$. The centered area gauge of $\mu_0$ implies
$$
 \left|\int Ly\,d\mu_1\right|
 =\left|\int Jw\,d\mu_0\right|/\int J\,d\mu_0
 \le (\eta+\|w_0\|_2 E)/(1-\eta).
$$
Decompose $L$ as rotations and a boost of speed $r_L\in[0,1)$ along an axis. On the axial coordinate $z$ it acts as $(z+r_L)/(1+r_L z)$. Rotations keep the area measure centered and preserve the spectrum of its second moment. As $\int z\,d\mu_1=0$ after any source rotation, the axial mean after the boost is at least $r_Lc/(1+r_L)$. Thus $r_L\le r$ when $s<c/2$. A boost and its inverse differ uniformly from the identity by at most $2r_L/(1+\sqrt{1-r_L^2})$ in chord distance. For example write the polar half-angle tangent as $t$ so the boost scales it by $\exp(\pm\operatorname{arctanh} r_L)$, then maximize the chord over $t\ge0$. Undoing $L$ proves (3).

There is also a uniform all-label conclusion. Set
$$
 L_c=\tfrac\pi2\left(1+\sqrt{(1+\eta)\max\lambda_0/\min\lambda_1}\right).
$$
The chord-valued scalar $|\phi(p)-Qp|$ is $L_c$-Lipschitz for chord distance, by the round differential bound and the ratio of spherical distance to chord. If its maximum is $m$, it is at least $m/2$ on a chord disk of radius $m/(2L_c)$. Such a disk has round probability area $m^2/(16L_c^2)$. Hence
$$
 \sup_p|\phi(p)-Qp|\le\min(2,\sqrt{8L_c\varepsilon}).              \tag{4}
$$
A bound strictly below two forces $Q$ to have the degree of $\phi$ by the normalized straight-line homotopy. It need not select a unique $Q$. If $Y_1$ denotes the physical embedding in the second centered chart, replacing $\phi$ by this $Q$ changes the rigidly registered physical displacement by at most $\operatorname{Lip}_{\rm chord}(Y_1)\sqrt{8L_c\varepsilon}$, by the triangle inequality before and after the ambient infimum. These are uniform continuum implications. If (3) has no nontrivial boost bound, the orientation-agnostic two-unit chord bound still holds. Finite quadrature, estimated conformal factors or a sampled $D$ do not certify a motion threshold.

For an actual trial, fitting the force in (1), reconstructing a smooth material map and taking Cartesian derivatives at its true displaced labels tests a physical family. A pure registration leaves both the image reach and the quotient between the unlabelled images unchanged. The global area normalization, the scalar strain and the labelled displacement must all refer to the same physical input and fixed metric.
