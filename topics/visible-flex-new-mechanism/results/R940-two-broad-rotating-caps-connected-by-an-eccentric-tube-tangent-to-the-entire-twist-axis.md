# Two broad rotating caps connected by an eccentric tube tangent to the entire twist axis

**Proved.** Two round ends of radius $2.15$ move by opposite rotations on a family of $C^{1,1}$ embedded spheres with
$$
  9.9760<D_0<9.9761,\qquad \mathrm{reach}\ge1.005,\qquad
             \delta_{\rm mat}>3.035,\qquad \delta_{\rm E}>.0011 .
$$
The changes occur at the same last pose. Between the two ends a tube is tangent to a straight segment of length $3.42$ on the rotation axis. Its normal along that segment turns with speed less than $.84$ per unit length. There is a fixed positive length at each end where the motion of this contact neighborhood is already the end rotation. This provides a physical carrier for the [sharp longitudinal joint](R940-a-longitudinal-twist-between-two-flat-seats-has-sharp-unit-curvature-cost.md).

The carrier itself has variable area. The core includes an arc of zero thickness. We check the entire normal tube, including the points where that arc starts thickening.

## 1. A spine with controlled turning

Use $y$ for axial coordinate and take $Q_\theta$ to be the positive rotation of the transverse $(x,z)$ plane. Set $n(\theta)=Q_\theta e_z$ and
$$
 b=1.005,\quad R=2b,\quad h=1.71,\quad A=2.15,\quad F=A-b=1.145,
 \qquad D=\sqrt{2RF-F^2},\qquad H=h+D .
$$
The rotation parameter is $q\in[-\pi/4,.782]$. On $|y|\le h$ use the spine
$$
             P(y)=(C(y),y),\qquad C(y)=-b n(\theta(y)),\qquad
             \theta'=\frac{v}{b\sqrt{1-v^2}},\quad \theta(0)=0.
