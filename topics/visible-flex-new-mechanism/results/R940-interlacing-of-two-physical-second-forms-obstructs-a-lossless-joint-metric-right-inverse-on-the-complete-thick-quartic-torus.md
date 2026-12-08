# Interlacing of the two physical second forms obstructs a lossless joint metric inverse

On the [complete thick isoperiodic quartic family](R940-the-actual-entire-isoperiodic-quartic-torus-is-embedded-at-every-time-and-its-initial-target-has-a-strict-curvature-reserve.md), the true initial and terminal physical second fundamental forms have interlacing null lines at the published material point $(23/57,62/65)$. Consequently there is a point and a tangent line on the closed material torus at which **both** second forms vanish. This gives a characteristic of the coupled linearized three-Gram matching problem even when every phase can move physically, every material tangent velocity is free, and the entire common target tensor is free. The conclusion concerns an order-preserving right inverse for arbitrary metric residuals. A particular compatible residual or a method with loss of derivatives can still admit a solution.

## The joint principal symbol

At a material point write a variation of the immersion as $dX(w)+fN$. Its Gram variation is $\mathcal L_wG-2fB$, where $B_{ij}=N\cdot X_{ij}$. Give the tangential and scalar normal unknowns their natural first and zeroth orders, respectively. For a nonzero covector $\xi$, the principal tangential range is the two-dimensional space of symmetric tensors $\xi\otimes v+v\otimes\xi$. Contracting a tensor twice with $\eta\in\ker\xi$, $\eta\ne0$, kills precisely this part. The one remaining equation for phase $i$ has normal coefficient $-2B_i(\eta,\eta)$ and shares the scalar target coefficient $-\delta g(\eta,\eta)$ with every other phase.

For finitely many independently variable samples the resulting symbol has full row rank if and only if at most one of the $B_i(\eta,\eta)$ vanishes. This follows by taking one independent normal column per nonzero coefficient together with the common target column. Two vanishing coefficients leave identical rows. For a smooth family with a common flat conformal shape, the corresponding symbol for variation of the logarithmic area density in orthonormal material coordinates is $-2B_i(e_\perp,e_\perp)$, $e_\perp\in\ker\xi$. Finite-dimensional period and area normalization add no local principal column. At a shared zero the symbol lacks a right inverse, excluding a uniform elliptic parametrix on this full deformation space. The principal calculation uses only the material chart; it also applies when its current metrics differ. Freeing the initial surface is already included.

For a time continuum, even a single simple time zero for a given $(x,\xi)$ generally costs a time derivative when dividing a compatible residual by its vanishing multiplier. Several zeros would require the shared target to realize the same projected residual there. These observations do not establish a nonlinear inverse with derivative loss.

## From one strictly interlacing point to a genuine shared characteristic

Write the homogeneous forms as $(a,b,c)$ and $(d,e,f)$, with middle coefficients multiplied by $2$ in the quadratic polynomials. Their binary-quadratic resultant is
$$
R=(cd-af)^2-4(bf-ce)(ae-bd)
  =(af+cd-2be)^2-4(ac-b^2)(df-e^2).
$$
If $R<0$, both forms are indefinite and their two real null lines interlace. Indeed, a real linear change reduces the first to $xy$ up to scale. The sign of the resultant is invariant under this change, and equals the sign of the product of the values of the second form on the two coordinate axes. Opposite signs give interlacing.

The map from the oriented unit direction circle to $\mathbb R^2$ given by $\eta\mapsto(B_0(\eta,\eta),B_1(\eta,\eta))$ traces an ellipse twice. In the interlacing case it avoids the origin and has winding number $+2$ or $-2$. At an elliptic point of the first immersion its first component is definite, so the winding is zero. Every closed regular immersion has such a point: at a maximizer of the squared distance from a fixed point the supporting enclosing sphere forces the normal curvature to be strictly of one sign in every tangent direction. Transport a tangent frame along any path between the two material points. If the two forms together never vanished, the winding would be constant. The contradiction gives a real shared null line. This avoids confusing proportional *definite* forms, whose algebraic resultant can vanish, with real asymptotic directions.

## Directed evaluation on the exact endpoint images

Use the actual binary-rational quintic coefficients and the same two material-translation columns used to certify the marked-motion inequalities. For nominal position $X$, tangent vectors $u,v$ and $C=u\times v$, the unknown true affine correction is $A$ with $\|A-I\|\le\delta<0.0000777951$. The genuine forms after the ambient special conformal map and the positive final scaling are, up to a common positive scalar on each surface,
$$
D_b(AX)\,C\cdot X_{ij}
   + 2\bigl(|b|^2X\cdot C-(A^{-1}b)\cdot C\bigr)
           (AX_i\cdot AX_j).
