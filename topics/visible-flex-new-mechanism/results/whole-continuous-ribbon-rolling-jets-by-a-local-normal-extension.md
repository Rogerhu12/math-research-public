# Certifying every rolling-ball jet of a narrow binormal ribbon

Let $P(s,u)=\gamma(s)+uB(s)$ for a closed unit-speed Frenet curve of torsion one and $C^1$ signed curvature. Use $n=(N+uT)/\sqrt{1+u^2}$, $|u|\le w$, radius $r>0$, and half shrink. Write $C^\pm=P\pm rn$. The continuous original-center contact condition is
$$
 |C^+(s,u)-C^-(t,v)|^2\ge 4r^2
$$
for all ordered parameters. Combining the two orders gives, with $d=P(t,v)-P(s,u)$ and $\Delta n=n(t,v)-n(s,u)$,
$$
 |d|^2-r^2|\Delta n|^2\ge2r\,|d\cdot(n(s,u)+n(t,v))|.
$$

## Uniform positive neighborhood of the entire diagonal

Let $K_0$ bound the actual signed curvature in absolute value. In the orthonormal frame of the two parameter directions the second fundamental form is
$$
 \begin{pmatrix}
 \kappa/\sqrt{1+u^2}&-1/(1+u^2)\\
 -1/(1+u^2)&0
 \end{pmatrix}.
$$
Hence all principal curvatures on the full ruled extension are bounded in absolute value by $K=(K_0+\sqrt{K_0^2+4})/2$. Require $rK<1$. Fix a positive three-dimensional parameter-ball radius $a$ with $aK<1$. Around a marked parameter center $q_0=(s_0,u_0)$, use the material extension $|u|\le w+a$ and the ordinary local periodic lift in $s$. Set $d_a=\sqrt{1+(w+a)^2}$,
$$
 H=K_0d_a+w+a,\quad A=(H+\sqrt{H^2+4})/2,\quad B=Kd_a,\quad
 L=(A+\sqrt{A^2+4B^2})/2.
$$
Here $A$ bounds $\|D^2P\|$, since $P_{ss}=\kappa(N+uT)-uB_{\rm Frenet}$, $P_{su}=-N$, $P_{uu}=0$. The letter $B$ in the constants denotes the bound $\|Dn\|\le Kd_a$.

For $E(q,v)=P(q)+vn(q)$, the derivative at $(q_0,0)$ has smallest singular value at least one. Relative to this one center, the first block of $DE-DE_0$ is bounded by $A|q-q_0|+B|v|$, and its last column is bounded by $B|q-q_0|$. The operator norm of the symmetric matrix with entries $(A,B;B,0)$ gives a bound $La$ throughout the parameter ball. This comparison does not differentiate $DE$ at arbitrary pairs with nonzero $v$. If $La<1$, subtraction of the central affine map produces a contraction argument: for every image target within the open ball of radius $b=a(1-La)$ about $P(q_0)$, the fixed-point map using $DE_0^{-1}$ maps the closed parameter ball to itself and has Lipschitz constant $La$. The target has a unique local inverse $(q,v)$. This assertion concerns this one coordinate neighborhood and ambient ball.

On that convex ambient ball let $f=v-Kv|v|/2$. In normal coordinates $\nabla v=n(q)$, its normal Hessian eigenvalue is zero, and its tangential eigenvalues are $-k_i/(1-vk_i)$. It follows that $f$ is $C^{1,1}$, its normal Hessian eigenvalue has absolute value $K$ off $v=0$, and its tangential eigenvalues are bounded by $K$ because its scalar derivative is $1-K|v|$. The gradient has Lipschitz constant $K$ on the convex ball, including across $v=0$. These facts require only the local inverse just constructed. On the marked surface, $f=0$, $\nabla f=n$.

For $x=P(q_0),y=P(q_1)$ let $\delta=|q_1-q_0|$, taking the shortest periodic $s$-difference. The straight parameter segment stays in the original transverse interval, so $|x-y|\le d_w\delta$, $|n_x-n_y|\le Kd_w\delta$, where $d_w=\sqrt{1+w^2}$. If $d_w\delta<b$, both points and both comparison points $(x+y)/2\pm(n_x-n_y)/(2K)$ lie in the same convex ambient ball. Moreover the selected surface point $y$ has normal coordinate zero there because its parameter also lies inside the source parameter ball. The function $g(z)=f(z)+K|z|^2/2$ is convex with $2K$-Lipschitz gradient. Comparing its lower supporting affine function at $y$ to its upper quadratic at $x$ at $x-(\nabla g(x)-\nabla g(y))/(2K)$ gives
$$
 g(x)-g(y)-\nabla g(y)\cdot(x-y)
 \ \ge\ |\nabla g(x)-\nabla g(y)|^2/(4K).