$$
Here $v=v_q(y)$ will be smooth, even in $y$, zero in fixed collars at $\pm h$ and continuous with all derivatives in the parameter, with
$$
 \theta(h)=q,\qquad |v|\le .645,\qquad
                   (v')^2+v^4/b^2<1/R^2 .                               \tag{1}
$$
In particular $|\theta'|<.84$. The unit tangent has transverse component $-v n'(\theta)$ and axial component $\sqrt{1-v^2}$. Differentiation in arclength gives the left hand side of (1) as its squared curvature.

To construct $v$, start from either end in inward axial distance and integrate
$$
       \frac{dv}{d(h-|y|)}
             =\frac{c}{2b}\sqrt{1-4v^4},\qquad c=.998 ,
$$
from zero to $u=.645$, then stay constant. The distance used for the increase is
$$
     d=\frac{2b}{c}\int_0^u\frac{dx}{\sqrt{1-4x^4}}<1.437
$$
and the corresponding angle is
$$
     \frac2c\int_0^u\frac{x\,dx}{\sqrt{1-x^2}\sqrt{1-4x^4}}>.563 .
$$
For example for the first integral use the upper right sum on 500 equal intervals, and for the second the lower left sum. With the displayed factors the sums are less than $1.43657$ and greater than $.56320$, respectively. These bounds can be reproduced by bracketing each square root with consecutive multiples of $10^{-9}$ by squaring. The remaining angle is at least $(h-1.437)u/(b\sqrt{1-u^2})$, so the total exceeds $.792$. Insert a sufficiently small flat collar before starting the motion and smooth the resulting even profile by convolution with a still smaller nonnegative even mollifier. Inequality (1) holds with a strict uniform margin before smoothing almost everywhere, hence also after smoothing by convexity of $(v')^2+v^4/b^2$. Keep the total angle greater than $\pi/4$. Multiplying this profile by a factor in $[-1,1]$ now produces every required $q$, smoothly by the strictly positive derivative of the angle integral with respect to the factor.

## 2. Two end solids and a common exterior ball bound

In the core $K$ retain just the spine for $|y|\le h$. On $y=\sigma(h+s)$, $\sigma=\pm1$, $0\le s\le D$, use the filled disk centered transversely at $C(\sigma h)$ with radius
$$
                  f(s)=R-\sqrt{R^2-s^2}.
$$
In particular $f(0)=f'(0)=0$, $f(D)=F$. The surface is the distance $b$ level of $K$.

At every foot of the core we claim that every unit nearest direction has an empty open ball of radius $R$ tangent in that direction. On the interior spine all unit normals are allowed. First verify the spine against itself. Its entire length is at most $2h/\sqrt{1-.645^2}<\pi R$. On a subarc of length $s$ in either order the angle of the tangent after length $l$ to the first tangent is at most $l/R$. Thus the length of the chord is at least $2R\sin(s/(2R))$ by projecting on the central tangent. Its angle to the first tangent $T$ is at most $\beta=s/(2R)$. Indeed for each unit $U\perp T$, the projection of the running tangent on $U\cos\beta-T\sin\beta$ is at most $\sin(l/R-\beta)$, since sine is increasing on $[-\beta,\beta]$. This integrates to zero. Consequently a unit normal times the chord in scalar product is at most the squared chord length divided by $2R$.

At a spine foot the center of any such normal ball has axial coordinate $Y$ between $-h$ and $h$. The axial component of the normal is bounded by $|v|$ and (1) gives $R|v(y)|\le h-|y|$. To test the upper end put $a=h-Y\ge0$. The transverse distance of the ball center from $C(h)$ is at least $\sqrt{R^2-a^2}$ when $a<R$. At station $s$ with $a+s<R$, the two planar radii to compare sum to
$$
            f(s)+\sqrt{R^2-(a+s)^2}\le\sqrt{R^2-a^2}.
$$
This follows by differentiating in $s$. Larger $a+s$ require no check, and the argument also applies to the lower end.

Conversely consider a foot in the upper solid. In a side normal direction with nonzero transverse component the upper normal ball center has axial coordinate $Y\ge h$. To see this, at an interior circular edge of a section the radial support has slope $f'(s)$, and the axial normal component is $-f'(s)/\sqrt{1+f'(s)^2}=-s/R$. At the last station the allowed outward axial components can only increase. These assertions follow by differentiating along radial and meridional feasible variations. At the planar end interior the normal is purely axial. At $s=0$ both axial tangents are available and every normal is transverse.

The ball avoids the entire same end by the scalar support argument of the [flared shell](R940-a-flared-twisted-shell-passes-every-cross-end-chord-test-on-the-twelve-moving-marks.md), since $f'/\sqrt{1+f'^2}=s/R$. In particular it avoids the point at $s=0$. Write $a=Y-h$. At a spine point $y=h-s$ with $a+s<R$, use
$$
        |C(h-s)-C(h)|\le\int_0^s\frac{t\,dt}{\sqrt{R^2-t^2}}=f(s),
$$
where the radical formula for $f$ is used up to $R$. This follows from $R|v(h-t)|\le t$. The very same sum inequality shows avoidance of the spine. The other end lies at axial distance at least $2h>R$. Reflection gives the remaining cases. This proves the full exterior ball assertion, including at the point sections of the solid.

## 3. The actual surface and diameter

By the [projection argument](R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md) the level at $b$ is $C^{1,1}$ with reach at least $\min(b,R-b)=b$. Each end is a disk. Explicitly the outward parallel of the rising core profile has meridian
$$
      \rho=R-(R-b)\cos\alpha,\qquad
          |y|=h+(R-b)\sin\alpha,\qquad 0\le\alpha\le\arcsin(D/R)
$$
about the center of that end. From its last point the outward parallel continues on the radius $b$ arc about $(F,H)$ to the top disk of radius $F$ at $|y|=H+b$. The largest transverse radius there is $A$ at $|y|=H$. These normals exhaust the side, rim and planar end cones. The spine normal circles form an embedded annulus by the ball estimates. Their axial components give $|y_{\rm surface}|\le h$, meeting the end disks precisely in their edge circles. The whole surface is a sphere, varying continuously in $C^1$ charts. On the annulus smooth moving normal frames give explicit parameterizations. The adjoining collars are straight circular cylinders next to fixed translated profiles in the rotating end frames.

The line $(0,y)$ for $|y|\le h$ is the image of the normal $n(\theta(y))$ at the spine, since $C'(y)$ is perpendicular to that normal. In particular it lies on the actual level with tangent directions $e_y,Q_{\theta(y)}e_x$. At the two ends the entire caps and cylinder collars rotate through $\pm q$ from their zero poses.

For every $q$ the diameter is exactly
$$
              D(q)=2\left(b+\sqrt{H^2+(F+b|\sin q|)^2}\right).             \tag{2}
$$
Indeed center the core bound at the midpoint of the two terminal disk centers. All end sections are within the corresponding core radius by monotonicity of both $s$ and $f(s)$. The spine is within distance $\sqrt{h^2+4b^2}$, smaller than that radius. The largest core chord is attained on opposite edges of the two terminal disks in the direction of their transverse center difference, using opposite points also when this vanishes. Parallel offset adds $2b$. Substitution gives
$$
     9.97604<D(-\pi/4)<9.97605,\qquad 9.97379<D(.782)<9.97380 .
$$
The diameter difference gives $\delta_{\rm E}>.0011$.

Use on each cap four marks equally spaced on its radius $A$ circle at height $\pm H$, moving rigidly with the cap. These disjoint disks can be registered throughout. For example choose normal frames on the spine matching the rotating end frames by taking the first vector $n(\theta)$ and the second its oriented perpendicular in the normal plane. In bounding the marked change one may even subtract the mean residual separately in each group of four. Their centered clouds have isotropic transverse covariance $A^2 I/2$, with first-to-last transverse rotations through opposite angles $\pm\gamma$, $\gamma=\pi/4+.782$. The averaged centered cross moment is therefore $(A^2/2)\cos\gamma$ times transverse projection. Since $\cos\gamma>0$, no orthogonal comparison improves the centered mean square over the identity. Thus
$$
                     \delta_{\rm mat}\ge 2A\sin(\gamma/2)>3.035 .
$$
The numerical comparisons use the Taylor series through degree fourteen for sine with the next term bounding the remainder, and squaring for square roots.

The middle tube has area $2\pi b$ times the spine length by integrating its normal-circle area density in angle. That length is strictly larger at the first pose than at $q=0$. Thus the unchanged carrier alone cannot have one metric. The motion of the whole straight contact region and the strict tube bounds will allow an actual common-metric strip between the rigid ends.
