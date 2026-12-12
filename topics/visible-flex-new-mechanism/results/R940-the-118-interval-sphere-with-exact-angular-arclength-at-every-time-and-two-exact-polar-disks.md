# The 118-interval sphere with exact angular arclength at every time and two exact polar disks

**Proved.** Retain the material sphere, time schedule, constants, nineteen controls and the **same full mixed comparison metric** $g$ as in the [914 ppm calculation](./R940-a-complete-thick-sphere-motion-on-118-affine-intervals-at-914-ppm.md). There is a different continuous motion in $C^2$, now nonlinear in physical time on the intervals, with
$$
 D_0<2.98712,\qquad \operatorname{reach} F_t\ge .298725,\qquad
             (1-.00146)g<F_t^*e<(1+.00146)g .
$$
It satisfies both displacement tests at one time. Its **full first form equals $g$ on the waist for every time**, including angular speed with respect to the fixed material angle. Both end embeddings and the whole central embedding are unchanged. On this motion one can further insert exact polar disks with the very same $g$, retaining the tensor bound, the two displacement tests and a tube of radius .29872. The exact-waist result uses a larger whole-sphere tolerance than the unmodified chord result.

## Actual positions

Use the unscaled coordinates of the linked calculation. Keep its full affine interpolations $X_t$ of cardinal combinations, including its physical values off the waist. Denote by $w_t$ the vector of eight turn coefficients obtained by applying **those same linear weights** to the original turn coefficients, including linear interpolation between the time nodes. Form
$$
 \alpha_t(\phi)=\phi+\sum_{j=1}^8 w_{t,j}\frac{\sin(2j\phi)}{2j},\quad
              O_t'=C(-\sin\alpha_t,\cos\alpha_t,0) ,
$$
where $C=1.0477$, $O_t$ lies in the horizontal plane and is centered by the two axis reflections. Thus on the first quadrant $O_{t,1}(\pi/2)=O_{t,2}(0)=0$. With $d=.08663$ and $e(r)=1-10r^3+15r^4-6r^5$, replace $X_t$ by
$$
       Y_t(v,\phi)=X_t(v,\phi)+
         e(v/d)\bigl(O_t(\phi)-X_t(0,\phi)\bigr),
                    \qquad 0\le v\le d .                             \tag{1}
$$
Elsewhere leave it unchanged. Multiply all positions by the original $\sigma$. The waist reflection is compatible through order two, and the correction and its first two derivatives vanish at $d$. At $v=0$ we have $Y_t=O_t$ and $\partial_v Y_t=L e_3$ since $e'(0)=0$, with $L=2.285732426255858$. Hence the full waist metric equals the common diagonal form $\sigma^2(L^2\,dv^2+C^2\,d\phi^2)$ there. Each original control has this form, so their mixture does too. The radial second derivative has not been changed at the waist. At the initial, middle and final times the correction vanishes identically since the corresponding cardinal combinations consist of one control. The original upper and lower disks are joined as before. Formula (1) is continuous in time in spatial $C^2$.

## The nonlinear time enclosure

