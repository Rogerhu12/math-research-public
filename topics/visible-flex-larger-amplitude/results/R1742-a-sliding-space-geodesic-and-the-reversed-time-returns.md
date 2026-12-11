# R1742. A sliding space geodesic with an exact two-sided ruling interval and reversed-time polar returns

In [R1738](R1738-independence-of-every-spatial-waist-longitude-jet.md) every further transverse order required independent time functions. Here the full continuum of rulings is inverted **before** the fitting region. There is a common strip of specified width included in every candidate. Both upper and lower returns use a single auxiliary film sampled at opposite times, with no moving relabelling in the gluing map.

## A change of tilt and a continuous estimate for all six real inputs

Use auxiliary time $-1\le t\le1$ and material angle $q$ of period $2\pi$. Put
$$
 a=A+(d-A)t^2,\qquad b=B+(P-B)t^2,\quad \phi=\pi t/2.
$$
At a waist label $u$ define $v=u+\phi$, $\psi=v-a\sin 2v$ and
$$
 \beta=\arg\left\langle\exp(i b\cos(2\psi))\right\rangle,\qquad
 \delta=b\cos(2\psi)-\beta,\qquad
 T=(i e^{i(\psi-\phi)}\cos\delta,\sin\delta).
$$
The angular mean is uniform in $u$. The phase correction makes the vertical mean zero and the horizontal tangent reverses over a half-turn. Use the zero-mean primitive $\Gamma$. There is a nonzero tilt measured in the **tangent angle**, including at the intermediate phases. The planar projection stays strictly convex.

Write $k=\partial_u\psi$, $c=\cos\delta$, $z=\sin\delta$, $D=\partial_\psi\delta$, $J=\partial_\psi^2\delta$, $Q=\sqrt{c^2+D^2}$. For the Frenet normal $N$ and binormal $E=T\times N$, the signed normal curvature and ratio of torsion to curvature are
$$
          n=kQ,\qquad \alpha=(cJ+zD^2)/Q^3+z/Q .
$$
This follows by differentiating the two unit tangent-angle directions as in [R1734](R1734-a-space-geodesic-changing-torsion-and-six-proper-half-turn-closures.md). In particular the torsion does not vanish identically. At $\psi=0,\pi/2$ one has $D=0$ and the term $J/c^2$ in $\alpha$ has opposite signs and magnitude at least $4|b|$, exceeding $|\tan\delta|$ since $|\delta|\le 2|b|\le .054$.

The full strip is
$$
             q=u+s\alpha(u),\qquad
             X_t(s,q)=\Gamma(u)+s(E(u)+\alpha(u)T(u)).
$$
As $E'=-\alpha nN$ it has $X_q=T,\ X_s=E$ and the exact common metric $dq^2+ds^2$. Its only nonzero absolute principal curvature is $n(1+\alpha^2)/(1+s\alpha')$. For $|s|\le r_0$ in the table below, in fact even for $|s|\le .12$, the following bounds hold.

* $k\in[.062,1.938]$, $|D|\le.054$, $|J|\le.108$, $|J_\psi|\le.216$, $.9985<Q<1.0015$. Therefore $|\alpha|<.164$ and $|Q_\psi|<.0088$. Differentiating the displayed quotient, using $|c_\psi|\le .054^2$ and $|z_\psi|\le.054$, gives $|\alpha_\psi|<.279$, hence $|\alpha'|<.541$. The denominator is above $.935$ and the absolute curvature below $2.14$. The ruling inversion stays regular even through every positive $s$ used by the transition cutoff below.
* For two labels at flat cylindrical distance $D_*\le\pi/2.14$, follow the straight shortest segment in the development. Project the chord onto its true midpoint tangent. Its projection is at least $2\sin(2.14D_*/2)/2.14$ by the curvature bound, whereas the difference of normal offsets of lengths at most $.30$ contributes at most $.60\sin(2.14D_*/2)$ in absolute value. For larger $D_*$ the shorter angular difference $d_*$ is above $1.44$ since the transverse difference is at most $.24$. Project the horizontal waist chord onto $i e^{iu_m}$ at the material midpoint. The same direct angle integral as in R1734 gives at least $2(\sin(d_*/2+.469)-\sin(.469))-.00146d_*>.87$. Transverse transport changes each horizontal endpoint by less than $.010$ because $E_z=c^2/Q$ and $|E_{\rm hor}|\le\sqrt{z^2+D^2/Q^2}<.077$. This proves simplicity and signed normal injectivity through $.30$ for the strip.

