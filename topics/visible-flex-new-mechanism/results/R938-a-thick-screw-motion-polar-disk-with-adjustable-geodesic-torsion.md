# A thick screw-motion polar disk with adjustable geodesic torsion

The spherical disk of material radius $d=.55$ in [the closed R938 source](R938-a-thick-closed-source-and-the-true-boundary-of-an-exact-moving-polar-disk.md) admits the smooth family below. Every disk has its original full metric, principal curvatures of magnitude less than $3.86$, and an injective signed normal tube of radius $.235$. Along a selected material diameter the final geodesic is a circular helix with curvature $2.5$ and torsion of magnitude $1.2$. Its transverse normal curvature has magnitude $.976$, compared with $.4$ for the planar-geodesic member with the same diameter curvature. Its actual endpoint half-chord stays below $.405$ at the final parameter.

This supplies complete moving boundary data on one pole disk. The global fixed metric, amplitudes and normal tube of a closed noncircular surface still require a matching exterior.

## Material chart and screw surface

In the spherical great-circle Fermi chart the disk is
$$
\cos x\cos y\ge\cos d,\quad |x|,|y|\le d,\qquad
g=dy^2+\cos^2 y\,dx^2.
$$
Write $c=\cos y$. The selected diameter is $y=0$. For $s\in[0,1]$ choose
$$
\kappa=1+1.5s,\quad \tau=1.2s,\quad
\omega=\sqrt{\kappa^2+\tau^2},\quad h=\tau/\omega,\quad
A=\sqrt{c^2-h^2},\quad a=A/\omega,\quad W=\sqrt{1-a'^2}.
$$
A prime denotes differentiation in $y$. Put $b(0)=\psi(0)=0$ and
$$
b'=AW/c,\qquad \psi'=-h b'/(\omega a^2).
$$
For the standard orthonormal cylindrical vectors $e_r,e_\varphi,e_z$ define
$$
X_s(x,y)=a(y)e_r(\omega x+\psi(y))+(b(y)+hx)e_z .
$$
At $s=0$ this is the unit sphere chart $(\cos y\cos x,\cos y\sin x,\sin y)$. A rigid positioning places that chart at the published source pole with the selected material azimuth. A time-dependent translation can keep the center fixed.

For the elementary bounds below, $\cos(.55)>.852$ and $\sin(.55)<.523$ follow from their alternating Taylor series through degrees six and five. The functions $\omega$ and $h=\tau/\omega$ increase in $s$ (for $h$, use that $\tau/\kappa$ increases). Thus $\omega\le\sqrt{7.69}<2.774,\ 0\le h<.433,\ A>\sqrt{.852^2-.433^2}>.733$, and $a>.264$. Moreover
$$
|a'|=\frac{|\sin y|}{\omega\sqrt{1-h^2/c^2}}
\le\frac{.523}{\sqrt{1-(.433/.852)^2}}<.61.
$$
All square roots and integrals are smooth on the whole material disk. Put
$$
E=(A e_\varphi+h e_z)/c,\qquad H=(-h e_\varphi+A e_z)/c .
$$
Then $X_x=cE$ and $X_y=a'e_r+WH$ have exactly the claimed metric. Their oriented normal is
$$
N=W e_r-a'H=W e_r+(a'h/c)e_\varphi-(a'A/c)e_z .
$$
On $y=0$ the curve is a unit-speed circular helix of radius $\kappa/\omega^2$, angular rate $\omega$ and vertical rate $h$. Its curvature and torsion magnitude are $\kappa,\tau$. Its actual endpoint half-chord equals
$$
\sqrt{(\kappa\sin(\omega d)/\omega^2)^2+(hd)^2}.
$$
At $s=1$ this is at most $\sqrt{(2.5/7.69)^2+(.433\cdot.55)^2}<.405$. Helical constant-positive-curvature surfaces also arise in the geometric Cauchy problem for a geodesic of constant curvature and torsion. [Brander, *Spherical Surfaces*, Proposition 4.1 and Example 4.2](https://arxiv.org/pdf/1506.01605)

## Curvatures

In the orthonormal material basis $(X_x/c,X_y)$ the magnitudes of the first diagonal and mixed second-form coefficients are $\ell=\omega AW/c^2$ and $|m|=\tau/c^2$. Indeed $N\cdot X_{xx}=-\omega^2aW$ and $N\cdot X_{xy}=\tau/c$. The determinant of the shape operator equals the intrinsic curvature one. The other positive diagonal coefficient in the inward convention is $(1+m^2)/\ell$. At $y=0$ it equals $(1+\tau^2)/\kappa$.

Let $t=\sec^2y,\ U=\omega^2-1,\ V=\tau^2$. Then $\ell^2=1+Ut-Vt^2$. The square of the sum of the positive curvature magnitudes is
$$
\frac{(2+Ut)^2}{1+Ut-Vt^2}
=4+\frac{(U^2+4V)t^2}{1+Ut-Vt^2}.
$$
This expression is nondecreasing in $t$, since the derivative of its nonconstant rational factor has the sign of $2t+Ut^2$. For fixed $1\le t<1.38$ it is nondecreasing in $s$ as well. Here $U=3s+3.69s^2,\ V=1.44s^2$, and the term after $4$ factors as
$$
t^2\big[(3+3.69s)^2+5.76\big]\,
\frac{s^2}{1+3st+(3.69t-1.44t^2)s^2}.
$$
The derivative of the last factor has the sign of $2s+3ts^2$. At $s=1,\ t=1.38$, direct substitution gives
$$
\frac{2+6.69(1.38)}{\sqrt{1+6.69(1.38)-1.44(1.38)^2}}<3.86+1/3.86 .
$$
The product of curvature magnitudes is one, proving the asserted bound.

## Global signed normal tube

Let $|v|<R=.235$ be a physical normal offset. Its cylinder radius $P$, unwrapped azimuth $\Theta$ and height $Z$ satisfy
$$
P=|a+vW+i v a'h/c|,\quad
\Theta=\omega x+\psi+\delta,\quad
\delta=\arg(a+vW+i v a'h/c),\quad
Z=b+hx-v a'A/c .
$$
Here $a+vW>.029$. Introduce
$$
I=Z-(h/\omega)\Theta=b-(h/\omega)\psi-v a'A/c-(h/\omega)\delta .
$$
Both $P$ and $I$ depend only on $y,v$. The parallel surfaces have the same oriented normal $N$ and stay immersed since $R\cdot3.86<1$. The projection of $N$ onto the radial vector at the parallel point is
$$
\frac{aW+v\,[W^2+(a'h/c)^2]}P>0 .
$$
Indeed the bracket is at most one, and the following conservative bounds give $aW>.248$. They follow in each interval from the monotonicity of $\omega,h$, $a=\sqrt{c^2-h^2}/\omega$ and the displayed formula for $|a'|$.

| interval in $s$ | $\omega$ bounds | $h$ upper bound | $a$ lower bound | $\lvert a'\rvert$ upper bound |
|---|---|---|---|---|
| $[0,.5]$ | $1\le\omega\le1.85$ | $.325$ | $.425$ | $.57$ |
| $[.5,.8]$ | $1.85\le\omega<2.401$ | $.400$ | $.313$ | $.33$ |
| $[.8,1]$ | $2.4<\omega<2.774$ | $.433$ | $.264$ | $.254$ |

The $x$-velocity of the parallel is $\omega P e_{\varphi,\mathrm{off}}+h e_z$. The radial component of its cross product with the $y$-velocity is $\omega PI_y$. This is positive by the preceding normal projection, giving $I_y>0$ throughout the larger latitude strip $-d\le y\le d$. Differentiating the argument $\delta$ gives
$$
I_v=-\frac{a'}{c}\left(A+\frac{a h^2}{\omega P^2}\right).
$$
Therefore $I(d,v)$ increases with $v$, and $I(-d,v)=-I(d,v)$ by parity. For fixed $I$, the admissible offsets in the larger latitude strip form an interval. The change to $(\Theta,I,P)$ is locally invertible by the signed three-dimensional normal Jacobian. Since $I_y>0$ and $\Theta_x=\omega>0$, the derivative of $P$ in $v$ at fixed $I$ is everywhere nonzero. Its sign is positive at $y=v=0$ and hence everywhere by connectedness. It follows that $(I,P)$ determines $(y,v)$.

To distinguish unwrapped angle values on the actual material disk, the spherical geodesic from its center to any disk point stays in $|y|\le d$. Comparing its length with the Euclidean coordinate length gives $\sqrt{x^2+y^2}\le d/\cos d$. Since $|\psi'|=\tau W/(cA)<1.2/(.852\cdot.733)<1.93$,
$$
|\omega x+\psi|\le \sqrt{2.774^2+1.93^2}\,d/.852<2.19 .
$$
The ratio $|v a'h/c|/(a+vW)$ is at most $R|a'|h/[.852(a-R)]$. The three table rows give upper bounds $.28,.47,1.05$ respectively. Hence $|\delta|<.82$ because $\tan(.82)>1.05$. On the actual disk $|\Theta|<3.01<\pi$. Equal physical points have the same unwrapped $\Theta$, then the same $I,P$, then the same $y,v$ and finally the same $x$. This proves the stated global signed normal tube, including along the boundary of the parametrized disk. It makes no assertion about the nearest-point reach of a closed completion.

## Exact rim labels

With the selected material diameter at azimuth $\theta_c$, let $w=\theta-\theta_c$. The spherical coordinates of every point of the disk are
$$
y=\arcsin(\sin r\sin w),\qquad
x=\operatorname{atan2}(\sin r\cos w,\cos r).
$$
On its boundary $r=d$, the exact position is $X_s(x,y)$ and the outward meridian unit tangent is
$$
(X_s)_r=\frac{\cos w}{\cos^2y}(X_s)_x+
\frac{\cos r\sin w}{\cos y}(X_s)_y .
$$
The full second fundamental form above and this same coordinate change give the rim curvature data. In particular the helical axial mixed curvature is nonzero for $s>0$ and the axial boundary continuation need not have reflection symmetry in a meridian plane.
