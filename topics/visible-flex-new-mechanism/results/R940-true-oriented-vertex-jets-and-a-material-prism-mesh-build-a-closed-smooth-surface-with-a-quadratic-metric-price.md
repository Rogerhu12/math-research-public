# Oriented vertices and a material prism mesh build a closed surface with a quadratic metric price

Let \(M\) be a connected, closed, oriented triangulated material surface. At any time give its finitely many vertices world positions \(p_i\) and unit normals \(n_i\). Additional compact sets of prescribed position and normal pairs are allowed. For every two prescribed pairs, including the additional ones, require
\[
       |p_i+Rn_i-p_j+Rn_j|\ \geq\ 2R .
\]
Both orders occur. At a point of a material triangle write \(x=\sum_i w_i p_i\) and \(n=\sum_iw_i n_i\) in its barycentric coordinates. All triangles are nondegenerate. Let their largest physical edge be at most \(h\), put \(s=h/R\le 1/10\), \(b=h^2/(4R)\), and assume the map
\[
         M\times[-b,b]\longrightarrow\mathbb R^3,\qquad (u,z)\longmapsto x(u)+zn(u)
\]
is an embedding. This last condition can be tested on the parametrizations of triangle pairs and their common faces. The maps are polynomial in barycentric coordinates and height. All conditions may be uniform through an entire motion.

There is then a closed embedded \(C^{1,1}\) surface of the specified topology through all mesh vertices, with their prescribed oriented normals. It carries a continuous material registration \(Z\), differentiable on each closed face from that side. Its diameter differs from that of the vertex set by at most \(2b\), and its reach is at least
\[
       r_{\rm mesh}=R\left(\sqrt{1-s^2/3}-s/\sqrt3-s^2/4\right).
\]
The construction simultaneously includes every *connected* additional prescribed patch that meets this component. For a graded mesh the inequalities below can be applied with the individual face size wherever they are local.

## From the stored sites to the closed level

Take the [sharp signed-center extension](R940-the-two-signed-center-sets-have-an-optimal-gradient-extension-and-their-second-moments-constrain-every-closed-tube.md). It gives a world function \(F\) with \(F(p_i)=0,\nabla F(p_i)=n_i\) and \(\operatorname{Lip}\nabla F\le1/R\), also for the supplementary data. For a finite moving set, or compact supplementary centers moving continuously in Hausdorff distance, its dual maximum formula gives local \(C^1\) continuity in time. The two signed sphere inequalities imply \(|n_i-n_j|\le |p_i-p_j|/R\) by adding their squares. With \(V=\sum_i w_i|p_i-x|^2\) the variance identity gives
\[
 V=\sum_{i<j}w_iw_j|p_i-p_j|^2\le h^2/3,\quad
 |F(x)|\le V/(2R),\quad |\nabla F(x)-n|\le \sqrt V/R,\quad |n|^2\ge1-V/R^2 .
\]
The Taylor linear terms in the second inequality cancel at the barycenter. On \(|z|\le b\) set \(\delta=s/\sqrt3+b/R,\ m=1-s^2/3-\delta\). Then
\[
 |\nabla F(x+zn)-n|\le\delta,\quad
 \partial_z F(x+zn)\ge m>.936,\quad |\nabla F(x+zn)|\ge r_{\rm mesh}/R .
\]
In particular \(mb>h^2/(6R)\). The heights \(-b,+b\) have opposite signs and there is a unique continuous zero height \(z(u)\). At every vertex \(z=0\). The compact zero graph \(Z=x+zn\) embeds by the prism assumption. Near any of its points the world zero level is a regular two-manifold, so invariance of domain makes \(Z(M)\) relatively open in the complete zero set. Compactness makes it relatively closed. This proves the assertion about supplementary connected patches even if another component elsewhere has singularities. Taylor comparison of any two points of this component gives
\[
           2r_{\rm mesh}|N_p\cdot(q-p)|\le |q-p|^2 ,
\]
which pays both ordered normal balls globally. The vertex diameter is the diameter of the affine mesh, and the graph moves it by at most \(2b\).

## The actual material metric