For completeness here are uniform size and stroke bounds. At $t=0,1$ and $u=0$ the horizontal positions are positive real. Removing the tilt changes each horizontal position by less than $.0023$ by the horizontal antiperiod and $\delta^2/2\le.001458$. The untilted positions use the R1734 Bessel series at parameters $A,-d$. For $.438\le w\le.469$ the alternating series gives $.945<J_0(w)<.953$, $w/2-w^3/16\le J_1(w)\le w/2$. The combined order-two pair at zero has magnitude at most $2(.235)^2/(2!\cdot15)<.0037$, while the absolute sum from orders $|j|\ge3$ is less than $.0011$ by $(.235)^j/j!$ at positive indices. The first pair gives an increase of at least $(4/3)(J_1(A)+J_1(d))>.569$. Hence the radius change is above $.546$ even after the constant, higher-order and tilt allowances. The equal-height opposite points at $0,\pi$ force material error above $.546$ against the full Euclidean group.

At every label the absolute sum from $|j|\ge2$ is less than $.016$ by the same factorial bound. Thus the initial horizontal radius on the strip is below $.953+.313+.016+.0023+.010$. The height on the waist is below $.054\pi/4$ in absolute value by the mean value bound on a function of period $\pi$ with zero average and derivative bounded by $.054$. The full initial diameter of the strip is below $2.62$. The two strip images are noncongruent. Indeed the equidistant locus from the two boundary circles in the intrinsic metric is precisely the waist. At the two times the maximum curvature of this space curve lies in the respective intervals $(1+2w)[.9985,1.0015]$ with $w=A,d$. Those intervals are disjoint in each row. This last argument uses the actual boundaries of the strip.

## A single film on both sides

Write $R(X,Y,Z)=(X,-Y,-Z)$. The even dependence of $a,b$ and the odd dependence of $\phi$ imply
$$
        X_t(s,q)=R X_{-t}(-s,-q).
$$
Indeed the waist tangents transform by $-R$, the normals by $R$, the binormals by $-R$ and the torsion ratio is unchanged at the corresponding points. The mean primal positions satisfy the identity. For a single auxiliary upper film $Y_t$ issued from the strip, use $Y_t(s,q)$ above it and $R Y_{-t}(-s,-q)$ below it, $0\le t\le1$. The first forms of both sides agree with their initial values exactly when the auxiliary upper one does throughout $[-1,1]$. The material transformation on the lower side is fixed. In particular no change of the angle origin is allowed when comparing the actual metrics.

The [source](../scripts/r1742-reversed-time-ruling-strip.py) uses the same half-turn tangent integral as R1734. For the upper return put $s=r_0+L x$ and take the parabolic disk of radius $r_*$, height $H_0+h t$, shape $C$ and azimuth $\omega t$ at $x=1$. Use clamped quintic splines in $x$ with the same pole jets as R1734. Before blending, the moving angles and mean height have harmonics of orders $2j$ in $q+\phi$ with $1\le j\le J$ and the constant slot, and free Chebyshev coefficients in $t$ through degree $T$. The log speed stays fixed in $q$ with the same angular cutoff. Initial clamped rows use zero log speed, the basic yaw $-a\sin(2(q+\phi))$, the uncorrected approximate tilt $b\cos(2(q+\phi))$ and the linear mean height. All clamped tilt and yaw transverse derivatives there vanish. The actual strip is applied afterwards.

|index|$A$|$d$|$B$|$P$|$r_0$|$\omega$|$r_*$|$H_0$|$C$|$L$|$N$|$J$|$T$|penalty|$h$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.440|.454|.014|.021|.080|0|.28|.79|1.05|1.34|13|5|6|.0009|.04|
|1|.463|.451|.021|.027|.110|-.04|.19|.88|.80|1.55|14|6|7|.002|-.04|
|2|.438|.462|.011|.024|.120|.075|.40|.90|.35|1.40|12|5|7|.008|.08|
|3|.456|.442|-.026|-.016|.060|.22|.31|.83|1.53|1.45|14|5|8|.030|-.11|
|4|.459|.450|.012|.010|.100|-.12|.36|.91|2.3|1.49|13|6|7|.00015|-.06|
|5|.449|.469|.024|.019|.040|.16|.225|.76|.71|1.68|15|7|8|.0015|.05|

