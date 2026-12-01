# Restoring the marked angular systole by changing the true R461 terminal position

For the actual R461 field `a7c8559ba2c162a07adc38212682e232411730696b1adf5fcdbac849ea985afc`, there exists a real amplitude
$$
-0.785\,10^{-6}<a_*<0
$$
such that the new initial and terminal surfaces have **exactly the same shortest length in the angular winding class**. The initial immersion and its complete metric `b8ed1384cd1ab41cee922cc809e5072133b6b951e4d39baaad647f0be4aac0d2` stay fixed across this construction.

On native chart 2 put $b(t)=0$ for $t\leq0$, $b(t)=t^3(10-15t+6t^2)$ on $[0,1]$ and $b(t)=1$ for $t\geq1$. Set $\chi(v)=b(10(v-1/2))b(10(1-v))$ and add to the original position
$$
(h/H)a\chi(v)(\cos u,\sin u,0),\qquad H=\pi/3
$$
using the registered endpoint for $H$. All other charts retain their true original positions. The two cutoff ramps have disjoint interiors. This is a time-continuous physical $C^2$ displacement with zero jets through order two at the seams. It moves physical positions, so R461's obstruction on its original endpoint images does not apply to the resulting endpoints.

Let $L_I$ and $L_T(a)$ denote the initial and new terminal infima over all closed material curves in the angular winding class. R461 gives $L_T(0)-L_I>3.11205837957\,10^{-6}$. For the opposite strict inequality, keep the entire initial chart family at time zero and use it as the **lower** side of the calibration from R461. On the upper side use just one actual terminal curve at $v=76447/100000$ on chart 2. Its angular tangent at amplitude $a$ is exactly the old terminal tangent plus $a e_\theta$. The native radius cancels in the difference of the two azimuthal tangents. The first tangential gain is the Fourier mean of the negated difference of the two original endpoint controls, minus $a$. The original two endpoint phase registrations also interchange in the static marks.

At $a=-2\,10^{-6}$ the new run uses 256 closed angular cells on each half, 2,048 meridian arc panels, and the convex window $[36661/50000,19893/25000]$. The comparison pays all eight physical pieces on both halves, with 2,306 ordinary terminal leaves plus the convex windows, total radial mass 16 and zero unpaid cells. The integrated positive term is above $9.01053711273\,10^{-6}$ and total penalty is below $1.36405307944\,10^{-6}$. Hence
$$
L_I-\operatorname{length}(C_T(-2\,10^{-6}))>7.64648403329\,10^{-6}.
$$
Moving the amplitude from $-2\,10^{-6}$ to $-.785\,10^{-6}$ changes this one trial length by at most $2\pi(1.215\,10^{-6})$, by the triangle inequality on the actual angular tangent. This is smaller than the strict lower bound even with $\pi<355/113$. Therefore $L_T(-.785\,10^{-6})<L_I$.

For continuity of the infimum, the original terminal first form is positive throughout the closed torus by the R461 angular calibration and its positive meridian pivot. Inside the only changed support $v\in[1/2,1]$, the separate directed test covers the full material-angle circle and 128 radial panels. Since $|\chi'|\leq75/4$ and $|\chi|\leq1$, subtracting $|a|(75|U|/4+|V|)+75a^2/4$ from the original area factor leaves a uniform lower bound $0.68856624191$ for every $-2\,10^{-6}\le a\le0$. The metrics vary uniformly continuously in $a$ and have a uniform positive lower eigenvalue in every smooth chart. All curve lengths, and therefore their infima, obey the same two-sided multiplicative comparison approaching one as $a$ changes. The intermediate value theorem gives $a_*$. This argument allows multiple shortest curves and multiple roots. It settles one marked intrinsic invariant. The complete Gram requirement, all-phase tube and quantitative material claims for a new moving family still require their own proofs.

The source defining the six physical jets is `scripts/3f95_r262_systolic_radial_response.py`, SHA-256 `b16d9c887a3fe92a4d0673fa79802b96fb0f8c36338b3f35685163e79ed3ef73`. The directed reverse comparison is `scripts/3f95_r262_release_marked_angular_systole.py`, SHA-256 `dc68deed911d710539639b05f48779fe9dbd91062f58f7fb56d62dbe91876d99`. Use the exact R461 native factory, literal field archive `f469a9c47e73698a8101d7761dd2239bb9472fddd05ed80d8994ad35500525d9`, exterior and reference, then `--arc 2048 --angle-half 256 --halfwidth 1/32`. Log SHA-256 is `58bfaafb96b0ce2159c8dde3257d438906eecb97218ff07c004a1b2231a34a1a`. A preliminary 128-cell-per-half check with width $1/150$ left 6,310 cells unpaid and supplies no full comparison.

