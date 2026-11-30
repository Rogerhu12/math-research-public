# The analytic square-root right rim forces the entire rotational wing and exceeds the left length

Use the [half-radius material](R938-the-half-radius-disk-a-wider-wall-and-both-interior-ball-budgets.md). Write $x=s_B-s$ inward from its prescribed planar open rim, $b=d(s_B)$, $U\in(-.40,-.35)$ for the signed affine slope and $A=1-U$. Throughout the complete right shoulder $0<x<1$,
$$
 d=b-x+A\int_0^x S(t)\,dt,\quad S=x^3(10-15x+6x^2),\quad
 d_x=-1+AS,\quad K=-A S'/d<0.
$$
At $x=1$ the flat affine middle of length $3/2$ begins. At its other end $s_L$ the circumference radius satisfies $d_L>1.545$, as recorded in the full spherical-directrix construction. The available length from that material circle to the held Enneper opening is exactly $1.25$.

## A forced collar for convergent square-root height series

Let $X$ be an exact $C^2$ isometric immersion with the prescribed planar open rim. Suppose its physical height $w=X\cdot e_z-Z_t$ on the right has a convergent power series in $t=\sqrt{x}$ on a joint positive interval. Require convergence and termwise differentiation through the two material derivatives on every smaller interval and the corresponding differentiated Taylor asymptotics at $t=0$, uniformly in material angle. For example a power series analytic in $t$ with values in $C^2(S^1)$ suffices. No expansion of the horizontal position is required.

The Hessian of this height in the given metric equals $(N\cdot e_z)II$. Gauss and $|N\cdot e_z|^2=1-|\nabla_g w|^2$ give the scalar equation
$$
 w_{xx}(w_{\phi\phi}+d d_x w_x)-
 (w_{x\phi}-d_xw_\phi/d)^2
 =K d^2(1-w_x^2-w_\phi^2/d^2).
$$
All derivatives in this equation are classical for the stipulated immersion. Planar matching gives $w=w_x=w_{xx}=0$ at $x=0$. Therefore all Taylor coefficients below order $t^5$ vanish. At order $x^2$ the equation reads $-75b\,a(\phi)^2/8=-30Ab$, where $a$ is the coefficient of $x^{5/2}$. Thus $a=\pm\sqrt{16A/5}$ with one sign on the whole connected circle. The rotational solution with this sign has height $w_0=\pm\int_0^x\sqrt{AS(t)(2-AS(t))}\,dt$ and a convergent expansion of the same type.

If $w-w_0$ has a first nonzero coefficient $v(\phi)x^p$, then $p>5/2$. In the difference equation the coefficient of $x^{p-1/2}$ is
$$
 -b\,a\left(\tfrac{15}{4}p+\tfrac52p(p-1)\right)v
 =-b\,a\,\tfrac54p(2p+1)v .
$$
It comes from $dd_x(w_{0,xx}(w-w_0)_x+w_{0,x}(w-w_0)_{xx})$. Every angular derivative term has higher order, since the rotational height has zero angular derivative. The squared mixed derivative begins at order $2p-2$ and the difference of squared gradient terms on the right has the additional $O(x^2)$ factor from $K$. The displayed coefficient forces $v=0$. Thus the two convergent series agree throughout a positive collar.

For small $x>0$, $d_x<0$. The horizontal part consequently has metric $d_x^2dx^2+d^2d\phi^2$. The corresponding plane map $d(x)e_r(\phi)$ has the same positive rank, so the two differ locally by one Euclidean plane motion. Indeed, after using the reference plane coordinates, orthogonality gives a frame in $O(2)$, and equality of mixed partial derivatives makes its angle constant. Connectedness and the full labelled planar boundary fix the position and orientation. This proves the complete rotational Cauchy datum. The same conclusion is immediate for a directly prescribed exact open rotational collar.

## Propagation and a hard material pair

On every compact subinterval of $0<x<1$ the metric has strictly negative curvature, smooth $K$ and $|d_x|<1$. The [full-circle $C^2$ Cauchy uniqueness theorem](R875-Cauchy-uniqueness-on-a-full-negative-curvature-band-for-a-C2-immersion.md) forces the same rotation surface up to $x=1$. At that end the two-jet is the one of the circular cone of slope $U$, with $\lvert II_{\phi\phi}\rvert=d\sqrt{1-U^2}>0$ and $II_{s\phi}=II_{ss}=0$. On the flat band use the [complete straight-ruling theorem on this developed affine annulus](R938-tangent-planes-and-chord-power-on-the-entire-affine-annulus.md), including its universal-cover construction in the first section. In the Euclidean developing cover the nonflat initial circle has a unique kernel line at each label, its radial line. On a thin rectangle transverse to that circle, constant gradient on the ruling recovers the same cone from both Cauchy vectors. Such radial strips fill an annular neighborhood. At any first interior endpoint $d>0$ and $\lvert II_{\phi\phi}\rvert=d\sqrt{1-U^2}>0$ still hold by continuity, so the same argument continues. Periodicity closes the entire circle at each radius. This requires no uniqueness theorem across the zero of $K$ from its negative side.

It follows that every point of the $s_L$ circle has height
$$
 Z_t\ \pm\left[\frac32\sqrt{1-U^2}+\int_0^1\sqrt{AS(x)(2-AS(x))}\,dx\right].
$$
For $x\ge1/2$, $S(x)\in[1/2,1]$ and $|1-AS(x)|<.40$. Hence the bracket is greater than $2\sqrt{.84}>1.83$. Since $Z_t=-1.30$, the plus height exceeds $.53$ and the minus height is below $-3.13$.

Use the material meridian at $\phi=\pi/2$. Its Enneper opening is at parameter $r$ solving $r+r^3/3=1/2+(1/2)^3/3+.005$, so $.50<r<.505$. Its horizontal radius is $r-r^3/3<.465$ and its height is $-r^2\le-.25$. The horizontal displacement to the forced $s_L$ circle is at least $1.545-.465=1.080$ even without using the angular correspondence. For the plus height the squared chord exceeds $1.080^2+.78^2>1.25^2$. For the minus height the vertical displacement alone exceeds $2.87$. Both contradict the length of that meridian. This already precludes any exact closed completion in this class, independently of the location of a macroscopic witness or a curvature budget.

The argument covers convergent square-root germs and exact rotational collars. The formal coefficient recursion by itself imposes no uniqueness on a merely $C^2$ height or a flat remainder. It supplies no numerical lower bound for the finite $10^{-6}$ tolerance. The explicit rotational collar remains a genuine local isometric surface.
