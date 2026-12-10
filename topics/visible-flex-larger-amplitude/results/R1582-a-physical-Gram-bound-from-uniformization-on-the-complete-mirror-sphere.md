# R1582. Turning a scalar curvature error into all three physical Gram errors on the complete mirror sphere

**Status: proved** for the reconstruction and quantitative estimates below. The numerical thresholds are sufficient hypotheses on one fixed physical sphere. A macroscopic field meeting them over a genuine time interval is still needed.

## Exact reconstruction of an approximate scalar

Let $(M,g)$ be a smooth material sphere. Take smooth $\rho>0$ with $|d\rho|_g<1$, and put
$$
 \phi=\rho^2/2,\quad P=\rho\sqrt{1-|d\rho|_g^2},\quad
 k=\rho^{-2}(g-d\rho\otimes d\rho),\quad
 R=\det_g(g-\nabla_g^2\phi)-K_gP^2 .
$$
Here $R$ is the unnormalized, coordinate-independent scalar error. In particular it does not include a stiffness divisor or a collocation weight. Uniformization on the closed sphere supplies a conformal diffeomorphism $n:(M,k)\to(S^2,\sigma)$ for the unit round metric $\sigma$. Write $n^*\sigma=e^{2u}k$. Thus, with the nonpositive-spectrum convention for the Laplacian,
$$
 \Delta_k u+e^{2u}=K_k .
$$
Conversely any smooth solution gives the curvature-one metric $e^{2u}k$. Its spherical development on the compact simply connected $M$ is a global isometry to the round sphere. The map $F=\rho n$ is a genuine closed embedded positive radial graph. Its metric obeys the exact identity
$$
 I_F-g=(e^{2u}-1)(g-d\rho\otimes d\rho),\qquad
 \big\|g^{-1/2}(I_F-g)g^{-1/2}\big\|_{\rm op}=|e^{2u}-1|.                 \tag{1}
$$
The two eigenvalues of the second factor relative to $g$ are $1$ and $1-|d\rho|_g^2$. This proves equality even at a pole or a critical point of $\rho$. It bounds each diagonal relative Gram error and the mixed error normalized by $\sqrt{g_{11}g_{22}}$ in any regular material chart. A global solution with $u=0$ is exactly the R1553/R1574 common-metric reconstruction. An error bound at a finite tolerance has the same fixed physical field and material correspondence as $F$ in (1).

The curvature needed for the scalar correction has no third derivatives of $\rho$:
$$
 K_k-1=-\rho^4R/P^4,\qquad
 (K_k-1)dA_k=-\rho R\,dA_g/P^3 .                                         \tag{2}
$$
For a direct verification take the Riemannian cone with metric $dt^2+t^2k$ on $(0,\infty)\times M$. The graph $t=\rho$ has exactly the prescribed metric $g$. The Hessian of the ambient function $t^2/2$ is the cone metric, so the graph has second form $(g-\nabla_g^2\phi)/P$ up to normal sign. The length of the normal component of $t\partial_t$ is $P$, hence the cosine between the graph normal and the radial unit vector is $P/\rho$. The cone has zero curvature on radial planes and tangential sectional curvature $(K_k-1)/t^2$. These follow from $\bar\nabla_X\partial_t=X/t$ and $\bar\nabla_XY=\nabla_X^kY-t k(X,Y)\partial_t$ for lifted base vectors. Thus the tangential-plane contribution in the graph Gauss equation is $(K_k-1)P^2/\rho^4$. Adding the determinant of the second form gives (2), using $dA_k=P\,dA_g/\rho^3$.

## A computable bound with no Möbius null directions

Suppose a fixed orientation-reversing, free involution on $M$ is antipodal for a known unit round reference metric $k_0$. Assume $k$ is invariant, and that
$$
       a k_0\ \le k\le b k_0,\qquad
       \lambda=6\sqrt{a/b}/b>2,\qquad K_k\ge0.
$$
Both metrics descend to the closed projective plane. Its diameter in $k$ is at most $D=\pi\sqrt b/2$. The first nonconstant round eigenvalue on the quotient is $6$, since even spherical harmonics start at degree two. The Dirichlet-energy density of $k$ is bounded below by $\sqrt{a/b}$ times that of $k_0$, from the two eigenvalues of the metric matrix. The $k$-variance integral is bounded above by $b$ times the $k_0$-variance integral, using the minimizing constant for $k_0$. Thus $\lambda_1(k)\ge\lambda$. This removes the degree-one kernel of the round equation on the full sphere.

For any chosen $s>0$ let
$$
 B=\tfrac12+(e^{2s}-1)+\frac{\sqrt2\,e^{2s+D^2/(8s)}}{\lambda-2}.
