# R494. Quantitative transfer of the R489 geometry to the phase-corrected 96-mode scalar

## The two inputs and the conclusion

Let $v_c$ be the balanced scalar of the final physical refit. The [reproducer](../notes/2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs) determines its 7232 radial times, 96 Möbius angular modes, dyadic acceleration jets at the times, two integrations and the central two-moment correction. The state and clock SHA-256 values are `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` and `86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8`. The physical metric parameters are the binary64 numbers $\eta=4.061398403453756\cdot10^{-6}$ and $\lambda=6.581255954053919\cdot10^{-7}$. The scalar multiplier in its finite generating equations is separate. Write $r_c=\sqrt{2v_c}$ and use $(\bar v,\bar r)$ for the 848-node reference of [R489](R489-a-full-image-displacement-and-reach-tube-on-the-actual-threefold-scalar-reference.md). The strict whole-annulus bounds are given in the table below. They compare mathematical fields on common material coordinates. They do not rely on interpreting an approximate immersion as a closed surface.

The directed program checked all 7,289 common radial intervals. The following strictly rounded upper bounds include every angular harmonic in the common dyadic clock. The separate exact polar clock correction is given below.

| Quantity | Upper bound |
| --- | ---: |
| $|v_c-\bar v|$ | $.000014254$ |
| $|(v_c-\bar v)_T|/w_c$ | $.000096762$ |
| $|(v_c-\bar v)_\theta|/w_c$ | $.000013190$ |
| $|r_c-\bar r|$ | $.000007623$ |
| $|(r_c-\bar r)_T|/w_c$ | $.000049346$ |
| $|(r_c-\bar r)_\theta|/w_c$ | $.000011652$ |
| $\|\operatorname{Hess}_{g_c}v_c-\operatorname{Hess}_{g_*}\bar v\|_{\rm op}$ | $.014748$ |

The Hessians use their respective orthonormal material frames. The two log-radius and slope costs are respectively below $.000005670$ and $.000061756$. [Complete transfer checker](../notes/2026-12-06-e68bc6c3-amplitude-R489-C4-directed-geometry-transfer.mjs) · [Same-field run 47659093298](../notes/2026-12-06-e68bc6c3-amplitude-R489-C4-directed-geometry-receipt.json)

**Remaining solution neighborhood.** Suppose a genuine closed, reflection-symmetric threefold solution has the R489 center and polar normalization, $|\log(w/w_c)|\le10^{-5}$, and on the entire annulus
$
 |v-v_c|\le 2.5\cdot10^{-5},\qquad |\partial_i(v-v_c)|\le2.5\cdot10^{-5}w_c\quad(i=T,\theta),
 \qquad \|\operatorname{Hess}_{g}v-\operatorname{Hess}_{g_c}v_c\|_{\rm op}\le .23 .
$
Assume at the two ends the genuine regular cap charts below, with their full values and outgoing derivatives matched. Then the whole image has $D<4.212$ and its indicated rigid phase rotation has Hausdorff displacement $>.21080102>.05D$. The unmarked surface is embedded and has reach $\ge1/7.5>.03D$.

Here are the unused margins. Both $r_c$ and $r$ exceed $1.0839$, by the minimum $\bar r>1.08406831$ and the scalar perturbation. With $d=2.5\cdot10^{-5}$, $|r-r_c|<.94d$. Also $|(r_c)_i|/w_c<1.0002$ by $|\bar r_i|\le w_*$ and the table. The identity $v_i=r r_i$ gives $|\partial_i(r-r_c)|/w<1.82d$. After multiplying the tabulated derivative bounds by $e^{10^{-5}}$, all three radius prices are strictly below $.0001$, including the clock expense below. The metric ratio stays within $.000016$ of one. The Hessian price stays below $.245$. These verify the annular hypotheses of R489. The fixed-open-grip construction and noncongruence of a marked family additionally require the matching to survive the polar insertions.

## Exact common coordinates

