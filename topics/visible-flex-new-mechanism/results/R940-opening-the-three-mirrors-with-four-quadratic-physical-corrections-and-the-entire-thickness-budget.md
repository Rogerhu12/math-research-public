# Opening the three mirrors with four quadratic physical corrections and the entire thickness budget

**Proved.** Begin with the [equal-area physical sphere](./R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md) $Z_t=H_{\lambda_t}Y_t$ before material registration. Use its world field $U$ and $H_\tau(x)=x+\tau U(x)$. In particular $H_\tau$ fixes the three coordinate planes pointwise. Let $W_t$ be a continuous family in spatial $C^2$ of physical displacements with uniformly bounded $C^{2,1}$ norms and the same reflection and time-exchange symmetries. The displacement may be **nonzero on the three mirrors, at all six axes and in the critical strip**. Write $V_t=Z_t+W_t$ and at each time set

$$
 \sigma=\|d_Z W\|_{\rm op,\infty}\le .0015,\qquad
 \|W\|_\infty\le .000070 .
$$

Here $d_Z W$ acts on the actual unit tangent planes of $Z$. Impose the four linear equations

$$
 \int_{e} T\cdot D_TW\,ds=0\quad(e=xz,yz,xy),\qquad
 \int_Z\sum_{i=1}^2 E_i\cdot D_{E_i}W\,dA_Z=0 .                  \tag{1}
$$

Use one arc in the positive octant of each mirror, its unit tangent $T$, and any orthonormal tangent frame $E_1,E_2$ for the area integrand.

There are continuous symmetry-compatible corrections

$$
 P_t=\operatorname{diag}(e^{z_x},e^{z_y},e^{z_z}) V_t,\qquad
 B_t=H_{\tau_t}P_t,\qquad
 \|z\|_\infty\le 1.76\,\sigma^2,\quad
 |\tau_t|\le 4.16\,\sigma^2,                                    \tag{2}
$$

which restore all mirror lengths and the total area to their values on $Z_t$. These parameters are unique within the indicated bounds. Assume only the **local** curvature test

$$
                      |k_i(B_t)|\le 1/.298684                     \tag{3}
$$

at every point and time. Then the entire corrected motion consists of embeddings with

$$
 D_0<2.986806,\qquad
 \operatorname{reach}(B_t)\ge .298684>.1D_0 .
$$

At one time both $\delta_{\rm mat}>.300075D_0$ and $\delta_{\rm E}>0$. There is an equivariant material registration with a common smooth comparison metric matching the area form everywhere and the full tensor on the mirrors. As in the [interior correction](./R940-a-quadratic-area-correction-for-interior-changes-with-the-entire-thick-sphere-budget.md), shear in the eight disks remains to be controlled. No full-sphere one ppm bound follows from these four scalar equations.

## Three length corrections of quadratic size

Suppress time. The length of an arc after displacement, divided by its old length, belongs to $[1,1+\sigma^2/2]$. For $w=D_T W$, use

$$
 1+T\cdot w\le |T+w|\le 1+T\cdot w+|w|^2/2
$$

and integrate (1). Take the logarithms of the three lengths of $\operatorname{diag}(e^z)V$ as a function $f(z)$. The [diagonal arc formula](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md) applies to immersions. Its Jacobian at zero has rows

$$
 (a,0,1-a),\quad(0,b,1-b),\quad(d,1-d,0),
 \qquad .45\le a,b\le .51,\quad .17\le d\le .83 .                  \tag{4}
$$

Indeed before either calibration the two meridian shares are in $(.46024,.49773)$ and the waist share in $(.18628,.81372)$ allowing exchange. Diagonal calibration with log scales of magnitude at most $.0000332$ changes each share by at most $.0000664$, by the log-length Hessian bound $2$ in max norm. The first area adjustment fixes these arcs. Next, the angle between $T$ and the tangent on $V$ is acute with sine at most $\sigma$. The change of any diagonal entry of their orthogonal line projections is therefore at most $\sigma$. Weighting by the ratio of arc elements in $[1-\sigma,1+\sigma]$ changes the mean of a function in $[0,1]$ by at most $2\sigma/(1-\sigma)$. These bounds imply (4).

