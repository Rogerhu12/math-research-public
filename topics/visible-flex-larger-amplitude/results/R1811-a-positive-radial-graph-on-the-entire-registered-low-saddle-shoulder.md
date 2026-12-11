# A positive radial graph on the entire moving shoulder, with two registered boundary jets

**Status.** Proved. The construction gives one fixed material sphere, an explicit strong spatial-$C^2$ family of embedded radial graphs, and the actual initial diameter bound $D_0\le9.96$. It preserves the four-turn belt and two wide isometrically deforming saddle disks, including their material boundary jets. For a low as well as a high placement of the disks, the material and image tests hold simultaneously at some time. The first form and quantitative reach of the connecting annulus remain to be obtained.

## Physical input and the actual angular graphs

Use the belt of [R1777](R1777-four-alternating-cylindrical-turns-give-an-exact-closed-flat-belt-with-a-large-change-of-radius.md), retaining $|Y|\le w=1.04$ and using the true enlargement to $w_*=1.043$. Its $X$ coordinate has period $4d$, $d=6.54$. The two disks of [R1799](R1799-two-wide-isometric-saddle-disks-on-a-closed-four-turn-sphere.md) have material radius $R=6/5$, $k_0=1/36$, $a=1/8+(2/9-1/8)t$, $b=-k_0/a$. The upper disk is
$$
 (I_a(x),I_b(y),H+(ax^2+by^2)/2),\qquad I_c'(x)=\sqrt{1-(k_0+c^2)x^2},\quad I_c(0)=0.
$$
Its positive $a$ direction is the world $x$ axis. Use $x=r\sin q$, $y=-r\cos q$. The lower disk is its quarter-turn reflection $J$. For the low placement take the explicit height
$$
 H=1.22+h(S/\sqrt2+1.044)+M_b-\sin B,\qquad M_b=m(S).
$$
Here $h,c,s,B,S,\phi(u),m(u)$ are the belt parameters. Since $m'=\cos\phi$ and $0\le\phi'\le1$, $M_b-\sin B\ge0$. The other placement is the R1799 height $H=4.35+.77t$. Both have $H\ge1.22$. The disk signed unit normals therefore stay in opposite vertical half-spaces by $MR^2/2=.16$, $M=2/9$. The belt and disk signed unit products are horizontally disjoint by the bounds $1.52$ and $1.473$ from R1789 and R1799. The ordinary-unit-neighborhood vertical comparison in R1799 is specific to the high placement.

Write $\vartheta$ for world azimuth and $p=z/r_h$ for vertical slope, where $r_h$ is horizontal radius. First we verify that the actual belt latitudes have an invertible azimuth. On a panel $\det(F_h,F_{X,h})=A-kY>0$ in its local frame. Here $k$ is the signed belt parameter. In a turn use the positively oriented horizontal basis $(p_*,q_*)=((e-f)/\sqrt2,(e+f)/\sqrt2)$. The horizontal position and its $X$ derivative are
$$
 (P+a_*(u),\sqrt2\,s v+c h m(u)),\qquad
 (-c\sin\phi,c^2h\cos\phi+\sqrt2s^2).
$$
The turn offset $a_*(u)$ is nonnegative. Substitute $v=(s u+Y)/c$. The terms proportional to $u\sin\phi$ and to $m(u)\sin\phi$ are nonnegative. Using $\cos\phi\ge\cos B=h/\sqrt2$ and $c^2h^2+2s^2=1$ gives
$$
 \det(F_h,F_{X,h})\ge P/\sqrt2-\sqrt2\,|sY|>2.4/\sqrt2-1.043>.65 .
$$
Here $P-\cos B>2.4$ is the full-turn estimate of R1789. The horizontal radius is everywhere above $1.52$. R1781 established winding number one for the centerline; varying $Y$ gives a homotopy in the punctured plane. Strict angular increase therefore makes each belt latitude an honest azimuth graph, also on the narrow extension used below. The belt has positive outward support $F\cdot n\ge1$ by its supporting unit balls with the origin in the convex center hull. The upper rim uses $F_X\times F_Y$ outward.

