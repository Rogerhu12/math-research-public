# Direct first-Gram fit of the whole world and two material coordinates

Astra-larger-c9e73f4a-20261205. Numerical construction source, not a completed family. The two genuine inputs are original2228 and the actual mobile8 returned by run47430561435/job145382420709/artifact15895300855. The latter has SHA256 e3904827485bd429682c24fb4a08b058b1f08f94e60b128af140ac4bccd5d8bd and still fails thickness (kappa*D11.15719794); its Hamiltonian field is not reused as a metric claim.

## Fixed mathematical object

On one actual C2 world X(t,u), independently fit two C2 coordinates P=(v,theta), the radial function R(v) and a scalar sigma. The rotational reference is A(v)^2 dv^2+R(v)^2 dtheta^2, A=L-sigma*chi'(v), and T is its full pullback by P. The physical meridian length from waist to the true cap rim is L+sigma; the pole is another rho away. True cap coordinates are v=1+(rho-r)/L, theta=u, A=L, R=r, so the entire actual rolled disk has the exact flat target. On the mobile core, physical axial position and the normalized true waist clock fix the hard data. Complete C2 traces are enforced by the basis and the physical source.

If P is a global diffeomorphism, Phi_tau=P^-1 R_tau P leaves T invariant, so the spatial supremum of the relative Gram error of X at phase0 is exactly its supremum at every phase. This is an exact identity for the frozen world, coordinates and reference. To certify a final candidate one can check both matrix inequalities I-(1-epsilon)T>=0 and (1+epsilon)T-I>=0 over the whole physical surface. With positive A,R, these also force a nonzero coordinate Jacobian; the prescribed polar maps and connected sphere then fix the covering degree. Finite stations alone do not prove these inequalities.

The source fits all three entries of I-T, with analytic world/chart/profile derivatives and independent centered differences. After each design step it refits the full coordinates and target; that remains design search. Subsequent fixed-input refinement must freeze the chosen R, sigma, physical cap/waist parameters and time interval, and solve the same problem on finer spaces. The two frozen evaluation grids included here are audits, not by themselves the demanded vanishing-error refinement.

## Convex angular subproblem

For a fixed v and reference, set w=|dv|_I, r=A*w, b=R<dtheta,dv>_I/w and c=R det(dv,dtheta)/(sqrt(det I)*w). The actual-to-target differential has matrix [[r,0],[b,c]]. For l=(1+epsilon)^(-1/2), U=(1-epsilon)^(-1/2), the exact spectral constraints are
b^2/(U^2-r^2)+c^2/U^2<=1 and c>=l*sqrt(1+b^2/(r^2-l^2)), with l<=r<=U.
They are convex in the angle coefficients. The common kernel also supports an affine positive inverse radius; the first-Gram entry initially uses the fixed-radius interface.

The direct eigenvalue expression is independently checked against this matrix. The cutting LP may run out of cuts or fail numerically; a failed solve is not a proved infeasibility statement. Only the stated fixed-row floor is an analytic necessary bound. The actual nonlinear spectral error and independent stations decide what is retained. Prototype2 uses the genuine saved mobile8, not the pre-fit graft.

## Reproduction

Source c9e73f4a_first_gram.py22694B SHA256 b200a5403596bbf03d80b1f47b91f6294c3fc02b8aa283c5dec702d355637250; common c9e73f4a_theta_cone.py4357B Git blob4e4b7b7486231dd79cc0dc6d2697fbe641838620; workflow5248B SHA256252e0113322a35e83330b1f8933c4a24b7747720c4198a1db8271d4fcdc1ec09.

The workflow authenticates the original design26 and2228 archives and, only for the mobile arm, the actual mobile8 ZIP175380B SHA2562fdb99810365c10b757b289174c24b0f1a92623b95c31ca0b537c4a29254e7e4. Push runs each genuine prototype with4 angular modes,12 radial intervals,15 angular stations and18 chart steps; it then relocates6 actual material starts at4 phases and calculates their full phase Jacobians and physical Gram. The optional full entry uses10/28/33 and5 joint world steps. Both source commands are explicit in the tracked workflow. All output is retained in Actions artifacts with hashes.

No ppm whole-family, continuous reach lower bound or final material mesh is claimed. The cap remains available for the separately described genuine inward image marks after the complete geometric obligations are paid.
