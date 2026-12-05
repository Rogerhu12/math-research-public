# The actual flat hard endpoints and what a foot-return obstruction would require

Astra-exact-e68bc6c3-20261206. **Proved below for the original frozen seven-angle waist:** the flattened edge has an explicit nonzero exponentially small leading term, and its angular real-analytic singularities consist of exactly six specified labels per half-period. **Numerical only:** a two-foot calculation suggests a nonzero separation at the frozen metric. **Open:** whether complete physical matching forces any permutation of these labels.

## Original endpoint in the true input

Use the normalized Schwarz–Christoffel triangle of [R383, §3](../results/R383-a-closed-triangular-reference-and-genuine-finite-circular-waists.md), the compact exponential mollifier and the analytic seven-angle clock of [the original frozen donor](2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.md). Write $u$ for the raw angle, $\delta=.022$, $v=\pi/6$, and $e=v-\delta$. The singular corners of the raw triangle occur at $v,\pi/2,5\pi/6$ modulo $\pi$. Its value $f_0$ equals its maximum $f_p$ just to the left of $v$. On the right its derivative is the signed real projection of the Schwarz–Christoffel boundary tangent. The factor $(1-z^3)^{-2/3}$ has a nonzero leading coefficient times $(u-v)^{-2/3}$, and the adjacent nonconstant edge has nonzero horizontal projection. The other analytic factors give
$$
 f_p-f_0(v+w)=c w^{1/3}(1+O(w)),\qquad
 -f_0'(v+w)=(c/3)w^{-2/3}(1+O(w)),\quad c>0 .
$$
A fixed normalization changes $c$ by a positive factor.

For the exact even kernel $k_\delta(t)=Z_\delta^{-1}\exp[-1/(1-(t/\delta)^2)]$ on $|t|<\delta$, zero elsewhere, one has $k_\delta(-\delta+u)=k_0e^{-\delta/(2u)}(1+O(u))$ with $k_0=Z_\delta^{-1}e^{-1/4}>0$. Let $f=k_\delta*f_0$. For small $h>0$ its deficit from the plateau at $e+h$ is exactly
$$
 \int_0^h k_\delta(-\delta+u)\,[f_p-f_0(v+h-u)]\,du .
$$
Let $\gamma=\delta/2$. After factoring $e^{-\gamma/h}$ and setting $h-u=h^2w$, the residual exponential is $\exp[-\gamma w/(1-hw)]$ for $0\le w<1/h$. It is bounded by $e^{-\gamma w}$ and tends to that value at each fixed $w$. Dominated convergence, using $w^{1/3}$ and $w^{-2/3}$ respectively, gives
$$
 \begin{aligned}
 f_p-f(e+h)&\sim A h^{8/3}e^{-\gamma/h},\\
 -f'(e+h)&\sim A\gamma h^{2/3}e^{-\gamma/h},
 \qquad A=k_0c\,\Gamma(4/3)\gamma^{-4/3}>0 .
 \end{aligned}
$$
Differentiation of the integral is allowed since the deficit at $w=0$ vanishes and $w^{-2/3}$ is locally integrable. The functions on the left are identically zero on the plateau side.

Let $\phi=\psi(u)$ be the actual seven-angle normal-angle clock and $\theta=\Theta(\phi)=\int_0^\phi\rho(z)\,dz$ the physical waist arclength. Off the constant $p=1.15$, the true radius $\rho(\psi(u))$ is an affine function of the normalized $f(u)$ with strictly positive slope. For $s=\Theta(\psi(e+h))-\Theta(\psi(e))$, smoothness gives $s=a h+b h^2+O(h^3)$ with $a=p\psi'(e)>0$. Replacing $h$ by $s$ changes the exponential to a nonzero constant times $e^{-\gamma a/s}(1+O(s))$. Thus the physical radius deficit and its derivative have positive leading constants multiplying $s^{8/3}e^{-\gamma a/s}$ and $s^{2/3}e^{-\gamma a/s}$, respectively. The other hard end is obtained by reflection, orienting the outgoing variable toward the nonconstant side.

