# R1653. The explicit saddle disk and the first possible closing latitude

**Proved.** On the actual [R1650 disk](R1650-two-opposite-isometric-folds-from-one-flat-circular-collar.md) take $v_1=.09$ and $h=2X(.09)$. The whole compact disk, including its moving boundary and both asymmetric bumps, has $D_0<4.15$ and reach at least $.52$ throughout the isometric movies. This uses the perturbed box, so the free characteristic control remains available and the noncongruent images occur at this width.

There are restrictions on any completion at the target thickness.

* If the closed initial body has $D_0<4.15$, the full active disk needs at least two different components of positive Gaussian curvature carrying opposite signs of the definite second form. This allows a nonradial filling.
* For a continuation by $dv^2+r(v)^2du^2$ all the way to a smooth pole, the first positive Gaussian curvature must be beyond $v=.502$. A section of radius less than $.714$ occurs strictly before that transition. If the first positive curvature begins by $.716$, a geodesic latitude is necessary strictly before it.
* With the same exterior fixed pointwise throughout the movie the entire region $v\le .716$ has direct material motion less than $.824$. A target displacement needs the deeper part of the disk.

The arguments give conditions on the remaining cap. Its filling and the requested marked motion are open.

## The full disk at width $.09$

Write $s=1-v$ and use the original planar coordinates $q=s(\cos u,\sin u)$, with the top plane at height zero. Write $E_0,T_0,N_0$ for the inward radial, increasing angular and upward unit vectors at $v=0$. The R1650 moving frame $E,T,N$ starts from these data. Use $a=v/.09$ on the active collar. Its explicit curvature formula on both perturbed half-wedges and the rotational sectors gives
$$
 |l|\le .76\sqrt a,\qquad |m|\le .11a,\qquad |n|\le .06a^{3/2}.
$$
Indeed $k=v/\sqrt r$, $\nu=\sqrt{2/3}\,v^{3/2}\sqrt{1-v^3/6}$, $r\ge.91$ and $1+xw\ge.97$ in the wedge formula. In particular
$$
 \int_0^v\sqrt{l^2+m^2}\,dv\le .0462a^{3/2}.
 \tag{1}
$$
This bounds the rotation angle of the entire frame relative to its initial value, since every transported unit vector has speed at most $\sqrt{l^2+m^2}$ along that meridian. Apply this to a vector perpendicular to the axis of the resulting rotation. Thus the spatial difference from the planar position is less than $.0017$ by integration. The horizontal parts of $E-E_0$ and $T-T_0$ have norms bounded by $.00106$ and $.000131$ respectively, by integrating $lN_h,mN_h$ and using $|N_h|\le.0462a^{3/2}$, where subscript $h$ denotes horizontal projection.

First omit the bumps. On the whole upper annulus $.91\le s\le1.4$ write $F$ for the position in planar coordinates, including its unchanged planar part. The columns of $DF$ in the planar orthonormal frame are $E,(r/s)T$. Hence $\|DF_h-I\|<.0012$, using $1\le r/s<1.00001$ on the moving part. The three vector entries of the Euclidean coordinate Hessian in this same orthonormal frame are
$$
 lN,\qquad (r/s)mN+(p/s+r/s^2)T,\qquad
 (r/s)^2 nN-(rp/s^2+1/s)E,\qquad p=r'.
$$
The tangential coefficients have magnitude less than $.0003$. Thus
$$
 \|D^2F\|<.88,\qquad \|D^2F_h\|<.043
$$
in bilinear norm, by the row sums of the matrix of entry norms and the bound on $N_h$.

For planar chord length $d_0$, use the straight path replacing any portion inside the hole by the shorter boundary arc. Its length $L$ is at most $\pi d_0/2$, and at most $1.021d_0$ if $d_0\le .6$, by $\arcsin(t)/t$ at $t=.6/1.82$. Thus the spatial chord length satisfies $d\ge .998d_0$. The annulus is embedded and the active part is disjoint from the rest of the backing outside the annulus by the radial and vertical bounds.

