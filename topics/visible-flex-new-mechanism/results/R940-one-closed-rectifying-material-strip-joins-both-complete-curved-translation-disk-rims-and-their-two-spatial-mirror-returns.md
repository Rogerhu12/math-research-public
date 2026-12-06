# One flat material annulus connects the complete right curved rim of the translation disk and its reflected rim

The upper disk, its reflection in $z=-1.015$ and the offset receiver have their original positions. The coupling described here retains the upper and lower oblique rims $x=3.27-Pf(y)$ on the original superellipse, over the *whole* intersection $|y|\le y_*$. It connects their positive endpoints to each other and connects their negative endpoints to each other. It supplies a full periodic cylindrical strip with a common metric and an open seam on each original rim. The remaining boundary components and the left end of the disk still require a completion.

For a closed unit-speed space curve write $T,N,B$ for an oriented orthonormal frame and use $T'=kN$, $B'=-kuN$. Here $k$ may be signed. On curved portions $u$ is the ratio of torsion to signed curvature. On a straight portion $B$ is constant and the value of $u$ is available to define coordinates. For $0\le s\le W$, set $\ell=w+s u(w)$. Wherever this degree-one circular change of coordinates is strictly increasing the immersion is
$$
X(s,\ell)=C(w)+s(B(w)+u(w)T(w)).
$$
The derivative of its ruling vector is $u'T$. Consequently $X_s=B$ and $X_\ell=T$ at fixed material coordinates, and the entire induced metric is $ds^2+d\ell^2$ in every phase. The full second derivative tuple in the order $ss,s\ell,\ell\ell$ is
$$
(k u^2N,-kuN,kN)/(1+s u').
$$
The absolute nonzero principal curvature is $|k|(1+u^2)/(1+s u')$. On a straight piece $X=C(0)+sB+\ell T$ in the corresponding local coordinates, including when $u'$ changes. Matching $T,B$ and vanishing $k$ on the curved side gives a true $C^2$ material interface even if the auxiliary foot map has a one-sided derivative jump. On the original planar hard arc one takes $u=0,B=L_\lambda$, so the rule gives the original complete straight sleeve, point by point and to second order. The corresponding reflected sleeve has $T_{\rm low}=-R_zT$, $N_{\rm low}=R_zN$, $B_{\rm low}=R_zB$. Length reversal at that reflection sends $u$ to $-u$ and $u'$ to $u'$.

**Free connector and curvature budget.** Prescribe a smooth spherical tangent curve $\mathcal T(v)$, arclength density $\sigma'=|\mathcal T'|$, and signed geodesic curvature $u$, with consistent choice of adapted normal. If its physical length density $d$ obeys
$$
d\ge(1+u^2)\sigma'/b+W|u'|,
$$
where primes now refer to $v$, then $1+s u_w>0$ with positive slack and the full strip has $|\kappa|\le b$. The displacement equals $\int\mathcal T d\,dv$. Both its length and each component of its position displacement are linear in additional nonnegative physical length density. Starting at the actual upper endpoint at height $z_0$, add two straight intervals of lengths $d_0,d_1$ with upper tangent $T_0$ and terminal tangent $-e_z$. For specified common half-connector length $H$, main arc length $L$, main vertical displacement $Z$, and $D=z_0+1.015$ the exact two equations give
$$
d_0=(H-L-D-Z)/(1+T_{0z}),\qquad d_1=D+Z+T_{0z}d_0.
$$
The endpoint therefore lies in the exact reflection plane. A terminal vertical piece makes $N,B$ horizontal and constant, permitting reflection to second order. Reflection in $y=0$ with reversed material orientation gives the second free connector. The circle period is twice the original curved-rim length plus $4H$, independent of phase. The exact induced metric follows from these spatial functions before discretization.

**First spatial family.** The tangent indicatrix started at the actual upper frame with its initial curve direction reversed. The ordinary spherical curvature used a quintic rise, constant plateau and symmetric fall to zero. Two parameters selected the phase-dependent indicatrix length and curvature amplitude to end at $-e_z$. The physical density used $b=.985$, the full $W|u'|$ allowance and a positive constant speed remainder after a smooth change of parameter. A final check measured the actual terminal orientation and mirror height before reflection. These boundary roots were traced numerically at the seven registered phases.

| Width $W$ | Fixed soft half-length $H$ | Initial sampled diameter | Maximum sampled absolute curvature |
|---:|---:|---:|---:|
| 1.12 | 7.04 | 10.884002403 | .982155 |
| .55 | 6.52 | 10.394149960 | .982155 |

Every sampled member of both families had positive straight lengths and positive material-coordinate speed. The largest sampled error in its computed Gram was below $1.41\,10^{-11}$. Each original disk and the receiver were tested in both source/target orders with the new band and in both normal signs. The largest excess, $1.407\,10^{-11}$, came from the band tested against itself. The initial diameter lower bounds already exceed the available budget from the previous $2.982138$ marked-displacement certificate. In fact the original positive principal curvature $.99$ at the central disk point places a necessary upper bound $10/.99$ on any acceptable initial diameter. Both concrete placements exceed it.

Run 47680846763, job 146181277288, took 153.033711840 seconds including import. Artifact 16000594382 contains 30,227,782 bytes, SHA-256 379d9b1cfe74998050d3a789281b308cdffd50893a2e871a25e5dc9ce123ae29. It retains the source foot and the actual material arclength of each point, its position, both derivatives and all three second derivatives, the complete normal field and both signed contact endpoints. [Evaluator](../scripts/r940_join_both_complete_spatial_rims_of_the_disk_and_its_reflection_by_a_closed_isometric_rectifying_strip_with_two_independent_soft_space_curves.py)
