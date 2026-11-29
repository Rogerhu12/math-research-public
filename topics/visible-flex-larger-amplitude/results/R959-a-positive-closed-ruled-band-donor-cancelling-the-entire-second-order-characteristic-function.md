# R959. A positive closed ruled-band donor cancelling the entire second-order characteristic function

We construct one smooth embedded closed torus containing a GQRZ principal-normal band on which the full closed-characteristic obstruction of R957 vanishes for every quadratically compatible pair of profiles. The new ingredient is the choice of the real spherical curve and its one positive speed, including both actual closing integrals. The initially infinite list of transverse characteristic tests is the action of a bivariate polynomial with eight independent real coefficients. We pay the eight coefficients at a finite choice of donor, before choosing the actuation.

Consequently there is a path of actual embedded closed surfaces from \(X+\epsilon Y_1\) to \(X-\epsilon Y_1\), with a common open grip and all three Gram errors \(O(\epsilon^3)\) relative to their genuine common endpoint metric. The two profile directions may overlap with linearly independent profile jets on open sets. The endpoint images differ even under reflections. A fixed \(\epsilon>0\) still has an unremoved nonlinear residual. We do not claim an exact or macroscopic flexible closed surface.

The principal-normal band and its compact infinitesimal profile fields are from Ghomi, Qiu, Raffaelli and Zhang, *Nonrigidity of smooth tight surfaces*, §§2.1–2.5. Their formulas are used here for newly chosen physical data. [Authors’ paper](https://borowiecki.dev/pdf/2611.17269).

## Polynomial identity for the whole characteristic function

Use the physical notation of R957. Write \(x=\xi,\ p=1/\sqrt v,\ k=\kappa p^2,\ c=\omega-\kappa p,\ H=x+\omega,\ T_x=x+c,\ j_x=p(x+\omega)=1/u\) and set
\[
 P_x=\kappa H^2-(1+\kappa^2)pH-j_x'',\qquad
 Q_y=p+(y+c)^2/p,\qquad K(x,y)=\frac18\oint P_x Q_y\,ds .        \tag{1}
\]
The subscript on \(P_x,Q_y,T_x\) labels the argument. A prime in these expressions differentiates the actual spherical arclength \(s\) at fixed spectral arguments. The two identities
\[
                   \omega'=p\kappa'/2,\qquad k'=-2p c'
\]
are exact. Write ordinary derivatives of the polynomial \(K\) with \(\partial_1,\partial_2\). Its bidegree is at most \((2,2)\).

Here is an identity for one profile \(f\); its difference between two profiles with equal ruling energy is precisely the obstruction in R957. All products can also be polarized. If \(Z=Y_f/u=fB-\tfrac12 f'[pT+(x+c)B]\), with primes on \(f\) differentiating \(x\), then
\[
 \begin{split}
 {\cal O}(f)(x)={}&\partial_{112}K(x,x)f^2-2\partial_{11}K(x,x)ff'
                         +\partial_1 K(x,x)(f')^2\\
 &+\int_x^\infty \{K(x,y)f''(y)^2+\partial_{22}K(x,y)f'(y)^2\}\,dy .
 \end{split}                                                        \tag{2}
\]
In particular \(K=0\) cancels every closed characteristic, including ones going through the support; cancellation does not depend on disjointness of its components.

We detail the local terms. With \(T_h b=h b'-b,\ h=x+\omega\), the partial integration identity in R957 has the boundary term \([-(bd)/h]\) for \(\int(T_h b)(T_h d)h^{-2}\). Thus the axial primitive \(C_f=\tfrac12\int_{u_-}^u |Y_{f,u}|^2du\) equals
\[
 {1\over8p}\left\{ \int_x^\infty[(p^2+(y+c)^2)f''(y)^2+2f'(y)^2]dy
                       +(x+c)f'(x)^2\right\}
                    +\frac{|Z|^2}{2j_x}.
\]
On the other hand \(\tfrac12\oint|\dot Y_f|^2/u^2
=\tfrac12\oint[|Z'|^2+(j_x''/j_x)|Z|^2]\) by integration around the actual circle. The \(j_x''/j_x\) terms cancel on adding \(P_x C_f\). What remains locally is
\[
 \tfrac12\oint[|Z'|^2+(\kappa T_x/p-1)|Z|^2]ds
               +\tfrac18\oint P_x T_x/p\,ds\, f'(x)^2.
\]
The coefficients of \(f^2,ff'\) are \(\tfrac12\oint\kappa T_x/p\) and
\(-\tfrac12\oint\kappa Q_x\), as in (2). The last summand contributes \(\partial_2 K/2\) to the coefficient of \(f'^2\). That coefficient from the preceding quadratic form equals \(\partial_1K-\partial_2K/2\). To check the latter, use \(E=pT+T_x B,\ E'=p'T+HN+c'B\). After expanding both sides and subtracting the terms without \(s\)-derivatives, eight times their integrated difference is
\[
 \oint[(p')^2+(c')^2+(p^2+T_x^2)p''/p-T_x j_x''/p]\,ds .
\]
As \(j_x=pT_x+k\) and \(k'=-2p c'\), the integrand is \((pp')'+(T_xc')'\). This proves (2) without imposing a condition on higher derivatives of the speed.

Write \(K=\sum_{i,j=0}^2 K_{ij}x^iy^j\). There is one general linear identity
\[
                          K_{11}=2K_{20}+2K_{02}.                 \tag{3}
\]
Indeed, up to the common factor \(1/8\), \(K_{02}-K_{11}/2+K_{20}\) is the integral of \(p^{-1}P_{-c}+\kappa p\), where \(P_{-c}\) means to evaluate after all the fixed-\(x\) derivatives have been taken. The algebraic, nondifferentiated terms cancel at \(H=\kappa p\), and the rest is \(-p^{-1}[(p\omega)''-c p'']=-[\omega''+2p'\omega'/p+\kappa p'']\). Its integral is zero by \(2\omega'=p\kappa'\). Thus the antisymmetric polynomial \((K(x,y)-K(y,x))/(x-y)\) supplies three coefficients in the basis \(xy,x+y,1\). The symmetric kernel of this operation inside (3) is five-dimensional, and the powers \((x+h)^2(y+h)^2\) for five different real \(h\) form a basis of it. This follows by expansion into homogeneous degrees zero through four and the Vandermonde determinant.

## An embedded spherical scaffold valid for arbitrary positive speeds

Fix a sufficiently large integer \(m\) and the GQRZ §2.5 spherical curve obtained from
\[
 \beta(\vartheta)=(1+\sin(m\vartheta)/m)
   e_{\vartheta+2\sin(m\vartheta)/m},\qquad
 B_*=(\beta,1)/\sqrt{1+|\beta|^2}.
\]
Its simplicity, regularity and order-\(m\) axial rotation symmetry follow directly from the formulas as in the paper. We use its upper-hemisphere property and the fact that \(T_z\), for \(T=B'\times B\), takes both signs in each sector. The latter follows from \(T_z\,ds=-\det(\beta,\beta_\vartheta)d\vartheta/(1+|\beta|^2)\). In one sector the vector \(\beta_\vartheta\), in a fixed horizontal radial and azimuthal frame for that sector, is
\((\cos(m\vartheta),1+2\cos(m\vartheta))+O(1/m)\). Its dot product with \((-2,1)\) stays uniformly positive, and its norm is uniformly bounded. The horizontal projection of \(T\,ds\) is \(-J\,d\beta/(1+|\beta|^2)\), for plane rotation \(J\) through \(\pi/2\). Thus all horizontal tangent vectors of \(\alpha' = v T\) make a uniformly acute angle with one prescribed horizontal vector of each sector, independent of the positive speed. This cone condition survives small changes in the directions of the spherical tangent and small changes of its position.

We give the embedding argument since the speeds used below can differ greatly from the original example. In the developed horizontal curve choose its center so the order-\(m\) symmetry is rotation about the origin; the period of the horizontal velocity follows automatically by summing the rotated sector integrals. If the horizontal sector chord is \(D\), the cone bound gives \(D\ne0\) and sector length at most \(C|D|\) with fixed \(C\). The sector endpoints are vertices of a regular \(m\)-gon. Points on sectors whose starting vertices have cyclic index separation \(j\) have distance at least
\(|D|\sin(\pi j/m)/\sin(\pi/m)-2C|D|\).
For \(j\le m/2\) the quotient is at least \(2j/\pi\). Thus only a fixed number of neighboring sectors require consideration. By taking \(m\) sufficiently large at the outset, the tangent cones of any such string have a common strict positive projection. Along this string the projection of the actual curve is strictly increasing, including across a sector endpoint. This proves that \(\alpha\)'s horizontal projection is simple for every positive order-\(m\) speed. The same choices work for the small changes of tangent direction below. In particular \(\alpha\) is embedded when its vertical period is paid.

In one sector choose five successive groups of disjoint small subarcs and a final spare portion. In each group provide two smooth slow subarcs of strictly positive and strictly negative constant spherical geodesic curvature \(\kappa\), and additional great-circle subarcs for the short inserts below. Reserve two more great-circle subarcs with respectively positive and negative \(T_z\). All these modifications are possible inside the stated cone: at a point take the small circle of the desired signed curvature and the same position and tangent (a great circle for zero). In smooth local graph coordinates replace the initial graph by that circle on a smaller interval, interpolating with a cutoff to the old graph outside. Position and first derivative changes are \(O(\delta^2)\) and \(O(\delta)\) for fixed curvature and interval size \(\delta\); positivity of projection onto the local graph axis is preserved. Finitely many such fixed macroscopic modifications and their rotated copies preserve upper-hemisphere simplicity and the sector cone by taking the intervals small. The signed-\(T_z\) reserves are made where the signs already hold; on a great circle \(T\) is constant. Leave collars of the chosen arcs unchanged. Hereafter the macroscopic scaffold is fixed.

## True spherical inserts and the finite-parameter limit

Here \(m\) remains fixed. We introduce a separate integer \(n\), eventually chosen once sufficiently large. In all material parts the physical \(p=1/\sqrt v\) is \(P/n\), where \(P>0\) is a smooth shape of speed. In slow parts \(P\) and the geometry vary on the fixed scale. In a short insert they vary on the scale \(1/n\). Uppercase \(P\) without spectral subscript in this section denotes the positive speed shape, not the polynomial \(P_x\) of (1).

A short bend is realized on a reserved great-circle arc in exact spherical Fermi coordinates, whose metric is \(db^2+\cos^2(b)\,da^2\). Start with a unit-speed plane curve \((A(t),D(t))\) on a fixed finite interval, with tangent \((\cos\vartheta(t),\sin\vartheta(t))\). Its angle is compactly supported, of arbitrarily small chosen supremum, and \(\int\sin\vartheta(t)\,dt=0\). The curve is a graph, straight with zero transverse coordinate near both ends. Insert \((a_0+A(t)/n,D(t)/n)\) on the actual sphere, replacing precisely its longitudinal projection on the great circle. Arclength satisfies \(ds/dt=n^{-1}(1+O(n^{-2}))\); in oriented Fermi coordinates the signed curvature satisfies \(\kappa/n=\chi(t)+O(n^{-2})\) where \(\chi=\vartheta'\). The estimates, with any fixed finite number of \(t\) derivatives, follow from the displayed metric, including \(\cos(D/n)=1+O(n^{-2})\) and the \(O(1/n)\) Christoffel coefficients. Orientation of the transverse coordinate fixes the sign. All curves and the positive speeds are exactly their smooth background near these joins. The shapes and support intervals are fixed before taking \(n\) large, so the constants need not hold uniformly over arbitrary pulse shapes. Rotated copies give a single smooth spherical circle. Small tangent angles, the embedding of the scaffold and the disjoint graph neighborhoods give the same strict half-plane cone and simplicity. A pure speed insert leaves the great circle intact, with \(\chi=0\).

Write \(\Omega\) for the limit of the real \(\omega\). At a short bend,
\[
             \Omega_t=P\chi_t/2,\qquad c\longrightarrow C=\Omega-P\chi .
                                                                  \tag{4}
\]
On each intervening slow part \(\omega\) has variation \(O(n^{-1})\), and \(c\) has the same constant limit. Arrange five successive distinct values \(h_j=0,1,2,3,4\) on the five slow groups. After each group put one short jump to the next value, and finally one from \(4\) back to \(0\). To obtain a prescribed nonzero jump start with a smooth small odd angle \(\vartheta\) about the center, not identically zero, as above. Then \(\chi_t\) takes both signs. Put \(P=1+\lambda e(t)\), with a nonnegative bump on the desired sign, and choose \(\lambda>0\) to give \(\int P\,d\chi/2\) equal to the prescribed jump. These are real positive speeds. A separate parameter in the last amplitude gives a nonzero derivative of the limiting period. For finite \(n\), the complete period \(\oint p\,d\kappa/2\) on one sector converges with its parameter derivative to the sum of the jumps. We use this last parameter to make it exactly zero, smoothly in all remaining controls near their chosen values. For the other inserts below either \(\kappa=0\) or \(P\) is constant on the entire curved portion with zero end curvature; the latter therefore has zero \(\int p\,d\kappa\) exactly. Varying \(P\) inside a slow constant-curvature arc also adds no period. The unactuated slow connectors contribute \(O(n^{-1})\). These facts also show directly why the finite periodicity correction does not alter any limiting derivative in the other controls.

For clarity we work with the coefficient polynomial \(8K/n\) on a single repeated sector with periodic \(\omega\); the full-circle polynomial is \(m\) times it. Coefficients and first control derivatives have finite limits. In the slow part, if \(\omega\to h\), its limit is
\[
          (x+h)^2(y+h)^2\int_{\rm slow}\kappa/P\,ds .             \tag{5}
\]
This follows directly from \(Q_y/n\to (y+h)^2/P\), \(P_x\to\kappa(x+h)^2\) on slow portions; the terms differentiated in arclength are \(O(n^{-1})\) there. In a short insert change to the fixed variable \(t\). Then \(Q_y/n\to(y+C)^2/P\), \(j_x=(P/n)(x+\omega)\), and \(P_x/n\) has the smooth limit
\(\chi(x+\Omega)^2-\chi^2P(x+\Omega)-[P(x+\Omega)]_{tt}\).
Endpoint collars match; the leading contribution of an omitted or added straight segment of length \(O(1/n)\) in the slow integrals vanishes. These substitutions, or the integrated-by-parts version below, prove convergence coefficient by coefficient. First derivatives in the finitely many control amplitudes converge as well, on a fixed compact neighborhood where \(P\) is strictly positive. The spatial graph shapes are fixed during the final root correction.

For the antisymmetric part a more useful explicit limit is available. Put \(a=P_t/P,\ d=C_t\) in a short insert. Its contribution to \((8/n)(K(x,y)-K(y,x))/(x-y)\), after integration by parts on the *periodic* circle, is
\[
     \int\big\{[a(x+C)-d][a(y+C)-d]+d^2
                              -\chi^2(x+C)(y+C)\big\}\,dt .       \tag{6}
\]
Slow parts give zero to (6). To verify the formula first integrate \(-Q_y j_x''\) as \(Q_y'j_x'\). Algebra at an arbitrary physical station gives, for the algebraic part of the antisymmetric integrand,
\[
    2\kappa p(x+y+2c)+(\kappa^2-1)[p^2-(x+c)(y+c)] .
\]
Here one uses \(P_x+j_x''=\kappa(x+c)^2+(\kappa^2-1)p(x+c)-\kappa p^2\). For the derivative part use \(j_x'=p[(p'/p)(x+c)-c']\), expand \(Q_y'j_x'\), antisymmetrize, and divide by \(x-y\). The result is
\[
    [(p'/p)(x+c)-c'][(p'/p)(y+c)-c']+(c')^2+(p')^2 .
\]
In a short part \(p'/p\) and \(c'\) divided by \(n\) tend to \(a,d\); \(p'\) stays bounded. Division by \(n\) of the integral, with \(ds/dt\sim1/n\), gives (6). The integration by parts has no exterior boundary terms and the inserts are on constant background collars. In particular all the jumps used to create \(h_j\) have a definite finite, possibly nonzero, antisymmetric coefficient vector. It is included in the following solve.

## Paying the limiting coefficients with real positive controls

First cancel the three antisymmetric coefficients. At \(h_1,h_2,h_3\), the quadratics
\(V_j(x,y)=(x+h_j)(y+h_j)\) form a basis of the antisymmetric quotient in (6) (with basis \(xy,x+y,1\)). In each of these three groups provide two additional short inserts, away from the jumps.

* For a positive direction leave the great circle intact, set \(P=\exp(\gamma b(t))\) there, where \(b\) is a fixed nonconstant compact smooth bump, and join to slow \(P=1\). Its contribution to (6) is \(+\gamma^2\int(b')^2 V_j\), with no jump. Every positive coefficient has a nonzero derivative at its positive square root.
* For the opposite direction take constant \(P=\eta>0\) through a short bend and its collars. Interpolate from and to the other slow speeds inside adjacent *slow great-circle* subarcs. Choose as angle a pair of opposite copies of a smooth small odd compact angle, with disjoint supports. Each copy has zero integral of the sine. The signed curvature \(\chi\) has zero integral and zero cubic integral over the pair. A dilation of its \(t\) coordinate realizes any prescribed \(M=\int\chi^2>0\), since dilation by length factor \(d\) divides this integral by \(d\) without changing the angle bound. Throughout the pair \(\Omega=h_j+\eta\chi/2,\ C=h_j-\eta\chi/2\). Substituting into (6) gives exactly
\[
              -M V_j+\eta^2\int(\chi_t^2/2-\chi^4/4)\,dt .         \tag{7}
\]
The second summand is a scalar constant polynomial. The slow ramps have no leading coefficient and do not change the plateau value.

Express the already fixed jump contributions in the three \(V_j\). Choose the same finite \(M\) so large that subtracting \(M\) from every coordinate makes them all less than \(-2\). Choose the three finite pulse shapes for this \(M\), then take a single strictly positive \(\eta\) so small that the coordinates of the total scalar term in (7) have absolute values less than 1. The three positive amplitudes now cancel the remaining negative coordinates exactly. The Jacobian in these three amplitudes is invertible in this basis. There is no limiting degenerate speed: \(\eta\) has now been fixed, before \(n\). The symmetric contributions from all these inserts may be large and have not been discarded.

After this solve the remaining coefficient polynomial lies in the five-dimensional symmetric space in (3). On the two constant nonzero curvature slow arcs of group \(j\), vary \(1/P\) by adding a nonnegative multiple of a fixed nonnegative interior bump, starting from any common positive baseline with fixed boundary jets. Formula (5) supplies the direction \(W_j=(x+h_j)^2(y+h_j)^2\) with one strictly positive and one strictly negative scalar multiplier from the two curvature signs. These controls do not change any limiting antisymmetric term or any jump. In each pair, taking positive amplitudes on both arcs allows any desired signed coefficient and permits one amplitude to vary in a neighborhood of its chosen strictly positive value. The \(W_j\) are a basis, so all the remaining coefficients including the symmetric parts of the short inserts are exactly cancelled in the limit. The five active derivatives are independent.

Finally the real normalized vertical period on the sector is
\[
                 n^{-2}\int vT_z\,ds\ \longrightarrow\
                            \int_{\rm slow} P^{-2}T_z\,ds .
\]
The finite short inserts have no limiting contribution to this expression; \(P>0\) with a fixed lower bound for the construction. On the two reserved slow great-circle arcs of opposite \(T_z\), add positive multiples of bumps to \(1/P\), with collars unchanged. The signed integrals vary continuously and strictly from their baseline magnitudes to infinity. Both signs are available, so choose two strictly positive amplitudes with total period zero, with one of them an active parameter of nonzero derivative. Formula (5) gives zero on both arcs. No earlier coefficient or limiting jump is altered.

We pass from this construction to an actual finite integer and real parameters. The last jump was used to make its period exactly zero. Subsequently use the three actual antisymmetric quotient coordinates, any linear projection onto the symmetric space in (3) which is the identity on that space, and the actual normalized vertical period. This gives nine real equations in the three positive speed-insert amplitudes, five slow curvature-sign controls, and one vertical reserve control. At the limiting root the derivative matrix is block lower triangular. Its diagonal blocks are the three independent \(V_j\) with nonzero multipliers, the five independent \(W_j\) with nonzero multipliers, and the strictly monotone vertical integral. All parameters are interior to their positive ranges. The map for each finite \(n\) is \(C^1\)-close on a fixed parameter neighborhood to this limiting map, by the preceding fixed-domain changes of variables, including the last-jump solve. This assertion uses coefficients of complete quadratics, not selected spectral points as a numeric test. For example if \(J\) is the invertible limiting derivative, shrink a closed ball about its root so that \(z\mapsto z-J^{-1}F_n(z)\) has derivative norm at most \(1/2\) on it for all sufficiently large \(n\). Since \(F_n\) at the center tends to zero, that map sends the ball into itself and has a true root. Positivity remains strict on the ball. Fix any one such finite \(n\) and its root. It gives
\[
   B\ \text{simple in the upper hemisphere},\quad v>0,\qquad
   \oint vT\,ds=0,\qquad \oint p\,d\kappa=0,\qquad K(x,y)\equiv0. \tag{8}
\]
The horizontal part of the vector period holds by rotation symmetry, independent of any optimization. The sector cone proved above gives actual embedded horizontal \(\alpha\); the curve \(B\) and all its jets also close. The simple upper-hemisphere condition is compatible with our inserts because all tangent angle changes were chosen arbitrarily small and every insert was an actual local graph. This is an existence choice of finite parameters. No certified numerical upper bound on \(n\), or quantitative normal radius uniform in \(n\), is asserted. The construction freezes \(m,n,B,v\) once and for all.

## Actual closed torus, overlapping directions and cost on its fixed metric

Since the closed \(\alpha\) has simple regular horizontal projection and \(X_s\times X_u=vB\) at \(u=0\), the principal-normal band is embedded for sufficiently small width. For example use local planar inverse maps for its horizontal projection along the central circle, and compact separation off its parameter diagonal. Keep a slightly wider embedded band than the eventual active positive subband. Choose a normal tube coordinate map \((s,u,z)\mapsto X(s,u)+z\nu(s,u)\) on a compact interior subband with slightly more parameter margin on all sides. For small \(|z|\) it is an embedding by the inverse function theorem and compact separation. Take a smooth simple closed curve in its \((u,z)\)-plane with a straight upper segment \(z=0\) containing the whole future perturbation window and both open sewing collars, a lower segment at negative \(z\), and smooth rounded ends within the margins. Such a rounded rectangle can use a smooth nonnegative turning rate flat at its junctions to the straight sides, with opposite pieces translated by symmetry. Its product with the full \(s\)-circle in this normal chart gives the required compact connected embedded torus. We require no tight extension for this step. Increase the additive constant in \(\omega\), if necessary, to put a positive optical interval strictly in the active window; common translation of \(x,y\) preserves (8). The window itself can equivalently be chosen after \(\omega\), inside the straight upper segment, with sufficient margin over all \(s\).

For clarity we can take genuinely overlapping profile directions. Let \(b_0,d_0\) be small real smooth bumps in the same cell interior, not proportional in their first jets on some open interval. Take \(b_0\) nonnegative, nonzero, and \(d_0\) as small in magnitude as needed. Set \(f=b_0+i d_0\). Place identical translates of \(f\) at the first triple of centers from R957, and of \(if\) at its second triple. Call their total \(\Phi=f_1+i f_2\). Because the squares of the two multipliers are \(1,-1\), and the lists have the same count, sum and sum of squares, exactly
\[
     \int x^j(\Phi'')^2 dx=0\quad(j=0,1,2),\qquad
                       \int(\Phi')^2dx=0 .
\]
This argument uses the complex bilinear square. Its real and imaginary parts state equality of the corresponding two real energies and vanishing of their polarizations. Consequently for \(f_\theta=f_1\cos\theta+f_2\sin\theta\), every actual ruling energy (R957, (4)) agrees with that of \(f_1\). The real and imaginary directions overlap on the same physical open regions. Choose the six translates in a fixed-sign subinterval of the continuous flux weight in GQRZ Lemma 2.2 and Proposition 2.3. Those results use precisely the two closing conditions and the stated band formulas, both available here. Taking \(d_0\) small keeps the flux of \(Y_{f_1}\) nonzero.

Now fix \(\epsilon>0\) sufficiently small and take the actual endpoint metric \(g_\epsilon=I_{X+\epsilon Y_{f_1}}\) on this one torus. Set
\[
 \Delta_\theta=I_{Y_{f_1}}-I_{Y_{f_\theta}},\quad
                Z_\theta=\mathcal R\Delta_\theta,\quad
 F_\theta=X+\epsilon Y_{f_\theta}+\epsilon^2 Z_\theta .
\]
Here \(\mathcal R\) is the real clamped periodic Cartesian right inverse from R957. Its first range condition follows from the radial moments; its entire second range condition follows from (2), (8). Thus \(\mathcal L Z_\theta=\Delta_\theta\) exactly on the whole band, all periods and true sewing jets included. Extend both perturbations by zero on the rest of this closed torus. All fields depend smoothly on \(\theta\), and \(Z_\theta=0\) at \(\theta=0,\pi\). The actual full metric error is the explicit tensor
\[
  I_{F_\theta}-g_\epsilon
       =\epsilon^3(dY_{f_\theta}^{T}dZ_\theta+
                    dZ_\theta^{T}dY_{f_\theta})+\epsilon^4 I_{Z_\theta}.
                                                                    \tag{9}
\]
In particular one can make its relative supremum less than \(10^{-6}\) for a sufficiently small fixed positive choice of \(\epsilon\), while all the \(\theta\)'s use the same \(g_\epsilon\). The endpoints have exactly that metric and their enclosed volumes differ by a nonzero linear term in \(\epsilon\); their full Euclidean quotient Hausdorff distance is positive as in R957. Uniform smooth closeness gives embeddedness, a common positive normal radius, and fixed open material on the unchanged exterior. Neither the normalized diameter of that grip nor the normalized held distance or radius demanded by the topic is claimed. The phase interval has a finite angle in profile space, with physical displacement of order \(\epsilon\). Equation (9) retains a definite error for a fixed input unless its actual remaining nonlinear terms are removed. Solving the full finite equation R957 (11), or proving convergence at that same input, remains open here.
