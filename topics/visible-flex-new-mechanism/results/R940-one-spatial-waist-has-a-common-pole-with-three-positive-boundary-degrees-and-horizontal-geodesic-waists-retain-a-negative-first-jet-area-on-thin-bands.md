# Three polar degrees and a failed level on the same spatial waist

Consider the [first-order conjugate observable](R940-a-conjugate-observable-on-the-actual-collar-gives-the-polar-degree-and-a-complete-order-test-from-only-the-first-jet.md) of an intrinsic angular Killing field on a supported positive radial cap. The same pole also enters the rotation–translation and horizontal translation degrees. We give one physical waist where all three degrees pass, but an interior translation-level requirement fails for every polar height of the supported quarter.

## A thin collar has a first-order obstruction

In meridional arclength $\ell$, let $C$ be the parallel radius and $q=C'$. Along a parallel let $s$ denote circular arclength, take the inward conormal $V$ with $T\times V=N$, and use $N_s=kT+mV$. For a pole $P$ with unit outer normal $e$ put $R=X-P$, $d=-R\cdot e$, $\sigma=R\cdot N$, $a=R\cdot T$, $b=R\cdot V$, $c=T\cdot e$ and $f=V\cdot e$. On $d,\sigma>0$ the conjugate pair $v=-Ca/d$, $U=-(Cf+qd)/\sigma$ obeys
\[
 \oint v\,dU=C\oint\frac{ma(Cd+Cca-qdb)-k(Cf+qd)a^2}{d\sigma^2}\,ds .
\]
Indeed $\sigma_s=ka+mb$, $d_s=-c$, $(Cf+qd)_s=-Cm(N\cdot e)$, and $(N\cdot e)\sigma+fb=-d-ca$. For a plane strictly convex geodesic waist, horizontal outward $N$, vertical $V=e$ and pole at height $H>0$, one has $m=q=0$. With support $h=(X-P)\cdot N>0$ and normal angle $\alpha$, this becomes
\[
 \oint v\,dU=-\frac{C^2}{H}\int_0^{2\pi}|(\log h)'|^2\,d\alpha
 \ \le -\frac{2C^2}{\pi H}\log^2(A/B)
\]
for diametral widths $2A>2B$. The two pairs of support values give $\max h\ge A$ and $\min h\le B$. Apply Cauchy–Schwarz to the total variation of $\log h$. This bound persists with an $O(\ell)$ error along a thin Fermi collar with a common positive lower bound on $d,\sigma,C$, and upper bounds for $|X-P|,|C|,|q|,|S|$. The geodesic frame equations and $|q'|=|K|C$ give uniform $O(\ell)$ changes of the two observables. Their total angular variations are bounded by those same quantities, since they only require one derivative of $X,T,V,N$. Integrating by parts bounds the area change by $\|v_\ell-v_0\|_\infty\mathrm{TV}(U_\ell)+\|U_\ell-U_0\|_\infty\mathrm{TV}(v_0)$. No bound on angular curvature derivatives occurs.

## Prescribed spatial curve and frame

Put $Q=\pi/2$, $r_b=.345$, $w=.27$, $t=.335$, $\lambda=2.2$ and $\epsilon=.13$. The symmetric cutoff $S_\epsilon(x)$ equals zero before zero and one after one. On $0\le x\le\epsilon$ set it equal to $\epsilon z^4(5/2-3z+z^2)/(1-\epsilon)$, $z=x/\epsilon$. Continue by $(x-\epsilon/2)/(1-\epsilon)$ up to $1/2$, and use $S_\epsilon(1-x)=1-S_\epsilon(x)$. Let $f=[\exp(\lambda S_\epsilon((\alpha-Q+w+t)/t))-1]/(\exp\lambda-1)$ and $M=.8845/\int_0^Q f(\sin\alpha-\cos\alpha)\,d\alpha$. Use the plane velocity $(r_b+Mf)(-\sin\alpha,\cos\alpha)$ on the quarter, with long axis point at $\alpha=0$, short axis point at $\alpha=Q$. Choose the vertical slope with respect to plane arclength
\[
 p=-.115\sin\alpha[1-S_5(\alpha/(Q-w-.015))],\qquad S_5(x)=x^3(10-15x+6x^2)
\]
on $[0,1]$ with constant continuations. Set the weak end at height zero and reflect in the two vertical planes. If $n_F,B_F,\kappa_F,\tau_F$ are the true spatial Frenet data, take $\sin\beta=-.115/\kappa_F$, $\cos\beta>0$, $N=-\cos\beta n_F+\sin\beta B_F$, $V=\sin\beta n_F+\cos\beta B_F$. This gives $q=.115C$, $k=\kappa_F\cos\beta$, $m=\beta_s-\tau_F$. The true angular clock divides arclength by $C$. The two axial widths differ by $2(.8845)$ and the entire weak circular arc exceeds one quarter material length by more than .092894.

