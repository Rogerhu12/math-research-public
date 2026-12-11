# R1718. One opening strip separates all spatial heights, even with independent poses

For [R1714](R1714-three-nonhelical-transitions-and-the-full-exit-ruling-field.md) take its actual profile
$$
         H=1+\epsilon\,s^3(L-s)^3 e^u,\qquad 0\le s\le L
$$
at any of the sufficiently small positive amplitudes, with the incoming circular window. A patch containing an arbitrarily short open part on both sides of the inlet already has the following property.

For **any** distinct phases $t_1,\ldots,t_N$ the $3N$ Cartesian coordinate functions of the realizations, together with the constant function, are linearly independent over the reals on that patch. In particular choosing the height direction and origin independently at every time cannot fit even one height into a fixed finite-dimensional space of material functions throughout the motion. This conclusion also holds on every possible completion keeping the patch, and the same witness patch works for all $N$. The common material chart may be changed arbitrarily once.

There is a separate obstruction for **any** closed extension of the incoming rotating cylinder, without the specified outgoing profile. Two fixed scalar functions and constants cannot carry a height at each phase, even with unrestricted choices of poses. The latter assertion needs spatial $C^2$ and strong spatial continuity, and allows arbitrary topology.

## Material chords on the opening strip

Use $h=\cos(.5+pt)>0$, $a=\sqrt{1-h^2}>0$ and $b=h/a$ from R1714. On a single window use smooth local poses chosen independently of the rest of the surface to write the incoming cylinder exactly as
$$
      F(s,u)=\kappa^{-1}
       \big(\cos(\kappa(hs-au)),\sin(\kappa(hs-au)),\kappa(as+hu)\big),
       \qquad \kappa=3.45 .
$$
This choice of the transverse plane fixes an origin on the axis and the angular offset. A different orientation of the ambient frame does not affect the assertions. For this local realization the equations and their solutions depend analytically on $h$ over a neighborhood of its compact interval $I$. In these poses the real linear span of the trajectories
$$
           h\longmapsto F_h(P)-F_h(P_*),
$$
for one fixed patch point $P_*$ and variable patch point $P$, is dense in $C^\infty(I,\mathbb R^3)$.

Indeed its closure contains spatial derivatives of positive order on either open side and all their one-sided limits at the inlet. This follows from finite differences and the separate analytic extensions, with convergence in every fixed phase derivative norm. Translate the material $u$ origin to an interior point of the inlet if necessary, absorbing a constant positive factor in $\epsilon$ and adjusting the ambient poses. The incoming pure $s$ derivatives at zero of orders $2j$ and $2j+1$, $j\ge1$, supply respectively nonzero constant multiples of
$$
                  (h^{2j},0,0),\qquad (0,h^{2j+1},0).
$$
These span densely in both horizontal components since $h^2$ is a smooth coordinate and $h$ is bounded away from zero. Smooth polynomial approximation here and below follows by approximating a high derivative uniformly and integrating with the correct initial derivatives, followed by a diagonal choice. Consequently we may subtract arbitrary smooth horizontal components of the other trajectories in the closed span.

Let $Z=F\cdot e_3$ be the true axial height. For every $j\ge1$ the one-sided coefficient $[s^j]Z(s,u)$ on the strip is a **polynomial** in $\epsilon e^u$ with coefficients depending only on $h$. To verify this at the nonlinear solution, use the recursion (2) of R1714 for $m,n$ and the Gauss formula for $l$. The inlet values are independent of $u,\epsilon$. All Taylor divisions use $H(0)=1$ and $n(0)=\kappa a^2$. Differentiation in $u$ preserves polynomials in $\epsilon e^u$. In the axial projections of the frame the initial data are $a,h,0$, and the $s$ equations for these projections are linear with entries $l,m$. Finally integrate $Z_s$; the initial height $hu$ contributes only to order zero. This proves the assertion inductively.

At a **fixed nonzero** $\epsilon$ the individual polynomial coefficients are in the axial closed span. Take finitely many distinct $u$ in the inlet arc and interpolate the resulting polynomial in $\epsilon e^u$. Use in particular its linear coefficient. It is computed by the first strain equation in R1714, integrated to $s$ instead of $L$. The term of degree one in $\epsilon$ in $Z$ is exactly
$$
       \epsilon e^u{h^2\over a}
        \int_0^s \tau^3(L-\tau)^3 e^{-b(s-\tau)}\,d\tau .
