# Finite angular spectra force an intrinsic circle action on a closed carrier to be rigid

**Proved.** Consider a compact sphere or torus presented in conformal circle coordinates
$$
             g=e^{2\lambda(y)}(du^2+dy^2),\qquad u\bmod 2\pi .
$$
On the sphere use the open cylinder with a collapsed point at each end. On the torus use the additional identification $(u,y)\sim(u+\gamma,y+P)$ for $P>0$. Assume $\lambda$ locally Lipschitz and a $C^{1,1}$ isometric embedding $X$ in three-space. Suppose that in the angular variable $u$ its three position coordinates are trigonometric polynomials of one common finite degree bound, independent of $y$. Then **all shifts in $u$ are induced by ambient rigid motions**, with the original material labeling. No meridian planarity or reflection is needed. The restriction here is on the physical coordinates, not just a Fourier representation of the second form.

The coordinates include smooth invariant metrics $E(v)\,du_0^2+2F(v)\,du_0\,dv+G(v)\,dv^2$ with $E>0$ along the free circles. Use $du=du_0+(F/E)dv$, $dy=\sqrt{EG-F^2}\,dv/E$. A latitude-dependent origin of angle preserves the angular degree. In particular a shear on the torus is allowed. For the spherical case the proof only needs that the position tends to an angle-independent point at each end.

## Vanishing Fourier coefficients and the weak surface equations

Use the unit normal $N=e^{-2\lambda} X_u\times X_y$ and $B_{ij}=N\cdot X_{ij}$. These have finite spectra as well. The coefficients of $X$ are locally $C^{1,1}$ in $y$ by integration, those of $N$ locally Lipschitz and those of $B$ locally bounded. Products below are ordinary products of Laurent polynomials. Use complex **bilinear** contractions, with the component of frequency $j$ multiplying $\exp(iju)$.

The equations are, almost everywhere,
$$
       \nabla_i\nabla_j X=B_{ij}N,\qquad
       \partial_i N=-e^{-2\lambda}\sum_j B_{ij}\partial_j X .       \tag{1}
$$
Codazzi holds in distributions. This follows by local smooth approximation of the immersion: first derivatives converge uniformly and second derivatives stay bounded and converge strongly in finite $L^p$, allowing passage in the connection products and undifferentiated second form. The limiting Christoffel coefficients have no angular dependence. We can use (1) as identities of all Fourier coefficients at almost every $y$.

At almost every $y$, whenever a coefficient of $X$ vanishes its first and second derivatives vanish there as well. The first derivative statement follows by differentiation on a level set, and the second by repeating the argument on the zero set of the first derivative. The analogous first derivative statement holds for $N$. Only finitely many coefficients are involved. This allows the use of the **actual degrees on that circle**, even if some modes vanish on sets without interior.

## A nonconstant second form forces null gradients

At such a $y$ let $n$ be the degree of $X$, $d$ the degree of $N$, and $b$ the degree of $B$. Suppose $b>0$. Necessarily $n\ge1$ by immersion. From the first equations of (1),
$$
                           b+d\le n,                                \tag{2}
$$
since some entry of $B_b$ is nonzero and $N_d$ is a nonzero vector. The top frequency $b+n$ on the right of the second equations must therefore vanish. For each Cartesian component with mode $a(y)=(X_n)^\ell$ put $w=(in a,a')^T$. Thus
$$
                        B_b w=0 .
$$
The top coefficient of the scalar covariant Hessian of $X^\ell$ at frequency $n$ equals $B_b N_d^\ell$ when $b+d=n$, and vanishes otherwise. In both cases it kills $w$. In the conformal coordinates the first row of this Hessian is
$$
          (-n^2 a+\lambda' a',\quad in(a'-\lambda'a)).
$$
Its product with $w$ is $in((a')^2-n^2 a^2)$. We conclude
$$
                (a')^2=n^2 a^2                                    \tag{3}
$$
for every Cartesian component. Some $a\ne0$, giving a nonzero null vector $w$ for the bilinear Euclidean square. A nonzero complex symmetric two-by-two matrix killing this vector has trace zero: the vector is proportional to $(1,\pm i)^T$ and the assertion follows by substitution. Consequently
$$
                        \operatorname{tr} B_b=0                     \tag{4}
$$
at almost every such circle.

## The top second-form mode cannot stop

If there is a positive angular mode in the second form, let $m>0$ be the highest one nonzero on a set of positive measure in the transverse variable. Then $\operatorname{tr}B_m=0$ a.e. by (4), including the circles where the mode vanishes. Use
$$
   q=(B_{uu}-B_{yy})/2-iB_{uy},\qquad
   p=(B_{uu}-B_{yy})/2+iB_{uy},\qquad
   H=e^{-2\lambda}(B_{uu}+B_{yy})/2.
$$
With $\partial=(\partial_u-i\partial_y)/2$ the conformal Codazzi equations are $\bar\partial q=e^{2\lambda}\partial H$ and $\partial p=e^{2\lambda}\bar\partial H$. Since $H_m=0$, their $m$-th modes give
$$
                 q_m'=-m q_m,\qquad p_m'=m p_m .
$$
These distributional equations have exponential solutions on the whole connected transverse interval. At least one solution is nonzero, so $B_m$ is nonzero at almost every $y$. This step prevents a loss of the calculation on pieces where the position degree changes.

Take the globally highest positive position frequency $n_*$, and a Cartesian component $a$ of it that is not identically zero. On $\{a\ne0\}$ equation (3) with $n=n_*$ holds a.e. and hence everywhere by continuity. The continuous quotient $a'/a$ is either $n_*$ or $-n_*$, fixed on each connected component. Such an exponential cannot vanish at a finite interior endpoint. It therefore extends over the whole interval. In the torus case its modulus cannot be periodic. In the spherical case it cannot tend to zero at both collapsed ends. This contradicts the existence of $m$.

Thus $B$ is independent of angle a.e. For any shift compare the two orthonormal frames $(e^{-\lambda}X_u,e^{-\lambda}X_y,N)$ of the original and shifted maps. By (1) they have the same frame differential matrices. The rotation taking one frame to the other has zero weak derivative and is constant on the cylinder. Integrating the two position derivatives gives a constant translation as well. This passes through the poles or the quotient and proves the assertion.

## Consequence for a search with fixed frequency ceiling

In a fixed positive Lipschitz metric as above, closed carriers with reach bounded below and whole-surface relative errors tending to zero cannot both keep a fixed finite angular degree bound and retain a positive lower bound on the optimally rigid-aligned displacement caused by any angular shifts. Indeed normalize translations and use [short-distance compactness in the given material coordinates](./R940-a-critical-curvature-density-point-locks-its-sign-through-every-exact-thick-sphere-motion.md#a-vanishing-strain-sequence-with-no-time-modulus). The uniform limit is a $C^{1,1}$ isometric embedding. Fourier coefficients on each circle pass to that limit. Pass also to a convergent subsequence of shift angles. The marked separation persists by uniform convergence and continuity of the limiting map, contradicting rigidity. This applies just as well if the distance to the fixed degree space tends uniformly to zero.

The argument puts no fixed angular ceiling on a genuine refinement scheme. It directs the intrinsic shift search toward nonpolynomial carriers. It does not apply merely because a rational parametrization of curvature or finitely many Cauchy controls are used. Independent physical changes at different times, as in the coupled disk solves, do not require a static shift carrier at all.
