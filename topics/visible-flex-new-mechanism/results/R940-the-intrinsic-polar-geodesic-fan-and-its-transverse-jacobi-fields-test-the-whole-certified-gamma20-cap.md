# The geodesic and transverse Jacobi fields of the complete physical cap

In the original clamped coordinate, $s$ increases toward the regular flat pole and $u$ is periodic. Shoot a true unit-speed geodesic from that pole at angle $\phi$. On the first flat circle the physical distance and the transverse Jacobi scalar are both its radius, the outward Jacobi derivative is one, $u=\phi$ and $p=du/ds=0$. As long as the ray is transverse to the $s$-circles, the entire equation evaluates on the specified $C^2$ physical cap using its position two-jet. In particular set
$$
 v=|F_s+pF_u|,\qquad W=F_{ss}+2pF_{su}+p^2F_{uu},\qquad
 \binom{a}{b}=G^{-1}\binom{F_s\cdot W}{F_u\cdot W}.
$$
Then $u_s=p$, $p_s=pa-b$ and $\ell_s=-v$. The Gaussian curvature $K$ is computed from the same six entries. The transverse scalar satisfies $J_s=-vP$ and $P_s=vKJ$. The launch angle fixes the scale of $J$. Where the polar coordinates are regular, the angular derivative at fixed original radius is $u_\phi|_s=Jv/\sqrt{\det G}$. The code compares this Jacobi value with a separate angular finite Fourier derivative of the complete world ray map.

A ray fan with strictly positive $J$ that crosses every original parallel once covers the entire disk. Each angular map is a degree-one circle local diffeomorphism, since it continues the identity on the flat circle. With that coverage, the metric is $d\ell^2+J(\ell,\phi)^2d\phi^2$ and every radial ray realizes the intrinsic distance from the pole within the disk. A radial target mapping its pole to this physical pole requires a single distance to the seam. At ordinary relative error $\epsilon$, the two extreme seam distances therefore satisfy $L_{\max}/L_{\min}\le\sqrt{(1+\epsilon)/(1-\epsilon)}$. Exact rotational closure additionally requires $J$ to be independent of angle at each common $\ell$, and boundary material registration must match the fixed hard circle. All reported ray quantities are numerical unless the transversality, Jacobi sign and integration errors are enclosed continuously.

For a fixed boundary material point and a true minimizing ray on a regular branch, an infinitesimal world field $U$ vanishing at the seam and pole changes its length by $-\int k_n\,N\cdot U\,d\ell$. The array returned for a complete fan gives this normal load for every angle and radial cell. It is computed on the true physical geodesic rather than a presumed straight material meridian. Subsequent changes of world position must reprice the rays, their Jacobi fields, the focal and signed rolling inequalities, and the full metric.

### Actual cap and pole fan

The 64-angle and 128-angle sweeps both reached the rim. The finer sweep took three fourth-order steps in every defining radial cell. The minimum of $J/\ell$ was $-0.27815988$, the signed rim Jacobian lay in $[-0.45932026,2.47640383]$, and the largest angular slope was $0.146060$. Rim lengths ranged from $5.74197964$ to $6.25782991$. On the common launch angles the largest coarse-to-fine differences were $1.51\cdot10^{-6}$ in length and $5.18\cdot10^{-5}$ in $J$. The independent angular derivative of the full rim map differed from the Jacobi derivative by up to $0.097993$ at the finer angular resolution.

The computed fold defeats the proposed global polar clock on this cap. It also prevents using the full range of these geodesic lengths as a shortest-distance obstruction. A changed physical cap can use the saved full ray trajectories and normal length responses. These two finite evaluations do not give a directed conjugate-point enclosure.

Run 48320034486, job 148359722237, artifact 16294406189 (2,029,586 bytes, SHA-256 `0ff40f257124c2edd4602727500d203a43b90e0f58f500e49e2fd3c6385e7d27`). Source commit `b045da8202800ff6270ef931fb54b91e45f92082`, trigger `41bb6cfbc696da43d2d580e141d315957acaf684`.
