# A smooth angular lobe on the half-radius material and its full-surface displacement test

Use the [half-radius disk, stationary wall and lengthened metric](R938-the-half-radius-disk-a-wider-wall-and-both-interior-ball-budgets.md), including the registered embedded radial graph before the overhang. Its cylindrical coordinates are $(r,\theta,z_0)$. Put $u=\operatorname{clip}_{[0,1]}((s-a)/(15/4))$, $v=S(u)$, where $S$ is the quintic smoothstep extended constantly at its endpoints. Define the following single physical cap:
$$
 h(\theta)=((1+\cos\theta)/2)^k,\quad f=S(u/.16)S(4(1-u)),\quad
 z=Z_t+(z_0-Z_t)\{1+f[.18-1+(\mu-.18)h]\}.
$$
With $Z_t=\operatorname{fl}(-1.30)$ let
$$
 B(z)=\sqrt{3.595^2-(z+1.75)^2}-1.38,\qquad
 C(z)=\frac{B(z)+1.85-\sqrt{(B(z)-1.85)^2+.0001^2}}2 .
$$
Set
$$
 w=.999h(\theta) S((u-.025)/.110)S((z+.9)/.55),\qquad
 r_1=(1-w)r+w C(z),\qquad X=(r_1 e_r(\theta),z).
$$
The public source specifies five choices of $(k,\mu,u_*)$ in order. They have $16\le k\le48$, $1.08\le\mu\le1.14$, and $.16\le u_*\le.18$. The radial height and support differ from the $51$-coefficient seed. All choices keep the same material metric and the same two genuine open hard patches.

## The entire registered family

The height multiplier is at least $.18$. Changing height on the original graph preserves embedding. The original radius is at most $R_b<1.371$, and $Z_t\le z<.532$ because the original continued disk height is below $.305$ and the multiplier at most $1.14$. Throughout this interval $B>1.39$ and $1.371<C<\min(B,1.85)$. For fixed physical $\theta,z$, $w$ increases with the original radius via its nondecreasing material coordinate $u$. Thus the radial change has derivative $1-w+w_r(C-r)\ge .001$. On the inner open hard collar $w=f=0$; on the outer flat collar $f=w=0$. All two-jets at the two registered seams are genuine derivatives of the same functions. Where $z=Z_t$ these changes fix the radius. Consequently the moving cap and stationary wall remain a single closed embedded $C^2$ surface. Use $R_\beta X(s,\phi-\beta)$ on the moving side and keep the marked stationary piece fixed. This gives a family continuous in $C^2$, preserving the hard openings and holding area.

The smooth diameter is below four. Indeed $r_1<1.85$ and $r_1<B(z)$ throughout. Every moving point is at distance below $3.595$ from the stationary core cylinder $r\le1.38$, $-1.75\le z\le-1.69$. The hard disk obeys the same bound. Including the parallel radius and the engravings, all mixed distances are below $3.595+.400025$. For moving pairs use the center $(0,0,-.75)$. If $z\le-.15$, $r_1^2+(z+.75)^2<1.85^2+.601^2<1.95^2$. On $[-.15,.532]$, $B(z)^2+(z+.75)^2$ is convex: after expansion its only nonlinear term is $-2(1.38)\sqrt{3.595^2-(z+1.75)^2}$. Squaring positive quantities at each of the two endpoints gives a value below $1.95^2$. Thus all moving pairs are less than $3.90$ apart. Stationary pairs are controlled by the half-disk wall estimate. These statements hold for every yaw, regardless of which lobe choice is tested.

## One registered source and the entire smooth target

Take $u=u_*$, $\phi=0$ in the displayed cap. Write its actual coordinates as $(R,0,Z)$. The quarter-turn surface includes $(0,R,Z)$ at the shifted material angle $\pi/2$. A lower bound on its distance from every point of the phase-zero surface gives an unaligned Hausdorff lower bound in the required direction. The test asks whether its squared distance exceeds $(6/5)^2$ everywhere. If this holds then $\delta_{\rm hold}>6/5>0.3D$ by the proved whole diameter bound. This implication requires no PL interpolation or angular sampling.

The stationary height is at most $Z_t$, while the source is measured against that actual height. The closed right planar opening shares the same height. For the whole moving component in the half-plane $y\le0$ the distance is at least $R$. For the remainder, write $c=\cos\phi$ and $\sin\phi=\sqrt{1-c^2}$. The full Enneper disk through its true $1/200$ extension is covered by radial parameter and $c\in[-1,1]$. The free sleeve is covered by $(u,c)\in[0,1]\times[-1,1]$. If the original graph has horizontal coordinate $A e^{i\phi}-b e^{-3i\phi}$, then
$$
 r^2=(A-b)^2+16Abc^2(1-c^2),\quad
 r\cos\theta=c(A+b(3-4c^2)),\quad
 r\sin\theta=\sqrt{1-c^2}(A+b(4c^2-1)).
$$
The factor multiplying $\sin\phi$ is positive. These formulas determine the true angular gate without an inverse trigonometric branch. The code uses the complete positive-radial primitive of the two physical end clocks, inverts $r_E+r_E^3/3$ by integer comparisons, and evaluates $(r_1\cos\theta)^2+(r_1\sin\theta-R)^2+(z-Z)^2$ on each rectangle with outward dyadic arithmetic. The source $R,Z$ is enclosed by that same formula at its fixed marker. Square roots of both endpoints use integer square roots with outward rounding. The radius and height intersections used in the evaluator are the all-domain bounds in the preceding paragraph and $r\ge .5-.5^3/3>.45$. A strict negative comparison at one actual rectangle midpoint records an enclosed closer point. An unproved rectangle or exhausted visit budget gives no positive declaration.

The numerical test addresses this specific displacement on the entire smooth surface. Qualifying the same family also requires the whole moving metric, principal curvatures and reach at the revised ratio. In particular a steep but smooth lobe can have excessive curvature. Those requirements remain independent.