Let $J=f'(0)$ and write $(x,y,z_3)=J^{-1}(u,v,w)$. If $-\beta\le u,v,w\le0$, the signs in the inverse matter. Put $D=d(1-a)/a+(1-d)(1-b)/b\ge.49/.51$. Then

$$
 z_3=\frac{du/a+(1-d)v/b-w}{D},\qquad
 x=\frac{u-(1-a)z_3}a,\qquad y=\frac{v-(1-b)z_3}b .
$$

The inverse has row sums one. The third row has one negative coefficient of magnitude at most $.51/.49$, so $-2.041\beta\le z_3\le1.041\beta$. In the first row the only negative coefficient has magnitude

$$
  \frac{(1-a)(1-d)}{abD}\le\frac{1-a}{a(1-b)}<2.5,
$$

and likewise in the second. Thus $\|J^{-1}\|_\infty\le6$ and the answer to these one-sided data has max norm at most $3.5\beta$.

For $\sigma>0$ take $r=1.76\sigma^2$. With $\ell$ the log lengths of the original arcs, iterate

$$
 z\longmapsto J^{-1}\big[\ell-f(0)-(f(z)-f(0)-Jz)\big].
$$

On the closed max ball of radius $r$, each component of the Taylor remainder is between zero and $r^2$ by convexity and the Hessian bound. Use $\beta=\sigma^2/2+r^2$. Then $3.5\beta<r$ and the contraction factor is at most $12r<1$. The same one-sided inverse bounds apply at the solution. When $\sigma=0$ take $z=0$.

## The two-axis area factors

Estimating by separate upper and lower singular values would lose some of the available area correction. The following estimate of each pair sum uses the same linear system at the solution. For instance

$$
 x+z_3=(u+(2a-1)z_3)/a,\qquad
 x-y=(u-v)/a+(v-z_3)(1/a-1/b).
$$

The first has absolute value at most $2.68\beta$, as does $y+z_3$. The second has absolute value at most

$$
 \beta\left[\frac1{.45}+2.041\left(\frac1{.45}-\frac1{.51}\right)\right]<2.757\beta .
$$

Thus $|x+y|=|2w+(1-2d)(x-y)|\le (2+.66\cdot2.757)\beta<3.83\beta$. This proves

$$
                  \max_{i<j}|z_i+z_j|\le1.92\sigma^2 .
$$

