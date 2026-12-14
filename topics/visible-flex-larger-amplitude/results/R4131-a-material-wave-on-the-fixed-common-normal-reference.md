# R4131. A material wave through 36 on the fixed common reference

Use R3844's initial map and its realization convention. We specify one finite list of motions, including the comparison motions below, before fixing the common disk radius. This constructs new members on the same reference. It does not change an initial surface once the list has been fixed.

### Data and endpoint fields

Take R4047's exact fast and slow fields, including its original time knots. In addition take H from R3844 and the matrix U from the array `same` of [16730619081](https://github.com/Rogerhu12/math-research-public/actions/runs/49239854820/artifacts/16730619081). Use the stored `pair` of that latter file as additional time knots. Take the columns of U at the endpoints and midpoints in succession, with quadratic interpolation and both endpoint columns retained. For its three spatial coordinates use the R4047 slow convention, replacing the radial knots and exterior ghosts by R3844's nonuniform ones. The three rows of fields give two components of material velocity and one of normal height in nanounits. Add H to this height for the entire arc. Call these additional fields $v,h$ and write $V,D$ for the sum of R4047 and the additional fields, again in physical units.

In [the check](https://github.com/Rogerhu12/math-research-public/actions/runs/49251127580) the old moving wave input and uniform controls agree entry by entry with the R4047 source. The slow controls in the selected case are U, using H from 4075 throughout. In particular the differently fitted height in the 4091 file is not used. Apply R3979's nonuniform extraction with the R4047 angular recurrence and quadratic middle control to each interval. Use the R4047 maxima with additive coefficient allowance $2\cdot10^{-12}$ times 100 plus $2\cdot10^{-12}$ times the largest computed coefficient magnitude. This covers adding H, with both arrays below 50 in absolute value before conversion to physical units. The exact Bernstein contraction and difference argument then applies since every radial span exceeds $.003$. The resulting bounds for $h$ and $v$ through second order are

$$
 h:\ (3.875\cdot10^{-10},1.414\cdot10^{-7},.00006919),\qquad
 v:\ (3.883\cdot10^{-11},7.447\cdot10^{-10},5.159\cdot10^{-8}).
$$
For the common $H$ alone this gives $(3.9314\cdot10^{-10},1.4905\cdot10^{-7},.00007315)$, since the extrema are now taken after contracting the controls to each rectangle.

### Geometry

Write $Y$ for R3524's carrier on 36. Use
$$
 F=Y-dY[V]+DN ,
$$
where $DN$ here denotes scalar height $D$ times the cross-product normal $N$. For clarity put $b=|dY|,\ H_2=|D^2Y|,\ L=\operatorname{Lip}D^2Y$. The first derivative is exactly the R4051 proxy with the combined fields. By R4043, $b<3,\ H_2<8,\ L<10^4$. By the new bounds and R4047, $|V|,|dV|,|D^2V|,|D|,|dD|,|D^2D|$ are less than
$$
 4\cdot10^{-10},\quad 3\cdot10^{-8},\quad .0005,\quad
 6\cdot10^{-9},\quad .000065,\quad 4.5.
$$
Thus even with the additional fields
$$
 |dF-(dY+N\,dD)|<1.6\cdot10^{-7}.
$$
By R4051, using $k=3.0238$ only improves its bound. The loss in $kg_F\pm(\mathrm{II}_Y+D^2D)$ costs at most the new height Hessian bound plus $.000004$, since the change of differential from the additional fields has norm below $1.49\cdot10^{-7}$. Thus the signed surplus stays above $.01212$.

The normal of $F$ differs from $N$ by less than $.00030$ by the projection estimate and stretch above $.219$. For almost every label the difference between its second form and $\mathrm{II}_Y+D^2D$ costs at most
$$
 8\eta+4.5\eta^2/2+
 10^4 |V|+16|dV|+3\eta|D^2V|+
 20\eta|dD|+(100+47000\eta)|D| <.00242 ,
 \qquad \eta=.00030.
$$
Indeed the term with $D^2V$ multiplies a tangent column. Use the weak normal Hessian decomposition of R4055 for the last term. This proof also applies to attenuation of **all** fields together: use the convex combination of the two proxy inequalities less $k|dF-dY|^2/4<4\cdot10^{-9}$ to bound the signed matrix. At the unmodified end the R4051 proof gives the same reserve by omitting its fast term and slow Hessian cost.

Use R3840 difference smoothing uniformly on the finite list. The strict signed surplus passes to $Y+\overline{F-Y}$ and the metric cost can be taken below $.000001$ ppb. Any position on the unmodified path remains exactly unchanged wherever the corrections vanish on the whole chart. The position and regular differential changes are less than $8\cdot10^{-9}$ and $.000066$ on the shoulder, giving the R4055 global support and amplitude comparisons with the same initial slack as in R3844. In detail, the three R3532 bounds $.000381,.00771,.00831$ relative to R2151 may be enlarged to $.000382,.00778,.00831$ using the support on the shoulder alone. These still fit R3995's global comparison. Include the possible $10^{-12}$ radial support adjustment of R4087. At the initial and final times apply R3844 directly.

### Splicing

On the R3844 third motion retain the old entrance and every piece outside 36. Divide its 36 time interval into three consecutive intervals with relative lengths $1/4,1/2,1/4$. On the middle interval run the preceding arc affinely. On the first hold the left carrier fixed and increase the two fields from zero to their left values by the same affine fraction. On the last hold the right carrier fixed and decrease from their right values to zero. The fast and old slow components of R4047 vanish at both endpoints. Each join therefore matches as a map of all material labels in $C^2$, both before and after smoothing. The division can also be applied to the earlier motions with stationary end pieces. No time regularity beyond continuity into spatial $C^2$ is used here.

### Whole prices on this reference

Use the new common bounds above in R3844. The unsmoothed insertion costs below $2.379$ ppb in the original pressure metric, since
$$
 10^9(2\cdot3.0238|H|+3.0238^2|H|^2+|dH|^2/.21^2)<2.379 .
$$
Choose the one disk small enough to retain this strict bound. Thus even the original third motion of R3844 on this reference has true price below $(1.16218+2.379)/(1-2.379\cdot10^{-9})<3.542$ ppb.

For the new third motion, R4055 and R3728 give the original R4047 proxy price below $111$ ppb against the R3524 initial metric. Use a unit direction $w$ of that metric. Across 36, $|dY[w]|<1.00001$ by R3728 and $|w|<1/.219$ by R4043. The change in differential due to the original packet is below $.000261$ on this vector. The new differential increment $J=d(hN-dY[v])[w]$ has norm below $6.81\cdot10^{-7}$. By normality the extra cost in ppb is bounded by
$$
 10^9\left(
 2\frac{1.00001}{.219}(3|dv|+8|v|)+
 2(1.00001)^2 3.0238|h|
 +(2\cdot.000261+6.81\cdot10^{-7})6.81\cdot10^{-7}
 \right)<27 .
$$
This covers the two added stationary-carrier transitions as well, since on them only a scalar multiple of the corresponding end fields occurs. After smoothing and changing the reference the whole price is below $(138.000001+2.379)/(1-2.379\cdot10^{-9})<141$ ppb. Either third motion preserves R3844's first two strict drops since the earlier motions still have true prices above $564-3$ and between $319-3$ and $523+3$, respectively. We do not claim a third drop between the two alternatives.

SHA-256 of the added moving input and the envelope report

    f423d8716933a4d4b09d4e2d71d75a687a5dbe114aa26bf426e52674115e0dc4
    e7d69310f08b6451d7c84d405fd4f865e2f719adb16183c4bf0149bd7c150516