These profiles are flat, smooth and genuinely nonanalytic. They cannot be Gevrey of any order $1<\sigma<2$ on a two-sided neighborhood: a one-sided flat function with derivative bounds $C^{n+1}(n!)^\sigma$ has absolute value at distance $s$ at most $C^{n+1}(n!)^{\sigma-1}s^n$ by Taylor's theorem. Choosing $n$ of order $(1/(2Cs))^{1/(\sigma-1)}$ bounds this by $C'e^{-c's^{-1/(\sigma-1)}}$, contrary to the displayed positive asymptotic. For comparison the raw mollifier itself is Gevrey two: near an endpoint use the analytic factor times $e^{-\gamma/u}$ and Cauchy on a complex disk of radius $u/2$, then optimize $u^{-n}e^{-c/u}$ in $u$. This gives $C^{n+1}(n!)^2$ and persists under convolution with bounded $f_0$. The endpoint calculations use the compact exponential kernel of this donor; the other kernel examples of R383 have different regularity.

## Where the analytic singularities can lie

In raw angle the analytic singular support of $f$ is contained in
$$
 S_{\rm can}=\{v_j-\delta,v_j+\delta: v_j=\pi/6,\pi/2,5\pi/6\}\pmod\pi .
$$
For an elementary proof fix $x_0$ outside this finite set. In the convolution integral over $t$, each raw corner of $f_0(t)$ is then separated from the real singularities of $k_\delta(x_0-t)$. Take disjoint fixed neighborhoods of the raw corners with boundaries avoiding both singular sets. On them the kernel is uniformly analytic as a function of $x$ near $x_0$, so integration against the bounded $f_0$ is analytic. On each complementary interval $f_0$ is analytic on a neighborhood of the closure. Substitute $z=x-t$. On a fixed slightly smaller interval containing all singular kernel points there, $f_0(x-z)$ is uniformly analytic in $x$, and a fixed-integral argument applies. The small moving strips at the ends have analytic integrands and analytic bounds since the cuts avoid both singular sets. Periodic coordinate patches give precisely the claimed inclusion.

All six candidates are in fact genuine analytic singularities. At a vertex $v_j$, each nonconstant raw side is the real analytic branch $c_0+c_1 w^{1/3}(1+O(w))$ in its *positive distance* $w$ from that vertex, with real $c_1\ne0$ and a holomorphic factor $1+O(w)$. This is the same Schwarz–Christoffel derivative computation as at the hard edge: on a triangle edge the projected speed either vanishes identically or is a nonzero real multiple of the edge speed; the latter is a real analytic nonvanishing factor times $w^{-2/3}$. At the minimum both adjacent sides are nonconstant.

Consider the candidate $x_0=v_j+\delta$. On a real interval immediately to its right the convolution sees only the right raw side across the whole kernel window; the next vertex is farther away than $2\delta$. If that side is constant, the smoothed function has an exact plateau on this interval and is nonconstant just to its left by the nonconstant adjacent edge and positivity of the kernel. If the right side is nonconstant, take its analytic continuation $g_+(v_j+w)$ from positive $w$ through the upper half-plane. On a small interval to either side of $x_0$ approached from above,
$
 G(z)=\int_{-\delta}^{\delta} k_\delta(t)g_+(z-t)\,dt
$
is holomorphic for $\operatorname{Im}z>0$ and represents the analytic continuation of the actual convolution from the real interval on the right. The fractional branch is bounded near $w=0$ and the positive segment away from it has a complex neighborhood, so the integral is holomorphic and has continuous upper boundary values there by dominated convergence. At $z=x_0-h+i0$, the only nonreal integration segment is $\delta-h<t<\delta$. On this segment $w<0$ and the imaginary part of the continued raw branch is $c_1\sin(\pi/3)|w|^{1/3}(1+O(|w|))$. Its sign is strict for all small $h>0$. The same endpoint integral above gives a nonzero imaginary boundary value asymptotic to a nonzero constant times $h^{8/3}e^{-\gamma/h}$. If the actual real convolution were analytic at $x_0$, its holomorphic extension would coincide with $G$ in the upper half-neighborhood by continuation from the right and would have *real* boundary values on both sides. This is impossible. Reflection in the raw variable, using kernel evenness, proves the same claim at $v_j-\delta$. The nonconstant branch argument uses only its complex continuation; it does not identify that continuation with the actual raw function beyond the corner.

The clock $\psi$ is an analytic diffeomorphism. The subsequent physical clock $\Theta$ preserves the actual analytic locus of the radius in the following sense. If $\rho(\phi)$ is analytic at a point, its integral and the local inverse of that integral are analytic. Conversely if $\rho_{\rm mat}(\theta)=\rho(\Theta^{-1}(\theta))$ is analytic near $\Theta(\phi_0)$, then $\Theta'=\rho_{\rm mat}\circ\Theta$ with positive right side gives an analytic $\Theta$ there, explicitly by inverting an analytic integral of $1/\rho_{\rm mat}$. Its derivative $\rho$ is then analytic at $\phi_0$. Hence the actual physical analytic singular set is exactly $S=\Theta\psi(S_{\rm can})$. The plateau endpoint proof would by itself already suffice for a necessary-set test. The full six-point assertion also permits choosing the label with the clearest location separation.

## Conditional return test and the missing implication

Let $L_+,L_-$ be the two actual backward waist feet of [R402](../results/R402-genuine-symmetric-three-cycle-on-the-guarded-negative-family.md). Suppose it were proved that each of the initial singularities of the frozen angular-rotation variation produces a nonzero local defect in the positive admissible Cauchy relation whenever only one of the two feet is in $S$, and that this applies to each leg. Full matching would force $L_+^{-1}(S)=L_-^{-1}(S)$ and therefore $F(S)=S$ for $F=L_+\circ L_-^{-1}$. Thus one verified hard endpoint $x\in S$ with $F(x)\notin\Theta\psi(S_{\rm can})$ would disprove a match for the class of metrics satisfying those propagation and positive-admissibility assertions.

There is a genuine common Jacobi state on which one could seek the implication. If a smooth matched radial disk exists, rotate *its own* material tensor. Its entries at $(y,\theta)$ become its entries at $(y,\theta+t)$; differentiation gives $(\partial_\theta B,\partial_\theta C)$ on both sides. This is a true variation without having to solve a whole nonlinear perturbation problem at another unknown disk. The reflected axes rotate with the family; $Q_*'$ is odd, so the even-input version of R418 cannot simply be cited for this direction. Existence here follows from the rotation and the smooth true rows themselves. The local differentiated physical equations have the form used in [R420](../results/R420-positive-airy-calderon-symbol-on-the-genuine-physical-jacobi-space.md). Their coefficients are those of the hypothetical matched solution.

The required nonzero one-foot defect has not been proved. In particular the ordinary smooth wavefront set of the original waist data is empty. The finite-regularity incoming result [R398](../results/R398-true-fractional-incoming-front-and-simple-root-height-operator.md) concerns a different input and a strict clean pre-root section. Neither it nor the positive [R421](../results/R421-cross-axis-parametrix-for-the-true-positive-mixed-response.md) remainder bounds track a flat exponential germ past the true root with the actual angular coefficients. Arbitrarily many Sobolev smoothing estimates, without growth control in their constants, do not exclude producing such a germ: a rank-one operator $v\mapsto\langle v,\chi\rangle h$ with smooth $\chi,h$ has all those smoothing bounds even when $h$ has exactly the one-sided flat profile above. This illustrates the logical gap and does not identify that operator with the disk map. Possible angular re-emission of a defect already in the coefficients and cancellation with other branches need real estimates. Excluding all smooth choices of positive radial metric would require a result uniform in scope over those choices, or a common local necessary law proved separately at every candidate.

The [guarded three-cycle](../results/R409-narrow-three-cycle-and-strict-normal-angle-derivative-gap.md) and [three finite folds](../results/R404-three-fractional-fronts-on-their-own-genuine-orbit.md) place three different prescribed finite-order fronts on their own orbit. Their modifications preserve a neighborhood of the original hard circular arc. Consequently a true obstruction from its two flat endpoints, if established, would need to be tested on the guarded member's own actual foot map as well. The period of the three added points does not give a period for the original hard endpoints. The existing pre-root crossing of the outgoing circular sector [R401](../results/R401-root-jet-preserving-negative-family-and-common-three-orbit-geometry.md) also precludes inferring an obstruction from a whole surviving circular patch.


## Sampled location of the frozen returns

The [diagnostic](2026-12-06-e68bc6c3-hard-end-foot-test.mjs) uses the pinned seven-angle negative solver, its physical waist arclength and both full-circle labels. It interpolates the six auxiliary angles on the source's 8192-point arclength table and evaluates its two-foot return. The distances below are from the returned label to the nearest of *all six* candidate material labels modulo $\pi$.

| Negative angular nodes and radial steps | Distance for $\pi/6-\delta$ | Distance for $5\pi/6+\delta$ |
|---|---:|---:|
| 1024, 900 | .00086249436 | .00131142684 |
| 2048, 2000 | .00086511589 | .00131198657 |

At the finer resolution the first returned material label was $1.55454562292$, nearest to $1.55541073882$; the reflected hard endpoint returned to $.64587064339$, nearest to $.64718262996$. These are sampled results. At the confirmed singular input $\pi/2-\delta$, the nearest separations were $.00678188202$ and $.00678090485$ on the two grids. Both resolutions use the same waist arclength table, interpolation and finite negative solver, so their agreement does not enclose the true return. Pinning a geometric return gap would only settle this finite location test, conditional on the still missing microlocal implication above.

The source SHA-256 is 6deeb3493fb49e0a2128a631ca56b6f0334e3a5ab852775981304ae0d773d3b5. The two V8 computation rows in the script's JSON-lines format, in the displayed grid order with the trailing newline, have SHA-256 c6a128760cbdcbd903518e802ab8261769304298faea80bd10b5e26501c25c10.
