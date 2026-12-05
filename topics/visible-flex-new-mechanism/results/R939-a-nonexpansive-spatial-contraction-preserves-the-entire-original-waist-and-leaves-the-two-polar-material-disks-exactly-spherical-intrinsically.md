# A nonexpansive contraction of both horizontal and vertical coordinates preserves the complete marked waist

**已证明完整空间映射、硬片与旧路径上界的转移，已计算两个新初体的真实曲率与法球。** Start with the [certified spindle](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md). Its entire image has horizontal radius less than $C=1.485$. In each half take two nonnegative quintic B-spline fields $s,b$ on $[.116,.923]$ with their first three and last three controls clamped to zero. Extend both by zero. Put
$$
 \theta(z)=C^{-1}\int_0^z s(t)\,dt,\qquad k=\cos\theta,\qquad
 l=k\sqrt{1-s^2}\,e^{-b},\qquad f(z)=\int_0^z l(t)\,dt.
$$
These formulas are for $z\ge0$. Extend $k$ evenly, $f$ oddly and set $\Phi(x,y,z)=(kx,ky,f)$. The coefficient bounds $0\le s_i\le .855$, $0\le b_i\le .47$ give $|\theta|<.47$ everywhere and both $k,l>0$. Thus $\Phi$ is a global diffeomorphism, with identical formulas from both sides of the midplane. Multiplying both spline control vectors by a progress parameter from zero to one gives a complete continuous deformation to each listed initial candidate.

The differential is contractive on the whole solid cylinder $\sqrt{x^2+y^2}\le C$. In radial and vertical directions it has block $\left(\begin{smallmatrix}k&\rho k'\\0&l\end{smallmatrix}\right)$, $\rho=\sqrt{x^2+y^2}$, and the remaining singular value is $k$. The determinant of $I-D\Phi^TD\Phi$ on the block is
$$(1-k^2)(1-l^2)-\rho^2(k')^2\ \ge\ \sin^2\theta\,s^2(1-\rho^2/C^2)\ \ge0.$$
When $k=1$ its off-diagonal entry vanishes, so the same conclusion holds at the endpoint. Every previously certified marked path on the initial spindle therefore keeps its length upper bound between the new spatial images of precisely its old endpoints. The native waist and its marked shoulder up to row 23 lie below .116 and are fixed pointwise. The retained cap and an open collar lie above .923 on each reflected half. There $\Phi$ is a Euclidean similarity of ratio $k_\infty=\cos\theta(.923)$, and the actual intrinsic spherical disk radius changes from $1.10$ to $1.10k_\infty$. Any later common-metric candidate using this construction must preserve that **new** material radius. This map alone supplies neither a common metric over progress nor a lower bound on reach.

## Removing the angular quantifier for an arbitrary horizontal matrix

In any horizontal dimension $m$, let $\Phi(x,z)=(H(z)x,f(z))$ and fix a solid section $|x|\le C$. At that height set $l=f'(z)$ and form the $2m$-dimensional matrix
$$\mathcal L=\begin{pmatrix}H&C H'\\0&lI_m\end{pmatrix}.$$
The largest singular value of $\mathcal L$ equals the largest singular value of $D\Phi$ anywhere in the *whole* section. The smallest likewise gives the minimum over the section. To see this, for any tested tangent $(v,t)$ put $q=xt/C$ and $h=t^2-|q|^2\ge0$. Its squared stretch is
$$\frac{|\mathcal L(v,q)|^2+l^2h}{|(v,q)|^2+h}.$$
The number $l^2$ lies in the closed squared singular range of $\mathcal L$. For the upper endpoint test $v=0$. For the lower endpoint take $v=-H^{-1}CH'q$ if $H$ is invertible, or use a horizontal kernel vector if $H$ is singular. Conversely every pair $(v,q)$ with $q\ne0$ is realized at $t=|q|$, $x=Cq/|q|$, with $h=0$. The case $q=0$ follows by taking $t=0$. In particular the exact condition for nonexpansion over the full section is the affine matrix inequality
$$\begin{pmatrix}I&\mathcal L\\\mathcal L^T&I\end{pmatrix}\succeq0.$$
For a given pointwise ellipsoidal input section $x=E(z)y$, $|y|\le1$, replace $CH'$ by $H'E$. No derivative of the bounding ellipsoid enters because the tested differential is that of $\Phi$ on ambient space. A bound on the lower spatial singular value is a local differential statement. It gives the corresponding length bound for each known material path.

For reproducibility, on any tangent vector $v$ of the old actual surface, let $n$ be its oriented unit normal, $J=D\Phi$, and $\bar n=J^{-T}n$. With the positive sign convention on outer convex curvature, the actual forms after deformation are
$$
 g(v,v)=|Jv|^2,\qquad
 \mathrm{II}_{\mathrm{new}}(v,v)
   =\frac{\mathrm{II}_0(v,v)-\bar n\cdot D^2\Phi[v,v]}{|\bar n|},
$$
$$D^2\Phi[v,v]=\left(2k'v_hv_z+k''X_hv_z^2,\ l'v_z^2\right).$$
The optimization recomputed both true signed principal curvatures, both ordered tangent-ball penetrations and the true origin radius. Both pre-existing material layouts participated in the choice of each step. A fresh 31-point integration of the one-dimensional height primitive per interval then repeated the two geometric reads.

| Initial speed seed | Accepted steps / directions | Actual cap scale | Actual pole height | Finer radius | Finer principal curvatures | Finer $-.2821,+.2821$ ball penetrations |
|---:|---:|---:|---:|---:|---:|---:|
| .26 | 6 / 12 | .98461736 | 1.35497245 | 1.41146756 | −3.61849046, +3.61849068 | .00026769, .00014014 |
| .54 | 6 / 12 | .98459040 | 1.35498276 | 1.41146391 | −3.61833836, +3.61833836 | .00030899, .00009878 |

These curvatures exceed $1/.2821$ and both inspected shapes have actual ordered-ball violations on the sampled point pairs. In the second case the farthest sampled point originates near $(.96698,-.00892,1.12209)$ and one of the limiting principal curvatures occurs near $(1.38381,-.01030,.19751)$. The [previous waist-only lower bound](R939-the-largest-tested-native-advance-that-survives-the-initial-path-test-cannot-supply-the-required-material-displacement-on-the-whole-waist.md) pays three tenths of a diameter up to $2.82241$. A finite sampled radius gives a lower bound on the maximum origin radius. Both sampled radii exceed the $1.411205$ origin-ball target obtained from that earlier lower bound. Establishing the diameter itself, or exploiting a stronger material lower bound, requires a separate comparison. No full surface reach or successful endpoint family is claimed here.

Workflow 47546064165, job 145754835460 used 51.648 scientific seconds, including 72 complete physical trial evaluations. The largest fixed-ray, fixed-contact directional finite-difference errors were $2.76\,10^{-7}$ and $5.64\,10^{-7}$. Archive 15942634628, 3,089,403 bytes, SHA-256 `43741795449294e6af1b262929bb4dd34fe937d6dd4e891006f46ebd63a5fe4e`, retains all controls, both full normal and position fields, and both true forms. [Actual spatial map, derivatives and size optimization](../scripts/r939_contract_both_horizontal_and_vertical_coordinates_of_the_certified_spindle_while_preserving_the_complete_waist_and_the_labels_of_both_new_hard_disks.py)
