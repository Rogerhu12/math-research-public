# R937. Separating a full angular registration from physical deformation of the two-ended shell

Fix the original eight-angle R937 material tensor on the closed moving annulus, with the actual registered open collars at both ends. Write the prescribed tensor in its given material coordinates as
$$
 g=m(t)^2dt^2+D(t)^2(d\alpha+c(t)\,dt)^2,\qquad m,D>0 .
$$
Both angles in this result are in radians, modulo $2\pi$. Take any regular $C^2$ candidate $X(t,\theta)$ with the required two actual open collars and write $h=X^*e=E\,dt^2+2F\,dt\,d\theta+G\,d\theta^2$. Keep the spatial candidate and its radial foliation fixed for the registration step. The positive quantities and one-form
$$
 v=|X_\theta|,\quad \mu=|X_t-(F/G)X_\theta|,\quad
 \omega=\left({F\over Dv}-c\right)dt+{v\over D}\,d\theta
$$
are determined on the entire annulus. A different physical candidate must use its own $E,F,G$. The two open collars have their full given registration, including the angular origin.

## Global criterion

There is a $C^2$, degree-one coordinate change $P:(t,\theta)\mapsto(t,\alpha(t,\theta))$, equal to the given identity on both open collars and satisfying $P^*g=h$, exactly when the following hold:

1. $\mu=m$ and $d\omega=0$ everywhere.
2. The angular period of $\omega$ on one full latitude equals $2\pi$.
3. $\omega=d\theta$ on the two prescribed collars. The relative integral of $\omega-d\theta$ from one collar to the other along $\theta=0$ lies in $2\pi\mathbb Z$. If an isotopy relative to the ends is required in a specified lifted twist class, use its specified integer.

Indeed $(\mu\,dt,v\,d\theta+F\,dt/v)$ is an oriented orthonormal coframe of $h$. Comparing first the angular square and then the mixed term in $P^*g=h$ gives $d\alpha=\omega$. Comparing the radial Schur complements gives $\mu=m$. Conversely integrate $\omega$ from the registered origin on the lower collar, modulo $2\pi$. Closedness and the single generator of the annulus make it path independent modulo $2\pi$. The relative period fixes the upper origin. Its derivative on each circle is $v/D>0$; degree one gives a global inverse. The one-form is $C^1$, giving $C^2$ coordinates and inverse. All angular periods then equal $2\pi$; equivalently the physical length of every latitude is $2\pi D$. For the present collar inputs, the angular period at the lower end is already fixed. With a non-identity prescribed chart the identical argument uses its full differential and the two prescribed origins.

