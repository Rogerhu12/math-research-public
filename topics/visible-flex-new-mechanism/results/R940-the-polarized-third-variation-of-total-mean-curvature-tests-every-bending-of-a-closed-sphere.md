# The polarized third variation of total mean curvature tests every bending of a closed sphere

**Proved for smooth closed immersed spheres.** Write \(G_X=dX^\top dX\), \(L_X U=DG_X[U]\), \(B(U,V)=dU^\top dV+dV^\top dU\), and use the outward-positive convention \(b=dN\cdot dX\). Use the integral of the **sum** of the two signed principal curvatures for \(M\). Define the symmetric contravariant tensor density \(S_X=(\operatorname{tr}_G b\,G^{-1}-G^{-1}bG^{-1})dA\) and \(T_XZ=DS_X[Z]\). The pairing is tensor contraction integrated over the whole oriented material surface. The following statement separates one realizable time moment from all the tests for a second-order displacement.

## A symmetric cubic on the infinitesimal bending kernel

For three infinitesimal bendings \(U,V,W\), so \(L_XU=L_XV=L_XW=0\), one has the completely symmetric identity
\[
 D^3M(X)[U,V,W]=\langle T_XU,B(V,W)\rangle .
\]
Here the three directional derivatives are affine derivatives of the immersion functional, with the three chosen variation fields held fixed during differentiation. Indeed \(2DM(X)[U]=\langle S_X,L_XU\rangle\) by the [closed first-variation identity](R940-midpoint-stresses-constrain-every-doubling-and-force-large-inverses-on-smooth-isometric-motions.md). Differentiating twice and using \(L_XU=0\) yields
\[
 2D^3M[U,V,W]=\langle T_XV,B(U,W)\rangle+
                \langle T_XW,B(U,V)\rangle.
\]
Exchanging \(U,V\) and using symmetry of \(D^3M\) proves symmetry in the first two arguments of \((U,V,W)\mapsto\langle T_XU,B(V,W)\rangle\). Symmetry in the last two is immediate. This proves the formula including its normalization.

An infinitesimal bending \(U\) that extends to second order at *fixed* metric has an acceleration \(A\) with \(L_X A=-B(U,U)\). Every other infinitesimal bending \(Z\) yields a true stress: differentiating the first-variation identity once and interchanging \(A,Z\) gives \(\langle T_X Z,L_XA\rangle=\langle T_X A,L_XZ\rangle=0\). Hence the actual requirement is
\[
                 D^3M(X)[Z,U,U]=0\qquad\text{for every }Z\in\ker L_X .
\]
Equivalently, the differential at \(U\) of the cubic \(P(W)=D^3M(X)[W,W,W]\), restricted to the bending kernel, vanishes. Its value \(P(U)=0\) alone need not ensure vanishing of this entire differential. For two tangent directions in a regular two-parameter fixed-metric family, the same argument on the mixed acceleration gives \(D^3M[Z,U,V]=0\) for every bending \(Z\). This is a necessary compatibility condition; it alone asserts no existence of an acceleration or finite bend.

## Which smooth stresses occur on a sphere