For $0<x<.30$ take
$$
       \chi(x)=\exp\left[-(x/.115)^3 e^{-.021/x}/(1-x/.30)\right]
$$
with value one to the left and zero to the right. Blend all four scalar fields with weight $\chi$ on the exact ruling values and $1-\chi$ on the splines. At the inverted label $u$ the ruling fields are $0,\psi-\phi-q,\delta$ and $s\langle c^2/Q\rangle$. To verify the last formula differentiate the mean height. The mean of $E_z$ in $q$ has the additional weight $1+s\alpha'(u)$ whose linear part integrates to zero by parity in $v$. The zero-mean primitive has height mean zero at $s=0$. The horizontal envelope is centered by symmetry. The corrected tilt of the ruling is unchanged by the angular integral, since the tangent has zero vertical mean and positive cosine. Thus the continuum prescription retains the exact strip and every transverse jet at its outer edge.

Numerically use 4096 points per half-turn for the tilt mean, slope and a periodic cubic interpolant of $\alpha$. Apply six Newton steps for the inverse. Differentiate the implicit equation for both transverse derivatives and the angular derivative. For $s$ in the support of the correction, even $.120+.30(1.68)$ in the continuous formula leaves a strict denominator. The table of diagnostics below uses interpolated inverses.

## Six whole-surface tests

Use HIGHER_POWER equal to the index. Start the free layers by cubic interpolation at the Greville positions. The $N$ uniform quintic cells are sampled on $3N+1$ levels, $T+7$ times from $-1$ to $1$ and 64 nodes per half-turn. The three limited-memory BFGS stages use $310,760,1050$ iterations, regularization $.006,.001,.00006$, and factors $.08,1,1$ on the curvature penalty at $3.46$. The R1734 longitudinal and shear losses from the weighted time mean are supplemented by $2.4$ times the mean of the squared combined loss density without the time weights. Initial directional checks differ by less than $1.2\cdot10^{-11}$.

Audit on $4T+9$ times, $7N+1$ return levels plus eight extra levels for the exact strip and 256 nodes per half-turn. Use the R1734 normalization against auxiliary time **zero**, including for negative times. The terminal maximum covers both signs of unit time. The cap disks are rigid motions, with zero errors there. Diameter samples use 83 transverse levels, 11 cap radii, 128 angles and both sides at zero. The mark uses opposite waist labels, the focal ratio the reciprocal of sampled peak absolute curvature times sampled initial diameter. Height is the upper auxiliary side minimum off the spatial waist. The tilt check concerns only free harmonic layers.

|row|max $E$|max $F$|max $G$|terminal worst|curvature|min det|min $\lvert M\rvert$|min height|$D_0$|mark|ratio|focal|free tilt|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.12029782695874762|0.06050095943240496|1.909412657844343e-15|0.048860079971601175|15.813363340950037|0.07839999999999993|0.28000000000000014|-3.5338564556517196e-05|2.8110955027928664|0.585815932951739|0.20839417670787844|0.022495733057383865|0.2373379027409744|
|1|0.10674890111578585|0.06028820631063314|2.0121623284040684e-15|0.05575920330499588|9.510309088836987|0.03610000000000005|0.18999999999999997|0.0008315210895475187|2.9039202983131522|0.5977191710669114|0.20583180998945402|0.03620934556878761|0.4927150969858495|
|2|0.14928398279241217|0.13069229147844705|1.8158237579985417e-15|0.13054133533192852|31.706891640077433|0.09522898973136751|0.4000000000000001|0.0035478108585920536|3.0275260550222014|0.5919331265242684|0.19551710398737682|0.010417378459648453|0.8223822172455526|
|3|12.207906513291313|3.038675107213119|1.7860947397793885e-15|12.207906513291313|14571.959171214598|2.5649629177200775e-05|0.30999999999999994|-0.00491763617338385|3.0692989089510725|0.5883628421361811|0.19169291085346035|2.235851056770652e-05|1.0792154073228588|
|4|0.14698818263426308|0.08301374193016402|1.8543385581558017e-15|0.0795996318594168|96.80131419078182|0.05409662511673735|0.36000000000000004|0.006773414010260517|2.768702685929226|0.5939497796696691|0.2145227736759785|0.0037311475570275037|0.9597934722170035|
|5|0.3074491306084109|0.2139820347728113|2.0700308598761907e-15|0.12041152695367058|141.57435183027488|0.014442376624742657|0.22500000000000006|-0.006478540571101352|3.0236556796107923|0.6021118391636647|0.19913373180148908|0.0023360551093031417|0.8077391810528994|

