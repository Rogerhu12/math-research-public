# Matching entire open exit patches at any finite set of times with one common metric on a moving belt

**Proved.** On the [tilted negative ring](./R940-a-moving-noncharacteristic-belt-forces-both-displacements-under-any-isometric-return.md), prescribe any finite set of distinct times in $[0,1]$. For any finite list of distinct angular marks, after an arbitrarily small common phase choice one can put a positive-width exit patch about **each** mark. At the designated times separately prescribe on these patches arbitrary sufficiently small changes of the realized surface, compatible with the unchanged local intrinsic metric, including independent small ambient rigid motions. One time-independent conformal change inside the strip realizes all the patches, exactly on smaller open neighborhoods. The entrance stays fixed. The whole strip including **all other times** still has a common metric. The perturbation can be taken small enough for the thick closed carrier, with the nonisometric exterior still to replace.

More precisely the free data at each time consist of one position, a frame of its prescribed handedness, and **two functions along the entire exit arc** giving the angular and mixed entries of the normal differential. Arbitrary sufficiently close $C^{440}$ data of this kind are attained. For patch matching, give a smooth nearby isometric target on a neighborhood of that arc and use its data. This exchanges the two roles in the [nonlinear continuous-time trace result](./R940-actual-nonlinear-control-of-continuous-pose-paths-on-the-moving-negative-belt.md). There finitely many angles were specified over a time interval. Here we gain an actual open two-dimensional interface at each chosen time, without any bound uniform as the list grows.

## Separation for a list which may include both ends of the movie

In the notation of the [linear characteristic calculation](./R940-a-bounded-linear-right-inverse-for-continuous-position-and-frame-traces-in-a-moving-negative-belt.md) the starting speeds are the functions
$$
             m_\pm(s,t)=(h\pm\sqrt{.94})/k
$$
evaluated at argument $s+t\pi/2$ in the actual analytic tilt profile. At zero physical profile increment, neither sign has a period strictly between $0$ and $\pi$. Indeed the sine coefficient at angular frequency 2 is nonzero. The $1/k$ term is even and $h\sin(2s)/k$ is positive except at the axes. The two different signs have opposite means since $h/k$ is odd. Consequently all the functions in the given list of signed times are pairwise distinct as analytic functions of $s$. This remains true at sufficiently small fixed positive physical increment. One could even take the increment uniformly small for this distinction: the first complex Fourier coefficient of either sign before the angular shift is smooth in the physical parameter and nonzero at zero. After the shift its phase has time derivative $\pi+O(\eta)$ up to Fourier sign, with $\eta$ the increment. The whole rotation is shorter than $2\pi$ and strictly monotone. The means of opposite signs stay separated.

The coincident values of two distinct functions are confined to finitely many angles. A common arbitrarily small shift therefore separates all the signed speeds at each selected mark. Choose a sufficiently short width $\epsilon$ and work near one such mark $s_*$. We use the scaled $x=(\epsilon-v)/\epsilon$, $y=(s-s_*)/\epsilon$ as before. The scaled exit arc $|y|\le c$ will have a fixed small positive half-width. For $1/3\le x\le2/3$ the backwards characteristic through $(0,y)$ of signed event $i$ has ordinate
$$
                 Y_i(x,y)=y-x m_i(s_*,0)+O(\epsilon)
$$
in every fixed low norm, at its own prescribed time. Choose $2c$ small enough that the tubes swept by $|y|\le 2c$ at these $x$ values are disjoint across the whole finite list of signs and times. Keep slack and choose $\epsilon$ small. The disjointness persists at all the nearby low-norm backgrounds of the nonlinear construction. Domains of dependence of separate angular marks are disjoint by reducing $\epsilon$ further. We make no separation assumption on the rays near their outgoing endpoints.

## Coordinates for compatible arcs

At the exit, where the metric is unchanged, write $f=f(\epsilon)$, $\alpha=f'(\epsilon)$, and let $a,b$ be the angular and mixed entries in the unit frame. Integrate along increasing $s$:
$$
        X_s=fE,\quad E_s=-\alpha W-fa n,\quad
        W_s=\alpha E-fb n,\quad n_s=fa E+fb W .                    \tag{1}
$$
Thus the position and frame at $s_*$ and the two functions $a,b$ determine the whole trace. Use these as coordinates of the exit map, with a local rotation chart at $s_*$. The partial linear inverse that we need is particularly simple. Given variations of these data, vary (1) to obtain the entire variation $Z$ of position and the three infinitesimal rotation components. The two tangential components $U=Z\cdot E$, $V=Z\cdot W$ determine the full data variation uniquely. In fact for $C=Z\cdot n$ and rotation entries $p_1,p_2,p_3$ the equations are
$$
 C=-(U_s+\alpha V)/(fa),\quad
 p_1=V_s/f-\alpha U/f+bC,\quad p_2=C_s/f-aU-bV,\quad
 p_3=((p_1)_s+f b p_2)/(fa).
