# R1557. A full-disk finite rotation field satisfying the radial component of closure on the actual S4 hard movie

**Status: proved within the stated scope.** Put $t=h-3/16$, $0\le t\le11/16$. Use the actual R1524 ruled annulus with the R1537 oblique cut and its original material labels. In the canonical world frame of that construction there is a smooth family $Q_t:S^2\to SO(3)$, $Q_0=I$, which agrees on the hard annulus and its two rim germs with the genuine tangent-frame rotation. On the **entire** initial sphere of directions it satisfies
$$
T_t=\sum_{i=1}^2 e_i\cdot\Omega_i=0,\qquad
[\,\Omega_i\,]_\times=Q_t^T\partial_{e_i}Q_t .
$$
Here $e_1,e_2$ are a positive orthonormal frame of the unit sphere at $\omega$; the trace is independent of their choice. The half-angle quaternion coordinate of every genuine hard rotation is positive and exceeds $.90958708$. The construction of the exterior fields uses explicit one-dimensional integrals and local derivatives. For any fixed star-shaped initial disk with reciprocal radius $u$, the remaining two closure components are $\Omega_i\cdot(\omega+\nabla_S\log u)=0$. Realizing them at every time for the **same** $u$, with the physical tube and metric bounds, remains open.

## 1. One actual frame chart on the full hard input

Let $D_h(q)=[T_h,H_h,B_h]$ denote the unaligned Frenet frame. The quarter matrix is $J_h=D_h(\pi/2)\operatorname{diag}(1,1,-1)$. Its eigenvalues are $-1,i,-i$. Define the unit $-1$ eigenvector $e$ by $e\cdot e_z>0$, let $e_x^*$ be the unit projection of the initial $T(0)=e_x$ onto $e^\perp$, and use the world gauge $g_h$ with rows $e_x^*,e\times e_x^*,e$. This is the canonical gauge in the physical oblique-waist source. The genuine rotation from the initial hard tangent plane and its consistently oriented normal is
$$
 Q_t(q)=(g_hD_h(q))(g_{3/16}D_{3/16}(q))^T .
$$
It sends the actual ruling derivative $B_0$ and the angular derivative $T_0-s\tau H_0$ into the corresponding moving derivatives. In particular it is independent of $s$. The conjugates $g_hJ_hg_h^T$ have the same signed quarter action on the fixed horizontal plane by continuity. A quarter shift conjugates $Q_t$ by that fixed improper orthogonal matrix; the frame's ruling sign cancels between the two times. The trace and rotation angle are unchanged, so one quarter covers every hard material point. Differentiation in the original Frenet frame gives $Q_t^T\partial_q Q_t=[(\kappa_h-\kappa_0)B_0]_\times$ with $B_0$ in the initial canonical frame. The zero derivative in the ruling direction explains the rank-one bound at the actual rim.

Use R1524's simple-root derivative $>1/25$ and R1534's interval midpoint spin/position propagation. At the actual endpoint, $(I+J_h^2)/2$ projects onto the distinguished axis. Its image of $e_z$ has norm $\sqrt{(1+(J_h^2e_z)_z)/2}$; division gives the axis with positive third component. For $e=(x,y,z)$ and $a=\sqrt{1-x^2}$, the other two rows of $g_h$ are $(a,-xy/a,-xz/a)$ and $(0,z/a,-y/a)$.

The directed input uses 16384 quarter ODE steps at each of 89 true time nodes $h=i/256$ for even $48\le i\le224$. Each node covers a time half-cell $1/256$. There are 129 angular nodes on a quarter, each with angular half-cell $\pi/512$. The root residual bounds the position of the true simple root inside its old tube. R1534 bounds the continuous spin-axis speed by $ML/\sqrt2$, with $M=4.73$, $L=\pi/2$. The signed axis chosen at the node remains the positive-third-component axis throughout its half-cell. The directed lower bounds are $.451601$ on that component and $.521252$ on the transverse projection length. The time-inflated gauge is used on the entire cell. For each of the three initial/moving frame-column differences, augment its interval-node Euclidean norm by $ML/256+14\pi/512$, using a Frenet angular speed at most seven on each side and the moving time variation $ML$. Square the resulting nonnegative upper endpoints and sum to enclose $\|Q_t-I\|_F^2$. The scalar half-angle satisfies
$$
 q_0^2=1-\|Q_t-I\|_F^2/8,\qquad q_0(0)=1 .