Let the minimum of the three altitudes of each triangle be at least \(\rho\) times its *own* longest edge. Write \(P_T\) for projection on its affine tangent plane. At a vertex \(i\), Taylor at \(p_i\) gives \(2R|n_i\cdot(p_j-p_i)|\le|p_j-p_i|^2\). Expanding a tangent vector in the two edges using the barycentric gradients gives \(|P_Tn_i|\le s/\rho\). The same bound holds for \(n\), and \(\|dn\|\le2/(\rho R)\) in physical face coordinates. Put
\[
 a=\frac{2b}{\rho R},\qquad
 q=\frac{s/\rho+\delta+(1+\delta)a}{m},\qquad
 e_{\rm mesh}=2a+2(s/\rho)q+(a+q)^2 .
\]
Implicit differentiation gives \(\|dz\|\le q\). Indeed, in a unit face direction \(u\) the numerator in the implicit derivative is \(\nabla F(Z)\cdot(u+z\,dn(u))\). Since \(dZ(u)-u=z\,dn(u)+dz(u)n\), its component along \(u\) has absolute value at most \(a+(s/\rho)q\), and its norm is at most \(a+q\). This proves, including the one-sided traces on each edge,
\[
           (1-e_{\rm mesh})\,dx^2\ \le\ dZ^2\ \le\ (1+e_{\rm mesh})\,dx^2 .
\]
Here \(dx^2\) is the complete affine Gram on that material face. With \(\rho=1/2,\ h/R=10^{-4}\), one has \(e_{\rm mesh}<1.896\,10^{-7}\); at \(R=.87\) the resulting whole-normal radius exceeds .8699497. These figures describe the price on top of whatever the actual input mesh has certified.

## Passing to smooth world positions and material labels

A compact time family of the resulting components with strict geometric margins can be smoothed continuously in time. Without protected patches, convolve the world functions \(F\) with one positive kernel of radius tending to zero. Their spatial gradients converge uniformly on the common compact set, their gradient Lipschitz bounds stay at \(1/R\), and the preceding implicit height and face derivative estimates change by arbitrarily little. Every mollified zero component is smooth. An additional smooth patch can be held literally fixed on any compact subset of its interior by [relative smoothing of the signed distance](R940-a-complete-positive-reach-initial-skin-can-be-smoothed-relatively-to-its-actual-hard-open-patches-with-arbitrarily-small-geometric-loss.md). One uses common compact collars and uniform geometric margins in time. The ordinary area and curvature integrals of the new patch outside the protected part have to be evaluated on the new image.

For clarity, a separate finite clock for *material smoothing* can be used with any chosen smooth material atlas and smooth static metric \(g\). Suppose the pre-smoothed, orientation-preserving face maps already have Gram in \([(1-e)g,(1+e)g]\). In a small material neighborhood express their one-sided differentials in the same fixed frames. Let \(J\) be a uniform upper bound on the diameter of the set of limiting differentials at every edge or vertex, in \(g\)-orthonormal source units and world Euclidean units. This includes their full values in the surrounding three-space. Continuous traces on each closed face and compactness give diameter \(J+o(1)\) on every sufficiently small convolution neighborhood. Smooth the position maps in fixed material charts with a positive spatial kernel and a fixed smooth partition of unity. The derivative is a convex average of the local differentials up to \(o(1)\), from the chart and partition derivatives. For each fixed unit material direction the variance identity bounds the loss in the squared norm of this average by \((J+o(1))^2/2\). The upper Gram bound is unchanged up to \(o(1)\). Nearest projection back to the already smooth physical surface changes the derivative by \(o(1)\), since the tangent planes of that one smooth component vary continuously in the small neighborhood. The resulting smooth maps are positive local diffeomorphisms if \(1-e-J^2/2>0\) and the original orientation branch is maintained. For example, this branch is maintained whenever the local derivative diameter is strictly below \(\sqrt{1-e}\). The smoothed maps are homotopic to the former homeomorphisms by projection of the short straight interpolation, hence are global diffeomorphisms. One obtains a genuine smooth-material movie on the very same smoothed images with lower Gram bound \(1-e-J^2/2-o(1)\). The compared source Gram can also be a certified smooth tensor in the same atlas. Strictly separated finite marked points may be restored after the first world smoothing by an arbitrarily small position tolerance in their witnesses.

A complete smooth candidate with strict radius and spectral margins admits meshes of this type at sufficiently small size. In smooth material charts choose shape-regular triangulations with uniformly good affine interpolation of the identity and continuous normals taken from the physical candidate. The piecewise prism maps are piecewise \(C^1\)-close to the smooth normal coordinates on the thin box after identifying the source with a fixed material collar. Local coordinate charts give injectivity for neighboring material points by the common near-identity derivative bound, and the existing embedding and compactness separate nonlocal material pairs. The limiting differential jump in these charts tends uniformly to zero. The reconstructed tangential metrics and tube estimates therefore approach the original ones. This gives a finite sufficient formulation of the missing-disk problem. On the [actual closed topological realization](R940-a-closed-embedded-torus-realizes-the-entire-crossing-of-a-fixed-polar-ball-on-its-exactly-isometric-handle.md) the exact handle and both signs through the half-unit ball are known. A closed, registered set of disk triangles passing the opposite-center, prism and metric conditions at the required radius is the outstanding geometric input.

