# R1770. A single moving angular phase fails on the sphere and torus without a curvature derivative test

Let $F$ be a spatial $C^2$ isometric immersion with intrinsic metric
$$
                         ds^2+r^2 du^2,\qquad p=r_s,\quad |p|<j
$$
on the regular parallels, with angular period $2\pi$ and $r>0$ of class $C^2$. Take a two-pole sphere with regular poles ($p\to 1,-1$) and an integer $j\ge2$, or a torus with positive periodic radius and an integer $j\ge1$. On the torus the return may include a fixed angular shift. Write $dx=ds/r$ and use prime for differentiation in $x$.

No height in a fixed unit direction has the form
$$
                      f=a(x)+\Re(b(x)e^{iju}),\qquad b\not\equiv0.       \tag{1}
$$
Here $a$ is real and $b$ can be complex, with the corresponding twist on the torus. On the sphere the same conclusion holds for half the squared distance from any fixed point. No upper bound on $p^2+p'$ is assumed. Thus making $r_{ss}$ arbitrarily large near the entry to a rapid change of phase cannot enable this particular closed design while the slope bound holds.

The older [sphere test R1676](R1676-single-circle-rigidity-from-finite-angular-height.md) allows **other** positive harmonics and requires a large value of $p^2+p'$ for a complex leading term. The [torus test R1684](R1684-two-period-tests-for-angular-heights-and-radial-potentials-on-a-torus.md) treats (1) assuming $p^2+p'<j^2$. Here we use the single-frequency condition to work on just **one open interval** around a maximum, without any transversality at its ends. A separate argument at a zero of Gauss curvature deals with complex first integrals on a torus. The higher-frequency condition cannot simply be discarded in the sphere statement, since a tilted rotational realization can have a first harmonic.

## Where the ratio can peak

Use the two scalar identities and the projective integral of R1676. Set
$$
 M=j^2-p^2,\quad W=b'-p b,\quad B=p b'-j^2 b .
