# An exactly isometric material band joins the bending saddle to a spherical cap through the entire intervening rounding

There is a closed reference with an exactly isometric open band reaching all the way from a negative-curvature material disk to a rigid spherical material disk. A plane quadrant of the same analytic saddle carries the center and orientation of the receiving sphere. The shared band includes the complete angular interval through the circular rounding. The remaining material is a disk. The literal first metric of this reference gives a short path across a different rounding and cannot serve as the metric of the requested full motion.

## The physical input

Set $S=.92$, $A=.075$, $l=\pi/4$ and $m=10^{1-2t}$ for $0\le t\le1$. Define $f(x)=A\sin(2x)$ on $[-l,l]$ and continue it by the corresponding constants on the two exterior rays. The vanishing of $f'$ at both joins makes the position below $C^2$. In native coordinates the two generators have derivatives
$$
 S\big(\sqrt{1-m^2f(x)^2},0,mf(x)\big),\qquad
 S\big(0,\sqrt{1-f(y)^2/m^2},-f(y)/m\big).
$$
Their sum $F_m(x,y)$ has first fundamental form $S^2(dx^2-2f(x)f(y)dxdy+dy^2)$ throughout its common material plane. Its outward normal points downward. Write $U,V$ for the two normalized positive-quadrant generators, $D=\sqrt{1-A^4}$, and choose the world axes $U,(V+A^2U)/D,(U\times V)/D$ with origin at $F_m(l,l)$. In this frame the whole positive plane quadrant is stationary. The two plane labels are $S[(x-l)-A^2(y-l)]$ and $SD(y-l)$.

In that frame let $c=(-.95,-1.25,-.10)$, $b=1.85$, $R=.465$. The core is the intersection of the closed ball $\overline B(c,b)$ with the epigraph of the inward parallel $F_m-RN_m$. The physical body is its outer $R$-parallel. The graph has global native horizontal Hessian norm below $1.95$. Each diagonal entry is bounded by
$$
 \frac{2k}{S}\max_{0\le u\le1}\sqrt{\frac{1-u}{(1-k^2u)^3}},\qquad k=.75.
$$
Taylor's inequality at every pair of graph points gives reach greater than $.51$ for the entire native graph. Its inward parallel has an exterior rolling radius $R+.51$, and its physical horizontal projection is invertible since $1.95R<1$.

For each possible intersection of the inward graph and core sphere, the interval evaluator proves $(F_m-c)\cdot N_m>-.50$. At such an intersection $q$, write $n_b=(q-c)/b$ and $n=N_m$. Thus $n\cdot n_b>-(R+.51)/b$. For $Y$ in the core, $n\cdot(Y-q)\le |Y-q|^2/[2(R+.51)]$, while $n_b\cdot(Y-q)\le-|Y-q|^2/(2b)$. A unit mixed outward normal $w=\alpha n+\beta n_b$ has $\alpha-\beta(R+.51)/b\le n\cdot w\le1$. This proves the same exterior-ball bound for the full normal cone. The $R$-parallel has reach at least $R$. Every core normal has positive support about $c+1.64 e_z^{\mathrm{native}}$ in the appropriate phase. The resulting closed body is a ball. Its initial diameter is at most $2(b+R)=4.630$.

## A full transverse material band

The lower prescribed rectangle $[-.72,.72]\times[-.75,.75]$ and the displayed continuous positive-width diagonal corridor $x\simeq y$ from $-1.35$ to $.82$ survive on the actual boundary at all times. The certificate encloses their inward centers in $|F_m-RN_m-c|<1.84$. In the positive planar quadrant the inward graph is $z=R$. It meets the core sphere along a true circle of radius $k=\sqrt{b^2-(R-c_z)^2}$. At azimuth $\phi=\arg(.6+.8i)$ the contact lies at horizontal world coordinates approximately $(.107,.159)$. For every $|\phi-\arg(.6+.8i)|\le.01$ the entire radial planar sector to that edge remains in the genuine material quadrant. Its overlap with the upper end of the diagonal corridor is open.

The two normals at each such contact are the fixed downward plane normal and the fixed core-sphere normal. The entire shorter arc of the radius-$R$ normal circle between them gives the actual boundary. This is one fixed world parametrization, including both ends of its angular interval. Its upper side continues on the sphere. Raising the core height there by $.025$ preserves the positive quadrant, as checked by projecting onto the inner plane along the native upward vertical, whose component along the mounted vertical is $>.65$. A narrow spherical arc strip then reaches the direction $W=(.58,-.325,.75)/|(.58,-.325,.75)|$. The interval proof excludes the entire moving core edge from this strip and from the spherical cap of angular radius $.025$ about $W$. Connectedness and the first retained spherical station put the whole patch on the correct side.

