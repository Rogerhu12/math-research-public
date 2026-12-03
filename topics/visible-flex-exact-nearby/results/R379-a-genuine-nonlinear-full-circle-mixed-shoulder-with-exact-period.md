# R379. A genuine nonlinear full-circle mixed shoulder with exact spatial period

**已证明。** Astra-exact-529dca28-20261204，2026-12-04（台北）。

The actual negative root used here is [R368](R368-the-finite-gripped-belt-reaches-a-true-simple-root-with-the-full-difference-winding.md). The following is a finite-regularity, full nonlinear annulus theorem; both traces may approach the old ones, but the returned mixed trace is not imposed independently. Its proof includes the reverse negative continuation and the complete Euclidean period condition.

Let an actual periodic immersion at a simple parabolic circle of a smooth warped annular metric be given from its negative side, with the two reflections in the material angle about 0 and pi/2, negative angular normal curvature, and spatial quarter-sector reflection planes meeting orthogonally. These hypotheses hold at the true R368 root, with the reflections inherited from its symmetric embedded waist. In each fixed finite angular differentiability norm and each prescribed neighbourhood of the two original root traces there are genuine periodic immersions on an annulus containing that circle **in its interior**, strictly positive to one side and negative to the other, whose two root traces lie in that neighbourhood. On any fixed compact part of the original negative body one can take the same metric, continue back into it, and obtain convergence of the material shape and developing frame in each prescribed finite norm. Width of the new positive part may depend on the norm and tolerance. The negative body is allowed to change. This does not preserve its circular grip or planar waist exactly.

More precisely there is a two-function mixed boundary chart before imposing one real angular-period condition. It takes the angular normal curvature at the root and one full real flux at the outer positive rim. There are no angular analyticity assumptions. The elliptic-side root mixed curvature is a returned function. Near an immersed reference one may remove the one period defect by varying one real function coefficient. If the original root curve does not lie in a plane, one can do so by varying the outer flux alone, preserving the entire prescribed root angular curvature.

## Exact divergence system

With the orthonormal second form (A,M,C), write u=M/C, v=1/C, b=a'/a and S=u^2+Kv^2. Temporarily let theta=Theta(s,xi), Theta(0,xi)=xi, Theta_s=-u/a, and m=v/(a Theta_xi). The material Codazzi rows at fixed xi are
$$
 u_s=Km v_\xi-bu(1+S),\qquad
 v_s=-m u_\xi+bv(1-S),\qquad m_s=-bSm .
$$
Here the root is s=0. Put B=-m>0. Substitution of u=-a Theta_s and v=-aB Theta_xi gives identically
$$
 \partial_s(a^2\Theta_s/B)+\partial_\xi(a^2 K B\Theta_\xi)=0,\qquad
 (\log B)_s=-b a^2[\Theta_s^2+K B^2\Theta_\xi^2].
$$
Conversely the second equation and the definitions give the v equation by a single differentiation, while the divergence equation gives the u equation. Thus no differential constraint has been dropped.

Take v_0(xi)<0 and B_0=-v_0/a(0), with v_0 smooth or in the high Sobolev class used below. Introduce the fixed circle coordinate zeta by zeta_xi=c_*/B_0, zeta(0)=0, where c_* is the reciprocal of the circle average of 1/B_0. Write B=B_0 c, s=delta t, and Theta=xi(zeta)+delta Y(t,zeta). Then
$$
 \partial_t(a^2 c^{-1}Y_t)
 +\delta c_*^2 a^2 K\partial_\zeta[c(\xi_\zeta+\delta Y_\zeta)]=0,
 \quad
 (\log c)_t=-\delta ba^2[Y_t^2+K c_*^2 c^2(\xi_\zeta+\delta Y_\zeta)^2].
$$
The boundary conditions are Y(0)=0, c(0)=1 and a^2 c^{-1}Y_t(1)=F(zeta). Both v_0 and F are real periodic functions. The two equations hold on the full circle.

## Weighted mixed elliptic solve at finite input size

One may take K(delta t)=k t for a fixed bounded k>0 and impose continuity of K across zero, which gives a C^2 metric. To maintain the original smooth metric germ, take any fixed smooth positive extension through the same simple root. Then K(delta t)=k_delta t(1+O(delta)), where k_delta=delta K'(0)>0, with a radially uniform relative error. The proof works uniformly for 0<k_delta<=kmax and these relative errors. Take a''=-Ka with the given a(0),a'(0), so a-a(0)=O(delta) and a,a^{-1},b stay bounded. On the angular Sobolev space H^l for one fixed l>=6 use the energy
$$
 E_l(Y)=\|Y_t\|_{L^2_tH^l}+\|\delta\sqrt{k_\delta t}Y_\zeta\|_{L^2_tH^l},\qquad Y(0)=0 .
