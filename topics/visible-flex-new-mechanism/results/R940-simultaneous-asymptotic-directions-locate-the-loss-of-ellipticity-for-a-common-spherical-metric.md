# Where a common-metric correction on several closed spheres must lose ellipticity

**Proved for smooth immersions.** On a closed sphere a pair of immersions whose second forms have no common real null direction has a surjective linear correction with a free common metric. Every exact isometric pair on a sphere with a nonpositive curvature point necessarily has a common real null direction somewhere. Thus the elliptic correction describes a genuine open set of trial states, but a uniform elliptic right inverse of this form cannot certify a noncongruent exact mixed-curvature endpoint pair. A fixed round open pole patch imposes a stronger restriction on where a true deformation can start.

## The simultaneous symbol and its global stresses

Write \(G_i=X_i^*e\) and \(b_i=dN_i\cdot dX_i\), with independently chosen smooth unit normals. For a prescribed metric difference the linear correction at pose \(i\) is
\[
 {\cal L}_{V_i}G_i+2w_i b_i-H,\qquad
 \delta X_i=dX_iV_i+w_iN_i.
\]
The tensor \(H\) is a single variable shared by all poses. In the spatial principal symbol give \(V_i\) one inverse derivative and keep \(w_i,H\) at order zero. For a nonzero real covector \(\xi\), choose a background unit \(v\in\ker\xi\). The two tangential columns span the two-dimensional kernel of evaluation of a symmetric form on \((v,v)\). The only remaining row at each pose is \(2b_i(v,v)w_i-H(v,v)\). The symbol is onto exactly when at most one pose has \(b_i(v,v)=0\). If two rows vanish their prescribed right sides must coincide in that direction. The variable \(H\) must actually be free for this conclusion.

For two real binary forms \(P,Q\), the projective complex resultant is \((\operatorname{cof}P:Q)^2-4\det P\det Q\). It can be tested in any one common frame. A resultant zero still requires checking for a *real* common ray. A definite form has none. When both determinants have the same value, the formula is \(-\det(P+Q)\det(P-Q)\). Vanishing forms and degenerate pencils can be checked directly on the real unit circle.

