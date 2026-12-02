# Two curvature fields with an exact Gauss equation throughout the mixed closed material sphere

Let $X$ be a smooth oriented immersion of the material sphere with metric $g$. Use the self-adjoint shape operator $B=g^{-1}\mathrm{II}$, the inner product $U:V=\operatorname{tr}(U^*V)$, $K=\det B$, $J=\operatorname{cof}B=(\operatorname{tr}B)I-B$, and $q=|B|^2=|J|^2$. Suppose $q>0$ on the sphere. The fibers $J^\perp$ in the symmetric endomorphisms form a rank-two real vector bundle, including at $K=0$ and at umbilics. Write $P$ for its orthogonal projection. All covariant derivatives use the same Levi-Civita connection of $g$.

## The normal graph

For $E\in J^\perp$ define
$$
b=q+B:E,\qquad r=\sqrt{b^2-4K\det E},\qquad
\lambda=-\frac{2\det E}{b+r},\qquad \mathcal B(E)=B+E+\lambda J .
$$
The polarization identity for two-dimensional determinants yields
$$
\det(B+E+\lambda J)-K=\det E+\lambda b+\lambda^2K .
$$
The displayed root equals zero at $E=0$. Hence $\det\mathcal B(E)=K$ for every time, also at parabolic points. For $|E|\le |B|/4$ one has $b\ge3q/4$, $4|K\det E|\le q|E|^2\le q^2/16$, and $r\ge q/\sqrt 2$. This chooses the branch uniformly on the whole sphere. Its inverse on the nearby determinant level is exactly $E=P(\widehat B-B)$, since $\widehat B-B-E$ is a multiple of $J$ and the root at zero is simple. Both maps have the spatial regularity of their inputs and depend analytically on the matrix entries in this neighborhood.

Use $(d^\nabla S)(u,v)=(\nabla_uS)v-(\nabla_v S)u$ and $(df\wedge S)(u,v)=(u f)Sv-(v f)Su$. The remaining exact equation is
$$
d^\nabla E+d\lambda\wedge J+\lambda\,d(\operatorname{tr}B)\wedge I=0.
$$
Indeed $d^\nabla B=0$ and $d^\nabla J=d(\operatorname{tr}B)\wedge I$. The variation with fixed reference is $\delta\lambda=-(\operatorname{cof}\mathcal B(E):\delta E)/r$ because $\operatorname{cof}\mathcal B(E):J=b+2K\lambda=r$. The fundamental theorem of surfaces on the simply connected sphere integrates a smooth solution to an immersion with exactly the fixed $g$, upon fixing a frame and a position. Integration depends continuously on a continuous, spatially smooth family. The Codazzi principal symbol has a kernel at a nonzero covector $\xi$ precisely when $\operatorname{cof}\widehat B(\xi^\sharp,\xi^\sharp)=0$: the zero Codazzi symbol forces the symmetric variation to be a multiple of $\xi\otimes\xi$, and the linearized determinant gives the criterion. The elliptic and hyperbolic regions still depend on the sign of $K$.

## A rational chart and its full temporal equations

For $E\in J^\perp$ put
$$
M=\frac{BE-\tfrac12\operatorname{tr}(BE)I}{q},\qquad
D=1+\frac{\det M}{4},\qquad N=\left(1-\frac{\det M}{4}\right)I+M,\qquad T=N/D .
$$
To verify the identities, diagonalize $B=\mathrm{diag}(a,b)$ at a single point. The diagonal part of $E$ is $s(a,-b)$, and denote its common off-diagonal entry by $v$. Then $M$ has diagonals $s/2,-s/2$ and off-diagonals $av/q,bv/q$. It follows that
$$
\operatorname{tr}M=0,\qquad M^*B+BM=E,\qquad |M|^2=|E|^2/(2q) .
$$
Cayley--Hamilton gives $M^2=-(\det M)I$. Thus $T=(I+M/2)(I-M/2)^{-1}$ for $D\ne0$ and $\det T=1$. The reconstructed shape operator
$$
\mathcal A(E)=T^*BT=P_0/D^2,\qquad P_0=N^*BN
$$
has determinant $K$ identically. Since $|\det M|\le |M|^2/2$, one has $D\ge1-|E|^2/(16q)$. The fiber derivative of $E\mapsto P(\mathcal A(E)-B)$ at zero is the identity. Finite-dimensional inversion with parameters on a finite cover of the compact zero section supplies a uniform neighborhood on which it has a smooth fiber inverse. Composing with the normal graph proves that the rational chart covers every nearby determinant-compatible field, preserving the regularity of its spatial and temporal dependence. The coordinates of a finite field in the two charts may differ.

If $E(p,t)$ is a polynomial in $t$ of degree $d$ with zero initial value, the two true Codazzi components have vector numerator
$$
D\,d^\nabla P_0-2\,dD\wedge P_0
$$
and denominator $D^3$. The numerator has temporal degree at most $6d$: $D$ has degree at most $2d$, $P_0$ at most $4d$, and $g$ is independent of time. Where $D>0$, vanishing of all $6d+1$ coefficient sections is equivalent to the full equation throughout an interval. A positive lower bound for $D$ and a norm bound for the numerator enclose the all-time residual. For a polynomial restricted to a real time subinterval, the maximum norm of the Bernstein coefficient vectors bounds its supremum by convexity. For a trigonometric input of degree $d$ the numerator has at most $12d+1$ real Fourier coordinates. The shape field itself need not have finite time Fourier support. Its denominator depends on the material point.

