# A large polar disk with a complete positive-curvature exit

Take $C=1/4$, $d=13/100$, $c_0=2$ and stop at $P=223/100$. The meridional variable $s$ is unit arc length. On the disk the fixed metric is $ds^2+P(s)^2du^2$. In the orthonormal frame $(T,E)=(F_s,F_u/P)$, with $N=T\times E$, use
$$
w=(1-dP^2)^{-1/2},\quad P''=P(c^2-C^2w^4),\quad
c'=2c(w-P')/P .
$$
Here $P(0)=0$, $P'(0)=1$ and $c(0)=2$. The shape entries are
$$
n=Cw^3-cw\cos2u,\qquad m=c\sin2u,\qquad k=Cw+(c/w)\cos2u.
$$
Direct substitution gives $nk-m^2=C^2w^4-c^2=-P''/P$ and the two Codazzi equations. Smoothness at the pole follows from the regular variables $t=P^2$, $Z=P'^2$ and $(Z-1)/t$, with $w(0)=1$. The center of the second form has eigenvalues $C-c_0,C+c_0$ in fixed Cartesian axes. Developing the radial frame by $T_s=nN$, $E_s=mN$, $N_s=-nT-mE$ gives $F_s=T$, starting at the origin with $T=(\cos u,\sin u,0)$, $E=(-\sin u,\cos u,0)$, $N=e_z$. Flatness of the Gauss–Weingarten connection gives its full angular equations, periodicity, and the complete isometric immersion on the simply connected disk. The true two-jet is
$$
(F,F_s,F_u,F_{ss},F_{su},F_{uu})
=(F,T,PE,nN,P'E+PmN,-PP'T+P^2kN).
$$

