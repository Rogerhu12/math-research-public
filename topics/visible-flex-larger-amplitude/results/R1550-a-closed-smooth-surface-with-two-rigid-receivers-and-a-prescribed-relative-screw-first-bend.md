# A closed smooth surface with two rigid regions and a prescribed relative screw as its first bending

**Status: proved for the closed first field and two exact isometric endpoints.** The construction gives a closed embedded smooth torus, an exact zero-strain first field and rigid motions prescribed on two disjoint open pieces. It holds with a strictly bent initial band as well. Its initial reach is positive without a dimensionless lower bound. A finite isometric movie has not been obtained.

## Positive closed input selected by the desired receiver motion

Write $e=(0,0,1)$ and identify the horizontal plane with $\mathbb C$; multiplication by $i$ is $e\times$. For a smooth simple spherical indicatrix $B$ in the upper hemisphere use its arclength $s$. Put $N=B'$, $T=N\times B$, so $N'=-\kappa T-B$ and $T'=\kappa N$. Assume $q$-fold rotation symmetry about $e$, $q\ge3$. A positive periodic $v$ determines $X(s,u)=\alpha(s)+uN(s)$ by $\alpha'=vT$. When $\oint vT=0$ the center is closed. Our desired relative Euclidean velocity on one receiver is the screw
$$
S(x)=k e+e\times x .
$$
The uniformly straight ruling forces $N\cdot S(\alpha)=0$ whenever its two endpoints have velocities zero and $S$, by integrating the $uu$ linearized metric equation. This identity is exactly realizable.