R489 defines dyadic knots $T_i$. Use the physical coordinate $t=T+S_0$ with $S_0$ the binary64 value $4.631767316312726$. The checker adds $S_0$ to every old $T_i$ in 128-bit fixed point. The first and last times agree exactly with the new annulus. All old and new interior knots, along with the two central correction endpoints, enter the common partition. Thus each restricted transported acceleration has one polynomial expression on every common open interval. No correspondence of ordinal node numbers is used.

For the exact R487 cutoff clock, $S=\operatorname{arcosh}(e^4/h)-\operatorname{arcosh}(1/h)$, $h=.998$. The [clock checker](../notes/2026-12-06-e68bc6c3-amplitude-R489-polar-height-clock-shift.mjs) encloses the positive expression
$$
e^S=\frac{e^4+\sqrt{e^8-h^2}}{1+\sqrt{1-h^2}}
$$
between $e^{S_0-2\cdot10^{-15}}$ and $e^{S_0+2\cdot10^{-15}}$. Even for a displacement $|\delta|\le10^{-12}$ the complete reference changes by less than $2.531\cdot10^{-12}$ in $v$, $1.235\cdot10^{-11}w_*$ in $v_T$, $1.283\cdot10^{-12}w_*$ in $v_\theta$, and respectively $3.271\cdot10^{-10}w_*^2$, $5.319\cdot10^{-12}w_*^2$, $1.673\cdot10^{-11}w_*^2$ in $v_{TT},v_{T\theta},v_{\theta\theta}$. To obtain these bounds it differentiates the original quintic Bernstein controls through order three, sums the exact $3j$ angular derivative factors and multiplies by the displacement. The resulting change of $u_*$ is below $3.0\cdot10^{-14}$ for the actual clock displacement by the same baseline curvature bound $14.921$; the change in $\log w_*$ is below $2.1\cdot10^{-15}$. A budget of $10^{-8}$ covers the induced changes in all tabulated radius and Hessian prices. The reference is globally $C^2$, so the same integral bound applies across each interior knot. Endpoint extrapolation by this distance costs at most $(1+2|\delta|/h_i)^5<1.000001$ in the basis norm as every $h_i>.00004$. [Clock receipt](../notes/2026-12-06-e68bc6c3-amplitude-R489-polar-height-clock-shift-receipt.json)

## Exact treatment of the complete angular series

Let $a$ be the exact binary64 warp $.43$ and $z=e^{iy}$. The material circle variable is $e^{3i\theta}=(z+a)/(1+az)$. For every one of the 129 original physical cosine harmonics, expand the $n$th power of this disk automorphism in $z$. Its coefficients are real and nonnegative powers suffice. The new scalar is already a finite cosine polynomial in $y$. To find every coefficient through $M=448$ of the original reference use
$$
c_{n,j}=c_{n-1,j-1}+a(c_{n-1,j}-c_{n,j-1}).
$$
The recurrence uses 128 fractional binary places. Each accumulated coefficient identity has residual at most $2^{-128}$. The triangular inverse for $1+az$ on $\ell^2$ has norm at most $(1-a)^{-1}<2$, and multiplication by a disk automorphism has norm one on the unit circle. Compression to nonnegative powers through $M$ is contractive. The errors in the input matrix therefore accumulate by at most $2n\sqrt{M+1}\,2^{-128}$ in Euclidean norm. The checker uses the larger $4\cdot128\lceil\sqrt{M+1}\rceil2^{-128}$ uniformly. Initial coefficients are recovered as the unique scaled archive integers before this projection.

On $|z|=3/2$, $|(z+a)/(1+az)|\le C=(3/2-a)/(1-3a/2)$. For $n\le128$, the omitted coefficients are bounded individually by $C^{128}(3/2)^{-j}$. Geometric series and its first two moments bound every omitted zeroth, first and second angular derivative. The three factors multiplying the corresponding old physical norm are $5.547\cdot10^{-18}$, $2.502\cdot10^{-15}$ and $1.129\cdot10^{-12}$. These tails are included on every common panel for value, velocity and acceleration. The physical angular derivative is $J(y)\partial_y$, with $|J|<7.527$, $|J_y|<3.166$.

