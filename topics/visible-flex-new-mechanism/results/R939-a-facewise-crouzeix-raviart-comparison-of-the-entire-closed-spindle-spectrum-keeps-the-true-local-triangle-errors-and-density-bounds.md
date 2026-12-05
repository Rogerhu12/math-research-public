# A facewise closed eigenvalue inclusion and its finite spatial variation

Let a closed triangular surface $P$ parametrize the closed surface $S$ by the material correspondence or a previously certified closest projection. Suppose that after pullback the energy is bounded below by $\sum_T a_T\|\nabla v\|_T^2$ and the squared mass above by $\sum_T b_T\|v\|_T^2$, with positive bounds on every face. Write $p=I_{CR}v$ for the nonconforming linear interpolant matching the mean along every edge and $e=v-p$. The gradient of $e$ has zero mean on each face. The edge-mean error estimate gives $\|e\|_T\le c_T\|\nabla e\|_T$, where the self-contained choice is $c_T^2=(49/48)h_T^2$ and $h_T$ is the longest side. With the sharper convex-triangle Poincaré constant one may use $(1/\pi^2+1/48)h_T^2$.

For a trial $0\le\lambda<\min_T a_T/(b_T c_T^2)$, the gradient orthogonality and completion of a square in the facewise $L^2$ error give
$$
 E_S(v)-\lambda M_S(v) \ \ge\ 
 \sum_T a_T\|\nabla p\|_T^2-
 \lambda\sum_T\frac{b_T}{1-\lambda b_T c_T^2/a_T}\|p\|_T^2 .
$$
The local minimizer of $a_T\|e\|^2/c_T^2-\lambda b_T\|p+e\|^2$ without the edge constraints is a scalar multiple of $p$ on that face. In particular, a strictly negative subspace on the smooth side is sent injectively to a negative subspace on the discrete side. The count of true eigenvalues strictly below any trial is at most the negative inertia of this explicit CR matrix. Multiplicities and the constant eigenfunction are counted.

One can evaluate all low thresholds by one linear augmented pencil. Let $R$ repeat each common edge value in both of its incident faces and let $y$ have three independent edge values per triangle. The two forms are
$$
 v^T K(a)v + (y-Rv)^T D(y-Rv), \qquad y^T M y ,
$$
where each of the three diagonal entries on $T$ equals $D_T=a_T |T|/(3c_T^2)$ and $M_T=b_T |T|/3$. Elimination of $y$ at a trial below all the local poles gives exactly the previous inertia. Thus the lesser of the corresponding finite augmented eigenvalue and the first local pole is a lower bound for the true eigenvalue. The constant mode has $y=Rv$ constant and eigenvalue zero on a connected surface. On a uniform mesh with constant $a=b=1$ and $c_T=c$ this reduces to the usual transformation $\lambda_{CR}/(1+c^2\lambda_{CR})$ below the pole.

For numerical evaluation take $s>0$, $A=\sqrt M D/(D+sM)$, $B=M/(D+sM)$ and
$$
 H=K(a)+R^T\frac{DsM}{D+sM}R.
$$
All quotients of positive diagonal matrices are componentwise. $H$ is positive definite. The largest eigenvalues $\rho$ of $B+A R H^{-1}R^T A$ are $1/(s+\lambda)$. This uses a single factorization on the common edges. From a unit eigenvector $w$ recover $y=M^{-1/2}w$ and $v=H^{-1}R^T A w/\rho$. A simple eigenvalue below the pole with frozen comparison weights has variation
$$
 d\lambda=v^T(dK)v+(y-Rv)^T dD(y-Rv)-\lambda y^T dM y .
$$
For an individual triangle $D_T$ includes the inverse of its own squared longest edge. At a tie the directional derivative of that squared edge length is the maximum of the active derivatives. A clustered eigenvalue requires the spectrum of the restricted variation. The implementation returns the face Gram covector and Cartesian load for one active longest edge and one simple mode. It preserves uniform rescaling, under which $dX=X$ gives $d\lambda=-2\lambda$.

Using $a_T=b_T=1$ gives an inclusion on the specified polyhedral surface. Transfer to a smooth spindle requires its actual facewise energy distortion, mass bounds, the complete gluing and a degree-one correspondence including both caps. Floating eigensolutions and trial residuals are numerical comparisons until the matrix inequalities and eigenvalue counts are enclosed.