At an upper annulus foot $P=F(q_0)$ a unit nearest-point normal $b$ has form $\alpha N+\beta E$, $\alpha^2+\beta^2=1$, $\beta\ge0$ and $\beta=0$ except at $s=.91$. For $Q=F(q)$ on the same annulus with $d_0\le .6$, take the Taylor remainder along the specified path. It has norm at most $.88 L^2/2$ and horizontal norm at most $.043 L^2/2$ by integrating the derivative difference from the initial derivative along the path. Twice the first term paired with $b$ is at most $\beta d_0^2/.91$ by the inner circle inequality. Thus
$$
 2 b\cdot(Q-P)
 \le \beta d_0^2/.91+\left(.88|\alpha|+.086\beta\right)L^2<1.53d^2
$$
for distinct feet, using $|E_z|<.047$. For $d_0>.6$ replace $b$ by $\alpha N_0+\beta E_0$ at a cost in normal norm of at most $\sqrt{2}\cdot .0462<.066$. The planar chord changes by less than $.0034$, giving the bound $d_0^2/.91+.132d+.0068<1.36d^2$.

It remains to compare the moving portion with the rest of the original backing. A chord of length at least $1.04$ automatically satisfies $2 b\cdot(Q-P)\le d^2/.52$. This includes all contacts between the active part and the bottom. For a shorter chord to a backing point of horizontal radius at least $1.4$, use $d_0$ now for the chord after returning the moving point to its original planar position. Then $d_0\ge.4$, $|d-d_0|\le .0017$. At the new boundary $s=.91$ the planar inward radial term of that reference chord is nonpositive, since $1.0417^2+.91^2-1.4^2<0$. The original convex tube has radius $.65$. Its chord inequality applied in either direction and the same bound $.066$ on the normal change give
$$
 2 b\cdot(Q-P)\le d_0^2/.65+.132d+.0034<1.91d^2 .
$$
For a rigid foot no normal change is needed. Between rigid points the original tube applies.

Take both positive bump amplitudes sufficiently small. The whole original convex boundary with these bumps on its full top retains reach greater than $.60$ by compact $C^2$ stability. Indeed distinct limiting feet use the strict inequality from the original $.65$ tube, and coincident limits use the second order Taylor formula in a local chart, where the limiting unit normal curvature has magnitude at most $1/.65$. This handles all pairs of rigid points. Points altered by the bumps and points of the moving collar have horizontal separation greater than $.16$. Their strict margins above therefore persist uniformly, independently of derivatives of the control. These inequalities exclude any two nearest points at distance less than $.52$. The original diameter bound $4.13$ and the position bounds give $D_0<4.15$. The R1650 absence of congruences still applies. In particular the projected moving boundary winds once with strictly increasing polar angle by the horizontal derivative bound, and the active portion stays at radius less than $1.1$.

## Two distinct elliptic regions

The backing contains opposite points of radius $2.06$ at a common height. Thus $D_0\ge4.12$, and the target tube implies reach at least $\rho=.412$. Call the disk extending inward from the unit circle the active disk, including the annulus just constructed. Assume the whole closed initial embedding has $D_0<4.15$. Every point of its active disk then has horizontal radius at most $4.15-2.06=2.09$, by comparison to the opposite backing point.

In this embedding the interior of the active disk cannot meet the plane at horizontal radius $s\ge1$. At $s=1$ this is the fixed boundary itself. For $1<s\le1.4$ a point of that plane already belongs to the rigid disk except in the small bump supports. On a support the distance to the rigid disk is less than $.001$ if the amplitudes are chosen that small, and the distance to the unit circle exceeds $.16$. For $1.4<s\le2.09$, comparison to the unchanged top edge at $1.4$ gives distance at most $.69$ and strictly less than the distance to the unit circle. In each outstanding case a nearest point on the rigid disk is therefore an interior point, with the chord normal to the closed surface and of length less than $2\rho$. The tangent ball bound from reach forbids such a chord.

Replace the exterior by the entire flat plane between radii one and three, the vertical cylinder down from radius three to height $-6$, and the closing bottom there. This is an embedded topological sphere. Indeed the active disk lies above $-6$ by the diameter hypothesis, and the plane exclusion and horizontal bound prevent any other intersections. Its exterior normal on the active disk is the continuation of the upwards normal at the unit circle.

