# An analytic polar disk joins a full flat annulus and four independent cylindrical sectors at quadratic parabolic contact

**Proved.** The fourth angular harmonic in the [square-root potential](R940-an-exact-angular-square-root-disk-crosses-from-negative-to-positive-curvature-with-a-whole-rolling-tube.md) gives an exact positive disk with a regular umbilic pole, an entire terminal orbit of zero intrinsic curvature, and a **positive-width flat annulus** continuing its full position two-jet. The annulus is closed around the disk, including the four marks where its limiting ruling is tangent to the orbit. There are four sectors that can be bent independently by arbitrary smooth curvature profiles of one variable, with only the initial curvature prescribed. Each can also contain a true open plane region. All these choices use the same intrinsic metric with rotational angular coordinate.

The example is a $C^2$ embedded disk, with any fixed finite rolling radius available by choosing its parameter sufficiently small. It has a nonambient angular action on its curved part. There are also genuine common-metric motions with noncongruent images, by varying a sector. The motion of this near-plane piece by itself does not deliver the prescribed large displacement or close the surface.

## A fourth-harmonic version of the analytic disk

Retain $r=w(s)$, $W=w_s$, $t=w^2$, $\tau=\sqrt{1-t}$, and the meridian and angular frame of the preceding construction. Now let
$$
 D=tB,\quad Z=S\tau+tU/2,\quad
 K=\frac{U^2-D^2\tau^2}{2\tau Z},\quad
 M=\frac{SU+tD^2\tau/2}{\tau Z}.
$$
Use
$$
 (W^2)_t=-K,\qquad S_t=M/W,\qquad
 B_t=\frac{2B}{t}\left(\frac1{W\tau}-1\right),\qquad
 U_t=K/W+M/2-\tau K/2 .
$$
At zero take
$$
                   W=1,\qquad S=2,\qquad U=2p,\qquad B=p b .
$$
We will solve for $b$ near $27/8$ and a terminal $t_*$ near $3/4$, with $p>0$ sufficiently small. The solution is analytic up to and beyond $t_*$, analytically depending on these parameters. As before, set $Q(t)=\int_0^1K(ut)\,du$, $W^2=1-tQ$, so the last apparent singular coefficient in $B_t$ uses $(Q\tau^2+1)/(W\tau(1+W\tau))$ in place of $(1/(W\tau)-1)/t$. The same analytic contraction at zero applies, and ordinary continuation on a fixed compact interval through $3/4$ follows from the base solution $W=1,S=2,B=U=0$ at $p=0$.

With $c=\cos(4\theta)$, $b_1=\sin(4\theta)$ define
$$
 P=\sqrt{(S+tD c/2)/2},\qquad
 k=(M+D c/\tau)/(2P),\quad m=-D b_1/(2P),\quad
 n=(U-D\tau c)/(2P).
$$
They solve the full immersion equations. Indeed $(tD/2)_s=2wD/\tau$, so $wk=P_s,\ w^2m=P_\theta$. Gauss follows from
$$
                    MU-D^2=2KS,\qquad U/\tau-M\tau=tK.
$$
The other Codazzi equation is $P_{\theta\theta}=w^2(wn)_s-w W P_s$. The left side is $-2tD c/P-t^2 D^2 b_1^2/(4P^3)$. As in the second-harmonic proof the term from differentiating $1/P$ is reduced by Gauss and the two comparisons left are
$$
 W(U-M)+2tW U_t=2tK,\qquad
 W(\tau+1/\tau)D+2tW(D\tau)_t=4D .
$$
These follow directly from the equations for $U,B$.

Here $tD c$ is analytic in Cartesian coordinates $x=r\cos\theta,y=r\sin\theta$. In the trace the angular coefficient of the numerator has order $O(t^2)$. For the traceless part in the regular frame the three terms, with denominator $2P$, are
$$
 (M-U)e^{2i\theta},\qquad
 \tfrac12 D(\tau+1/\tau-2)e^{6i\theta},\qquad
 \tfrac12 D(\tau+1/\tau+2)e^{-2i\theta}.
$$
Their coefficients are $O(t),O(t^3),O(t)$ respectively. Thus the shape is analytic across the pole with both eigenvalues $p$. Integration on the simply connected disk gives a single real analytic immersion, just as before. Again the trace is not rational in the angular exponential at $t>0$ for $p>0$ small, by the distinct roots of $S+tD c/2$. In particular no ambient rotation implements the angular action.

## The two terminal conditions and the order of contact

We impose
$$
                        U=D\tau,\qquad W=2\tau                                   \tag{1}
