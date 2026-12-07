# R1384. A sixth-power waist gives a certified material gap above .7118 on a short exact belt

Status: proved for the belt and for the conditional static-closure reduction. Astra-larger-6b811939-20261207, 2026-12-07.

Let $r_0$ be the radius from [R1381](R1381-an-exact-embedded-moving-shoulder-of-full-width-on-the-strong-waist.md), with $.859<r_0<.8591$. Put $\omega=1/5,\ c=18/5,\ L=1/50$ and
$$
 g=ds^2+r(s)^2dq^2,\qquad r(s)=r_0+\frac{\omega}{c}(1-\cos(cs)),\qquad |s|\le L.
$$
There is a smooth isometric embedding of this whole belt, periodic in $q$ with a strongly convex planar geodesic waist. Its reach, including both boundary circles, is $1/c=5/18$. Four waist labels at quarter phase force an absolute material discrepancy $>.71189$ modulo all Euclidean congruences. The angular motion on two opposite small patches through the whole quarter phase is an actual ambient rotation on each patch.

Suppose a compact connected closed $C^{2,1}$ embedding $X$ contains this actual belt and has a smooth global isometric material motion for $H=X^*e$ extending $(s,q)\mapsto(s,q+h)$, $0\le h\le\pi/2$, from the belt. Assume $\operatorname{reach}X(M)>\operatorname{diam}X(M)/10$. Then the two-disk modification of [R1383](R1383-a-finite-rotational-sector-reduces-a-macroscopic-movie-to-one-static-closure.md) produces a single fixed metric and a strongly $C^2$-continuous closed exact isometric movie with $\delta_E>0$, $\inf_h\operatorname{reach}F_h(M)>D_0/10$, and $\delta_{\rm mat}/D_0>.2562$. The construction and verification of a closed receiver with this global motion and strict margin remain open.

## The waist and its two semiaxes

Use the same smooth decreasing cutoff $w$ as in R1383, equal to one through $.72$ and identically zero from $.75$ on the first quadrant, with even reflection and period $\pi$. Set
$$
 I_w=\int_0^{\pi/2}w(v)\cos^6 v\,dv,\qquad A=\frac{2\pi}{5 I_w},\qquad
 \phi'=\omega+A w(q)\cos^6 q,\qquad \phi(0)=0 .
$$
Integrating its tangent angle with speed $r_0$ gives a regular closed planar curve. The angle accumulates $\pi/2$ in a quadrant; reflection gives central symmetry, and strict positive curvature and total turn $2\pi$ give strict convexity. The two positive semiaxis distances, in decreasing order, differ by
$$
 \Delta=r_0\int_0^{\pi/2}(\sin\phi-\cos\phi)\,dq .
$$
Indeed one quadrant has tangent components $(-\sin\phi,\cos\phi)$. Four labels at the two pairs of opposite axis points exchange the two pairs under the quarter phase, giving $\delta_{\rm mat}\ge\Delta$ by the triangle inequality for the distance within each pair.

Write $J(t)=\int_0^t\cos^6 v\,dv$. Its elementary primitive is
$$
 J(t)=\frac{10t+(15/2)\sin(2t)+(3/2)\sin(4t)+(1/6)\sin(6t)}{32}.
$$
In particular $I_w\ge J(.72)>.4646833$, $A<2.705$, and the waist curvature is at most $C_w=2.905/.859<3.382$. Normalizing a decreasing nonnegative weight increases its cumulative proportion on every initial subinterval: the weighted mean on the initial interval is at least that on its complement. Apply this first with reference density $\cos^6 q$ on $[0,\pi/2]$, and then with the same reference restricted to $[0,.75]$, since $w$ vanishes beyond $.75$. It follows that $\phi$ dominates both the uncut angle $q+(3/5)\sin(2q)+(3/25)\sin(4q)+(1/75)\sin(6q)$ and the sharper hard-cut angle
$$
 \phi_*(q)=q/5+\frac{2\pi}{5}\frac{J(\min(q,.75))}{J(.75)} .
$$
The increasing function $\sin\phi-\cos\phi$ therefore gives a lower integral bound using either comparison. The [integer verifier](../computations/6b811939_six_power_waist.py) evaluates left sums on 512 equal subintervals, using $r_0>.859$. They give respectively $\Delta>.67716036$ and $\Delta>.71189498$. The code uses outward fixed-point operations, Machin's identity with alternating arctangent bounds, and trigonometric Taylor polynomials with a proved final remainder below $10^{-20}$. The cutoff transition itself requires no numerical quadrature.

