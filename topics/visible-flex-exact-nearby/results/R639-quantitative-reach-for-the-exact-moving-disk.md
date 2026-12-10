# A quantitative normal radius for a one-boundary exact bending

**R639, proved with boundary.** There exists a compact disk with smooth metric and a continuous family of $C^{m+1}$ exact isometric embeddings, for any fixed $m\ge2$, with a stationary open disk of diameter $>.9D$, distinct images even modulo the full Euclidean group, and reach $>.03D$ for every image **as a compact subset including its boundary**. Here $D$ may even be the supremum of the image diameters. The same construction has positive held Hausdorff displacement, without the required $.05D$ lower bound. It still needs a moving boundary closure.

## Exterior of the actual plane domain

Use the full plane domain $P$ inside the [separating seam](R638-a-stationary-disk-and-a-separating-spatial-seam.md). It is the image of the closed unit disk under
$$
 \Phi(b,c)=(3+b)(\cos(3c),\sin(3c)).
$$
This map is a smooth embedding on a neighborhood. At $x=\Phi(b,c)$, $b^2+c^2=1$, write $R=3+b$, $n=(b,c/(3R))/Z$ in the radial and angular unit frame, with $Z$ the length of the displayed numerator. This is the unit outward normal. For any $y=\Phi(\tilde b,\tilde c)$ set $T=3+\tilde b$, $\delta=3(\tilde c-c)$, $d=|y-x|$. Then
$$
 n\cdot(y-x)=
 \frac{b(T-R)+c\delta/3}{Z}+
 \frac{bT(\cos\delta-1)}{Z}+
 \frac{c}{3R Z}(T\sin\delta-R\delta).
$$
The first term is nonpositive by the supporting plane of the unit disk. The second is at most $d^2/(2R)$, since
$d^2=(T-R)^2+2RT(1-\cos\delta)$.

Suppose $d<.6$. Since $R,T\ge2$, the angular distance modulo $2\pi$ is at most $2\arcsin(d/4)\le .51d<.306$. There is no wrap: otherwise $|\delta|\ge 2\pi-.306$, so $|c|,|\tilde c|>.992$ and $R,T>2.87$. As $|\delta|\le6$ this would give $d\ge 2(2.87)\sin(\pi-3)>.8$. Thus the last term has absolute value at most
$$
 |T-R||\delta|+T|\delta|^3/6
 \le(.51+4(.51)^3(.6)/6)d^2 .
$$
For $d\ge.6$ just use $n\cdot(y-x)\le d$. Consequently
$$
 n\cdot(y-x)\le (5/3)|y-x|^2
$$
on the full domain. In $\mathbb R^3$ the same inequality holds for each unit vector in the outward normal cone: in the interior these vectors are vertical; at the boundary the horizontal component is a nonnegative multiple of $n$ of length at most one.

This inequality implies reach at least $.3$. Indeed a nearest point $x$ of any exterior point $a$ has $a-x$ in this cone by the one-sided first derivative test. If $y\ne x$ were equally near, the unit vector $(a-x)/|a-x|$ would give scalar product $|y-x|^2/(2|a-x|)$ with $y-x$.

## A single small graph and a true family

We give the order of the choices because scaling a ribbon alone would not control either its bending family or its transverse cutoff. Multiply the three-moment weight $\lambda$ of R638 by a small positive $\epsilon$. The spatial height and the plane slope $w$ along the seam are then $\epsilon$ times fixed smooth functions. The prescribed normal $B$ is near vertical, and $\tau$ is small in every fixed smooth norm. For this fixed $\epsilon$ choose $H$ positive, satisfying the zero moment and the nonzero $J$ condition of [R637](R637-variable-torsion-and-one-stationary-side.md), with arbitrarily small $C^2$ norm. Indeed take an arbitrarily small positive multiple of the initial zero-moment function and then apply the small variation at the specified inflection as in that proof. The derivative orders on the seam can equivalently be taken in the original plane parameter, since the arclength change and its inverse have bounded derivatives for small $\epsilon$.

In a fixed tubular coordinate system $\Phi_0(t,v)=p(t)+v\nu(t)$ about the plane curve, $\nu$ a smooth plane unit normal, prescribe first a graph with height
$$
 f_0(\Phi_0(t,v))=h(t)+v w(t)\cdot\nu(t)+v^2 a(t)/2
$$
near the seam, using a fixed smooth cutoff in the tube and zero away. The value and gradient are exactly $h,w$. If $N$ is the required unit transverse tangent of the space surface and $n_0$ its plane projection, its transverse second form is
$$
 B_z\operatorname{Hess} f_0(n_0,n_0)
$$
on the seam. The coefficient of $a$ is $B_z(n_0\cdot\nu)^2$ bounded away from zero. Choose $a$ to make this value $H$. Its $C^2$ norm can be made arbitrarily small, since all given jets other than $H$ in the numerator are small with two derivatives and the plane tube is fixed. Thus $\|f_0\|_{C^2}$ is arbitrarily small.