## A convex determination of all missing normal jets

For a fixed candidate mesh the unknown vertex normals can be found by convex optimization. Let \(w_i\) be unrestricted vectors in length units, intended as gradients of a world function whose gradient has Lipschitz constant one. For \(d=p_i-p_j\) impose
\[
   |w_i-w_j|^2+2|(w_i+w_j)\cdot d|\le |d|^2 .                 \tag{1}
\]
For each sign this is a \(4\)-by-\(4\) positive-semidefinite constraint, with lower block \(I_3\), off-diagonal \(w_i-w_j\), and upper entry \(|d|^2\pm2(w_i+w_j)\cdot d\). Hard physical jets can be fixed by \(w_i=RN_i\). A common upper bound \(|w_i|\le W\) is a second-order cone constraint.

These inequalities have precisely the required world extension. Define upper quadratics \(U_i(y)=w_i\cdot(y-p_i)+|y-p_i|^2/2\) and lower quadratics \(L_i(y)=w_i\cdot(y-p_i)-|y-p_i|^2/2\). Completing the square gives \(L_j\le U_i\) on all of space for all ordered pairs exactly when (1) holds. The greatest convex minorant of \(\inf_i U_i+|y|^2/2\), minus \(|y|^2/2\), is a \(C^{1,1}\) extension with \(\operatorname{Lip}\nabla F\le1\). Indeed the function before minorization has upper second difference \(2|v|^2\), and translating a nearly minimizing convex combination by \(\pm v\) preserves this bound for the minorant. The functions \(L_i+|y|^2/2\) are affine and lie below that minorant. Thus \(L_i\le F\le U_i\), giving the exact zero values and gradients \(w_i\). This proof also applies to compact supplementary data. For continuous time data in a bounded region the convex envelopes vary continuously on compact sets: minimizing convex combinations with barycenter in a compact set have uniformly bounded second moment by the common coercive quadratic lower bound. A Hausdorff perturbation of the jets changes their upper obstacles there by at most a constant times the perturbation times \(1+|y|\), which integrates uniformly over the combinations. The common derivative bound then gives local \(C^1\) continuity.

Fix known prism directors \(v_i\), \(|v_i|\le1\), with \(v=\sum_i w_i^{\rm bar}v_i\) for the barycentric coordinates \(w_i^{\rm bar}\). Use the columns \(x+zv\) in the embedding test above, and maximize a single \(L\) under all the constraints
\[
             w_i\cdot v_j\ge L \qquad (i,j\text{ in the same triangle}).
\]
For all \(|z|\le b\), the difference between \(\nabla F(x+zv)\) and the barycentric average of the \(w_i\) is at most \(\eta=h/\sqrt3+b\). Indeed (1) includes \(|w_i-w_j|\le|p_i-p_j|\), and one can apply the barycentric variance estimate directly to the difference with \(\nabla F(x)\). Consequently \(\partial_zF\ge L-\eta\). If
\[
                    r_*=L-\eta>0,\qquad b r_*>h^2/6,
\]
the same prism constructs a closed zero component of reach at least \(r_*\). The branch orientation, vertex interpolation, relative hard-patch result, and parameter smoothing are as above. A vertex of the new surface has true outward unit normal \(w_i/|w_i|\) for the chosen orientation. No unit-sphere constraint enters the optimization.

The relative metric price can be computed with the chosen directors. In a physical face let \(D_v=\|dv\|\), \(\tau=\max_i|P_Tw_i|\), and \(\zeta=\max_i|P_Tv_i|\). One may bound \(\tau\le h/\rho\) directly by the quadratic jet obstacles or impose a sharper projected cone bound. In the above estimate for \(e_{\rm mesh}\) replace \(a,q,s/\rho\), respectively, by
\[
         bD_v,\qquad \frac{\tau+\eta+(W+\eta)bD_v}{r_*},\qquad \zeta .
\]
The metric and tube bounds therefore admit separate per-face refinements. Known polynomial paths of positions and directors give time-dependent inequalities still convex in the coefficients of polynomial unknown jets. Uniform positivity can be certified by Bernstein subdivision or exact univariate polynomial inequalities.

