# R937. A global change of material foliation that fixes both hard open collars

This result supplies a different radial foliation for a complete annulus. It preserves the prescribed material coordinates on both hard open collars. It does not assert an isometric embedding or a decrease of the metric error. The construction can initialize a new material design or give a genuine two-dimensional registration on the same fixed target metric.

## 1. A transverse field on the whole free annulus

Use the original material cylinder $A=[0,1]\times(\mathbb R/2\pi\mathbb Z)$ with coordinates $(y,p)$. Protect the entire collars $y\le a$ and $y\ge b$, where $0<a<b<1$. Put $A_f=[a,b]\times S^1$. Choose a smooth positive definite auxiliary metric $k$ on $A_f$ and solve
$$
 \Delta_k u=0,\qquad u(a,p)=0,\quad u(b,p)=1.
$$
The auxiliary metric may be a smooth approximation to the actual induced metric. It is not substituted for the target metric or the actual induced metric in any physical test.

The harmonic solution has no critical point in the annulus. This is the classical annular Dirichlet result stated in Adamowicz and Veronelli, *Isoperimetric inequalities and geometry of level curves of harmonic functions on smooth and singular surfaces*, Calculus of Variations 61, article 2 (2022), [Lemma 2.9](https://doi.org/10.1007/s00526-021-02109-z). No curvature sign is required in that lemma. The boundary Hopf lemma and compactness also give a positive lower bound for $|du|_k$ on the closed smooth annulus. The numerical conjugate-function approach to annular coordinates is described by Hakula, Quach and Rasila, *Conjugate Function Method for Numerical Conformal Mappings*, JCAM 237 (2013), 340–353, [arXiv:1103.4930](https://arxiv.org/abs/1103.4930).

At each free boundary $u_p=0$ and $u_y>0$. Hence $u_y>0$ in two sufficiently narrow free strips. In the interior set
$$
 V_0=\frac{\nabla_k u}{|\nabla_k u|_k^2},\qquad du(V_0)=1.
$$
In the two strips replace $V_0$ smoothly by
$$
 V=(1-\chi)V_0+\chi\,\partial_y,\qquad 0\le\chi\le1,
$$
where $\chi=1$ in a still smaller neighborhood of each free boundary and is zero away from the strips. Then
$$
 du(V)=(1-\chi)+\chi u_y>0.
$$
Extend $V=\partial_y$ across both protected collars. It is a smooth, nowhere zero field on $A$, pointing from the left boundary to the right boundary. On the free annulus $du(V)$ has a positive minimum. Thus every integral curve crosses the free annulus in bounded time and then reaches $y=1$. The construction does not require $V^y>0$ at every interior point.

Let $Z(t,p)$ be the integral curve of $V$ starting at $(0,p)$ at time zero, and let $T(p)$ be its first arrival time at $y=1$. Transversality gives smooth $T$. Uniqueness of the ordinary differential equation prevents intersections, and every point can be followed backwards to the left boundary. Consequently
$$
 (t,p)\longmapsto Z(t,p),\qquad 0\le t\le T(p),
$$
is a global cylinder parametrization. There is a smooth orientation preserving circle diffeomorphism $\psi$ such that
$$
 Z(t,p)=(t,p)\ \text{near the left collar},\qquad
 Z(t,p)=(1+t-T(p),\psi(p))\ \text{near the right collar}.
$$
Its lift satisfies $\psi(p+2\pi)=\psi(p)+2\pi$ and $\psi'(p)>0$.

## 2. Restore both prescribed radial coordinates

Normalizing time by $T(p)$ would change the hard radial labels. The following positive density corrects that problem.

Because $V=\partial_y$ on neighborhoods of the two protected collars, choose constants $c_0>a$ and $c_1>1-b$ such that $c_0+c_1<1$, with $V=\partial_y$ during the initial time interval of length $c_0$ and the final interval of length $c_1$ of every trajectory. These two intervals are disjoint.

Choose smooth nonnegative functions $e_L,e_R$ supported in $[0,c_0)$ and $[0,c_1)$, bounded by one, and identically one on neighborhoods of $[0,a]$ and $[0,1-b]$, respectively. Set
$$
 e(t,p)=e_L(t)+e_R(T(p)-t),\qquad
 I_0(p)=\int_0^{T(p)}e(t,p)\,dt .
$$
The supports are disjoint, so $0\le e\le1$ and $I_0<c_0+c_1<1$. Moreover $T-I_0>0$. Define
$$
 c(p)=\frac{1-I_0(p)}{T(p)-I_0(p)},\qquad
 w(t,p)=e(t,p)+c(p)(1-e(t,p)).
$$
Then $w>0$, $w=1$ on neighborhoods of both protected time intervals, and
$$
 \int_0^{T(p)}w(t,p)\,dt=1.
$$
The strictly increasing function
$$
 r(t,p)=\int_0^t w(v,p)\,dv
$$
has a smooth inverse $t=\tau(r,p)$ for $0\le r\le1$. On the left collar $r=t$. On the right collar $r=1+t-T(p)$, exactly the old coordinate $y$. Thus
$$
 \Phi_0(r,p)=Z(\tau(r,p),p)
$$
equals $(r,p)$ on the left collar and $(r,\psi(p))$ on the right collar. This is a global positive radial foliation. Its intermediate level curves need not be the original harmonic level curves after the time correction.

## 3. Restore both prescribed angular coordinates

Choose a smooth cutoff $q(r)$ equal to zero on a neighborhood of the left protected collar and equal to one on a neighborhood of the right protected collar. For any degree-one lift of $\psi^{-1}$ put
$$
 \kappa_r(\theta)=(1-q(r))\theta+q(r)\psi^{-1}(\theta).
$$
This is a circle diffeomorphism for each $r$, since
$$
 \partial_\theta\kappa_r=(1-q)+q(\psi^{-1})'>0,\qquad
 \kappa_r(\theta+2\pi)=\kappa_r(\theta)+2\pi .
$$
The map
$$
 \Phi(r,\theta)=\Phi_0(r,\kappa_r(\theta))
$$
is a global orientation preserving diffeomorphism of $A$ and is the identity on neighborhoods of **both entire protected collars**. This restores values and all derivatives there. The determinant is positive because it is the composition of the positive crossing-flow chart, the positive inverse time change, and the positive circle map. Angular dependence of $\tau$ or radial dependence of $\kappa$ does not change this conclusion.

Different integer lifts can give different twists in the free annulus. A finite implementation declares its chosen lift. If a continuous deformation of the registration fixing both collars throughout is required, it uses the component of the identity, rather than assuming an arbitrary integer twist belongs to that component.

The theorem uses a smooth auxiliary metric to make the flow smooth. It therefore applies even when the actual spatial surface is only $C^2$: composing that surface with the resulting smooth $\Phi$ remains $C^2$. A finite harmonic solve alone does not prove that its interpolated gradient has no zero. An implementation must either bound the required inequalities for its actual interpolated field, or produce the final registration by a smooth compactly supported flow, whose positivity is addressed below.

## 4. Both endpoint conditions for an exact distance clock are substantive

For comparison, suppose a $C^2$ scalar $s$ on a smooth metric annulus obeys
$$
 |\nabla_hs|_h=1,\qquad s|_{\Gamma_0}=0,\qquad s|_{\Gamma_1}=L.
$$
Differentiating the first equation gives
$$
 \nabla_{\nabla s}\nabla s=0.
$$
Hence its gradient trajectories are unit speed normal geodesics, and $s$ increases at unit speed along them. Every point flows backwards to $\Gamma_0$ and forwards to $\Gamma_1$; uniqueness makes the crossing map injective. The inequality $|ds|_h=1$ gives $s(x)\le d_h(\Gamma_0,x)$, and the backwards trajectory gives the reverse inequality. Thus $s$ is the boundary distance, all right-boundary points occur at the same distance $L$, and this normal flow has no cut or focal failure on the annulus. Conversely, a normal exponential map which is a global regular diffeomorphism on $[0,L]\times\Gamma_0$ and terminates exactly at $\Gamma_1$ supplies this distance clock.

These requirements need not hold for a general candidate. The harmonic crossing construction above does not impose them and does not claim that its corrected radial coordinate has unit gradient.

## 5. True metric jets and complete R937 phase images

Let $X:A\to\mathbb R^3$ be the actual registered phase-zero immersion, and set $Y=X\circ\Phi$. With $J_i^a=\partial_i\Phi^a$ and $Q_{ij}^a=\partial_{ij}\Phi^a$, its true derivatives are
$$
 Y_i=X_aJ_i^a,\qquad
 Y_{ij}=X_{ab}J_i^aJ_j^b+X_aQ_{ij}^a,\qquad
 h_Y=J^th_XJ.
$$
In particular, the $Q$ term cannot be dropped from the physical six-jet. A purely angular change with $y$ fixed leaves the Schur coefficient $E-F^2/G$ unchanged apart from angular composition. A genuine $\Phi$ changes the radial foliation and is not subject to that old-foliation bound.

For R937 the moving block has the actual phase convention
$$
 X_\beta=Q_{-\beta}\circ X\circ S_\beta,\qquad
 S_\beta(y,\theta)=(y,\theta+\beta),
$$
where $Q$ is rotation about the common vertical axis. The other half is reflected in the horizontal plane, which commutes with $Q$. Define the new marked family by
$$
 Y_\beta=Q_{-\beta}\circ X\circ\Phi\circ S_\beta .
$$
Since $\Phi S_\beta$ maps the complete active annulus onto itself,
$$
 Y_\beta(A)=Q_{-\beta}X(A)=X_\beta(A)
$$
for every phase. The hard open collars agree pointwise with the old phase convention, and the rigid and stationary completion is retained. Therefore the **whole closed images at every phase** agree exactly. Diameter, reach, image Hausdorff changes, the rigid-motion quotient of those images, and the two stationary grip disks are preserved as geometric quantities. This transfers only those geometric bounds actually established for the old world, not an unproved global reach bound from samples.

In general $Y_\beta$ is not $X_\beta\circ\Phi$. The correct old-family coordinate map at phase $\beta$ is $S_{-\beta}\Phi S_\beta$. Correspondingly
$$
 h_{Y_\beta}=S_\beta^*(\Phi^*h_X).
$$
For a target $g$ independent of $\theta$, $S_\beta^*g=g$. Thus the supremum of the full relative Gram spectrum on the complete block is phase independent, but it must be evaluated from the **new** phase-zero metric $\Phi^*h_X$. Old pointwise metric observations are not transferred. Fixed finite phase grids can still locate different spatial points, and a supremum claim requires complete material control.

This operation changes material trajectories while retaining the complete image trajectory. It is a registration, not an additional physical spatial change. Selecting a different axisymmetric target from these new jets is a separately identified material-design operation; fixed-target refinement starts only after that entire target is fixed.

## 6. Positive finite registrations and their two-jet differential

A practical family of further changes is the time-one flow $\Psi$ of any smooth, periodic material vector field $v_\sigma$ which vanishes identically on neighborhoods of both protected collars. Compactness and uniqueness give a global diffeomorphism, fixed on both collars, for every finite flow time. Its Jacobian satisfies
$$
 \dot J=Dv_\sigma(\Psi)J,\qquad
 \det J=\exp\!\left(\int \operatorname{div}v_\sigma(\Psi)\,d\sigma\right)>0,
$$
and its second derivative satisfies
$$
 \dot Q^a_{ij}
  =(\partial_bv_\sigma^a)(\Psi)Q^b_{ij}
   +(\partial_{bc}v_\sigma^a)(\Psi)J_i^bJ_j^c .
$$
These formulas supply the preceding true physical chain rule from one field. Smooth clamped radial splines with periodic angular modes can represent both components of $v_\sigma$. A fitted approximate harmonic direction can choose its coefficients without turning an unproved discrete harmonic gradient into a regularity theorem. The exact flow remains a valid registration even if that choice gives no metric improvement.

Composing such a flow with the hard-collar-preserving chart retains the image identity above. Finite integration error and interpolation derivatives belong to the actual numerical registration and must be measured or bounded; they are not removed by the exact-flow theorem. All three relative Gram entries, the same frozen material identity, and the requested refinement remain necessary. No numerical scientific evaluation is claimed in this proof.

## 7. Use an already computed harmonic field as a finite direction

The current massless boundary solver already produces a constant-boundary harmonic trial. Its first stored column is the zero-boundary correction to $x=(y-y_0)/(y_1-y_0)$. The adapter [r937_saved_harmonic_potential_and_clamped_material_flow.py](../scripts/r937_saved_harmonic_potential_and_clamped_material_flow.py) reads that column and its original radial and angular nodes. It does not solve another stiffness system or replay the old spatial evaluations.

Fit a smooth potential $U(x,p)=x+x(1-x)P(x,p)$, where $P$ is a finite Bernstein–Fourier field, to those nodal values. This is a direction proposal, not a certified harmonic solution. Let $w$ be a nonnegative smooth clamping factor, identically zero on the two complete protected collars. For fixed $a>0$ and $\epsilon>0$ take, in the dimensionless coordinates,
$$
 v=-\frac{w(U-x)}{U_x^2+aU_p^2+\epsilon^2}(U_x,aU_p).
$$
At zero flow time, with the target label $x$ fixed,
$$
 \left.\frac{d}{d\sigma}\frac12
       \bigl(U(\Psi_\sigma(x,p))-x\bigr)^2\right|_{\sigma=0}
 =-\frac{w(U-x)^2(U_x^2+aU_p^2)}
           {U_x^2+aU_p^2+\epsilon^2}\le0 .
$$
This explains the proposed direction. It does not prove a finite-time decrease or any decrease of the metric error. The denominator remains positive at fitted critical points. With a fourth-order endpoint-zero clamping polynomial, optionally using two degree-seven transitions and a plateau, the velocity extends as a $C^3$ field by zero and its exact flow is a $C^2$ diffeomorphism fixing the protected open collars. The adapter differentiates this same scalar formula through order two, rescales both coordinate components and derivatives back to $y$, and calls the existing R925 variational right-hand side and physical two-jet push. It does not use the old velocity provider's added unit angular speed.

The seed callback must specify the actual coordinate chart in which those harmonic data were computed. If that is a raw chart, composition with a preceding registration is retained explicitly. Replacing raw labels by fixed-material labels without that composition would test a different metric.

There is also an elementary sufficient global condition for the finite RK4 map used in the adapter. For a globally periodic, radially clamped $C^2$ vector field on the plane, suppose a justified bound $\|Dv\|\le L$ holds everywhere. A step of magnitude $h$ has
$$
 \|D\Psi_h^{\rm RK4}-I\|
 \le |h|L+\frac{(|h|L)^2}{2}
             +\frac{(|h|L)^3}{6}+\frac{(|h|L)^4}{24}.
$$
This follows by differentiating its four stages successively and using the triangle inequality. If the right side is $q<1$, write the map as $I+e$ with $\operatorname{Lip}(e)\le q$. The equation $\xi+e(\xi)=z$ has a unique solution by contraction for every $z$, and the derivative is invertible. Hence that step is a global $C^2$ diffeomorphism. It commutes with angular translation by $2\pi$ and fixes the protected collars, so it descends to the required annulus. Compositions inherit these properties. For example $|h|L\le1/2$ makes the bound $83/128<1$.

The simultaneous first- and second-variation RK4 stages are the derivatives of the same finite map before arithmetic error. Neither an unverified estimate of $L$ nor a positive determinant at finitely many labels supplies this global condition. The implementation reports its finite sampled determinant and retains this distinction; a rigorous numerical realization would also enclose its arithmetic and derivative errors. This sufficient condition is available when useful and is not an additional prerequisite for trying a newly measured candidate.
