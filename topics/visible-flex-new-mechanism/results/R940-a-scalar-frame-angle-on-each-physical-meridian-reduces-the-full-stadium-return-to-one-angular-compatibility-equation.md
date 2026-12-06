# A scalar frame angle on each physical meridian reduces the full stadium return to one angular compatibility equation

The material annulus carries one prescribed metric $g$ with ordered coordinates $(y,s)$, where $s$ has period $L$. The first boundary at $y=.30$ is the true edge of the moving stadium belt. Its upper circle at $y=1.34$ retains its material labels. Use the actual world coordinates
$$
Y=(r\cos\beta,H,r\sin\beta).
$$
The physical functions $r$, $H$ and $\beta$ may all change independently at the upper edge. We take $r>0$ and $h=g-dr\otimes dr>0$. The latter is the regularity condition for a cylindrical chart on the candidate surface. The two conditions need to be checked over the whole annulus for any rigorous application.

Write $h=(\omega^1)^2+(\omega^2)^2$, with
$$
\omega^1=a\,dy+b\,ds,\qquad \omega^2=c\,ds,\qquad
a=\sqrt{h_{yy}},\quad b=h_{ys}/a,\quad c=\sqrt{h_{ss}-b^2}.
$$
In the orientation of the true hard edge define
$$
\theta^1=\cos\theta\,\omega^1+\sin\theta\,\omega^2,\qquad
\theta^2=-\sin\theta\,\omega^1+\cos\theta\,\omega^2 .
$$
The desired physical one-forms are $dH=\theta^1$ and $r\,d\beta=\theta^2$. The connection of the reference coframe is
$$
\alpha=\frac{(b_y-a_s)\omega^1+c_y\omega^2}{ac},\qquad
d\omega^1=\alpha\wedge\omega^2,\quad d\omega^2=-\alpha\wedge\omega^1 .
$$
Put
$$
B=\frac{1}{r}\left(\frac{r_y}{a}\cos\theta+
                    \frac{r_s-br_y/a}{c}\sin\theta\right).
$$
The two physical forms are closed exactly when $d\theta+\alpha=B\theta^2$. Indeed $d\theta^1=(d\theta+\alpha)\wedge\theta^2$ forces $d\theta+\alpha$ to be a multiple of $\theta^2$. The independent equation $d(\theta^2/r)=0$ sets the multiplier to the derivative of $\log r$ in the direction dual to $\theta^1$.

Starting at the physical edge, integrate ordinary differential equations along each fixed material ray,
$$
\theta_y=-\alpha(\partial_y)-a B\sin\theta,\qquad
H_y=a\cos\theta,\qquad \beta_y=-a\sin\theta/r .
$$
The hard data give the initial $H,\beta$, and $\theta=\operatorname{atan2}(-r\beta_y,H_y)$. Spatial derivatives of the evolving angles do not enter these three equations. The remaining signed compatibility equation is
$$
q=\theta_s+\alpha(\partial_s)-B\theta^2(\partial_s)=0 .
$$
If it holds and the boundary forms match, the ray primitives realize all three entries of the same prescribed $g$. Since the boundary position is a closed curve and its angular winding is an integer, integrating from it along periodic rays also preserves the two required periods.

The signed defect has a direct geometric interpretation. Put $E_H=H_s-\theta^1(\partial_s)$ and $E_\beta=\beta_s-\theta^2(\partial_s)/r$. The radial equations yield
$$
(E_H)_y=-a\sin\theta\,q,\qquad (E_\beta)_y=-\frac{a\cos\theta}{r}\,q .
$$
The true $Y_s$ consequently differs from its exactly orthonormal target by $E_H e_y+r E_\beta e_\beta$. $Y_y$ already has its target components. With
$$
z=\sqrt{g^{ss}}\sqrt{E_H^2+(rE_\beta)^2}
$$
the true relative Gram spectral error is at most $2z+z^2$. Continuous enclosures on the two signed radial integrals therefore certify pointwise metric accuracy. A numerical reconstruction must separately control its material interpolation and the hard trace error; a few samples of $q$ do not give this enclosure.

This representation also explains a possible source of instability in solving only the two radial Gram entries for $(\beta_y,H_y)$. Holding $r$ fixed, write $U=(r\beta_s,H_s)$ and $V=(r\beta_y,H_y)$. The first-order variation with frozen coefficients satisfies $V\cdot\delta V=0$ and $U\cdot\delta V=-V\cdot\delta U$. With $J$ the planar quarter turn, the principal map is $\delta V=-JV V^T\delta U/(U\cdot JV)$. It is a nonzero rank-one matrix whose square vanishes when $U\cdot JV\ne0$. A constant-coefficient march can thus amplify an angular Fourier perturbation linearly in its frequency. This algebra does not assign a specific finite run's error to that mechanism.

The implementation preserves the full material circle, the original high-cap target metric and the same displaced hard jets. Its independent positive radial shape coefficients have fourth-order vanishing traces at the hard edge. The receiving radii and angles remain free. It differentiates one periodic Fourier and radial quintic world position between the fitting stations and measures all three relative Gram entries and both principal curvatures there. The candidate applies to the return between the two specified edges; the polar cap remains a further boundary problem.

## Compute the angular defect from intrinsic second derivatives

