# Whole-time explicit helical return and the initial-diameter budget for the two curved rims

The closed rectifying strip now has explicit phase parameters. It contains the full positive-$x$ oblique boundary of the original translation disk and the matching boundary of its lower reflection. In every construction here the old upper and lower disks are restricted at that cut. The two other free sides of the strip and the rest of the surrounding closed surface are open construction problems. [True strip geometry and material derivatives](R940-one-closed-rectifying-material-strip-joins-both-complete-curved-translation-disk-rims-and-their-two-spatial-mirror-returns.md)

Put $T_0,N_0,B_0$ equal to the true endpoint frame of the upper hard arc, with $B_0=L_\lambda$. Choose $D_0=-N_0,J_0=-B_0$, $Z=-e_z$, and
$$
U={Z\cdot J_0\over1-Z\cdot T_0},\qquad \omega=\sqrt{1+U^2},\qquad
\alpha=\operatorname{atan2}\{\omega Z\cdot D_0,\,\omega^2 Z\cdot T_0-U^2\}.
$$
The sine is positive and the cosine negative. The input satisfies $0<U<1$, $\pi/2<\alpha<\pi$. The tangent indicatrix is the small circle
$$
T(\theta)={U^2+\cos\theta\over\omega^2}T_0+
{\sin\theta\over\omega}D_0+
{U(1-\cos\theta)\over\omega^2}J_0 .
$$
It has $T(0)=T_0,\ T(\alpha)=-e_z$. The endpoint follows by resolving $Z$ in the initial frame, using the definition of $U$ for the $J_0$ component. The oriented material normal equals $-\omega\,\partial_\theta T$ and $B=-J_0-U(T_0-T)$. Thus the signed torsion ratio is $u=-U$ and $B+uT=B_0-UT_0$ is constant. The free arc and its straight extensions are parts of a generalized cylinder.

On $v\in[0,1]$, take $\theta=\alpha(1-\cos\pi v)/2$, $d\ell=\omega\,d\theta/.985+.03\,dv$. This makes the signed physical curvature vanish at both ends. The displacement is $\int T\,d\ell$, and its total uses elementary functions and $J_0(\alpha/2)$, the order-zero Bessel function. Indeed the averages of $\cos\theta$ and $\sin\theta$ under the uniform $dv$ measure are $\cos(\alpha/2)J_0(\alpha/2)$ and $\sin(\alpha/2)J_0(\alpha/2)$ by the integral representation of $J_0$. The bounds use its alternating series at an argument below $\pi/2$. For each fixed material half-length $H$ the two straight lengths $d_0,d_1$ are then given by the two linear endpoint moments. There is no phase shooting. On the first straight choose the auxiliary $u$ linearly from zero to $-U$, and on the final vertical straight restore it linearly to zero. The necessary coordinate margin on the first straight is $d_0-WU$; on the curved part the material speed is one, and on the last straight it is at least one. The actual flat material map is independent of the derivative of the auxiliary coordinate on the straight pieces.

| Width and fixed half-length | Whole-time lower bound for $d_0-WU$ | Whole-time lower bound for $d_1$ | Directed parameter intervals |
|---|---:|---:|---:|
| $1.12,\ 6.87$ | .0123215 | .1614633 | 17 |
| $.55,\ 6.30$ | .0103134 | .1565750 | 17 |
| $.15,\ 5.89$ | .0238913 | .1530589 | 18 |

No interval remained undecided in the 112-bit calculation. The complete material maps are $C^2$ in space and continuous in phase in that topology. The chart boundaries vary continuously, the actual one-sided second jets agree there, and the column factors bounding their denominators stay uniformly positive. The exact metric is $ds^2+d\ell^2$ throughout the closed material period in each design. The absolute principal curvatures of all their soft pieces are bounded by $.985$ from the physical arclength density; the hard cylindrical part has the original smaller curvature. The direct checks saved all true material two-jets at five phases per design. Their largest measured metric residual was at most $1.34\,10^{-15}$ and the measured unit rolling-ball excess was at most $1.56\,10^{-15}$. The latter is a finite spatial check. Run 47681556968, job 146183548883, took 66.302505298 seconds including import. Artifact 16001660112 has 18,665,978 bytes and SHA-256 446918803749d630743964a4e6400106263e37ffeb7b027ac871d54e01df794a. [Construction and directed phase bounds](../scripts/r940_develop_the_explicit_helical_return_of_both_true_translation_rims_and_certify_the_fixed_material_domain_over_the_whole_bending_parameter.py)

**Complete initial diameter.** The distance between any two ruled segments attains its maximum on endpoint pairs, so only the two boundary curves $s=0,W$ of the strip require enclosures. The soft tangent integral uses the explicit small-circle primitive and directed trigonometric sums for the $.03$ remainder. In the original disk, $A_1(x)$ has unit material speed and the displacement $B_1(y)$ lies between $-1$ and 1 in $y$, and between 0 and .0021 in $z$. Convexity of the distance permits the four rectangle vertices for this last displacement. Both reflected disk charts are included. The receiver cylinder contributes only its two endpoint circles. Each location is within .01 in world norm of the enclosed nodes or their admissible convex hull, with the .01 node fill paid separately from the coordinate enclosure.

The coordinate midpoints use exact integers at scale $10^7$, with a verified world one-norm error below .000167. For every unit direction there is an unoriented cubical grid ray $(24,i,j)$, up to cyclic permutation and sign, at angular sine at most $1/(24\sqrt{2})$. To see this, scale its largest Cartesian component to one and round each other component to the nearest $1/24$. The Euclidean distance to the rounded ray bounds the sine times the norm before normalization. The width on any segment in its own maximizing direction is therefore at most the maximum tested directional width divided by $\sqrt{1-1/(2\cdot24^2)}$. The squares of all integer dot ranges and the last low-to-high rounding are checked by integer arithmetic. Lower bounds use only actual sampled nodes on the band and the receiver, omitting artificial bounding vertices.

| Width | Initial diameter with both source disks and receiver | Initial diameter of the actual subset with receiver omitted |
|---:|---:|---:|
| .15 | [9.8797452, 9.9047031] | [8.7199911, 8.8882451] |
| .55 | [10.2494950, 10.2746132] | [9.3657667, 9.3905010] |
| 1.12 | [10.7699004, 10.7952449] | [10.3190212, 10.3441699] |

The measured farthest pairs with all pieces present had one endpoint on the band and the other on the receiver. In the .15 design the upper bound $9.9047031$ is below $2.982138/.3$ for the four original registered samples, all retained at material $y=0$. Their lower bound on marked displacement therefore pays the .3-diameter threshold on this partial assembly. Additional closing pieces must fit the diameter budget. Run 47682110809, job 146185315594, took 2.814753647 seconds including import. Artifact 16000523762 has 125,346 bytes and SHA-256 55818c325f61f9d6f5ba71b16b7c5d8e9d90c7e4d5267806a288f9ddb5b6f942. [Complete directed diameter verifier](../scripts/r940_enclose_the_whole_initial_diameter_of_the_two_rim_rectifying_bridge_from_its_ruled_edges_and_integer_width_directions.py)
