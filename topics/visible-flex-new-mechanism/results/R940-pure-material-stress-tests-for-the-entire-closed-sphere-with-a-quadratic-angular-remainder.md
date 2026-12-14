# Pure material stress tests on the whole sphere with a quadratic angular remainder

Let $H$ be a smooth positive material metric on the unit round sphere $(S^2,\sigma)$ and write $H=e^{2w}A$ for its normalized round development $A=F^*\sigma$. Here choose the Hersch normalization
$$
                     \int F\,d\omega=0,\qquad d\omega=dA_\sigma/(4\pi).
$$
The sphere coordinates $n$ in this article are the fixed material inclusion $S^2\subset\mathbb R^3$. This choice of measure fixes $A$ uniquely. Indeed two conformal developments differ by a Möbius transformation and possibly a reflection. After orthogonal factors, a nontrivial axial Möbius factor moves the axial coordinate strictly in one direction away from the two poles, so it cannot preserve the zero mean of a measure of positive density. Smooth positive one-parameter data admit continuous normalized developments up to rotations; the metric $A$ and factor $w$ are independent of that choice.

Take the input at the initial time to satisfy $\|w(0)\|_\infty<\eta$. At a possible first crossing $\|w\|_\infty=\eta$ put
$$
 q=\tfrac12\operatorname{tr}_\sigma H,\qquad D_H=\sqrt{\det_\sigma H},
 \qquad T=H/q-\sigma,\qquad b=q(1-e^{-2w}),
 \qquad E_0=e^{2\eta}\int(q-D_H)\,d\omega.
$$
The quantity $E_0$ is quadratic in angular anisotropy: $q-D_H=(h_+-h_-)^2/[4(q+D_H)]$ for the eigenvalues $h_\pm$ of $H$. A complete cap extended by a prescribed round region is allowed, and the test also applies when no round open region is prescribed.

## Three material integrals control the first harmonics

Let $J_A=\sqrt{\det_\sigma A}$. With $C_0,C_1$ as in the [trial map estimate](./R940-finitely-many-measured-stresses-control-the-uniform-angular-error-on-the-entire-physical-cap.md), there is $O\in O(3)$ for which $W=F-On$ satisfies
$$
    \|W\|_2^2\le C_0^2 E_0,\qquad
    \|dW\|_2^2\le C_1^2 E_0 .
    \tag{1}
$$
In fact the excess round-coordinate energy of $F$ is exactly
$\int(\operatorname{tr}_\sigma A/2-J_A)\,d\omega
=\int e^{-2w}(q-D_H)\,d\omega\le E_0$. Its mean for the round measure is zero. The degree-zero, degree-one and higher-harmonic decomposition in the linked proof therefore applies directly with its constant vector $a=0$.

For every smooth symmetric $\sigma$-divergence-free tensor $Z$,
$$
 \boxed{\displaystyle
 \int Z:(A-\sigma)\,d\omega=
 \int \left(Z:dW^TdW-(\operatorname{tr}_\sigma Z)|W|^2\right)\,d\omega .}
 \tag{2}
$$
Indeed integration by parts in the mixed term gives $2\int(\operatorname{tr} Z)On\cdot W$ because $\nabla^2(On)=-On\,\sigma$. The unit-length constraint gives $2On\cdot W=-|W|^2$. Consequently these integrals have an error of order $E_0$ even if the pointwise metric is anisotropic to first order.

Set $S=(\sqrt3\,D_H/q)n$, viewed as three scalar material rows, and $c^0=\sqrt3\int n(D_H-1)\,d\omega$. The relation $J_A=D_H-(D_H/q)b$ and the two exact means $\int F=\int FJ_A=0$ give
$$
 \left|\langle b,S\rangle-c^0\right|
 \le \sqrt3 C_0\sqrt{E_0}
 \left(\|D_H-1\|_2+(e^{2\eta}-1)\|D_H\|_2\right)=:E_1.
 \tag{3}
$$
To see this, replace $On$ by $F-W$ in $\int On(J_A-1)$ and apply Cauchy–Schwarz. In particular the linear contribution of the material area density is retained as a measured three-vector.

## A finite, material-only sufficient condition

Use orthonormal round harmonics $Y_i$ and the [divergence-free stresses $Z_i$](./R940-the-exact-nonlinear-spherical-stress-equations-on-the-full-moving-physical-cap.md). For some $R\ge L\ge1$ set
$$
 \mathcal B=\big((Y_i+2Z_i^\circ:T)_{\ell_i\le R,\ \ell_i\ne1},\ S\big),
 \qquad m_i^0=\int Z_i:(H-\sigma)\,d\omega .
$$
Let $M=(M_m,M_s)$ have one row for each harmonic through $L$. With $Y$ the column of these low harmonics define
$$
 d_*=\lambda_{\max}\int(Y-M\mathcal B)(Y-M\mathcal B)^T\,d\omega,\qquad
 Z_v=2\sum_{j,i}v_j(M_m)_{ji}Z_i ,