On a disk circle the angular determinant is $r(B_d I_a(x)\cos q'+A_d I_b(y)\sin q')>0$ with $x=r\cos q'$, $y=r\sin q'$, $q'=q-\pi/2$, $A_d=I_a'(x),B_d=I_b'(y)$. Each nonzero summand is positive. These circles also have degree one. The disk graph has positive outward support. In horizontal coordinates its height $H+f$ satisfies $H+f-(u,v)\cdot\nabla f\ge1.22-.16-1.2\sqrt2/5>0$ by R1799. The pole itself is regular in Cartesian coordinates.

For every upper belt point $|z|\le1.0002+1.04h$, using the full-turn monotonicity estimate from R1799. On the low upper disk rim $z\ge1.06+1.59h$, since $S\ge\pi/4$. Thus at every azimuth
$$
 p_{\rm disk}\ \ge\ (1.06+1.59h)/1.2
 > (1.0002+1.04h)/1.52+.22\ \ge\ p_{\rm belt}+.22 .
$$
On the high disk rim use $z\ge4.19$ and $p_{\rm belt}\le2.0402/1.52$ instead. The corresponding lower rims follow by $J$. All these estimates concern the same full time interval.

## A positive interpolation with the prescribed second jets

Fix a material annular coordinate $0\le l\le L$, with $l=0$ at the upper belt. Continue the outer hard map by $Y=w+l$. Near the other end continue the upper disk by $r(L)=R$, $dr/dl=-1/\sqrt{1-k_0r^2}$. The material angles have their actual hard registrations at both ends. On sufficiently narrow full collars the preceding azimuth inverses exist, the supports are positive, and the corresponding slopes $p(l,\vartheta)$ have positive $p_l$ at fixed azimuth. Indeed for $F=r_h(\cos\vartheta,\sin\vartheta,p)$,
$$
 F\cdot(F_q\times F_l)=r_h^3(\vartheta_qp_l\vert_q-\vartheta_l p_q)
                       =r_h^3\vartheta_q\,p_l\vert_{\vartheta}.
$$
The disk uses inward $l$, so that the displayed cross product has the upward orientation. For the belt it has the outward orientation already verified.

At each $(t,\vartheta)$ take the two hard values $p_0,p_1$, their inward-increasing derivatives $v_i=p_l(iL,\vartheta)>0$ and $w_i=p_{ll}(iL,\vartheta)$, for $i=0,1$. Let $D(l)$ be the cubic Hermite polynomial with endpoint values $\log v_i$ and endpoint derivatives $w_i/v_i$. Set $\sigma=l/L$, $b_*(l)=\sigma^2(1-\sigma)^2$. There is exactly one real $\lambda(t,\vartheta)$ satisfying
$$
 \int_0^L \exp(D(u)+\lambda b_*(u))\,du=p_1-p_0 .
$$
The left side is strictly increasing. It tends to zero at $-\infty$ by dominated convergence and tends to infinity at $+\infty$ on any interior subinterval. Its positive $\lambda$ derivative and the implicit function theorem give smooth, periodic parameter dependence, including at the two time endpoints by restriction. Then
$$
 p(l,\vartheta)=p_0+\int_0^l\exp(D(u)+\lambda b_*(u))\,du
$$
has $p_l>0$, both correct values, both first derivatives and both second derivatives, since $b_*=b_*'=0$ at both ends. One can add any smooth periodic term to $D$ whose value and first $l$ derivative vanish at both ends, solving anew for the single normalizer $\lambda$.

For the material azimuth, compress $l$ in the outer hard formula to $\epsilon\tanh(l/\epsilon)$ and in the inner hard formula to $L+\epsilon\tanh((l-L)/\epsilon)$. Choose $0<\epsilon\le.002$ small enough for the disk extension. These scalar maps keep the correct two-jets at their respective ends. Both extended maps have strictly positive material angular derivative. Choose continuous degree-one lifts of their azimuths with the given constant registration at one initial angle. Their convex interpolation with the quintic weight $b(l)=10\sigma^3-15\sigma^4+6\sigma^5$ gives $\vartheta(l,q)$ of degree one and $\vartheta_q>0$, preserving both jets at both material circles. Differences of the lifts are periodic. The choice of a lift fixes the integer winding through the annulus.