Only the actual two-jet of the spatial surface is needed for closedness. Put $e=(X_t-FX_\theta/G)/\mu$ and use the signed geodesic curvature of the latitude in the meridional direction, $k_g=e\cdot X_{\theta\theta}/G$. Differentiating $v$ and $F/v$ cancels the term $X_{t\theta}\cdot X_\theta/v$, giving $v_t-(F/v)_\theta=-\mu v k_g$. Thus
$$
 (\omega_\theta)_t-(\omega_t)_\theta
   =-{v\over D}\left(\mu k_g+{D'\over D}\right).
$$
In particular exact matching requires $k_g=-D'/(mD)$ around each entire latitude. The sign corresponds to the increasing-$t$ tangent $e$. This formula also allows the computation of the curl as $v_t/D-vD'/D^2-(F/v)_\theta/D$. It requires no third derivative of $X$. Changing angular speed cannot remove a failure of the scalar Schur or geodesic-curvature conditions on the same geometric latitude family.

## Quantitative tests for a specified spatial candidate

Assume $(1-\eta)P^*g\le h\le(1+\eta)P^*g$ with $0\le\eta<1$. Minimizing these forms over all vectors with $dt=1$ shows
$$
 1-\eta\le\mu^2/m^2\le1+\eta.
$$
Comparing angular speeds and integrating gives $\sqrt{1-\eta}\le L_X(t)/(2\pi D(t))\le\sqrt{1+\eta}$. These tests apply to every allowed angular registration of this candidate. Keeping only a finite subset gives necessary tests at those points or latitudes.

For a period or a subdomain test, use $a=\mu\,dt,\ b=v\,d\theta+(F/v)\,dt$. Write $D(d\alpha+c\,dt)=\xi a+\zeta b$. The matrix of $P^*g$ relative to the $h$-orthonormal coframe is
$$
 \begin{pmatrix}(m/\mu)^2+\xi^2&\xi\zeta\\
                 \xi\zeta&\zeta^2\end{pmatrix}.
$$
Its eigenvalues lie in $[(1+\eta)^{-1},(1-\eta)^{-1}]$. The off-diagonal entry has absolute value at most half that interval's width (test the two diagonal unit directions); $\zeta>0$. Therefore
$$
 |\xi|\le A_\eta={\eta\sqrt{1+\eta}\over1-\eta^2},\qquad
 |\zeta-1|\le B_\eta=(1-\eta)^{-1/2}-1 .
$$
Since $D(d\alpha-\omega)=\xi a+(\zeta-1)b$, every rectifiable path $\gamma$ satisfies
$$
 \left|\int_\gamma(d\alpha-\omega)\right|
 \le \sqrt{A_\eta^2+B_\eta^2}\int_\gamma ds_h/D .
$$
The first integral of $d\alpha$ is known on any closed path and, modulo $2\pi$, on a path between two fixed collar labels. When the relative twist class is free, minimize over the allowed integers before making an exclusion. An integral over a contractible loop tests the curl without imposing any bound on a derivative of a small strain. Pointwise curl is a necessary condition at exact matching only. A directed failure for a fixed $X$ excludes its angular registrations, leaving spatial changes and changes of radial foliation open.

## Equations for physical shape changes and full-time interpretation

For a true spatial displacement $Z$, use
$$
 \delta E=2X_t\cdot Z_t,\quad \delta F=Z_t\cdot X_\theta+X_t\cdot Z_\theta,\quad
 \delta G=2X_\theta\cdot Z_\theta,\quad
 2\mu\,\delta\mu=\delta E-2F\delta F/G+F^2\delta G/G^2.
$$
The two components of $\delta\omega$ are $\delta F/(Dv)-F\delta G/(2Dv^3)$ and $\delta G/(2Dv)$. If $u=X_t-(F/G)X_\theta$, then
$$
 \delta u=Z_t-(F/G)Z_\theta-X_\theta(\delta F/G-F\delta G/G^2),\quad
 \delta(\mu k_g)=(\delta u\cdot X_{\theta\theta}+u\cdot Z_{\theta\theta})/G
                  -(u\cdot X_{\theta\theta})\delta G/G^2.
$$
These are full spatial rows for a frozen tensor. The total length derivative is $\int\delta G/(2v)\,d\theta$. A solver can remove the gradient part of $\omega-d\theta$ by a periodic scalar potential while changing the actual surface for the incompatible radial, curvature, period, and collar-twist data. Every finite proposed step still needs both genuine full metric and physical checks.

For the R937 rotation construction, use the registered field $X(t,P_t^{-1}(\alpha))$ in place of $X(t,\alpha)$, where $P_t^{-1}$ here denotes the inverse angular map on the latitude $t$. At each time the original evaluator shifts $\alpha$ by the same angle and uses the prescribed ambient rotation, reflection, and stationary pieces. The new map traverses each original physical latitude exactly once. Because registration equals the identity on both whole open collars, the physical joins retain all prescribed material two-jets. The closed images at each time, all ordered normal spheres, fixed-frame image displacement and rigidly optimized image distance are identical to those of this same $X$ before registration. The union of the two pointwise fixed marked static disks contains the two points $(0,1/10,\pm47/40)$, and hence its diameter is at least $47/20$. These observations transfer established geometric facts for precisely that shape. The frozen $g$ is rotational, so a full relative tensor estimate on the registered physical annulus extends to all shifted angles. A finite grid alone gives no uniform tensor estimate. A family obtained solely by reparametrizing a fixed image has no image displacement; this angular solve only selects material labels on the independently specified physical family.

The original eight-angle R937 input and the public seventeen-step shape are distinct from the circumference-protected R935 input. The criteria above do not assume a solution for either input.