$$
All four time blocks give respectively $q_0>.9783848,.9616737,.9391488,.90958708$, hence the Gibbs vector $z=q_{\rm vec}/q_0$ has norm $<.45681535$ on the whole hard input. Continuity fixes the positive quaternion choice. The chart also extends over a fixed small open spatial neighborhood of each rim since the hard frame is independent of the ruling. R1534 identifies the two complementary direction disks; the north disk is bounded in stereographic polar coordinates by a smooth positive radius $R(\theta)$. The south can use its reflected copy.

## 2. The scalar component and its relative inverse

On one such disk an initial star map reads $F_0(\omega)=\omega/u(\omega)$ with $u>0$. In a positive orthonormal sphere frame, expansion of $u\,Q^Td(QdF_0)(e_1,e_2)$ gives
$$
  \big(Tv_1-\Omega_1\cdot(\omega+v),\
       Tv_2-\Omega_2\cdot(\omega+v),\ T\big),
  \qquad v=\nabla_S\log u .
$$
At a point one may take a geodesic frame in this identity. It also follows from cancellation of the exterior derivative of $dF_0$ in any frame. The true hard $QdF_0$ equals $dF_h$, so $T=0$ on its true ruled open germ. The general rotation-based closing equation and the quaternion differential have earlier forms in the sister R935 and R940B results. The application here solves this particular scalar component with the whole actual S4 rim prescribed.

Write $z=Y+w\omega$ with tangent $Y$ and $Jv=\omega\times v$. The right angular velocity is $2(\partial_i z-z\times\partial_i z)/(1+|z|^2)$. The trace of the first term is $\operatorname{div}Y+2w$. The trace of the cross term is $-(JY)\cdot\nabla w-w\operatorname{curl}Y$, using $\operatorname{curl}Y=\langle\nabla_{e_1}Y,e_2\rangle-\langle\nabla_{e_2}Y,e_1\rangle$. Consequently $T=0$ is equivalent to
$$
 L_wY+2w=0,\qquad L_wY=\operatorname{div}Y+w\operatorname{curl}Y+(JY)\cdot\nabla w .
$$
For fixed $w$ set $V=Y-wJY$ and
$$
 \beta=-d\log(1+w^2)-2(J\nabla\arctan w)^\flat,\qquad D_\beta=d+\beta\wedge .
$$
Direct differentiation gives $L_wY=\operatorname{div}V+\beta(V)$, or $(L_wY)dA=D_\beta(\iota_VdA)$. Moreover $D_\beta^2 b=b\,d\beta$ for scalars $b$, and $d\beta=-2\Delta_S(\arctan w)\,dA$ with $\Delta_S=\operatorname{div}\nabla$.

Extend the true $Y,w$ smoothly in a fixed exterior rim collar from the continued hard ruled field, then cut them off farther inside the disk. Denote this first tangent extension by $Y^0$. Both fields and all their spatial derivatives are $O(t)$ since the true initial rotation is the identity. Choose two disjoint round interior annuli in the north stereographic plane at radii strictly below $\min R(\theta)$, away from the rim cutoff. On the second one prescribe $w=\tan(t\psi)$ throughout a smaller closed annulus, with $\Delta_S\psi$ bounded away from zero there. For example use a small positive multiple of $1-\omega_z$ in an annulus in $\omega_z>0$, with a smooth extension away from it. Take the multiple small enough to use the ordinary arctangent branch throughout the time range. On the first annulus add $c_t(\theta)\eta(r)$ to $w$ for a smooth nonnegative interior bump $\eta$ with positive radial area integral. Choose $c_t(\theta)$ by the one linear scalar condition
$$
 \int_0^{R(\theta)}(\operatorname{div}Y^0+2w)\,\mu(r)r\,dr=0,
 \qquad \mu(r)=4/(1+r^2)^2 .
$$
The denominator is the constant $2\int\eta(r)\mu(r)r\,dr>0$. The correction is smooth, periodic and $O(t)$; it vanishes near both the pole and the prescribed collar. The second annulus retains $d\beta=-2t\Delta_S\psi\,dA$.