One may center overlapping charts at later fields of the *same* material metric. If a center $B_c$ is determinant-compatible but has a measured Codazzi residual, the absolute equation $d^\nabla\mathcal A(E)=0$ still applies, and an expansion must retain $d^\nabla B_c$. At a regular zero of $K$, a $C^1$ solution of $\det\widehat B=K$ cannot have $\widehat B=0$, since $dK=(\operatorname{cof}\widehat B):\nabla\widehat B$. This supplies a rank criterion along a path with known regular curvature zeros.

## Applicability to the actual ring and spatial representation

Before an additional common affine design the ring has the form $X(z,\phi)=(a\rho(z)\cos\phi,b\rho(z)\sin\phi,z)$, $a,b>0$, $\rho=\sqrt{1-z^2}\,V(z)$, $V$ smooth positive on $[-1,1]$. For $L^2=a^2\sin^2\phi+b^2\cos^2\phi$, the absolute normal curvature of its parallel is
$$
\frac{ab}{L^2\sqrt{L^2\rho^2+a^2b^2(\rho\rho')^2}} .
$$
This follows from $X_z\times X_\phi$, its contraction after normalization with $X_{\phi\phi}$, and division by $|X_\phi|^2$. Because $\rho\rho'=(\rho^2)'/2$ with $\rho^2=(1-z^2)V^2$, the denominator is uniformly bounded above and has nonzero finite polar limits along each meridian. This supplies a positive uniform lower bound for $|B|$ on this mixed sphere. After an additional constant positive-determinant change $AX$, the unit normal is $A^{-T}n/|A^{-T}n|$ and the covariant second form on the same coordinate vectors equals its old value divided by $|A^{-T}n|$. The same directional lower bound is therefore multiplied by at least $\sigma_{\min}(A)/\sigma_{\max}(A)^2$.

Every smooth section of $J^\perp$ has the form $P(g^{-1}dX^*C\,dX)$ for a smooth field of ambient symmetric three-by-three matrices. Indeed define $C$ on the tangent image as $dX\circ E\circ(dX)^{-1}$ and extend by zero in the ambient normal direction. Thus six constant symmetric ambient matrices multiplied by independent unrestricted scalar functions cover the whole trial bundle without selecting a global eigenframe. Full real spherical harmonics in material coordinates approximate the six smooth scalars in any fixed finite spatial derivative norm; this follows from repeated integration by parts against the sphere Laplacian and Sobolev embedding. Local smooth polar-band windows may be added to accelerate finite resolution. Time polynomials also approximate a smooth section and its spatial derivatives: approximating its second time derivative and integrating twice preserves its prescribed initial value and first derivative. This density does not assert existence of a Codazzi trajectory.

## Removing the global mean and conformal moments along the entire interval

For the integral invariant assume the closed isometric path is piecewise $C^1$ in time with values in $C^2$ in space, and continuous in $C^2$ across its joins. An arbitrary path known only to be continuous in time is outside this differentiation argument. Under the stated hypothesis the integral of the trace of the shape operator is constant. To prove it on each differentiable piece, write $\partial_t dX=w\times dX$ using the three differentiated metric identities. Differentiating the covariant second form gives $\dot{\mathrm{II}}_{ij}=n\cdot((\partial_i w)\times X_j)$. In an oriented orthonormal frame $d(w\cdot dX)=-(\operatorname{tr}\dot B)dA_g$. Its integral vanishes by Stokes. For any symmetric Codazzi endomorphism $S$, one further has $\operatorname{div}(S-\tfrac12\operatorname{tr}S\,I)=\tfrac12d(\operatorname{tr}S)$. Integrating the pairing with a conformal Killing vector field $Z$ gives $\int(\operatorname{div} Z)\operatorname{tr}S\,dA_g=0$.

Take $w_0=1$ and $w_1,\ldots,w_r$ an independent basis of the conformal Killing divergences of $g$; $r\le6$. The constant is independent since divergences have zero mean. Put $E_*=P I$. Its trace equals $|E_*|^2=2-(\operatorname{tr}B)^2/q=(\kappa_1-\kappa_2)^2/q$. Both charts $\mathcal S$ have identity derivative on $J^\perp$ at zero. Substitute $E+\sum_j\gamma_j w_j E_*$ into $\int w_i\operatorname{tr}(\mathcal S-B)dA_g$. At zero the derivative with respect to the real numbers $\gamma_j$ is the Gram matrix $\int w_i w_j |E_*|^2 dA_g$. The nonumbilic set of the actual analytic mixed sphere is dense, since an analytic trace-free shape operator vanishing on an open set would vanish everywhere, contradicting mixed curvature. The same applies to its analytic affine image. Thus each nonzero combination of the $w_j$ has positive squared norm in this weight. The parameter-dependent implicit function theorem, with the trial section in a sufficiently small $C^0$ neighborhood, gives unique small scalar corrections $\gamma_j(E)$ imposing all the moment identities throughout any sufficiently small interval. They depend smoothly on the trial section. If its initial derivative already satisfies the moments, then $\gamma'_j(0)=0$. Retaining only the constant row gives the same one-dimensional construction. A non-polynomial choice $\gamma_j(t)$ need not preserve the finite numerator degree in the rational chart.

The two spatial Codazzi equations remain. The chart and moment inversions establish neither their solvability along a nontrivial global trajectory nor a bounded inverse on the mixed metric. Embeddedness, all-time reach, registered displacement and unmarked change require their own geometric estimates.