On the closed material manifold replace each \(V_i\) by \((I+\Delta_{\rm bg})^{-1/2}\tilde V_i\) with a fixed nonnegative background bundle Laplacian. Call the resulting zero-order operator \(A\). Under the symbol condition \(AA^*\) is elliptic; its kernel is finite dimensional and smooth. With \(T_i\) written as symmetric contravariant tensor *densities*, the exact cokernel equations are
\[
  \operatorname{div}_{G_i} T_i=0,\qquad b_i:T_i=0,\qquad \sum_iT_i=0 .
\]
The first equation is the formal adjoint of the Lie derivative, using the density convention so the last sum uses no pose-dependent area multiplier. When the kernel is zero the right inverse \(A^*(AA^*)^{-1}\) exists. A smooth family of nearby coefficients has smooth tame inverses in the usual smooth Sobolev scale: elliptic estimates control high seminorms, the order-zero inverse bound persists in an open neighborhood, and differentiation uses \(dB^{-1}=-B^{-1}(dB)B^{-1}\). The linear correction returns to physical variables by the stated inverse derivative and the actual tangential and normal decomposition. The Nash–Moser submersion theorem then gives a local open image. The onto version is [Hamilton, Part III, Theorem 1.1.3](https://www.ams.org/journals/bull/1982-07-01/S0273-0979-1982-15004-2/S0273-0979-1982-15004-2.pdf#page=108). A numerical residual needs an effective neighborhood containing its target. A protected collared domain needs an independent relative inverse with the boundary and transmission conditions. Finite-dimensional spatial or temporal tests alone give neither.

## On two spheres the finite-dimensional cokernel is zero

For two poses \(T_1=-T_2=T\). A rank-one nonzero \(T\) is a signed square of a real vector, so it would give a common null direction. On an open set where \(b_1,b_2\) are independent, their joint annihilator is a smooth line generated locally by an invertible tensor density \(E\). Writing \(T=fE\), either divergence equation gives \(df=\alpha f\) for a smooth one-form. A nontrivial solution has no zeros on that neighborhood. Where the two forms are dependent, absence of a common real null forces one of them to be definite. These two types of neighborhoods cover the sphere.

In a definite neighborhood, use positively oriented isothermal coordinates of the positive choice of that second form. The components of \(T\) satisfy \(T^{11}=u,\ T^{12}=v,\ T^{22}=-u\). The two divergence equations for this one pose give \(\partial_{\bar z}(u-iv)=c(u-iv)+d(u+iv)\) with smooth coefficients. The local similarity principle here follows by setting \(h=c+d\overline f/f\) off zeros for \(f=u-iv\), extending \(h\) boundedly across zeros, taking a local Cauchy primitive of \(h\), and multiplying \(f\) by its inverse exponential. The result is holomorphic. Consequently a nontrivial zero is isolated of finite order and its positive eigendirection has index minus one half that order: in this chart the unoriented direction angle is \(\arg(u+iv)/2\). Choosing another smooth background inner product to define the positive eigendirections of an indefinite tensor gives a homotopy through well-defined lines and preserves the boundary index.

Local unique continuation in the two types of neighborhood excludes open zero sets of a nontrivial solution. Its zeros are then isolated and finite. Every compact smooth immersion has an elliptic point, by maximizing squared distance from a center and using its tangential Hessian at the supporting sphere. There \(T\), if nonzero, must be indefinite. The complement of finitely many points is connected, and a nonzero \(T\) cannot have rank one, so it is indefinite everywhere off its zeros. Its positive eigenline is an unoriented line field on the sphere with only nonpositive singular indices. Their sum must be Euler characteristic two, a contradiction. This establishes surjectivity for two poses under the stated symbol condition. The argument does not eliminate general stresses involving three or more combined poses.

## An exact mixed-curvature pair cannot stay in that open set

Suppose \(G_1=G_2=g\). At one elliptic material point choose \(\sigma=1\) or \(-1\) making \(b_1,\sigma b_2\) of the same definite sign there. Write \(D=b_1-\sigma b_2,\ C=(b_1+\sigma b_2)/2\). Gauss and Codazzi give
\[
 \operatorname{cof}C:D=0,\qquad \nabla_iD_{jk}=\nabla_jD_{ik}.
\]
In a \(g\)-orthonormal frame a nonzero rank-one \(D=\operatorname{diag}(d,0)\) gives \(C_{22}=0\), hence its kernel is a common null line for both actual poses. Suppose no such common ray anywhere. Off its zeros \(D\) is invertible. At a zero the two signed forms coincide, so the absence of a real null forces \(C\) definite. The tensor density \(T=((\operatorname{tr}_g D)g^{-1}-D^{\sharp\sharp})\,dA_g\) is divergence-free by Codazzi, and \(T:C=0\). The definite-neighborhood argument just proved gives isolated nonpositive-index zeros unless \(D\) vanishes on an open set. If the open zero set is nonempty its boundary also consists of points with \(C\) definite and the same local continuation makes it closed. Thus \(D\) vanishes identically in that case. Otherwise \(T\) is indefinite near the chosen elliptic point and hence off its finite zeros everywhere. The same line-field index contradiction applies. We conclude \(b_1=\sigma b_2\) globally. The fundamental theorem of surfaces gives congruence after allowing an ambient reflection. Any point of \(K\le0\) now automatically has a common null line. In particular every exact pair with even one nonpositive-curvature point meets the simultaneous characteristic set.

For a smooth time-dependent isometric family with fixed \(g\) and at least one nonpositive-curvature point, **each physical time has a real ray on which both \(b_t(v,v)=0\) and \(\partial_t b_t(v,v)=0\)**. Indeed take \(D=\partial_t b_t\) and \(C=b_t\). Differentiated Gauss and Codazzi give the same two tensor identities. If both scalars never vanished together, a nonzero rank-one \(D\) would be impossible and a zero of \(D\) would force \(C\) definite. The same isolated zero and index argument gives \(D=0\) globally. At any nonpositive point there is then a simultaneous real zero after all. The nonsimple root can lie inside a separately solved band and it need not have even finite multiplicity.

There is a further restriction in the [closed meridian construction](./R940-one-meridian-coefficient-and-both-end-patches-exact-by-an-interior-direction-flow.md). If two exact poses coincide up to a rigid motion on an open polar patch, their signed second forms agree there. At a boundary point of the interior coincidence set where variation starts, \(D=0\) and \(C\) cannot be definite by the local continuation argument. Therefore \(K\le0\) there. If the poses are smooth, the full spatial jet of \(D\) vanishes at the point by continuity from the open side. Use the same intrinsic frame for the two symbols \(b_i(v,v)\), with the signed convention above. At a common real null direction their full jets coincide. The Poisson bracket of the two symbols and every iterated bracket of length at least two vanish there. Under \(C^3\) regularity their first derivatives coincide and the first bracket vanishes. This condition concerns the boundary of an open region of exact equality. It does not follow from fixing a polar point or its tangent alone.

## Continuous clock and the limit of the principal-symbol test

For a compact time interval and one spatial ray, put \(\beta(t)=2b_t(v,v)\) and \(r(t)=R_t(v,v)\). The principal equation is \(\beta(t)w(t)-h=r(t)\) for one time-independent scalar \(h\). If \(\beta\) has one simple zero \(t_*\), the choice \(h=-r(t_*)\) and
\[
 w(t)=\frac{\int_0^1 r'(t_*+u(t-t_*))\,du}
             {\beta(t)/(t-t_*)}
\]
extends smoothly there. If it has no zeros bounded away from zero, use \(h=0\). In a neighborhood of a simple root extended slightly beyond a temporal endpoint use the same formula. On the compact unit cosphere, where these alternatives cover with uniform bounds and unambiguous single roots, local choices of \(h,w\) can be combined with a time-independent smooth partition in the spatial ray. Lift \(h\) to \(h\,v^\flat\otimes v^\flat\) and solve the remaining two tangential symbol rows. The construction costs a temporal derivative in the scalar division. Multiple distinct roots impose equality of the values of \(r\) there; higher multiplicities also require the intervening time derivatives to vanish. Distinct branches also need a *single* physical \(H\) at operator level. For example with the exact model \((t-P)w_t+H=f_t\) and a self-adjoint \(P\), a smooth solution prescribes the diagonal spectral value of \(H\) from \(f_t\) on the spectrum. A second branch \((t-Q)\) can prescribe a different value. Scalar division at a single spatial ray does not certify equality of those requirements. Spatial-frequency dependent evaluation at \(t_*(x,\xi)\), its lower-order commutators, boundary transmission and the full infinite-dimensional global inverse are not proved by this symbol calculation.

If a joint solution is constructed by a fixed reproducible convergent series, bounds on \(\sum_{j>n}\|\delta g_j\|\) define one computable limiting \(g_*\) to which every refinement can be compared. Summable corrections in \(C^0_tC^2_x\) preserve the regularity of an all-time limit. The five- and nine-pose certificates with different fitted tensors do not provide these tails or the missing time intervals.

## Every positive-to-negative material route has an opposite-sign crossing for a near pair

This more localized condition uses only two exact poses. Orient the normals consistently through their continuous family. On the common material surface take \(C=(b_1+b_2)/2,\ D=b_1-b_2\), with determinants and norms relative to \(g\). Then
\[
                  \det C=K-\tfrac14\det D .
\]
On a positive component the two forms have the same definite sign, hence \(C\) is definite. If \(K\le-k_0<0\) and \(\|D\|_{\rm op}<2\sqrt{k_0}\) somewhere, \(C\) is indefinite there. Every material curve from the former region to that point must encounter \(\det C=0\). At a rank-one encounter choose a positive orthonormal frame whose first vector \(v\) spans \(\ker C\). The relation \(\operatorname{cof}C:D=0\) gives \(D(v,v)=0\). Thus \(b_1(v,v)=b_2(v,v)=0\), and \(m_i=b_i(v,Jv)\) satisfy \(m_1=-m_2\) and \(m_1^2=-K\). At a rank-zero encounter the two forms are negatives of each other. The positive-component sign rule excludes \(K>0\), so again there is a common real ray. At either kind of encounter
\[
                  -\tfrac14\|D\|_{\rm op}^2\le K\le0 .
\]
Consequently if the two poses are \(O(\Delta t)\) apart in second form, a crossing sits in the \(O(\Delta t^2)\) curvature window on *each* such route. Near a regular zero level with \(|\nabla K|\) bounded below this also bounds distance to that level, locally. The intersection can be disconnected or degenerate.

At a rank-one encounter, take a unit \(\xi\) with \(v=J\xi^\sharp\) and the real symbols \(q_i(p,\xi)=b_i(J\xi^\sharp,J\xi^\sharp)\). In a geodesic orthonormal frame the fiber gradients at a common root have magnitude \(2|m_i|\) and lie along \(v\), with the common orientation sign. Hence on this opposite-sign branch
\[
   |\{q_1,q_2\}|=4\sqrt{-K}\,|(\nabla_v C)(v,v)|
       =\frac{4\sqrt{-K}}{|\operatorname{tr}_g C|}\,
                        |\partial_v\det_g C| .
\]
The second equality differentiates the determinant at rank one. A negative intersection whose common ray crosses the average determinant level transversely gives a genuine first Poisson bracket. Tangency to that level or \(K=0\) makes the first bracket vanish. This explains why a transverse calculation on the equal-sign waist branch alone cannot settle all encounters of a near pair with positive poles and a negative belt. The exact determinant identity uses one common metric; raw approximate poses need their own numerical and interval comparisons.


## Rotating parabolic directions force a two-time window

At a common material point of \(K=0\) where \(b_t=k(t)e_t^\flat\otimes e_t^\flat\) has rank one, take the time-independent \(g\)-unit \(v\perp e_{t_0}\). Then \(\beta(t)=b_t(v,v)\) has
\[
 \beta'(t_0)=0,\qquad
 \beta''(t_0)=2k(t_0)\omega^2
     =2\big(\partial_t b_t(v,e_{t_0})\big)^2/k(t_0),
\]
where \(\omega\) is the angular speed of the kernel line in the fixed material metric. For the sign choice \(k>0\), a nonzero \(\omega\) gives a strict temporal minimum. At nearby negative-curvature material points choose \(v(p)\) to be the negative principal direction of the \(t_0\) form, continued from the parabolic kernel. The same normal curvature is negative at \(t_0\) and positive at each \(t_0\pm h\) for fixed sufficiently small \(h>0\) and all sufficiently close such \(p\). Thus one fixed material point and directional ray have two distinct zero times, one on each side. An open set of rays retains these strict inequalities. If \(t_0\) is at a temporal endpoint this observation requires an extension to both sides.

There is an explicit compatibility formula for the two roots of the *principal symbol*. Include spatial point and covector in a parameter \(z\). Near a nondegenerate temporal extremum of the signed symbol \(\beta\), the parametric Morse lemma gives smooth coordinates with \(\beta=\sigma(\rho^2-y(z))\), \(\rho\) monotone in \(t\), \(\sigma=\pm1\). At a transverse parabolic transition \(y\) is a regular parameter: choose a smooth extension of the null covector along the nondegenerate small-eigenvalue branch of the reference second form; the derivative of the critical value of \(\beta\) then equals its spatial derivative, which at that point is a nonzero multiple of the derivative of \(K\). Split a smooth prescribed wave-packet principal amplitude into its temporal even and odd parts
\[
              r(z,\rho)=E(z,\rho^2)+\rho O(z,\rho^2).
\]
Both functions of the squared variable are smooth up to zero, by Taylor expansion with the even symmetry (and the analogous odd expansion after division by \(\rho\)); use any smooth local extensions to negative squared arguments. With one \(t\)-independent \(h\), the equation \(\beta w-h=r\) requires and, locally at symbol level, is sufficient under the single condition \(O(z,y)=0\) on \(y\ge0\). For \(y>0\) this is the odd divided difference across the two roots, and at zero it is \(r_\rho(z,0)\). Put \(h=-E(z,y)\). The quotient for \(w\) is the sum of the smooth divided differences of \(E\) and \(\rho O\) in the squared variable plus \(\sigma\rho O(z,y)/(\rho^2-y)\). The last term vanishes when \(y\ge0\); on \(y<0\), \(O(z,y)\) is flat at \(y=0\) by the compatibility on the open positive side and smoothness in the regular parameter. The term therefore extends smoothly through the root collision. This neither supplies a pseudodifferential inverse for the complete system nor turns unfiltered point values of the metric residual into an invariant.