**Closed-completion status.** The complete motion of this disk has since been excluded at the diameter-scaled radius, independently of the receiver. Two diametrically opposite material labels begin less than $.616$ apart and end more than $2.84$ apart. Two real inward balls force $r>.32$, while the central curvature forces $r\le4/9$. The positive-reach short-chord bound therefore contradicts one common metric. The higher-resolution world enclosures of all sixteen radial-transport sectors remain available under run **47746445254**. The downstream price report stopped during its Arb-to-integer output conversion. The exclusion uses the successfully saved directed world enclosures and requires no further full-pair run. [Directed two-point certificate](https://github.com/Rogerhu12/math-research-public/commit/7a84045e)

## Directed meridional bounds

The radius is frozen at the exact $P=2.23$. The first interval is $0\le P\le .001$. In it $z=(Z-1)/t$ is the average of $c^2-C^2/(1-dt)^2$. The change of $c$ per unit $t$ is
$$
\frac{dc}{dt}=\frac{c(d-z+dtz)}{A(1+A)},\qquad A=\sqrt{(1-dt)(1+tz)} .
$$
The program closes an invariant box before taking the first step. For the remaining 35,664 cells it bounds the exact ODE through an invariant interval and an outward second-order Taylor step. For every angle,
$$
\|S\|\le Cw^3+cw .
$$
Indeed the oscillating matrix is $c\,\mathrm{diag}(\sqrt w,1/\sqrt w)\,U\,\mathrm{diag}(\sqrt w,1/\sqrt w)$ for a symmetric orthogonal matrix $U$. The actual certificate gives the following outward bounds.

| Quantity | Enclosure |
|---|---|
| Whole-disk $\|S\|$ | $<2.250021$ |
| Only sign change of $K$, in the $P$ coordinate | $2.10837499999<P<2.10843750001$ |
| Rim $s$ | $(1.4513734881,1.4513748183)$ |
| Rim $P'$ | $(1.9639818854,1.9639884066)$ |
| Rim $K$ | $(.1635316297,.1635378807)$ |
| Minimum rim $k$ | $(.0755319367,.0755351428)$ |
| Maximum rim $k$ | $(.7653974154,.7654006216)$ |

Every material direction around this rim has positive $II_{uu}/P^2$. This gives a full noncharacteristic initial circle for local analytic continuation into a prescribed analytic Fermi strip. No width sufficient to reach a closing cap follows from the local theorem.

## Physical data

The 512-angular, 129-radial field and the independent 128-angular, 65-radial field agree in all six physical jets within $4.48\times10^{-13}$ at shared nodes. Independently differentiating the three angular identities in the Fourier grid gives maximum errors $2.62,2.46,4.61$ times $10^{-12}$ respectively. The stored marked association is $F_\tau(s,u)=R_z(-\tau)F(s,u+\tau)$. Across the 512 true rim markers the full Euclidean Procrustes RMS at $\tau=\pi/4$ was $1.40018766235310$. With $r=.43$, a lower flat receiver of radius $.35$ at $H=-2$ and downward normal has sampled bare clearance $1.09882599039$ and all six signed cross clearances greater than $.284057$. The sampled inward-ball span is $4.07386002712$. These are numerical geometry measurements. The preceding ODE bounds are directed. The complete spatial enclosure and pair tests are separate computations.

[Physical development and directed radial source](../scripts/r940_build_the_large_positive_exit_polar_disk_and_bound_its_radial_field.py) · [Frozen input](../computations/r940-new-positive-exit-polar-donor-20261207.json). Run **47743566618**. Directed radial job **146380114163**, artifact **16026742909**, 1,647,752 bytes, SHA-256 **3c331f2cffa98e24f5adc866a5c1ce638470651d9a29ee1a1fad11c493cdf588**. Complete physical job **146380114453**, artifact **16027235643**, 8,386,917 bytes, SHA-256 **6b1f6480a344f08d13c365781b77e0f98ec27e252b1c0df7ec93e46e6a570e37**. The archive contains `actual-positive-exit-complete-disk.npz` and `actual-circle-0128.npz`. Their ordering is the displayed two-jet. The disk file also stores $P,P',s,c,w,K,u$, the normal, $E$ and the full two-by-two shape operator.

## Removing a neighborhood of the diagonal from a continuous sphere-pair test

Here is the near-pair argument used with this disk. Let $B=2.2501$, $R=.43$ and $\ell_*=.205$, so that $B\ell_*<\pi/2$ and $\cos(B\ell_*/2)>BR$. Its positive $P'$ makes every circular disk strictly geodesically convex at its rim. More explicitly, extend $P$ positively and increasingly to a complete warped plane. A minimizing geodesic between two disk points cannot leave the disk: at a positive radial maximum outside, $s''=PP'u'^2>0$ unless its velocity vanishes. An upper bound on the distance between two feet is consequently supplied by either the path through the pole or the shorter angular arc on the smaller circle joined to a radial segment.

Near distinct close feet a geodesic of length $\ell$ has ambient curvature at most $B$. Its displacement $D$ in the initial unit direction $T$ obeys $D\cdot T\ge\sin(B\ell)/B$, and $|N_q-N_p|\le2\sin(B\ell/2)$. A first positive-radius contact between an outward ball and an inward ball has center difference $D-t(N_p+N_q)$ of length $2t$ for some $t\le R$. If either foot is interior, stationarity at that foot and invertibility of $I\pm tS$ force this center difference to be normal to the immersed tangent plane. Taking the initial unit tangent to the geodesic from that foot then contradicts
$$
\frac{\sin(B\ell)}{B}>2R\sin(B\ell/2)\ge t\,|(N_p+N_q)\cdot T|\qquad(0<\ell\le\ell_*).
$$
For two boundary feet use the shorter physical rim arc, whose space curvature is $\sqrt{k^2+(P'/P)^2}<1.18$. Its normal derivative has norm at most $.79$. In fact, writing $x=\cos2u$, its squared norm is $c^2(1-x^2)+(Cw+(c/w)x)^2$, bounded above by $c^2+(Cw)^2+C^2/(1-w^{-2})<.62$ using the directed endpoint bounds. For arc length $\ell\le.205$ the chord satisfies $|D|^2\ge[2\sin(1.18\ell/2)/1.18]^2>.995\ell^2$. In the same arc parameter, integrate $\gamma'(u)\cdot(N_p-N(u))$ and the corresponding endpoint-$q$ expression. This gives $|D\cdot(N_p+N_q)|\le.79\ell^2$ and $|N_p-N_q|\le.79\ell$. Therefore
$
|D|^2-t^2|N_p-N_q|^2-2t|D\cdot(N_p+N_q)|
\ge(.995-.43^2\cdot.79^2-2\cdot.43\cdot.79)\ell^2>.19\ell^2 .
$
This directly proves both opposite-ball orders on the near rim. At a boundary foot the tangent of the moving center curve is $(I\pm tS)E$. The program therefore uses original tangent-plane stationarity only if the entire material cell is interior. For a pair of far cells both meeting the physical rim its accepted mechanisms are direct sphere separation or subsequent directed refinement.

For a compact immersed patch with all different feet already proved spatially distinct, a strict focal bound excludes any first contact approaching the diagonal. In local tangent coordinates the normalized squared-distance slack has limiting inferior at least $1-R^2B^2>0$: $D\cdot(N_p+N_q)=o(|D|^2)$ uniformly by $C^2$, and $|N_p-N_q|\le(B+o(1))|D|$. Compactness handles all other feet. A far-pair check at radius $R$ also covers smaller radii, since each signed ball grows by inclusion. At interior-interior first contact both normals must be parallel; both tangent spaces are perpendicular to the same nonzero center difference. These observations reduce the full interior problem to a finite directed world-coordinate test. They do not imply that the free closing annulus exists.