Let $E_1,E_2$ be dual to $\theta^1,\theta^2$, with $B=E_1\log r$. Along the radial ODE its full connection is $\alpha+d\theta=B\theta^2+q\,ds$. Taking its exterior derivative and using $d\alpha=-K_h\,\theta^1\wedge\theta^2$ gives
$$
q_y+ac\left[ds(E_1)E_2\log r+ds(E_2)E_1\log r\right]q
   =-ac\left[K_h+\frac{\operatorname{Hess}_h r(E_1,E_1)}r\right].
$$
Indeed $E_1(B)=\operatorname{Hess}_h r(E_1,E_1)/r-B^2+q\,ds(E_1)E_2\log r$, while $d\theta^2=(B+q\,ds(E_2))\,\theta^1\wedge\theta^2$. The two $B^2$ terms cancel. This determines $q$ on each separate ray from its real starting value. A vanishing starting $q$ and vanishing forcing suffice for the whole angle and the two prescribed one-forms to extend.

The forcing requires just the physical initial two-jet and the first two derivatives of the scalar radius. In fact the graph of $r$ over $(M,h)$ has intrinsic metric $g$. If $\lambda=1-|dr|_g^2$, its curvature and Hessian identities give
$$
K_h=\frac{K_g-\det_g(\operatorname{Hess}_g r)/\lambda}{\lambda},\qquad
\operatorname{Hess}_h r=\operatorname{Hess}_g r/\lambda.
$$
The physical initial two-jet supplies $K_g$ through Gauss' equation and the connection of $g$ through the tangential projections of its second derivatives. Taking the difference between the directly differentiated angular defect and this independent scalar transport measures the errors in a numerical discretization.

## The earlier two-entry march reaches the complete receiving circle

Run 47702414661 integrated both velocities before introducing the scalar coframe. It reached $y=1.34$ in every phase on both angular layouts. The two near phases use the selected real nonplanar belt and its four fixed material marks. The macro phase uses the genuine shifted planar belt. Fourteen physical radial variables include a free upper radial trace. The eigenvalue errors and principal curvatures below come from direct differentiation at the half angular stations and three points between successive native radii on the 384-angle independent grid.

| Phase | Initial full Gram error | New full Gram error | New maximum absolute curvature | Independent sites | Job | Artifact |
|---:|---:|---:|---:|---:|---:|---:|
| 0.025 | 0.004048399 | 0.001982137 | 1.01034225 | 313,344 | 146249225579 | 16010105034 |
| 0.1 | 0.008816784 | 0.006199206 | 1.01573858 | 313,344 | 146249225268 | 16008809215 |
| 0.95 | 0.012936354 | 0.007209724 | 1.00935987 | 313,344 | 146249225514 | 16010115621 |

Both directly imposed normalized nodal Gram components are below $1.34\times10^{-15}$ and $5.7\times10^{-17}$, respectively, at the three corrected fine solutions. The normalized angular component still has a substantial error. The same between-station reconstruction of the initial reference itself gives a spectral error below $4.14\times10^{-7}$. Every fine motion branch retained a positive discriminant and positive vertical and angular speeds. Thus the measured failures of the full fixed-metric test already occur in the remaining angular condition. The principal curvature figures here apply only at the evaluated points. The complete cap boundary and every-time reach remain separate requirements.

[Two-entry physical development](../scripts/r940_develop_the_actual_return_with_both_radial_and_shear_metric_entries_enforced_and_one_free_angular_metric_entry.py) · [Independent scalar coframe](../scripts/r940_integrate_a_single_independent_coframe_angle_on_each_physical_return_ray_and_fit_its_remaining_angular_closure.py)

## Three real moving coframes and their receiving circles

Run 47704395690 integrated the single new frame angle on every ray and optimized the remaining angular closure. At $\tau=.025,.10$ the model used the real independently modified hard waist. At $.95$ it used the original shifted macro waist. Each case covered the entire interval $[.30,1.34]$ on both angular layouts. The following maxima use one actual physical curve or surface for each row.

| Phase | Held full Gram error | Held maximum absolute curvature | Maximum angular closure defect | Difference of the two closure calculations | Receiving chords $(D_z,D_x)$ | Artifact |
|---:|---:|---:|---:|---:|---|---:|
| 0.025 | 0.002548274 | 1.016529655 | 0.003513737 | 2.12561e-5 | 2.84653331, 8.65901170 | 16010966131 |
| 0.1 | 0.004821100 | 1.023088101 | 0.007258382 | 1.63564e-5 | 3.29666501, 8.19792185 | 16011090559 |
| 0.95 | 0.011175786 | 1.039083984 | 0.014990477 | 6.19173e-5 | 8.47824547, 3.07598367 | 16011001149 |

The final actual Gram calculation at $.10$ improves on the earlier two-entry evolution. At $.025$ and $.95$ the earlier two-entry construction has the smaller Gram error. Every new transformed metric $g-dr^2$ retained a positive sampled margin, with minimum relative determinant above $.26$. The maximum difference between the actual transverse form error and the independently integrated signed defect was below $3.5\times10^{-6}$ in all three cases. The largest direct six-jet discrepancy at the hard boundary was $3.227\times10^{-5}$ in the macro case. These are finite reconstructed fields. In particular the macro upper edge has two compatible chord lengths but still carries a full relative Gram error above $.011$. The required whole closed metric remains open.
