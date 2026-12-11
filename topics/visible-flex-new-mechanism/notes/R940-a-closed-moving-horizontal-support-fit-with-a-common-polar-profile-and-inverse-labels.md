# A closed horizontal support fit with inverse material coordinates

Use the [support and normal-offset equations](../results/R940-horizontal-support-and-one-extra-shape-bound-suffice-for-the-full-closed-normal-tube.md). The [script](../scripts/r940_horizontally_convex_sections_with_the_exact_same_moving_oval_waist_and_one_intrinsic_chart.py) and [parameters](../computations/20261211-horizontal-support-and-the-entire-intrinsic-angular-map-on_the_analytic_oval.json) for run 48707818342 prescribe $H=1.424$, $P=1.08$, $L=2.257$, $R=.296$ and the moving waist with parameters $.323,.895,.0168$ and exponent $20$. Write $p_i$ for the quintic with $j$-jet $\delta_{ij}$ at zero for $0\le j\le2$ and zero through order two at one. Put $\ell=\pi/2$, $K_0=-1/4$, $y=1-u$, and use the waist support and radius $h_0,\rho_0$ with $\alpha_a=\rho_0/C,\alpha(0)=0$.

$$
\begin{split}
 h&=h_0p_0(u)+P\ell p_1(y)-K_0(H\ell)^2\rho_0 e^{-18u}p_2(u)+A,\\
 v&=p_0(y)+(H\ell p_1(u)-P\ell p_1(y))/L+D,\\
 \theta&=a-\ell t+(\alpha-a)p_0(u)+T,\\
 B(v)&=C p_0(v)-K_0 C L^2p_2(v)+L p_1(1-v)+Q(v).
\end{split}
$$

Free radial functions in $A,D,T,Q$ are quintic B-splines omitting the first and last three basis functions at clamped ends. Multiply by $\cos(2ja)$, $0\le j\le11$, in $A,D$, and by $\sin(2ja)$, $1\le j\le11$, in $T$. No angular factors in the shared $Q$. The last solution vector stores $Q$, then $(A,D,T)$ in radial-major order at each endpoint. Interpolate those two triples linearly in time. Only the derivatives of the longitude are needed in the solve. The quarter turn is applied to its value for material registration.

On 46,031 sites per clock the last output gives these finite tests, rounding the maxima up. The main constraints in the solve were on the two endpoints, with the three interpolates tested separately. Only the first radius column entry at $t=0$ is constrained by the initial diameter test.

| $t$ | relative strain | $R\|S\|$ | $R\,\mathrm{abs}(\tau)$ | sampled radius |
|---|---:|---:|---:|---:|
|0|.042298|.962140|.964027|1.477602|
|.25|.042229|.962317|.964002|1.479407|
|.5|.042166|.962494|.963977|1.481500|
|.75|.042105|.962672|.963953|1.483639|
|1|.042045|.966004|.963928|1.485797|

The sampled Jacobian and $\rho/\cos(\ell u)$ both exceed .22845. The target metric error remains large. Extending the two curvature and chart checks to **all** parameters would give a whole-surface reach statement by the offset equations.

SHA-256 of `sections-j.npz` in order:

- 77d38fd00eb8cd875b08afab504ec14b84b24b83830c1ec185c860b5cf6509b1
- c339c611d98f54dd99c31a773e195cca4cb3418eb16c76f0112e8fd71e053311
- 39fa3db64e6923a699c7c89189abdddec3c77e899de8decce456f501a196bc0f
