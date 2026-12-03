# Distinct physical polar caps on a single round metric and their complete receiving traces

Take $S=7/20,\ R_b=\arccos(4/5),\ P=S\sin R_b=21/100$ and $h=21/25+\lambda/10,\ 0\le\lambda\le1$. The same material disk at every phase is
$$
 0\le r\le R_b,\quad ds^2=S^2(dr^2+\sin^2r\,du^2).
$$
The spatial caps below are exact. Their positions, transverse derivatives and second fundamental forms vary with the phase. The phase $1/2$ has $h=.89$. This affords varying Cauchy data for an inverse problem that a single round-ended clock [cannot solve](R938-reversing-the-full-circular-Cauchy-data-excludes-the-shallow-round-ended-clock.md).

**One position and all meridians.** Put $z=\sin r\sin u,\ d=\sqrt{1-z^2},\ b=\sqrt{1-h^2z^2}$,
$\varphi=\arg(\cos r+i\sin r\cos u)$, and $Z_h(z)=\int_0^z\sqrt{(1-h^2t^2)/(1-t^2)}\,dt$.
In a fixed positively oriented world frame define
$$
 X_h=S\big(hd\sin(\varphi/h),\ Z_h(z),\ h[d\cos(\varphi/h)-1]\big)+H e_z,\qquad
 N=(b\sin(\varphi/h),hz,b\cos(\varphi/h)).
 \tag{1}
$$
Here $H$ is the physical pole height, one scalar per pose. There is no meridian-dependent rigid motion. The substitutions $z=\cos\vartheta,\varphi=\varphi$ give a spindle of revolution with radius $h\sin\vartheta$, axial derivative $-\sqrt{1-h^2\cos^2\vartheta}$, and azimuth $\varphi/h$. Its metric is $S^2(d\vartheta^2+\sin^2\vartheta\,d\varphi^2)$; the change of variables is a rotation of the unit material sphere. The polar chart is regular at $r=0$ in Cartesian exponential coordinates, since $\sin r/r,\cos r$ are even analytic functions and $\cos r>0$. In the $\varphi,\vartheta$ principal directions the two positive curvatures with outward normal $N$ are
$$
 k_\varphi=\frac{b}{Shd},\qquad k_\vartheta=\frac{hd}{Sb}.
$$
The material pole is the unique maximizer of distance to the boundary, with distance $SR_b$; along a radial great circle the distance from any other point is $S(R_b-r)$. Thus even an unmarked disk isometry must carry this point to its counterpart. The two curvatures at the pole are $\{h/S,1/(hS)\}$, strictly distinguishing any two $h$ in the interval. The two coordinate reflections are spatial symmetries. No reorientation of the material disk or spatial rigid motion identifies two such cap states.

**Thickness of these compact pieces.** $N_z>0$, since $|\varphi|\le R_b,\ h\ge.84$. Every spatial position is unique: its second coordinate determines $z$ because $Z'_h>0$, and at fixed $z$ the first coordinate determines $\varphi$ because $|\varphi/h|<\pi/2$. The maximum positive curvature is attained at $h=.84,\ |z|=.6$ and is smaller than $3.68$, by squaring the positive rational expressions. Any pair of marked points can be joined in the disk by a unit-speed intrinsic shortest great-circle arc of length at most $2SR_b<.451$, since $R_b<\pi/2$. Its physical curvature is at most $3.68$, and $3.68(.451)<\pi$. For clarity the two tangent balls of radius $1/3.68$ at either endpoint exclude the other endpoint. One proof writes the chord as the integral of unit tangents: its angle to the initial tangent is at most $kL/2$ and its length is at least $2\sin(kL/2)/k$, for $k=3.68$. For the angle estimate put $a=kL/2$. In any unit direction making angle $\pi/2+a$ with the initial tangent, its dot product with the tangent at $t$ is at most $\sin(kt-a)$. Integrating gives zero. Projection on the middle tangent gives the length estimate. These ordered ball inequalities yield injectivity of the entire signed normal map for $|d|<1/3.68$: if two fibers meet, minimizing squared distance in the two ordered inequalities gives the two incompatible strict positive nearest-point gaps. This is a property of the cap's two signed surface-normal fibers, also at its rim. Completion of the full sphere needs additional cross-piece bounds.

**The actual two ends of each mirror meridian.** On the rim let $v=\cos R_b,\ s_b=\sin R_b$, and let the receiving meridian tangent $f=-X_r/S$ point towards the material pole. Write $f=(-\sin\theta,\cos\theta)$, with the first component along the outward horizontal axial direction. $N=(\cos\theta,\sin\theta)$ in the same plane. The physical data are
$$
\begin{array}{c|c|c|c|c}
 u & \text{horizontal radius} & H-X_z & \theta & g=nS\\ \hline
 0 & S h\sin(R_b/h)&S h[1-\cos(R_b/h)]&\pi/2-R_b/h&1/h\\
 \pi/2&S\int_0^{R_b}\sqrt{1-h^2\sin^2 t}\,dt&
 S h(1-\cos R_b)&\arccos(h\sin R_b)&h\cos R_b/\sqrt{1-h^2\sin^2R_b}
\end{array}
$$
Both mirror values have $m=0,\ \ell=1/(Sg)$. Indeed $\beta=\pi/2-r$ on the disk, $\beta_\rho=1/S$ with poleward arclength $\rho$, and $n=\theta_\rho=g\beta_\rho$. A fitted annulus must match these two different radial positions and headings and the one common $H$ recovered by adding the indicated sag to each spatial rim height. Endpoint $p=P,p'=-v,p''=-P/S^2$ gives a common $C^2$ metric at the seam. The same conditions on $p$ alone do not prescribe an immersion across the seam.

