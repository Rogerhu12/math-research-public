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

## Controlling all three metric entries by the trace and the actual tangential force

Let $X$ be any $C^2$ Cartesian position on the full material sphere, keep the conformal identification $g=e^{2u}g_*$ above, and set
$$
 m=\tfrac12|dX|_g^2,\qquad a(v)=\langle\Delta_g X,dX(v)\rangle,\qquad h=dX^TdX .
$$
No immersion or choice of unit normal is required for this estimate. Let $\theta=d_*(x,y)$ and $K(\theta)=(1+\cos\theta)\cot(\theta/2)$. At every material point $x$,
$$
 \|g^{-1/2}h\,g^{-1/2}-I\|_{\rm op}(x)
 \le |m(x)-1|+\frac{e^{-2u(x)}}{8\pi}
       \int_{S^2}K(\theta)e^{3u(y)}|a(y)|_g\,dA_*(y).                 \tag{2}
$$
In particular,
$$
 \sup_{S^2}\|g^{-1/2}h\,g^{-1/2}-I\|_{\rm op}
 \le \|m-1\|_\infty+
     \frac{3\pi}{8}e^{3\max u-2\min u}\|a\|_{\infty,g}.              \tag{3}
$$
This is a sufficient uniform bound requiring the three Cartesian components of the **actual** $\Delta_g X$ of the same position used to compute $dX$. It is available for a smooth reference metric, and the proof only needs a $C^2$ conformal chart with a positive $C^1$ conformal density and $X$ of class $C^2$ in those charts. The constants are independent of time for a fixed $g$. Bounds uniform in time on the right give the same on the left.

For a proof, rotate the round sphere so $x$ is represented by the origin of the complex stereographic plane $z=\xi+i\upsilon$. Write $r=|z|$ and $\lambda=2/(1+r^2)$, so $g=e^{2u}\lambda^2|dz|^2$. With the complex bilinear extension of the real Cartesian product put $Q=\langle X_z,X_z\rangle$. Then
$$
 \partial_{\bar z}Q
 =2\langle X_{z\bar z},X_z\rangle
 =\tfrac14 e^{2u}\lambda^2(a_\xi-i a_\upsilon),\qquad
 |\partial_{\bar z}Q|=\tfrac14 e^{3u}\lambda^3 |a|_g .
$$
Under the transition to a chart at infinity, $Q$ is the coefficient of a quadratic differential. Its decay is $O(r^{-4})$. Apply Stokes to $Q(z)\,dz/z$ on a plane annulus, shrink the inner circle to $x$, and let its outer radius tend to infinity. The outer boundary has zero limit and the inner one yields $2\pi iQ(0)$. Thus $|Q(0)|\le\pi^{-1}\int_{\mathbb C}|\partial_{\bar z}Q|\,d\xi\,d\upsilon/r$. The two eigenvalues of $g^{-1/2}h\,g^{-1/2}$ are $m\pm2|Q|/(e^{2u}\lambda^2)$. At $x$, $\lambda=2$. Substitution gives (2), since $\lambda/r=(1+\cos\theta)\cot(\theta/2)$ and $dA_*=\lambda^2d\xi\,d\upsilon$. The integral of $K$ in round area is $2\pi\int_0^\infty 8(1+r^2)^{-3}dr=3\pi^2$, which proves (3).

The pointwise formula also permits an $L^p$ tangential-force estimate for any $2<p\le\infty$. Write $q=p/(p-1)$, with $q=1$ when $p=\infty$. Its constant in (2), before multiplication by $e^{-2u(x)}/(8\pi)$, is
$$
 \|K\|_{L^q(*)}
 =\big[2^{q+2}\pi\,{\rm B}(1-q/2,1+3q/2)\big]^{1/q},
$$
multiplying $\|e^{3u}|a|_g\|_{L^p(*)}$. Indeed radial substitution $t=r^2$ in the integral of $(\lambda/r)^q\,dA_*$ gives precisely this beta integral. The singularity at $\theta=0$ is integrable to power $q<2$.

For the scalar trial in the preceding section, let $R=\Delta_g X-fn$ be its **strong** Cartesian Poisson residual. Pointwise
$$
 |a|_g\ \le\ |f|\,|n\cdot dX|_g+\|dX\|_{\mathrm{op},g}|R|.
$$
A residual that vanishes only against finitely many Galerkin tests leaves $R$ undetermined between nodes. The direct alternative computes $a$ from the first two derivatives of $X$ and the first derivatives of the given $g$. In any fixed material chart put
$$
 L_g X=g^{ij}(\partial_i\partial_j X-\Gamma^k_{ij}\partial_k X).
