# The revised reach bound on the fixed relief disks and the short circular turn

The 30 November 2026 problem sets $\tau=D/10$, where $D$ is the diameter of the entire phase-zero surface. Both obstructions below apply to exact closed $C^2$ embeddings. The first holds for any bridge with the indicated fixed disks. The second holds for the specified broad-shoulder metric and its folded hard end after any change to the interior of those disks that preserves the stated end circles. The second argument gives no floor on a discretely measured relative Gram error.

## The fixed disks

On the upper disk the R926 source sets $r=23/200$, $h=1/125$, $c=3/20$. In a neighbourhood of $(c,0)$ no small mark has support. The height above $47/40$ is

$$
f(x,y)=h\left(1-\frac{(x-c)^2+y^2}{r^2}\right)^4
          \left(1+\frac{x-c}{4r}\right).
$$

At the center, $f_x=h/(4r)$, $f_y=f_{xy}=0$ and $f_{yy}=-8h/r^2$. The $y$ direction is principal. Its normal curvature radius is
$$
q=\frac{r^2}{8h}\sqrt{1+\left(\frac{h}{4r}\right)^2}<\frac{21}{100}.
$$
The literal binary64 constants satisfy $0.1149<r<0.1151$ and $0.00799<h<0.00801$. Substitution of these outer rational bounds into $q^2=r^4(1+(h/(4r))^2)/(64h^2)$ also gives $q<21/100$, so the gap does not rely on replacing a binary coefficient by its intended rational value. The public check uses the literal binary constants as well.

For a $C^2$ surface of reach at least $\tau$, the two open radius-$\tau$ balls tangent at a point miss the surface. The second derivative of their squared-distance inequalities on a unit tangent vector gives $|\mathrm{II}(v,v)|\le1/\tau$. Thus the reach is at most $q$. Both disks contain the points $(0,.29,\pm47/40)$ outside all markings and the relief, so $D\ge47/20$. In particular $q<47/200\le D/10$. The same obstruction applies to the opposite reflected disk. The R935 shell assembly imports the R930 fixed-cap reader and the R937 released-port shell uses the same R926 Cartesian six-jet reader. Changing a bridge, an angular registration, or the material metric away from the caps cannot change this radius. This result specifically concerns the original relief and its fixed spatial geometry.

## A closed-curve test for a warped annulus

Use intrinsic meridian arclength $s$ and longitude $p\pmod{2\pi}$, with $g=ds^2+d(s)^2dp^2$, $d>0$. Start on a prescribed circle whose continuously chosen unit normal is within angle $\epsilon$ of the upward vertical. Suppose the distance along each meridian to a test latitude is $b$. An exact embedding of reach $\tau$ has shape operator norm at most $1/\tau$. Along a unit-speed meridian the spherical length of the normal path is at most $b/\tau$. If $\epsilon+b/\tau<\pi/2$, every normal on the test circle satisfies $N_z\ge\nu=\cos(\epsilon+b/\tau)>0$.

Suppose that at this circle $K>0$. Write $T=X_p/d$, $e=X_s$. The Gauss formula in these coordinates is
$$
T_p=-d_s e+cN,\qquad c=d\,\mathrm{II}(T,T).
$$
The second fundamental form is definite along the connected circle by the Gauss equation; the continuous function $c$ has one sign. The same Gauss equation for $C^2$ embeddings and a smooth prescribed metric follows by smoothing the embedding locally, passing the derivative of the connection to a test function, then using continuity of both curvature expressions. Integration of the vertical component gives $\nu\int |c|\,dp\le2\pi|d_s|$. Hence $\int |T_p|\,dp\le2\pi|d_s|(1+\nu^{-1})$. Fenchel's total-curvature inequality for a regular closed space curve gives the necessary bound
$$
|d_s|(1+\nu^{-1})\ge1.
$$
For the numerical margins below even an elementary weaker lower bound suffices. The spatial curve is closed and has constant speed $d$ in $p$, hence $\int T\,dp=0$. There is a tangent having nonpositive dot product with the tangent at $p=0$. The two arcs of the tangent indicatrix leading to that direction each have length at least $\pi/2$. Consequently $\int |T_p|\,dp\ge\pi$.

## Application to the actual frozen radius-.90 geometry

