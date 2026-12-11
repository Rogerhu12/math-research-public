# A raised folded polar disk and a closed-latitude equation for its stationary shoulder

**Status.** Proved for the hard geometry and the continuum latitude equation. The frozen four-turn belt admits two raised, intrinsically Euclidean polar disks of radius $2$. All points in either disk lie more than $2$ from the other two hard pieces. There is a spatially $C^2$ closed movie through these exact patches, with initial diameter below $9.84$, full Euclidean material discrepancy above $2.07$ and a genuinely different image in the macroscopic phase interval. Its free shoulders still require an angle-independent metric and quantitative reach on the same surface. The original two numerical fits below concern these free shoulders.

Use the actual inclination, belt coordinates, extended width $w_*=1.043$ and four-turn formulas from [the thick stationary reference](R1931-a-fixed-four-turn-belt-with-a-macroscopic-quarter-material-slide.md). Write $k=15/17$, $h=8/17$, $d=6.12$, $c=17/\sqrt{514}$, $s_b=15/\sqrt{514}$, $B=\arccos(h/\sqrt2)$, $S=B+.0001$, $0\le m_0\le.0001$. The signed quarter turn is $J(x,y,z)=(-y,x,-z)$. The diametrically opposite pairs on the belt retain the horizontal radii $A\pm kw$, where $w=1.04$, $A-kw>2.38$, $A+kw>4.2$, and the opposite height shifts $\pm Z_b$, $.49<Z_b<.51$.

## The physical disk

Let $\alpha=\pi/3$, $a=.28$, $\sigma=.98$, $D=.01$. Smooth the odd angle
$$
 \theta_0(v)=\operatorname{sgn}(v)\min\{\alpha,\sigma (|v|-a)_+\}
$$
by an even nonnegative unit-mass kernel, the dilation by $D$ of $35(1-t^2)^3/32$ on $[-1,1]$ and zero outside. The resulting odd $\theta$ has $0\le\theta'\le.98$, $|\theta-\theta_0|<.01$, $|\theta|\le\pi/3$ and vanishes for $|v|\le.27$. In material Cartesian coordinates $x^2+v^2\le4$ put
$$
 Y(v)=\int_0^v\cos\theta(t)\,dt,\qquad Z(v)=\int_0^v\sin\theta(t)\,dt,\qquad
 P(x,v)=(x,Y(v),4.30-Z(v)).
$$
Here $Y$ is odd and $Z$ is even. The material metric is exactly $dx^2+dv^2$. With outward normal $N=(0,\sin\theta,\cos\theta)$ the principal curvatures in absolute value are $0,\theta'$. Since $Y'\ge1/2$, the entire disk is an embedded graph. It contains an open flat collar around the radius-$.24$ circle. Beyond the flat strip its developed material circles are genuinely nonplanar. The lower disk is its image under $J$.

At $v\ge0$, integrating $\sin\theta_0$ through the three intervals gives
$$
 0\le Z(v)\le {1-\cos\alpha\over .98}
          +(v-.28-\alpha/.98)_+\sin\alpha+.01v <1.11\quad(0\le v\le2).
$$
Thus every upper point has $z>3.19$. The maximum absolute world height on the belt is at most $hw_*+Z_b<1.01$. On a turn the signed height, after substituting $v=\pm ku+Y/c$ in its orthonormal frame, has derivative in $u$ of one sign, proportional to $h-\sqrt2\cos\phi$ with $|\phi|\le B$. Its endpoint values are on the adjacent planes. Hence every mixed disk–belt chord is longer than $2.18$, and opposite disks are still farther apart. The low-height chord contradiction for the protected $1.25$ prefix in [the low roof](R1947-a-folded-euclidean-disk-of-radius-two-point-three-in-the-thick-stationary-shell.md) does not apply to this input.

Each complete folded disk, including its edge, has closed-set reach at least $1/.98$. Indeed the straight intrinsic segment between any two of its material points stays in the disk. Along that segment its spatial tangent has the form $(u,v_1\cos\theta,-v_1\sin\theta)$ with $u^2+v_1^2=1$ and monotone material $v$. Its curvature is at most $.98$ and its total turning is at most $2\pi/3$. With distances scaled by $.98$, let $l$ be length, $\omega<\pi$ total turning, $d'$ spatial chord. Projection on the tangent at halfway cumulative turning gives
$$
 d'\ge2\sin(\omega/2)+(l-\omega)\cos(\omega/2).
