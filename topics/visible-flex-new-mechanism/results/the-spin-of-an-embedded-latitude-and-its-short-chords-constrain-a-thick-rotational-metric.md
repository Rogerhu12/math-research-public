# The spin of a whole latitude and its short chords constrain a thick rotational metric

Let an oriented sphere carry the regular polar metric $ds^2+p(s)^2du^2$, with $u$ of period $2\pi$, $p>0$ away from the two regular poles, and let $X$ be a $C^2$ isometric immersion. Suppose the absolute principal curvatures are at most $B>0$. The quantities in (1) are evaluated at one nonpolar station $s$. Write $K=-p''/p$ and $g=p'/p$ and first check $|K|\le B^2$. At a positive-curvature station take the common sign $\sigma$ of the oriented second form and put
$$
 h=\sigma(B+K/B)/2,\qquad d=(B-K/B)/2.
$$
At a nonpositive-curvature station set $h=0$ and $d=B$. Put $\omega=\sqrt{g^2+h^2}$. Then
$$
 {\rm dist}\!\left(p\omega,\,2\mathbb Z+1\right)\le p d .                 \tag{1}
$$
The sign $\sigma$ drops out of this scalar inequality. The test still applies when the surface moves and only its rotational metric, its two regular poles and the curvature budget are fixed.

**Frame comparison.** Along the latitude take physical arclength $y=pu$, frame $F=[T,e,N]$, $T=X_s$, $e=X_u/p$, and $N=T\times e$. In the $(T,e)$ frame let $\ell=\mathrm{II}(e,e)$ and $m=\mathrm{II}(T,e)$. For the cross-product matrix $[v]_\times$ the Darboux equations are
$$
 F_y=F\Omega,\qquad \Omega=[(\ell,-m,g)]_\times,\qquad
 \Omega_c=[(h,0,g)]_\times .
$$
For $K>0$ the shifted shape operator has norm at most $d$ by the signed spectral interval with endpoints $\sigma K/B$ and $\sigma B$. Applying this to $e$ gives $(\ell-h)^2+m^2\le d^2$. When $K\le0$ the unshifted bound follows from the original shape budget. Consequently $\|\Omega-\Omega_c\|_{\rm op}\le d$. In the bi-invariant angular metric on $SO(3)$, normalized so a skew velocity $[v]_\times$ has speed $|v|$, the comparison curve $F(y)\exp(-y\Omega_c)$ has speed at most $d$. The same statement holds on the rotation double cover. In particular the true rotation between two registered endpoint frames is within angular distance $da$ of the constant-generator rotation on any subarc of material length $a$. If the data supply both frames this checks all frame columns, including the two latitude tangent directions.

**Integer in (1).** The $SO(3)$ frame loop on every nonpolar latitude is in the nontrivial class. To see this, vary $s$ to a latitude in a regular polar coordinate disk with coordinates $(s\cos u,s\sin u)$, using the distance from that pole for $s$. A continuous orthonormal tangent frame on the disk together with its oriented normal is contractible as a loop. Relative to it the radial unit direction on the shrinking circle tends uniformly, up to a fixed change of orientation or phase, to the plane direction $(\cos u,\sin u)$ in the tangent plane at the pole. The change of tangent frame thus has winding $1$ or $-1$, both the nontrivial class in $SO(3)$. Replacing the fixed orientation of $N$ only conjugates the body matrices and gives the same comparison. In the double cover the lift of the true period ends at minus its initial value. The distance from the lift of $\exp(2\pi p\,\Omega_c)$ to that negative identity is $2\pi\,{\rm dist}(p\omega,2\mathbb Z+1)$. The integrated $2\pi p d$ error proves (1). Using only the angle of the two rotations downstairs would lose this parity information.

The pole argument requires that the latitude bounds a regular material disk whose polar longitude covers the disk once. A chart with a multiple angular cover or a singular conical endpoint does not have that hypothesis. On a bare annulus the frame loops on its two boundary circles are freely homotopic, so they have one shared class $\epsilon\in\{0,1\}$. If a registered boundary supplies that class, the identical proof has the target lattice $2\mathbb Z+\epsilon$ in (1). Without either a bounding polar disk or such boundary information one can assert only the weaker distance to $\mathbb Z$. The longitude of a regular annulus in a torus need not contract to a pole; no odd-lattice conclusion for such a longitude follows from the genus alone. For example a flat plane circle traversed twice as the material latitude of a locally immersed cylindrical annulus has an even frame loop. The odd-lattice condition concerns regular immerseability of the specified metric on the sphere, while the ambient-distance estimate below additionally uses global embeddedness and reach.

**A chord test using the same metric.** Now assume $X$ is embedded and has reach at least $r>0$. Give two points of the same latitude angular separation $0<\alpha\le\pi$ and put $a=p\alpha$. For each $0<w<\min(s-s_{\rm north},s_{\rm south}-s)$ set
$$
 b_w=\min\!\left(2w,\,\alpha\inf_{s-w\le x\le s+w}p(x)\right).
$$
Then
$$
 2r\sin\!\left(\frac{\min(b_w,\pi r)}{2r}\right)
 \ \le\ \frac{2|\sin(\omega a/2)|}{\omega}
       + 2\int_0^{a/2}2\sin\!\left(\frac{\min(dt,\pi)}2\right)\,dt .     \tag{2}
$$
Interpret the first term as $a$ when $\omega=0$. The strip estimate $b_w$ can be replaced by any lower bound on the actual intrinsic distance of the two labels.

Indeed every surface path leaving the displayed radial strip pays at least $2w$ in radial variation. Inside the strip the total angular variation on any lift is at least $\alpha$. This proves $d_g\ge b_w$ even when the shorter path leaves the latitude or passes through a pole. The reach versus intrinsic distance inequality of Boissonnat, Lieutier and Wintraecken, in the [two-hard-rim comparison](R938-a-near-chord-and-a-distant-meridian-between-two-hard-latitudes-bound-the-common-metric-error.md), gives the left hand side of (2) as a lower bound on the Euclidean chord. Equivalently, for an ambient chord less than $2r$ the intrinsic distance is at most $2r\arcsin(|\Delta Q|/(2r))$.

Use the actual frame at the arc midpoint as the initial condition for the constant-generator comparison on both half arcs. At signed distance $t$ from that midpoint, the two latitude tangent vectors differ in Euclidean norm by at most $2\sin(\min(d|t|,\pi)/2)$. The chord of the comparison arc equals $2|\sin(\omega a/2)|/\omega$, since the second body axis is perpendicular to $(h,0,g)$ and describes a great circle of directions at speed $\omega$. Integrating the two errors proves the upper bound. This argument compares one actual latitude and needs no placement, mirror axis or fitting choice.

At a station with $K=B^2$ the comparison is exact. Condition (1) requires $p\omega$ to be a positive odd integer. Any such integer at least three would have a repeated spatial point after material angle $2\pi/(p\omega)\le\pi$, incompatible with embedding. Thus an embedded latitude with this equality has $p\omega=1$. Inequality (2) gives a quantitative exclusion near that repeated-turn situation. Neither whole-latitude condition proves existence of a cap or suffices to certify reach.