The assembled material disk includes a real open collar from the deforming saddle through the entire free width to the rigid spherical patch. Its metric is independent of time. At the stationary circle-rounding transitions the raw outer parallel is $C^{1,1}$. These transitions can be smoothed once in the shared stationary frame on slightly narrower angular sectors, with stationary open overlap at both ends. Away from that strip use a relative smoothing of the full positive-reach surface preserving the indicated smooth hard patches. With sufficiently small smoothing the retained band has fixed $C^2$ geometry through its originally nonsmooth joints, the whole reach exceeds $.464$, and the initial diameter is below $4.631$.

## The displacement and the remaining disk

Put $P_m=F_m(-1.35,-1.35)$ and $Q=c+(b+R)W$. Their initial and terminal physical chords are about $1.15148834$ and $4.04833269$. Interval evaluation gives a difference exceeding $2.88$, hence a material displacement greater than $1.44$ after arbitrary rigid alignment, including reflections. The initial surface contains a point within $.44$ of $c$, while the entire terminal surface has distance at least $.50$ from $c$. On the graph Gaussian curvature is nonpositive. Every mixed rounding has a normal-circle direction of absolute normal curvature $1/R$. Consequently only the retained spherical open part can be a sphere of radius $b+R$. Any congruence between the raw surfaces would fix the distinguished center $c$, contrary to these radial distances. Noncongruence survives sufficiently small Hausdorff perturbations of the two compact surfaces.

On the opposite *negative* planar quadrant, the radial edge determined by the plane projection of $P_0-RN_0$ is still a true sphere/plane contact. The evaluator checks its actual lower labels remain below $-\pi/4$ in both directions. If the two normals there are $N$ and $n_b$, take the rounding point $M$ with outward normal $(N+3n_b)/|N+3n_b|$. Both $|P_0-M|$ and $|Q-M|$ are below $.72$. The short-chord reach bound applied twice gives
$$
 d_0(P_0,Q)\le2R\arcsin\frac{|P_0-M|}{2R}+2R\arcsin\frac{|Q-M|}{2R}<1.66.
$$
It rules out the literal initial metric for these terminal positions, also with one part per million of metric tolerance. The witness is on the other, free rounding. A redesign retaining only the displayed upper and lower material regions can remove it.

More generally, for a proposed reach $r$ and endpoint metric distortion factor $k$, suppose $|P_t-Q_t|>2\pi r k$. No point of the initial surface may lie in the open lens $B(P_0,2r)\cap B(Q_0,2r)$. Otherwise its two short chords give $d_0(P_0,Q_0)<2\pi r$. If the lens contains an inward tangent-ball center, the connected lens must lie inside the initial solid. In this mounted layout the lens for $r=.465$ contains the inward center of $Q$. This is a condition on a replacement initial shape with that reach.

## Reproduction

[The complete interval source](../scripts/r940_certify_an_entire_sphere_mounted_to_a_rigid_quadrant_of_a_bending_translation_graph_with_a_true_material_strip_through_both_interfaces.py) has blob `8a538b3efd79bc750a0ba18a41dfb7c54e3d5d3d`. Its first [registered run](https://github.com/Rogerhu12/math-research-public/actions/runs/47902827256) returned all 31 full material/space/time certificates. Its remaining short portal job passed the displayed band, displacement and two-hop assertions before an overly large bound $.095$ for one additional lens witness failed. No value $.095$ is claimed here. The separate separator source checks that witness on its own.

[The three physical charts](../scripts/r940_restore_both_complete_spherical_and_saddle_charts_and_the_full_normal_rounding_of_the_mounted_translation_disk.py) use blob `5f3b2d0ee88acde212c2fcaed90103c4afe19b86`. [The five-phase run](https://github.com/Rogerhu12/math-research-public/actions/runs/47902922866) stores 53,378 points, 106,752 oriented faces, full actual normals, lower material labels, both landmarks, the registered portal normals and the complete circular fan at every phase. The initial and terminal triangulated areas are $24.61815$ and $64.50710$. The initial artifact is `16095654264`, 2,702,680 bytes, SHA-256 `8026648361c415137c6e0cb94240f73a8eeddf35da132d5183e484718c748afc`. The terminal artifact is `16097246363`, 2,821,806 bytes, SHA-256 `3f305b8b6b93c715ba85d5760230156fd0b5fadc12a1d9d736c0951acfb060af`. The spherical and lower regions share a material metric over the full connecting strip. A complete fixed metric on the remaining disk is still needed.
