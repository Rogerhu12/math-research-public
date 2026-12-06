# A flat neck in one complete capsule roof allows its two whole curved lobes to turn on the same material metric

Take the initial closed material annulus $\Gamma_1$ and its planar inner offset $\Gamma_c=\Gamma_1-RN$, $R=1.001$, from [the transverse roof construction](R940-a-complete-transverse-cylindrical-cap-lengthens-the-shortest-route-between-opposite-material-marks-and-carries-eight-true-common-metric-patches.md). The open cylindrical belt and the eight prescribed mixed-curvature patches keep their material points. Replace the circular cross-section of the initial cap by the following convex region in the $yz$ plane. This changes the initial cap metric and requires its own material distance table.

## The complete initial sphere and the distance between its opposite marks

Put $a=.20$, $e=.0004$, $b=3.2198$. For $d=|z|-a$, set
$$
m(z)=
\begin{cases}
0 & d\le0,\\
eJ(d/e)&0<d<e,\\
d-e/2&d\ge e,
\end{cases}
\qquad J(t)=t^4(5/2-3t+t^2).
$$
The cross-section $C_b=\{(y,z): y^2+m(z)^2\le b^2\}$ is convex because $m\ge0$ is convex. Indeed $J'$ is the increasing quintic smoothstep. The set contains the radius-$b$ disk and lies in the concentric disk of radius $b+a+e/2=3.42$. For the latter inclusion, use $m\ge(|z|-a-e/2)_+$ and the triangle inequality. On the range $|z|\le3.40851$ of the actual planar core there are two smooth graphs $y=\pm H(z)$, $H=(b^2-m^2)^{1/2}>0$. The vanishing of the first two derivatives of $J'$ at the joins supplies more than the two derivatives of the physical surface needed here.

Let $K$ be the intersection of the cylinder over the planar region bounded by $\Gamma_c$ with the cylinder over $C_b$, using the $xz$ and $yz$ projections respectively. The initial sphere is the boundary of $K+R\overline B$, followed by the same actual small ambient deformation $M_1$ used to generate the eight prescribed material patches. The cap normals still make an angle at most $\pi/2$ with the adjoining outward wall normal: the $z$ component of the convex-section normal has the sign of $z$, and the actual upper and lower planar boundaries have outward vertical components of the corresponding sign. At the join, the coefficient of the wall normal in a unit positive combination of the two normals is at most one. The wall's exterior ball inequality of radius $R+1.003$ and the support inequality of the convex cylinder therefore apply to every normal of the intersection. The complete parallel boundary has two-sided normal radius at least $R$. The intersection retracts by its interval fibers onto the same enclosed planar disk, and its rounded boundary is an embedded sphere. The estimates $\|DM_1-I\|<.000482$ and $\|D^2M_1\|<.001923$ now give normal radius greater than .99763. The original bound $2(R+\sqrt{2.027^2+3.42^2})$ and the displacement in the third coordinate at most .00018 give diameter below 9.95350. The second coordinate map is a contraction.

The opposite material points on the belt have coordinates $(\pm X_{\max},0,0)$. As in the circular construction, the two planes $x=\pm c$ with $c\ge1.999$ meet the original planar core in a segment containing $[-3.38049,3.38049]$ in $z$, and $X_{\max}-c\ge1.004$. Here each of these planes thus cuts $K$ in a set containing a full radius-$b$ disk in its $yz$ plane. On the parallel sphere the crossing point of any material path has transverse radius at least $R+b$. This gives the unperturbed path lower bound $2\sqrt{1.004^2+(R+b)^2}+3.998>12.67513$. Applying $M_1$ leaves it greater than 12.66902. The two test planes also give an initial diameter lower bound $2(R+\sqrt{1.999^2+b^2})(1-.000482)>9.5771$ by opposite support of the radius-$R$ balls.

