# Closing a thick two-port radial reference with a prescribed central profile

Let a smooth radial graph occupy the disk $0\le s\le R$, with outer planar height zero, a flat collar at its boundary, upward normal, and height between $-h$ and zero. Set $\nu=w/\sqrt{1+w^2}$ for its radial slope $w$. Assume $|\nu'|<1/\rho$, $|\nu/s|<1/\rho$ and a regular axis. For any $H>h$ and $\eta>0$, this graph can form the top of a smooth embedded sphere with
$$
 \mathrm{reach}\ge\rho,\qquad D\le2\rho+\sqrt{4(R+\eta)^2+H^2}.
$$
The graph itself and both of its actual flat ports are unchanged. In particular $8\rho>\sqrt{4R^2+h^2}$ suffices for a completion with $\mathrm{reach}>D/10$.

Construct a convex smooth solid of revolution $K$, of axial height $H$, with top and bottom flat faces of radius $R$, and maximum radius below $R+\eta$. In a meridian section start at the top rim with horizontal tangent, turn smoothly through $\pi/2$ into a vertical side on arclength less than $\min(\eta,H/4)$, continue vertically, and reflect the turn at the bottom. A nonnegative smooth turning rate of integral $\pi/2$, flat at both ends and positive in the interior of the turn, gives the required convex profile. Place its top face at height $-\rho$ and take the exterior parallel solid $K+\rho B$. Replace the top disk of its boundary by the prescribed graph. Its lower height is $-H-2\rho$. The replacement lies inside the original convex solid since each vertical fiber at radius at most $R$ contains the whole interval $[-H-2\rho,0]$. The resulting surface is smooth at the successive flat collars. The diameter bound follows from the bounds on the height and radial extent of $K$ and Minkowski addition.

For $|t|<\rho$ the parallel of the retained original part is the corresponding portion of $\partial(K+(\rho+t)B)$, regular also on the linearly flat pieces, since $\rho+t>0$. Its side lies at radius at least $R$: the side of $K$ lies there and its outward normal has nonnegative radial component. On the substituted disk the offset radius and height are $s-t\nu(s)$ and $z(s)+t\sqrt{1-\nu(s)^2}$. The radius map is strictly increasing onto $[0,R]$. At each fixed horizontal point the offset height is strictly increasing in $t$, with derivative $\sqrt{1+w^2}$. The top graph remains above $-h-\rho$, and the bottom disk lies below $-H-\rho$ for every $|t|<\rho$. Thus two top offsets never meet; neither meets any lower disk at any signed time; the side offsets cannot meet them except on the common smooth rim at the same signed time. Distinct original convex side offsets are disjoint since their distances to $K$ differ. These observations yield injectivity of the full signed normal map on $(-\rho,\rho)$. A nearest point to the compact surface is attained, and a nearest segment is normal. This proves the asserted reach.

## One compatible compact central core, two mode lines and a nonzero meridian budget

Use the $T=23/20$, left graph slope $1/4$, one-quarter positive terminal radius-slope choice in run 48296659910, job 148277763530, trigger 3db9804feb62c9b9f8f12e39f7a688dc01618b1f, artifact 16279509894. The 384-bit directed calculation with source 1585e91a4129fa973cd5ff0ed7c432d94d180e88 gives the central radius interval from $0.5381191973158\ldots$ to $1$, $\sup|\nu'|<2.625$, $\sup|\nu/s|<0.452$, height $<0.019300$ and arclength excess $>0.001234$. The left endpoint has $\nu=1/\sqrt{17}$, and at the right $w=\lambda e^{-2a_cT}q_R<0.001$ since $\lambda<0.037$, $a_c=\sqrt{18/5}$ and $q_R<a_c-\sqrt{a_c^2-7/5}<0.42$. These are central-interval data. Its lower slope changes the port transfer coefficients from those of the separate large-cut construction.