For any unit $d$ with $|d-e_z|<10^{-4}$, the height $d\cdot F$ restricted to the active disk has a maximum and a minimum strictly inside, above and below all the heights of the new flat upper annulus. The two rotational sectors have opposite heights of magnitude $\int_0^{.09}\nu(v)\,dv>.00078$ at the given cut, and there their horizontal radius is below one. The outward normal at both extrema is $d$. At the maximum the ray in direction $d$ leaves the enclosed region. At the minimum the ray in direction $-d$ reaches the bottom from its interior side without any intervening intersection. Its height strictly decreases, its horizontal radius remains below three by the bounds above, and the upper flat annulus has greater height. The inside and outside statements follow by separation for this embedded sphere.

Choose $d$ in this open cap that is a regular value of the $C^1$ Gauss map, possible by Sard's theorem in equal dimensions. At both extrema the second derivative of height is the second form for the continued upward normal. Hence it is negative definite at the maximum and positive definite at the minimum. A connected component with $K>0$ has constant definiteness sign, proving the claim. In fact the images under the oriented Gauss map of the positive and negative definite loci separately each cover almost all the indicated open cap. Nothing in this argument requires a radial metric on the remaining disk.

## The first possible positive curvature in a radial filling

Suppose the inward disk has a fixed metric $dv^2+r(v)^2du^2$, $r>0$ for $0\le v<V$, with $r$ of class $C^2$ and a smooth pole at $V$. Retain R1650 through $.09$, including any allowed control or angular shift. The preceding conclusion guarantees positive Gaussian curvature in the interior. Write $a_*=\inf\{v>.09:K(v)>0\}$. Thus $.09<a_*<V$.

### An angular integral for the full frame

In any completed time slice with the target tube, $\sqrt{l^2+m^2}$ and $\sqrt{m^2+n^2}$ are at most $1/\rho$ by the principal curvature bound. For $v\ge .09$ set $\theta_0=.0462$, $\theta(v)=\theta_0+(v-.09)/\rho$. Equation (1) gives a rotation angle bound $\theta$ relative to the initial frame at every $u$. Let $\langle\ \rangle$ denote angular average and put $J=E\cdot E_0+T\cdot T_0$. Integrate the $u$ derivative of $E\cdot T_0-T\cdot E_0$ around a full circle. From $E_u=pT+rmN$, $T_u=-pE+rnN$, $(E_0)_u=-T_0$ and $(T_0)_u=E_0$ we obtain
$$
 (1+p)\langle J\rangle
 =r\langle n N\cdot E_0-m N\cdot T_0\rangle .
 \tag{2}
$$
In the range $\theta\le\pi/3$ let $c=\cos\theta$, $t=N\cdot N_0$. Then $c\le t\le1$ and $J\ge1+2c-t$ by the trace of the rotation. For $t$ in this interval,
$$
 \frac{\sqrt{1-t^2}}{1+2c-t}\le
 \frac{\sqrt{1-c^2}}{1+c}=\tan(\theta/2),
$$
since the derivative has the sign of $1-(1+2c)t\le0$. Thus (2) implies $r'\le-1+\rho^{-1}r\tan(\theta/2)$. Multiplying by $\cos^2(\theta/2)$ and integrating gives
$$
 \frac{r\cos^2(\theta/2)}{\rho}+\frac{\theta+\sin\theta}{2}
 \le
 \frac{r(.09)\cos^2(\theta_0/2)}{\rho}+
 \frac{\theta_0+\sin\theta_0}{2}
 <\frac{.910006}{.412}+.0462<2.255 .
 \tag{3}
$$
The quantity $\cos^3(\theta/2)/\sin(\theta/2)+(\theta+\sin\theta)/2$ is decreasing, with value $\sqrt3+\pi/6>2.255$ at $\pi/3$. It follows that $r\tan(\theta/2)<\rho$, and $p<0$ throughout this range. At $v_* = .09+\rho(\pi/3-\theta_0)>.502$ equation (3) gives $r(v_*)<.714$ whenever this circle is present.

### The winding at an attempted sign change

