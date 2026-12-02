# R9004. Complete double-cylinder torus with a certified thick tube and a numerical third-harmonic shooting match

**Proved for the specified static torus:** it is an embedded, connected, closed $C^2$ surface of revolution, $D<1.251$, $\operatorname{reach}\ge .127$ and $\operatorname{reach}/D>127/1251>.1015$. A finite-amplitude isometric family is not established. The near-zero endpoint mismatches reported below belong to the linear Jacobi equations, and are floating-point numerical evidence only.

In units of this reference, let $p=.17,H=.061,g=.1,c=-.4602768412075518,d=.7955497504675053$ be exact terminating decimals. Write $f=c,v=2\pi y$ on the first half of $[0,1]$ and $f=d,v=\pi(2y-1)$ on the second. Define
$$
 \phi=\pi y^2(3-2y)+f\sin^3 v,
 \quad \ell=1+g\left(\sqrt{\phi_y^2+1/4}-4\right),
 \quad
 (r,z)=(p,H)+\int_0^y\ell(\sin\phi,\cos\phi)\,dy .
$$
The upper shell is $(r(y)e^{iu},z(y))$. Reflect it over $z=0$ and attach cylindrical portions of radii $p,r(1)$ between the corresponding negative and positive endpoint heights. The endpoint heights are allowed to differ; the outer cylinder is genuinely of positive half-height. The scale $\ell$ increases physical length where the angle changes quickly, reducing the maximum meridional curvature of the closing reference. It is part of the geometry and not a mere reparametrization of the original constant-speed profile. At $y=0,1$ the slopes have $\phi=0,\pi$, $\phi_y=0$, $\ell_y=0$. Thus the straight cylinders join both reflected shells in actual $C^2$ meridian arclength, including both angular mixed jets. The two sine-cubed pieces agree through order two at $1/2$, so $\ell$ is $C^1$ and the whole shell is $C^2$.

**Simultaneous global normal tube.** Set $T=.127$, $y_* =1/2$ and $r_*=r(y_*)$. The signed planar normal offsets of the upper meridian are
$$
 r_\sigma=r-\sigma\cos\phi,\quad z_\sigma=z+\sigma\sin\phi,\qquad
 (r_\sigma',z_\sigma')=(\ell+\sigma\phi_y)(\sin\phi,\cos\phi),\quad |\sigma|\le T .
$$
The cylinder offsets have radii $p-\sigma,r(1)+\sigma$. The lower half is the corresponding reflection. The accompanying interval script evaluates all 10,000 closed rational cells at 32-digit interval precision, extending the primitive from the preceding right endpoint by the integrand interval times $[0,1/10{,}000]$ over a partial cell. It rigorously verifies the following comparisons:

* $r_\sigma>0$ and $\ell+\sigma\phi_y>0$ for all $|\sigma|\le T$; $z(1)>0$. The reported coordinate enclosures include $r_*\in(.3627587,.3630811)$ and $z(1)\in(.0048155,.0058759)$.
* On $[0,.4)$ the angle remains in $(-\pi/2,\pi/2)$ and on $[.6,1]$ in $(\pi/2,3\pi/2)$. Throughout the middle interval $\sin\phi>0$ and $\phi_y>0$. Since $\phi(1/2)=\pi/2$ exactly, $z_\sigma$ strictly increases to its maximum $z(y_*)+\sigma$ and then strictly decreases, both endpoints positive. The meridians are disjoint from their reflected halves except at the intended cylindrical attachments.
* For $y\le.4$, $r_\sigma< r_*$; for $y\ge.6$, $r_\sigma>r_*$. It is enough to check $\sigma=\pm T$ by affinity. The two certified separation margins exceeded $.0427$ and $.0118$. On the middle interval $r_\sigma$ strictly increases through the common value $r_*$ at $y_*$. Hence for every fixed $\sigma$ and signed height strictly between its extremal heights, the meridian's two radial values lie on opposite sides of $r_*$. Where a shoulder graph has ended the corresponding cylinder continues that branch.
* Every point of the original upper shell satisfies $r^2+z^2<(1.251/2)^2$. Reflection and the two vertical cylindrical segments preserve the finite bound because the furthest point on each segment is an endpoint. Central symmetry gives $D=2\max\sqrt{r^2+z^2}$; the script's maximum cell bound was below $1.250377$.

