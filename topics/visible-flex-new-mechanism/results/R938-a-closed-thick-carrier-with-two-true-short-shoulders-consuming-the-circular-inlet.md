# A closed thick carrier whose two true short negative shoulders consume the entire extremal circular inlet

**可信度：已证明。** 完整闭厚几何及两真肩共同度量已得；远端条带和极帽的共同度量仍未解。

There is a closed marked $C^2$ family with initial diameter $D<2.93$, all-phase reach $>.30$, full-$O(3)$ material discrepancy $>1.04>.35D$, and strictly positive image discrepancy. It has the **same material first form on the waist, the marks and both complete shoulders of meridian length $.30$**. Every inlet interval carrying the extremal circular solutions is exhausted before the outer shoulder circle. The remote portions of the two polar disks close the surface in space. Obtaining a common first form on those remote portions remains open.

## Waist and extremal fronts

Let $L=\pi/2,\ H=25/8,\ b=5\cdot10^{-7},\ \varepsilon=.04$, and set
$
 u_0=(1-b)L/(H-b),\qquad \delta=b(L-u_0).
$
Use curvature $H+.001\cos(\pi u/u_0)$ up to $u_0$ and $b$ from there to $L$. Reflect at the two axes and continue with period $\pi$. Convolve with the normalized even smooth density proportional to $\exp[-1/(1-(u/\varepsilon)^2)]$ on $|u|<\varepsilon$, extended by zero. Integrate the unit tangent from $(0,1)$ and center the resulting strictly convex oval by its half-turn symmetry. Arclength is $u$ of period $2\pi$; each quarter turns by $L$. The maximum of the resulting $\kappa$ occurs only at two antipodal points, by strict monotonicity of the reflected kernel convolution up to the low plateau. Each of the two low plateaus has length $2(L-u_0-\varepsilon)>2.05>L$. Write $K$ for the planar body and $A,B$ for its actual major and minor half-axes. [Extremal-front theorem and reflected-kernel argument](R938-exact-extremal-fronts-and-a-short-physical-shoulder-that-consumes-the-circular-inlet.md)

Before smoothing and the cosine perturbation the half-axes are
$
 A_* = .32+(1/b-.32)\sin\delta,\qquad
 B_* = .32+(1/b-.32)(1-\cos\delta).
$
The unsmoothed body contains $B_*B_2$ and lies in $A_*B_2$. On each quarter the integrated tangent error is at most $e=(H-b)\varepsilon^2/2+.001u_0/2<.002753$. Indeed smoothing the undithered angle kink has integrated error at most $(H-b)\varepsilon^2/2$ by integrating the convolution of the positive part. The cosine perturbation before smoothing has odd angle primitive of uniform norm at most $.001u_0/\pi$; convolution preserves this bound and the zero angle at the axis. Thus the two axes have errors at most $e$, and all centered positions have errors at most $2e$. Using $3.14<\pi<22/7$ yields $1.067<L-u_0<1.069$, $u_0<.503$, $\delta<5.35\cdot10^{-7}$. The inequalities $\delta-\delta^3/6\le\sin\delta\le\delta$, $0\le 1-\cos\delta\le\delta^2/2$ give $A_*-B_*>1.066$, $A_*+2e<1.395$, $B_*-2e>.314$. In particular
$
 A-B>1.04,\qquad .314B_2\subset K\subset 1.395B_2,\qquad
 b\le\kappa<3.126 .
$
The last position inclusions use the support functions and the bound on all centered positions. [Planar arc and support calculation](R938-a-thick-closed-comparison-with-two-exact-negative-shoulders-and-waist-curvature-at-least-point-three.md)

Let $D_0=5\cdot10^{-12}$. Choose a smooth nonincreasing $\eta:[0,\infty)\to[0,1]$ equal to one near zero, positive until one, and zero thereafter. With $\psi(x)=\int_0^{\min(x,1)}2y\eta(y)dy/\int_0^1 2y\eta(y)dy$, fix
$
 p(0)=1,\quad p'(0)=0,\quad p''(t)=D_0\psi(t/.005).
$
Thus $p=1+c_0t^4$ initially, $c_0>0$, and $p''=D_0$ for $t\ge.005$. Write $q=\sqrt{p''/p}$. The true periodic Gauss--Weingarten development of $dt^2+p^2du^2$ exists to $t_f=.34$: $(p^2q)'=(p^{3/2}\sqrt{p''})'>0$ for $t>0$ and $0\le p'<b$. With positive inlet second form, its characteristic variables satisfy $R_{k_{\max}}\le r,s\le R_b$, $R_k=(k^2-p'^2)^{-1/2}$. These bounds and continuation by the weighted characteristic gradient equations are proved for the stated variable profile in the extremal-front theorem. At $T=.30$ the true extremal front length is
$
 J_b(T)=\int_0^T R_b q\,dt\ge
 \frac{.295}{5\cdot10^{-7}}\sqrt{\frac{5\cdot10^{-12}}{1+3\cdot10^{-13}}}>1.31>L-u_0-\varepsilon.