The first two numerical columns below are maximum metric error and maximum absolute principal curvature on the whole sampled central strip. The next is the smallest inversion denominator including the cutoff region. Each subsequent triple records auxiliary time, return coordinate $x$ and material angle $q$ for a peak. Across 33 auxiliary phases and 512 angular nodes the symmetry weld errors through the second jet were below $3\cdot10^{-15}$ and the waist Gauss residual was below $3\cdot10^{-14}$.

|row|belt error|belt curvature|min denominator|$t_E$|$x_E$|$q_E$|$t_F$|$x_F$|$q_F$|$t_\kappa$|$x_\kappa$|$q_\kappa$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|4.0610310253486055e-14|1.9154346204699126|0.9021597202448814|-0.3125|0.26373626373626374|2.061670178918302|-0.4375|0.27472527472527475|1.7916895602504288|-0.5625|0.14285714285714288|1.5830681730979816|
|1|8.377326610187193e-14|1.935956409042964|0.8510409416771854|0.38888888888888884|0.1530612244897959|0.8713010875190442|0.2777777777777777|0.19387755102040816|0.9203884727313847|-0.16666666666666674|0.13265306122448978|0.9940195505498954|
|2|5.503193387101925e-14|1.9381928884952306|0.8732605985692042|-0.6111111111111112|0.2857142857142857|2.9084275738311756|-0.9444444444444444|0.5119047619047619|2.356194490192345|0.33333333333333326|0.11904761904761904|2.9820586516496865|
|3|7.753520048225942e-14|1.9216996385163885|0.875839983420357|1.0|0.9387755102040816|1.9266798695843652|1.0|0.9387755102040816|1.9144080232812801|-1.0|0.9387755102040816|1.4848934026733007|
|4|2.1764708091343017e-14|1.9209066532021546|0.9360357154015457|-0.2777777777777778|0.13186813186813187|2.012582793705961|0.2777777777777777|0.23076923076923078|0.944932165337555|0.9444444444444444|0.5054945054945056|1.3499030933393643|
|5|5.169129013715691e-14|1.9424889792299669|0.875376388209245|0.9500000000000002|0.5714285714285715|0.09817477042468103|0.9500000000000002|0.8095238095238096|1.7426021750380885|1.0|0.44761904761904764|1.423534171157875|

[Six original jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48696876760) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3, CPU PyTorch 2.7.1 and one thread for torch and BLAS. Untracked ruling-slide.npz holds the selector, coefficients, knots, history, audited errors, curvature, determinant, height, mean modulus, diameter, mark, peak locations, strip checks, 128 versus 512 angular changes, waist tests and tilt bound.

|index|job|stage evaluation counts|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149686226374|323/790/1093|22041|1bf719933060f05486e1adabd181c843f68c62286bdcdbc1b27b966b58b1c2f5|
|1|149686226699|320/790/1083|29405|caf6d78f231aecbfa199444662965fa040f66d9c4ec88bc2be11e33ee02d92e4|
|2|149686226653|319/792/1083|23422|72ed78a8e803dcfec6859acacb9546023ca4c325c89d96c73990cd0eee227d95|
|3|149686226716|319/802/1113|28518|49bc76779bc0da5a0b24d95e6f8a234d2bffab3f97ba44b2549e0471eff548c5|
|4|149686226690|322/787/1081|27917|a123a9b2e0cba2084f62b1389d88d0b82c3b9530763913ebcc44564344ed202d|
|5|149686226679|321/786/1095|38684|2a37d28c8593f20706106c2a40bcecb21f76bfe36de52d12fafa12c756f2aab4|

On inputs 0, 1 and 2 the maximum curvature occurs within the cutoff interval. On 3 the sampled global minimum determinant falls below $.000026$ and the curvature becomes enormous near the other end. The smallest maximum longitudinal error is between $.1067$ and $.1068$ on input 1. No closed film passes and the exact strip estimates cannot be transferred to the respective full surfaces.
