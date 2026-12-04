# Nested contracted caps extend a true nonround polar disk by a convex support with the same open collar

Let $S>0$, $0<h\le1$, and let the contracted radius be $r>0$. Use material polar angle $\theta$ and longitude $u$ on the intrinsic sphere of radius $S$. Write $z=\sin\theta\sin u$, $d=\sqrt{1-z^2}$, $b=\sqrt{1-h^2z^2}$, and $\psi=\arg(\cos\theta+i\sin\theta\cos u)$. The spindle immersion and its chosen unit normal give the contracted position

$$
C=(A(z)\sin(\psi/h),\,B(z),\,H-Sh+A(z)\cos(\psi/h)),
\quad A=Shd-rb,\qquad B=S E(\arcsin z\mid h^2)-rh z .
$$

Here $E$ is the incomplete elliptic integral of the second kind. The physical position at the given normal is $C+rN$. This is the [registered nonround immersion of the round polar metric](R938-three-genuinely-different-spatial-polar-caps-on-one-round-metric-and-their-complete-receiving-traces.md). Take $0<\alpha<a<b_1<\pi/2$. Assume $A>0$, $B'>0$ and $\lvert\psi/h\rvert<\pi$ on the entire disk through $b_1$. The wide example uses $H=1.45$, $S=1.14$, $h=.998$, $r=.3058$, $\alpha=.52$, $a=\alpha+.096/3$ and $b_1=\alpha+.096$.

## A positive extension with an exact hard collar

For each $t\in[a,b_1]$, take the convex hull $K_t$ of the contracted disk $0\le\theta\le t$. Let $K$ be the convex body with support function

$$
h_K(n)=\int_a^{b_1}\omega(t)h_{K_t}(n)\,dt,\qquad
\omega(t)=\frac{30}{b_1-a}\xi^2(1-\xi)^2,\quad \xi=\frac{t-a}{b_1-a}.
$$

The integral of the density is one. Positivity and homogeneity make this a convex support function. Its supporting point equals the original $C$ for every normal of the disk through $a$, including a full collar beyond the hard cut $\alpha$. Indeed

$$
B'=S b/d-rh,\qquad
\frac{dA}{dB}=-\frac{hz}{b},\qquad
\frac{d}{dz}\left(-\frac{hz}{b}\right)=-\frac{h}{b^3}.
$$

Strict meridian concavity gives the supporting tangent inequality for any two values of $B$. For fixed $B$, the radial projection onto a given unit horizontal direction is at most $A$, with equality only at its own azimuth. Together these inequalities prove that the original point supports the entire contracted disk in its own direction $N=(b\sin(\psi/h),hz,b\cos(\psi/h))$. The azimuth assumption gives uniqueness on this patch. Every $K_t$ has the same support point there. Adding $r$ times the Euclidean unit ball therefore returns the original physical disk on this normal range.

An interior maximum of a linear functional on the regular contracted sheet must have normal $n$ or $-n$. The negative choice is a strict local minimum by the two strict meridian and circumferential supporting inequalities. Hence, if the free normal inverse lies outside a particular cut, its maximum lies on the actual boundary at $\theta=t$.

## The derivative at a moving cut

On the upper chart the free inverse has $z=n_y/h$, $\psi=h\arg(n_z+i n_x)$ and $\cos t_*=\sqrt{1-z^2}\cos\psi$. When this inverse is outside the chart, all cuts are treated as boundary maxima. Otherwise, write $g=\max(a,\min(t_*,b_1))$, and let $q(t,n)$ be the unique maximizer of $n\cdot C(t,q)$ along the cut. On each regular branch the supporting point is

$$
C_K(n)=\int_a^g \omega(t)C(t,q(t,n))\,dt
          + \left(\int_g^{b_1}\omega(t)\,dt\right) C_{\rm free}(n).
$$

The second term is taken as zero when all cuts are active. In the interior of a transition, $C(g,q(g,n))=C_{\rm free}(n)$. Rescaling the moving integration interval to $[0,1]$ and differentiating gives both derivatives of the same world position. At the two outer transitions the density and its first derivative vanish. Thus the first and second derivatives of the support point match there. The curvature radius of the full position in Gauss coordinates is at least $r$ wherever its support point is twice differentiable, since the support Hessian plus the support times the identity is positive semidefinite and adding the ball adds $rI$.

When $h=1$ this formula recovers the earlier round taper exactly. The radius of the contracted round meridian per unit normal angle equals $(S-r)\int_g^{b_1}\omega(t)\,dt$. On the transition the remaining mass is $1-10\xi^3+15\xi^4-6\xi^5$. Its horizontal and vertical derivatives are the radius multiplied by $\cos t_*$ and $-\sin t_*$.

## Isolating the true maximum on a full directional region

Let $C_0$ denote the corresponding contracted round cut at the same $t$ and $q$. Put $m=(S-r)\sin(a)\inf |(n_x,n_y)|$ over the chosen directional region. Suppose uniform bounds $\|C-C_0\|\le d_0$ and $\|\partial_q^2(C-C_0)\|\le d_2$ satisfy $2d_0<m/2$ and $d_2<m/2$. The round support loses at least $m/2$ outside the arc of radius $\pi/3$ about $\arg(n_x+i n_y)$. Inside that arc its second derivative is at most $-m/2$. Hence every global maximizer lies in the interior, the second derivative there is strictly negative, and there is a unique smooth critical point. Bounds on the two original hard normal circles can be combined with bounds on the actual periodic spline coefficients of $n_z/|(n_x,n_y)|$ to cover the entire interpolated Gauss chart. [Directed implementation](../scripts/r938_bound_the_unique_support_point_on_every_contracted_nonround_spindle_rim.py)

## What can be varied on this world

A convex combination of additional convex center supports which all agree on both open hard normal collars gives a new support with the same hard positions there. At a common Gaussian coordinate, its world position is the same convex combination of their positions. In particular, spatial chords of any selected material point network with fixed chart labels are affine in the weights. At each chord $D_0$ of length below $2r_0$, the tangent plane to the convex radial function $D\mapsto2r_0\arcsin(|D|/(2r_0))$ gives a lower support for the corresponding short-edge cost. Shortest paths on the current graph select concrete constraints for a subsequent change of weights. The final point graph must be rebuilt whenever an edge crosses the $2r_0$ threshold. This process can increase the lengths of short comparison chains while preserving the cap. Actual endpoint registration, the restored negative shoulder collar and the full assembled reach still require their own checks. [Spatial implementation](../scripts/r938_average_the_true_contracted_nonround_polar_disks_and_recover_each_spatial_support_center.py) · [Registered path implementation](../scripts/r938_separate_short_registered_paths_on_convex_mixtures_of_the_true_nonround_wide_supports.py)