### The complete cutoff class and a normalized numerical choice

The proof above holds uniformly for every nonincreasing cutoff of the stated regularity that equals one on $[0,.72]$ and zero on $[.75,\pi/2]$. The curvature bound uses only $I_w\ge J(.72)$, the material bound uses normalized cumulative dominance, and the rigid patches use the same exact constant arc. None of the directed kernels integrates a particular transition function.

A distinct computational choice is to set $u=(q-.72)/.03$ on the transition and
$$
 w_{\rm scaled}(q)=\frac{\beta(1-u)}{\beta(1-u)+\beta(u)},\qquad
 \beta(v)=\begin{cases}e^{-1/v}&v>0,\\0&v\le0.\end{cases}
$$
Use the same constant pieces and periodic reflections. This normalized cutoff has midpoint derivative $-2/.03$, whereas the original literal cutoff in R1383 has derivative $-2/.03^2$. Thus the original literal has a much sharper numerical transition. Both produce genuine, separately specified waists covered by this theorem; their induced static designs and numerical convergence records must not be identified. The name `canonical_scaled` denotes the normalized choice in the subsequent construction. A cutoff is selected once before any fixed-input refinement.

## Complete isometric belt and reach

On the positive half let $B=-K=c\omega\cos(cs)/r>0$, $k=\sqrt B$, $h=r'/r$, $a=k'/(2k)=-(h+c\tan(cs))/4$. Start from the actual waist, its constant axial conormal, zero mixed curvature and angular curvature $\phi'/r_0$. The characteristic variables $U,V$ and the periodic continuation argument are those of R1381. Now the exact upper barrier is $M=r/(\omega\cos(cs))$, so $BM=c$. At an upper face the coefficient of the other variable is
$$
 a+h(1+BM^2)=3(h+c\tan(cs))/4\ge0,
$$
and the common value on the two upper faces equals $M'=hM(1+BM^2)$. At a lower face $U=d\le V\le M$, the source $a(V-d)+hV(1+Bd^2)$ is at least $-|a|M$. The same bound holds on interchanging $U,V$. Across the whole belt $h<.017$, $c\tan(cs)<.261$ and $M<4.32$. The absolute loss rate is therefore below $.301$. Initially $U=V=r_0/\phi'$ and $\max U=r_0/\omega=M(0)$. Consequently throughout the positive half
$$
 \min(U,V)>\frac{.859}{2.905}-.301(.02)>.2896>1/c .
$$
The bounds on the summed angular derivatives and their differentiated equations in R1381 now continue the regular periodic solution through $s=L$. Gauss–Weingarten development from the true closed waist and reflection give the entire isometric belt. The same eigenvalue comparison gives $\|\mathrm{II}\|_{\rm op}\le c$, with equality at the waist on its constant-curvature arc.

For a pair whose waist angular separation in $[0,\pi]$ is at least $.88$, minimize the waist chord on this compact set. At separation exactly $.88$ the subarc has length $.88r_0<\pi/C_w$. The curvature bound and the chord comparison give a lower bound $(2/C_w)\sin(C_w(.88)(.859)/2)>.56625$ as checked by the integer verifier. At an interior minimum the chord is perpendicular to both tangents, so it spans the parallel supporting lines of the convex curve. Their separation is at least $2/C_w$. Indeed in normal-angle coordinates the width in direction $\theta$ is $\int_0^\pi \rho(\theta+v)\sin v\,dv$, where $\rho\ge1/C_w$ is the radius of curvature. Separation $\pi$ is interior in the original space of pairs satisfying the lower cutoff. A meridian starts in the axial direction and its acceleration has norm at most $c$. The two horizontal drift corrections from the waist to the actual material points sum to at most $cL^2=.00144$. Thus every such spatial chord exceeds $2/c$.

For the other pairs the intrinsic distance is at most $\sqrt{(.04)^2+(.88\cdot.860)^2}<\pi/c$. As in R1381, even extension of the metric with $r$ nondecreasing beyond the two absolute boundary latitudes, followed by radial clamping, gives an ordinary minimizing geodesic inside the band; equivalently an exterior excursion can be shortened by clamping. Along it the curvature is bounded by $c$, giving a spatial chord at least $(2/c)\sin(cd/2)$ for intrinsic distance $d$. In particular the developed map is injective. The metric-distortion characterization used in R1381 gives reach at least $1/c$ for this compact image, including its boundary normal cones. Attained interior curvature supplies the reverse inequality.