Take final radii $a=0.415$, $R=1.425$, and $\rho=0.36$. The available inner radial width exceeds $0.1231$ while $\rho/\sqrt{17}<0.0874$. Taper to a positive microscopic slope on a width $0.097$, keeping $|\nu'|<1/\rho$ as in the [finite-mode curvature-safe transfer proof](R940-any-finite-list-of-angular-height-transfers-can-be-matched-exactly-on-a-logarithmically-short-annulus.md). The taper can be kept below $0.251$ in absolute normal slope by taking its endpoint collars sufficiently small. The remaining positive width suffices for one weak matching layer and a sufficiently deep inner flat template. On the outer side make the first taper within $[1,1.012]$, with $0<\nu<0.003$ there. Add a real positive lobe between $1.012$ and $1.402$. It can approximate in $C^0$ the tent of slopes $\pm2.70$, width $0.390$ and height $0.5265$ arbitrarily closely by smoothing a slightly narrower tent inside this interval. Convolution with a nonnegative smooth compact mollifier preserves the Lipschitz bound. Add the small positive baseline of the weak layers and retain it near both ends. Choose parameters so the entire lobe has $\nu<0.53$, $|\nu'|<2.74$ and
$$
 \int_{\rm lobe}\left((1-\nu^2)^{-1/2}-1\right)\,ds
 \ge \frac12\int_{\rm lobe}\nu^2\,ds
 > 0.390(0.5265)^2/6-0.0004>0.0176 .
$$
All incoming lines are propagated through this actual lobe before making the outer weak match, between its end and $R=1.425$. On either side a sufficiently deep actual endpoint template can first be dilated to have the specified final outer/inner radius; a leftover interval of weak positive slope between it and the matching layer is harmless. Its transfer is included when specifying the two lines. At fixed finite template, multiplication of its slope by the microscopic factor gives arbitrarily small physical tilt and curvature on its whole support. The positive weak layers can be chosen to obey the same curvature bound by the projective compactness in the preceding proof. The transmission is exact for both linear modes 2 and 3 (or any chosen finite additional list). Relative radial placement of the two real flat endpoints, taper widths and weak stretches are all included in $a,R$.

On the complete top $|\nu/s|<1/\rho$ as well: the new varying parts have $s\ge0.415$, $|\nu|<0.54$ and the interior disk is flat. Its total height can be kept below $0.34$: the inner taper costs less than $0.098(0.251)/\sqrt{1-0.251^2}$, the new outer lobe costs less than $0.390(0.53)/\sqrt{1-0.53^2}$, and the bounded weak parts, other than the indicated outer taper, can have slope below $0.001$. Add the certified central height above. With $H=0.35$ and $\eta=0.001$, the upper diameter bound becomes
$$
 D\le0.72+\sqrt{(2.852)^2+0.35^2}<3.60=10\rho .
$$
Thus this **closed rotational reference** has the task thickness and both exact linear angular modes, with central geometry left intact. Its full meridian excess exceeds $0.0188$. This particular lower estimate suffices to place the upper bound from the two-circle/half-angle comparison above $0.30D$, even using $D=3.60$ in that comparison: with $P=1.010$ and $E=0.0188$, the value $E/D+\sqrt{(2PE+E^2)/(aR)}+2\sqrt{PE}/D$ exceeds $0.33$. Passing this necessary test gives no lower bound on the actual motion. The rotational reference has zero unmarked motion. A fully coupled nonround branch on these particular finite-width profiles, a finite amplitude satisfying the material lower bound, and retention of their actual tube at that amplitude are separate conditions. The long-cut nonlinear branch and this compact thick reference have different coefficients. [Two-circle phase estimate](R940-a-flat-port-with-radius-below-the-reach-traps-one-entire-side-of-a-closed-sphere-in-its-own-radius-ball.md).


## The fixed outer circle and paths through the pole exclude the requested amplitude on this reference

Let the entire upper material disk have radial metric \(d\ell^2+r^2d\theta^2\), \(\ell(0)=0\) and \(\ell(R)=L\). Fix every label of the outer spatial circle \(b_\theta=R(\cos\theta,\sin\theta,0)\) in the stationary frame of the exterior. Write \(E=L-R\). At every time, \(X_t(r,\theta)\) is within \(u=L-\ell(r)\) of \(b_\theta\) and within \(v=L+\ell(r)\) of \(b_{\theta+\pi}\). The second material path goes to the pole and back along the opposite meridian. Put \(\lambda=u/(u+v)\). The weighted sum of the two squared distance bounds gives
\[
\big|X_t-[(1-\lambda)b_\theta+\lambda b_{\theta+\pi}]\big|^2
\le uv(1-R^2/L^2).
\]
The center is the same at every time. Since \(uv\le L^2\), and the exterior remains fixed, the entire marked displacement obeys
\[
\delta_{\rm mat}\le 2\sqrt{L^2-R^2}=2\sqrt{E(2R+E)}.
\]
The same argument with an upper metric tolerance \(\varepsilon\) gives \(2\sqrt{(1+\varepsilon)L^2-R^2}\). It needs neither a curvature bound nor a bound on the deformation parameter. On this particular shell the vertical portion of the boundary of the convex core has horizontal normal at radius at least \(R\), so its exterior parallel contains a fixed circle of radius at least \(R+\rho\). Consequently \(D_0\ge 2(R+\rho)=3.57\). Attaining \(0.30D_0\) at the exact metric would require
\[
 E\ge\sqrt{R^2+0.09(R+\rho)^2}-R>0.09729 .
\]