The squared area factor of the diagonal correction is a convex combination of $e^{2(z_i+z_j)}$ with weights given by the squares of the complementary unit normal components. Applying the [sharp area remainder](./R940-a-quadratic-area-correction-for-interior-changes-with-the-entire-thick-sphere-budget.md#a-sharp-elementary-area-remainder) to (1) before the diagonal change gives

$$
 \left|\operatorname{area}(P)-A_*\right|
 \le A_*[(1+\sigma^2)e^{1.92\sigma^2}-1]
 \le 23.062\cdot2.93\,\sigma^2 .                                   \tag{5}
$$

Here $A_*=\operatorname{area}(Z)$ and areas still count multiplicity.

## Fourth correction and optional curvature tests before calibration

Use $r\le r_*=.00000396$ and put $q_*=.00000936$. Let $a(\tau)$ denote the area of $H_\tau P$. The first area correction from $Y$ to $Z$ has $|\lambda|\le p=.000021$. Since $|Y|<1.573421$, all intermediate inputs have norm below $1.6$. With $C_1=4.535,\ C_2=48.18$ bounding $\|DU\|,\|D^2U\|$, the total change from $Y$ to $P$ satisfies

$$
 \begin{aligned}
 |P-Y| &\le 1.6p+.000070+1.6(e^{r_*}-1)<\delta=.000111,\\
 \|d_YP-I\| &\le(1+pC_1)(1+\sigma)e^{r_*}-1<d=.001601 .
 \end{aligned}
$$

Here $I$ is the tangent inclusion. By the [uniform derivative comparison](./R940-a-quadratic-area-correction-for-interior-changes-with-the-entire-thick-sphere-budget.md#uniform-positive-derivative-for-the-final-correction),

$$
 a'(0)\ge17.59-23.062\big[
    2(1+d)^2(C_1d+C_2\delta)+2C_1(2d+d^2)\big]>16.336 .
$$

For $|\tau|\le q_*$ the same cross product estimate yields

$$
 |a''(\tau)|\le 23.14\left[2C_1^2+
                 4C_1^2(1+q_*C_1)^2/(1-q_*C_1)^2\right]<23.14\cdot124 .
$$

Hence throughout this interval $a'>16.30$ and $16.30\cdot4.16>23.062\cdot2.93$. By (5) there is exactly one root of $a(\tau)=A_*$ with $|\tau|\le4.16\sigma^2$. It preserves the three calibrated arcs. Both parameter choices are continuous by compactness and uniqueness and respect all the symmetries.

For an alternative sufficient test of (3), apply the focal radius bounds to $V$ **before** the four corrections. A lower radius $R$ there gives the post-adjustment bound

$$
 R'=R e^{-3r_*},\qquad
                 R' \frac{(1-q_* C_1)^2}{1+q_* C_1+R'q_* C_2}.
$$