## Integration, metric and local radius prices

For the old scalar the six value controls are obtained exactly from the two endpoint value, derivative and second derivative vectors. Its acceleration is a cubic; its two interior controls are $20(B_3-2B_2+B_1)/h^2$ and $20(B_4-2B_3+B_2)/h^2$, with the endpoint controls given by the two stored accelerations. Elevating twice gives degree five. The new scalar's acceleration controls follow from its endpoint jets. These controls, their restrictions, and integration reuse the [paired-field primitives](../notes/2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs). On each common interval de Casteljau first restricts the two sets of controls to the **identical dyadic endpoints**. Integrating their difference from the actual southern initial values gives degree-six derivative and degree-seven value controls, each starting at the prior true endpoint. A separate integration of the new field gives the two central acceleration coefficients. On the correction interval each basis is bounded by $1/64$. Their subsequent primitives are bounded for the remaining material length. This adds the entire central correction. All fixed-point arithmetic is outward, and the exact dyadic clocks themselves have no endpoint alignment uncertainty.

On every common interval the old minimum is obtained from its value Bernstein controls, subtracting the entire nonconstant harmonic norm and omitted tail. If $d_v$ bounds the complete local scalar difference, this gives local positive lower radii $r_*,r_c$ and the radial error $d_r=2d_v/(r_*+r_c)$. The R489 support estimate implies $|\partial_i\bar r|\le w_*$. For $i=T,\theta$ the corresponding local derivative error divided by $w$ is at most
$$
\frac{ d_i/w+(w_*/w)d_r}{r_c},
$$
where $d_i$ bounds the whole scalar derivative difference on this same interval. This use of local prices matters because the largest meridional scalar derivative error occurs at radii near two.

The log-radius discrepancy is at most $1.234|\eta|+|\lambda|$. The slope discrepancy is at most $13.261|\eta|+12|\lambda|$; for the phase bump of halfwidth $b>.71$ this follows from $|h'|\le(2/b)\max_{u\ge1}u^2e^{1-u}<12$. The original support and shape computations of R489 give $|\nabla_{g_*}\bar v|<2.104$ and $\|\operatorname{Hess}_{g_*}\bar v\|<17$. Hence the connection and frame-normalization terms in the Hessian comparison cost at most
$$
17\,|w_*^2/w^2-1|+2.104\,|u-u_*|w_*/w^2 .
$$
The remaining difference uses the exact three coordinate second derivatives and the first derivative connection terms, all divided by $w^2$. A symmetric matrix with diagonal entries bounded in magnitude by $A,C$ and mixed entry by $B$ has operator norm at most $\max(A,C)+B$.

## Both polar regions

For every actual solution in the resulting R489 neighborhood, on the entire southern positive region through its first turn $X_z-O_z<-.95127653$, and on the entire northern positive region through its second turn $X_z-O_z>.48655035$. Take the axis oriented toward the northern pole. For either cap, a material meridian costs spherical angle at most $.01834/1.96$ inside the cutoff and at most $\int w/r\,dT$ outside it, since $r^2n^*g_{\mathbb S^2}=g-dr^2$ for $n=(X-O)/r$. The complete original harmonic bounds on 227 southern and 254 northern panels give angular upper bounds $.845513433$ and $1.279123302$, with lower radii $1.43406923$ and $1.69305311$. The lower bound $1-t^2/2+t^4/24-t^6/720$ for $\cos t$ gives the claims. [Axial proof and source](../notes/2026-12-06-e68bc6c3-amplitude-R489-polar-height.md)