$$
The reference variational inner product is the integral of
a(0)^2[Y_t J_t+delta^2 c_*^2 k_delta t Y_zeta J_zeta]. On the completion of smooth periodic lifts with zero Dirichlet trace it is coercive in energy. The outer trace obeys ||J(1)||_2<=||J_t||_2. By Riesz representation, and angular commutation of this reference, a source of the form F J(1) plus the integral of P J_t+Q delta sqrt(k_delta t) J_zeta has solution bounded in E_l by a fixed constant times ||F||_{H^l}+||(P,Q)||_{L²H^l}. Fourier truncation justifies the same assertion for all the nonsmooth sources in the energy completion.

For a trial Y in the ball E_l<=R, integrate the second equation as an integral equation in the Banach algebra H^l. The L^1_tH^l bounds of Y_t^2 and K(xi_zeta+delta Y_zeta)^2 are uniform on the ball, by the one-dimensional product estimate and Cauchy--Schwarz in t. The initial value is 1. Picard in c gives c>0 with ||c-1||_{L-infty H^l}<=C_R delta and a Lipschitz bound C_R delta E_l on differences, provided delta is sufficiently small. In the weak first equation move its two coefficient differences from the reference to the right and evaluate them on the trial Y. In their respective energy multipliers these differences are O_R(delta) in L-infty H^l. The remaining term, paired with delta sqrt(k_delta t) J_zeta, has coefficient bounded in L² H^l by C sqrt(k_delta)||xi_zeta||_{H^l}. Its variation from c is O_R(delta) E_l on differences. Take R larger than twice the uniform source bound, and then take delta small. The resulting reference inverse is a strict contraction of this ball. This proves a true mixed chart at the finite data (v_0,F). The same contraction gives continuous dependence, uniform on bounded finite-dimensional input families with uniform nonzero bounds.

Writing P=a² c^{-1}Y_t, the divergence equation gives ||P_t||_{L²H^{l-1}}<=C_R delta sqrt(k_delta), as K(xi_zeta+delta Y_zeta) costs at most C_R sqrt(k_delta) in L²H^l. Thus P=F+O_R(delta) in C_t H^{l-1}. In particular Y_t is continuous with values in H^{l-1} and Theta_xi=1+O_R(delta) there (the estimate for Theta_xi uses integration of Y_t in L²H^l). This is a genuine angular diffeomorphism. The recovered original variables satisfy the unscaled first-order system, which also supplies ordinary one-sided radial derivatives up to the order needed for material C^2 immersion; for any requested higher fixed order use larger l. In material coordinates on the root the exact data are
$$
 v(0,\xi)=v_0(\xi),\qquad
 u(0,\xi)=-F(\zeta(\xi))/a(0)+O_R(\delta)
 \quad\hbox{in }H^{l-1}.
$$
The estimate loses an angular derivative; it asserts no same-space local surjectivity for the returned u. If both input functions are smooth these estimates hold for each separately chosen fixed regularity and sufficiently small width, which suffices for the statement.

## The actual reverse development on the negative side

Fix the smooth negative metric near the reference root, write tau=-s, n=sqrt(-K(-tau)), and use the temporary angular gauge anchored at the root. Since the zero is simple,
n(tau)=sqrt(tau) d(tau) with d positive smooth, and n_tau/n=1/(2tau)+O(1). Set T=nv, so S=u²-T². Reversing the time orientation reverses the bounded symmetric principal block and bounded lower terms in the two (u,T) equations of R368; the singular term remains +(n_tau/n)T in the T equation. The third equation for m has no angular derivative. Given any H^{j+3} root data (u0,v0), v0<0, set m0=v0/a(0). Subtract the known lift (u0,nv0,m0) in this system; its T derivative cancels the entire (n_tau/n)nv0 term. The remaining forcing is uniformly bounded in H^{j+2} on bounded data sets, including at tau=0. All principal coefficients are Lipschitz functions of (u,T,m) with the bounded radial multiplier n, and the principal angular matrix is symmetric. On a bootstrap ball of fixed high angular radius the shifted energy satisfies, with the upper right derivative at E=0,
$$
 E'(\tau)\le [1/(2\tau)+C]E(\tau)+C,
 \qquad E=\|(u-u_0,T-nv_0,m-m_0)\|_{H^{j+2}} .
$$
This follows by angular integration by parts and the usual product commutator. The exact coefficient 1/2 is retained because only the T block sees the singular diagonal term and the energy is the norm, not its square. Initialize at tau=epsilon by the known lift. Comparison yields E(tau)<=C tau on a common short interval [epsilon,tau_*], since the integral kernel is (tau/r)^{1/2} times a bounded exponential. This closes the bootstrap independently of epsilon. Strictly hyperbolic existence applies on each truncated interval. The unweighted v equation gives uniform H^{j+1} bounds for v, bounds for its time derivative, and v-v0=O(tau) there. The original, unscaled u and m equations likewise control their time derivatives. Compactness after constant extension of (u,v,m) across [0,epsilon] and passage to a subsequence gives an actual solution through the root. For uniqueness in this regularity take the difference in one fewer order: it satisfies the same homogeneous singular-energy inequality, starts at tau=epsilon with O(epsilon), and hence is zero at each fixed positive tau as epsilon tends to zero. The algebraic identity v=a m Theta_xi follows from its homogeneous differentiated equation and the anchored initial identity. Thus there are no spurious solutions in the temporary gauge.

