# Physical-width wings at prescribed interior stations of the twisted sphere with one free disk

**Proved.** Fix any finite nonempty collection of distinct axial stations in $(-H,H)$ in the [twisted sphere](R940-a-transverse-chain-of-true-moving-arcs-joins-the-two-rigid-caps-and-all-twelve-marks-on-the-twisted-sphere.md). The same sphere construction admits connected common-metric extensions on **both transverse sides at each chosen station**, with area bounded below independently of the number $N$ of turns as $N\to\infty$. In particular each of these extensions contains a two-dimensional rectangle with both physical side lengths bounded below by positive constants, even though the repeated transverse chain uses widths of order $1/N$.

More precisely there are $R>0$ and $\kappa>0$ fixed before increasing $N$. At each chosen station there is a rigid return on the chain at a height $y_i$ within $O(1/N)$ of that station. The common material includes the two open wings
$$
      R/4<|\xi|<R/2,\qquad |y-y_i|<\kappa R/8,                         \tag{1}
$$
in the horizontal frame of this rigid return, and their open connections to it. Here $\xi$ is the signed transverse coordinate relative to the translated axis of that return. The area gained per station away from the thin chain is at least $\kappa R^2/8$. The angle of the rigid motion there is the actual return angle $\Omega y_i$. In particular any two chosen stations at distinct heights give distinct rotations as the clock changes.

All these assignments belong to the same connected common metric as the two caps and the twelve marks. There is still one free disk. The closed $C^2$ motions retain the initial diameter below $9.80310$, reach at least one throughout and simultaneous last-pose changes greater than $.3054D_0$ in marked distance and $.004$ in unmarked distance. The constants for the widths can depend on the prescribed finite set. The extension gives no uniform area per station for a dense set of stations.

## 1. Enlarging the interior returns in the scaled construction

Use the notation $X,Y,N,L,C,w,l,a$ of the [scaled Hessian bound](R940-a-uniform-Hessian-bound-for-a-transverse-sequence-of-circular-hinges-and-return-strips.md) and $\delta,h,\Omega,r,q,P_i$ of the transverse chain. In particular $y=-h+\delta Y$, $\Omega=q/L$, and return $i$ is at $y_i=-h+iL\delta$. Choose the nearest interior returns to the desired stations. For large $N$ these indices together with $0,N$ have pairwise separations bounded below by a positive constant times $N$.

On each selected return extend the horizontal part with $|Y-iL|\le w$ to **all** $|X|\le2C$, preserving its height $iX$ for the unit-amplitude interpolation. All turn and return comparisons of Section 3 of the scaled proof are unchanged except that two distinct returns may now both use large $|X|$ at interior stations. In that case their index distance $m$ tends to infinity at fixed $C$. The squared vertical distance is at least $(mL-2w)^2$, the squared gradient difference is $m^2$, and the absolute expression in that proof's pair test (1) is at most $4Cm$. The same bound $.95$ therefore suffices.

For the outer interpolation data introduce a double cone at each selected interior station. In its neighborhood the unit-amplitude reference is
$$
 U_i(X,Y)=iX+\frac{X|X|}{L}\,B_o\left(\frac{Y-iL}{|X|}\right),\qquad
             B_o(v)=\operatorname{sign}(v)B(|v|),                      \tag{2}
$$
using the smoothed profile of the [axial joining proof](R940-joining-a-thin-axial-helicoid-to-both-rotating-caps-on-the-true-shell.md). The two sides agree on a flat angular sector since $B$ vanishes near zero. Choose $0<\kappa<1/4$ with $B_o(v)=0$ for $|v|\le 2\kappa$. The cone equals $XY/L$ for $|Y-iL|\ge |X|$. Its uniform Hessian bound below $.965$ is the same on both sides by reflection and reversal of sign. At the cone point the conical term extends with zero gradient and is $C^{1,1}$. The scaled interpolation will replace that point. Use the original end formulas at the two ends. The conical modifications on $|X|\le 2C$ are disjoint for large $N$.

For clarity, the whole-plane pair estimate for the modified reference with constant $.97$ still follows from the same two cases. If a pair is covered by one conical formula or by the bilinear function, apply that formula on the plane. Otherwise the points are separated by an axial distance tending to infinity with $N$, since a different cone can affect a jet only within $2C$ of its own station. Their jets differ from the bilinear ones by bounded amounts at fixed $C$. The quadratic slack absorbs the resulting linear loss. The prescribed interior jets differ from these reference jets by bounded amounts independently of $C$, and only for bounded $|X|$. Indeed a newly extended horizontal return agrees with its cone across the whole width $w$ once $|X|\ge w/(2\kappa)$. Thus comparison with prescribed outer data on $C\le |X|\le2C$ works with the same $.98$ bound for sufficiently large $C$. We have proved the scaled extension including the complete enlarged strips.