The same run independently priced the complete physical Dirichlet trace at both ends. With $n=3j$, set $B=\sum_{j\ge1}1.01^j n(n-.9997)|v_j|$. Then $B_S<8.316948\cdot10^{-7}$ and $B_N<1.763767\cdot10^{-8}$. The two physical means lie in $(2.211876217925568,2.211876217925588)$. Each enclosure includes the full physical series beyond order 560. [Physical trace checker](../notes/2026-12-06-e68bc6c3-R487-low-port-complete-trace.mjs)

To see the full true cap neighborhood directly, allow the same polar germs and an added physical weighted trace cost $4\cdot10^{-8}$ per end. At the south $w=e^{-4}>.0183$ and $\rho=.998w>.01826$. The northern formulas of [R478](R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md) give $.0067<x<.0068$ and $\rho=x\sqrt{.835-.3975x^2}>.91x$. The northern join radius $W_N$ lies between $.27$ and $2.312$. For its lower bound, $u_*(0)=\sqrt{1-.998^2}>.063$. The [baseline curvature range](../notes/2026-12-06-e68bc6c3-amplitude-two-control-conformal-turning-certificate.mjs), invoked with `--base-k-range`, gives $|u_*'|<14.921$ up to the first turn. Combining the slope discrepancy with the first upper time $.039752$ gives $u>-.535$ there. The perturbed $u$ then increases to the second turn before time $1.600$; after this it decreases to $-.75$ at the northern join before time $2.138$. This gives $W_N>\exp(-.535\cdot1.600-.751\cdot.540)>.27$, since the second turning time exceeds $1.5990$. Its upper bound follows from R489's $W_*<2.31$ and the log-radius allowance. These estimates apply first to the specified two-control metric. A further $10^{-5}$ change in the log-radius at the join preserves both stated bounds. The two polar meridian lengths are at most $\arcsin(.998e^{-4})/.998<.01834$ and $2.312\cdot.0068/.9997<.0158$.

Set the signed mean support $d_0$ on the negative branch, $2.08\le |d_0|\le2.12$. At either cut $w/|d_0|<.02$. The full input norm in [R484](R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md) is bounded by $(B+4\cdot10^{-8})/(w\rho |d_0|)$, since $n(n-u)\le n(n-.9997)$. The southern bound is $<.00126$ and the northern bound is $<.00254$. Both fit the full $.00296745$ chart. For the prescribed physical nonconstant trace, the actual recovered mean obeys $1\le 2\langle v\rangle/d_0^2<1.001604$ and is strictly monotone in $|d_0|$. Its values at $2.08$ and $2.12$ therefore bracket both physical means even after the allowed $2.5\cdot10^{-5}$ scalar perturbation. The entire physical trace, including its mean, determines a genuine regular cap at either end.

The polar graph has $|a|+|b|\le .007$ throughout R478 and $0<c\le1$. The two row sums of $(w/\rho)\mathrm{II}$ are bounded by $(1+.007^2)/(1-.007)+.007$ and $1+.014$. Hence $|\kappa_i|<1.02\rho/w$ up to the poles, $<1.02$ in the south and $<1.02\sqrt{.835}/.27<3.46$ in the north. This verifies the polar shape requirement for the genuine chart solutions. Matching their two outgoing derivatives to an exact annular solution is an additional boundary equation.

For the unperturbed **specific physical cut values of this final scalar**, the sharper [two-cap calculation](../notes/2026-12-06-e68bc6c3-R487-low-schur-final-cap-energy.md) bounds the complete normalized Dirichlet traces by $.001181174$ and $.000139510$. The recovered $|d_0|$ are in $[2.10317548,2.10317550]$ and $[2.10326932,2.10326933]$. On the full corresponding true caps $\|\mathrm{II}\|<1.000502$ and $<.634689$, respectively. The larger neighborhoods above allow an additional physical trace of weighted norm $4\cdot10^{-8}$ at either end.

The selected scalar is a rigorously enclosed finite trial. A zero of the complete nonlinear equation, persistence of that zero after inserting both open grips, and realization of the final marked isometric family remain to be shown.
