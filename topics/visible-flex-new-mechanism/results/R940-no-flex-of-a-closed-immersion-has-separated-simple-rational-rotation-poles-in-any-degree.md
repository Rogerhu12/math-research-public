# Simple poles of an arbitrary rational time rotation on a closed surface

**Proved.** Let $X$ be a $C^3$ immersion of a connected compact surface without boundary into $\mathbb R^3$. Let $R(x,t)$ be a rational rotation in time with $C^2$ spatial coefficients, regular on the real projective line, with a locally constant number of distinct, simple, nonremovable complex poles, varying $C^2$ locally with the material point. More explicitly, locally it has a $C^2$ partial fraction representation with nonzero matrix residues, simple separated poles and a term constant in time. Suppose on a nonempty open real interval that
$$
 R(x,t)\,dX(x)=dF_t(x)
$$
for globally defined positions. After normalizing at one initial time by replacing the reference immersion by that position, the rotation is constant in space at each time. In particular the positions are rigid motions of one immersion.

One consequence for the [quaternion pencil](./R935-recover-the-common-material-from-the-rotation-pencil-and-its-integrating-factor.md) is rigidity in **every** degree if the squared quaternion norm has full degree with only simple roots at every material point. This includes arbitrarily many complex pairs moving over the surface. No spatial analyticity is needed. In contrast with the [degree-one result](./R940-one-moving-conjugate-pole-pair-in-a-material-rotation-field-cannot-bend-a-closed-immersion.md), here we use global positions and separated poles. This leaves collisions, higher-order poles and disappearance of poles open. No bound on a finite approximate fit is claimed.

## Residue identities

Normalize $R$ to the identity at one time by right multiplication by its initial inverse, using the initial position as $X$. Pass to a connected finite cover orienting the surface and labeling the poles. Such a cover exists by taking a connected component of the space of choices of orientation and all orderings of the distinct poles. It is compact, and the given positions pull back to single-valued positions. All complex products below extend the real bilinear operations without conjugation. The identities of rotations, closure of the coframe and the differential identities of the second forms extend as rational identities from the real interval.

Fix a labeled pole $\lambda$ and write $z=t-\lambda$ and
$$
 R=A/z+B+O(z),\qquad A=h b^T .
$$
Indeed $A^TA=AA^T=0$, so its nonzero image and row spaces are null lines. A totally null subspace in complex dimension three has dimension at most one. Thus $h,b$ are locally smooth nonzero null vectors. The coefficients of order $-1$ give $B^Th=0$ and $B b=0$ since a skew matrix of rank at most one vanishes. Write $l,m$ for the real oriented unit axes of the two lines. For example $b$ is proportional to $u+i v$ where $u,v$ are orthogonal real unit vectors and $m=u\times v$. This convention makes both axes independent of the choices of generators. We have
$$
 l\cdot Bm\in\{1,-1\}.
 \tag{1}
$$
In fact $Rm$ has no pole, and $Bm$ has bilinear squared length one and is perpendicular to $h$. The space perpendicular to $h$ is spanned by $h,l$.

The material connection $\Omega=R^T dR$ has at most a simple pole here. The order $-3$ vanishes by $A^TA=0$, and the order $-2$ vanishes by $B^TA=0$ and $A^TdA=0$ (use $h\cdot dh=0$). Write $\Omega=\Omega_{-1}/z+\Omega_0+O(z)$ and $\Omega_{-1}(u)y=w(u)\times y$. From $dR=R\Omega$,
$$
 b\times w=d\lambda\, b,\qquad dA=A\Omega_0+B\Omega_{-1}.
 \tag{2}
$$
From closure, $\Omega(u)dX(v)=\Omega(v)dX(u)$. Applied to an orthonormal tangent pair this puts both values of $w$ in the real tangent plane complexified. Write $\nu$ for the reference normal, $\alpha=b\cdot dX$ and $\tau=b\cdot\nu$. Equation (2) gives $b\cdot w=0$ by crossing again with $b$ and using $b\cdot b=0$. Thus $w$ takes values in the line of $\nu\times b$, since $b$ cannot be proportional to $\nu$. Also $\alpha$ is nowhere zero as a complex-valued real one-form (it need not have real rank two).

For real time the second form is
$$
 II_t(u,v)=II_X(u,v)+\nu\cdot\big(\Omega(u)dX(v)\big)