It suffices to have $R=.29877$, which gives more than $.298688$. At points with either horizontal coordinate of $P$ below $.0499$ in modulus, take $C_1=1.009,\ C_2=6.62$ by the [strip estimate](./R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md#a-smooth-change-with-a-flat-region-at-the-tight-curvature-strip). There $R=.29871$ suffices and gives more than $.298692$. The original critical strip falls within this second test since the corresponding component was below $.034550$ on $Y$. Both tests are optional when checking (3) directly.

## Tube, axis labels and use in an actual search

The [anisotropic flow criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) uses a reference position and oriented normal window of $.0054,.054$. The match for $Z$ costs at most $.000241,.043530$ by the equal-area proof. The extra displacement to $B$ is bounded by

$$
       \Delta=.000070+1.6(e^{r_*}-1)+1.6q_*<.0000914 .
$$

The additional differential change on $Z$ is at most

$$
      (1+\sigma)e^{r_*}(1+q_*C_1)-1<.001547.
$$

As in the derivative comparison this bounds the sine of the normal angle. The angle is acute through the straight interpolation of the differential with the inclusion, so the normal difference is below $.001548$. Thus (3) and the criterion give the asserted embedding and full reach for the entire time interval. The new initial diameter is less than $2.986623+2\Delta<2.986806$.

At the axes the final area correction costs zero. The extra movement of each axis point is at most $.000070+1.6(e^{r_*}-1)<.00007634$. On $Z$ the final gain in the initially short axial half-chord exceeds $.896425+5\cdot10^{-7}$ by the [axis calculation](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md#the-physical-diameter-reach-and-two-displacements-after-calibration). Thus for every half-chord value in the last $5\cdot10^{-7}$ below the new final one the marked displacement is greater than

$$
             .896425-2(.00007634)>.300075(2.986806).
$$

All these values occur by continuity. Choose one outside the radial critical values of the new initial sphere, as allowed by Sard's theorem away from zero. The axis point is critical by reflection, and congruence would preserve the unique inversion center and hence the radial critical values. This proves the simultaneous strict image displacement. The [area and mirror registration](./R940-an-exact-area-form-and-the-sharp-transverse-mirror-comparison-by-material-Hamiltonian-flows.md) applies with the same regularity justification as for interior changes and keeps the axis labels.

For the concrete class $W=s LZ$ with constant diagonal matrix $L$, the mirror integrand in (1) is

$$
               s\,T\cdot LT+(D_Ts)\,T\cdot LZ .
$$

Consequently the geometric corrections have zero first variation along the null space of four explicit rows. This is the constraint used in the [open-mirror graph search](../scripts/r940_unlock_all_three_mirrors_by_four_simultaneous_constraints_and_recover_the_physical_lengths_and_area.py). Its sampled rows and recalibrations use quadrature. They do not by themselves verify (1), (3) or the full-time bounds of this theorem.

## Larger pointwise motion with integral slope bounds

The same construction also works under the following larger displacement and slope bounds. Keep the four exact rows (1), spatial regularity and symmetries. At any one time write

$$
 \rho^2=\max\left\{
    \frac{1}{2A_*}\int_Z\|d_ZW\|_F^2\,dA_Z,\
    \max_e\frac1{L_e}\int_e |D_TW|^2\,ds\right\}.
$$

Replace the uniform bounds on $W$ and its differential by

$$
 \|W\|_\infty\le .000120,\qquad \|d_ZW\|_{\mathrm{op},\infty}\le .0095,
 \qquad \rho\le .0015 .
$$

Only at the initial and final times retain $\|W\|_\infty\le .000070$. The corrections then satisfy

$$
                   \|z\|_\infty\le1.76\rho^2,\qquad
                   |\tau|\le4.30\rho^2 .                              \tag{6}
$$

Under (3) the conclusions hold with $D_0<2.986807$ and the same reach $.298684$ and marked ratio $.300075$. Both sufficient pre-calibration curvature tests above also remain valid.

Indeed in the length estimate the quadratic error is an arc average of $|D_TW|^2/2$. The change of line projection is bounded pointwise by $|D_TW|$, and its mean along each original arc is at most $\rho$. The mean of the absolute change of the speed is at most $\rho$ as well. Hence the change of each share in passing from $Z$ to $V$ is at most $\rho+2\rho/(1-\rho)$ and (4) remains in force. The same argument for $z$ and its pair sums now uses $\rho$ throughout. In the sharp area remainder, integrate $\|d_ZW\|_F^2/2$ directly. Thus (5) holds with $\rho$ and $\operatorname{area}(P)<23.14$.

For the derivative of the last area adjustment, $|P-Y|<.000160$ and $d(p)=\|d_YP-I\|<d=.00961$ pointwise. The mean of $d(p)$ in normalized area on $Y$ is at most

$$
 (1+p_0 C_1)e^{r_*}\left[1+\sqrt2\,\rho
 \left(\frac{1+p_0 C_1}{1-p_0 C_1}\right)^2\right]-1
 <d_1=.002223,\qquad p_0=.000021 .
$$

Here the squared ratio pays for comparing normalized area on $Z$ with that on $Y$, and the factor $\sqrt2$ comes from the Frobenius norm in the definition of $\rho$. In the derivative comparison use $2d(p)$ for the nuclear norm difference of plane projections and $(2+d)d(p)$ for the Jacobian difference from one. With $q=.000009675$ this gives for $|\tau|\le q$

$$
 \begin{aligned}
 a'(\tau)\ \ge\ 17.59
  &-23.062\big[2(1+d)^2(C_1d_1+C_2(.000160))
                       +2C_1(2+d)d_1\big]\\
  &-23.14\cdot124q
   >15.79>23.062\cdot2.93/4.30 .
 \end{aligned}
$$

This proves (6). Substituting $q$ in the preceding focal transfer keeps the two lower radii above $.298685$ and $.298691$, respectively. From $Z$ to the final corrected motion, the differential change is at most $(1+.0095)e^{r_*}(1+qC_1)-1<.009549$, so the added normal difference is below $.009550$. The position change is below $.000142$. Both fit the same matching window even including the earlier costs. At the initial and final times the position change is below $.00009182$ and the axis change is still below $.00007634$. Thus $D_0<2.986623+2(.00009182)<2.986807$ and $.896425-2(.00007634)>.300075(2.986807)$, as required.