Each signed offset meridian is consequently an embedded closed curve. They are also pairwise disjoint. At a fixed physical height on a regular upper shoulder the derivative of its radius with respect to signed offset is $-1/\cos\phi$, by keeping $z_\sigma$ constant in the displayed equations. Hence the inner branch moves strictly inward and the outer branch strictly outward as $\sigma$ increases. The cylindrical branches obey the same strict inequalities, and the full height interval expands through its extrema at speeds $\pm1$. At the extremal level of a smaller offset its sole point has radius $r_*$, strictly between the two limbs of the larger offset; the lower half obeys the same argument. Positivity of all offset radii preserves the azimuth under rotation into three dimensions. All these signed parallel surfaces are therefore mutually disjoint embedded leaves, with regular normal parametrizations everywhere by the principal factors above. Every spatial point at distance $<T$ has a nearest point by compactness. Its displacement is normal and uniqueness follows from the global injective normal parametrization. This proves the reach bound.

**Numerical nonaxisymmetric branch test.** A material first variation on the upper shell is written
$$
 V=A(y)\cos(mu)e_r+B(y)\sin(mu)e_\theta+J(y)\cos(mu)e_z,\qquad m=3 .
$$
The three nontrivial linear Gram equations for the fixed reference give $B=-A/m$ and
$$
 A'=-\ell[(m^2-1)\sin\phi\, A +m^2\cos\phi\,J]/r,
 \qquad J'=-\tan\phi\,A' .
$$
At the annulus's horizontal parallel choose the regular solution with $A(y_*)=0$, $J(y_*)=1$. For $e=y-y_*$ its starting jet is $A=\ell_*m^2\phi'_*e^2/(2r_*)+O(e^3)$ and $J=1+\ell_*m^2e/r_*+O(e^2)$, with $\phi'_*=3\pi/2$. These coefficients follow by substitution. Solve from the two sides separately. The primary shape controls $c,d$ were varied in a nonlinear shooting for $J(0)=J(1)=0$. These are the heights which have to vanish for the nontrivial angular mode to be received by two planar oval cylinder rims. At either endpoint the exact conditions $J=0$ give $A'=J'=0$, and differentiation with $\phi_y=\ell_y=0$ gives $A''=J''=0$, so a constant-in-$z$ cylindrical continuation has the necessary two-jets at the linear level. The two cylinder cross-sections have free first angular displacement $A(0),A(1)$; no false round outer Cauchy values have been imposed.

At the stated decimals, four DOP853 reconstructions refining the start exclusion from $10^{-5}$ to $4\,10^{-8}$ and relative tolerance from $10^{-10}$ to $6\,10^{-13}$ all report endpoint height magnitudes below $10^{-10}$, ending at $J(0)\simeq2.4243\,10^{-11}$, $J(1)\simeq9.6288\,10^{-11}$. The last meridian displacements are $A(0)\simeq-.278603426803$, $A(1)\simeq74.5002748312$. No interval enclosure of an exact joint Jacobi root is asserted. The static tube is proved independently for the exact listed decimals; no static certificate is borrowed by any changed geometry. This reference is a concrete input for a second-order mode-six compatibility solve and a subsequent physical finite-geometry calculation.

The directed static program is `resonant_torus_tube.py` (SHA-256 041289615728a5dee0cfa561485ef353d4e414f85d3d2cf93d47a8f36a350656). The floating Jacobi reproduction is `resonant_torus_mode.py` (04f64c6444da3239d10695c8738c15cdb634906d49630cacb7d14d9db7ec8cf0). The use of successively smaller linear IVP start exclusions has no bearing on the requested fixed-*nonlinear*-geometry refinement.

## Reproduction from the topic directory

```sh
python Astra-visible-flex-fdae9923-20261202/resonant-torus/resonant_torus_tube.py
OPENBLAS_NUM_THREADS=1 python Astra-visible-flex-fdae9923-20261202/resonant-torus/resonant_torus_mode.py
```

Both programs completed with exit code zero in the actual 2026-12-02 run, and the primary session also ran the two sources at 09:21 UTC. The directed computation gave D < 1.250376338965505, offset radius > .03872533850057993, and the two separation margins .04279936674500396 and .01183971267756438. Only the conservative exact rational thresholds asserted by the program enter the theorem. The pure material phase family of a nonaxisymmetric rotational-metric realization would still have congruent unmarked images; this reference has not yet supplied the required positive image change. Neither a finite isometric family nor the required material amplitude is claimed here.