$$
On each half, the cosine of angle to the middle tangent is at least the cosine of the remaining cumulative turning; turning speed is at most one. This proves the bound also when curvature vanishes on intervals. If $l\ge\pi$ the right side is at least $2$ by differentiation in $\omega$. Consequently $d'<2$ implies $l<\pi$. Integrating tangent inner products, which are at least $\cos|s-t|$ on this interval, now gives $d'\ge2\sin(l/2)$. The reach characterization by intrinsic distortion applies also to this closed disk with boundary. [Boissonnat, Lieutier and Wintraecken, Theorem 1](https://link.springer.com/article/10.1007/s41468-019-00029-8)

A smooth shoulder between the two true rims exists as a radial graph. The upper belt rim is a positive, single-valued horizontal azimuth graph, and its true $+Y$ extension increases elevation for each fixed azimuth. For a panel the horizontal azimuth derivative is positive since $A-|k|w_*>2.38$; on a turn use the oriented horizontal coordinates $p=(e-f)/\sqrt2$ and $l=(e+f)/\sqrt2$. The two position components are $P_0+a(u)>3.3$ and $b_h=\sqrt2 s_b v+chm$ with $|b_h|<2.69$ (allow signs of $s_b$ and $k$). Their $X$ derivatives are $-c\sin\phi$ and $c^2h\cos\phi+\sqrt2 s_b^2>.70$, since $\cos\phi\ge h/\sqrt2$. Thus the oriented horizontal determinant exceeds $3.3\cdot.70-2.69\cdot.751>0$. The upper disk outer rim also has positive azimuth derivative since $Y'(v)>0$ and $vY(v)>0$ for $v\ne0$. Its inward radius direction increases elevation; this follows either from the two planar derivatives or from $P\cdot N>1.59$. The disk rim is strictly higher in elevation at each azimuth: its tangent of elevation is $>3.19/2$, whereas on the belt its absolute value is $<1.01/2.38$. Use short true collars on each side. On the intervening compact angular cylinder extend the two positive elevation derivatives with a positive smooth density having integral equal to the gap. Such a density follows by narrow boundary cutoffs and a positive constant times a fixed interior bump, with the constant depending smoothly on angle. Interpolate the logarithm of the actual spherical radius below $\log4.92$ using the same collars and an interior constant, with partitions taking convex combinations. Both hard radius bounds have strict margins: the belt inward centers have norm $<3.92$, and the disk satisfies $|P|\le\sqrt{4+4.30^2}<4.75$. The upper and lower interpolation annuli are disjoint on the sphere of directions since the actual intervening belt is a radial graph and each shoulder uses its own complementary side. Reflection by $J$ supplies the other shoulder. Smoothness can always be taken only as high as the given physical patches; it exceeds spatial $C^2$.

Use the material polar angle on the folded disk and the constant-speed $X$ angle on the belt. On the intervening annulus extend these two boundary charts smoothly. The quarter material slide and compensating axial rotation of the entire central annulus retain pointwise the two round collars at $.24$. The fixed pole separation is now $8.60$. The four belt marks and the two unchanged axial pole marks give the same $>2.07$ bound for any orthogonal transformation and translation as in the stationary reference. Arbitrarily small distinct spatial-$C^2$ curvature markers strictly inside the receivers force genuine image separation at a phase in the same interval. The marked images have positive reach by compact spatial-$C^2$ continuity and embedding; no quantitative whole-shoulder value follows here. To avoid any dependence on the finite smoothness of the angular convolution, use four distinct Hölder exponents strictly below one: on all other compact pieces the mean curvature is locally Lipschitz, and the marked centers alone exhibit the respective exponents.

## An exact closed-curve clock with two remaining equations

Let $F(u,q)$ be a smooth immersed trial annulus in any preliminary periodic chart with $q\in\mathbb R/(2\pi\mathbb Z)$. Write
$$
 v=|F_q|,\quad T=F_q/v,\quad L={1\over2\pi}\int_0^{2\pi}v\,dq,\quad
 Q={1\over L}\int_0^q v\,dq,\quad
 e=F_u\cdot T,\quad W=F_u-eT,\quad m=e-LQ_u.
$$
The derivative at fixed $Q$ is $F_u-LQ_uT=W+mT$, while $F_Q=LT$. The metric entries in materials $(u,Q)$ are therefore
$$
 (g_{uu},g_{uQ},g_{QQ})=(|W|^2+m^2,Lm,L^2).
$$
Let $\kappa=T_q/v$ be the spatial curvature **vector** of the latitude. Since $v_u=e_q-v\kappa\cdot W$, differentiation at fixed preliminary $q$ gives
$$
 m_q=v(\kappa\cdot W+L'/L).
$$
There is no division by its curvature on any flat panel or other straight arc. Thus independence of all three entries from $Q$ is exactly equivalent to constancy of $|W|^2$ and of $\kappa\cdot W$ on each latitude. In the latter condition the constant equals $-L'/L$ by integration. Adding an arbitrary smooth function of $u$ to the clock only changes the angle-independent part of $m$. On the hard mouth collars, arclength from the chosen common symmetry meridian recovers the original belt or developed disk angle identically, including the radial variation of those clocks. At an arbitrary numerical trial, let $m_0=\langle m\rangle_Q$, $B^2=\langle|W|^2+(m-m_0)^2\rangle_Q$, where brackets denote normalized angular mean. Relative to the positive angle-independent comparison metric with entries $(B^2+m_0^2,Lm_0,L^2)$, the two whitened defects are $(|W|^2+(m-m_0)^2)/B^2-1$ and $(m-m_0)/B$; the third is identically zero in the exact clock.

## Original physical readbacks

Run 48774044040 used the two separate parameter words below. Each word starts from the genuine raised mouths. The real radial and angular parameters of the preliminary shoulder are deformed on tensor-product splines and real Fourier modes. The radius is measured from the same origin on all pieces. The corrected angle is recomputed from each actual latitude length. Quadrature and finite differencing of an independently inverted, positive angular clock additionally test the actual three Cartesian dot products at 25 locations. Those readbacks can have a nonzero third defect even though the analytical clock enforces that row exactly. The frozen executable and its matched library versions are contained in the tracked workflow [raised folded clock](../../../.github/workflows/larger-6b811939-raised-folded-disk-and-latitude-clock.yml). Its reconstruction step extracts the upstream functions from the named immutable revisions, verifies the source bytes, and writes the literal 10,891-byte file $\mathtt{raised\_clock.py}$ before execution.

| Parameter word and job | Iterations in the two stages | Maximum true collar jet discrepancy | Independent three-row readback, final stage | Fine curvature maximum, final stage | Fine support minimum, final stage |
| --- | ---: | ---: | --- | ---: | ---: |
| broad, 149945204676 | 70 and 70 | $3.13\cdot10^{-13}$ | $.24551,\ .23935,\ .09563$ | $50.97$ | $-2.0463$ |
| resolved, 149945205003 | 85 and 85 | $7.11\cdot10^{-13}$ | $.49333,\ .16422,\ .03740$ | $56.07$ | $-1.3796$ |

Both words exhausted both original iteration limits. The first stages already returned independent three-row maxima of $.31025$ and $.35594$. In the last stages the near-interface and micro-angular fine-grid formula gave meridional/mixed defects above $3.15/.464$ and $3.11/.357$, respectively. In each case the finite arc-length clock stayed locally monotone on the audit grid. Neither fit supplied a complete target. The controls also lost the positive support present in the initial seed, whose two fine-grid curvature maxima were already above $13.52$.

| Job | Output | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| 149945204676 | raised-clock.json | 1451 | 2aa7085ec8b2a04020b04332f27050b9886b0ea9bc25447b52ba51aadfd62ff0 |
| 149945204676 | raised-clock.npz | 1783 | 8b612fa586ec11eaf9db8cd62c3c1cd9ef93e7f97ad7c9d13bc941896636e1a9 |
| 149945205003 | raised-clock.json | 1455 | 557fa710fd5de1d6369f96dc47aae3ec1f6b59e4fb6928adf5927259fc0f45c8 |
| 149945205003 | raised-clock.npz | 3643 | 2ab0a3927b3e9b1e2ef629f77332c65f9e2d024ae1167a4394c241a071e5ff86 |