$$
On the quotient, $(\Delta_k+2)^{-1}$ has sup-norm operator bound $B$. Indeed let $P_t=e^{t\Delta_k}$ and normalize area to a probability measure. The nonnegative-Ricci heat Harnack inequality gives
$P_s h(x)\le 2e^{D^2/(4s)} P_{2s}h(y)$ for $h\ge0$.
Integrate in $y$ and apply $|P_s f|^2\le P_s(f^2)$ to obtain $\|P_s\|_{2\to\infty}\le\sqrt2 e^{D^2/(8s)}$. This is the ordinary dimension-two Li--Yau heat inequality for times $s,2s$; see P. Li and S.-T. Yau, *On the parabolic kernel of the Schrödinger operator*, Acta Math. 156 (1986), section 2 ([primary paper](https://doi.org/10.1007/BF02399203)). The same bound holds for nonnegative data by approximation from positive data.

Split the forcing into its mean and mean-zero part. The inverse on constants is $1/2$. On the remaining part it is the negative of $\int_0^\infty e^{2t} P_t\,dt$. From $0$ to $s$ use $\|f-\bar f\|_\infty\le2\|f\|_\infty$. Beyond $s$ apply the preceding heat bound after the $L^2$ decay $e^{-\lambda(t-s)}$ to the mean-zero part, whose $L^2$ norm is at most $\|f\|_\infty$. The two integrals give exactly the announced bound, with convergence in the sup norm. Positivity of $\lambda-2$ is essential.

Let $\epsilon=\|K_k-1\|_\infty\le 1/(32B^2)$. The nonlinear map
$$
 \mathcal T(u)=(\Delta_k+2)^{-1}
      \{K_k-1-(e^{2u}-1-2u)\}
$$
sends $\|u\|_\infty\le2B\epsilon$ into itself and is $1/2$-Lipschitz there. Its value at zero has norm at most $B\epsilon$. On the ball the nonlinear Lipschitz bound is $2B(e^{4B\epsilon}-1)\le16B^2\epsilon$. Here $B\ge1/2$, $4B\epsilon\le1/4$ and $e^v-1\le2v$ in that interval. The fixed point is smooth by elliptic regularity and bootstrapping; the inverse of a continuous right side initially gives a weak solution, with local $W^{2,p}$ estimates for finite $p$. Lift this solution to the sphere. The exact closed $F$ above satisfies the full pointwise estimate
$$
  \sup_M\big\|g^{-1/2}(I_F-g)g^{-1/2}\big\|_{\rm op}
       \le e^{4B\epsilon}-1\le8B\epsilon .                                \tag{3}
$$
Any additional finite isometries of the data preserving the quotient condition preserve the small solution by uniqueness. After spherical development they become ordinary orthogonal symmetries. On a compact smooth time family with uniform strict bounds one may choose frames continuously. More precisely, the fixed-point derivative is invertible on the even subspace by the same Neumann-series estimate, elliptic regularity lifts the inverse to the usual smooth elliptic spaces, and the implicit function theorem gives smooth dependence on smooth parameters. Parallel frame transport for the resulting exact curvature-one metrics then gives smooth $n_t$ after fixing the frame at one marked point. This conditional construction uses one fixed $g$ and the actual time-dependent scalar fields. It imposes no separate ambient sewing or pole-period constraints.

## Explicit implications on both thick R1578 initial inputs

Use either of the selected whole initial embeddings in R1578, with $\rho_0=|F_0|$ and $k_0$ its actual developed unit round metric. Central inversion of this initial body is the required antipodal involution. Consider a smooth even candidate for this same $g$ satisfying
$$
    |\rho/\rho_0-1|\le1/100,\qquad |d\rho-d\rho_0|_g\le1/1000 .
$$
The exact initial bounds $P_0>.899$, $D_0<7.118$ and central symmetry give $\rho_0\le D_0/2$, so $\tau=\inf(P_0/\rho_0)^2>1/16$. The difference of the two gradient squares as quadratic forms has $g$-operator norm at most $\eta(2+\eta)$ for $\eta=1/1000$. Since $g-d\rho_0^2\ge\tau g$, put $\alpha=\eta(2+\eta)/\tau<.032016$; here $d\rho_0^2$ in a metric expression denotes $d\rho_0\otimes d\rho_0$. The new $k$ lies between $(1-\alpha)k_0/(1.01)^2$ and $(1+\alpha)k_0/(.99)^2$. One may use $a=.94,b=1.06$. Then $\lambda>5.3$, $D<1.62$, and $B<4.5$ at $s=1/4$. For example $\pi<22/7$, $e^{1/2}<1.65$, $2s+D^2/(8s)<2$, $e^2<7.4$ and $\sqrt2<1.42$ give the last bound. Also $P^2/\rho^2=1-|d\rho|_g^2>1/16-.002001$, so $(\rho/P)^4<274$.

In these stated neighborhoods a uniform bound $\|R\|_\infty\le10^{-10}$ yields $\epsilon\le274\,10^{-10}$, positive $K_k$, the contraction hypothesis, and physical spectral relative Gram error at most $9.864\,10^{-7}$. With $\|R\|_\infty\le10^{-15}$ the corresponding bound is $9.864\,10^{-12}$. These are conditional full-space bounds for the real embedded reconstruction, not outputs of any R1578 collocation run. A time-continuous positive amplitude with the required marked and image changes, a whole moving normal tube, and same-input refinement to a true solution remain open.