$$
at $t_*$. The first gives $K=0$, with $M=D/\tau$ and rank-one shape everywhere on the orbit. The second determines how the limiting rulings will leave it.

Uniformly through this region with all fixed derivatives, the first-order formulas at $p=0$ are
$$
 W=1+O(p^2),\qquad S=2+O(p),\qquad U/p\to 2/\tau,\qquad
 B/p\to b\left(\frac2{1+\tau}\right)^4 .
$$
They follow by differentiating the regular initial value problem. Divide the first residual of (1) by $p$, which extends analytically to zero. At $t=3/4$ its limit is $4-32b/27$. The second limiting residual $1-2\tau$ has derivative $2$ in $t$ there. Hence the implicit function theorem gives true analytic $b(p),t_*(p)$ near these values.

Put $C=U-D\tau$. At a zero of $C$ direct substitution gives
$$
                      C_t=D(1/\tau-2/W)/t .
$$
Consequently $C_t=0$ at (1). Moreover the limit of $C/p$ at the solved $b$ is
$$
 \frac2\tau\left(1-\frac{27\tau^2(1-\tau)}{(1+\tau)^3}\right)
      =\frac{2(1-2\tau)^2(1+7\tau)}{\tau(1+\tau)^3}.                        \tag{2}
$$
It has a unique zero of order two at $\tau=1/2$ on this interval, and is positive on the rest. By uniform convergence through the second derivative and the exact value and derivative at the moving terminal point, $C$ is positive before $t_*$ and has a quadratic zero there. Also $U+D\tau>0$ throughout by its first-order formula. This proves $K>0$ on the open disk and a quadratic limiting zero, with a positive shape on the interior.

For the second identity in (2), expanding gives $(1+\tau)^3-27\tau^2(1-\tau)=1+3\tau-24\tau^2+28\tau^3$. The constant and linear coefficient in particular come from the factor $(1-2\tau)^2(1+7\tau)$.

## Developing the entire flat annulus

In this section use $w_0,W_0,\tau_0,D_0$ for the terminal values. Continue $w$ linearly with slope $W_0$ for meridian width $.005$. The metric is $C^2$ across the join since $w_{ss}=0$ there. Its exterior is flat. In an unwrapped local development the polar angle is $\alpha=W_0\theta$ and the starting radius is $R=w_0/W_0$. Thus $R\to\sqrt{3}/2$. Develop at radius $R+u$, $0\le u\le.005$, writing $e_r,e_\theta$ for the radial and positive angular unit vectors. This notation is local on the flat cone. All the pieces below have periodic material definitions; we do not identify the entire annulus with a single planar region.

At the orbit, in its meridian and parallel frame, the second form is
$$
 \frac{D_0}{P}
 \begin{pmatrix}
    \cos^2(2\theta)/\tau_0&-\sin(2\theta)\cos(2\theta)\\
    -\sin(2\theta)\cos(2\theta)&\tau_0\sin^2(2\theta)
 \end{pmatrix}.
$$
On each of the four intervals between the zeros of $\sin(2\theta)$ use its unit kernel direction pointing outwards,
$$
 L=\frac{\operatorname{sgn}(\sin2\theta)}{q}
           \big(\tau_0\sin(2\theta)e_r+\cos(2\theta)e_\theta\big),\quad
 q^2=\cos^2(2\theta)+\tau_0^2\sin^2(2\theta),\quad
 a=L\cdot e_r=\frac{\tau_0|\sin(2\theta)|}{q}.
$$
The derivative of the absolute angle of $L$ in the developed plane is
$$
 \varphi'=W_0-\frac{2\tau_0}{q^2}
       =-\frac{W_0(1-\tau_0^2)\sin^2(2\theta)}{q^2}.
$$
In particular $\varphi'/a$ tends to zero at each endpoint. Without the second condition of (1) this cancellation would be lost.

Use rays $R e_r(\alpha)+l L(\theta)$ for $l\ge0$. Their signed transverse angular speed in the direction perpendicular to $L$ is
$$
                       w_0 a+l\varphi' .
$$
It stays strictly positive in the proposed annulus. Indeed $l\le\sqrt{(R+.005)^2-R^2}<.10$ and $|\varphi'|/a\le W_0(1-\tau_0^2)/\tau_0^2<3.2$ for sufficiently small $p$, while $w_0>.85$. The radius increases along a ray, so at any fixed radius the angular coordinate reached by these rays increases strictly with the starting angle. At radius $R+u$ each interval covers the interval between its two endpoint angles moved inward by
$$
                       \delta(u)=\arccos(R/(R+u)).
