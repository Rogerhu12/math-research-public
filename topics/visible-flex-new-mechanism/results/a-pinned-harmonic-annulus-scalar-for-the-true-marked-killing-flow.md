# One intrinsic scalar on the physically cut annulus characterizes a Killing flow with the prescribed marked core

Let a $C^3$ embedded torus contain the embedded, essential, unit-speed simple geodesic $\gamma(s)$, $s\in\mathbb R/L\mathbb Z$. Assume it contains the true two-sided material collar $P(s,u)=\gamma(s)+uB(s)$ of unit constant torsion, with metric $(1+u^2)ds^2+du^2$. Cut along $\gamma$, keeping the **two actual copies of the same marked physical curve**. The resulting compact smooth Riemannian annulus $A$ has boundary circles $\Gamma_0,\Gamma_1$. Solve the fixed Dirichlet problem
$$
                         \Delta_g H=0,\qquad H|_{\Gamma_0}=0,\quad H|_{\Gamma_1}=1 .
$$
There exists a global circle of isometries translating $s$ on that collar if and only if the single scalar $\lambda=|dH|_g^{-2}$ is constant on every level circle of $H$.

## The global Dirichlet and conjugate coordinates

The maximum principle and Hopf lemma give $0<H<1$ inside and nonzero transverse boundary derivative. Interior critical points are isolated and have strictly negative index. In a local oriented isothermal chart a nonconstant harmonic function is the real part of a holomorphic function, and a zero of order $k\ge1$ of its complex derivative gives gradient index $-k$. There are finitely many such zeros because the gradient stays nonzero near the compact boundary and zeros are isolated. Their total index is zero: take any oriented global product chart on the annulus with coordinate $v$ increasing from $\Gamma_0$ to $\Gamma_1$. At each rim, $dH=c\,dv$ with $c>0$; in the product tangent trivialization the vertical component of its metric gradient is $c g^{vv}>0$. Both boundary direction loops therefore have zero winding. Their difference equals the sum of the interior indices. No critical point is possible.

The one-form $*dH$ is closed. Choose sign and circle orientation so that the positive flux around a level is $C>0$. This flux is independent of the chosen positive boundary generator by Stokes. Define
$$
                 p=(L/C)\int *dH\pmod L .
$$
It is globally defined up to one additive constant because every period is an integer multiple of $C$. The differential of $(p,H)$ is invertible everywhere, including the rims, and sends each boundary circle monotonically once around its corresponding boundary. The resulting compact proper local diffeomorphism of annuli is onto and has one sheet, so it is a global coordinate. Thus all its $H$ levels are connected circles and
$$
                g=\lambda(p,H)\big(dH^2+(C/L)^2dp^2\big).               \tag{1}
$$
This is the harmonic-conjugate construction of the conformal annulus coordinate; the zero-index argument here gives nonvanishing and the covering degree directly. A primary account of the harmonic-conjugate construction and capacities in doubly connected domains is [Harri Hakula, Tri Quach and Antti Rasila, *Conjugate function method for numerical conformal mappings*, Journal of Computational and Applied Mathematics 237 (2013), 340–353, §2.2 and Algorithm 3.3](https://math.aalto.fi/~vquach/work/publication/hqr-cam-final.pdf).

## Why the material gluing is exact

If $\lambda$ depends on $H$ only, (1) is invariant under all $p$-translations on the cut surface. The rim circles have the same physical length $L$; their common flux $C$ and constant normal speed $|dH|$ give $|dH|=C/L$ on each. Choose the transverse physical coordinate $u$ increasing in the direction of continuation from rim 0 into $A$, and on the other rim orient its local copy so that $H$ increases in the same physical transverse direction. In each true collar the normalized zero-mean longitudinal Fourier coefficients of $H$ satisfy the separated harmonic equation
$$
 \partial_u(\sqrt{1+u^2}\,\partial_u H)
       +(1+u^2)^{-1/2}\partial_{ss}H=0 .
$$
At the rim both the nonconstant Fourier coefficients and their $u$-derivatives vanish, since the boundary value and the directed transverse derivative are constant. ODE uniqueness makes every nonconstant coefficient zero throughout that collar. Hence $H=H_{\rm rim}+(C/L)\operatorname{asinh}u$ with consistent local orientation, and $dp=ds$ there, after choosing the sign of the conjugate coordinate along the material longitude. The two records of $p$ at the same rim mark differ only by one constant circle phase. Translation therefore descends smoothly to the glued physical torus, exactly agrees with the prescribed material translations on an **open** protected collar, and is an isometry everywhere.

Conversely a circle action translating the marked collar preserves each of the two copies of the core and acts on the cut annulus, preserving its two constant boundary values. Uniqueness of the Dirichlet solution makes $H$, and consequently $|dH|_g$, invariant along the action. Since the orbits near the boundary have period $L$, (1) gives an equivalent interior argument: the action preserves $H$ and $*dH$, so it sends $p$ to $p+\text{constant}$ globally, with the constant fixed by the nontrivial action near the rim. Thus $\lambda$ is constant on each entire level circle. This proves both directions with the actual material condition.

On the cut annulus the relative metric defect of a phase in (1) is exactly the absolute scalar ratio $|\lambda(p+\tau,H)/\lambda(p,H)-1|$. For approximate data an independent rim compatibility condition is still needed to descend such translations to the closed torus; the two arclength-to-$p$ maps need not differ by a constant. The exact scalar hypothesis above forces this compatibility. Cutting an approximate PL torus along a nearby discrete longitude supplies a meaningful initial physical chart but does not replace the exact protected collar or the continuous scalar test. The previously proved four-mark transport turns the exact global action into distinct unmarked images once strict whole-carrier thickness and material margins are present.