$$
Thus the linear coefficient in the polynomial for $[s^{4+j}]Z$, $j\ge0$, is $h^2/a$ times a polynomial of degree $j$ in $b$, with leading coefficient
$$
                   {(-1)^j\,3!\,L^3\over (4+j)!}.
$$
The one-dimensional polynomial basis is triangular with all diagonal entries nonzero. Since $b$ is a smooth coordinate and the prefactor never vanishes, we obtain every smooth axial function in the closure. This proves the density assertion for the actual motion. The use of the linear term here does not discard the higher terms in the physical strip. Polynomial interpolation at the inlet separates them at the same positive amplitude.

Evaluation of these vector trajectories at any distinct $N$ phases maps their span onto $\mathbb R^{3N}$ by density and finite dimensionality. This proves the linear independence with constants claimed above. Equivalently one can select $3N$ actual material chords from $P_*$ whose sampled vectors give an invertible square matrix. Smooth finite phase jets work by the same proof in the specified local poses. No bound uniform in $N$ on the conditioning is asserted.

## Two heights fail on every closed continuation of the rotating cylinder

Discard all requirements on the far side of the inlet. Suppose on a compact closed connected surface one can choose a unit ambient direction $e_t$ and a constant $c_t$ at each time so that $e_t\cdot F_t+c_t$ lies in a space of two fixed scalar functions modulo constants. One can take actual spatial $C^2$ height functions as a basis. Restrict to a short open interval of distinct ruling directions modulo sign, using their angle $\theta$ as parameter.

On the incoming cylinder a nonaxial height has a nonzero sinusoidal part with plane frequency $\kappa B_\theta$ in the development, where $B_\theta$ is the unit bending direction. Such parts are linearly independent modulo affine functions at distinct angles. On any finite set restrict to a generic straight line, differentiate twice and use independence of the distinct positive and negative exponential frequencies. Hence at most two phases could have a nonaxial choice. Two of the remaining axial choices already give the full two-dimensional plane of linear functions modulo constants on the patch. Restriction of the height space modulo constants is therefore injective, and no nonaxial choice remains possible.

Change signs as needed and choose a basis $U,V$ restricting to the two developed coordinates modulo constants. The heights on the **entire surface** must now be
$$
        H_\theta=U\cos\theta+V\sin\theta
$$
up to constants. The direction $e_\theta$ is fixed by its trace on the cylinder, with the chosen signs. Write $S_\theta$ for the second forms with coherently chosen normals. Then
$$
       \nabla^2 H_\theta=(N_\theta\cdot e_\theta)S_\theta,\qquad
       (N_\theta\cdot e_\theta)^2=1-|dH_\theta|_g^2 .
$$
Consider the open locus $\Omega$ where the $S_\theta$ span all symmetric forms at the point. It contains the circular patch since distinct kernel directions give a full span of rank-one forms. On $\Omega$, necessarily $1-|dH_\theta|_g^2$ is identically zero as a function of phase. Otherwise it is nonzero on a dense set of phases and the second forms there lie in the span of the two Hessians. Continuity extends that span constraint to all phases. It follows that $dU,dV$ are an orthonormal coframe on $\Omega$.

Use these two functions as local Euclidean coordinates on $\Omega$. At each phase $\nabla H_\theta$ is the constant unit direction $D_\theta=(\cos\theta,\sin\theta)$ and maps to $e_\theta$ because the normal component vanishes. The shape has kernel containing $D_\theta$. The other entry $k_\theta$ is constant along $D_\theta$ lines since the map locally has the form $x e_\theta+\gamma(y)$ in orthonormal coordinates with $x$ along $D_\theta$. This only uses two spatial derivatives.

Start a unit integral curve of $D_{\theta_0}$ on the original cylinder at one interior time. Along this curve in $\Omega$ the corresponding $k_{\theta_0}$ stays nonzero. A finite forward endpoint exists if the curve cannot be continued indefinitely, by compactness and unit speed. At such an endpoint all the gradients still form the stated unit pencil by continuity. The forms still kill their respective distinct directions there. At $\theta_0$ the form is nonzero, and therefore an interval of phases has nonzero rank-one forms there by strong spatial continuity. Any three distinct such kernel lines give a full span, placing the endpoint back inside $\Omega$. The curve thus continues for all forward lengths, whereas $H_{\theta_0}$ increases at unit speed on it. This contradicts boundedness on a compact surface.

The latter argument uses only a two-function height restriction. It imposes no limitation on general heights of an unknown completion.
