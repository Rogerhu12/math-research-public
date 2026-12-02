# Compactness of the full Gauss solutions in a finite space of Codazzi tensors

Fix a compact connected oriented simply connected smooth surface without boundary with a positive $C^2$ material metric $g$; in particular the material is topologically $S^2$. Denote its Gaussian curvature by $K$ and its intrinsic diameter by $d_g<\infty$. Let $V$ be a finite-dimensional real linear space of globally Lipschitz symmetric covariant two-tensors on this material, each satisfying Codazzi for $g$ in distributions. Then
\[
 {\cal Z}=\{b\in V:\det(g^{-1}b)=K\text{ on the whole material}\}
\]
is compact, including the possibility that it is empty. In particular no nonconstant polynomial in time with such tensor coefficients can be the exact second form of a closed fixed-metric flex on an interval. The proof permits open flat regions and vanishing open sets of a limiting tensor. Spatial analyticity and density of its nonzero set play no role.

The finite-dimensional model retains genuinely nonpolynomial dependence of $b$ on time. Its whole spatial Gauss equation is exactly a finite system of quadratic equations once the chosen function space has been separated by point evaluations. A nonconstant real arc of that system gives an actual closed family of isometric immersions. It takes independent geometric work to produce such an arc for a specified material and to check embedding, reach and both displacement conditions.

## Development and the complete nullity leaf

Every member of $\mathcal Z$ develops to a global isometric immersion in $\mathbb R^3$. To recall the assumptions behind this step, on $E=TM\oplus\mathbb R$ use the metric connection
\[
 D_X(Y,s)=(\nabla_XY-s\,b^\sharp X,\ Xs+b(X,Y)).
\]
Its curvature is zero in distributions by the full Gauss and Codazzi equations. In a coordinate rectangle the coefficient matrices are locally Lipschitz. Solve a parallel-frame ODE along one coordinate line, then along the transverse lines. The defect in the first parallel equation satisfies along the transverse lines the homogeneous matrix ODE with zero initial value and the curvature as source. This follows by differentiating the integral equation weakly in its initial-line variable; the coefficients have bounded weak derivatives and the solutions are locally Lipschitz in both variables. Curvature vanishes almost everywhere, so both parallel equations hold almost everywhere and then the frame is $C^1$ since its first weak derivatives are continuous functions of the frame and the coefficients. Overlapping parallel frames differ by a constant orthogonal transformation. Simple connectivity gives one global isometric parallel trivialization into $\mathbb R^3$. The image of the solder form $X\mapsto (X,0)$ in that trivialization is closed: its covariant exterior derivative vanishes by torsion freeness and symmetry of $b$. Its primitive is the required global $C^2$ position, after fixing base position and initial frame. In particular every ambient chord of this immersion has length at most $d_g$, even if the immersion has self-intersections.

We need the following intrinsic fact. If $B$ is a nonzero Lipschitz Codazzi tensor with $\det(g^{-1}B)\equiv0$, then on $U=\{B\ne0\}$ there exists a unit-speed $g$-geodesic $\gamma$ of infinite forward length lying in $U$, with $B(\dot\gamma,\cdot)=0$ along it. For $C^1$ data every maximal nullity geodesic in $U$ is complete in both directions.

First take $C^1$ data. Locally choose the unit null field $e$, put $n=Je$ for the oriented quarter-turn, and write $B=\lambda n^\flat\otimes n^\flat$ with $\lambda=\operatorname{tr}_g B\ne0$. Codazzi on $(e,n,e)$ and $(e,n,n)$ gives
\[
 \nabla_e e=0,\qquad e(\lambda)=-k\lambda,\qquad
 k=\langle\nabla_n e,n\rangle=\operatorname{div}e .
\]
Thus the field flows by unit geodesics. Vary an initial point transversely in direction $n$ and start each neighboring geodesic in its own null direction. The Jacobi field along the central leaf is $j n$: its tangential component has zero initial value and derivative. It obeys $j(0)=1,\ j'(0)=k(0),\ j''+Kj=0$ and also $j'=kj$ while the flow stays in $U$. The latter identity differentiates the vector field flow in its transverse argument. Hence $\lambda j=\lambda(0)$ there. Along the complete underlying $g$-geodesic this scalar Jacobi solution is finite on each finite time interval. A putative finite end of the nullity trajectory would therefore have $|\lambda|$ bounded away from zero. The limit is in $U$ by continuity, and the null field continues there with the same direction. This contradiction proves the assertion. The null line need only be locally oriented; one may continue on its twofold orientation cover.

