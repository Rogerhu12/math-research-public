# R2033 Prescribing a full interior isometric patch with absolute pose inside each moving panel

Use the complete R2029 network. On the active extension of each initially planar panel take a small rectangle about its centre line, at positive distance from both the belt and the outgoing arm junction. A prescribed smooth isometry of that rectangle into space, sufficiently close to the old one, can replace it on a smaller rectangle. The prescription includes its actual position and frame. The whole common metric on the network stays fixed, with the original belt, outgoing arms and caps unchanged. The nearby embedding of the rest of the collar is allowed to change.

This is a local freedom for the real full-clock family. It also allows independent prescriptions on the different panels. One may instead specify admissible Cauchy data across a short interior arc since the system there is strictly hyperbolic. No long-range interpolation of arbitrary distant openings is asserted.

## Reversing the panel construction

Use (1),(2) of R2025 with the negative sign in (2) for the panel, reversing the entire second form convention if needed. Here $p=t^2,\ v=t^3/3$. Put $x=0$ at the centre. Separately relabel the two characteristic coordinates by the same increasing function so the symmetric reference has
$$
 x(a,a)=0,\qquad v(a,a)=a .
$$
Indeed the old diagonal v is $a+O(a^{7/3})$ with derivative $1+O(a^{4/3})$. Separate relabelling preserves the equations. For the **new** solution still prescribe these diagonal values, now allowing arbitrary small perturbations of the central m and n, supported in a fixed compact subinterval of the positive t range. The first derivatives required on the diagonal are exactly
$$
 x_a=-x_b=n/(2p^2),\qquad v_a=(1-m/p)/2,\qquad v_b=(1+m/p)/2.
$$
The panel solution need no longer be symmetric.

Here is a verification that these data can be extended to both open characteristic edges, including the changed directions there. On $a\ge b>0$ put $R=a,\ w_a=1,\ w_b=(a/b)^{2/3}$. Use the exchanged notation on the other half. For the differences U of x and V of v from the reference use weights
$$
 |U_i|\lesssim R^2 w_i,\qquad |V_i|\lesssim R^3 w_i,\qquad |V|\lesssim R^4 .
$$
Take the two derivative norms as in R2013. These weights are permissible for any small data supported away from zero. Integrate from the diagonal, with upper or lower limits as appropriate. The reference has $x_i=O(R^{-1}w_i)$, $v_i=1/2+O(R^{4/3}w_i)$, $v=(a+b)/2+O(R^{7/3})$.

The difference of v integrands is bounded by $C R^{10/3} w_a w_b$ times the sum of the derivative norms. This follows from $b_0=O(R^{7/3})$ and $b_0'=O(R^{4/3})$. Integration gains a factor $O(R^{4/3})$ relative to the V weights. For x the principal operator is $-(U_a+U_b)/(3(a+b))$ in the mixed equation. If P and Q denote the weighted norms of the larger-index and smaller-index derivatives respectively, integrating this operator bounds the new norms by
$$
 P'\le(\log 2)P/3+Q,\qquad Q'\le (P/2+3Q/8)/3.
$$
For example the first integration is in b from a, using $\int_0^1 s^{-2/3}ds=3$. The second integrates the two powers $\xi,\xi(\xi/b)^{2/3}$ from b to a. Thus this part contracts in $\max(P,3Q)$. The remaining x terms are bounded by $C R w_a w_b$ times the V norm plus $C R^{7/3}w_a w_b$ times the U norm by the reference derivative estimates. These are also difference estimates on fixed small balls. As in R2025 use large weight on V and then a small fixed triangle. This proves the assertion by contraction. For smooth data the interior solution is smooth. Away from the corner this follows by differentiating the mixed equations on characteristic rectangles, using the smooth diagonal data. Near the corner the solution is unchanged until the data start.

The Jacobian retains its sign and size. On each open edge the normalized transverse derivatives still have continuous limits by the same integrable powers. In the original v parameter each seam changes by $O(v^3)$ with derivative $O(v^2)$. Indeed its direct x change is of that order in the characteristic parameter. Relabelling the edge adds $O(v^4)$ in v to a trace with slope $O(v^{-2/3})$ and second derivative $O(v^{-5/3})$. These changes fit the inner turning triangle estimates (4) of R2025. Prescribe the new trace there and keep the outer turning triangle. The seam-direction equation of R2025 is unchanged, including the bounds using the trace slope. This gives the entire perturbed periodic collar. On a fixed smaller width it depends continuously in $C^2$ on the controls by the weighted estimates and frame integration.

## The six rigid freedoms

Use physical y as parameter along the centre curve. Let $T=F_y$, $E=F_x/A$, and let D be the oriented unit normal. The centre equations are
$$
 F_y=T,\qquad E_y=(m/A^2)D,\qquad T_y=(n/A^3)D .
$$
The reference has $m=0$ and is planar with nonzero curvature at every interior positive height. On any small open interval there, perturbing n generates infinitesimal rotations of the terminal frame and position about the lines through $F(y)$ parallel to E. Perturbing m generates rotations about the tangent lines. Indeed the derivative of the rigid frame flow is obtained by inserting the infinitesimal rotation at that station and propagating the remaining unchanged body motion.

These lines span all six infinitesimal rigid motions. The first group spans rotation about the plane normal and both in-plane translations because the arc is not straight. For the second group a missing linear functional would give a nontrivial relation
$$
 b\cdot T+c\, E\cdot(F\times T)=0
$$
with b in the plane. This would make the tangents parallel or concurrent, both impossible on an arc of nonzero curvature. Thus six smooth control bumps supported within the interval have invertible endpoint derivative, by approximating six point insertions. The inverse function theorem gives all nearby positions and frames. The choices are uniform over the compact clock. For instance use the adjoint of the endpoint derivative with a fixed positive interior bump and invert its six-dimensional Gram matrix, which is positive definite by the same argument.

## Substitution on a real rectangle

Choose successively a control interval, a target interval with a little extra room and a second control interval, all strictly within the collar. Copy the target second-form m and n on the centre over the target interval, interpolating to the original data just outside. Use the first control interval to set the starting position and frame for that interval, then use the second to restore the old position and frame after it. Along the prescribed centre the immersion now agrees exactly with the target. By uniqueness of the hyperbolic system (1) of R2029 in the x direction where $p>0,n\ne0$, they agree on a smaller open rectangle, with uniform size for sufficiently small smooth perturbations. The same reasoning restores the old patch near the outgoing arm beyond the second control. Take the perturbations smooth on each spatial patch and small in sufficiently high fixed smooth norm, continuously over the clock. One can choose the intervals at arbitrarily small fixed positive heights so the triangles cover them with room to spare.

Keep the complete new collar to a smaller common height beyond all three intervals. In the overlap with each outgoing arm use the just-restored open rectangle. On the remaining free portions blend back in a slightly larger collar as in R2029. The transitions there preserve the closed embedding and quantitative tests by uniform smallness. All prescribed pieces and their common g on the retained network stay exact. This supplies finite-width matching on the interior rectangles, leaving continuation across each remaining opening unresolved.