At the single pole $(0,0,9/4)$ with vertical normal, the three continuous windings are $3,2,2$ for the horizontal translation, vertical rotation–translation, and conjugate pair. Their max-coordinate separations exceed .132675, .516671 and .047628. The conjugate area lies in $(.155211,.162135)$, the first area $S>5.35873$, and $A<5.64491$. The translated balls of radius .2948 have $S>5.13029$ and height slack $>5.88456$. The four axial points are the only distance-critical points from this pole. The long-end $U$ is in $(-1.048645,-1.048164)$ and the short-end $U$ in $(-.920154,-.919597)$. The curvature interval $[-.95346,.21177]$ passes the prescribed focal pencils; the normalized parabolic focal value is below .972971.

The [directed program](../scripts/r940_enclose_the_three_distinct_boundary_degrees_on_the_new_spatial_waist_at_one_vertical_pole.py) and [degree input](../computations/20261210-directed-degrees-area-curvature-and-critical-order-on-the-spatial-single-seat-waist.json) enclose each of 65536 quarter-angle intervals, use the Darboux derivative $a_s=1-(q/C)b-k\sigma$ in the cells meeting the axes, and use integer crossing signs after excluding the target throughout adjacent-cell boxes. For the fifteen forms write $Z=(\omega,t)=A+mB$. Integration by parts on the closed rim replaces $Z\wedge Z'$ by $A\wedge A'+2m B\wedge A'+m^2B\wedge B'$. The distinct all-ordered-pair enclosure of radius-.30 rolling centers left 940329152 unresolved boxes. It gives no complete tube.

## A whole interval fails independently of the polar height

Suppose the positive cap satisfies the [supported-quarter level theorem](R940-every-regular-nonzero-translation-level-requires-one-noncrossing-matching-paying-all-supports-on-each-pair.md). At the spatial origin put $f=t_z$, $G_2^0=-t_x$ and $G_1^H=t_y-H\omega_x$. The minimum rim height is exactly zero since $p\le0$ and $z(Q)=0$. For any $.6819<\tau<.6821$, the [directed crossing computation](../computations/20261210-two-translation-level-clusters-and-their-separate-supports-on-the-spatial-single-seat-waist.json) encloses the entire preimage of $\tau$ under $f$ by two groups.

| Quantity | First group | Second group |
|---|---:|---:|
| Normal angle | [.1890391,.1891830] | [.7476478,.7478397] |
| $G_2^0$ | [.00454880,.00471876] | [.00364190,.00406907] |
| $G_1^{9/4}$ | [−2.513026,−2.510275] | [−3.145097,−3.140549] |

The mirror endpoints give $f=0$ and at $\pi/8$ one has $f>1.57135$. Choose a regular value avoiding the piecewise smooth junctions. The first group has one more rising than falling crossing, and the second has one more falling than rising crossing. Every matching from rising to falling crossings must therefore have an edge from the first group to the second, even with extra crossings inside either group. Along that edge $\Delta G_2^0<-.00047973$ independently of the pole height; at $H=9/4$ it also has $\Delta G_1^H<-.6275246$. Both quantities must be nonnegative on such a pair. The unchanged mouth cannot bound this class of positive radial caps. A cap with changing Gaussian curvature sign, a new mouth after a negative collar, and a physically different waist require their own data. The eighteen longer two-sided saddle trials returned no complete exit.