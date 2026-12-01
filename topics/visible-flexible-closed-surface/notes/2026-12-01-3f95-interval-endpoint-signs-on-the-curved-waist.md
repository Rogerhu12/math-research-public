# Two incompatible endpoint second forms on the curved walls of R436

Status: proved for the stated material points and prescribed physical endpoints. The fitted metric and both complete physical families are those of R436.

Take the material longitude $u=\pi/14$. In the upper curved chart use $x=39/40$, and in the lower curved chart use $x=1/40$. The common outward branch coordinate used by the interval consumer is $v=1/40$. In each chart choose the continuous normal $X_x\times X_u/|X_x\times X_u|$. The following directed bounds refer to the latitude coefficient $N=\mathrm{II}(\partial_u,\partial_u)/g_{uu}$ in that orientation.

| Physical family | Chart | Fixed $K_g$ lower bound | Initial $N$ upper bound | Final $N$ lower bound |
| --- | --- | ---: | ---: | ---: |
| c201492e, 128 spans | upper | .01194867 | −.01526849 | .01416179 |
| c201492e, 128 spans | lower | .01195893 | −.01178886 | .01280537 |
| e8c98584, 256 spans | upper | .01194867 | −.01662427 | .01404243 |
| e8c98584, 256 spans | lower | .01195893 | −.01277315 | .01295472 |

For an exact isometric immersion, Gauss gives $\det(\mathrm{II})=K_g\det g>0$ at the material point. Hence its real symmetric second form is definite, and its latitude coefficient has strict sign. The sign depends continuously on the phase of a family continuous in $C^2$. The table excludes an exact family having these two prescribed endpoint orientations. To refine toward an exact physical family one can change the endpoint shape, including its tangent and curvature. This conclusion concerns the endpoint orientation constraint; no positive lower bound on the maximum first-form discrepancy follows from the point computation alone.

For the numerical part the exact reference uses the stored finite Fourier field and its angular Parseval mean. With $V=X_v$, $U=X_u$, $A=X_{vv}$, $M=X_{vu}$, $D=X_{uu}$, the identities are $E_v=2\langle V\cdot A\rangle$, $G_v=2\langle U\cdot M\rangle$, and $G_{vv}=2\langle |M|^2-A\cdot D\rangle$. The latter uses integration by parts over the full circle. Substituting in $K_g=(E_vG_v/E+G_v^2/G-2G_{vv})/(4EG)$ yields the two deterministic intrinsic tests. The distinct physical fields each supply their own six jets for the extrinsic column. A shift by 14 of 84 angular nodes is exactly the endpoint phase $\pi/3$; the three-node starting offset gives $\pi/14$. Tensor evaluation, the normalization of the chart normal and every interval endpoint are rounded outward.

Use `3f95_strong_waist_rich_curved_orientation_point.py native.npz metric.npz field.npz` with the R436 true native archive 257f7a85…, fixed 53d metric archive 275cc811…, and each correction archive 7cfb848e… or b4b01e5c…. The exact rotational collars on the distinct flat charts remain part of both physical fields.