Here the positive central slope and \(s\le1\) give \(\int_{\rm center}\nu^2\,ds\le0.452\int_{\rm center}w\,ds<0.452(0.019300)\). For \(|\nu|\le0.54\), \((1-\nu^2)^{-1/2}-1\le(2/3)\nu^2\). On the outer lobe \(\nu(x)\le b+2.74\min(x,0.390-x)\) with \(b=0.003\) and \(0\le x\le0.390\). Taking \(t=2.74(0.390)/2\), the bounds from the construction give
\[
 E\le\tfrac23\{0.452(0.019300)+0.098(0.251)^2+
 0.390[b^2+bt+t^2/3]+1.425(0.003)^2\}<0.03511 .
\]
All these numerical comparisons are rational after squaring positive factors. Even at one ppm, \(2\sqrt{1.000001(1.425+0.03511)^2-1.425^2}<0.637\), hence the ratio is below \(0.179\). The obstruction persists under small changes of the slope profile by continuity of \(L\). In particular one may take the all-frequency profile corrections and nonzero branch parameter sufficiently small for the exclusion to hold on each resulting frozen metric. The previously proved positive marked and unmarked motions still hold. For a different freely chosen radial metric the test uses its own full \(L\), its actual fixed circle, and its exterior. [Compact two-mode sphere](R940-a-compact-thick-two-frequency-annulus-admits-an-all-angular-inverse-and-a-closed-isometric-bending.md).


## A different short-radius reference leaves more than 0.16 of intrinsic meridian excess