Set $U=\kappa B_z-T_z=(N\times N')_z$ and
$$
k=\frac{\oint U T_z/B_z^2\,ds}{\oint T_z/B_z^2\,ds},\qquad v=\frac{k-U}{B_z^2}.
\tag{1}
$$
We exhibit inputs with $k>1$ and $k>\max U$. All formulas then have positive speed. Define the horizontal center by
$$
e\times\alpha=-T+\frac{k+T_z}{B_z}\,B-k e
$$
and its vertical derivative by $\alpha_z'=vT_z$. The right hand side is horizontal. For verification, $U'=\kappa'B_z$ and the coefficient $Q=(k+T_z)/B_z=vB_z+\kappa$ has derivative $-vN_z$. Thus the derivative of the right hand side is $v(B_zN-N_zB)=e\times(vT)$. The vertical coordinate closes by (1), and the explicit horizontal formula is periodic. The center and the band are $q$-equivariant. In particular
$$
S(\alpha)=-T+(vB_z+\kappa)B,\qquad S(\alpha)\cdot T=-1,\qquad S(\alpha)\cdot N=0 .
\tag{2}
$$
The second GQRZ closing integral $\oint\kappa'/\sqrt v=0$ follows from $U'=\kappa'B_z$ by integrating the derivative of $\sqrt{k-U}$. Therefore an entire annulus is foliated by closed transverse asymptotic leaves, with $\omega'=\kappa'/(2\sqrt v)$ periodic and $c=\sqrt v/u-\omega$ their first integral away from $u=0$. This uses the band and first-field formulas of Ghomi, Qiu, Raffaelli and Zhang, *Nonrigidity of smooth tight surfaces* (2026), §§2.1–2.3, Proposition 2.1.

## Existence of an actual embedded spatial center

Start with a smooth simple counterclockwise $q=4$ symmetric plane curve $\gamma$ of length $L$ bounding area $A$, and put $r=2A/L$. Choose it to satisfy $r\max\kappa_\gamma<1$. One concrete existence construction takes a fixed four-arm central junction with four flat strips of half-width one at its exits. Use four congruent fixed terminal bulbs with flat width-two entrances. These templates exist by rounding a fixed four-arm cross and fixed widened strip ends away from the chosen straight collars. Contract each exit to half-width $h$ and re-expand it at the bulb with graphs $\pm(h+(1-h)\chi(x))$ on fixed-length intervals; $\chi$ is a fixed flat-ended smooth transition between zero and one. Join the transitions by straight strips of half-width $h$ and length $D$. Arrange the four arms on the coordinate rays with the central junction wide enough to separate the fixed templates. The resulting simple boundary has unsigned curvature bounded by one fixed $K$ independent of $0<h<1$ and $D$: the only variable curved pieces are the displayed graphs with bounded second derivative. Its area is $2qhD+O(1)$ and perimeter $2qD+O(1)$ as $D$ increases. First fix $h$ with $2hK<1/2$, then take a finite $D$ sufficiently large. Small smooth symmetric perturbations retain the strict inequality.

Let $x$ be plane arclength, $t=\gamma_x$, $n=it$, and $p=\gamma+r n$. Then $p_x=(1-r\kappa_\gamma)t$ is regular. Its projected self-intersections cannot simply be ignored. Its signed area is $A-rL+\pi r^2=-A+4\pi A^2/L^2<0$, while it has turning number one. We choose $\gamma$ so that its spatial lift
$$
x\longmapsto\left(-ip(x)/r,\ z_0(x)\right),\qquad z_0'(x)=-[\det(p,p_x)+r|p_x|]/r \tag{3}
$$
is a closed embedding. Its closing identity follows from $2\,\operatorname{Area}_{\rm signed}(p)+r\operatorname{length}(p)=2A-rL=0$.

Here are details of the perturbation. Work within the level set of $r$ in the symmetric curves through the chosen $\gamma$. An inward normal variation $f n$ has $\delta(2A-rL)=-\int(2-r\kappa_\gamma)f\,dx$. The weight is strictly positive. A bump on a disjoint $q$-orbit enforces this one constraint exactly by the implicit function theorem. At an evaluation point, varying $f$ and its derivative independently gives $\delta p=f n-r f_x t$, spanning the plane. Thus transverse perturbation gives $p$ avoiding the origin with only transverse double points and no triple points. More explicitly, for pairs on distinct group orbits the two evaluations can be perturbed independently with orbit bumps and a compensating disjoint orbit. The diagonal equality in the plane has codimension two and a triple equality has codimension four. The ordinary parametric transversality theorem applied to these evaluation maps gives the assertion. Equalities on nontrivially related points of the same orbit would require $p=0$, already excluded. Regularity excludes self-intersection arbitrarily close to the diagonal on the compact circle. The double points are thus finite and persist under small perturbations.

For a double point $p(a)=p(b)$ set $I_{ab}=\int_a^b [\det(p,dp)+r|dp|]$ on one oriented subarc. The endpoints belong to distinct $q$-orbits. Choose small symmetric perturbations away from both endpoint orbits with $r$ fixed. The change of signed subloop area is $-\int f\,ds_p$ and that of its length is $-\int \kappa_p f\,ds_p$. Here $ds_p=(1-r\kappa_\gamma)dx$, $\kappa_p ds_p=\kappa_\gamma dx$. It follows that
$$
\delta I_{ab}=-\int_a^b(2-r\kappa_\gamma)f\,dx .
$$
In a proper arc whose length in a cyclic material coordinate is not an integer number of period sectors, orbits occur with two consecutive multiplicities. Pick one orbit in each multiplicity class, off the endpoints, and two small bumps. Their amplitudes can make the whole-circle weighted integral vanish while keeping the subarc integral nonzero. The implicit function correction still leaves the endpoints and their transverse intersection unchanged. Consequently $I_{ab}=0$ can be removed by arbitrarily small perturbation. Keep previously attained strict inequalities while treating the finite double points. Each is now separated by (3). This proves (3) is an embedding. All perturbations may be chosen smooth and $q$-symmetric.

For $\lambda>0$ take the actual spherical curve $B=(\lambda\gamma,1)/\sqrt{1+\lambda^2|\gamma|^2}$. It is simple, and $\oint T_z/B_z^2\,ds=-2\lambda^2 A$ exactly. With $h=\det(\gamma,t)$ we have uniformly, with any fixed finite number of $x$ derivatives,
$$
ds/dx=\lambda(1+O(\lambda^2)),\quad T_\perp=-it+O(\lambda^2),\quad
T_z=-\lambda h+O(\lambda^3),\quad U=\kappa_\gamma/\lambda+O(\lambda).
$$
These follow by differentiating the displayed normalized graph with $|t|=1$. Since $(\gamma\cdot t)'=1-\kappa_\gamma h$, equation (1) gives $k=1/(r\lambda)+O(\lambda)$ and
$v=(1/r-\kappa_\gamma)/\lambda+O(\lambda)>0$. In particular $k>1$ for small positive $\lambda$. Our explicit formula gives $\alpha_\perp=-ip/r+O(\lambda^2)$ and
$$
\frac1{\lambda}\frac{d\alpha_z}{dx}=-(1/r-\kappa_\gamma)h+O(\lambda^2)
=-[\det(p,p_x)+r|p_x|]/r+O(\lambda^2).
$$
After choosing the additive height, $(\alpha_\perp,\alpha_z/\lambda)$ converges in $C^1$ to the embedding (3). Embeddings of a compact curve are $C^1$-open and vertical rescaling is invertible for each $\lambda>0$. Hence the true spatial $\alpha$ is embedded. Since $T,N$ are independent, a sufficiently narrow ruled band around it is embedded as well. This argument allows the reach to depend on the fixed input, including $\lambda$.

## Exact first field and two rigid collars

On the positive side of the central material line set $w=v-\kappa u$. The GQRZ first field for any smooth leaf profile $\phi$ is
$$
Y_\phi=-\frac{u\phi'(c)}{2\sqrt v}T+
\left(u\phi(c)-\frac{w\phi'(c)}{2\sqrt v}\right)B .
$$
It has zero strain in all three components. Let $D=\sqrt v B_z+\omega$, constant by $\omega'=\kappa'/(2\sqrt v)$. The quadratic $\phi_R(c)=(c+D)^2-k$ represents exactly the relative rigid field $S(X)$. Indeed its $T$ coefficient is $-1-uB_z$ and its $B$ coefficient is $vB_z+\kappa+uT_z$, by (1)–(2). Pick a compact interval of complete positive leaves within the embedded band and use a smooth cutoff from zero on one open collar to $\phi_R$ on the other. Equivalently $\phi=\chi\phi_R$ with $\chi$ constant near both boundaries. Keep a slightly wider pair of complete leaves as the annular boundaries. This gives the stated stationary and moving collars throughout their width, including their spatial jets.

One may change the starting metric before closing the surface. Choose a nonzero compact profile $\psi$ strictly inside the stationary side, with a stationary neighborhood on both sides and away from the transition. Replace $X$ there by $X_\epsilon=X+\epsilon Y_\psi$. For small $\epsilon\ne0$ this is still embedded, and assigning the first velocity zero on the altered neighborhood and the previous $Y_\phi$ outside gives an exact complete first bending on this new initial metric. The endpoints of every ruling across the compact bump are unchanged, while its material length strictly exceeds their Euclidean separation. This follows from $N\cdot(Y_\psi)_u=0$ and $\int|(Y_\psi)_u|^2du>0$ on every ruling, for example by (3) of R1544.

## Closing both ends without a framing assumption

Let $G_\eta$ be the ordinary screw flow with velocity $S$. At $u=0$ its normal component is $S(\alpha)\cdot B=(k+T_z)/B_z>0$. This persists on a sufficiently thin band and with the preceding small perturbation. For a fixed compact extended band $A$ and sufficiently small $\eta>0$, $(x,h)\mapsto G_h(A(x))$, $0\le h\le\eta$, embeds the product. Transversality gives a local diffeomorphism including on extensions of its boundaries. Compactness and injectivity of the central band exclude pairs outside those local neighborhoods for sufficiently small $\eta$.

The boundary of this solid product consists of $A,G_\eta A$ and the two connecting strips swept by their boundary curves. Give the first sheet velocity $Y$, the second $(G_\eta)_*Y$, the stationary end strip zero and the moving strip $S$. The two prescriptions coincide on open extensions meeting each seam, since the moving collar carries the ambient rigid field and $G_\eta$ commutes with its flow. Round the corners inside these open rigid collars, for example by one smooth rounded rectangle in the transverse product coordinates that agrees with the straight sides outside arbitrarily small corner neighborhoods. Its image is a smooth compact embedded torus. The open-region rigid fields extend to the rounded patches. Thus all three linearized metric equations hold everywhere. A single ambient rigid velocity cannot agree with zero on the stationary open sheet and with $S$ on the other open collar. This construction uses two congruent sheets of the original band, with no isometry assumption on parallel surfaces. It works regardless of the linking number of the annular boundary curves.

The GQRZ closed examples carry compactly supported zero-strain directions while their exterior is held fixed, and they give distinct isometric endpoints. Here the prescribed velocity on a second rigid open region is a nonzero relative screw. Neither statement provides an integrating path of embeddings.

## Exact reduction of the exterior second-order data

For the $q$-equivariant closed input just constructed, suppose the two indicated regions are required to remain rigid to second order. Remove the motion of the first rigid receiver by an ambient gauge. Relative to the spatial base, the general second acceleration on the other receiver is $b+\Omega\times x+e\times(e\times x)$, where $b,\Omega$ are constant vectors. The second-order metric equation is linear in the unknown acceleration $Z$ with right hand side quadratic in the fixed first velocity. Average a putative solution over the finite cyclic rotation group. Both the base and that velocity are equivariant, so the average is a solution with $b,\Omega$ axial. Subtract the scalar $\Omega_z$ times the known global first field from $Z$. The remaining moving-collar acceleration is exactly
$$
b_* e-x_\perp,\qquad b_*=b_z-k\Omega_z .
$$
Because this is the second jet of an axial rotation and axial translation, copying a solution through the fixed screw $G_\eta$ preserves this second jet on the copied collar. In detail the transformed vector at $G_\eta x$ equals $b_*e-(G_\eta x)_\perp$. The two connecting strips and corner patches can use those same rigid jets. Existence for this closed surface, with the prescribed first velocity and rigid receivers to second order, thus reduces to one periodic band problem with left acceleration zero, right acceleration $b_* e-x_\perp$ and one real parameter $b_*$. A whole second field on the pre-bent band is still needed.

Without the initial pre-bend, a sufficiently thin band with these rigid receivers already fails at second order. For endpoints $X_\pm=\alpha+u_\pm N$ write $d=u_+-u_->0$ after ordering them. For a formal second-order solution the trial $X+tY+t^2Z/2$ preserves the length of each ruling to $o(t^2)$. Its endpoint chord is therefore at most $d+o(t^2)$, with equality at zero. Either choice of which rigid receiver is fixed gives the same sign condition by reversing the relative motion. Differentiating twice, dividing by $2d$, and integrating around $s$ yields
$$
0\ge \oint \frac{k^2+(X_+)_\perp\cdot(X_-)_\perp}{d}\,ds .
$$
In this computation all rigid acceleration terms constant or linear in the coordinates drop out: $\oint N=0$, $\oint X_+\times N=\oint\alpha\times N=0$ by (2) in the vertical component and rotation symmetry in the horizontal components. Equivalently, the right rigid acceleration after the preceding gauge is $b_*e-(X_+)_\perp$. The numerator is at least $k^2-d^2/4$, strictly positive whenever $d<2k$ all around. For the pre-bent material strip the corresponding initial endpoint-distance bound is strict, and this differentiation at equality is unavailable. On the unmodified transition where the smooth first velocity departs from either rigid motion, the local whole-period onset condition of [R1544](R1544-whole-period-second-order-conditions-on-a-ruled-band-with-a-genuine-first-bend.md) still applies after subtracting the rigid motion on that side. The separated initial pre-bend changes only the full-width straight-ruling equality. A new active pre-bend overlapping the transition requires the first field to be solved anew, or a direct finite height solution. The whole-body nonlinear metric and a quantitative reach-to-diameter ratio remain open.

## Two exact endpoints with finite relative screw

On the entire closed surface write $F_\pm=F_0\pm\delta V$. For each sufficiently small $\delta>0$, $C^1$ openness preserves embeddedness and the zero first strain gives
$$
g_+=g_-=g_0+\delta^2\,dV\cdot dV.
$$
Both maps coincide on the stationary open piece. Write $Jx=e\times x$ and $\Pi x=x_\perp$. On the moving piece the two maps are $(I\pm\delta J)F_0\pm\delta k e$. The horizontal factors have the common scale $\sqrt{1+\delta^2}$ and rotations $\pm\arctan\delta$. Hence the rigid motion carrying its minus endpoint to its plus endpoint is an axial rotation by $2\arctan\delta$ and translation by $2\delta k e$. Zero at one open piece and nonzero on the other gives a positive full-$E(3)$ material distance between the two endpoint maps: four affinely independent points of the unchanged negatively curved collar force a pointwise-fixing rigid motion to be the identity. An infimum equal to zero would give such a rigid motion by compactness of $O(3)$ and boundedness of the translations.

If a guaranteed change of the unmarked image is wanted, an optional fixed marker can be placed entirely inside the stationary open region. Select four affinely independent points in its nonplanar open sheet and disjoint disks about them. Near the center of each, first flatten a small disk to its tangent plane by a smooth cutoff in a local graph, preserving embeddedness. The four centers are retained and the curvature of the modified surface is bounded. In each resulting flat patch insert a small spherical cap of a different radius $r_i$, each smaller than the reciprocal of a uniform bound on the background principal curvatures, valid for both endpoints and all sufficiently small $\delta$. In plane radius $R$, take a spherical graph on $R\le a_i$ and multiply its graph height by a cutoff on $a_i<R<b_i<r_i$ that is analytic on the open interval and flat at both ends. Match to the original flat disk outside $b_i$. Choose the cap heights and radii small so embeddedness and affine independence of the four spatial sphere centers persist. The annular transition contains no spherical open patch: the analytic identity for any sphere equation on a nonempty open part would extend over the annulus, contrary to the flat jet at its outer circle. The surrounding initial body has the earlier curvature bound, and the four caps have distinct radii. Consequently any rigid congruence of the two whole images must preserve each of these four sphere centers and must be the identity.

At an interior point on the moving collar the field has $S\cdot\nu>0$. Relative to the marked initial surface, the two small embeddings can be written as normal graphs using its tubular neighborhood. At the fixed footpoint the graph heights differ by $2\delta S\cdot\nu+O(\delta^2)$, so their images differ. The optional marker is stationary at every stage of the first-field construction. This proof gives positive unmarked image distance for the two chosen endpoints and positive individual reach; the small marker supplies no quantitative reach-to-diameter ratio. Nor does the endpoint identity supply isometry of the path between them.

The [height equation](R1550-exact-height-and-rigid-pose-for-the-pre-bent-annulus.md) gives a single global nonlinear test for a genuine finite deformation on one actual band. The [independent two-lobed computation](../notes/2026-12-10-r1550-original-two-lobed-budget.md) records a specific attempted moderate input, including its unfavorable two-crossing thickness measurement.