The world positions and common static face forms can also move in one convex step. For \(i\ne j\) set \(t_\sigma=d+\sigma(w_i+w_j)\). The two exact inequalities in (1) are equivalent to
\[
              |t_\sigma|^2\ge 2(|w_i|^2+|w_j|^2),\qquad \sigma=\pm1.
\]
Fix \(a_\sigma\) at its reference value \(t_\sigma\), then impose the convex constraint
\[
      2a_\sigma\cdot t_\sigma-|a_\sigma|^2
            \ \ge\ 2(|w_i|^2+|w_j|^2).
\]
It loses exactly \(|t_\sigma-a_\sigma|^2\) on that side, and is exact to first order there. An alternative second-order cone uses the fixed unit reference direction \(u_\sigma=a_\sigma/|a_\sigma|\) whenever \(a_\sigma\ne0\):
\[
             u_\sigma\cdot t_\sigma\ \ge\ \sqrt{2}\,|(w_i,w_j)|.
\]
This condition remains exact for changes of the magnitude of \(t_\sigma\) along its reference ray. Omit the tautological self-pairs. For the material derivative matrix \(D\) of each affine triangle, the upper Gram inequality \(D^\top D\preceq G_+\) is a Schur constraint. The lower one is implied by \(D_0^\top D+D^\top D_0-D_0^\top D_0\succeq G_-\), at the known reference matrix \(D_0\). Its exact buffer is \((D-D_0)^\top(D-D_0)\). At a fixed trial metric tolerance the choices \(G_\pm=(1\pm e)g\) are affine in the unknown common static form \(g\). The prism, material atlas, and true marked and unmarked tests still apply to the resulting physical positions.

## Exact face metrics without a mesh-size error term

Finite vertex data admit direct certification of the registered face Gram, including all times and all material directions. This can replace the estimate proportional to \(h^2/R^2\). Put \(a_i=p_i-w_i\) and use the extension of the preceding section. The convex conjugate of the function before minorization is
\[
          g^*(k)=|k|^2/4+\max_i\{k\cdot a_i/2-|a_i|^2/4+|w_i|^2/2\}.
\]
For each material evaluation write \(Z=x+zv\). Introduce a vector \(k\), a scalar \(m\) and convex weights \(\lambda_i\) such that
\[
\begin{gathered}
 m\ge m_i=k\cdot a_i/2-|a_i|^2/4+|w_i|^2/2,\quad
 \lambda_i\ge0,\quad \textstyle\sum_i\lambda_i=1,\quad
 \lambda_i(m-m_i)=0,\\
 k=2Z-\textstyle\sum_i\lambda_i a_i,\qquad
 Z\cdot k-|k|^2/4-m-|Z|^2/2=0,\qquad |z|\le b .
\end{gathered}
\]
Indeed \(k\) maximizes \(Z\cdot k-g^*(k)\), the last equality sets \(F=0\), and \(k\) is unique by strong convexity. Four nonzero weights suffice by Carathéodory in three dimensions. Different admissible weight choices give the same \(G=k-Z=\nabla F(Z)\). If the prism assumptions and slope test are used, the zero height and the positive denominator \(s_0=G\cdot v\) are also uniquely determined.

For the two material columns set \(B=dx+z\,dv\) and \(C=s_0 B-vG^\top B\). Then the exact face Gram is \(C^\top C/s_0^2\). The tests against two material forms are precisely
\[
        C^\top C-s_0^2 g_-\succeq0,\qquad
        s_0^2 g_+-C^\top C\succeq0 .
\]
They hold one-sided on all triangle boundaries. These constraints can be checked on each active subset or on the displayed system directly. With semialgebraic moving vertices, columns, and target forms this is an exact finite real-algebraic verification over the whole spatial and temporal domain. The same evaluation on two neighboring closed faces gives their complete differential jump for material smoothing. At any vertex, edge or mixed-cell tie \(G\) stays single-valued. For the geometric radius, it is sufficient to test \(|G|\ge r\) on all these prism roots. The previously derived [weighted skin mixed-cell formulas](R940-prescribed-interior-and-exterior-ball-centers-give-an-explicit-skin-with-exact-hard-contact-and-a-variance-price-for-every-free-normal.md) give an additional spatial test by power faces and focal values. The registered formula here evaluates the actual pullback tensor, which is needed for a single material metric.

For an exactly specified analytic hard continuum the supremum over the additional sites must also be controlled. A finite active-site computation by itself proves the assertion for its finite input. Keeping an entire hard collar can instead use its true upper and lower obstacles with rigorous interval bounds.