Next prescribe the smooth finite $P_1=n_v|_0$ of R637 in its intrinsic Fermi coordinate. This does not require $P_1$ small. In the plane tube add $v^3 b(t)/6$ times a fixed cutoff rescaled to width $\sigma$ and identically one near zero. Its effect on the normal derivative in question is $B_z(n_0\cdot\nu)^3 b$: the change to the third derivative on the initial geodesic has this normal component, since the two lower position jets agree and changes in third derivatives of its coordinates multiply tangent vectors. Thus choose $b$ to realize the prescribed difference. The $C^2$ cost tends to zero with $\sigma$ for this fixed smooth $b$. The result is one global small smooth graph, with the actual seam jets of R637. That proof uses no other prescribed metric jets.

Use the fixed inside and the moving outside, with an arbitrarily thin outer strip. Denote by $P_a$ the plane projection of the reference disk with an added intrinsic normal strip of width $a>0$. It is obtained from $P$ by a smooth plane diffeomorphism tending to the identity in $C^2$: flow for time $a$ by the projected unit geodesic velocity field in the fixed reference Fermi tube, cut off beyond a smaller tube. Shrink $a$ after fixing the graph. The reference parametrization pulled back to $P$ is therefore as close as desired to the inclusion, also with a global extension to the plane. The deformations on this same material disk are continuous in $C^2$ at zero. Their differences from the reference admit $C^2$ extensions to the plane tending to zero in that norm: in a fixed exterior normal coordinate use a linear combination of reflected values at depths $jv$, $j=1,2,3$, with weights satisfying $\sum_j b_j(-j)^i=1$ for $0\le i\le2$, and a smooth cutoff. The Vandermonde system is nonsingular. Restrict to a nontrivial parameter interval sufficiently close to zero. All embeddings now have extensions $F$ with
$$
 \|DF-D\iota\|_\infty<.01,\qquad \|D^2F\|_\infty<.02
$$
in operator norms, $\iota$ the plane inclusion.

Let $e$ be a unit outward normal-cone vector at $F(x)$. Then $DF(x)^te$ belongs to the plane normal cone and has length at most $1.01$. Taylor's formula on the ambient plane gives
$$
 e\cdot(F(y)-F(x))
 \le \frac{1.01(5/3)+.01}{.99^2}|F(y)-F(x)|^2 .
$$
The same nearest-point test shows reach $>.28$. The diameter is at most $8.08$, giving the asserted ratio. The stationary disk fills all but a strip of intrinsic width $a$, so its diameter differs from that of any full image by at most $2a$. An open concentric exhaustion of that fixed disk, or its whole interior, gives the grip diameter claimed above.

## Keeping reflections out of the registration

Here are details ensuring separation of images. Before choosing the small seam graph, reserve four pairwise disjoint closed equal-radius plane balls in the interior away from the reference tube. In the stationary height insert four smooth radial bumps, with radial derivatives
$$
 f_i'(r)=-A_i r \exp[-r^2/(R_0^2-r^2)],\quad r<R_0,\qquad f_i(R_0)=0,
$$
and zero outside. Their distinct $A_i>0$ may be arbitrarily small. The first three centers are noncollinear and the fourth amplitude can be chosen to make the four raised centers affinely independent, since their heights are the same positive multiple of the amplitudes. Allow for these bumps in the preceding small $C^2$ margins.

The Gaussian curvature of each graph is $f_i'f_i''/(r(1+f_i'^2)^2)$. Writing $E(r)=r^2/(R_0^2-r^2)$, its numerator after division by $r$ is $A_i^2 e^{-2E}(1-rE')$. This is strictly decreasing while positive, and $f_i'^2$ increases on the same interval. It stays nonpositive thereafter. Hence the center is the only positive local maximum, of value $A_i^2$. Choose the seam graph small enough that the absolute Gaussian curvature outside the bumps is less than half the smallest such value; this remains true over the moving strip after shrinking the parameter interval.

Any ambient isometry relating two images fixes those four centers individually, hence is the identity. If the two images agreed as sets, their parametrizations would differ by a self-isometry of the smooth metric disk equal to the identity on its stationary open part. This forces the identity throughout the interior by uniqueness on small normal balls and connectedness, then on the boundary by continuity. This contradicts the nonzero difference of the far-slope coefficients in R637. The unregistered Hausdorff distance is therefore positive. The infimum over Euclidean motions is positive as well: a sequence giving distance tending to zero would have bounded translations, and compactness of the orthogonal group would produce an exact registration.

These estimates concern the disk itself. Neither an isometric continuation around its moving boundary nor a quantitative lower bound on the motion follows from shrinking the strip.