## 2. Exact poses and a common frame for the extension

The output translations $P_i$ of (2) of the transverse chain proof should act on **all** of each desired wing. Replace the auxiliary translation $\chi(y)P_N$ in that proof by a smooth horizontal vector function $P^*(y)$ equal to $P_i$ in a fixed neighborhood of each selected $y_i$ and of each end return. Take these neighborhoods disjoint, choosing them by the fixed limiting heights and using fixed smooth interpolation between them. In particular the end neighborhoods include the required rigid passages and marks. Since $P_i=O(\delta^2)$, the resulting ambient subtraction and its inverse cost $O(\delta^2)$ in two derivatives.

The function $d_N$ used for the height correction in the chain proof is now
$$
           d_N(Y)=\delta^{-2}(P(Y)-P^*(y))\cdot n_{\Omega y},
$$
with the same flat-step interpolation $P(Y)$ of the $P_i$. Its bounds in that proof are unchanged. In addition, $d_N$ and its first two derivatives are $O_C(\delta)$ throughout $|Y-iL|\le 4C$ at each selected station because each difference $P_{j+1}-P_j$ is $O(\delta^3)$. This permits the full exact rigid maps
$$
               \delta X e_{\theta_i}+y E,\qquad \theta_i=\Omega y_i,
$$
in the temporarily untranslated frame throughout the larger horizontal strips, on slightly narrowed widths. Indeed in those graph coordinates one first subtracts $qXY/L$ before changing variables. The relative angle to the rotating frame is $-\Omega\delta(Y-iL)$, so the scaled height in that frame is
$$
           -\frac{X}{\delta}\tan(\Omega\delta(Y-iL))
              =-\Omega X(Y-iL)+O_C(\delta^2)
$$
through two scaled derivatives on the wider strips, with $X$ now the projected variable. Adding $qXY/L$ gives the desired $qiX$ jets up to the displayed error. All other turns and returns are as before.

In a fixed end-style frame at angle $\theta_i$ put $Z_i=y-y_i$. Use the actual physical model
$$
       V_i(\xi,Z_i)=\Omega\,\xi|\xi| B_o(Z_i/|\xi|).                    \tag{3}
$$
It is precisely zero on $|Z_i|\le 2\kappa|\xi|$ and equals $\Omega\xi Z_i$ for $|Z_i|\ge|\xi|$. As in the axial joining proof, on $2|\xi|\le |Z_i|\le3|\xi|$ blend the latter expression into $\xi\tan(\Omega Z_i)$ by a smooth angular cutoff. After this transition the model is exactly the central helicoid. The difference between the two functions in the transition costs $O(|\xi|^{4-j})$ in derivatives of order $j\le2$. Consequently the principal curvature bound is below $.97$ for small transverse sizes, uniformly in the clock and in large $N$.

On a collar about $|X|=1.5C$ the actual model (3) with this interpolation is precisely the outer match to (2) to the required accuracy. The frame change adds $\Omega X(Y-iL)$ to the rotating scaled height in the limit, with errors $O_C(\delta^2)$ in two derivatives for bounded $|Y-iL|$. In other words, the height in the fixed frame divided by $\delta^2$ equals $U-qiX+O_C(\delta^2)$ with $U$ the variable of (5) of the chain proof. This is (2) after multiplying by $q$ and subtracting $qiX$. Farther away it is just the same helicoid. Thus the smoothing and replacement of Sections 3 and 4 of that proof apply with the same strict bounds. They give the actual arms with their rigid connections and the double cones on the outer collars. The collar and the enlarged horizontal strips overlap on exact planes.

## 3. A return to the shell at physical radius

Simply applying the original outer logarithmic cutoff at a fixed multiple of $\delta$ would give only a shrinking wing. Instead keep each new conical modification to a fixed transverse size, together with a neighborhood of the available plane. We give the joining estimates.

Near each selected station fix a small physical axial interval disjoint from the other station intervals and the end regions. On this interval the original, unmodified outer construction of the axial joining proof is a graph about the axis. Call this graph $u_{\rm old}$. We use it only between the inner collar and the true outside and away from the ends. Immediately inside the start of its logarithmic cutoff, at transverse size about $1.5C\delta$, it agrees with the pure helicoid of rate $\Omega$. Take the old cutoff to start at $1.6C\delta$ as in the chain proof. We can use the horizontal frame of the station throughout a sufficiently short fixed interval about $y_i$, since its angle to the original graph frame is uniformly small there. A narrower collar can be used to absorb the change of transverse coordinate. In this frame write $v_i$ for (3) with its interpolation, extending by the pure helicoid where indicated.

For $|\xi|$ between the collar size and a small fixed transverse upper bound, there is a constant $A$ independent of $N$ such that
$$
      |v_i-u_{\rm old}|\le A|\xi|^2,\qquad
      |D(v_i-u_{\rm old})|\le A|\xi| .                                  \tag{4}
