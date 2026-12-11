# A yawed saddle sphere, exact Codazzi integrals and an obstruction at a sharp arrival angle

**Status.** The arrival-angle obstruction is proved for all four length families below. The four yawed physical inputs break the original vertical mirrors already at time zero. Their recovered numerical trials matched both boundary positions and failed the metric and reach tests. The changed, oblique-launch metric is a separate input.

## The physical sphere and common metric

On the raised placement of [R1879](R1879-a-raised-saddle-sphere-with-two-genuine-isometric-strips-and-all-hard-rolling-balls.md), rotate the upper saddle disk around the vertical axis by $\zeta_0+(\zeta_1-\zeta_0)(10t^3-15t^4+6t^5)$. Rotate the lower disk by the conjugate action under the original quarter-turn and horizontal reflection $J$. In the order arc, fair, dense and long, the yaw angle pairs in radians were $(.08,.34),(-.10,-.31),(.11,.39),(-.13,-.28)$. The disk remains intrinsically the same. Its center is the sole point of that patch with $K=-1/36$. At time zero its distinct signed principal curvatures are $1/8,-2/9$ up to simultaneous orientation. Their lines make a true nonzero angle with the old $xz,yz$ reflection planes. Neither old reflection preserves the upper physical disk at that instant. The sine modes in the free shape also allow asymmetry. A disk azimuth relabelling alone would leave its image fixed.

The hard union retains its unit reach. The disk reaches and belt reach are unchanged by these component motions. The disk height bound, the belt height bound, and hence the component gaps above two used in R1891 are independent of disk yaw. The initial diameter exceeds nine for every completion. Take an upper disk point on its positive principal axis at radius $R=6/5$ and its $J$-mate. Their vertical separation is $8.88$ and their horizontal squared separation is $2I_{1/8}(R)^2\ge 2R^2(15/16)=2.7$. Rotation about the common vertical axis preserves these distances. Thus any candidate needs $\tau=D_0/10>.9$.

Write the whole upper shoulder as $0\le s\le L(q)$ in arclength of geodesics launched normally from every belt label $q$. Prescribe $g=ds^2+r^2dq^2$, $r>0$. The outer speed is $v_0=4d/(2\pi)$, $d=6.54$, with $r(0)=v_0$, $r_s(0)=r_{ss}(0)=0$. Put $\gamma=R\psi'$, $\psi=q+\beta\sin(2q)/2$, $\theta=\arccos(L'/\gamma)$ and $p_R=1-R^2/36$. Matching the true disk boundary metric and its geodesic and Gaussian curvatures gives
$$
 r(L)=\gamma\sin\theta,\qquad
 r_s(L)=-\frac{\gamma}{R\sqrt{p_R}}-\theta',
 \qquad r_{ss}(L)=\frac{r(L)}{36p_R^2}.
$$
Indeed along the positively traversed disk rim the oriented geodesic curvature multiplied by boundary speed equals $\theta'+r_s$. Inward radial geodesics have $dr_{\rm disk}/ds=-1/\sqrt{p_R}$.

## The arrival angle already rules out the required tube

If a realization has reach at least $\tau$, each principal curvature has modulus at most $1/\tau$ and $K\ge-1/\tau^2$. Since $K=-r_{ss}/r$, $\mu=r_s/r$ satisfies $\mu'\le\tau^{-2}-\mu^2$, $\mu(0)=0$. Subtract the corresponding equality for $\tau^{-1}\tanh(s/\tau)$ and multiply by the positive integrating factor for the sum of the two solutions. This gives $\mu(L)<1/\tau<10/9$ at every arrival.

All four registered lengths have
$$
 L=L_{\max}+.13\tanh x_0-A[1+\arcsin(\nu\cos 2q)/\arcsin\nu],
 \qquad \nu=.99,\quad A\ge.68.
$$
Here $L'(0)=0$ and $L''(0)=4A\nu/(\arcsin(\nu)\sqrt{1-\nu^2})>12$ using $\arcsin(\nu)<11/7$ and $\sqrt{1-\nu^2}<.142$. The initial choices of $\beta$ are $0,.12,-.12,.04$, so $\gamma(0)\le1.344$. Therefore
$$
 \mu(L,0)=-1/(R\sqrt{p_R})+L''(0)/\gamma(0)^2
 > -1+12/1.344^2>5.
$$
This excludes every positive interior width with these two boundary conditions, independently of all the angle and time coefficients and of both numerical width extensions. The argument uses no symmetry of the free shoulder.