One can keep the same certified central profile, while changing the metric to pass the two length tests with room. Take \(R=1.06,\ a=0.04,\ \rho=0.29,\ H=0.42,\ \eta=0.001\). Put the main slope excursion on the *inner* side of the unchanged central interval. The central left normal slope is \(q=1/\sqrt{17}\). Starting outside the inner flat disk, raise the normal slope from zero to \(p=0.94\) and lower it to \(q\), with absolute speed \(m=3.4\) in radius. The ideal piecewise linear profile has width, height gain and excess
\[
 W=(2p-q)/m<0.482,\quad
 h=[2(1-\sqrt{1-p^2})-(1-\sqrt{1-q^2})]/m<0.38,
\]
\[
 E_{\rm in}=[2(\arcsin p-p)-(\arcsin q-q)]/m>0.163 .
\]
For the last inequality use \(\sin(1.22)<0.94,\ \sin(0.246)>q>0.2425\), for example by alternating Taylor bounds. The available inner interval has width greater than \(0.4981\). There is slack to insert a weak positive layer and match the actual central germ. The corners can be smoothed with the same strict derivative budget \(1/0.29>3.44\): smooth the peak by convolution, blend the *derivative* at the germ by a convex cutoff on a shrinking collar, and adjust the length of a constant-slope leg to match its prescribed end value. Its derivative of the end value with respect to that length has magnitude \(m\). The height and excess integrals converge because all slopes stay bounded away from one. Stay at a microscopic positive slope on unused intervals; on the outer width \(0.06\) taper the already sub-\(0.001\) terminal slope to its actual flat end. Take the smoothings and weak layers small enough that \(E>0.16\) and \(h_{\rm total}<0.41\), including the central height below \(0.019300\). The bounds \(|\nu'|<1/\rho\) and \(\nu(0)=0\) also give \(|\nu(s)|/s<1/\rho\). The closure at the start of this article now gives an actual smooth reference of reach at least \(0.29\), with
\[
 D\le0.58+\sqrt{(2.122)^2+0.42^2}<2.744.
\]
This specifies a new intrinsic radial metric. Its opposite-radius upper bound is above \(1.20\). The prior small-inner-port upper bound is above \(1.03\), both above \(0.30(2.744)\); here one substitutes the *lower* excess \(0.16\) into the increasing right sides of those upper-bound formulas solely to test the formulas. The rotational embedding itself gives zero motion. The central transfer data are unchanged, but crossing this large inner lobe changes the two natural lines. A finite-amplitude branch requires its own matching, physical embedding, tube and attained displacement. Old nonlinear coefficients do not apply to this reference.


## Explicit accumulating ports for the two selected modes

The following choice supplies computable boundary lines from both sides of the new inner excursion. Use \(y=\log r,\ m=j^2,\ \Lambda=m(m-1)\), \(j=2,3\). From a cut on either side move towards its flat end with orientation \(\sigma=\pm1\). Block \(n=0,1,\dots\) has two successive constant-slope plateaus of log-width \(h=2^{-12-n}\), with graph slopes \(H=h^{16}\exp(-n^2/10)\) and \(L=Hh^5\). After each plateau insert a log-width \(h^{13}\) transition to the following plateau. Interpolate the two values of the graph slope with the normalized primitive of \(\exp[-1/(u(1-u))]\) on \(0<u<1\). This positive smooth interpolation has derivative bounded by 5 since its normalizing integral is at least \(\exp(-9/2)/3\). All derivatives vanish at the accumulation radius, because the factor \(\exp(-n^2/10)\) dominates every fixed power of \(1/h\). In particular throughout a transition \(|w_y|\le5h^3\). Dilation places the accumulation radius at either prescribed nonzero flat-port radius. The log-width of the whole port is less than \(0.000977\).

Set \(g=w(f_y-mf)\). The continuous state \((f,g)\) has generator
\(\bigl(\begin{smallmatrix}m&1/w\\-\Lambda w&1-m\end{smallmatrix}\bigr)\). At a constant slope the exact matrix for a signed log-width \(\sigma h\) is
\[
 M(w,t)=\begin{pmatrix}1+mt&t/w\\-\Lambda tw&1-(m-1)t\end{pmatrix},
 \qquad t=\exp(\sigma h)-1 .
\]
This calculation uses the true radial equation \((wf_r)'=j^2w'f/r\). For block \(n\) represent the matrices in the state \((f,g/H)\), and write \(B\) for its complete transfer including the two smooth transitions. Put \(a=h^5\), \(J=1-(m-1)t+a(1+mt)\). Without the transitions the four entries in row order are
\[
 (1+mt)^2-\Lambda t^2/a,\quad tJ/a,\quad
 -\Lambda tJ,\quad [1-(m-1)t]^2-\Lambda a t^2.
\]
The true entries differ from these by at most \(20h^4\). Indeed each transition generator has infinity norm at most \(h^{-5}+81\) throughout, since the next high slope is between the present low and high. Each transition thus differs from the identity by at most \(2h^8\), the high plateau matrix has norm below \(1.03\), and the low plateau matrix has norm below \(2h^{-4}\). The determinant of the full transfer is \(\exp[\sigma(2h+2h^{13})]\).

Write \(k_n=g/(Ht f)\) at the entrance. For a candidate next value in \([\Lambda/2,2\Lambda]\), put \(z=(H_{n+1}/H)t_{n+1} k_{n+1}\) and \(V=tz/a\). Then
\[
 D=B_{22}-B_{12}z,\qquad k_n=(B_{11}z-B_{21})/(tD),\qquad
 f_{n+1}/f_n=\det B/D.
\]
All signs in this recurrence apply at either end. Since \(H_{n+1}/H=2^{-16}e^{-(2n+1)/10}\ge2^{-17}(2^{-n})^{1/3}\) and \(0.999h<|t|<1.001h\), we have \(V>10^6\,2^{8n/3}\). The entry bounds give \(|D+JV|<2\), \(|(B_{11}z-B_{21})/t+\Lambda V|<3\Lambda\), and \(0.997<J<1.003\). Consequently \(0.99\Lambda<k_n<1.01\Lambda\). Differentiation gives the Lipschitz bound \(2/V^2\) for this backward map and \(|f_{n+1}/f_n|<2/V\). The nested projective intervals therefore determine a single line. Along that line the nodal heights decrease at least as \(C^n2^{-4n(n-1)/3}\). Inside a block the state in its own scaled coordinates and each fixed derivative are bounded by the nodal height times a fixed power of \(1/h\): apply the plateau matrices, the short-transition norm bound, and then differentiate the scaled ODE. Thus \(f\) and its world-field components extend smoothly by zero. An independent solution cannot also be flat: the Wronskian of two physical states is a nonzero constant times \(e^y\), whereas their \(f,g\) would both tend to zero. This establishes actual inner and outer natural lines, without imposing an artificial zero at any finite cut. The argument applies separately to the two chosen harmonics. It supplies their boundary data; the physical middle still has to join both pairs and higher frequencies require separate estimates.


The first literal shooting uses the six independently variable log-slope plateaus on each side of the positive core, with the indicated two plateaus corrected against independent integrations of their smooth physical ramps. For input \(j=2,3\), the returned true-ramp shooting determinants of unit vectors have absolute value below \(5.3\,10^{-17}\). The two controlled columns at the inner and outer sections have respective smaller singular values \(0.04458489\) and \(0.00314912\) by independent centered differences. The full prescribed radial graph has sampled excess \(0.16738095567806\), height \(0.39900241094021\); increasing strong-interval quadrature from 48 to 96 nodes changes either by less than \(2\,10^{-15}\). The source evaluates the actual central left conditions from the previously enclosed radius and slope scale. It retains both world displacement components and their first and second meridian derivatives as arrays and checks the strong-side projective returns independently.

The same arrays expose a conditioning problem. Normalizing the two Gaussian modes on their old central interval, the sampled radial second derivative reaches \(6.77\,10^{77}\) on the inner side and \(2.44\,10^{83}\) on the outer side. The incoming outer height-to-log-derivative ratio is approximately \(+2.62\,10^{-29}\). The small absolute projective residual cannot certify reconstruction of this whole mode by forward double-precision transport. These data give finite-coefficient low-mode fits and physical derivative prices; in particular they supply no finite-amplitude nonlinear branch. The stored uncompressed arrays can be recovered from the [actual computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48744529281), artifact 16500147919, ZIP SHA256 `7b787aab10d929f51d8270db7714573526b31166ebc1fbaebed42f9adde4ccec`. [Physical two-mode shooting source](../scripts/r940_match_both_true_flat_angular_lines_across_the_large_excess_inner_lobe_and_the_retained_compact_core.py).


A separate, genuinely finite construction substitutes bounded two-mode fields, then releases all three physical coordinates on the whole positive-slope disk. Each true phase uses one upper surface under compensated rotation and a stationary exterior. The latter has three distinct tiny noncollinear raised regions on the lower flat face. The comparison for each candidate is its whole angularly averaged tensor. The nonlinear solve saved 31 changed coefficient vectors. Its physical Jacobian had centered directional discrepancy \(1.90\,10^{-10}\). On the independent mesh the first completed amplitude stage gave marked two-sign lower witness \(0.21892588\), spectral error \(0.56542886\), focal ratio \(1.35110074\) and ordered chord ratio \(2.21019490\). The largest returned stage gave \(0.40316330\), \(1.19504111\), \(11.32751956\) and \(5.15543271\), respectively. Its largest sampled fixed-frame displacement was \(0.81123934\). Some upper points reached height \(0.12718\), outside the original shell bound; \(2.744\) is therefore only the design scale for this trial. The last pressure increase accepted no new state. These are finite changes with full saved positions, and they fail the task's geometry and metric tests. [Finite physical disk source](../scripts/r940_continue_two_priceable_physical_angular_fields_to_finite_amplitude_on_the_closed_high_excess_hu_sphere.py) · [Saved actual worlds](https://github.com/Rogerhu12/math-research-public/actions/runs/48746231164) (artifact 16501124057, ZIP SHA256 `11e49174a54ae8b09cc9c3fc2beda20f3bf3e03848843d60cc4b2987440aec4a`).


## Exact matching of the two infinitesimal world fields on one new reference

For the explicit positive-slope port blocks and strong piecewise smooth meridian above, fix all weak plateau coefficients except the inner zero-based columns \(0,5\) and the outer columns \(1,4\). A single choice of these four reals gives both full \(j=2,3\) fields, smoothly flat at both ports. On the central interval their heights are respectively \(e^{aX-X^2}\) and \(X e^{aX-3X^2/2}\), \(a=\sqrt{18/5}\). In particular neither field is an ambient rigid motion. They vanish on the fixed open shell; any ambient infinitesimal rigid motion vanishing there would vanish everywhere. They are linearly independent by angular orthogonality. On the strong piece the smoothed corner derivatives and the specified central first slope derivatives agree. Thus each world field and the reference have at least the two material derivatives required at these seams. For the radial component \(A=w(rf_r-j^2 f)/(j^2-1)\), one has \(A_r=-wf_r\). Substitution into the full two-by-two linearized metric gives zero on the whole disk. Extend the fields by zero over the shell.

The directed verification uses the complete physical endpoint data and the signed transfer of the smooth weak ramps. For the inner side the directed calculation first propagated three strong segments, then graded the remaining two with 2562 cells. For the outer strong taper it used 3489 cells. The true endpoint \(f/(r f_r)\) is in \([-2.346559743149,-2.346559743089]10^{-16}\) at the inner weak end and \([2.6166122679148,2.6166122679154]10^{-29}\) at the outer weak end, for both selected modes. The positive outer sign follows because both components of its computed projective vector are negative.

For each mode start with its infinite natural-line cone and push the two *endpoints* of the monotone backward fractional transformation through four complete blocks with their proved transition errors. The outer material slopes at the entrance are
\(4.0029321930214605< f_y/f <4.002932193021462\) and
\(9.017614678811402< f_y/f <9.017614678811405\);
the inner ones are between \(3.9970728137723056,3.9970728137723067\) and \(8.982458277587255,8.982458277587261\) respectively. On the physical strong segment write the two-component system as \(f'=b p,\ p'=m d f+(b-d)p\) with \(b=dy/ds,\ d=d(\log w)/ds\). Taylor integration on each whole cell uses its coefficient intervals to bound the next coefficient at every possible intermediate station, including the propagated two-vector enclosure. The original central radius and physical slope scale enter as intervals.

On each weak correction box the residual map has components \(f-(f/p)_{\rm strong}p\). The smooth transition matrix and its parameter derivative were enclosed with the first ordered integral and its exponential remainder, followed by exact endpoint slope conversion. Let \(R\) be the computed two-by-two approximate inverse of the midpoint matrix. The map \(x\mapsto x-RF(x)\) contracts the closed max-norm box of radius \(10^{-8}\) about each archived pair of coefficients. Its image lies within \(8.518\,10^{-13}\) of the inner center and \(4.069\,10^{-11}\) of the outer center. Its Lipschitz constants are below \(1.137\,10^{-7}\) and \(1.577\,10^{-7}\). The resulting two unique roots in these boxes change the same weak physical slope at both frequencies. Their whole geometric effect is bounded directly by the tiny absolute plateau slopes, including the finite-width ramps; the high-excess and strict-reference-tube bounds above persist. This result establishes two infinitesimal isometries of a genuine high-excess closed sphere. It does not establish a nonlinear isometry at finite macroscopic amplitude. [Directed proof and exact parameter boxes](../scripts/r940_prove_the_two_true_flat_mode_matches_at_each_end_of_the_new_large_excess_hu_reference.py) · [Original enclosures](https://github.com/Rogerhu12/math-research-public/actions/runs/48748710824), external ZIP SHA256 `d7ee8fb9735822eeb406f550aa98491a2c883346c81b189d9a91d8406689d4ec`.

For subsequent finite upper disks, there is a sufficient *whole* geometric test independent of the Fourier representation. Suppose the upper material disk is an oriented graph over the horizontal radius-\(R\) disk, has a fixed horizontal outer circle and normal, and all signed focal factors stay strictly positive up to radius \(s\le\rho\). Each parallel has signed horizontal Jacobian \(N_z\det(I-tS)\,dA>0\). Its boundary is the same circle in horizontal projection: the projected disk has degree one in that circle and degree zero outside. The inverse function theorem, degree and compactness make it a single graph for \(|t|<s\). At fixed horizontal location its height derivative in \(t\) is \(1/N_z>0\). The lower flat face with its small interior height marks satisfies the same argument with downward orientation. The stationary side parallels stay at horizontal radius at least \(R\). If the lowest upper height exceeds \(-H-2\rho+2s+\delta_b\), where \(\delta_b\) bounds the heights of the lower marks, the upper and lower offset graphs cannot meet. These properties give the whole closed tube, including arbitrary foot pairs on the two caps and the side. Each condition must be checked over the actual finite candidate.


### Terminal phase and true marked lower bounds on the three saved finite worlds

For each saved world let $X_i$ be its actual initial labels and $Y_i(\phi)$ their actual terminal positions after the compensated rotation. All 972 labels include upper material points and stationary lower or rim points. For each sign of the orthogonal group we optimize nonnegative unit-sum weights, subtract the weighted centroids, and minimize the resulting squared distance exactly over that signed rigid-pose class by the signed singular values of the cross covariance. Each feasible numerical weight gives a lower bound on the full material supremum once its value is enclosed. Evaluating the actual rigid pose on all 972 labels provides an upper bound on the finite label problem at that same phase.

| Saved stage | Terminal phase (rad) | Proper rigid lower | Reversing rigid lower | Proper upper on 972 marks |
|---|---:|---:|---:|---:|
| First | 3.04590642 | .30633547 | .99526252 | .30759174 |
| Second | 3.07477268 | .46636910 | .99569058 | .47453317 |
| Third | 3.06606443 | .54933216 | .99504158 | .56505316 |

These are floating evaluations on the actual three soft finite candidates. Their complete shape and focal defects retain the values above. The coefficients, both sets of signed weights, and both Cartesian landmark arrays are saved for directed reevaluation. The terminal phase was selected over the entire circle using the degree-seven spatial Fourier representation. This calculation supplies feasible phases and weights; it does not certify the globally optimal phase. [Physical phase and weight calculation](../scripts/r940_optimize_the_terminal_compensated_rotation_and_both_full_rigid_landmark_witnesses_of_the_returned_hu_worlds.py) · [Numerical arrays](https://github.com/Rogerhu12/math-research-public/actions/runs/48749372539), external ZIP SHA256 `1f6b9a168f2e9271154ba2fe95dab17b441990e5b987ed2adcf5754874c1a48b`.


## The full clamped exterior rules out the required material amplitude at one ppm on this high-excess metric

Consider arbitrary two realizations whose first forms are each at most $(1+\epsilon)g$, for $0\le\epsilon\le10^{-6}$. Align the two fixed exteriors once at the upper circle $R e(\theta)$, where $e(\theta)=(\cos\theta,\sin\theta,0)$ and $R=1.06$. No restriction is imposed on the two interior positions or their material registration beyond this pointwise first-form upper bound. Write $\ell(r)$ for the length of the metric meridian from the pole to radius $r$, and $L=\ell(R)$.

Fix a material point of radius $r$, at angle zero after rotation of the notation. Take the two straight material paths in the horizontal parameter plane from $(r,0)$ to $(r,\pm d)$ on the rim, where $d=\sqrt{R^2-r^2}$. Their common metric length is $d+e(r)$ with
\[
 e(r)=\int_r^R \frac{w(s)^2 t}{\sqrt{1+w(s)^2t^2}+1}\,ds,\qquad
 t=\sqrt{1-r^2/s^2}.
\]
This follows by using horizontal distance along either segment as path parameter. The integrand is nonnegative and increases with $t$, so both $e(r)$ and $d$ decrease with $r$. In the two physical worlds the material point therefore lies in the same intersection of balls centered at the two fixed rim points. Averaging their squared distance inequalities puts it in the ball centered at $(r,0,0)$ of radius
\[
 k(r)=\sqrt{(1+\epsilon)[d+e(r)]^2-d^2}.
\]
The squared radius also equals $2d e+e^2+\epsilon(d+e)^2$ and decreases with $r$.

Let $P_0,P_1$ be the two poles and $b=P_1-P_0$. Each pole is within $\sqrt{1+\epsilon}L$ of every marked rim point. Averaging the squared inequalities over the whole circle gives $|b|/2\le p=\sqrt{(1+\epsilon)L^2-R^2}$. Apply the single translation $-b/2$ to the second world. At a material point write $v=X_1-X_0$ and $s=\sqrt{1+\epsilon}\ell(r)$. The meridian gives $|v-b|\le2s$, while the two rim balls give $|v|\le2k$. Since $v-b/2$ is the average of $v$ and $v-b$, the bound at every point, for this *same* global translation, is
\[
 |v-b/2|\le\min\{2s+p,\ 2k+p,\ s+k\}.
\]
Throughout the fixed exterior the bound is $p$. This argument applies to any pair of admissible caps, including motions of the pole in the vertical direction.

For a directed upper calculation on the actual input use radial integration cells of width $1/4000$ through $0.539$. On each cell $[a,b]$ a common upper bound for the nonnegative normal slope is
\[
 \min\{0.94,\ 10^{-8}+3.4(b-0.055)_+,\ 0.24254+3.4(0.539-a)_+\}.
\]
Indeed the first strong segment begins above $0.055$ by the five explicit lengths above: the smoothed peak endpoint is $0.93883125$, the two endpoint levels exceed $0.0017$ and $0.2442$, and the central left radius exceeds $0.538119$. The full strong derivative is bounded by $3.4$ and the central starting normal slope is $1/\sqrt{17}$. The true weak slopes in the root boxes are below $10^{-48}$. On the central segment $w$ decreases since $X^2<1.4$ there, so $0<w\le1/4$. Its meridian excess is at most $(1/8)\int w\,dr<0.019300/8$. On the outside the cubic taper has $|w|<0.002$: its endpoint $w<0.001$ and $0.017|\nu'_R|<0.00001$ from the displayed central formula. Including all outer flat layers, $0.00242$ bounds the entire excess beyond the central left station. The same bound works for their part of $e(r)$ since its integrand increases with $t\le1$. Overcounting a short central interval has the safe sign in both upper bounds.

The integer implementation uses upper Riemann bounds on these cells and the exact monotonicity of the integrand in $w^2$ and $t$. It covers all 212 radial intervals of width $1/200$ by evaluating $\ell$ at their right ends and $k$ at their left ends. Arithmetic is directed at scale $10^{15}$ with integer square roots. The common whole-surface marked displacement is at most **0.783222669129021**, with the largest bound on $[0.250,0.255]$. The surviving opposite stationary vertical-side marks have separation at least $2(R+\rho)=2.70$, hence the material amplitude ratio is **below 0.290083**. This excludes the required $0.30$ for the entire fixed high-excess radial metric and its clamped exterior, irrespective of the two exact infinitesimal modes.

If the exterior labels of both worlds are each within $\eta=0.001$ of the same stationary reference, increase every rim-path distance bound by $\eta$, and use $p+2\eta$ on the exterior after the pole translation. The same integer computation gives **0.790546233190528**. The actual initial diameter is at least $2.70-2\eta$, still giving a strict exclusion. The second lobe or two independently active caps change the hypotheses and require their own full-surface estimates. [Complete integer verification](../scripts/r940_bound_all_marked_realizations_of_the_large_excess_cap_by_pole_and_tangent_rim_lenses.py).


### Arbitrary material registration on the same physical exterior

The exclusion also covers two registrations carrying the exterior disk onto the same rigidly positioned exterior surface and carrying its boundary circle onto itself. No latitude preservation is needed. Choose a separate axial rotation and, if required, vertical-plane reflection of each world to match the origin and orientation on the rim. Its angular speed differs from unit speed by less than $10^{-6}$ at one ppm, so the entire rim is within $10^{-5}$ of the common registration.

Remove the three fixed lower-face height marks temporarily by vertical projection. Their supports are disjoint, their radii are $0.055$, their heights are at most $3\,10^{-6}$ and the slope is below $8(3\,10^{-6})/0.055<0.000437$. The induced squared-length factors for the projection and its inverse therefore stay between $(1+2\,10^{-7})^{-1}$ and $1+2\,10^{-7}$. In the rotational exterior metric $ds^2+h(s)^2d\theta^2$, where $s$ is meridian length measured from the top rim to the lower pole, either actual registration now has squared Lipschitz bounds $\alpha^2>0.9999987$ and $\beta^2<1.0000013$. Here $s$ is the intrinsic distance from that boundary: every path to it has length at least $s$ and the meridian attains equality. Since the map takes the exterior onto itself and the boundary onto itself, its radial coordinate satisfies $\alpha s\le S(s,\theta)\le\beta s$.

Along any initial meridian, Cauchy–Schwarz and its length bound give
\[
 \int_0^s h(S(t))^2|\Theta'(t)|^2\,dt
 \le \beta^2s-\int_0^s |S'(t)|^2\,dt
 \le(\beta^2-\alpha^2)s.
\]
The total reference meridian length is below $3$ for both heights used here. Before the lower flat disk the horizontal radius lies between $1.06$ and $1.351$; on that flat disk it is the remaining distance to the pole. For all $t\le s$ one has $S(t)\le S(s)+4\,10^{-6}$. If the endpoint is more than $0.01$ from the lower pole, these facts give $h(S(s))/h(S(t))<1.3$. Multiplying the angular change by $h(S(s))$ and integrating gives an ambient angular displacement less than $1.3s\sqrt{\beta^2-\alpha^2}<0.0063$, in addition to the initial rim phase error. The radial displacement is less than $3\,10^{-6}$. For an endpoint within $0.01$ of the pole, both material and image points have radius below $0.01001$ and their separation is below $0.0201$, even after restoring the height marks. Thus two such worlds have aligned exterior label differences below $0.05$. The cap estimate above with rim tolerance $0.001$ remains valid, and the translated exterior price is at most $0.05+0.63190$. This proves the same strict $0.30$ exclusion under arbitrary re-registration of that whole exterior. Replacing its physical shape or changing the intrinsic metric is outside this assertion.

The last hard fixed-metric continuation retained 23 finite states. Its last independent fixed spectrum is 0.19796667, the focal ratio is 1.00165403, and a true ordered upper-cap chord gave 1.00009417. The work grid's focal ratio was 0.99979908. These finite values and the all-realizations bound above have different quantifiers. [Attained fields](https://github.com/Rogerhu12/math-research-public/actions/runs/48747372318), external ZIP SHA256 `d3cbf600c1428fbdd15a184453b7498e6b2b4e031df507d07c44b792a3ffb697`.
