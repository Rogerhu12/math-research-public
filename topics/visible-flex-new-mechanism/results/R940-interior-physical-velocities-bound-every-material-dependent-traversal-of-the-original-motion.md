# Changing the clock separately at each material point of the 40-span motion

**Proved.** Let $F_s$ be the [original 40-span physical movie](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), with its original material coordinates. Set $Y_t(p)=F_{\tau(t,p)}(p)$ for a continuous clock on the material surface and require each $Y_t$ to be differentiable in $p$. At the material point in angular cell 166 and radial cell 66 specified below, traversal of two interior corners on the independent half of the movie requires a uniform squared-speed error greater than **71.35789438969 ppm** against every fixed positive definite metric. Traversal of just five smooth interior times at the same point already requires more than **35.58804856062 ppm**, even if all the original corners and both ends have been replaced. For the five-time conclusion the original spatial and time derivatives must agree locally at the selected levels. The obstructing times can be reached at different new times, with any order or reversals.

## A true time corner preserves its material metric

Fix $p$ and $t$ with $\tau(t,p)=s$. Write $Y_t-F_s=Z$. If the two one-sided velocities $v_-,v_+$ are nonzero, continuity of the spatial shapes and of the one-sided time derivatives implies that every accumulation direction of $Z(q)/|Z(q)|$, $q\to p$, belongs to
$$
  \{-v_-/|v_-|,v_+/|v_+|\}.
$$
This follows by integrating the time derivative from $s$ to $\tau(t,q)$ at the same material point $q$. If the two velocities are not positive multiples, the set contains no antipodal pair. A nonzero differential of $Z$ would exhibit an antipodal pair along the two sides of one material line. Therefore $dY_t(p)=dF_s(p)$, including for clocks with no differentiability assumption.

For two required forms $X,Y$, write $\lambda_j$ for the eigenvalues of $X^{-1}Y$. The least relative error over all positive comparison forms is $\max_j|\lambda_j-1|/(\lambda_j+1)$. The lower bound follows by comparing the two squared lengths on a generalized eigendirection. The midpoint $(X+Y)/2$ attains the bound. At two original interior knots it applies even though the new spatial clocks can give each knot a different traversal time.

## A true smooth time gives a projected form

Use common material coordinates at $p$. Put $T_i=d_pF_{s_i}$, $v_i=\partial_sF_{s_i}(p)\ne0$, and let
$$
 P_i=T_i^\top\left(I-\frac{v_iv_i^\top}{|v_i|^2}\right)T_i.
$$
At a traversal of $s_i$, a world coordinate with nonzero time derivative recovers the old clock locally by the implicit function theorem from $q$ and that coordinate of $Y_t(q)$. Hence the material clock is differentiable at $p$ and
$$
 dY_t^\top dY_t=P_i+\beta_i\beta_i^\top,\qquad
 \beta_i=T_i^\top v_i/|v_i|+|v_i|\,d_p\tau .
$$
For a common metric $h$ and error $e<1$, the two eigenvalues of $K P_i$, $K=h^{-1}$, satisfy $0\le\mu_1\le\mu_2\le1+e$ and $\mu_2\ge1-e$. The last inequality follows by restricting to a nonzero vector annihilated by $\beta_i$. Conversely these inequalities suffice at a single point and time for a choice of the material first derivative of the clock. In an $h$-orthonormal eigenframe, a rank-one addition in the low eigendirection raises $\mu_1$ to $\max(\mu_1,1-e)$.

It follows that the determinant of $(1+e)I-KP_i$ lies in $[0,2e(1+e)]$, hence
$$
 \left|\operatorname{tr}(KP_i)-\frac{\det K}{1+e}\det P_i-1\right|\le e.
$$
For any five selected levels write $D_i=(P_{i,11},2P_{i,12},P_{i,22},-\det P_i)$. If $\sum_i w_iD_i=0$ and some $w_i\ne0$, then
$$
   e\ \ge\ \frac{|\sum_i w_i|}{\sum_i|w_i|}.
$$
This witness uses the actual velocities and spatial derivatives. Its denominator requires no bound on the comparison metric or the clock derivatives.

There is also an exact two-parameter form of the relaxed pointwise problem. For any positive definite $2\times2$ matrix $B$ of trace one set $a_i(B)=\lambda_{\max}(B^{1/2}P_iB^{1/2})$. If some $P_i\ne0$, then the infimum over a common metric and independently chosen clock derivatives at all the selected times is
$$
 \inf_{B>0,\,\operatorname{tr}B=1}
 \frac{\max_i a_i(B)-\min_i a_i(B)}
      {\max_i a_i(B)+\min_i a_i(B)}.
$$
Indeed fixing $B$ leaves the scale of $K=cB$ free. The previous necessary and sufficient eigenvalue inequalities reduce to $1-e\le c\,a_i(B)\le1+e$ for every $i$. This formula concerns first derivatives at the one point. Constructing one spatial clock over the entire material imposes additional differential conditions.

## Physical certificates

The first foot has $\phi=9\pi/26$, angular polynomial coordinate $-9/13$ in cell 166 and radial coordinate $1/2$ in cell 66. The [corner verifier](../scripts/r940_evaluate_two_true_interior_time_corners_at_one_fixed_material_point.py) reconstructs the 43 affine and 28 cubic original links. Their endpoint Bernstein differences give the incoming and outgoing velocities up to positive factors. At knots 1 and 41 the squared sines of the turns exceed $.00130589$ and $.0000213569$. Their true two-form lower bound is 71.3578943896957 ppm. Using knots 5 and 41 still gives 66.6549978775074 ppm. [Pinned source](https://github.com/Rogerhu12/math-research-public/blob/8ee20ef172a48d0c5b96e763ea2d1e0ffdc1d194/topics/visible-flex-new-mechanism/scripts/r940_evaluate_two_true_interior_time_corners_at_one_fixed_material_point.py), [run 49354957859](https://github.com/Rogerhu12/math-research-public/actions/runs/49354957859), job 151886124192.

The [five-time verifier](../scripts/r940_five_smooth_clock_levels_at_one_true_material_foot_price_arbitrary_spatial_time_changes.py) reconstructs position, two material tangents and nonzero physical velocity on the original links. It computes each $w_i$ as the signed determinant of the other four original rows using outward Arb arithmetic. Floating linear programming only proposes the five rows. All three feet have radial coordinate $1/2$. The last two have angular polynomial coordinate zero. The times below use zero-based independent-link indices plus the fraction inside that link.

| Angular and radial cells | Five smooth times | Strict lower bound (ppm) |
|---|---|---:|
| 166, 66 | $13.5,26.5,46.75,47.75,57.75$ | 35.58804856062 |
| 110, 76 | $16.5,38.5,43.25,46.75,57.75$ | 27.18756934802 |
| 46, 22 | $14.5,24.5,42.5,44.25,57.75$ | 30.34919090363 |

[Pinned source](https://github.com/Rogerhu12/math-research-public/blob/5b1df18edc33cd28a0976648cc5880b61969dedf/topics/visible-flex-new-mechanism/scripts/r940_five_smooth_clock_levels_at_one_true_material_foot_price_arbitrary_spatial_time_changes.py), [run 49358251508](https://github.com/Rogerhu12/math-research-public/actions/runs/49358251508), job 151897912243. Both certificates were independently checked. Their scope is a pointwise traversal of the specified original material trajectories and derivatives. A spatial material diffeomorphism or a change of the actual sampled position fields can change the projected forms.
