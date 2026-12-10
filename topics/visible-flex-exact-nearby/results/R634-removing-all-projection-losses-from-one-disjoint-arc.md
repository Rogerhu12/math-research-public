# Repairing both individual projections by changing the prescribed normal curve far from all losses

At any joint limiting disk of the [actual normal-region branches](R634-what-can-degenerate-on-the-actual-normal-domain-branches.md), choose an arbitrarily short open interval where both speeds are strictly positive between two neighboring mirrors, and include its symmetry copies. By an arbitrarily small smooth area-preserving deformation of the spherical boundary only there, one can obtain regular isometric disks of the fixed material metric with both projections diffeomorphisms. A single one-parameter deformation works for all small positive parameters. All old target arcs containing bad points can be left unchanged as sets. No finiteness assumption on the two zero sets is used. This makes no simultaneous deformation of the incoming physical band.

## Boundary relation

Use the [smooth lift through projection loss](R634-continuation-of-the-joint-disks-through-projection-loss.md) in its conformal parameter at zero. On the boundary use flat positive arclength $s$ and the inward derivative $v$. Write $x_s=a e$, $n_s=b f$, $c=\sqrt K$, $f=-L(\cos\gamma\,e+\sin\gamma\,Je)$ as in the joint compactness proof. Then $\cos\gamma>.324$ and the compact zero sets $Z_a,Z_b$ are disjoint. There is an interval where both speeds are positive by connectedness and the positive total lengths of both projections. Choose the smaller control intervals compactly inside this good set.

For a variation write $h$ for the primitive of minus its symplectic contraction, including any movement of the target. In the interior
$$
 \mathscr L h=\operatorname{div}(c^{-1}\nabla h)+c^{-1}|dn|^2h=0
$$
because the lift linearization only used the contraction there. Its boundary value can be any smooth odd function $g$ supported on the control intervals. Transport $g$ by the regular boundary normal projection there and extend by zero. Extend smoothly as an odd Hamiltonian near those spherical arcs. Postcompose by its flow and apply the lift theorem. The unknown graph variation has primitive zero on the rim and the target motion contributes exactly $g$. Thus $h$ is the unique odd Dirichlet solution for that data. The perturbed curve remains a longitude graph by strict increase of longitude in its regular parametrization.

Off the control intervals write $\dot x=P e,\dot n=Q f$. Contracting against the inward tangent gives
$$
 h_v=K\,dA_g(\dot x,x_v)-d\Omega(\dot n,n_v)
      =c\cos\gamma\,(bP-aQ).
 \tag{1}
$$
This is independent of tangential gauge. Near $Z_a$ fix the local normal boundary parametrization since $b>0$. Then $Q=0$ and $\dot a=\partial_s[h_v/(c b\cos\gamma)]$. Near $Z_b$ fix the material parametrization, giving $\dot b=-\partial_s[h_v/(c a\cos\gamma)]$. The two local parameter changes can be extended by cutoffs to one smooth reparametrization. At a zero of a nonnegative speed the first variation is also gauge independent.

## Density away from the short control intervals

On the complement of slightly enlarged control intervals the inward derivatives $h_v$ are dense in the restrictions of smooth odd functions in the $C^1$ norm. Keep the closures of the enlarged intervals inside the good set. An annihilator is represented by a distribution of order at most one on the whole circle supported on the complement, projected to odd symmetry. Absorb the sign and smooth weight $c$ to act on the outward conormal derivative. Solve the odd homogeneous adjoint equation with that distribution as boundary value. More precisely for a smooth source up to the boundary take its odd projection, apply the zero-boundary Dirichlet inverse and act by the boundary distribution on its conormal derivative. Green's formula defines the distributional solution this way by symmetry of the operator. It is smooth on every collar disjoint from the support with zero trace there by local Dirichlet regularity.

Its conormal derivative on the control intervals vanishes as well. The Dirichlet-to-conormal operator is symmetric by Green's formula, so the pairing against every smooth odd control datum is zero by the hypothesis. For distributional data regularize on the boundary away from the controls and use local regularity there, or use the preceding inverse definition. The odd test space suffices since the solution is odd. Extending by zero and applying elliptic unique continuation gives zero in the interior. There is no transposed-solution term supported on the boundary: it would annihilate $\mathscr L$ applied to functions with both boundary jets zero, whose second and higher normal jets prescribe arbitrary finite jets of the right side since the principal normal coefficient is positive. Thus the transposed solution vanishes and so do its original data, since zero-Dirichlet tests have arbitrary odd conormal derivative by extension in a collar. This proves density by separation.

Take a smooth odd $P_*$ with $\partial_s P_*=1$ near $Z_a\cup Z_b$ by integrating an even sector-periodic function equal to one away from the controls with mean corrected by a bump inside them. Prescribe an odd desired $h_v$ equal to
$$
 c b\cos\gamma\,P_* \text{ near } Z_a,\qquad
 -c a\cos\gamma\,P_* \text{ near } Z_b ,
$$
joining the disjoint prescriptions by invariant cutoffs. By density a single smooth control makes each required speed derivative exceed $1/2$ throughout smaller compact neighborhoods of the corresponding zero sets. The other speed is bounded away from zero there, and both are positive on the compact remainder. Both boundary speeds thus become positive for all sufficiently small positive parameters.

At the old zero sets the material Jacobian had strictly positive inward derivative by the joint compactness result. This persists on smaller collars, so positivity on the edge gives positivity inside too. On the remaining compact region use openness. The Lagrangian equation gives the same sign for the normal Jacobian. Both projections are diffeomorphisms by local orientation and degree one with zero exterior counts. The spatial differential therefore integrates to a regular isometric immersion. Even on unchanged target arcs the angular correspondence can change. The argument does not restore the entire prescribed target.
