# A revised oblique four-strip motion with different angles and an integrated bound for neighboring bends

**Proved.** Change the station, the nine pairs of material angles and the curvature guides of the [exact four transverse joins](R940-four-diagonal-transverse-strips-close-exactly-through-the-entire-opening-of-the-two-pole-meridians.md). The material and frame constructions in that proof apply with the new parameters below. The new eight-holed sphere has the same strict conclusions
$$
 D<9.4,\qquad \delta_{\rm mat}>2.89,\qquad\delta_{\rm E}>.20,
 \qquad \|S\|<1.015 .
$$
It is a $C^2$-continuous family of $C^2$ embeddings on one exact metric. The two sets of oppositely signed normal centers remain separated by at least $2r$ for $r=.944$ on the entire prescribed piece. This includes pairs on two successive oblique bends, where the lower bound on a mixed derivative used for the first construction can now be negative. We give a stronger integrated estimate for those pairs. The existence of a common metric on the eight complementary disks remains open.

## New angles and full parameter continuation

Run [the revised script](../scripts/r940_adjust_the_angle_profiles_of_all_nine_bends_and_check_the_two_signed_center_sets.js) with Node and no arguments. Use $\ell=4.3374829$, $u_0=.5659393$, $\beta=.01+1.37t$ and the nine new pairs in $\texttt{directions}$, starting with $(.0987923,-1.1944897)$. The $25$ rows of $\texttt{guide}$ are at $t=j/24$. All other meridian parameters, the transverse leads of length $.47$, and the half-turn used to close the two halves are unchanged. The map of the angular guides into the actual controls is defined by the same interpolated right inverses and contractions on $6144$ intervals as in the preceding proof. These are new motions of both the free edges and the interior strip points.

Here is the full list of bound changes needed for that proof. The same derivative estimates and arithmetic error allowances apply, since $\ell<4.4$, $|k_i|<1.015$ at the tested anchors, all scalar arguments remain below $1.6$, and $|h_i k_i|<.49$ also for the derivative evaluations. In the previous notation the new bounds are
$$
 \rho<.00000893,\quad \Lambda<.159,\quad S<.001871,\quad B\rho<.000266,
 \qquad \max |k_i|<1.002 .
$$
In particular the curvature correction at each fixed phase from the linearly interpolated controls is below $.000166$ since the maximum row sum is below $18.45$. The position and tangent errors from the left anchors are below $.011$ and $.00214$. The segment lengths are below $.482$, so the along-segment interpolation errors in position and unit tangent are at most $1.005^2(.482)^2/8<.0294$. At the left anchors the endpoint lower bounds are now $X_1>1.5636$, $V_2>.0622$, $X_1-X_2>.0615$ through segment eight, and $V_2-V_1>.1244$ on segment nine. Thus the actual path stays above $X_1=1.52$ and has strictly increasing $X_2$. The strict inequality through the eighth segment survives since $\sqrt2(.011+.0294)<.0615$. The last segment reaches the diagonal strictly monotonically, using the same estimate for its tangent. This proves separation of the center paths as before.

At initial time the successive endpoint maxima are below $4.647$ for radius and $.998$ for absolute height, with initial lead height below $1.011$ separately. Thus $4.70$ and $1.06$ are still strict bounds after accounting for interpolation and corrections. The two meridian endpoints, the polar graphs and the four final equatorial meridian points retain the old estimates. The stated material and image bounds follow by exactly the pole-distance and minimum-width comparisons in the preceding proof. Smoothing and solving again preserves all these strict bounds. In the rounded cylindrical neighborhoods the instantaneous curvature can be kept below $1.005$ in magnitude.

## Full comparison away from adjacent segments

Use the [two-sign comparison proof](R940-a-global-two-sided-rolling-ball-check-on-all-four-nine-bend-strips-and-the-connected-two-pole-surface.md) with the same meridians, piece numbers and transformations. The constant cylinder bound on second derivatives of signed centers remains below $2$ since $1.005(1+.944\cdot1.005)<2$. The grid and distance margins are unchanged. In the time interpolation estimate the error in each signed center from interpolation of its two trials is now at most
$$
             335h^2/8+(4.4+.944)(S^2/8+B\rho)<.00144 .
$$
Neighboring trial centers differ by at most $6h+(4.4+.944)S<.0114$. Hence the lower bound on true separation away from common joints remains above $2r$, by
$$
               \sqrt{(2r+.0045)^2-.0228^2/4}-.00288>2r .
$$

## A mixed-sign derivative can be tolerated at a joint

Use the double integral (2) of the two-sign proof. On one cylindrical segment the cutoff curvature has a single sign. Let $p=.944\cdot1.005$, and use $H=\cos(\alpha-\psi)$ and $b=\sin(\alpha-\psi)$ for this bend. For any subinterval of length $l$ on the forward path, its within-segment contribution to the doubled integral is at least
$$
                  l^2\big(b^2+.086H^2\big).                              \tag{1}
$$
Indeed the two projected curvature directions have dot product at least $\cos(.49)$. Rescale the subinterval to $[0,1]$. For $0\le q\le p$ the remaining triangular integral satisfies
$$
 2\int_{u<v}(1-q(u))(1+q(v))\,du\,dv
   =1+2\int_0^1(2v-1)q(v)\,dv-\left(\int_0^1q\right)^2 .
$$
If $\int q=pf$, the moment on the right is minimized by putting $q=p$ on $[0,f]$ and zero elsewhere, by subtracting the weight at $f$. This gives
$$
             1-2pf+(2p-p^2)f^2\ge 2(1-p)/(2-p).
$$
For the opposite sign reverse the parameter. Multiplication by $\cos(.49)$ gives more than $.086$. This proves (1) without requiring curvature bounded away from zero during the cutoff.

At joint $i$ between bends $i$ and $i+1$ the same multiaffine check as before gives a mixed lower bound $m_i$. Include $i=9$ for the connection to the reflected final bend. For lengths $x,y$ before and after the joint, the total slack is bounded below by
$$
 (b_i^2+.086H_i^2)x^2+2m_i xy+(b_{i+1}^2+.086H_{i+1}^2)y^2 ,
$$
using unit tangential coefficients here. For the lead joint the negative bound is greater than $-.15$ by the new first angle, and the two diagonal coefficients are at least $1$ and $.92$ respectively.

The full run visits $6145$ anchors, makes $7\,951\,630$ initial off-joint comparisons and visits $10\,404\,190$ nodes. The nine mixed lower bounds exceed
$$
       (.764,\ .325,\ .270,\ .246,\ -.103,\ .034,\ .029,\ -.004,\ .066).
$$
At joint five the diagonal coefficients exceed $.241$ and $.137$ respectively, so their product exceeds $.103^2$. At joint eight even the common bound $.086$ suffices. Thus the quadratic is positive on all nonzero pairs of nonnegative lengths. The curvature boxes here include zero, and the allowance $.0002$ for curvature corrections retains strict slack under rounding. This establishes both orders of the normal-ball comparison at all the bends.

As in the earlier two-sign proof the estimates transfer to positive strip widths, small polar perturbations, and the two signed side patches by openness off the diagonal and the strictly positive local focal margins. This gives the simultaneous conclusions on the whole prescribed surface. The two-sign check is necessary for a filling. It does not test whether every intrinsic distance between the given pieces can be compatible with all phases on a closed surface.