Here are details when the tensors have only Lipschitz regularity, as can happen across material seams. On $U$ the spectral projection and the local unit null field $e$ are locally Lipschitz; the two displayed Codazzi identities hold almost everywhere. In compact flow boxes the spatial flow of $e$ is bi-Lipschitz at each fixed time, with bounds uniform on compact time subintervals. By Fubini and these maps, for almost every initial point the moving point avoids the two-dimensional exceptional set at almost every time. The chain rule along its flow then gives the geodesic equation almost everywhere, hence the usual $C^2$ geodesic. Continuous dependence on initial points implies that *all* such local trajectories agree with the geodesic flow of $g$ with initial velocity $e$: compare first at rational times and then use continuity. Consequently, at any initial point of differentiability of $e$ the transverse derivative of the spatial flow, as long as it stays in $U$, is the ordinary Jacobi field obtained by differentiating the geodesic flow and the initial velocity. The geodesic flow of a $C^2$ metric is $C^1$.

To use the product identity, choose almost any initial point in a small oriented disk of $U$. For every compact interval before its maximal forward lifetime the derivatives of $e,\lambda$ and the two Codazzi identities exist at its moving point for almost every time. More explicitly, for every rational $T>0$ use the open set of initial points for which the trajectory exists in $U$ through $T$, exhaust that open set by compact flow neighborhoods with finitely many oriented boxes, and discard the null initial sets given by Fubini. Intersect the countably many resulting full-measure sets and the set where the initial $e$ is differentiable. Equivalently this construction is on the oriented double cover; the estimates are local there. For such a point the transverse Jacobi field satisfies $j'=kj$ almost everywhere: differentiate $\dot\gamma=e(\gamma)$ transversely wherever the spatial derivative of $e$ exists along the central trajectory, using its Jacobi derivative on the geodesic side. Also $(\lambda\circ\gamma)'=-k\,\lambda\circ\gamma$ almost everywhere. Both factors are absolutely continuous on compact subintervals. Thus $\lambda j=\lambda(0)$ throughout each such interval. The same finite-time continuation argument gives a forward-complete leaf. This step uses a leaf selected by Fubini and does not restrict an arbitrary two-dimensional almost-everywhere identity to a preselected seam curve.

## A large second form would develop a segment longer than the material diameter

If $\mathcal Z$ were unbounded, compactness of the unit sphere of $V$ would give $\rho_j\to\infty$ and $b_j\in\mathcal Z$ with
\[
 \widehat b_j=b_j/\rho_j\longrightarrow B\ne0
\]
in the Lipschitz norm. For example take $\rho_j$ to be a fixed coefficient norm; on the finite-dimensional space convergence of coefficients implies convergence in this norm. The equations give Codazzi for $B$ and $\det(g^{-1}B)=0$ everywhere. Take a complete forward nullity leaf from the lemma and fix a finite $L>d_g$. Along its compact segment $[0,L]$ write $e=\dot\gamma$, $n=Je$. Both are parallel and orthonormal, $B(e,n)=0$ and $|B(n,n)|\ge c_L>0$. For large $j$ define
\[
 q_j=\frac{\widehat b_j(e,n)}{\widehat b_j(n,n)}.
\]
Then $q_j\to0$ in the one-dimensional Lipschitz norm. Indeed restriction to this fixed $C^2$ segment in a parallel frame is bounded on Lipschitz tensors. The numerator tends to the identically zero function in that norm, and the denominators have uniformly bounded Lipschitz norm and absolute value at least $c_L/2$. In particular this conclusion does not require ambient weak derivatives to be defined at every point of that chosen curve. With $C^1$ coefficients the convergence is in $C^1$. Also $|b_j(n,n)|\ge\rho_jc_L/2$.

Let $X_j$ be any of the global developments, $T_j=dX_j(e),\ Z_j=dX_j(n)$ and $N_j$ the compatible unit normal. Along $\gamma$ their Gauss equations give
\[
 T_j'=b_j(e,e)N_j,\qquad Z_j'=b_j(e,n)N_j,\qquad
 T_j'-q_jZ_j'=\frac{K}{b_j(n,n)}N_j .
\]
The last equality is the *unscaled exact determinant identity*, including at zeros of $K$ or of $b_j(e,n)$. Integration by parts against the absolutely continuous $q_j$ yields
\[
 \sup_{0\le s\le L}|T_j(s)-T_j(0)|
 \le 2\|q_j\|_\infty+L\|q'_j\|_\infty
          +\frac{2L\|K\|_\infty}{\rho_jc_L}
 \longrightarrow0.
\]
Since $|T_j(0)|=1$, the chord joining the two labelled ends of the segment has length tending to $L$. Each such chord is at most $d_g$ by the fixed metric. This contradiction proves boundedness. The Gauss solution set is closed by uniform continuity of the determinant, so it is compact in $V$.