The vector $Y(u)=(E\cdot e_z,T\cdot e_z)$ at $v=.09$ is nonvanishing and has winding number $-1$. Indeed on the first two-sided wedge $m\le0$ and $N\cdot e_z>0$. Integrating $T_v=mN$ along each fixed meridian from zero gives $T\cdot e_z\le0$ on this wedge, including the portions of that meridian lying in rotational sectors, where $m=0$. If equality holds, $m$ has vanished along the entire meridian and $l$ has strict constant sign for $v>0$ by $ln=-k^2$. Then $E\cdot e_z\ne0$ by $E_v=lN$. The left and right rotational sectors give respectively $E\cdot e_z=\nu$ and $-\nu$. The transition therefore contributes a clockwise half turn. At the opposite wedge the mixed curvature is nonnegative, and the same argument gives the other clockwise half turn. A shift of the angular origin does not change the winding.

Suppose $a_*\le.716$. The rotation angle bound gives $N\cdot e_z>0$ through $a_*$, since $.0462+(.716-.09)/.412<\pi/2$. Choose a unit $d$ sufficiently near $e_z$ that $N\cdot d$ is still positive there and $Y_d=(E\cdot d,T\cdot d)$ still has winding $-1$ at $.09$. Take $d$ to be a regular value of the Gauss map and avoid its image on the circle at $a_*$, possible since a $C^1$ curve has area zero. In the closed annulus $.09\le v\le a_*$ any zero of $Y_d$ has $N=d$, is interior and has index $-1$. In fact the Jacobian in the variable order $(v,u)$ is $rK$ at that zero, nonzero by regularity and negative by choice of $a_*$. Thus $\operatorname{wind}(Y_d(a_*,\cdot))\le -1$ by the degree formula on a cylinder, obtained also by deleting small disjoint disks about the isolated zeros and adding the oriented boundary windings.

But $n$ has one weak sign around the entire circle at $a_*$, by taking a sequence of positive-curvature circles tending to $a_*$ and a subsequence with the same definiteness sign. Write $Y_d=(y_1,y_2)$. At this circle
$$
 \partial_u y_2=-p\, y_1+r n(N\cdot d).
$$
If $p=0$, periodicity forces $y_2$ constant, giving zero winding. For $p<0$ and $n\ge0$ every crossing of the positive horizontal ray has $\partial_u y_2>0$, giving nonnegative winding. For $p<0$ and $n\le0$ use the negative horizontal ray, where $\partial_u y_2<0$ and all crossings still have positive orientation. Both conclusions contradict the index bound. Thus $p(a_*)>0$ whenever $a_*\le.716$.

In particular $a_*>v_*$ by (3), so the circle at $v_*$ actually exists and has the stated radius bound. If $a_*\le.716$, continuity gives a circle with $p=0$ in $(v_*,a_*)$. Take the first such circle. It is a closed geodesic with $.412<r<.714$. Indeed its radius is at most $r(v_*)$ by monotonicity. The winding argument up to the geodesic forces both signs of $n$ there, since a weakly fixed sign gives constant $y_2$. Its unit tangent has zero mean around the circle and satisfies $T_u=rnN$. The periodic Wirtinger inequality gives $2\pi=\int|T|^2du\le\int r^2 n^2du$, which is strictly less than $2\pi r^2/\rho^2$ because $n$ vanishes somewhere. The argument allows arbitrary interactions of the fronts.

## Localization of a required material witness

Use the same physical exterior registration at every time. At each angle the two inward velocities of any two slices through $v=.09$ differ from the same initial vector by the bound (1), and their integrated positions at that cut differ by less than $.0034$. Up to $v=.716$ the two unit velocities each deviate by at most $\theta(v)<\pi/2$ in angle from that fixed vector. Their chord is at most $2\sin\theta$. For $.09\le v\le .716$ integrate to get
$$
 |F_t(v,u)-F_0(v,u)|
 \le .0034+2\rho(\cos\theta_0-\cos\theta(v))<.824 ,
$$
using $\cos(\theta(.716))>.005$. The bound below $.09$ already follows from (1). Since the exterior is fixed and the identity is available in the full Euclidean registration, the target $.2D_0\ge .824$ requires some material motion strictly deeper than $.716$.