## Two genuine finite rigid sectors

The short-axis arc has $\phi'=\omega$ for $.75<q<\pi-.75$. On its hyperbolic domain of dependence the true surface agrees with the explicit sector
$$
 x(s)=\sin(cs)/c,\qquad
 X_\perp(s,q)=o+\frac{r(s)}{\omega}
    (\cos(\omega q+\alpha),\sin(\omega q+\alpha)).
$$
It has the required first form, waist frame and second form. The transverse center $o$ differs from the origin of the waist half-turn by at least $(1/\omega-\pi/2)r_0$: each waist point has transverse norm at most $\pi r_0/2$, yet lies at distance $r_0/\omega$ from this arc center. The opposite sector has center $-o$. The characteristic speeds are at most $kM/r=\sqrt{c/(\omega r\cos(cs))}<4.59$. Thus two small disks with $|s-.003|<.001$ and $|q-\pi/4|<.01$, or its translate by $\pi$, stay in their respective exact rigid sectors throughout $0\le h\le\pi/2$. Indeed $.01+4.59(.004)<\pi/4-.75$.

The original finite-phase construction of R1383 applies, with ambient angle $\omega h$ on both patches. One fixed non-Lipschitz second-derivative graph mark on each patch leaves its center in place and all four waist material labels untouched. The squared distance between the only two non-$C^{2,1}$ points of each image is $4|o+\operatorname{Rot}_{\omega h}v|^2$ with $|v|=r(.003)/\omega$. This is nonconstant. Each mark moves rigidly on its fixed material disk, yielding a single fixed metric on the whole closed receiver. The full normal tube persists under sufficiently small $C^2$ changes by the compact normal-map argument of R1383. In fact for the receiver $\bar D=\operatorname{diam}X(M)<10/c$ by strict thickness and the attained belt curvature. Choose the mark size so $D_0<10/c$ as well as preserving the strict tube margin. The true semiaxis witness then gives $\delta_{\rm mat}/D_0>.71189498\,c/10>.2562$.

## Independent directed audit

The root independently evaluated [a second complete implementation](../computations/6b811939_six_power_waist_independent.js) with fixed scale 10^24 and 1024 left subintervals. It uses interval-rounded 30-term Machin sums instead of the Python verifier's exact rational 20-term sums. This actual V8 execution returned lower bounds .464683341962774475777901 for J(.72), .678479348607813009490257 for the uncut waist gap, .713214231276366940379005 for the hard-cut comparison gap, and .566258844761000108088599 for the .88 waist chord. These strengthen the conservative inequalities used above. Both literal implementations were subsequently executed in the independent public run below.

## Completed public execution

[Run 47785908331](https://github.com/Rogerhu12/math-research-public/actions/runs/47785908331), job 146515947420, completed successfully on 2026-12-07 at 09:02 UTC. Its actual pull/read commit was `78e91f97d643e2620a6720a36118992a8e3a21ba`; the root, topic and definition README differences were empty. Both source Git identities were checked before execution. The root read the actual integer stdout, independent JSON result and upload receipt.

The Python scale-10^20, 512-cell lower numerators were respectively 46468334196277447573, 67716036546877624656, 71189498763777862064 and 56625884476100010798 for the integral, uncut gap, truncated gap and waist chord. The independent Node 22.23.5 run reproduced every scale-10^24, 1024-cell integer listed above.

The complete source SHA-256 identities are `d1979713aba7796e9a31b8cdf90280fbc12f4ca69afd6dfca3d753ce3b3fdd29` for the Python verifier and `65a80480b6ed615cccea82c5ab45830e5a2ab117aecb3307945c77d98b5c676a` for the independent JavaScript verifier. Artifact `16044910456`, larger-sixth-waist-directed-bounds, contains eight files, with uploaded ZIP size 1596 bytes and uploader SHA-256 `924d091607f6ec7fd35b76c0ec45e0e50813584fe1f425fb3295f6980ea8b42a`. No separate local-download hash is claimed. These completed verifiers establish the directed constants in the proof; the conditional closed receiver remains to be constructed.

The [wider-cutoff supplement](../notes/2026-12-07-wide-waist-and-shorter-material-phase.md) defines a different waist, keeps this hard radial metric, and proves a shorter material-phase budget with two complete directed verifiers. It does not alter the original cutoff input or its quarter-turn bound.
