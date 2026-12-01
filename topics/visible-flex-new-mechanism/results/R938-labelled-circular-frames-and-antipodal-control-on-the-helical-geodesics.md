# A labelled circular frame for each closed helical geodesic under a reach bound

On the analytic helical cylinder the material curves $s=\mathrm{constant}$ are closed geodesics of length $2\pi R$, with material angle proportional to arclength. This follows from the [helical first form and its closed geodesic evolution](R938-closed-geodesic-latitudes-evolving-on-the-actual-helical-metric.md). Suppose a $C^2$ realization of that metric has reach at least $\tau$. For the example $R=21/200$, $\tau=47/500$, on **each entire circle** there is an isometric frame $Q:\mathbb R^2\to\mathbb R^3$ such that
$$
\sup_\theta\left|X(s,\theta)-c(s)-RQ(s)(\cos\theta,\sin\theta)^T\right|<.047,
\qquad c(s)={1\over2\pi}\int_0^{2\pi}X(s,\theta)\,d\theta .
$$
The angle in this formula is the given material angle. The frame can vary with $s$. No planarity assumption on any individual latitude is required.

## The high modes and their antipodal cancellation

More generally consider a closed regular $C^2$ curve $X(\theta)$ parametrized with constant speed $R$ on $[0,2\pi]$ and with space curvature at most $1/\tau$. A geodesic of the surface satisfies this curvature bound because its acceleration is normal to the surface and the reach bounds both principal curvatures. Let $T=X_\theta/R$, let $\Delta=(R/\tau)^2-1$, and use Fourier coefficients normalized by the full period. Closure gives $\widehat T_0=0$. Since $|T|=1$ and $|T_\theta|\le R/\tau$, Parseval gives
$$
0\le\sum_{|n|\ge2}(n^2-1)|\widehat T_n|^2\le\Delta .
$$
In particular $R\ge\tau$. Set $A=2\langle X\cos\theta\rangle$, $B=2\langle X\sin\theta\rangle$, and $E=X-c-A\cos\theta-B\sin\theta$. For $n\ne0$, $\widehat X_n=R\widehat T_n/(in)$. Cauchy–Schwarz, including both signs of the index, bounds
$$
 \|E\|_\infty\le e=R\sqrt{\Delta(7/2-\pi^2/3)},\qquad
 {1\over2}\|E(\cdot+\pi)-E\|_\infty\le e_o=R\sqrt{\Delta(5/2-\pi^2/4)} .
$$
Indeed the sums of $1/[n^2(n^2-1)]=1/(n^2-1)-1/n^2$ over $|n|\ge2$ and over odd $|n|\ge3$ are the two displayed constants. Use $\sum_{n\ge2}1/(n^2-1)=3/4$ and $\sum_{k\ge1}1/[(2k+1)^2-1]=1/4$. These summable majorants justify uniform evaluation. The odd-mode bound controls the error in comparing the antipodal half-differences to the first harmonic.

## Global diameter and every antipodal chord

The diameter $d$ of this closed curve satisfies $d\le2\tau+\pi(R-\tau)$. At the two points attaining the diameter the tangent is perpendicular to the joining unit direction $u$. Traverse either complementary arc from the first to the second point. Near the two ends its projected unit speed in the $u$ direction is at most $\sin(l/\tau)$ for arclength $l\le\pi\tau/2$ from the nearer end. This is the tangent turning bound. An arc shorter than $\pi\tau$ has projected displacement at most $2\tau(1-\cos(\mathrm{length}/(2\tau)))\le2\tau$. If $d>2\tau$ both arcs have length at least $\pi\tau$, and each incurs an end deficit $2\tau(\pi/2-1)$ relative to its length. Summing proves the asserted upper bound. For $d\le2\tau$ it follows from $R\ge\tau$.

Assume now $R\le2\tau$. Along an arc of length $\pi R$ project its tangent onto its own unit tangent at the arc midpoint. At arclength $l$ from the midpoint this projection is at least $\cos(l/\tau)$, since $|l|\le\pi R/2\le\pi\tau$. Integration gives, for every starting label,
$$
 |X(\theta+\pi)-X(\theta)|\ge2\tau\sin(\pi R/(2\tau)).
$$
The two ends used here are genuine antipodal *material labels*, independently of the shape of the curve.

Write $M=[A\ B]$. By the odd estimate every directional length $|Mv|$ for $|v|=1$ lies in $[a,b]$ with
$$
 a=\tau\sin(\pi R/(2\tau))-e_o,\qquad
 b=\tau+\pi(R-\tau)/2+e_o.