$$
$$
 E_2=E_0\sup_{|v|=1}\left(C_1^2\|Z_v\|_{\infty,\mathrm{op}}
                 +C_0^2\|\operatorname{tr}_\sigma Z_v\|_\infty\right)
                   +\|M_s\|_{\mathrm{op}}E_1 .
$$
Use $B_*$ and $V_1,V_2$ from (1)–(3) of the [uniform cap estimate](./R940-finitely-many-measured-stresses-control-the-uniform-angular-error-on-the-entire-physical-cap.md), and $\nu=(L+1)(L+2)$. A sufficient test on the full parameter interval is
$$
 \boxed{\displaystyle
 |2M_m m^0+M_s c^0|+E_2+\min(V_1/\sqrt\nu,V_2/\nu)
       < (1-\sqrt{d_*})B_* .}
 \tag{4}
$$
Everything in (4) is computed from the prescribed material metric $H$. Indeed the true stress rows give $2\int Z_i:(H-A)$; (1)–(2) bound their difference from $2m_i^0$ after applying $M_m$, while (3) controls the three remaining rows. Approximation of $Y$ by $M\mathcal B$ pays at most $\sqrt{d_*}\|b\|_2$. At the first crossing the lower bound $\|b\|_2\ge B_*$ contradicts (4). The circular-mean and spectral tail estimates used here need no auxiliary round disk. Thus $\|w\|_\infty<\eta$. At $\eta=4.9\cdot10^{-7}$ the full angular relative metric discrepancy is below $0.981$ ppm. A physical cap additionally needs its seam and curvature estimates.

For input near a conformal multiple of $\sigma$ the finite row test has a particularly simple choice. Use the corresponding stress row for each $\ell\ne1$, with the Cartesian normalized harmonics $\sqrt3 n$ supplied by $S$. Then
$$
 d_*\le \tfrac34\|T\|_{\infty,\mathrm{HS}}^2+\|1-D_H/q\|_\infty^2 .
 \tag{5}
$$
For the first group, apply Bessel to $bT$ and the orthogonal trace-free tensors $Z_i^\circ$ whose squared norms are at most $3/16$. The factor $2$ in the rows accounts for $3/4$. For the second group, Bessel on the degree-one harmonics bounds the residual coefficient vector by $\|(1-D_H/q)b\|_2$. The two blocks occupy disjoint output entries. In (5) $b$ can be any scalar input of unit norm since $d_*$ is the norm squared of the residual row operator.

## Symmetry and arbitrary angular anisotropy

Suppose a finite group of material orthogonal symmetries preserves $H$. Its action on the normalized development changes $F$ only by an orthogonal map, by uniqueness of the zero-mean gauge. Thus $A,w,T,b$ are invariant in their respective tensor spaces. Work on the invariant harmonic subspace and set $C=\operatorname{cof}_\sigma(\sigma+T)$. The formal annihilator of all invariant stress rows is the invariant kernel of the elliptic adjoint of
$$
              \mathcal L u=C:(\nabla_\sigma^2u+u\sigma).
$$
This follows from the cofactor identity in the [finite inverse](./R940-a-finite-matrix-gives-a-certified-full-spectrum-stress-inverse-on-the-physical-cap.md); testing arbitrary functions is equivalent to testing their group averages. On the entire sphere the kernel of $\mathcal L$ is exactly $\{v\cdot n:v\in\mathbb R^3\}$. Extend $u$ as $|x|u(x/|x|)$ to $\mathbb R^3$. Its radial Hessian slots vanish and its tangential Hessian is $|x|^{-1}(\nabla^2u+u\sigma)$. Extend the coefficient by the identity in the radial direction. Uniform ellipticity holds, and the homogeneous solution belongs to $W^{2,2}_{\rm loc}$ even at zero. The linearity theorem therefore applies. [Han, Nadirashvili and Yuan, Theorem 1.1](https://arxiv.org/abs/math/0201241)

On invariant Sobolev spaces the index of $\mathcal L:H^2\to L^2$ is zero: the smooth equivariant elliptic homotopy from $C$ to the identity stays Fredholm there (apply an equivariant parametrix by group averaging), and $\Delta_\sigma+2$ is self-adjoint. Hence the dimension of the invariant adjoint kernel is exactly the dimension of the fixed vector space of the group. With no fixed vector, the invariant stress rows alone have dense span; omit $S,c^0,E_1$ entirely. For example this applies to three coordinate reflections or to central inversion. One may then make $d_*$ arbitrarily small at any finite $L$, at arbitrary positive angular distortion, as in the finite inverse. With two distinct vertical coordinate mirrors the annihilator has dimension one; an added row detects it precisely when it has nonzero pairing with a spanning adjoint solution. The sufficiency of (4), including its explicit near-round choice (5), does not require this pairing to be assumed.

These results isolate the first-order material quantities that an actual change of radius must reduce. They impose a quadratic price for replacing true spherical stresses by material ones and retain a separate curvature-dependent remainder for high harmonics. They supply neither measured smallness of (4) on the complete thick sphere nor a uniform radius correction that attains it.