The same contradiction rules out an unbounded sequence of genuine immersions whose normalized second forms have a *nonzero limit in the Lipschitz norm*, even outside one finite space. It gives no bound for arbitrarily concentrated high-frequency sequences. On a non-simply-connected compact material the chord argument still applies to actually globally developed immersions; the local Gauss and Codazzi equations alone do not impose their Euclidean monodromy.

If $b(t)=\sum_{j=0}^d t^j B_j$ is the second form on a nonempty real time interval, with Lipschitz spatial coefficients, the linear Codazzi identities imply Codazzi for each $B_j$ by polynomial uniqueness in distributions. At each material point the determinant identity extends as a real polynomial identity to every $t\in\mathbb R$. In the finite span of the $B_j$ all these values thus belong to the compact $\mathcal Z$, so this vector-valued polynomial is constant. With the metric fixed, the fundamental theorem then gives only congruent immersions. This argument imposes neither spatial analyticity nor nonzero Gaussian curvature. A rational or other bounded real time curve in a finite-dimensional space is a different case.

## An exact finite model for a closed family

Take linearly independent, genuinely global Codazzi fields $C_1,\ldots,C_r$ of the stated regularity on **one** frozen $g$. Define scalar functions
\[
 D_{ij}=\tfrac12\big(\det(g^{-1}(C_i+C_j))
                 -\det(g^{-1}C_i)-\det(g^{-1}C_j)\big),\qquad
 W=\operatorname{span}_{\mathbb R}\{K,D_{ij}:1\le i\le j\le r\}.
\]
In particular $D_{ii}=\det(g^{-1}C_i)$. Set $m=\dim W\le1+r(r+1)/2$. Point evaluations on the material span $W^*$: a function annihilated by all of them is identically zero. There therefore exist $m$ fixed material points $p_\alpha$ for which this evaluation is injective. For those points the entire Gauss equation for $b(z)=\sum z_iC_i$ is equivalent to
\[
       \sum_{i,j} D_{ij}(p_\alpha)z_i z_j=K(p_\alpha),
          \qquad 1\le\alpha\le m .
\]
The difference belongs to $W$. Thus these equations define exactly $\mathcal Z$ in coefficient space, a compact real algebraic set. To make a numerical selection of points exact, prove that the asserted basis spans the *actual functions*, then enclose a nonzero determinant of its square evaluation matrix. A numerical rank guess, or a small residual on training points, cannot certify this equivalence. Alternatively using all $1+r(r+1)/2$ functions and proving a full-rank evaluation matrix needs no prior determination of relations.

Any continuous real arc $z(t)$ on this exact set yields global isometric immersions depending continuously in $C^2$ on $t$ after fixing a common base point and frame. On finitely many compact charts the parallel-frame and development ODEs depend continuously on the coefficients and base data, and the Gauss and frame equations then give the second spatial derivatives continuously. A positive-dimensional compact real algebraic component admits nonconstant semialgebraic arcs by real curve selection or triangulation; an explicitly validated real arc suffices directly. A varying oriented second form changes the registered immersion modulo proper motions. Rigid reflections can also change the sign of the second form; a continuous nonconstant arc cannot consist only of the two such forms belonging to a single registered congruence class. Nothing here ensures the size of that displacement, unmarked image change, embeddedness along the whole arc, or reach.

The material metric itself is one Codazzi field. An actually known immersion contributes its true second form for that same metric. Another explicit source on sufficiently smooth metrics is
\[
 C_F=\operatorname{Hess}_g F(K)+G(K)g,\qquad G'(s)=sF'(s).
\]
The alternating covariant derivative of the Hessian of $f$ on a surface is $-K(df_i g_{jk}-df_j g_{ik})$ in the positive-sphere curvature convention. Thus $dG=K\,dF$ cancels it. Use sufficiently regular $F,g$ that the displayed tensor is Lipschitz (for example smooth data); a localized formula must likewise have matching tensor traces across its support boundary and the asserted regularity. The formula does not differentiate the $K$ of an arbitrary $C^2$ spline through its knots. Global elliptic recovery of Codazzi fields from allowed traces gives further inputs, as in the [single mean-curvature field construction](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md). The [sharp fixed-metric Gauss calibration](R935-the-sharp-global-Gauss-curvature-budget-on-one-fixed-sphere.md) supplies an exact Gauss seed for a complementary approach; it does not supply a Codazzi basis or a real algebraic arc by itself.
