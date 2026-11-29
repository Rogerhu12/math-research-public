# A nonlinear boundary map for a spherical-metric cap with a regular pole

**Proved.** Fix $0<R<\pi,\ R\ne\pi/2$. On the closed geodesic disk $D_R$ take the exact unit-sphere metric $g=dr^2+\sin^2r\,d\theta^2$. Write $e_1=\partial_r,\ e_2=(\sin r)^{-1}\partial_\theta$ on its boundary. Let $P$ denote the real Fourier projection to $|m|\ge2$. For every sufficiently small real $w=Pw\in H^{s-2}(S^1)$, $s\ge6$ an integer, there exists an actual near-round isometric embedded cap of this fixed metric with second form $h$ satisfying
$$
 P\big(h(e_2,e_2)-1\big)=w .
$$
The cap is fixed uniquely in the construction below after choosing an ambient frame and a three-dimensional potential gauge. The low modes of $N=h(e_2,e_2)$ and all of $M=h(e_1,e_2)$ are smooth functions of $w$. At zero,
$$
 D(N-1)[w]=w,\qquad (DM[w])_m=-i\,\mathrm{sgn}(m)\,w_m .
$$
In particular the other trace has a nonlocal first variation. The construction works on caps larger as well as smaller than a hemisphere. Nonzero data give caps noncongruent to the round one. The sufficiently small neighborhood is not a certified macroscopic travel estimate.

## Proof

For a scalar $f$ on the material disk, $h=\nabla^2_gf+fg$ is Codazzi, since the unit curvature commutator of third derivatives cancels $df\otimes g$ in the Codazzi difference. Gauss here is just $\det_g h=1$. Solve this determinant equation with Dirichlet condition $f=1+p$ on the rim, $p=Pp\in H^s(S^1)$. At $p=0$, $f=1$. The linearization with general Dirichlet output is $(\Delta_g+2,\operatorname{Tr})$ as a map from $H^{s+1/2}(D_R)$ to $H^{s-3/2}(D_R)\times H^s(S^1)$.

There is no zero Dirichlet eigenfunction. The polar ODE for frequency $j=|m|$ is $u''+\cot r\,u'+(2-j^2/\sin^2r)u=0$. Its pole-regular solution, up to scale, is $\cos r$ for $j=0$ and $\tan(r/2)^j(j+\cos r)$ for $j\ge1$, by substitution and uniqueness of the regular branch at zero (the second branch is singular, logarithmically for $j=0$). These solutions are nonzero at the specified $R$. Standard elliptic Dirichlet regularity and the Fredholm alternative now give an isomorphism. The Sobolev algebra property in dimension two and the Banach implicit function theorem give a smooth local Dirichlet solution map $f(p)$. Smallness gives $h>0$. The missing three Dirichlet modes represent the restrictions of the three first spherical harmonics, whose Hessian plus value times metric is zero. This identifies exactly the stated potential gauge since $\cos R\ne0,\sin R\ne0$.

Set $b=\sin R,\ c=\cos R$. At the rim the exact trace is $N=f+\cot R\,f_r+b^{-2}f_{\theta\theta}$. Therefore $p\mapsto P(N-1)$ maps $PH^s$ smoothly to $PH^{s-2}$. For a normalized Dirichlet mode $u(R,\theta)=p_me^{im\theta}$, its radial logarithmic derivative is $j/b-b/(j+c)$. Substituting yields the multiplier
$$
 D_pN(m)=-\frac{j(j^2-1)}{b^2(j+c)},\qquad j\ge2 .
$$
It is an isomorphism of these precise projected Sobolev spaces, including uniformly nonzero order-two high frequency; its inverse is $-b^2(j+c)/(j(j^2-1))$. A second Banach implicit function theorem pays exactly the prescribed $w$. The mixed variation is $b^{-1}im(u_r-\cot R\,u)$, which gives $D_pM(m)=-i\,\mathrm{sgn}(m)D_pN(m)$. The linear map is diagonal, so there are no linear low modes.

Smooth boundary data give smooth caps. Starting at the displayed Sobolev regularity, the exact formula for $N$ gives one more boundary derivative for $p$: $p_{\theta\theta}=b^2(N-f-\cot R\,f_r)$, where $N$ is the smooth prescribed high part plus a smooth trigonometric polynomial and $f_r|_{\partial D_R}\in H^{s-1}$. Nonlinear elliptic Dirichlet regularity at the positive solution lifts $f$ by the same derivative. Iterating gives smoothness up to both rim and pole. Fixed-order smooth parameter dependence already follows from the two implicit function theorems.

On the simply connected disk, the Euclidean fundamental theorem of surfaces applied to $(g,h)$ gives the actual immersion with anchored frame and base point. In particular this argument uses the *given material sphere metric* as first form; the Gauss-coordinate support immersion $\nabla f+f n$ would have a different first form. Continuous dependence of frame integration gives $C^1$ closeness to the round embedded cap, hence embedding for small data. Gauss gives the remaining orthonormal entry as $h(e_1,e_1)=(1+M^2)/N$. This proves the claim.

## Exact seam information

At a circular interface already carrying the same positive intrinsic metric on both sides, the cap has paid all high modes of $N$. Its three low modes and the full mixed trace still have to match the incoming annulus. Matching these two scalar traces matches the whole second form on the seam by Gauss. Given compatible metric jets, aligning one frame and point then aligns the full boundary position and frame by the Gauss--Weingarten ODE. This observation does not continue the actual ruled body through a mixed collar, nor does it imply that its data satisfy the cap's nonlinear mixed-trace condition. In particular an incoming spatially fixed boundary arc imposes the usual positive-cap uniqueness constraints.