Use [the interval script for the new waist](https://github.com/Rogerhu12/math-research-public/blob/b94f57986e692b42c5e9af995837d0c32cce271a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b94f57986e692b42c5e9af995837d0c32cce271a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48957129137, archive 16613776889 SHA-256 6a37e78bc394a943a717ae6a584f43da6f8f002c8667f350a3eb99e691927e9e, restored.json SHA-256 17ce643deb21a6a3f18f2fee76bd6a41668af4d23ef3dc324abdb78a1d3110c7. It uses the original arrow-1.npz of the linked calculation, SHA-256 d42e47d6f1adba6dd8cfc9d06b4b595509417b6bf1fabe0e03ceaf07a2a23544. Only the first eight radial spans require new tests. The 59 independent time intervals use the same integer breakpoints divided by 4320. The other half follows by exchange and reversal.

On any such interval write $s\in[0,1]$ for local time, $q=s(1-s)$ and $\Delta=\alpha_1-\alpha_0$. Write the unscaled position as
$$
              Y_s=(1-s)Y_0+sY_1+qZ_s .
$$
Only the difference between the integrated unit tangent and its time chord contributes to $Z_s$. For a twice differentiable scalar function the difference from its chord divided by $q$ is the integral of minus its second derivative against a positive measure of total mass $1/2$. This follows by integrating the Dirichlet Green kernel $\min(s,r)(1-\max(s,r))/q$ in $r$. The statement extends by limits to the endpoints. Write $n=(\cos\alpha,\sin\alpha)$, $T=(-\sin\alpha,\cos\alpha)$. The angular derivatives of the normalized waist remainder of orders one and two respectively are therefore enclosed by the interval ranges of
$$
        C\Delta^2 T/2,\qquad C\Delta\Delta' T-C\Delta^2\alpha'n/2
$$
on the full angle panel and time interval. For the value, integrate the second coordinate starting at $\phi=0$ and the first backwards from $\pi/2$. Multiply this waist remainder by the radial window and differentiate by the product rule. In particular the modified mixed and angular second derivatives in the normalized test include the same connection terms as for the old fields. The correction is horizontal.

For the endpoints of each chord expand the actual new oval by the differentiated sine and cosine recurrence to degree 15 on 320 panels per quadrant, using the whole-panel last Taylor coefficient. For each of derivative orders zero through two the corresponding differentiated polynomial enclosure follows from Taylor's formula for that derivative, allowing different last-coefficient choices for different quantities. Use the whole-panel integrals to initialize and propagate the two coordinate constants. In forming the reference metric always use the unmodified controls. The endpoint corrections in (1) are formed before the Bernstein products.

Write $W$ for the shared comparison form, $G_0,G_1$ for the corrected endpoint Grams, $D$ for the Gram of the difference of their derivative fields, $A$ for the interpolated endpoint derivative and $B$ for the derivative of $Z_s$ in the material variables. The Gram at the particular time is
$$
 (1-s)G_0+sG_1-qD_*,\qquad
                  D_*=D-A^t B-B^t A-q B^t B .
$$
On an interval use the hull of the two endpoint derivatives for $A$, the enclosure just derived for $B$, and $[0,1/4]$ for $q$. The box for $D_*$ contains the actual value for each real time, even though that value varies and need not be positive semidefinite.

For **each fixed** matrix in this box the expression is quadratic in the formal interpolation variable. Test both signs of the difference from $W$ with pad $.00146 W$, at both endpoints and the five successive middle Bernstein controls on equal subintervals. The actual endpoint tests and the five controls cover all the subdivision endpoints since each interior one is the average of adjacent middle controls. Thus each time is covered by choosing its own $D_*$. For the area and focal tests interpolate the two endpoint position jets both shifted by the common $q Z_s$ jet, while enclosing the Gram separately with $D_*$. These two interpolations need agree with the real position and its Gram only at the particular time being tested. They do so also after restricting the formal interpolation variable to any subinterval containing it. This justifies using the previous cubic Bernstein normal pairings and quadratic Gram subdivision with these interval inputs. Radial subdivision is by de Casteljau, with extra angular subdivision of the endpoint polynomials as needed.

There were 5,789,998 accepted leaves, maximum radial depth nine, extra angular depth four, all 320 panels covered and no failures. The tests include positive vertical derivative, regular area, the cylinder inequality and both focal signs. Outside these spans all the original tests apply. The initial diameter needs no new enclosure since the initial physical surface is unchanged. The original polar heights and all hypotheses of the [full tube argument](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) hold. This proves the geometric and tensor bounds.

## Both displacements and the polar disks

The initial half-axis lengths differ by more than .89707272 in physical units. The final waist exchanges the two. Consider the last nonconstant affine segment of the coefficient path $w_t$, which exists because these two waists differ. At the terminal end of that segment the waist is already the final waist. The two antipodal labels therefore force marked discrepancy greater than $.6\cdot1.49356$ for either alignment sign there and just before it.

On the open segment the waists are pairwise different as sets. Indeed an embedded waist with the two reflections has the fixed axis labels on its axes, by injectivity and equivariance. In this late neighborhood they are the positive intercepts on the first quadrant. The orientation and the constant angular speed determine its parametrization from the first of them. Equal sets would thus give equal tangents and equal continuous normal angles starting at zero, and hence the same sine coefficients. The whole waist is exactly the zero-height section since the height did not change. Consequently the whole images are pairwise different. The [finite-placement lemma](./R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class) excludes congruence with the initial surface except at finitely many of these times. This gives the two simultaneous strict witnesses.

Finally (1) is supported away from either pole. Insert the [two actual polar disks](./R940-exact-isometries-at-both-poles-for-the-actual-metrics-of-the-118-interval-path-and-five-cubic-spheres.md) using this same mixed $g$, with exactly the old polar values and first jets. The local hypotheses are unchanged. That construction is uniformly close in $C^1$ with a strict focal margin, and the same near- and far-pair argument there gives the tube .29872 globally. Choose the disks small enough to preserve the strict diameter and the two witnesses at the time just obtained. The waist metric is left intact. These caps and the waist leave two annular regions to be solved; the full comparison accuracy and fixed refinement are still missing.