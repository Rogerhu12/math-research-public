# Exact waist controls and membrane compatibility through second order on the complete asymmetric stadium cap

Consider the upper disk $\Omega$ of the [asymmetrically cut stadium reference](R940-a-one-sided-cut-breaks-the-intrinsic-stadium-cap-half-turn-without-sacrificing-the-whole-normal-tube.md), including its entire positive, flat and mixed-curvature parts, its controlled return, and the $d=.18$ negative collar down to the planar waist $\Gamma$. Let $s$ be actual waist arclength of period $L$, $T=\Gamma_s$, $N=T_s/\kappa$ and $V_0=e_y$ the meridional tangent into the upper disk, with $\kappa>0$. The material shift $s\mapsto s+L/2$ negates $\Gamma,T,N$ and fixes $e_y$. Below, even and odd refer to this material half-period. The lower disk can be centrally reflected from this upper disk provided the waist and its actual Cauchy frame have the prescribed half-period parities.

## Every admissible first trace, with all four material marks fixed

Take smooth even $\xi$, odd $w$, both supported away from the four quarter marks, and set
$$
 U=\xi T+\frac{\xi_s}{\kappa}N+w e_y .
$$
Then $T\cdot U_s=0$ and $U$ is odd. In fact, every smooth odd first variation of the centered waist satisfying the unit-speed condition has this form, as follows by differentiating its tangential and normal components. The support restriction above ensures that the four marks and neighborhoods of them have zero first variation. The curvature variation from $\xi$ is $\partial_s[\kappa\xi+\partial_s(\xi_s/\kappa)]$, and the signed torsion variation from $w$ is $-\kappa(\partial_\theta^2+1)w_s$ with $\theta$ the tangent angle. The two linear controls can be chosen independently. The collar developing from the perturbed closed waist uses the same metric $dv^2+\cosh^2(dv)ds^2$ as in the [full-belt construction](R940-weighted-angular-derivatives-continue-the-whole-stadium-cauchy-belt-until-an-explicit-amplitude-bound.md).

The exact finite curve can keep all four material marks fixed, including their horizontal coordinates. More generally prescribe its second variation to be
$$
 Z=\zeta T+\frac{\zeta_s+|U_s|^2}{\kappa}N+\omega e_y
$$
with $\zeta$ even and $\omega$ odd, both supported away from the marks. This has $T\cdot Z_s=-|U_s|^2$. Normalize $T+\epsilon U_s+\epsilon^2 Z_s/2$ to unit length. The normalization changes its Taylor expansion only from degree three onwards. On each of the first two quarter intervals choose three compactly supported tangent perturbations before normalization. Use two positive bumps multiplying planar normals in sufficiently small neighborhoods of two distinct interior points whose normals are linearly independent, and a positive bump multiplying $e_y$. Reflect them antiperiodically to the opposite quarters. The derivative of each interval's three-component net chord with respect to its three coefficients at zero is the moment matrix of these three vectors, which is invertible. The six-dimensional implicit function theorem therefore restores the two original net chords with coefficients $O(\epsilon^3)$. The other two are restored by antiperiodicity. The centered primitive of the resulting unit tangent has all four original marks and the prescribed first and second variations. With only a first variation prescribed, the same chord corrections cost $O(\epsilon^2)$. The construction applies around material marks displaced by a prescribed material phase, since each of the new intervals still contains nonparallel normals. This includes an open closed-curve neighborhood of the original waist. The pre-existing strict hyperbolic estimates propagate sufficiently small perturbations through its full collar. They do not supply the rest of the disk.

## Full-disk traction and exact backward propagation

Let $\sigma$ be a symmetric membrane stress on $\Omega$, with zero intrinsic divergence and zero normal load, $\sigma^{ij}{\rm II}_{ij}=0$. These hypotheses include internal traction continuity across seams so that integration by parts has no interior boundary term. For example the statements hold for a bounded piecewise $C^1$ stress with the specified continuous flux. They also have their usual weak interpretation. In the collar's oriented orthonormal frame $e_1=P^{-1}\partial_s,e_2=\partial_v$, $P=\cosh(dv)$, write
$$
 a=\sigma_{11},\qquad j=\sigma_{12},\qquad h=\sigma_{22},
 \qquad a=-\frac{2mj+nh}{k},
