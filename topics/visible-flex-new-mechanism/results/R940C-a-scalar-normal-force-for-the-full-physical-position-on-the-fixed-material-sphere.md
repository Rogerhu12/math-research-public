# R940C. A scalar normal force for the full physical position on the fixed material sphere

## One linear reconstruction with a prescribed normal direction

Let $g$ be a smooth oriented metric on $M=S^2$, $n:M\to S^2$ a smooth candidate unit direction, and $f$ a real scalar with $\int_M f n\,dA_g=0$. Use $\Delta_g=\operatorname{div}_g\nabla_g$. Solve for the three actual Cartesian coordinates using one scalar operator with three right sides,
$$
 X=\Delta_g^{-1}(f n),\qquad \int_M X\,dA_g=0 .
$$
The zero mean here fixes a translation. The two equations $n\cdot dX=0$ form a **linear** condition on $f$ for each fixed $n$. Under those conditions the remaining metric equation is the single scalar
$$
 \tfrac12|dX|_g^2=1 .                                                      \tag{1}
$$
Indeed, in an oriented conformal parameter $z$, $\partial_{\bar z}\langle X_z,X_z\rangle=2\langle X_{z\bar z},X_z\rangle=0$. Thus $\langle X_z,X_z\rangle dz^2$ is a holomorphic quadratic differential on the sphere and vanishes everywhere. The induced tensor equals $\tfrac12|dX|_g^2 g$, including possible branch points. Equation (1) rules out branch points. Conversely for an actual oriented isometric immersion take $n$ its Gauss normal and $f=2H$, using $B_{ij}=N\cdot \partial_{ij}X$ for the sign of mean curvature. Its Laplacian is $2Hn$, its force has integral zero and the inverse recovers the same position up to translation. No division by $H$ or by Gauss curvature occurs anywhere. For a normal field of degree one, any resulting immersion whose outward orientation is chosen consistently has its Gauss orientation determined by the orientation of $M$; the above sufficiency does not need this degree assumption. A position satisfying (1) still requires global embeddedness, rolling, and motion.

This closed reconstruction uses the vanishing of holomorphic quadratic differentials, so the two orthogonality equations are solved on the **entire** sphere. A disk has additional holomorphic data. The fixed-height disk construction of R935 solves a planar harmonic problem on each patch. The present source is the complete three-dimensional mean-curvature vector. The earlier closed-sphere H reconstruction solves Codazzi for a second fundamental form before an $SO(3)$ integration. Here the direction $n$ is prescribed, and every inverse Laplacian is already a global position. For smooth $g,n,f$ one obtains smooth positions, and smooth families of sources with the fixed gauge give continuous families in $C^2$ by elliptic regularity. The finite Galerkin solve does not by itself assert those continuous equations.

Let $X_j=\Delta_g^{-1}(f_j n)$ for real basis functions individually projected to the three force constraints. Then both $n\cdot dX_j$ and the full spatial two-jet are fixed columns. For a fixed coefficient vector $q$, the actual tangents, Hessians and area vectors of $X(q)=\sum_j q_j X_j$ are read from one position. The trace in (1) is a quadratic form in $q$, so finite corrections can retain both signs and the full quadratic remainder. For a changed candidate normal direction $\dot n$, the correction is $\Delta_g\dot X=\dot f\,n+f\,\dot n$ with zero mean force on its right, and the orthogonality rows vary by $\dot n\cdot dX+n\cdot d\dot X$. A weak finite scalar solution can have a residual in each of the three Cartesian Poisson equations, and continuous holomorphicity does not follow from orthogonality at finitely many labels. All three Gram entries of that finite position are measured directly.

## A finite-error estimate for the same labelled displacement

There is also an estimate at nonzero relative metric error which does not differentiate that error. Fix a smooth conformal identification $g=e^{2u}g_*$ with the unit round sphere and set $L=e^{\max u}$. Let $F_i$ be $C^2$ immersions with $h_i=dF_i^T dF_i$, $\|(g^{-1/2}h_i g^{-1/2})-I\|_{\rm op}\le\eta_i<1$. Write $\rho_i=dA_{h_i}/dA_g$, $\mathbf H_i=H_iN_i$ for the orientation-independent mean-curvature vector, and $Z_i$ for the mean-zero round solution of $\Delta_* Z_i=2e^{2u}\rho_i\mathbf H_i$. The force has zero integral since $\Delta_{h_i}F_i=2\mathbf H_i$. Define
$$
 e_i=\frac{\pi L}{2}\sqrt{1+\eta_i}
 \left(\sqrt{\frac{1+\eta_i}{1-\eta_i}}-1\right).
$$
Then $\|F_i-\bar F_{i,*}-Z_i\|_\infty\le e_i$. In particular the all-label, all-rigid registration distances of the two positions and of their two recovered potentials differ by at most $e_0+e_1$. This comparison concerns a specified pair of times; its uniform version takes the supremum over the times.

To prove it, in a round orthonormal frame let $A_i=\sqrt{\det h_i}\,h_i^{-1}$. Its eigenvalues are square roots of the two eigenvalue ratios of $h_i$. The exact vector identity is
$$
 \Delta_* F_i=\operatorname{div}_*[(I-A_i)\nabla_*F_i]+2e^{2u}\rho_i\mathbf H_i .
$$
The divergence acts componentwise. The differential of $F_i$ has operator norm at most $L\sqrt{1+\eta_i}$ in the round metric. For the zero-mean round Green kernel of $-\Delta_*$ use $G_x(y)=-(\log((1-x\cdot y)/2)+1)/(4\pi)$. Its radial derivative has absolute value $\cot(\theta/2)/(4\pi)$, so its integrated norm is $\tfrac12\int_0^\pi(1+\cos\theta)d\theta=\pi/2$. Integration by parts therefore bounds the divergence error by $e_i$ at every point. The formula holds weakly across the integrable pole, by excising a disk and taking the limit (the perimeter times the logarithm tends to zero). A uniform error in each centered endpoint changes their registration distance by at most its size, by the triangle inequality and the isometry of every orthogonal map.

Since $\|G_x\|_{L^2(*)}=1/\sqrt{4\pi}$, this gives the computable upper bound
$$
 \inf_{Q\in O(3),\,b\in\mathbb R^3}\|F_1-QF_0-b\|_\infty
 \le e_0+e_1+\frac{1}{\sqrt\pi}\inf_{Q\in O(3)}
     \|e^{2u}(\rho_1\mathbf H_1-Q\rho_0\mathbf H_0)\|_{L^2(*)}.
$$
The squared force infimum is the sum of its two squared norms minus twice the nuclear norm of their integrated $3\times3$ cross-covariance without subtracting a mean (the sources already have zero round mean). This is an upper bound on physical displacement, so a large force mismatch alone does not prove motion. For the exact induced initial metric $\eta_0=0$, its divergence error vanishes. The estimate requires continuous metric bounds and controlled force integrals. Single-grid force discrepancies or sampled diameters do not certify the task's amplitude or reach.