For completeness, take any smooth symmetric contravariant density \(\tau=\widehat\tau\,dA\) annihilating all \(L_X A\). Testing tangential and normal \(A\) gives precisely \(\operatorname{div}\widehat\tau=0\) and \(b:\widehat\tau=0\). Let \(Q=(\operatorname{tr}_g\widehat\tau^\flat)g-\widehat\tau^\flat\), where both indices of \(\widehat\tau\) have been lowered. In dimension two the first equation is Codazzi for \(Q\), and the second becomes \(\operatorname{cof}_g(b):Q=0\) in an orthonormal frame. Rotate tangent vectors by \(+\pi/2\) using \(J\), with \(dX(Jv)=N\times dX(v)\). The ambient-vector-valued one-form
\[
                  \alpha(v)=dX\bigl(J Q(v,\cdot)^\sharp\bigr)
\]
is closed. In an oriented orthonormal frame the tangent component of \(d\alpha\) is the rotated Codazzi defect, and its normal component on the frame pair is \(\operatorname{cof}_g(b):Q\). Because \(H^1(S^2)=0\), take a single ambient rotation field \(d\Omega=\alpha\). The form \(\Omega\times dX\) is closed since \(\operatorname{tr}(JQ^\sharp)=0\). Integrating again gives \(dZ=\Omega\times dX\), so \(L_XZ=0\). The induced normal variation is \(\Omega\times N\) and
\[
 (D b_X[Z])_{ij}=(\partial_i\Omega\times N)\cdot X_j=Q_{ij}.
\]
At a bending the metric and area variations vanish, so differentiating \(S_X\) gives \(T_XZ=\tau\). The two integration constants represent exactly ambient rotations and translations. This derivation uses neither a sign condition on \(K\) nor division by a principal curvature. The same argument on a multiply connected material region must additionally pay the periods of each of the two one-forms. The assertion here identifies the **smooth** adjoint nullspace. It makes no claim that a distributional adjoint stress for a mixed-type problem is smooth, or that the linearized metric operator has closed range in a chosen norm.

## What a waist-supported scalar time moment buys