**All angular data and the three vector moments.** Formula (1) gives $X,f,e=X_u/P,N$, and the three second derivatives by ordinary differentiation. Set $\alpha=\arg(N_x+iN_y)$ with $\alpha(0)=0$, and $j_B=du/d\alpha,\ Y_B=N_z$ expressed in that coordinate. In the open first quadrant $\varphi>0,\varphi_u=-\sin R_b\cos R_b\sin u/d^2<0,\ z_u=\sin R_b\cos u>0$. Consequently $N_x$ strictly decreases and $N_y$ strictly increases there. The endpoint derivatives $N_{y,u}(0)>0$ and $N_{x,u}(\pi/2)<0$ show that the full rim map to normal longitude is an orientation-preserving diffeomorphism. The outward Gauss map is itself a diffeomorphism onto its image: $N_y$ determines $z$ and its first and third components determine $\varphi$. Its image includes the upward direction at the pole; every meridian of the upper hemisphere crosses its boundary once. Thus the spherical area $2\pi(1-v)$ gives $\langle Y_B\rangle_\alpha=v$. For a mirror meridian the normal-longitude density is $j_{B,i}=g_i\cos\theta_i/\cos\beta_B$, from $|N_u|=P\ell_i$. These densities generally depend on the phase even at a single mirror.

Write $A_c=\frac12\int_0^{2\pi}(X_x X_{y,u}-X_y X_{x,u})\,du$. The three projected integrals of $N,\ K N,\ \operatorname{tr}(dN)N$ over the cap have only a vertical component by the horizontal half-turn. Their exact vertical components are $A_c,\ A_c/S^2,\ T_c=P\int f_z\,du$, respectively, by Stokes, constant curvature and $\Delta_gX=-(k_\varphi+k_\vartheta)N$. Here the trace denotes the trace of the shape operator acting on the tangent plane. In addition
$\langle Y_B^2\rangle_\alpha=1-A_c/(\pi S^2)$ by integrating height over the Gauss image. These formulas replace the round values $\pi P^2,\pi(1-v^2),2\pi P^2/S$. The normal and trace-weighted normal sampled in the material angular measure at the rim are $\langle N_z\rangle_u$ and $\langle(k_\varphi+k_\vartheta)N_z\rangle_u$.

**Extending the correct normal data off the two axes.** The following is an initial-field construction for this far cap. Assume the incoming convex plane waist in its true angular labels; let $j_w=du/d\alpha$ in its normal-longitude chart. Assume a common meridian $p>0,\ v=-p'$, and two genuine spatial axis solutions in each pose obeying $j_i>0,\ |Y_i|<1,\ Y_i'=v'j_i$ with exactly the four tabulated terminal data, their matching $j_i$, and their true initial data. In addition assume $\sup_s |v(s)|\,\|W\|_\infty<1$, $W=Y_B/v_B>0$. Here $v_B=.8$. For example $\sup |v|\le .8$ suffices since $\max Y_B<1$ on the compact boundary. Choose narrow disjoint smooth even mirrored cutoffs $c_H,c_L$ equal to one at their respective axes, $0\le c_H+c_L\le1,\ c_o=1-c_H-c_L$. Let $\mu_i=\langle Wc_i\rangle_\alpha$ for all three indices, $\sum\mu_i=1$, and set
$$
 q_i=j_i/W(\alpha_i),\quad Q_i=Y_i/W(\alpha_i),\qquad
 q_o=(1-\mu_Hq_H-\mu_Lq_L)/\mu_o,\quad
 Q_o=(v-\mu_HQ_H-\mu_LQ_L)/\mu_o .
$$
Now $j^*=W\sum c_iq_i,\ Y^*=W\sum c_iQ_i$ have angular means $1,v$, satisfy $Y^*_s=v'j^*$, and realize the two axes. At $s=L$, all three $Q_i$ equal $v_B$; hence the **entire** $Y^*(L)=Y_B$ is the desired function. Taking sufficiently small supports first makes $q_o$ uniformly positive and $Q_o$ uniformly close to $v$. Inside each small support $W/W(\alpha_i)$ is uniformly close to one. Compactness and the strict inequalities above now give $j^*>0,\ |Y^*|<1$.

The remaining $j$ gaps at the two ends have mean zero and vanish at both axes. For either gap $D(\alpha)$, add $k(s)D$ to $j$ and $(\int_0^s v' k)D$ to $Y$, where $k$ takes value one at that endpoint, zero at the opposite endpoint and $\int_0^L v'k=0$. Such a cutoff is obtained by narrowing its endpoint support, then compensating on a fixed interior bump with nonzero $v'$-moment. A single such interior bump suffices for each end; the two errors tend uniformly to zero with the end widths. On the narrow endpoint support, the interpolation of the two strictly positive densities leaves a uniform margin by continuity. Thus both full marked normal densities $j_w,j_B$ and full heights $Y(0),Y_B$ are exact. At the far end the real connection identity $\phi_\alpha=v_Bj_B-Y_B$, with its mirror value zero, determines the true rim frame. The [two-axis construction](R938-two-real-spatial-meridians-extend-to-a-registered-whole-angular-Gauss-field-with-controlled-rim-jets-and-area.md) permits the same compactly supported interior variations and the same transverse two-jet corrections on the two axes. No terminal assumption $Y_B=v_B,\ j_B=1$ is needed for those interior variations.

This normal field has not been shown torsion-free on the bridge. Regular continuation from each particular spindle state may determine its reachable incoming data. To make the sought motion one still needs the full annular equations and a single matching rigid placement of the cap at every material angle and every phase. The local thickness margin of the disk cannot be transferred to that unknown annulus.