$$
Here derivatives use the physical frame. For $v_i$ relative to the pure helicoid, the bounds follow from homogeneity on the double cone, the transition estimates and exact agreement beyond it. For $u_{\rm old}$ relative to that helicoid, the same bounds in its logarithmic cutoff follow from (1) of the axial joining proof. Beyond the cutoff use the original upper face. Along the axis it has height zero and transverse direction $e_{ry}$, and its local second derivatives are uniformly bounded. The rotation difference $|\Omega y-ry|=O(T\delta)$ is bounded by a constant times $|\xi|$ here. Smoothing errors of the original background can be made smaller than $\delta^2$ in values and first derivatives on these fixed smooth interior charts. Taylor expansion across the axis gives the asserted bounds. A change of frame on the fixed small axial interval preserves them by uniform graph transversality and bounded second derivatives.

Choose a smooth axial cutoff supported inside the station interval, one on a smaller interval containing $y_i$ with a fixed margin. Multiply it by a transverse cutoff equal to one through $|\xi|\le R$, zero from $R e^J$, with derivatives of orders one and two bounded by $A'/(J|\xi|)$ and $A'/(J|\xi|^2)$ for a fixed $A'$. For this purpose take a fixed smooth step in $\log(|\xi|/R)/J$. If $\tau$ is this product, use
$$
                      (1-\tau)u_{\rm old}+\tau v_i
$$
outside the inner collar. It agrees with the installed model on the overlap. Where the axial cutoff is changing and $|\xi|$ is at the inner collar, the conical modification has already ended and the old graph is exactly the same pure helicoid there. In taking the inner match one may use the rotating transverse size in the old construction; it is within a factor arbitrarily close to one of $|\xi|$ by shortening the fixed axial interval and the transverse upper bound.

The extra terms in the graph Hessian are $O(1/J)+O(R e^J)$ by (4), with constants allowed to depend on the fixed station intervals and the old cutoff choices. The lower jets on the two sides differ by $O(R e^J)$, so the curvature comparison has the same error beyond the convex interpolation of the two strict curvature bounds. This last statement follows from the graph formula for the second fundamental form, linear in the Hessian at fixed first derivatives. Fix $J$ large enough and then $R>0$ sufficiently small. In particular $R e^J$ is inside all the prescribed charts and the core of the axial cutoff contains $|y-y_i|\le R$. Now take $N$ large and perform the inner constructions. The strict principal curvature margin holds throughout. Finally restore the ambient translation $P^*(y)$.

The normal-ball argument used for the original chain applies here uniformly. To spell out the order of choices, for fixed station intervals, inner constants and sufficiently large logarithmic lengths the principal curvatures are bounded by a fixed number below one for all sufficiently small $R$ and all sufficiently large $N$ depending on $R$. The modifications outside the shrinking collars cost $O((R e^J)^2)$ in position and $O(R e^J)$ in first derivatives in local graph charts. A failure of the desired embeddedness or radius for arbitrarily small $R$ and arbitrarily large $N$ would give a sequence $R\downarrow0,\ N\to\infty$ with $\delta/R\to0$ and that failure. The surfaces converge uniformly in first jets to the reference shells. Separated points retain the strict old normal margin and close points use the uniform strict curvature bound in a small tangent graph. This contradicts such failure. The same choices make all position errors small enough for the [twelve-mark comparison](R940-twelve-rigid-end-marks-beat-all-reflections-on-a-twisted-shell.md). Hence one may fix a single small $R>0$ and retain the claims for all sufficiently large $N$. All graph formulas vary continuously in two derivatives at fixed construction.

## 4. Material carried by the wings

On $|\xi|\le R$ in the flat sectors of (3) we have the exact motion
$$
             P_i+\xi e_{\theta_i}+(y_i+Z_i)E
$$
through the whole clock. The translation correction is constant there. Near the central strip take the narrowed horizontal return, which reaches into this flat sector on either side because its half-width is proportional to $\delta$ and the sector already has width proportional to $C\delta$ at the overlap. One can follow the center ray $Z_i=0$ all the way to (1), with an open planar neighborhood on both sides. The rectangles in (1) have widths $R/4$ and $\kappa R/4$ each and lie strictly inside that sector. They are actual common Euclidean material domains in the coordinates $\xi,Z_i$. They are outside the shrinking chain for large $N$.

Take each new attachment to be a disk thickening of the center ray and its rectangle with a single joining arc on the corresponding edge of the old ribbon. The two sides at the same station have separate arcs. The station intervals make all these additions disjoint, and each shares the return's rigid labels on an open overlap. Thus the connected assignment is still a closed disk with open margins, and its complement on the sphere is one open disk. The relative label extension of the original chain applies unchanged. The remaining disk still includes the side walls. No common metric on those walls follows from the planar return construction.
