# A common enclosing ball for the complete initial scale-four sphere

For the [fixed scale-four reference](R938-a-complete-marked-reference-sphere-with-a-large-bending-disk-and-one-frozen-metric.md), the complete initial mathematical surface lies inside the sphere centered at $(0,0,-.46)$ of radius $1.341$. In particular $D_0<2.682$. The fixed spatial radius $.2682$ thus suffices for the requirement $.1D_0$. This is an outer bound on the true initial diameter. The terminal diameter, the diameter of other rigid placements, and the reach of a deformed surface do not follow from it.

The wall has initial planar radius $R=1.005$, quarter radius $.30$, full turn angle $\pi/2$ and ramp width $e=1/256$. Denote its integrated horizontal and vertical displacement by $c(s),j(s)$. For the analytic curve let $\theta$ be its actual tangent angle. The measure $ds-.30d\theta$ is nonnegative and its total mass over the quarter is $e$. Integrating the two velocity components gives
$$
 c(s)\le .30\sin\theta+e,\qquad j(s)\ge .30(1-\cos\theta).
$$
For the Hermite velocity through the mathematical position data, the [uniform component comparison](R938-motion-forced-on-the-upper-hard-cap-of-the-scale-four-reference.md) is below $.00061$ and the quarter length is below $.476$. Thus an additional $.00030$ on either side covers the primitive error. The horizontal or vertical end displacement is below $.305$ and above $.2997$. For the finite binary primitives, the [19 public coefficient comparisons](../notes/2026-11-30-r938-nineteen-exact-comparisons-for-the-real-upper-cap-meridian.md) also give these endpoint bounds and nonnegative quarter velocity controls. The new degree-twelve test below verifies the actual correlation of the two coordinates; the older endpoint comparisons alone did not assert it.

In the complete initial field the mild generator changes $x$ by less than $.00001$, and changes $z$ by less than $.00441$, including the lower marks. Indeed $|x|<1.311$ on the unbent surface. The generator starts at $-.1$; its horizontal velocity differs from one by less than $.000006$ and the magnitude of its vertical velocity is below $.0031$. Its two endpoint extensions obey the same estimates. Integrating over length less than $1.412$ gives the claimed allowances because both cutoff weights lie in $[0,1]$ and each tiny mark has magnitude below $2^{-30}$. The other horizontal coordinate is unchanged; the horizontal radius therefore increases by at most $.00001$.

On the upper quarter the untranslated height is $h\cos(2p)-j(s)$, $h=.34/4=.085$, and the radius is $R+c(s)$. After adding $.46$ to the height and allowing the initial mild displacement this coordinate remains positive, since $.46-.085-.305-.00441>0$. On the lower quarter the centered height remains negative. On both quarters the horizontal radius and absolute centered height are at most
$$
 R+.00001+c(s),\qquad .550-j(s).
$$
With the mathematical bounds above they are at most $1.010+.30\sin\theta$ and $.251+.30\cos\theta$. The triangle inequality gives
$$
 \sqrt{(1.010)^2+(.251)^2}+.30<1.341 .
$$
For the real stored quarter the strict finite-coordinate comparison is the same enclosing radius applied directly to $(1.005011+c(s))^2+(.550-j(s))^2$. The additive $.000011$ exceeds the horizontal allowance and the binary rounding of $R$.

On the intervening side, the height $h\cos(2p)(1-V)-j_e-(s-k_1)$ decreases for every $p$, where $j_e$ is the terminal quarter rise. Indeed $0\le V_s\le(32/31)/(1-2j_e)$, so $h V_s<1$. Thus the absolute centered height, including the mild bend, is below $.251$ by the endpoints $\pm h-j_e$ and $-1+j_e$. Its radius is below $1.311$. This part fits because $1.311^2+.251^2<1.341^2$. The upper cap and transition have radius below $1.013$ (their radial cubic coefficient divided by $16$ is smaller than $.1/16$) and absolute centered height below $.57$ by the degree-eight height controls. The lower marked disk has radius below $1.006$ and absolute centered height below $.545$. Each of these two rectangles also fits strictly. The two poles are included by continuity.

The coefficient program reconstructs exactly the specified binary quarter primitive, subtracts its own initial value, and writes all 13 rational Bernstein controls of the displayed squared sum on each of its 48 actual intervals. Positivity of every gap below $1.341^2$ proves the bound throughout all these intervals without sampling between controls. The source does not perform a new surface search. Its physical application to this binary initial sphere uses its actual public return along with the previously verified mild-bend data. This enclosing ball can be reused at every time for the target radius tied to $D_0$, since the new upper-pose and shoulder fields keep the initial surface.

## The actual finite-coordinate return

[Public run 46483520697](https://github.com/Rogerhu12/math-research-public/actions/runs/46483520697), job 142076877087, completed on 2026-11-30. All 624 rational controls on the 48 intervals passed. The minimum strictly positive gap below the squared radius was
$$
\frac{64282590749609025785346958703641331732897}{6972078301255261708231867629568000000000000},
$$
attained at interval 29, control 7. The exact comparison used squared limit $1798281/1000000$. The primitive bytes have SHA-256 `55826758c32c35573f392cc9737bd50436576c0396a6424628de5a9899d9405e`; the computed control table has SHA-256 `2cb093720d9878171bb025988abdc0cd707eda0aa97ac2fb26ad6d8eaa290604`.

The new calculation used 30,559,990 ns of exclusive scientific processing. Its [34,713-byte official archive](https://github.com/Rogerhu12/math-research-public/actions/runs/46483520697/artifacts/15409141793) has SHA-256 `104861212e6d349e76a11e004d852aa29ad484cfd1da0c161ea91340430556dd`. Together with the complete-surface bounds above and the reused initial mild-generator comparisons, this proves $D_0<2.682$ for the actual finite initial reference as well. The fixed radius $.2682$ is sufficient for the required $.1D_0$; no deformed reach bound is inferred.