$$
For an affine family $X+\sum_\nu c_\nu Z_\nu$, both $m$ and the two components $a_i=\langle L_gX,\partial_iX\rangle$ are quadratic polynomials in all $c_\nu$. The exact first variations are $\dot m=g^{ij}\langle\partial_i X,\partial_j Z\rangle$ and $\dot a_i=\langle L_g Z,\partial_iX\rangle+\langle L_gX,\partial_iZ\rangle$. The full diagonal second terms at a finite step $Z$ are $|dZ|_g^2/2$ and $\langle L_g Z,\partial_iZ\rangle$. These identities allow both signs and the full finite remainder in a physical update. The uniform conclusions (2) and (3) require global bounds on those fields and a controlled conformal gauge. Sampling the trace and tangential-force rows produces directions for the actual spatial solve.

### A prescribed material sphere chart, with no conformal chart of the target metric

For the C input one also has a known whole position $Y$ inducing the fixed target $g$. The same estimate can therefore be used in **any** specified regular material sphere chart $\Psi$, with $b=\Psi^*g_*$, even when $g$ is far from conformal to $b$. In particular the height relief on the physical cap stays part of $g$.

Set $k=h-g$, $\ell(x)=\lambda_{\min}(b^{-1/2}g b^{-1/2})(x)$ and
$$
 m_b=\tfrac12\operatorname{tr}_b k,\qquad
 a_b=\langle\Delta_bX,dX\rangle-\langle\Delta_bY,dY\rangle .
$$
At each $x$ the whole three-component relative error obeys
$$
 \|g^{-1/2}(h-g)g^{-1/2}\|_{\rm op}(x)
 \le\frac{1}{\ell(x)}\left[
 |m_b(x)|+\frac{1}{8\pi}\int_{S^2}
 K\!\left(d_*(\Psi(x),\Psi(y))\right)|a_b(y)|_b\,dA_b(y)\right].       \tag{4}
$$
Thus the uniform tangential-force constant is $3\pi/8$ before division by $\ell$, and the preceding $L^p$ constants also apply. Both $\ell$ and the material distance in the integrand are read from the prescribed chart. An exact solution has $a_b=0$ in every such chart, including one whose latitudes have substantial metric distortion.

For the proof take the difference of the two quadratic differentials in the preceding calculation, using $b$ as the round metric and $u=0$. Its trace and $\partial_{\bar z}$ source are $m_b$ and $\lambda^2(a_{b,\xi}-i a_{b,\upsilon})/4$. For a material vector $v$, the definition of $\ell$ gives $b(v,v)\le g(v,v)/\ell$; apply this to the two-sided $b$-operator bound for $k$. This proves (4). More generally, if the prescribed target is given as a tensor, replace $\langle\Delta_bY,dY\rangle$ by $\operatorname{div}_b g-\frac12d\operatorname{tr}_b g$. Indeed the vector-covector product identity
$$
 \operatorname{div}_b(dY^TdY)-\tfrac12d\operatorname{tr}_b(dY^TdY)
       =\langle\Delta_bY,dY\rangle
$$
follows by the product rule and symmetry of the covariant Hessian. For a general $g$, apply the same $\partial_{\bar z}$ computation to $(g_{\xi\xi}-g_{\upsilon\upsilon}-2i\,g_{\xi\upsilon})/4$. The divergence of its trace part cancels $\frac12d\operatorname{tr}_b g$. Formula (4) applies in particular to a $C^2$ sphere diffeomorphism. It also applies to a globally $C^1$ diffeomorphism with uniformly nonsingular differential, piecewise $C^2$ up to finitely many smooth interface arcs and bounded second derivatives there. The transported tensor is continuous, so the two boundary integrals of its quadratic differential on each internal arc cancel in Stokes' formula. Small circles cutting out junctions have vanishing limits away from the evaluation pole; at the pole continuity gives the same residue as above. The volume term uses the one-sided almost-everywhere derivatives. A merely sampled positive Jacobian does not by itself check these chart hypotheses.

In a fixed chart $b$ and for fixed $Y$, the two source covectors differ by explicit quadratic polynomials in the true Cartesian fields, with the same finite variation formulas as above. One can therefore optimize $m_b$ and $a_b$ on the returned body using the existing material chart and a reference two-jet at each label. Certifying (4) at all labels and phases still requires bounds on these actual polynomial fields over the whole domain.