Use the same extended hard maps now at **fixed world azimuth**, and take the logarithms of their *Euclidean distances to the origin*. Interpolate the logarithms with the same weight to define $\log\rho(l,\vartheta)$. Finally set
$$
 F(l,q)=\frac{\rho(l,\vartheta(l,q))}
             {\sqrt{1+p(l,\vartheta(l,q))^2}}\,
        (\cos\vartheta(l,q),\sin\vartheta(l,q),p(l,\vartheta(l,q))) .
$$
The boundary identities in fixed world angle, followed by the two-jet angular composition, give all six material position jets, including the mixed derivative. At fixed $\vartheta$ the slope traverses the full interval between the distinct two hard boundaries exactly once. Thus this is an embedded positive radial graph. The belt's own slopes increase across its width by the same support identity; the hard polar disks cover the remaining directional caps. Joining both annuli by $J$ gives exactly one radial graph over the whole direction sphere, with a fixed material registration and strong spatial-$C^2$ dependence on time. The half turn of the upper annulus is inherited because each azimuth lift commutes with that turn and all the fixed-angle scalar data have period $\pi$.

The full enlarged initial belt is in the $4.98$ ball. The initial disk and its sufficiently small extension are inside $4.70$ for both specified heights (for the low initial height one can also use $h\le1$, $S<1.571$, $M_b-\sin B\le.0002$). Hence the interpolation of true log-distance keeps the entire initial sphere inside the $4.98$ ball. In particular $D_0\le9.96$. The high placement retains the terminal center-distance witness of R1799. Positive radii, angular clocks and slope densities leave useful continuous variables for a metric solve. For example, writing $\rho_b$ for the displayed base radius, one can replace its initial logarithm by
$$
 \log(4.981)-e^u\log(4.981/\rho_b)
$$
with $u$ and its two spatial jets zero on the hard boundaries. This still permits arbitrary smooth signed controls while bounding the initial radius. A smooth time interpolation to $\log\rho_b+u$ releases this bound at later times. Uniform positive reach follows qualitatively for each fixed smooth parameter family; its required numerical lower bound does not follow solely from the radial graph property.

## The deforming disk center detects genuine image change at low height

This identification argument does not assume a common metric on the unknown annulus. On each exact disk the center has Gaussian curvature $-k_0$, whereas $K=-k_0/(1-k_0r^2)^2<-k_0$ at $0<r\le R$. Let $\ell=\int_0^R\sqrt{1-k_0r^2}\,dr>0$. If a whole image is congruent to the initial image, its upper disk gives a congruent material disk in that initial compact surface. Any path in the initial image from its center to the outside of that disk has length at least $\ell$: its first exit passes the rim and the radial metric gives this lower bound before exit. Different candidate centers in the initial surface all have $K=-k_0$, so every two distinct ones are at least $\ell$ apart in its intrinsic distance. Compactness gives only finitely many candidates.

At a candidate the squared norm of the second form has one definite value. At the actual upper center it is $a(t)^2+k_0^2/a(t)^2$. Each value is attained at most twice since $a(t)>0$ is strictly monotone. Hence there are only finitely many times when the whole image can be congruent to the initial one, allowing reflections. For compact images, vanishing Hausdorff distance modulo the Euclidean group implies congruence by passing to convergent orthogonal matrices and bounded translations. Material displacement is continuous in time, and the untouched belt gives $\delta_{\rm mat}(1)>2.04>.2D_0$. Some time arbitrarily near the terminal time therefore pays both $\delta_{\rm mat}>.2D_0$ and strictly positive whole-image displacement, also for the low placement. This latter proof supplies no prescribed positive numerical image gap at the terminal time. The original hard metrics, the angularly monotone embedding and the initial diameter are established; the remaining quantitative reach and common-metric conditions must be achieved on the actual intervening shoulder.