$
Consequently neither component retains the original $b$ extremal state at any angle there. The upper extremal state already disappears at every positive time, since the maximum has no interval. This conclusion concerns the two extremal rotational solutions. The full nonlinear periodic solution is used throughout.

## A closing strip with controlled first derivatives of its actual normal

Use $h=.01$, $Y_0(u,t)=(\gamma(u),h+t)$ and let $Y$ be the actual upper development. Set $T_m=Y_t$, $e_1=Y_u/p$, $N_o=e_1\times T_m$, and $n_0=\gamma'\times e_z$ with $e_z$ the upward vertical unit vector. The true shape coefficients obey
$
 l=\frac{2}{p(r+s)},\qquad |m|=q\frac{|r-s|}{r+s}\le q,\qquad
 |n|=\frac{2p''rs}{r+s}\le p''R_b .
$
On $[0,.34]$ one has $p-1<3\cdot10^{-13}$, $p'\le1.7\cdot10^{-12}$, $q<2.237\cdot10^{-6}$ and $p''R_b<1.0001\cdot10^{-5}$. The physical frame equations give $|(T_m)_t|=|n|$, $|(e_1)_t|=|m|$, $|(N_o)_t|\le|m|+|n|$. Single or double integration therefore gives the uniform inequalities
$
 |Y-Y_0|<.58\cdot10^{-6},\quad |Y_t-e_z|<3.41\cdot10^{-6},\quad
 |Y_u-\gamma'|<.763\cdot10^{-6},\quad |N_o-n_0|<4.17\cdot10^{-6}.
$
Keep the true shoulder through $.30$. From $.30$ to $.34$ put $\widetilde Y=Y_0+\chi(Y-Y_0)$, using $\chi=1-10x^3+15x^4-6x^5$, $x=(t-.30)/.04$. Extend $\chi$ by its constant end values. Both junctions match their two spatial jets. One has $|\chi'|<47,\ |\chi''|<3750$ from $|(10x^3-15x^4+6x^5)''|\le10/\sqrt{3}<6$. Set
$
 a=(1-\chi)\kappa+\chi p^2l,\qquad 0<a<3.127 .
$
Here $p^2l\le pk_{\max}$ and $\gamma''=-\kappa n_0$. The exact equation $Y_{uu}=-pp'T_m-p^2 l N_o$ controls the direction of $\widetilde Y_{uu}$ even when the true $l$ differs considerably from $\kappa$. Differentiating the strip gives
$
\begin{split}
 |\widetilde Y-Y_0|&<.58\cdot10^{-6},&
 |\widetilde Y_u-\gamma'|&<.77\cdot10^{-6},&
 |\widetilde Y_t-e_z|&<.000031,\\
 |\widetilde Y_{uu}+a n_0|&<.0000133,&
 |\widetilde Y_{ut}|&<.000039,&
 |\widetilde Y_{tt}|&<.00252 .
\end{split}
$
For example, the angular residual is bounded by $pp'+p^2l|N_o-n_0|$. The mixed bound uses $p'+p|m|+47|Y_u-\gamma'|$ and the last bound uses $|n|+94|Y_t-e_z|+3750|Y-Y_0|$. The estimates hold on the uncut true shoulder as well, with $\chi=1$.

For $w=\widetilde Y_u\times\widetilde Y_t$, $N=w/|w|$, we have $|w-n_0|<.000032$ and $|N-n_0|<.000065$. The two differentiated cross products give $|w_u-a\gamma'|<.000151$, $|w_t|<.002561$. For the first, use $.0000133(1.000031)+3.127(.000031)+.000039(1.000001)<.000151$. Since $N\perp\widetilde Y_u$, $|N\cdot\gamma'|<.77\cdot10^{-6}$. Projecting perpendicular to $N$ and dividing by $|w|$ gives
$
 |N_u-a\gamma'|<.000255,\qquad |N_t|<.00257 .
$
The smallest Gram eigenvalue exceeds $.9999$ by the column bounds. The largest absolute row sum of the second form is less than $3.128$ by its three second-derivative bounds. The actual principal magnitudes are consequently less than $3.13$ throughout the joined shoulder and strip.

## Injectivity for all signed offsets and the two genuine poles

Let $\Phi=\widetilde Y+dN$ for $|d|<.303$. The estimates just proved yield
$
 |\Phi-(\gamma+dn_0,h+t)|<.000021,\quad
 |\Phi_u-(1+da)\gamma'|<.000079,\quad
 |\Phi_t-e_z|<.000811 .