$$
Exchange $x,y$ and insert the marked values of $f,\nabla f$. One obtains
$$
 K|d|^2-|\Delta n|^2/K\ \ge\ 2|d\cdot(n_x+n_y)|.
$$
In particular the actual two-sided jet has a nonnegative margin bounded below by
$(1-rK)|d|^2+r(1/K-r)|\Delta n|^2$. This proves all parameter pairs closer than $b/d_w$, including the diagonal equality. It makes no claim for pairs outside that neighborhood.

There is also an independent short-distance identity. Along the straight parameter segment $P(t),n(t)$, write the endpoint normal sum relative to $2n(t)$ as two signed integrals of $n'$. Using $P'\cdot n=0$ gives
$$
 d\cdot(n_0+n_1)=\int_{t<v}[P'(t)\cdot n'(v)-P'(v)\cdot n'(t)]\,dt\,dv .
$$
Hence its magnitude is at most $(\sup|P''|\sup|n'|+\sup|P'|\sup|n''|)/6$, a third-order estimate in the parameter separation. The normal extension above avoids using curvature derivatives in the neighborhood radius.

## Exhaustive verification of the remaining pairs

Use a uniform material grid of spacings $d_s,d_u$. Let $C_s,C_u,C_{ss},C_{uu}$ bound the corresponding first and pure second derivatives of both offset sheets. With $K'_0$ a true arclength derivative bound for $\kappa$, one possible choice is
$$
 C_s=d_w+r\sqrt{1+K_0^2},\quad C_u=1+r,\quad
 C_{ss}=K_0d_w+w+r(K'_0+K_0^2+1+wK_0),\quad
 C_{uu}=r(1+3w+2w^2).
$$
These follow directly by differentiating the displayed ribbon normal and the Frenet equations. All curvature and derivative bounds come from the Bernstein hull of each exact Hermite polynomial and its derivative, evaluated at the enclosed closure parameters.

Suppose an unverified product of two grid rectangles contains a violating pair. Its offset distance anywhere in the product is then at most $D_*=2r+2(C_s d_s+C_u d_u)$ by the mean value inequality. For $\mathcal H=|C^+(q)-C^-(p)|^2-4r^2$, each pure second derivative with respect to one arclength coordinate is bounded by $2(C_s^2+D_*C_{ss})$; use the corresponding transverse bound for each transverse coordinate. Successive one-dimensional linear interpolation in the four coordinates, each with remainder $d^2\sup|f''|/8$, gives a total remainder bounded by
$$
 E=\tfrac12\big[(C_s^2+D_*C_{ss})d_s^2+(C_u^2+D_*C_{uu})d_u^2\big].
$$
If a parameter pair has separation at least the certified local radius $\eta=b/d_w$, its sixteen node pairs all have separation at least $\eta-2\sqrt{d_s^2+d_u^2}$. Thus it suffices that every such node pair has squared true distance greater than $4r^2+E$. The proof uses $D_*$ only under the supposition of a violating cell.

The implementation rounds every true node to one fixed integer lattice and rigorously bounds the two vector rounding/enclosure errors. It searches both sheets for all ordered integer node pairs within the resulting conservative radius, then discards only those inside the guaranteed local corner cutoff. Axis-aligned integer box distance is a lower bound for every descendant node distance, and both the Python front end and native helper check the signed-square range. A direct small all-pair calculation controls the exact tree. Zero unresolved far pairs proves all original contact inequalities on the entire continuous ribbon. A surviving node only identifies an inconclusive stencil; a strictly negative upper interval at the actual Frenet labels is separately sufficient to prove incompatibility.


## Actual all-label certificate

Public run [46921962065/job143605768905](https://github.com/Rogerhu12/math-research-public/actions/runs/46921962065/job/143605768905) applies this proof to the genuine Hermite root of the preceding closure certificate, with exact radius $5020973152562819/18014398509481984$ and width $3/200$. Its directed bound for the extended shape operator is below $3.43404091910$, giving $1-rK>.0428641$. The source parameter radius $.088$ yields a convex ambient ball of radius greater than $.04422428265$ and a complete near-label radius greater than $.04421930826$.

The $4096$ by $17$ material grid uses integer denominator $2^{27}$. A corner cutoff of $19703462217/500000000000$ is below the directed local radius after both cell diagonals have been removed. The full four-variable interpolation remainder is less than $2.285752\cdot10^{-5}$. The native exact integer query visits 23,386,346 boxes and 6,905,975 leaf pairs; 4,364,132 near node pairs belong to the already proven local domain, and **zero far node pairs remain unresolved**. The helper also passes its independent exhaustive small integer control. The criterion therefore proves every original-to-original rolling contact on the entire continuous ribbon. The complete return and source hashes are retained in [the compact actual state](../computations/continuous-all-label-and-fifth-returns-20261202.json); auxiliary weights and the full closed completion retain their independent obligations.