$$
When $a>0$ the polar factor $Q=M(M^TM)^{-1/2}$ is an isometric frame and extends to a proper rotation of three-dimensional space. The labelled-circle error is bounded by
$$
 e+\max\{|R-a|,|b-R|\}.
$$
The singular values of $M$ lie between $a$ and $b$, which proves this estimate even when the first two harmonic vectors in material coordinates are neither orthogonal nor equal in length. For a continuous family of regularly parametrized curves $M$ and $Q$ depend continuously on the parameters wherever $a>0$.

For the stated helical parameters, $R/\tau=105/94$, $\Delta=2189/8836<1/4$. Using $333/106<\pi<22/7$ gives $e<.0242$ and $e_o<.0096$. Since $\pi R/(2\tau)=\pi/2+11\pi/188$ and $11\pi/188<.184$, $\tau\sin(\pi R/(2\tau))>.0924$. Also $\tau+\pi(R-\tau)/2<.1113$. Consequently $a>.0828$, $b<.1209$, and the error is less than $.0242+.0222<.047$.

## Average axial transport and the material coordinate

In the helical chart $p=R\theta$ and $g=H^2ds^2+(dp+v\,ds)^2$, the vector $Z=(X_s-vX_p)/H$ is a unit vector. The quantity $v$ is independent of angle and $\langle H\rangle=1$. Periodicity then gives
$$
 c'=\langle HZ\rangle,\quad |c'|\le1,\qquad
 A'=(v/R)B+2\langle HZ\cos\theta\rangle,\qquad
 B'=-(v/R)A+2\langle HZ\sin\theta\rangle .
$$
These identities couple different circles without fixing their fitted frames artificially. The signs follow from integrating the angular derivative of the genuine periodic position. They apply to the exact analytic helical metric on its cylindrical part. The caps and the realization of the whole motion are additional constraints.

For a different measured curve with speed $a\le|X_\theta|\le b$ and $a>0$, use its true arclength coordinate and radius $R'=\langle|X_\theta|\rangle$. If the curve on a surface of reach $\tau$ has measured geodesic curvature bounded by $k_g$, the same argument uses $1/\tau'=\sqrt{\tau^{-2}+k_g^2}$, subject to $R'\le2\tau'$ for the antipodal estimate. Upon returning to the original angle its reference circle moves by at most
$$
 2\pi R'\, {\sqrt b-\sqrt a\over\sqrt b+\sqrt a}.
$$
Indeed the cumulative discrepancy between normalized arclength and angle is the integral of a zero-mean function. At fixed mean $m$ the total positive excess divided by $m$ is at most $2\pi(b-m)(m-a)/[m(b-a)]$, by the chord bound for the convex function $(x-m)_+$. Maximizing over $m$ gives the displayed result, with zero discrepancy for $a=b$. A uniform bound on the three Gram entries alone does not control a material curve's geodesic curvature. An empirical helical mesh using its own finite initial field must therefore measure these quantities or transfer them to its intended coherent model before applying the exact-circle conclusion.

## A shared curvature budget for the circle and its axial field

Let the normalized period average be $\langle\cdot\rangle$. Put $E=\sum_{|n|\ge2}(n^2-1)|\widehat T_n|^2$, where $T=X_p$. At each radius of the analytic helical cylinder take the oriented axial tangent $Z=(X_s-vX_p)/H$. For an exact $C^2$ isometric realization with reach at least $\tau$ the following full-circle estimates hold:
$$
 E+\langle|Z_\theta|^2\rangle\le\Delta,\qquad
 E+1-|\langle Z\rangle|^2\le\Delta.
$$
The two orthonormal tangents $T,Z$ are intrinsically parallel along the unit-speed geodesic of constant $s$. Parallelism of $Z$ follows by differentiating its orthogonality to $T$ and its unit length in the tangent plane. Both ambient derivatives along $p$ are therefore normal. Their normal coefficients are $\mathrm{II}(T,T)$ and $\mathrm{II}(T,Z)$ with one and the same surface normal. Consequently
$$
 |T_\theta|^2+|Z_\theta|^2=R^2|S T|^2\le (R/\tau)^2 .
$$
No division by the space curvature of the latitude is needed. Its closed position gives $\langle T\rangle=0$ and $\langle|T|^2\rangle=1$. Parseval yields $\langle|T_\theta|^2\rangle=1+E$. Subtraction proves the first assertion. The periodic Wirtinger inequality applied to each component of $Z-\langle Z\rangle$ gives the second, since $|Z|=1$. In the high-mode and odd-mode position bounds above one can consequently use $E$ in place of $\Delta$ on that circle.