## A full longitudinal integration

For $T=F_s$, $V=F_q/r$, $N=V\times T$, denote the orthonormal entries of $II$ by $a,b,c$. The two Codazzi equations are the linear integral relations
$$
 (r^2 b)_s=r\,\partial_q a,\qquad (r c)_s=\partial_q b+r_s a.
$$
They follow by differentiating the two frame connections: $(T_s,V_s)=(aN,bN)$ and $(T_q,V_q)=(r_sV+rbN,-r_sT+rcN)$. Consequently, once $r$ and $a$ are given, $b,c$ follow from scalar integrals of known functions with the true outer traces. In the material rectangle $u=s/L(q)$ every displayed $\partial_q$ inside these integrals means $\partial_q|_u-uL'\partial_u/L$. One may impose both terminal traces by linear constraints on $a$. The native representation used 27 radial-angular columns and a positive ridge penalty; the actual trace errors were measured. No division by a principal curvature occurs on the flat belt sectors.

The remaining Gauss residual is $e=ac-b^2+r_{ss}/r$. Starting at the genuine outer frame, integrate in $s$ the skew-symmetric frame connection and $F_s=T$. The actual angular frame derivative differs from its formal connection by a transported rotation. Its initial value is zero, Codazzi cancels the normal entries of its curvature, and the remaining tangent-plane generator has operator norm $r|e|$. Orthogonal transport and one further position integration give
$$
 |F_q-rV|\le Z(s,q)=\int_0^s(s-v)r(v,q)|e(v,q)|\,dv .
$$
In particular the $ss$ Gram entry is exactly one, the mixed error in the unit basis is at most $Z/r$, and the angular relative error is at most $2Z/r+(Z/r)^2$. For development backward from the true oblique arrival one adds $(L-s)(|L'||b-b_*|+r\sqrt{(b-b_*)^2+(c-c_*)^2})$ to the analogous reversed integral when $a=a_*$ there. This is the angular frame mismatch along the moving rim, where the boundary derivative is $\partial_q|_s+L'\partial_s$. These estimates for exact continuous integrations do not replace the Gram entries measured from the actual blended numerical positions.

## Complete numerical returns

Run 48746200792 used an entire-width quintic Hermite interpolation of $\log r$. All four first-level reports encountered a nonfinite scalar before JSON serialization. The routine reached no successful scientific artifact write. The input identities, all failed jobs and both producers are retained in the ledger.

The repaired interpolation replaces the linear and quadratic edge terms by $h(y)=y/(1+4y^2)$ applied to their individual arguments, with half weight on the quadratic term. Its first two derivatives at zero are $1,0$ and $|h|\le1/4$. Thus the boundary jets are unchanged while the correction to the blended boundary logarithms is bounded by $3/8$ before adding the free spline. The new code differentiates that actual representation twice, samples a separate 100-point geometric progression down to $1-u=10^{-6}$, and saves controls before and after every pass.

All four repaired jobs completed in run 48747451671. Each made two fits at each of two levels using the original belt and disk data, with $5\times24\times25$ then $7\times32\times33$ time-angle-longitudinal nodes. The final independent audit used $13\times64\times65$. The exact hard port position differences returned zero. At the final controls all six edge-jet checks had absolute error below $6\cdot10^{-14}$. The two integrations disagreed in both pose and frame over their overlap.

| Word | Initial three maximum row errors, $ss,sq,qq$ | Initial radius | Initial maximum sampled curvature | Initial ordered tube ratio | Whole-time maximum row error | Width-only peak $\lvert K\rvert$ |
|---|---|---:|---:|---:|---:|---:|
| arc | 24.38, 14.68, 244.59 | 6.462 | 4795 | 270.4 | 595.4 | 402.9 |
| fair | 33.70, 12.18, 95.75 | 6.355 | 57389 | 484.3 | 389.4 | 659.1 |
| dense | 19.48, 28.79, 231.30 | 5.187 | 18752 | 384.2 | 720.7 | 385.4 |
| long | 33.73, 31.82, 238.94 | 6.396 | 79498 | 280.6 | 309.2 | 531.0 |

The initial quantities refer to the developed and blended free geometry in the same closed cloud as both hard disks and the belt. Every initial shape exceeded the radius target and had large angular Gram error and sampled tube violations. The last column is the Gaussian curvature of the proposed common metric and uses the separate edge refinement. The four whole-time ordered tube ratios ranged from $1689$ to $4576$. The ledger links the restoration of the exact original and repaired source, every input and artifact.