$$
with the transported normal. Its symmetry implies that $w=c\alpha\,(\nu\times b)$ for a locally defined complex scalar $c$. Indeed the term contributed by a multiple of $\nu\times b$ contracts to the negative of that multiple times $\alpha(v)$. Taking residues and using (2) gives
$$
 D:=\operatorname{res}_{\lambda}II_t=-c\,\alpha\otimes\alpha,
 \qquad d\lambda=-c\tau\alpha.
 \tag{3}
$$
The Codazzi equations use the same reference connection $\nabla$ for every real time. Their simple-pole coefficient says $D$ is Codazzi, since differentiating the denominator gives only a double pole. Also
$$
 H:=A\,dX=h\alpha,\qquad dH=0,\qquad d\lambda\wedge H=0
 \tag{4}
$$
by simple and double coefficients in closure of the coframe.

## Transport of the locus where the right axis is tangent

Put $s=m\cdot\nu$. The real rank of $\alpha$ is two when $s\ne0$ and one at $s=0$. We first work at a point of $s=0$ where $d\lambda\ne0$. On a neighborhood let $r=\sqrt{1-s^2}$ and take the oriented orthonormal frame $e_1,e_2$ with $dX(e_2)=(m-s\nu)/r$. Use the local generator
$$
 b=dX(e_1)+i\big(s\,dX(e_2)-r\nu\big).
$$
Then $\tau=-ir$ and $\alpha=e^1+i s e^2$ in the dual coframe. From (3),
$$
 D=d\lambda\otimes\alpha/\tau,\qquad
 \nabla_{e_2-i s e_1}(\alpha/\tau)=0 .
 \tag{5}
$$
For the second equality, skew the derivative in the first two indices. The Hessian of $\lambda$ cancels, and the displayed direction kills $d\lambda$ while $d\lambda(e_1)\ne0$.

Write $\theta=\operatorname{arctanh}s$ and $\nabla e_1=\omega e_2$. Apart from a constant factor the dual vector to $\alpha/\tau$ is $\cosh\theta\, e_1+i\sinh\theta\, e_2$. Its covariant differential is $(\omega+i\,d\theta)(\cosh\theta\,e_2-i\sinh\theta\,e_1)$. Equation (5) yields
$$
 e_2(s)=(1-s^2)s\,\omega(e_1).
$$
Consequently the trajectory of $e_2$ from the stated point stays in $s=0$ while $d\lambda\ne0$. It also stays in one level of $\lambda$ by (3). There is no finite-time loss of the condition $d\lambda\ne0$. Indeed put $L=d\lambda(e_1)$. Throughout the neighborhood $e_2\lambda=i s L$ by (3), so on the trajectory
$$
 e_2 L=\big(i\,e_1(s)+\langle[e_2,e_1],e_1\rangle\big)L .
$$
The coefficient is bounded on a compact band around $s=0$, since the frame is defined there without using $d\lambda$. Compactness and the ordinary differential equation give the trajectory for all positive times. It runs at unit material speed.

This conclusion also holds at $s=0$ in the set $E=\overline{\{d\lambda\ne0\}}$, including points with $d\lambda=0$. Here is the extension detail. For regular points near $s=0$ the transport equation for $s$ holds whether or not $s$ vanishes. While a regular trajectory stays in $|s|\le1/2$ one has $|e_2(s)|\le C|s|$. A nearby trajectory might meet a critical point off $s=0$. To cover this possibility, on each component of $s\ne0$ take as local complex coordinate a primitive of a component of $H$ whose corresponding component of $h$ is nonzero. This is valid by (4) and real rank two. Equation (4) makes $\lambda$ holomorphic in this coordinate. Changes between these coordinates are holomorphic as well. Thus each such component meeting $\{d\lambda\ne0\}$ has regular points dense and is contained in $E$. The equation for $s$ extends throughout that component within the band by continuity. A trajectory from a regular point off $s=0$ therefore stays within this component while in the band, since $|e_2(s)|\le C|s|$ prevents reaching zero in finite time. For any prescribed finite duration the flow starting sufficiently close to $s=0$ stays in the band for that duration, by the other direction of this estimate. Approximate the desired point by regular ones, on or off $s=0$, and take the continuous limit of the flows. The result stays in $E\cap\{s=0\}$ throughout, with $\lambda$ constant by (3).

On every such trajectory $l$ is also constant. Indeed $\alpha(e_2)=0$ and $\alpha(e_1)=1$, so evaluating $d(h\alpha)=0$ on the pair and reducing modulo $h$ shows $dh(e_2)$ proportional to $h$. The left null line and its axis do not change.