$$
On a component of $b\ne0$ the ratio $[r^2W^2:b'^2-j^2b^2]$ is constant and well defined since $M>0$. At either sphere pole $|b|/r\to0$ by the first-order expansion in polar coordinates. On the torus the modulus is periodic. Choose a component containing a positive maximum of $|b|/r$.

For the infinite ratio, $(b/r)'/(b/r)=\pm j-p$ with a fixed sign, impossible at a maximum. For the zero ratio, $b$ is proportional to $r$ and thus extends without a zero through the entire regular meridian. This contradicts the pole conditions on a sphere. On a torus for a height, the proportional case in R1684 uses only $M>0$ once proportionality is known. In detail the coefficient at $j$ is
$$
       B(a''-pa')+p a'(b''-p b')-2p'a'b'=0.                            \tag{2}
$$
Here $B=-M b$ so the periodic real mean is constant by uniqueness for $a'$ at an extremum. At a point of nonzero $K=-p'/r^2$ the height equation fixes the modulus of $b/r$ to $1/j$, by comparing with the rotational model of radius $r/j$, angle $ju$ and axial speed $\sqrt{1-p^2/j^2}$ in arclength. Such a point exists because a compact immersed surface has an elliptic point, as follows at a farthest point from a fixed origin. The squared normal height is $(1-p^2/j^2)\cos^2(ju+\mathrm{const})$. A $C^1$ square root has the signed cosine with a single overall sign. The height Hessian therefore fixes the second form of the rotational model up to normal sign wherever the cosine is nonzero, hence everywhere. Integrating the frame on the cover gives that model up to pose. Its strictly increasing axial component prohibits meridian closure even with twist.

Let the remaining finite nonzero ratio be $C$. Set
$$
 t=r^2/C,\quad v=W/b,\quad Z=B/W,\quad
 (1-t)v^2+2pv-M=0,\qquad Z^2=j^2-Mt .                                \tag{3}
$$
In particular $v\ne0$. For nonreal $C$ the discriminant avoids the real axis and both roots stay bounded near finite endpoints, so the component cannot terminate there. On the sphere the square root with positive real part tends to $j$ at each pole. The same root choice in $v=(-p\pm\sqrt{j^2-Mt})/(1-t)$ holds throughout. The plus choice has positive limiting real part at the right end and the minus choice negative limiting real part at the left end, excluding decay at both ends.

## A flat latitude rules out a nonreal ratio on the torus

For a height with nonreal $C$, $B$ is nowhere zero by (3). Equation (2) again gives $a$ constant. Take any latitude with $p'=0$, which exists by periodicity. On it $K=0$, so the determinant of the height Hessian vanishes identically. In the orthonormal frame its three entries multiplied by $r^2$ are the real parts of
$$
         (b''-p b',\ ijW,\ B)e^{iju}.
$$
The coefficient at $2j$ makes the complex matrix rank one. In the reordered frame it equals $B(1,\xi)^{\mathsf T}(1,\xi)$ with $\xi=ij/Z$. For any complex $z$ the determinant of the real part of $z(1,\xi)^{\mathsf T}(1,\xi)$ is $-|z|^2(\Im\xi)^2$. Hence $\xi$ must be real. This would make $Z^2$ real, contradicting (3).

## The local rotating phase at a maximum

For real $C$, $v$ at the chosen maximum is purely imaginary and nonzero. Equation (3) gives $p=0$, $t>1$ and $Mt>j^2$. Take the connected open interval $I$ containing the maximum where $b\ne0$ and $Mt>j^2$. Thus $C>0$. We can orient $u$ so that, as in R1684,
$$
 b=c_0\sqrt{r^2-C}\,e^{i\phi},\qquad L=\sqrt{Mt-j^2},\quad
 \phi'=L/(t-1),\qquad c_0>0 .
$$
Somewhere in $I$ we have $p'\ne0$. Otherwise $p=0$ throughout and the constant $r,|b|,L$ exclude an endpoint. This is impossible on the sphere and would give a flat compact torus.

For a height, division of (2) by $B$ gives a coefficient of $a'$ with imaginary part $2j^2p'/(LM)$ by (5) of R1684. Thus $a'$ vanishes somewhere and then everywhere on $I$. On its cover use the actual local model
$$
 R=\sqrt{r^2-C}/j,\quad \psi=ju+\phi,\qquad
 (R\cos\psi,R\sin\psi,\sqrt C\,u+z(x)),\quad z'=-jR^2\phi'/\sqrt C .
$$
It has exactly the required metric by the displayed formula for $\phi'$. At a point with $K\ne0$ the equation $\det_g\nabla^2 f+K|\nabla f|^2=K$ fixes the multiplier of the first coordinate to have modulus one. At the maximum parallel $p=0$, the normal component of the height direction then has square $\cos^2\psi$. Its signed value is one global choice of $\pm\cos\psi$ by $C^1$ regularity. As in R1684, for $E=F_s$, $T=F_u/r$ and unit normal $N$ one has $E_u=r m N$, $T_u=r n N$ there. Projection on the height direction gives constant $m,n$ with $m\ne0$, since $E\cdot h=-(R\phi'/r)\sin\psi$ and $T\cdot h=-(jR/r)\sin\psi$. Therefore $mT-nE$ is constant and has nonzero constant pairing with $F_u$. This contradicts closure of this one parallel.

## Half squared distance on the sphere

On $I$ the extra linear terms of its Darboux equation give the right side $r^2(b''-j^2b-2p'b)$ in (2). By the substitution (5) in R1684 the imaginary part gives $a'=r^2p/j^2$ wherever $p'\ne0$. Substitution in the real part there gives
$$
                          j^2 p'=M^2t .
$$
The set where $p'\ne0$ is nonempty, open and relatively closed in $I$ by the strict positivity of the right side. Thus this equality holds on all of $I$. Now
$$
            \frac{L'}L=\frac{pt(M-p')}{L^2}=-\frac{ptM}{j^2}.
$$
At a finite regular endpoint this coefficient stays bounded, so $L$ cannot tend to zero. A positive limiting $L$ forces $t>1$ at the endpoint and $|b|$ remains positive. This contradicts maximality of $I$. Nor can the interval run to a pole since $t\to0$ there. This argument includes arbitrarily flat discriminant zeros elsewhere.

The result leaves unrestricted nonradial metrics, several simultaneous harmonics and infinite angular expansions open. It gives no error floor for growing-degree numerical representations.