For a smooth exact path, \(S_t\) itself generally fails the single-position adjoint equation, since its contraction with \(b_t\) is \(2K_t\,dA_t\). The time derivative \(\partial_t S_t=T_{X_t}\dot X_t\) is a true stress. On a time interval, a construction prescribing \(\langle S_t,H\rangle=f(t)\) with one time-independent tensor \(H\) also prescribes the velocity-stress moment \(f'(t)\), by first taking a primitive of the desired right side. On a time circle an additional period condition appears. A tensor supported on an annulus uses only the geometry of that annulus in this pairing, so this scalar conclusion persists for any actual isometric extension agreeing there.

At a family of positions, if a new parameter allows the common metric to change to second order by \(k\), with first displacement \(U_t\), every smooth infinitesimal bending \(Z_t\) of every position requires
\[
        \langle T_{X_t}Z_t,k\rangle
        =\langle T_{X_t}Z_t,B(U_t,U_t)\rangle .
\]
When the common first metric variation is zero, the right side is the polarized cubic above. If the common first variation is nonzero, the displayed compatibility remains valid but \(U_t\) need not belong to the one-position bending kernel. To invert arbitrary data by the annular radial-radial control alone one must in particular rule out a nonzero additional stress whose radial-radial density vanishes throughout its support, or establish that the actual right sides annihilate such stresses. The same issue applies to linear combinations across material times. An unrestricted global right inverse also needs the requisite spatial estimates, time regularity and control of the nonlinear remainders on one closed movie. A single projected moment neither supplies a filling of the two caps nor proves these independent conditions.

Alexandrov proves first-order stationarity of the total mean curvature of a closed surface and gives the boundary integral when there is an edge. His separate second-order result assumes the first flex is tangent to a compatible family of nonrigid surfaces. Markov relates solutions of the formally varied Gauss–Codazzi–Ricci system to infinitesimal bendings of corresponding order. These hypotheses and conclusions distinguish the primary results from a global continuous inverse for arbitrary prescribed bending data. [Alexandrov, total mean curvature](https://arxiv.org/abs/0812.0053). [Alexandrov, first-order flexes tangent to the nonrigid locus](https://arxiv.org/abs/2109.03503). [Markov, higher-order bendings](https://doi.org/10.1070/SM1988v061n01ABEH003192).


## The full uniform-norm dual at the stated spatial regularity

Let \(X\) be a \(C^2\) immersion of the closed oriented sphere. The three-variation identity above remains valid for \(C^2\) variation fields in \(\ker L_X\): the functional \(M\) is smooth on the open set of immersed \(C^2\) maps since it integrates a smooth expression in their two-jets. The unrestricted first-variation identity passes from smooth maps and variations by \(C^2\) approximation before its derivatives are taken.

A finite symmetric contravariant tensor **Radon measure** \(\tau\) annihilates \(L_X(C^2)\) if and only if its divergence vanishes in distributions and \(b:\tau=0\) as a measure. Indeed \(C^2\) world variations are dense among \(C^1\) world variations in the \(C^1\) norm, which suffices against a measure. Tangential and normal tests, using \(C^1\) coefficients of \(dX\) and \(N\), give the two assertions. The converse follows by the same decomposition. All smooth volume factors used to convert coordinate measures to densities can here be replaced by the positive \(C^1\) area factor of \(g\).

There is a geometric representation of *every* such measure. Define the measure \(Q\) by the same metric adjugate as above and form the measure-valued ambient one-form \(\alpha=dX\,JQ^\sharp\). Its distributional derivative vanishes. One way to verify this without multiplying general distributions is to test against a \(C^1\) function and apply the product rule once to the \(C^1\) frame coefficients. The tangential terms are the weak Codazzi equations for \(Q\), equivalent to the weak divergence equations for \(\tau\); the remaining normal term is the measure \(\operatorname{cof}_g(b):Q=b:\tau\) with the matching area convention. The distributional Poincaré lemma and \(H^1(S^2)=0\) give \(d\Omega=\alpha\). A distribution whose first derivatives are finite measures is locally a function of bounded variation up to an additive constant. Thus \(\Omega\in BV\), in particular \(\Omega\in L^2\) on the compact two-dimensional sphere. The vector one-form \(\Omega\times dX\) has \(BV\) coefficients; its distributional exterior derivative vanishes because \(\operatorname{tr}(JQ^\sharp)=0\) as a measure. Consequently there is a global \(Z\in W^{1,2}\) with \(dZ=\Omega\times dX\), and in every smooth chart its second derivatives are finite measures. The derivative of the normal defined by \(\delta N=\Omega\times N\) gives \(\delta b=Q\) as a measure: differentiating the product once produces the \(d\Omega\) term and cancels the remaining \(L^2\) terms exactly as in the smooth computation. In this weak sense \(T_XZ=\tau\), modulo an ambient infinitesimal rigid motion in the recovered \(Z\). Continuous density \(\tau\) gives continuous \(d\Omega\), hence \(\Omega\in C^1\) and \(Z\in C^2\). A general measure need not yield a classical \(C^2\) bending. Treating all adjoint pressures as smooth would miss this part of the uniform-norm dual.

## One time-independent metric and all time-distributed pressures

Fix a background material metric \(g_*\). Use the pointwise \(g_*\)-operator norm on the continuous symmetric tensors on \(I\times S^2\), with dual total variation given by the nuclear norm on matrix-valued measures. Suppose \(X_t\) varies continuously in spatial \(C^2\). The distance of any prescribed continuous tensor \(R(t,p)\) from the linear images
\[
 {\cal A}(V,H)(t,p)=L_{X_t} V_t(p)-H(p),\qquad
 V\in C(I;C^2),\quad H\in C^1(S^2;\operatorname{Sym}^2),
\]
is exactly
\[
 \sup_{\|\mu\|_*\le1}\ \langle\mu,R\rangle
\]
over measures of the following two kinds of compatibility *simultaneously*. Disintegrate \(\mu=d\nu(t)\,\tau_t(dp)\) with \(\nu\) the time marginal of its total variation. At \(\nu\)-almost every \(t\), \(\tau_t\) must be one of the single-position weak pressures just described. In addition its material marginal must vanish: \(\int_I\tau_t\,d\nu(t)=0\) as a tensor measure on \(S^2\). To see the first condition test against a scalar temporal function times each element of a countable dense set of spatial \(C^2\) variations. These tests separate time for \(\nu\)-almost every pose and density supplies all the others. The second condition follows by testing the static tensor against all smooth material tensors. The two conditions are sufficient by linearity and disintegration. The distance formula is now the Hahn–Banach quotient norm. It needs no closed range assumption. If the admissible position fields are clamped, symmetry-restricted or required to have a prescribed jet, their actual annihilator may be larger.

In particular, consider an actual closed extension for which **every** single-position measure pressure is a multiple of a continuous nonvanishing normalized family \(P_t\). If the pairings \(t\mapsto\langle P_t,H\rangle\) obtained from static tensors are dense in \(C(I)\), the material marginal condition kills every joint pressure measure: write it as \(P_t\,d\eta(t)\), and test against all continuous functions of time by density. The simultaneous linear image is then dense for the whole uniform norm. When the restricted \(P_t\) on the control band is its true velocity stress, prescribing \(\langle S_t,H\rangle\) for primitives of smooth time tests yields this temporal density. One must establish the one-dimensional **measure-pressure** hypothesis or handle its other directions on the actual closed extensions. Density gives neither an attained solve nor a bound on the correcting \(C^2\) displacement.

## A sufficient nonlinear criterion using bounded weak pressures

The size of the true position correction can be built into the same duality. For budgets \(a,b\ge0\), the uniform distance from \(R\) to \({\cal A}(V,H)\) with \(\|V\|_{C(I;C^2)}\le a,\ \|H\|_{C^1}\le b\) equals
\[
 \sup_{\|\mu\|_*\le1}
 \left\{\langle\mu,R\rangle-a\|L^*\mu\|_{(C(I;C^2))^*}
                     -b\|\pi_{S^2*}\mu\|_{(C^1)^*}\right\}.
\]
Here \(L^*\mu\) acts by \(\langle\mu,L_{X_t}V_t\rangle\). Use the support function of the convex image of the two balls and separate its closure from open norm balls about \(R\). This proof remains valid if one chooses a stronger static tensor norm or keeps the comparison fixed by putting \(b=0\). At finite budgets the supremum ranges over **all** measures, including approximate pressures which are not exact annihilators.

For example suppose at every actual successive state with residual \(R=g-G_X\) of size \(e\) the last supremum is at most \(\theta e\), with fixed \(0<\theta<1\), \(a=C e^\beta,\ \beta>1/2\), and \(b=C'e^\gamma,\ \gamma>0\). Choose actual fields in the budgets with an additional distance slack at most \((1-\theta)e/4\). Updating \(X\) by \(V\) and the static \(g\) by \(H\) leaves the exact additional tensor \(dV^\top dV\), of norm at most \(C_*a^2\). For sufficiently small initial \(e\) it is bounded by \((1-\theta)e/4\), yielding a geometric contraction with ratio \((1+\theta)/2\). Both series of updates are summable in their stated norms. Their limits give a continuous family of \(C^2\) immersions with one actual fixed \(C^1\) metric, provided the total correction stays within the initial immersion and positivity margins. Likewise strict embedding, reach and marked-motion margins must contain the total physical expenditure. The tails can then be estimated against the single limiting tensor at any prescribed accuracy. If a prescribed stronger regularity of the limiting metric is required, choose its update norm and summable bounds accordingly. The band moment right inverse by itself does not prove the displayed uniform inequality for all measures on the two caps and all times.


## Singular pressures and the common physical asymptotic directions

Write \(\tau=\tau^{ac}+\tau^s\) relative to any positive smooth material area measure. For a single pose, the singular polar of \(D\Omega\) has rank one at almost every point of its singular variation, by Alberti's rank-one theorem for \(BV\) functions. Multiplication by the injective \(dX J\) and metric index raising preserve the rank of \(Q\); in dimension two the nonzero symmetric adjugate of a rank-one matrix also has rank one. Hence the polar of \(\tau^s\) is a signed multiple of \(v\otimes v\) with \(b(v,v)=0\). In particular a strictly elliptic open cap carries no singular part. On a rank-one parabolic set only the kernel direction is available. This argument concerns the polar of the singular measure; its divergence need not vanish separately from that of the remaining stress. [Alberti, rank-one property, Theorem 4.5 and Corollary 4.6](https://users.dm.unipi.it/alberti/ricerca/1989-91/rangouno.pdf). [De Philippis and Rindler, structure of constrained Radon measures](https://annals.math.princeton.edu/2016/184-3/p10).

If a pressure is entirely supported on one smooth embedded closed material curve, it actually vanishes. In collar coordinates test ambient variations zero along the curve and with arbitrary material conormal derivative; the transverse column of the stress must vanish. Symmetry leaves only the arc-length tangent component, of the form \(\lambda T\otimes T\) in the weak spatial-work equation \(\int T\cdot V_s\,d\lambda=0\), where \(T\) is the spatial unit tangent. Arbitrary traces \(V|_\Gamma\) imply \(T\,d\lambda\) has zero distributional derivative in arc length, hence is a constant vector times \(ds\). A nonzero constant would force this physical curve to be a straight line, contradicting closedness and regularity. The same proof on the interiors of edges of a finite regular graph requires each nonzero edge to be spatially straight with constant axial force, and at each vertex the outgoing forces must balance. No point atom can be a pressure by itself, since the full one-jet of a test variation at one point is free.

There is a stronger statement for a **joint** pressure with zero material marginal. Set \(\Lambda=\pi_{S^2*}|\mu|\), write \(\Lambda=\Lambda^{ac}+\Lambda^s\), and work in a fixed material coordinate chart. For \(\Lambda^s\)-almost every material \(p\) there is a *single* line \(v(p)\) such that every nonzero conditional time stress at \(p\), up to its own variation-null sets, has polar proportional to \(v(p)\otimes v(p)\). At those times \(b_t(v(p),v(p))=0\). The conditional signed coefficients have zero sum, so both signs and at least two distinct times must occur. Here and below a conditional time measure may have atoms or a continuous part.

To prove this, multiply the rotation one-form of each single-time pressure by a continuous time test \(\psi(t)\) and integrate in time. Its spatial derivative remains zero in distributions, so the result is the derivative of a \(BV\) rotation vector. It is absolutely continuous with respect to \(\Lambda\). Take a countable family \(\psi_m\) dense in \(C(I)\). Stack the primitives of any finite initial subfamily as *one* Euclidean-vector-valued \(BV\) function. At \(\Lambda^s\)-almost every point where the stacked derivative is nonzero its polar has rank one, so all its nonzero blocks have the same spatial kernel. Passing through the countable stacks gives a common kernel for all tests. They cannot all produce zero at a point of positive conditional variation except on a \(\Lambda\)-null set: all continuous time tests would annihilate the conditional vector measure, while the maps taking each material stress to the rotation one-form at that time and point are injective. The fixed material kernel therefore annihilates the individual conditional rotation one-forms for almost every time of that conditional measure. Since \(Q_t\) is in coordinates a nonzero scalar times the ordinary adjugate of the conditional symmetric contravariant matrix, \(Q_t(v,\cdot)=0\) gives the asserted common rank-one stress direction for every nonzero term. The requirements \(b_t:\tau_t=0\) and zero static marginal finish the proof. Continuity of the immersed \(C^2\) family makes its coefficient multipliers bounded on these compact charts.

For a finite list of distinct poses this includes their entire spatially singular joint pressure. For a continuum, singular pressures moving with time may sweep out an *absolutely continuous* material marginal. The conclusion about a common spatial kernel must not be applied to that case; the slice-wise rank-one statement still holds at each relevant singular slice.


## A curve transverse to the common asymptotic direction carries no joint pressure

Let \(\Gamma\) be an embedded \(C^1\) material arc. The restriction of a single-pose equilibrium stress to \(\Gamma\) has the form \(v\otimes v\,d\eta\), where \(v\) is tangent to the arc and \(d\eta\) is signed. Other parts of the stress may approach the arc from either side. To prove this locally write \(\Gamma=\{r=0\}\), with \(dr\ne0\), and test ambient virtual work on \(V_h=r\chi(r/h)W\), where \(\chi=1\) near zero and vanishes outside a compact interval and \(W\) is an arbitrary smooth compactly supported ambient vector field on the chart. These \(C^1\) tests are valid by approximation in \(C^1\). Their derivatives are uniformly bounded. They converge pointwise to zero off the arc and to \(W\otimes dr\) on it. Dominated convergence for the full stress variation gives \(dX\,(\tau|_\Gamma)dr=0\). Immersion and symmetry give the stated axial form. The curvature equation now requires \(b(v,v)=0\) almost everywhere with respect to \(|\eta|\). Applying the same argument to two transverse arcs through a point excludes every atom, even in the presence of a bulk stress.

For two poses with one static comparison tensor the two stresses are opposite as tensor measures. Suppose the points with a common real asymptotic direction lie on a countable collection of regular arcs and countably many isolated points. On each arc assume its tangent is not a common asymptotic direction except at countably many points. The singular joint pressure then vanishes everywhere by the preceding result and the common-kernel theorem. In particular a transversal meeting of the two characteristic directions along a rank-loss curve introduces no new curve-supported multiplier. This conclusion controls the singular measure. A regular pressure can remain. For many or continuously many poses the same conclusion applies to a *fixed arc* if at each of its points at most one time has \(b_t(v,v)=0\) for the material tangent \(v\), since zero static marginal forbids a single contributing time. Uncountably many moving arcs can sweep out area.

## The connection differences yield two more static moment conditions and a constructive pairwise inverse

Use the second form \(b_{ij}=-N\cdot X_{ij}\) here. For any material one-form \(\alpha\) common to all poses, select a genuine virtual displacement
\[
 V_t=dX_t(g_t^{-1}\alpha)+f_tN_t .
\]
Its metric differential is \(L_tV_t=2\,\mathrm{sym}\,\nabla^{g_t}\alpha+2f_t b_t\), where symmetrization includes the factor one half. A fixed smooth connection \(\nabla^0\) gives the tensor \(C_t=\nabla^{g_t}-\nabla^0\). After deducting a freely chosen static tensor \(2\,\mathrm{sym}\nabla^0\alpha+B\), the remaining field is
\[
 -2C_t^k\alpha_k+2 f_t b_t-B. \tag{1}
\]
There are no spatial derivatives of the shared controls \(\alpha,B\) in (1). Multiplication by an arbitrary cutoff is valid as its differentiated contribution is identical for all poses and can be absorbed in the static comparison. For tests on immersed \(C^2\) poses the displacements are \(C^1\), which suffice by approximation for a finite measure acting through first derivatives. For every true joint pressure disintegrated over the material base, the conditional time integrals satisfy
\[
 \int C_t^k:\tau_t\,d\nu_p(t)=0,\qquad k=1,2 .
\]
The notation \(\tau_t d\nu_p\) in this display denotes the conditional tensor measure at \(p\). The requirements supplement zero static marginal and \(b_t:\tau_t=0\). They follow from (1) with \(f=B=0\) and arbitrary continuous-in-space test one-forms by smooth approximation. Their meaning is independent of the choice of \(\nabla^0\) by the zero marginal.

For two smooth physical poses let \(\Delta C=\nabla^{g_1}-\nabla^{g_2}\). The following map between finite-dimensional bundles is well defined:
\[
 (\alpha,f_1,f_2)\longmapsto -2\Delta C^k\alpha_k
                         +2 f_1b_1-2 f_2b_2 .
\]
Where it is onto, an arbitrary smooth difference \(R_1-R_2\) is solved algebraically. With smooth positive inner products let \(P\) denote the displayed matrix and use \(P^\ast(PP^\ast)^{-1}(R_1-R_2)\). On a compact surface where the rank is constantly three this is one global smooth right inverse. Equivalently a partition of unity combines local inverses without a commutator in the difference. Set the static update to \(H=L_1V_1-R_1\); then \(L_iV_i-H=R_i\) for both poses. The actual nonlinear metric adds exactly \(dV_i^\top dV_i\). Up to two spatial derivatives of the resulting positions can be estimated by differentiating the single explicit inverse, assuming correspondingly smooth inputs. When the two true metrics agree, \(\Delta C=0\) and two second forms alone cannot span the three-dimensional target. Thus any refinement needs quantitative bounds on the physical residual projections, the singular values and the spatial derivatives of this inverse. In a continuous movie (1) gives a pointwise constructive least-squares family with one shared covector and one shared symmetric tensor plus a normal speed at each time. The unrestricted pressure criterion above includes physical displacement fields outside this explicit family.


### Explicit derivative loss and support at simple rank-two points or curves

At a rank-two point of the last \(3\)-by-\(4\) bundle map, choose an invertible two-column minor and make smooth invertible row and column operations nearby. The two upper pivot equations are ordinary algebraic solves. The remaining equation is
\[
 d_1(x)z_1(x)+d_2(x)z_2(x)=r(x).
\]
Here \(d_1,d_2\) are the remaining entries after Schur elimination; \(d_1=d_2=0\) is the rank-two stratum in this chart. If the actual spatial map meets that stratum transversally, \(y=(d_1,d_2)\) is a coordinate chart near this point. A localized ambient variation of pose one first sets the full residual difference to zero at the point: prescribe \(dV_1=\tfrac12 dX_1 g_1^{-1}(R_1-R_2)\) there, extend its one-jet by an affine function times a smooth cutoff, and subtract its genuine metric differential. The scalar \(r\) then vanishes at \(y=0\), so on a smaller coordinate ball take
\[
 z_j(y)=\int_0^1\partial_{y_j} r(\lambda y)\,d\lambda .
\]
Back substitution gives all four smooth coefficients. Fixed cutoffs patch the coefficients of this formula and of ordinary right inverses; the differentiated common one-form contributes only to the static tensor. This construction works for finitely many such points. For the fixed pair of smooth immersions and its fixed charts, it gives, for every integer \(k\ge0\),
\[
 \max_i\|V_i\|_{C^k}\le C_k\max_i\|R_i\|_{C^{k+1}},\qquad
 \|H\|_{C^k}\le C_k'\max_i\|R_i\|_{C^{k+2}} .
\]
The independent point-jet repair uses only point values. The radial formula may spread the correction inside the selected ball. For data compactly supported in a prescribed open set, restrict the construction to balls and patches inside that set, omitting rank-loss points outside its support. This is an explicit localized linear inverse for the pair of physical poses. The constants depend on the selected pivots and the inverse of the actual transverse derivative. At a pair with identical metrics all connection differences vanish.

For independent second forms on a patch one can need only one projected equation from the outset. Take a smooth covector \(A\) on symmetric tensors whose kernel is their span, and let \(D^k=A(\Delta C^k)\). Then \(-2\alpha(D)=A(R_1-R_2)\). On an oriented sphere with globally independent ordered second forms, their cross product (with a reference inner product on symmetric tensors) gives a global such \(A\), hence a global tangent field \(D\). It must have a zero. The point-jet repair above deals with its transverse zeros without requiring the unmodified data to vanish there. For unconstrained smooth immersion pairs transverse intersections with the rank-two stratum are generic. At fixed first jets the normal second derivatives of the two maps freely prescribe the first two columns and the two tangential components of the second derivatives of pose one freely prescribe the connection-difference columns. Thus the map on immersion two-jets is a submersion onto the matrix space; the rank-two and rank-at-most-one codimensions are respectively two and six (for rank one), so jet transversality on a surface gives finitely many simple rank-two points and no rank-one points. This generic perturbation need not preserve a prescribed symmetric waist, physical motion or metric. [Hirsch, Differential Topology, Chapter 3, Section 2, Theorem 2.8](https://people.dm.unipi.it/benedett/HIRSCH.pdf).

A different repair applies to a whole simple rank-loss curve. Suppose the rank is at least two in a collar of an embedded closed material curve \(\Gamma\), both remaining coefficients vanish on \(\Gamma\), and at every point at least one has a nonzero transverse derivative. One can first realize any prescribed full metric one-jet load on that curve in pose one. In its physical arc length \(s\), take the unit tangent \(T\), write \(q=R_{ss}/2\), and put \(W=-T'\). The integral of \(T\cdot W'\) equals \(\int |T'|^2\,ds>0\) since a regular closed space curve cannot be straight. Choose \(c=\int q/\int|T'|^2\), and a periodic \(\xi\) with \(\xi'=q-cT\cdot W'\). The physical displacement trace \(V=\xi T+cW\) gives \(T\cdot V_s=q\). In any regular transverse coordinate \(u\), prescribe the two components of \(V_u\) by
\[
 T\cdot V_u=R_{su}-X_u\cdot V_s,\qquad X_u\cdot V_u=R_{uu}/2.
\]
The two vectors \(T,X_u\) are independent. The trace and this transverse derivative extend by a first-order normal polynomial and a cutoff. The remaining residual therefore vanishes on the curve. Where \(d_j=u\,h_j\) with \(h_j\) nonzero, take \(z_j=(\int_0^1\partial_u r(s,\lambda u)\,d\lambda)/h_j\) and the other free entry zero. Finite collar patches and ordinary full-rank patches finish the solve. The displayed elementary extension gives the safe estimates \(C^k\) physical displacement from \(C^{k+2}\) loads and \(C^k\) static tensor from \(C^{k+3}\) loads: for the initial curve repair its transverse coefficient depends on one tangential derivative of the trace, and the second scalar division differentiates the residual once. Support can be confined to a chosen collar of the entire closed component and to ordinary patches meeting the data. The length correction can propagate along that component. These bounds do not address higher-order tangency to the rank stratum or a whole continuum of temporal loads against one fixed comparison.


## A shared covector cancels the leading tangential quadratic difference

Write \(b_{ij}=-N\cdot X_{ij}\), and let the columns of \(dX\) be the material derivatives. Take the same material one-form \(\alpha\) on each of several surfaces \(X_i\), with its own real normal displacement \(f_i\). Put
\[
 V_i=dX_i g_i^{-1}\alpha+f_iN_i,\qquad
 (A_i)_{jk}=\nabla^i_k\alpha_j+f_i(b_i)_{jk},\qquad
 (c_i)_k=\partial_k f_i-b_i(g_i^{-1}\alpha,\partial_k).
\]
Differentiating gives \(d(X_i+V_i)=dX_i(I+g_i^{-1}A_i)+N_i c_i^\top\). Its exact Gram is
\[
   G_i'=(g_i+A_i)^\top g_i^{-1}(g_i+A_i)+c_i c_i^\top .
\]
The skew part of \(A_i\) is independent of \(i\), since the difference of the two Levi-Civita connections is symmetric in its lower indices. If the linearized updates give one common tensor, then \(2(A_i-A_j)=g_j-g_i\). With the common matrix \(K=(g_i+2A_i)/2\), subtraction gives
\[
 G_i'-G_j'=(g_i-g_j)/4+
 K^\top(g_i^{-1}-g_j^{-1})K+c_i c_i^\top-c_j c_j^\top.
\]
On a uniformly elliptic compact set of relative metrics, if \(\|g_i-g_j\|\le e\) and \(\max(\|A_i\|,\|A_j\|)\le a\), the tangential quadratic difference is bounded by \(C e(a+a^2)\). Indeed replace each factor of \(A_i^\top g_i^{-1}A_i\) successively by the matching factor for \(j\), using the exact difference \(A_i-A_j\). This keeps the actual normal covectors and their quadratic difference visible.

For two positive metrics the choice \(2K=g_i\# g_j\) cancels the first two terms exactly, by the defining congruence identities for the positive geometric mean. More generally, suppose all \(\det g_i=\det M\) in the given coordinates for a positive common candidate \(M\). If the real displacements can achieve \(2K=M\), the actual new Gram becomes
\[
          G_i'=\frac{2+\operatorname{tr}(M^{-1}g_i)}4\,M+c_i c_i^\top.
\]
The identity follows by applying Cayley–Hamilton in dimension two to \(M^{-1/2}g_iM^{-1/2}\). Its excess scalar is \((\lambda-1)^2/(4\lambda)\), where \(\lambda\) is either eigenvalue of this determinant-one matrix. Realizing this choice with a shared covector requires \(d\alpha=0\) and \(\nabla^i\alpha+f_i b_i=(M-g_i)/2\) in every pose. Even after this system is solved, the indicated normal squares must be controlled. These identities quantify the possible gain in a single physical step on a closed surface.