With arbitrarily small geometric and first derivative losses one may take a $C^2$ initial sphere, preserving the belt, the eight prescribed strips on compact subpatches of their smooth domains, and any compact subpatch in the smooth roof interior. Thus the initial radius can exceed .9975, the diameter is below 9.95352, and the intrinsic distance still exceeds 12.668. The corresponding terminal horizontal chord of the softened annulus is greater than 11.95 and stays below 12.0947 at all times. In particular any eventual closed family retaining these endpoints will have an unmarked image separation greater than $(11.95-9.95352)/2=.99824$ in the quotient by all Euclidean motions. The annulus's separate four-point material bound exceeds 3.01089. [Relative smoothing theorem](R940-a-complete-positive-reach-initial-skin-can-be-smoothed-relatively-to-its-actual-hard-open-patches-with-arbitrarily-small-geometric-loss.md)

## One common metric on the entire two-lobe roof

Let $v$ be arclength on the physical upper profile of the new capsule after rounding and $M_1$, increasing with its height parameter $z$ and zero at $z=0$. On the physical material domain the roof metric is $dx^2+dv^2$. At $|z|<a$ the rounded profile is a straight line, with $v=z$. For $|x|\le d_0=.80$ the entire section of this roof is in that flat open piece. In fact its maximal core height is
$$2.019-\sqrt{2.004^2-.80^2}<.18161<a,$$
by the exact circular portion of the upper annulus at its neck. The independent lobe rotations below exploit this strict inequality for the whole section.

Choose a $C^1$ angle $\alpha(x)$, constant up to and beyond $x=\pm d_0$, with $\alpha'$ continuous and zero at those joins. Write $T=(\cos\alpha,\sin\alpha,0)$, $P=(-\sin\alpha,\cos\alpha,0)$ and $A(x)=\int_0^x T(s)\,ds$. On $|x|\le d_0$ set $Y=A(x)+v e_z+T_0$, where $T_0$ is a constant translation. On each complementary lobe use its own sign $j$ and end station $d_j=\pm d_0$, and set
$$
Y=A(d_j)+(x-d_j)T(d_j)+P(d_j)y_j(v)+e_z z_j(v)+T_0,\qquad
(y_j',z_j')=(-\sin\beta_j,\cos\beta_j).
$$
Set $y_j(0)=z_j(0)=0$ and require $\beta_j=0$ on $|v|<a$. The two charts agree to order two on each end of the strip. All terms have $Y_x,Y_v$ orthonormal in their own regions, so the first form on the whole original material domain is exactly $dx^2+dv^2$. The principal bend magnitudes are $0,|\alpha'|$ on the middle and $0,|\beta_j'|$ on each lobe. At the initial phase take $\alpha=0$ and use the actual arclength angle of the initial capsule profile on each lobe. This recovers the marked initial embedding up to the fixed translation. Rigid motions at each phase preserve these identities. Reflection in $y=0$ gives the other cap with its original marking.

The source evaluates the entire six-jet on the fixed $(x,z)$ material chart and the new initial wall, fans and both roofs. Its numerical proof-of-concept uses the same arclength angle function on the two lobes and permits their two end frames to turn by different angles. The remaining surface pieces still need one common metric and true $C^2$ matching throughout the motion. The first form statement on the roof alone does not give a global normal-radius bound for its later placements. [Source](../scripts/r940_develop_a_whole_capsule_roof_on_two_independently_bending_lobes_and_rebuild_its_initial_material_distances.py) · [initial reference computation](https://github.com/Rogerhu12/math-research-public/actions/runs/47683274732)

The original numerical read used 36,836 actual vertices, 2,935,422 undirected edges and 4,284 material receivers. The opposite marked path was 13.61288155. A genuinely turned trial, with peak bend .867724, retained its complete roof Gram to $7.11\cdot10^{-14}$ on the checked nodes. All six initial Cartesian jets were recovered to at most $5.69\cdot10^{-14}$. Archive 16001438445 has 198,035,378 bytes and SHA-256 `2b5122b8c3aa97190d47e684fe08c36b5c5f3f88be05984547e804bd9c3e8a71`. The straight initial return wall forces further material positions in the terminal state. The two propagated positions and their shorter initial route across this same cap obstruct exact completion while these initial flat strips are retained. [Return-ruling verification](../scripts/r940_enclose_the_two_flat_wall_rulings_and_the_complete_capsule_roof_shortcut_on_the_softened_annulus.py)