$$
Here $(Au)\times(Av)=\det(A)A^{-T}C$, so no approximation of the normal field is needed. Bound the error of $A^{-1}b$ by $\delta|b|/(1-\delta)$ and of the tangent Gram by $(2\delta+\delta^2)|X_i||X_j|$. A positive rescaling of each form separately preserves the resultant sign.

Run 48105136017, job 147614705758, gives the strict rational enclosure
$$
-7980687509/10^{10}\;\le R\le\;-7980097087/10^{10}
$$
at the exact original material point $(23/57,62/65)$. This proves the characteristic for the same registered family that has the strict tube and both material-motion bounds. [Exact source](../scripts/r940_certify_a_shared_normal_metric_characteristic_on_the_actual_two_registered_endpoint_tori_by_exact_spline_two_jets.py), commit 40f46876, artifact 16187727237, 539 bytes, SHA-256 `50226ae58611345822e25a72057594eb62eba9f22c2424db8eb9e7c0c7b97621`.

A separate numerical test used actual physical second forms in independently constructed inverse harmonic charts. In nine physical phases all 36 pairs produced both signs. For the two endpoint fields all 3,465 tested relative chart translations also produced both signs. On the $109\times121$ harmonic solve the largest over this translation grid of the spatial minima was $-0.0146466352$, while the minimum of the spatial maxima was $0.4107663420$. This computation covers a finite grid of canonical translations; the rational certificate above is for the original published material registration. [Harmonic chart computation](../scripts/r940_check_shared_asymptotic_directions_in_the_harmonic_charts_of_the_complete_thick_isoperiodic_quartic_torus.py), run 48104403593, job 147612109499, artifact 16188096552, 2,509,306 bytes, SHA-256 `d86a68474562bb2566aee39aa457e34a70f9fb6cc387c5e2e8af2f28b7dc455a`.

## What the shared rays allow at high frequency

Take two actual real principal symbols $a(x,\xi)$ and $b(x,\xi)$, normalized to be homogeneous of degree zero. Locally use $\eta=(\cos\theta,\sin\theta)$ with $\theta=\arg\xi-\pi/2$. On $|\xi|=1$ the Hamilton vector acting on another degree-zero symbol has components $(-a_\theta\eta,\eta\cdot\nabla_xa)$ in $(x,\theta)$. Consequently the first bracket can be computed directly from the differentiated physical second forms. Normalizing each form by a smooth positive factor leaves transversality at a joint zero invariant.

For smooth scalar pseudodifferential operators $A,B$ with these real principal symbols, a characteristic with $\{a,b\}\ne0$ admits a microlocal estimate with half a derivative of loss. Indeed, make both operators self-adjoint by changing order $-1$ terms. After restricting to a smaller conic neighborhood one of $\pm i[A,B]$ has a strictly positive elliptic order $-1$ principal symbol. An elliptic square-root factorization bounds the squared $H^{-1/2}$ norm by its quadratic form and an $H^{-1}$ error. The commutator form is bounded by $2\|Au\|_2\|Bu\|_2$. Auxiliary cutoffs can be chosen with larger support in the same neighborhood, with the cutoff commutators of order $-1$. This calculation describes a transverse characteristic of the smooth operator. A global right inverse would also require control near tangencies, at low frequencies and uniformly under the parameter changes in a nonlinear iteration.

Run 48107302158 evaluated both actual endpoint forms and their material derivatives through the third world derivatives, with the two affine period corrections solved numerically. On 1,286 material grid edges it located a joint zero of the two quadratic symbols to a largest residual of $8.86\times10^{-9}$. The measured absolute first brackets ranged from $0.0057176$ to $376.18$. A separate solve for two symbols and their first bracket found nine distinct candidate tangencies. At these nine points the smaller of the observed maxima of the two absolute second brackets was $3.72756$. Changing the material difference step from $2\times10^{-5}$ to $5\times10^{-6}$ changed a second bracket by at most $1.16\times10^{-5}$. The mesh and root solves give candidate locations for rigorous localization. Completeness of the list and uniform finite type over the entire characteristic set remain open. The certified base is spatially $C^4$ across its spline seams, so the smooth operator estimate also requires a regularity argument before application to this particular entire base. [World derivative and bracket computation](../scripts/r940_measure_transverse_and_glancing_shared_characteristics_of_the_actual_registered_thick_torus_metric_operator.py), job 147622425524, artifact 16188133093, 47,664 bytes, SHA-256 `7f410dbb3566a8e8d858094678f05543ea399e24ff61f0e426812078db22a877`.