$$
Hence equality of $U,V$ along an entire arc implies equality of $Z$, the frame variations and, by (1), both shape variations. In the direction of constructing $U,V$ from prescribed data, only the linear ODE of (1) is required. This direction has no derivative loss. Its estimates at two orders $r=12,440$ are the ordinary product and Gronwall estimates, with at most one high background norm times the low prescribed norm at the higher level. All time indices now belong to a finite set.

## One spatial control for all the arcs

At a nearby background conformal factor $z$, linearize the actual exit map in a log conformal variation $P$. The two null directions for each time give the transport equations (4) of the linear characteristic result with source weights $l_i=e^z\sqrt{1+q_i^2}$. The scaled unknowns are the tangent projections divided by $\epsilon$. The desired outputs are two ordinary functions on each exit arc, obtained from $U,V$ above by the two projections and the fixed rescaling. Thus it suffices to solve for those functions. Their norm here is the full $C^r$ norm on the arcs for each sign.

Let $d_i(y)$ denote such desired scaled outputs. Extend them linearly to $|y|<2c$ with compact support and bounds at both orders as in the nonlinear trace proof. Let $\chi(x)$ be a smooth unit-integral function supported inside the middle third. Prescribe the **single** function
$$
            P(x,Y_i(x,y))=\chi(x)\,d_i(y)/l_i(x,Y_i(x,y))           \tag{2}
$$
on the disjoint characteristic tubes and zero elsewhere. Smooth cutoffs in the extensions ensure that the definitions agree with zero outside. The denominator and $Y_i$ are evaluated at the background and the corresponding fixed time. This defines a function of the two material coordinates alone.

For the uncoupled integral of the direct metric term (2) gives the desired output exactly along each characteristic, with no frozen-speed approximation. For the full system the remaining zero-order coupling has a factor $\epsilon$ in scaled coordinates. The construction of (2) uses compositions, inverses of scalar coordinates with derivative $1+O(\epsilon)$, and a weight bounded away from zero. Thus, with $H=1+|z|_{458}$, the error operator $D_z$ on output functions after using (2) satisfies
$$
    |D_z d|_{12}\le C\epsilon |d|_{12},\qquad
    |D_z d|_{440}\le C_{440}\epsilon |d|_{440}
                             +C_{\epsilon}H|d|_{12}.
$$
For detail, in the scaled variables the high derivative on the extended data in (2) is multiplied only by low flow and weight bounds. Terms with high derivatives on those coefficients cost at most $C_\epsilon H$ times the low data norm by interpolation. The integral along the coupled rays has the same two-level bounds since the characteristic ODE flows have those bounds. The solution equals the direct integral plus $\epsilon$ times integration of the solution against the zero order coefficients. Absorb the low term and then the high term, as in (4) of the nonlinear trace proof. The coefficient of the highest data norm is uniform before fixing $\epsilon$, using scaled exit coordinates and the fixed extension window in those coordinates. Inverting $1+D_z$ by the two-level series gives a true right inverse of the derivative, supported inside the middle third. Undoing the scalings only changes the constants with fixed $\epsilon$.

## Nonlinear realization and positive-width identification

For the map with coordinates (1), the estimates (1),(2) of the nonlinear continuous-time result now hold with the ordinary norms at orders $12,440$ on the two functions and Euclidean norms on the initial position and rotation coordinates, maximized over the finite list. The forward estimate there was proved for the entire shape system and frame in all variables before evaluation at the exit. Restriction to an arc at a fixed time is bounded in these norms. The change from data to tangent components by the variation of (1), followed by (2) and the coupled correction, gives its derivative inverse with the same two estimates. In particular the right-inverse direction never requires differentiating an arbitrary prescribed position path to reconstruct a shape tensor. Applying the explicit smoothing iteration of that result, with exactly the same powers and support margins, yields a single $C^{30}$ log conformal factor realizing the small prescribed changes **exactly**. Equation (1) gives the required position and frame at every point of the arcs.

Finally, if the assigned data are those of an isometric patch for the original negative metric, the transverse Codazzi system is strictly hyperbolic on both sides of the exit, and the metric there is unchanged. Both solutions have the same two Cauchy functions by construction. They agree on a smaller open neighborhood of a strictly interior subarc. Indeed the difference satisfies a linear two-speed system with bounded zero order terms, so integration along characteristics in a shrinking interval and Gronwall give zero, both forwards and backwards in the transverse variable. The matching position and frame then give equality of the surfaces in the prescribed world coordinates. This gives true patch replacement at the selected times, with the rest of the time interval determined by the same metric evolution from the entrance. The unchanged open central zone and the exterior gluing preserve the carrier bounds as in the nonlinear trace proof. Neither the controlled widths nor the smallness neighborhood have been kept uniform over increasingly many times.