$
The signed-normal height $Z$ increases from $h$ to $h+.34$ for every $u,d$, with $Z_t>.9991$. Its boundary values are exact by the cylindrical jets at both ends. At each fixed $Z,d$ there is one time $t=t(u)$ and $|t_u|<.000080$. Its planar position $W$ obeys $|W_u-(1+da)\gamma'|<.000081$: the horizontal $t$ derivative of $\Phi$ is less than $.000811$. The reference determinant is
$
 \det(\gamma+d n_0,(1+da)\gamma')=(1+da)(\gamma\cdot n_0+d)
 >(1-.303(3.127))(.314-.303)>.00057.
$
Its perturbation has absolute size below $.000081(1.395+.303)+.000021(1+.303(3.127)+.000081)<.00018$. Thus the polar angle advances strictly; at the bottom this is an offset of a convex oval with $\gamma\cdot n_0+d>0$ and $1+d\kappa>0$, so winding is one throughout. At fixed height and polar angle the radius strictly increases in $d$: the signed normal map is locally invertible by $.303(3.13)<1$, and the other two coordinates are regular by $Z_t>0$ and the polar determinant. The radial derivative cannot vanish; its sign is positive on the bottom convex parallels and hence throughout. This proves injectivity including all distinct $d$ and all distinct footpoints in this slab.

At the top take $R_c=.31$ and $P=K\ominus R_cB_2$. The support $h_K-R_c$ is positive, and its radius of curvature is $1/\kappa-R_c>0$, so $P$ is smooth strictly convex, contains zero in its interior, and $P+R_cB_2=K$. Also $P\subset(1.395-.31)B_2$. Write $\rho_P$ for its gauge. Take $f(x)=\int_0^x g(y)dy$ on $[0,\infty)$ with $g$ smooth nondecreasing, flat at zero, strictly positive off zero, equal to one for $x\ge.001$. With $z_c=h+.34=.35$ use the convex core
$
 C=\{f(\rho_P(x))+f(|z-z_c|/.01)\le f(1)\}.
$
Its boundary is smooth and regular, including at the origin of its horizontal polar chart: the flat function of the gauge is smooth there, and on the boundary at least one nonzero argument supplies a nonzero derivative. It has cylindrical jets to all orders at its equator. Close by the upper half of $\partial(C+R_cB_3)$ and reflect the whole construction below the waist. Convexity and the smooth outer parallel give a smooth cap with the same cylindrical jets over $\partial K$ at $z_c$. Its signed parallels for $|d|<.303$ are the upper halves of $\partial(C+(R_c+d)B_3)$; the nearest-point projection to $C$ gives their regular unique footpoints and separation. Every upper point off the equator has $z>z_c$ and outward normal with nonnegative vertical component, as is also seen from $g>0$ on positive arguments. This holds for all the positive radii $R_c+d$. Lower cap normals reflect below the lower slab. Middle cylinder normals preserve their heights; neighboring pieces meet at identical seam footpoints. Hence the full closed signed normal map is regular and injective for $|d|<.303$. Every nearest point on the compact boundary gives a signed normal, proving its reach is at least $.303$.

Every capped point has Euclidean norm at most $.31+\sqrt{(1.395-.31)^2+.36^2}<1.455$. On the joined shoulders it is at most $\sqrt{1.395^2+.35^2}+.000001<1.44$. Thus the complete unmarked diameter is less than $2.92$.

## Actual phase and the outstanding equation on the remote disks

Translate $u$ from zero to $\pi/2$ on both exact shoulders and the cylindrical waist, and extend these coordinates over the far disks, interpolating an increasing angular lift to ordinary polar phase near each center. Before marking this is a material reparameterization of one fixed closed image. A quarter shift takes the chord of length $2A$ to the chord of length $2B$. Every orthogonal matrix, including orientation-reversing matrices, and every translation thus leave a maximum labeled displacement of at least $A-B>1.04$.

Inside each low circular cylinder patch a phase acts by a genuine rotation around its own vertical axis. Their axes are distinct since $1/b>B$ and the opposite arcs have opposite centers. Both patches exceed the required shift length. Place four individually recognizable affinely independent centers in the first patch and one in the second, avoiding the two test chord labels, with sufficiently small transported and pairwise disjoint marks. Their rigid motions preserve the marked metric, and the fifth excludes the congruence forced by the first four at the end phase. The piecewise smooth background is $C^{2,1}$, including the quartic inlet by the regular negative-entrance estimates; these marks can use distinct Hessian Hölder exponents as in the cited result. Uniform $C^2$ normal-inequality stability permits the perturbations to be chosen with all-phase reach $>.30$ and diameter $<2.93$. This proves the claimed strictly positive image discrepancy and the registered material bound. The common first form on the two measured shoulders, including their middle-waist joins, is exact. The interpolating strips and convex polar caps provide the closed geometry and its global reach bound; the full remote-cap isometry equation remains. [Transported marks](five-transported-marks-on-two-screws-separate-moving-registered-images.md) · [Uniform stability](R938-transporting-four-material-marks-on-one-long-helicoidal-rail.md)