$$
Indeed at the left endpoint the limiting direction is positive tangent, at the right endpoint negative tangent. The moved intervals have positive length since $2\delta(.005)<.23<W_0\pi/2$. The remaining four gaps are precisely the regions beyond the four tangent lines at the corresponding marks. In coordinates $(x_0,y_0)$ along the outward radius and positive tangent, with origin at one such mark, its gap is
$$
              x_0\ge0,\qquad (R+x_0)^2+y_0^2\le (R+.005)^2 .
$$
This partitions the **entire** annulus including the angular seam.

## A single physical position through the grazing rays

For a ray starting at $\theta$ map it to
$$
                       X_0(\theta)+l\,\widehat L(\theta),
$$
where $X_0$ is the position on the polar rim and the hat uses the corresponding unit meridian and angular tangents there. This is an exact isometry on the ray region. The angular derivative of $\widehat L$ is just the lifted planar derivative because the normal part is the second form paired with its kernel. Thus both coordinate columns of the ray parametrization are lifted by the same isometry of the two tangent planes. The surface normal is the starting normal along that ray.

Write $\kappa_0(\theta)$ for the nonzero eigenvalue of the shape tensor on the rim, in our signed convention. On a ray the ruling remains in the kernel, and the other eigenvalue is
$$
               \kappa_0(\theta)\frac{w_0 a}{w_0 a+l\varphi'} .                \tag{3}
$$
This follows by differentiating the unchanged normal in the angular direction and comparing the two transverse speeds. The expression tends to $\kappa_0$ at a tangent mark **uniformly throughout the ray length in the collar**, since $\varphi'/a\to0$. The tangent frames there also tend to the corresponding fixed frames.

At a gap choose a plane unit-speed curve $C(x_0)$ in the plane of the physical meridian tangent $T_0$ and normal $N_0$ at the mark. Take $C(0)=0$, $C'(0)=T_0$ and prescribe any smooth signed curvature $\kappa(x_0)$ relative to the initial $N_0$, with $\kappa(0)=\kappa_0$ at this mark. The gap map is
$$
                       X_0+C(x_0)+y_0 E_0
$$
where $E_0$ is the angular tangent. It is an exact isometry as well. Along the two halves of the tangent line both position and differential match the limiting rays. Its second form matches (3) there, including at the mark. Since the metric is $C^2$, these matches also give identical limits of all second position derivatives by the frame formulas. They give a $C^2$ glued position, for example by integrating the continuous limiting derivatives on transverse segments and using continuity at the four isolated contacts. At a contact one can take limits from the punctured coordinate neighborhood where the same derivative identities already hold.

There is no matching condition between the four functions $\kappa$ away from their origins. In particular one can choose each to vanish identically for $x_0\ge.001$ by a smooth cutoff, providing four genuine plane patches with positive width. The cylinder regions are open across both half-lines of their own radial axes. No thin missing seams or point identifications have been used.

## Tube and actual image motion

With the cutoff choices above, or with any uniformly $O(p)$ curvature profiles obeying their initial constraints, the full shape norm is $O(p)$ by (2), (3) and the positive denominator comparison. The metric stays fixed when the profiles vary. It has positive $w_s$ on the whole disk and radius in meridian distance below $1$ for small $p$. Every two points can be joined by a minimizing geodesic of length below $2$, as in the preceding disk proof. If $b_0$ bounds the shape norm and $2b_0<\pi/2$, the chord is at least $2\sin(b_0 l/2)/b_0$ and its component in any outward normal-cone direction is at most $(1-\cos(b_0 l))/b_0$ for length $l$. This proves embedding and reach at least $1/b_0$, uniformly in such a family, including at the free edge.

For an explicit noncongruent motion start with the four cutoffs and add $t_1 C_1 p$ times a fixed smooth bump of maximum one supported on $.002<x_0<.004$ in just one sector, $0\le t_1\le1$. Choose $C_1$ larger than the uniform coefficient of $p$ bounding the initial shape norm, possible by the preceding estimates. Then at time one the largest absolute principal curvature strictly exceeds its initial maximum, giving noncongruence also without markings. The minimum Hausdorff discrepancy modulo rigid motions is positive for these two compact images, since translations in any sequence realizing zero discrepancy would remain bounded. The construction is continuous in $C^2$. Angular shifts can be applied simultaneously by precomposition with rotations of the whole material disk. All these changes preserve one exact metric.

The fixed annular width, isolated grazing matches, and independent cylindrical profiles are the new geometric freedom here. This piece is still a disk. A continuation across its remaining edge has to match those moving data and supply the rest of a closed surface, along with the large material displacement.
