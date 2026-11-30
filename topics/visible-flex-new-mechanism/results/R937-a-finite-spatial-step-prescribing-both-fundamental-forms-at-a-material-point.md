# A finite spatial step prescribing the two fundamental forms at a material point

Let $X$ be the $C^2$ immersion of an open material coordinate patch into $\mathbb R^3$. Fix a point $x_0$, write $x=X(x_0)$, and let $U=[X_1,X_2]$, $h=U^\top U$, $n=(X_1\times X_2)/\sqrt{\det h}$ and $b_{ij}=n\cdot X_{ij}$ there. For the application $g_0$ is the actual frozen metric at this material point. In raw coordinates it is $J^{-\top}g_{\rm marked}J^{-1}$, where $J$ differentiates the actual map from the marked coordinates to the raw coordinates. For $0<\lambda\le1$ prescribe $T=(1-\lambda)h+\lambda g_0$. The argument works for any positive definite prescribed $T$.

## Finite first derivatives

The ambient affine field
$$
 N(y)=n+L(y-x),\qquad L=-Uh^{-1}b h^{-1}U^\top
$$
has $Ln=0$, $LU=-Uh^{-1}b$. It uses only the original two derivatives at the anchor. Thus $Y=X+f\,N(X)$ is $C^2$ whenever $f$ is $C^2$, including on either side of a material interface across which $X$ itself is $C^2$.

Set $z=f(x_0)$, $w=df(x_0)$ as a column, $S=h^{-1}b$, $B=I-zS$, and $D(z)=T-h+2zb-z^2 b h^{-1}b$. Direct differentiation gives
$$
 dY=UB+nw^\top,\qquad (dY)^\top dY=B^\top hB+ww^\top.
$$
Consequently this step realizes $T$ precisely when a real $z$ satisfies $\det D(z)=0,\ D(z)\succeq0$. For such a root $w$ ranges over the two square roots of the rank-one matrix $D$, or $w=0$ if $D=0$. The determinant is a polynomial of degree at most four. If it vanishes identically the positive semidefinite condition must still be checked at each selected height. A bound on physical displacement can be imposed by restricting $z$ before choosing its roots. Either sign generally produces a different spatial surface.

## Second derivatives and curvature

Let $n_Y$ be the oriented normal formed by the two columns of $dY$. Its component along $n$ is
$$
 n_Y\cdot n=\det(B)\sqrt{\det h/\det T}.
$$
This follows by dotting the cross product with $n$. For a root with $\det B\ne0$, an arbitrary symmetric second fundamental form $b_*$ is attained at the same point by taking
$$
 f_{ij}=\frac{(b_*)_{ij}
   -n_Y\cdot[(I+zL)X_{ij}+w_iLX_j+w_jLX_i]}{n_Y\cdot n}.
$$
The identity is exact for the whole finite step. If $\det B=0$, the Hessian of $f$ makes zero contribution to these three normal components, which must then be checked directly.

In particular define $C=h^{-1/2}(h^{1/2}Th^{1/2})^{1/2}h^{-1/2}$, so $C^\top hC=T$. Taking $b_*=C^\top bC$ preserves both signed principal curvatures at the anchor. To impose a cap $K>0$, diagonalize $h^{-1/2}b h^{-1/2}$, clip each eigenvalue into $[-K,K]$, conjugate back by $h^{1/2}$ to form $b_{\rm cap}$, and take $C^\top b_{\rm cap}C$. This supplies a curvature choice even where the old form exceeded the cap.

## A finite construction when the prescribed normal derivative has no root

The local construction can also choose the derivative of its ambient affine field. Write $P_T=Uh^{-1}U^\top$, select any finite $\gamma\ne0$, and use $L=-\gamma P_T$ with the same value $N(x)=n$. Let $\beta>0$ be the square root of the smaller eigenvalue of $h^{-1/2}Th^{-1/2}$. Then
$$
 z=(1-\beta)/\gamma,\qquad T-\beta^2h=ww^\top\succeq0
$$
has rank at most one, including in the equal-eigenvalue case. Now $dY=\beta U+nw^\top$, giving $T$ exactly and $n_Y\cdot n=\beta^2\sqrt{\det h/\det T}>0$. The same Hessian formula realizes every symmetric $b_*$. Thus every positive definite target with any specified second form has a finite local solution in this enlarged affine family. Both signs of $\gamma$ and of $w$ are available. Choosing $|\gamma|$ large reduces the displacement $|z|$ at the anchor but can increase derivatives away from it. A bound on any entire support must be counted independently.

## Spatial realization on the annulus

Choose a compactly supported $C^2$ cutoff equal to one through two derivatives at the anchor and supported inside the open free material region. Multiplying it by the quadratic polynomial with the six prescribed coefficients realizes the jet. On the angular circle the linear angular increment can instead be $\sin(\phi-\phi_0)$, its quadratic half $1-\cos(\phi-\phi_0)$, and the cross term $(t-t_0)\sin(\phi-\phi_0)$. All share the same prescribed two derivatives. Repeating on disjoint supports realizes a finite set of anchors simultaneously, while retaining the complete original hard collars and their traces. A positive determinant at an anchor gives local regularity in some neighborhood there by continuity. Between anchors actual curvature and self-distance must still be controlled. Multiplying the finished finite field by a line-search scale generally changes both attained forms and requires reading them again.

For R937, an accepted physical field changes the actual surface, with its prescribed hard material and fixed eight-angle metric retained. The five material grids, signed contact and curvature tests, full swept-shell observations and remaining continuous obligations retain their original meanings. Pointwise targeting alone supplies no bound for the global relative Gram error, reach, or macroscopic displacement.