Suppose $\Delta<1$ and write $z=\langle Z\rangle/|\langle Z\rangle|$ and $M=\max_\theta H$. The actual axis centroid satisfies
$$
 1\ge |c'|\ge c'\cdot z
   =1-\langle H(1-Z\cdot z)\rangle
   \ge 1-M\big(1-\sqrt{1-\Delta+E}\big).
$$
Here $H>0$ has mean one. For $R=21/200$, $\tau=47/500$ and the specified helical profile, $0\le k(s)\le1/.212$. Hence $M\le1+.105/.212<3/2$. Since $\Delta<1/4$ and $\sqrt{3}/2>43/50$, every one of the true centroid speeds is greater than $79/100$. Its direction varies with material radius, so this estimate bounds its curve length from below without specifying a lower bound for a chord joining nonadjacent centroids.

The transport of the first harmonic has a corresponding joint constraint. Write $a=Rk(s)$, so $H=1+a\sin\theta$. Subtract $z$ inside the two first harmonic integrals of $HZ$. Orthogonality of $1,\sqrt{2}\cos\theta,\sqrt{2}\sin\theta$ and Bessel's inequality give
$$
 |c'-z|^2+
 \frac12|A'-(v/R)B|^2+
 \frac12|B'+(v/R)A-az|^2
 \le \langle H^2|Z-z|^2\rangle
 \le 2M^2\big(1-\sqrt{1-\Delta+E}\big).
$$
This couples the registered transverse orientation, the centroid, and the deviation of the same circle from a first harmonic. It uses the original angular labels and time-independent material connection.

These requirements yield spatial directions on an affine family of true positions $Y$. On a fixed material mesh $T_\theta=Y_{\theta\theta}/R$ and
$$
 Z_\theta=\frac{Y_{s\theta}-(v/R)Y_{\theta\theta}}{H}
          -\frac{H_\theta}{H^2}\big(Y_s-(v/R)Y_\theta\big)
$$
are affine in the Cartesian coefficients. Thus the pointwise bound on the joint six-vector is a convex norm constraint at every selected label. A fixed unit direction close to the measured mean gives an affine lower support for the centroid row. On a Cartesian line segment in the space of fields the upper joint norm at any interior fraction is bounded by the larger endpoint norm, at a common material label. The exact identities above use the stated analytic metric and reach. A finite family measured against a different induced metric needs the corresponding connection comparison before these bounds can serve as a certificate.

### The actual first form when the measured latitude has geodesic curvature

On a regular annular chart $(s,\theta)$ let an arbitrary fixed $C^2$ reference immersion $F$ induce $g$. Define
$$
 a=|F_\theta|,\quad T_0=F_\theta/a,\quad h=F_s\cdot T_0,\quad
 H=|F_s-hT_0|,\quad Z_0=(F_s-hT_0)/H,\quad
 \omega=Z_0\cdot (T_0)_\theta .
$$
For any $C^2$ isometric realization $Y$ of this *same* first form put $T=Y_\theta/a$ and $Z=(Y_s-hT)/H$. Its intrinsic connection in this oriented orthonormal frame is the one computed from $F$. The ambient normal parts along $\theta$ are thus $T_\theta-\omega Z$ and $Z_\theta+\omega T$. Taking their squared norms and using the norm of the shape operator on $T$ gives
$$
 |T_\theta-\omega Z|^2+|Z_\theta+\omega T|^2\le a^2/\tau^2 .
$$
This estimate also holds at any zero of the normal curvature of the material latitude. With $r=\langle a\rangle_\theta$, let $x$ be its arclength angle, $dx=a\,d\theta/r$, and use $\langle\cdot\rangle_x$ for the full period average in that angle. The unit tangent has mean zero. The two intrinsic derivative components in $x$ each have magnitude $|r\omega/a|$. Parseval and Wirtinger give
$$
  E_x+\langle|Z_x|^2\rangle_x
      \le (r/\tau)^2-1+2\langle (r\omega/a)^2\rangle_x,\qquad
  1-|\langle Z\rangle_x|^2\le\langle|Z_x|^2\rangle_x ,
$$
where $E_x=\langle |T_x|^2\rangle_x-1\ge0$. In particular the square root of the positive part of one minus the first right-hand side is a lower bound for $|\langle Z\rangle_x|$. All reference coefficients, including $a_\theta,h_\theta,H_\theta$ and $\omega$, require only the two true jets of $F$. The six-vector upper bound is a convex condition on an affine Cartesian field $Y$. Taking weighted mean values of $Z$ on a finite ring supplies a numerical lower-norm objective. Over a linearly interpolated Cartesian segment those means are affine, and their smallest norm is the distance of their segment to the origin. Finite quadrature of the means and finite angular sampling are separate approximations to the two full-circle requirements.
