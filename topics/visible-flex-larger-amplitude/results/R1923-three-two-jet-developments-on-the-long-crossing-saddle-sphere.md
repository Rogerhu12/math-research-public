# Three two-jet developments on a sphere with a long marked intrinsic crossing

**Status.** All three original parameter words completed. The fixed-initial word stopped its prescribed fitting loop at the curvature test and completed both independent physical audits. The two words allowing a changing initial surface improved the three metric rows but failed the target by orders of magnitude. The estimates refer to different concrete trial surfaces from the narrow-collar existence proof of R1919.

## Space and material coordinates

Use the genuine four-turn belt and the two physically yawed saddle disks of R1919, with $\kappa=.0005$, radius $1.2$, upper height $4.795$, $a=.025+.075t$ and yaw $.09+.26t$. Keep their true physical collars, evaluate them at the original material angle, and denote their lifted azimuths by $\theta_o,\theta_i$. In material shoulder coordinates $(u,q)$ take $b(u)=10u^3-15u^4+6u^5$ and $\theta=(1-b)\theta_o+b\theta_i$. Re-evaluate each complete actual port at this common world azimuth. Interpolate their spherical elevations in the same way. This gives a positive-radius representation; the two Cartesian corrections used in the fitting words remain free in all three components. Their two spatial jets vanish at each genuine material seam.

The inverse port angle has no differencing in its derivatives. If its physical azimuth is $\alpha(s,Q)$ and the target is $\theta(u,q)$, then
$$
 Q_i=(\theta_i-\alpha_s s_i)/\alpha_Q,\qquad
 Q_{ij}=(\theta_{ij}-\alpha_s s_{ij}-\alpha_{ss}s_i s_j
 -\alpha_{sQ}(s_i Q_j+Q_i s_j)-\alpha_{QQ}Q_i Q_j)/\alpha_Q .
$$
All six Cartesian position and derivative fields are obtained by the chain rule. The collars use the two true distance arguments $.001\tanh(u/.001)$ and $.018\tanh((u-1)/.018)$. A periodic spline of the actual rim slope extends the radius to first order in elevation, with a smooth bounded increment, before interpolation to radius $4.89$. A complete endpoint audit through both second derivatives found maximum error $3.11\cdot10^{-12}$. Away from the endpoints an independent difference of the actual position checked both first derivatives.

For a finite cloud $P_i,n_i$, testing all ordered normal-chord ratios above a value $z>0$ can use ordinary nearest-point queries. Indeed
$$
 \frac{2r|(P_j-P_i)\cdot n_i|}{|P_j-P_i|^2}>z
$$
is equivalent to one of the two open balls centered at $P_i\pm r n_i/z$, with radius $r/z$, containing $P_j$. A point coincident with $P_i$ cannot give a strict violation. The implementation uses this equivalence to update ordered candidates on the complete sampled closed surface. It independently computes the pointwise principal curvatures from the analytic physical second derivatives. A finite cloud can expose a violation; a continuous lower bound on reach still requires the rest of the surface.

## Original physical returns

Run 48756442242 used the spacetime grids $(5,23,32)$ and $(7,33,48)$ and the respective independent grids $(9,45,64)$ and $(13,65,96)$. The two jointly fitted words used all $46+46$ and $59+59$ iterations. Each time was compared with the same word's actual initial Gram matrix in an initial orthonormal frame. The exact scripts, parameters, output sizes and SHA-256 values are in the [restoration ledger](../notes/r1923-crossing-sphere-restoration.json).

| Word | Actual fine maxima of $|\Delta g_{11}|,|\Delta g_{12}|,|\Delta g_{22}|$ | Initial sampled radius | Largest actual principal curvature | Largest ordered ratio at $r=.997$ |
|---|---|---:|---:|---:|
| fixed eased | 87.79, 6.527, 3.846 | 4.9786 | 64.59 | 57.46 |
| broad | 1.525, .925, .416 | 5.0123 | 163.22 | 408.42 |
| joint | 1.081, .757, .376 | 5.0092 | 173.62 | 111.20 |

The initial physical curvature alone exceeded $18$ on the independently audited fixed word. The two unchanged initial belt marks force $D_0>8.5$, so a fixed initial embedding underlying the movie would require $|\kappa_i|<1.18$. The predeclared $1.2$ guard correctly terminated the fixed-word fitting stage. On the two joint words the actual initial radius also exceeded the design allowance, and the optimizer increased the initial curvature. Their final sampled initial cross-cut values, in the whole surface and in the upper disk respectively, were $(3.475,3.898)$ and $(3.473,3.848)$. These finite samples do not certify the entire cuts after optimization. No word supplied the required global common metric or thick normal tube.