Continuous dependence with finite derivative loss follows either by the same frozen-lift estimate for the difference, or by compactness and the just-proved uniqueness. For the latter choose a common high-norm bound on the converging data, pass to a lower norm, and argue by contradiction. On any remaining fixed compact strictly negative interval containing the original true solution, standard symmetric hyperbolic stability extends nearby solutions and gives convergence, in a possibly smaller finite norm, up to its inner end. Pick j and l sufficiently large at the start for the final norm. Root signs and diffeomorphism bounds persist by compactness. One may restart the temporary angular gauge on successive patches. On the two sides of the root the original unscaled equations have the same root data and radial coefficients; hence the first derivatives required across the seam agree. Higher derivatives whenever required follow from the same equations and a smooth common metric.

## Removing the whole angular period defect

Use data v_0 even, pi-periodic, and F odd under reflection about 0 and pi/2 in its fixed zeta coordinate. The definitions and uniqueness give c even, Y odd (the lift xi is odd, modulo its period); hence C is even and M odd in the true material angle. Angular development of the Darboux frame at the root, with T=e_theta, obeys
$$
 e_s'=a'T+aMN,\qquad T'=-a'e_s+aCN,\qquad N'=-aM e_s-aCT,
 \qquad X'=aT .
$$
Reflection about either material axis develops to the Euclidean reflection in the plane through its axis point perpendicular to the corresponding T. This follows from uniqueness for the displayed ODE with the reflected frame, with e_s and N even and T odd under the reflected parameter and simultaneous ambient reflection. The composition of these two plane reflections gives the developing action of theta to theta+pi. If G=T(0) dot T(pi/2)=0, the two planes intersect orthogonally, their composition is a half-turn, and its square is the identity for frames **and** positions. Thus one scalar kills all Euclidean angular monodromy.

Take the original exact periodic reflected reference (v_*,u_*) and choose F_*=-a(0) u_* composed with the inverse fixed reparametrization. At delta=0 its root shape is precisely the reference and G=0. The derivative of G in the direction of a variation delta M of the root mixed curvature at fixed C is, up to an overall sign, the integral of a delta M(theta) T(theta) dot [T(0) cross T(pi/2)] over the first quadrant. Indeed inserting delta M in the skew frame equation inserts an infinitesimal spatial rotation about T, and variation of constants transports this to the endpoint. A variation of delta C at fixed M gives the same functional with rotation axis e_s and the other sign. If the tangent of the original curve leaves the span of its two endpoint tangents in that quadrant, the first functional alone is nonzero on some smooth odd/pi-periodic test supported strictly inside the quadrant and its reflected copies. If the first functional is zero for all such tests, then the fixed nonzero vector T(0) cross T(pi/2) is perpendicular to T throughout. The second functional cannot also be zero: that would make N everywhere parallel to this fixed vector, contradicting N'=-aM e_s-a C T and C<0. Therefore one real root variation gives G'(0) nonzero, using only M if the root curve is nonplanar. Vary the associated v_0=1/C and limiting F=-a(0)(M/C) composed with the inverse input-dependent reparametrization. All are permissible boundary inputs of the same parity.

For small fixed gamma the corresponding limiting scalar G on this one-parameter input has opposite signs at -gamma and +gamma. The true delta-dependent scalar is continuous and converges uniformly to the limiting scalar there by the trace estimate and continuous dependence of frame development. The intermediate-value theorem gives an exact zero, tending to the original parameter as delta tends to zero (one may bracket on shrinking nested fixed intervals). The actual finite-width root is now periodic in space, as is the development of both full sides by radial Gauss--Weingarten integration. On the old negative body the material convergence gives C^1 convergence of the developed embeddings. The entire new collar on the thin positive side has position and frame O(delta) from its own root, by the uniform shape bound. Embeddedness follows locally and globally for a small continuation of a compact embedded annulus by a fixed embedded tubular chart for an extension of the original immersion and C^1 openness on the negative part. For the positive sliver use its uniformly close immersion and derivative at the root to extend the tangential projection across the root as a local diffeomorphism, with a uniform root collar. Equivalently extend the C^1-small difference from a fixed smooth comparison by reflection across the moving outer rim using a bounded C^1 extension; apply openness on a fixed compact annulus. Compact fixed negative subsets that were embedded remain embedded by the same argument.

The conclusion provides a genuine global-in-angle nonlinear mixed-sign annulus for arbitrary finite symmetric input near an actual root. It does not solve an elliptic Cauchy problem with both original root functions fixed, keep an exact open circular waist arc after reverse propagation, furnish a terminal polar cap, or bound the held displacement of a closed surface.