Now $f=-(L_wY^0+2w)$ vanishes on a uniform neighborhood of the boundary, and $\beta=O(t)$. Define
$$
 B(r,\theta)=\int_0^r\beta(\partial_s)\,ds,\qquad
 M(\theta)=\int_0^{R(\theta)}e^B f\,\mu(s)s\,ds .
$$
The prescribed radial mean, $e^B=1+O(t)$, and the two products $w\operatorname{curl}Y^0,(JY^0)\cdot\nabla w=O(t^2)$ give $M=O(t^2)$ with every fixed number of angular derivatives. All data are jointly smooth in $(t,\theta)$, so $M=t^2\widehat M$ with smooth $\widehat M$ up to the initial time. Choose a smooth radial cutoff $\chi$ increasing from zero to one whose derivative is supported strictly inside the smaller second annulus. Put
$$
 A=e^{-B}\left[\int_0^r e^B f\,\mu(s)s\,ds-\chi(r)M(\theta)\right],
 \qquad \alpha_1=A\,d\theta .
$$
This form vanishes on a fixed neighborhood of the true boundary. It is smooth at the pole. Indeed $B(x)=\int_0^1\beta_{\lambda x}(x)d\lambda$ is smooth in the Cartesian stereographic coordinates $x=(r\cos\theta,r\sin\theta)$. Near zero the quotient $A/r^2$ is a smooth integral after the substitution $s=\lambda r$, and $r^2d\theta=-x_2dx_1+x_1dx_2$. Direct differentiation gives
$$
 D_\beta\alpha_1=f\,dA-\chi'e^{-B}M\,dr\wedge d\theta .
$$
On the support of $\chi'$ define $b$ as the ratio of the remaining two-form $\chi'e^{-B}M\,dr\wedge d\theta$ to $d\beta$. Extend it by zero off this annulus. The denominator is $-2t\Delta_S\psi\,\mu(r)r\,dr\wedge d\theta$ there, so the factor $t^2$ in $M$ makes $b$ a jointly smooth $O(t)$ function with $b_0=0$. This removes any division problem at the starting time. Then $\alpha=\alpha_1+D_\beta b$ is compactly supported inside the disk, is $O(t)$, and satisfies $D_\beta\alpha=f\,dA$ exactly. Recover $V$ from $\iota_VdA=\alpha$ and set
$$
 Y=Y^0+\frac{V+wJV}{1+w^2}.
$$
The resulting field satisfies $L_wY+2w=0$. It retains the complete true rotation germ, and the inverse Cayley map of $Y+w\omega$ supplies a smooth $SO(3)$ field with initial value $I$. The southern disk is obtained by fixed quarter conjugation with the corresponding change of the sphere direction. Under an improper orthogonal map the trace changes sign, preserving its zero. Gluing to the unchanged hard field proves the assertion and strong spatial-$C^2$ continuity. The result applies on the actual star initial surface of R1537 by its radial projection. Its previously chosen moving disk interiors and sleeves outside the original hard rims do not enter this relative extension.

The other two components require a common normal direction $\omega+v$ for the finite rotation derivatives at every time. Where two independent tangent components determine $v$, the resulting one-form must be $d\log u$ for the same positive initial function. On the actual ruled hard band the derivative has rank at most one, so this inversion is unavailable there. No closed displacement, quantitative whole-body reach of a developed solution or full Gram estimate follows from the single trace equation alone.

## Original directed input

Source 181b98199abeed92e6a2987b6f1cd96408a1efa1, 3201 bytes, with its exact R1524/R1534/R1553 parents. Original run 48484642991, trigger 38aaa912160a9d4a427c8b9b1813c10de8e1ebd2, workflow 88b5d6d48552e8db7161df9558edd1fec24dacd7. Jobs 148940385253, 148940385254, 148940385276 and 148940384928 cover even indices 48--90, 92--134, 136--178 and 180--224. The four compact original records and archive digests are in b54c04cb2a1dc1790e48ed5261bb7335695dd1eb, 6105 bytes. The last actual pull was 06:06:22.303247142 UTC at c0f50c9d24b7ce6895164ee20c8c9b8f3fe213da with unchanged governing documents.