## Excluding moving poles by averaging one actual material trajectory

Suppose some pole moves. Among all nonconstant labeled poles in the upper half-plane choose one and a material point at which the smallest imaginary part is attained. Call the pole value $p$ and this smallest height $a>0$. The minimizing point can be taken in $E$ of the chosen label. Indeed if necessary move to the boundary of the connected open region of local constancy containing the minimum. That boundary is nonempty by nonconstancy, lies in $E$, and has the same value. At this point $s=0$, for otherwise the preceding holomorphic coordinate and the open mapping theorem contradict minimality. Thus there is a unit-speed trajectory $x(u)$, $0\le u<\infty$, with $dX(x')=m$, $\lambda=p$, and $l$ constant.

Consider, for $T>0$, the holomorphic averages
$$
 f_T(t)=\frac1T\int_0^T l\cdot R(x(u),t)m(x(u))\,du .
$$
The pole $p$ is removable in the integrand because $A m=0$. At $p$ equation (1) gives the same sign along the whole trajectory, hence $f_T(p)=1$ for all $T$ or $f_T(p)=-1$ for all $T$. The averages are locally uniformly bounded on a single connected domain containing both $p$ and the real interval. To see this take the strip $|\operatorname{Im}t|<a$ punctured at the finitely many constant pole values there and adjoin a sufficiently small disk around $p$. Every other pole along the trajectory is uniformly separated from $p$ by compactness of the labeled cover and pointwise distinctness. The partial fraction coefficients are bounded there as well. This also proves holomorphy by integration.

For real $t$ in the given interval, exactness gives
$$
 |f_T(t)|\le \frac{|F_t(x(T))-F_t(x(0))|}{T}
 \le \frac{\operatorname{diam}(M,g_X)}T ,
$$
where the last diameter is intrinsic on the compact cover. Take a locally uniformly convergent subsequence as $T\to\infty$, using the Cauchy estimates and diagonal compactness on compact subsets of the domain. The holomorphic limit vanishes on the real interval and hence everywhere, contradicting its value at $p$. Therefore **every pole is fixed**.

## Fixed poles and the global periods

Now at any pole with $\Omega_{-1}\ne0$, (3) forces $\tau=0$, equivalently $m=\pm\nu$. In particular this point belongs to a component of $s\ne0$. On that component (4) makes the projective line $[h]$ holomorphic in the coordinates already described, by applying closure to each component of $H$ divided in the sense of one-forms by the chosen coordinate differential.

At points with $\Omega_{-1}=0$ equation (2) gives $d[h]=0$. At points with $\Omega_{-1}\ne0$ one has $d[h]\ne0$. In fact $w$ there takes a nonzero value proportional to $b$ by (2), since $\lambda$ is fixed. Choose a complex vector $y$ such that $b\times y=m$ (the image is the plane perpendicular to $b$). Apply the second equation of (2) to $y$ and reduce modulo $h$. The result contains a nonzero multiple of $Bm$, nonzero modulo $h$ by (1). This proves the claim.

Thus a rank-two component containing even one point with $\Omega_{-1}\ne0$ has nonconstant $[h]$, with nonzero derivative on a dense set. On the entire component $|s|=1$ by continuity. It is therefore closed as well as open and is the whole connected cover. But $H$ now has zero periods. Integrating the partial fraction expansion along any material loop gives a rational function with the same fixed pole set, zero throughout the real interval, hence its residue $\int H$ is zero. A primitive of $H$ is then a globally defined vector of holomorphic functions in the displayed coordinates on a compact connected surface. Each is constant, impossible because $H$ is nowhere zero.

It follows that $\Omega$ has no poles. It is regular at infinity by the assumed partial fraction representation, hence constant in time, and zero by the initial normalization. Thus every $R$ is spatially constant. This descends from the cover and proves the assertion.

Finally for a polynomial real quaternion $q$ the denominator is the sum of its four squares. If this has full degree and only simple roots, it has no real root, and the rotation has a genuine simple pole at each complex root. Indeed the quaternion there is nonzero and null. Writing it as $(w,v)$, the matrix numerator is $(w^2-v\cdot v)I+2vv^T+2w[v]_\times$. If $w\ne0$ the skew part is nonzero, and if $w=0$ the rank-one term is nonzero. The smooth dependence of the poles and coefficients follows locally from simplicity. This proves the stated application.