$$
where $(k,m,n)$ are the three entries of the actual second form. Direct divergence in this frame gives
$$
 \partial_v j=-P^{-1}\partial_s a-2(P'/P)j,\qquad
 \partial_v h=-P^{-1}\partial_s j-(P'/P)(h-a).
$$
Its principal speeds are $(d-m)/(Pk)$ and $-(d+m)/(Pk)$, exactly the two distinct characteristic speeds of the original collar. Thus actual smooth traction data $j,h$ at $v=.30$ determine their unique periodic backward continuation to the waist under the same regularity assumptions. The outward conormal of the complete upper disk at its waist is $-e_2$. Its physical outward traction there is $-jT-he_y$. Tangential material derivatives and Cauchy frame angles elsewhere in the collar do not need separate numerical adjoints for these membrane loads.

For a displacement $B$ put $E(B)_{ij}=(F_i\cdot B_j+F_j\cdot B_i)/2$. Integration by parts on the complete initial upper disk gives
$$
 \int_\Omega \sigma^{ij}E(B)_{ij}\,dA
 =-\int_\Gamma (jT+he_y)\cdot B\,ds.
$$
The actual rigid displacements imply $\int h\,ds=\int xh\,ds=\int zh\,ds=0$, with $x,z$ the waist's planar coordinates. These give three independent diagnostic identities even though the upper cap has lost half-turn symmetry. For an approximate stress the exact residual includes the interior work of $\operatorname{div}\sigma$ and $\sigma:{\rm II}$; it need not vanish.

For an actual first-order isometry the compatibility functional on the controllable trace $U$ is exactly
$$
 \int_\Gamma [j_{\rm even}\xi+h_{\rm odd}w]\,ds .
$$
A continuous traction annihilates *every* such control if and only if $j_{\rm even}=h_{\rm odd}=0$. One implication follows from parity, the other by testing bumps supported off the four marks and then continuity. For finitely many actual loads, the map from real smooth controls to their projected works has full row rank exactly when the pairs $(j_{\rm even},h_{\rm odd})$ are linearly independent. This follows from the same annihilator calculation in finite-dimensional duality. Equivalently one can test the Gram matrix of these pairs on the real material circle. This criterion can be applied to the corrected loads of a cap calculation. Penalties on curvature, an externally clamped pose, or positive numerical regularization do not give a homogeneous membrane stress without the corresponding body work.

For a genuine second-order fixed-metric continuation with first displacement $B$, one has $E(B)=0$ and $E(\ddot F)_{ij}=-B_i\cdot B_j$. Using the realizable second trace $Z$ above, each self-equilibrated complete-disk stress consequently requires
$$
 \int_\Gamma(j_{\rm even}\zeta+h_{\rm odd}\omega)\,ds
 =\int_\Omega \sigma^{ij} B_i\cdot B_j\,dA .
$$
The compulsory normal piece $(|U_s|^2/\kappa)N$ of $Z$ contributes no work to the waist traction. In particular **every** self-stress with $j_{\rm even}=h_{\rm odd}=0$ must give a vanishing quantity on the right. These unobservable tractions are exactly those that glue across the waist as a self-stress invariant under the central material involution. Under $(s,v)\mapsto(s+L/2,-v)$ the mixed component changes sign and the normal-normal component keeps its sign. The conditions $j(s)=-j(s+L/2)$ and $h(s)=h(s+L/2)$ give precisely continuous flux across the interface; the remaining component matches by the Gauss-algebraic load relation and the parities of $k,m,n$. Reflection of the stress across the second disk therefore has zero distributional divergence and zero normal load on the complete closed surface. Conversely every invariant whole-surface self-stress has these waist parities. An arbitrary whole-surface stress can be projected onto the invariant component when paired with the quadratic tensor of a centrally equivariant first displacement. Independent observable loads can be assigned their required finite list of projections using the same control space. Unobservable loads give a genuine second-order obstruction even when the [whole-belt Herglotz integral](R940-a-nonplanar-stadium-waist-supplies-a-strictly-negative-whole-belt-bending-direction-and-still-requires-only-one-closing-disk.md) takes the favorable sign. These are exact necessary conditions on this full cap and an explicit right inverse for a finite list of boundary projections when its rank test holds. Existence of the full fixed-metric displacement, nonlinear convergence, and a macroscopic one-parameter closure remain open.