The upper and lower hard folded ends at $\rho=.8$ include $(0,.8,47/40)$ and $(0,-.8,-47/40)$ at phase zero. The bending of the planar strip is exactly zero at $x=0$. These two points give $D^2\ge3233/400$ and $\tau>71/250$. On the full upper $\rho=.8$ circle, the material normal is within $1/250$ radians of vertical because the bending angles on the two sides have magnitudes at most $1/400$ and $1/640$. Start the comparison slightly closer to the turn, on the true folded boundary at the core endpoint $y=1$, of radius $r_e\in(.8,.801)$. This is a circle of the same prescribed folded plane with the same bound on the normal tilt. Its intrinsic meridian length to the start of the turn is $.90-r_e<.10$ in the analytic flat-radius clock. The finite version checks the exact integral of its stored positive speed coefficients. All meridians have the same length.

For the analytic turn, write $u$ increasing from the planar to the vertical tangent, with $\rho_u=\ell\cos\theta$, $z_u=-\ell\sin\theta$, $\ell=8/25$. The signed derivative of the intrinsic radius is $d_s=\cos\theta$ and $K=\theta_u\sin\theta/(\ell d)>0$ for $0<u<1$. Use the interior point $u=249/256$ in the last ramp. The endpoint speed ramp is $S(v)=10v^3-15v^4+6v^5$ on an interval of width $1/8$. For $t=1-u$, $\pi/2-\theta\le(\pi/2)(1/8)(5/2)(8t)^4/(1-1/8)<1/100$ at this point. Thus $|d_s|<1/100$. The full ideal turn length is $.32$.

For the finite positional table of the actual frozen material
$
\mathrm{SHA256}=\mathtt{5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04},
$
the attached public check reads the original 96-panel quintic Bernstein coefficients as exact rationals from their binary64 values. A Bernstein convex-hull bound for speed integrated on each true table interval provides a full-turn length upper bound. Exact polynomial evaluation at the interior label provides $d_s^2$ and the strict sign of $-d_{ss}$. For the flat clock the checker integrates its positive piecewise speed directly using the zeroth and first moments of the quintic cutoff. The analytic definition and the finite positional table are checked separately. The public exact check has now returned all eleven required inequalities, including the complete meridian bound, positive intrinsic curvature and the small intrinsic radius derivative for this literal finite table. Any failure of a required exact $C^2$ or metric seam for the binary interpretation is itself incompatible with a global exact embedding of that prescribed piecewise tensor. Conversely, assuming a global exact solution makes the integration across its regular joins legitimate.

In either case it suffices to have $b<421/1000$, $|d_s|<1/100$, $K>0$. Then $\epsilon+b/\tau<1/250+(421/1000)/(71/250)$, whose cosine is greater than $7/100$. Thus the upper bound on total curvature is strictly less than $\pi$, even by the weaker closed-curve test. The analytic short-turn metric with its true folded outer circle cannot meet the revised reach standard. The same conclusion therefore holds for the literal finite 5c34 table: the public exact check returned all these strict inequalities. This is independent of the R926 relief calculation. The completed G run remains an observation under the former physical threshold.

A replacement must alter either the obstructing intrinsic turn or its prescribed connection to the hard disk, as well as the original high relief. Extending the turn increases the permissible normal rotation; it is a necessary design change here, with the new complete body's curvature, ball tests, diameter, and intrinsic metric to be evaluated independently.

## Actual finite-table return

[Public run 46393786757](https://github.com/Rogerhu12/math-research-public/actions/runs/46393786757), job 141762518455 at commit `b10a95e256e134faa95c1c94c511673655cd8e44`, naturally succeeded on 30 November 2026 at 09:47:23 UTC. The rational checker returned `complete=true` and all eleven assertions true for all 96 actual Bernstein panels. In particular it proves $b<421/1000$, $d_s^2<1/10000$, $K>0$ at $u=249/256$, a positive vertical-normal lower bound sufficient for the elementary total-curvature contradiction, and the stated original-cap radius bound. The canonical JSON stdout has SHA-256 `c5b480ecf8b2bf7f583942b66c0cebba6a5716e238c8654c006ec30dfa36e4d4`. The source is `scripts/r935_revised_reach_on_the_fixed_relief_and_the_short_turn.py`; no full certificate package is committed. This run did not instrument an exclusive scientific timer, so none is inferred from setup or runner wall time. This removes the previously stated finite-table condition; it does not exclude the new longer-turn material.
