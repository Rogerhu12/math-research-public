# Ordered rays for the principal return of the R487 scalar

The [signed tables](./2026-12-06-e68bc6c3-R487-46-scalar-ordered-feet.json) contain every starting material angle and every plus endpoint for two distinct metrics acting on the same 848-node scalar. Both sets of starting angles are exact fractions with denominator $2^{42}$ of the material sector $L=2\pi/3$. The [ray observer](./2026-12-06-e68bc6c3-R487-46-scalar-ordered-rays.mjs) evaluates the 129-term physical scalar series directly. The [phase calculation](./2026-12-06-e68bc6c3-R487-46-scalar-optics.mjs) and its [receipt](./2026-12-06-e68bc6c3-R487-46-scalar-optical-receipt.json) use a separate angular table and interpolation.

Write $f_+$ and $f_-$ for the increasing lifted characteristic maps across the negative band. Reflection gives $f_-(x)=-f_+(-x)$. The lifted return is $G=f_-^{-1}f_+$. Let $x_{i+q}=x_i+L$, $x_{-i}=-x_i$, with $x_0=0$ and strictly increasing feet. If $f_+(x_i)+f_+(x_{-i-p})\ge0$ for all $i$ modulo $q$, then $G(x_i)\ge x_{i+p}$. Iteration gives $G^q(x_0)\ge x_0+pL$ and subsequently $G^{jq}(x_0)\ge x_0+jpL$. Thus the rotation number in sectors is at least $p/q$. Reversing every inequality gives the upper bound.

For $\lambda=-0.000103$ the 139 signed sums for $p=-91$, divided by $L$, lie numerically above $0.0000614521$. For $\lambda=-0.000045$ the 84 sums for $p=-55$ lie below $-0.0000318997$. The maximum individual endpoint change between four and eight subdivisions of a material radial panel is $1.25\,10^{-9}$ turns. An absolute validated endpoint accuracy of $0.000015$ turns at the second parameter and $0.000030$ turns at the first would suffice for all signs. Neither the step comparison nor the phase fit is a validated endpoint error. The two rationals enclose $\alpha=-(769+\sqrt5)/1178$. Endpoint validation followed by continuity in $\lambda$ would give some metric attaining $\alpha$ for this fixed scalar. When the scalar is changed in a nonlinear correction its rotation number must also be controlled.

The material input is the R487 metric with $\eta=0$ and an added compact change in $\log w$. On its support $-k>0.01519$ by R487, and the largest change in $k$ is less than $0.000103\cdot43$. The original two simple roots and the signs up to each exterior cap are preserved throughout the parameter interval. The scalar speed in material time is
$$
\frac{-M+\sqrt{-kT}}{C},\quad C=v_{\theta\theta}+u v_\tau-w^2,\quad
M=v_{\tau\theta}-u v_\theta,\quad
T=2w^2v-v_\tau^2-v_\theta^2 .
$$
The code uses the cosine change of time at the two roots. It recomputes the metric at each Runge–Kutta stage. The norm and sign data for $W,C$ in the optical receipt are sampled. Numerical $b$ approaches $0.69917$ on the narrowest normalized root windows at $\lambda=0$. This supplies a candidate value for the subprincipal phase; the effective all-frequency inverse requires analytic remainder bounds and a certified subphase for its actual metric and solution.
