# A complete radial filling with the true larger waist, a nonround polar disk, and strict centered support on the whole sphere

Fix $r=.339$, $S=.94$, $h=.47$ and $1.43\le H\le1.50$. Retain both true larger shoulders through radial arclength $.30$ and both reflected true nonround disks through a cut $0<\alpha\le .46$. There is a closed embedded $C^2$ radial sphere that contains these complete hard pieces, agrees with their jets along both seams, has diameter $D<3.39=10r$, and satisfies $X\cdot N>r$ at every point for the outward unit normal. The quarter-phase displacement of the retained material waist exceeds $1.1534>.3D$. The construction allows independent choices of the interior radial field. A complete curvature bound and an approximately rotational first form are additional requirements for the requested thick isometric family.

## The same center for all hard pieces

Write $d=.37$, $R=1.17$, and let $Q,\mu$ be the turning window and its mean in [the larger-shoulder proof](R938-a-larger-relieved-waist-and-its-complete-negative-shoulder-pay-the-material-amplitude-of-every-thick-completion.md). The support function of the centrally symmetric waist is the convolution of its curvature radius with $|\sin|/4$ on a full period. Two opposite windows of angular half-width $.09$ have $Q=1$. Of all intervals of that length the one centered at a zero of $|\sin|$ has the smallest integral. Thus in every horizontal normal direction the waist support exceeds
$$
 d+(R-d)(1-\cos .09)/\mu>.4137 .
$$
The strictly convex horizontal shoulder projections expand in every support direction. Put $a=|e_h|$ in the notation of the cited proof. Its frame bounds now give $a X_h\cdot N_h>.4137(.983)-1.655(.0121)(.1831)$. The right side is positive and $a\le1$. Since $|z|\le.30$ and $|N_z|<.1831$, both true shoulders have $X\cdot N>.347>r$.

For the [nonround disk](R938-a-complete-nonround-positive-polar-disk-fits-the-larger-marked-negative-shoulder-with-a-common-diameter-and-normal-tube-budget.md), write $C=(0,0,H-Sh)$ and $D_0(\eta)=\sqrt{1-h^2\sin^2\eta}$. Its explicit formula gives
$$
 (X-C)\cdot N=Sh\,[E(\eta\mid h^2)\sin\eta+D_0(\eta)\cos\eta]\ge Sh=.4418 .
$$
The bracket is even. For $\eta\ge0$ its derivative is $\cos\eta[E-h^2\sin\eta\cos\eta/D_0]$. This is nonnegative because $E\ge\eta D_0$, $D_0^2>h^2$ and $\sin\eta\cos\eta\le\eta$. On the entire disk $N_z>0$. Hence $X\cdot N\ge .4418$ there, and reflection gives the other disk. This support estimate in fact holds up to the original cut $.72$.

On any smooth star-shaped part let $\omega=X/|X|$, $k(\omega)=1/|X|$ and $Y=\arcsin(rk)$. The outer support and the angular gradient, taken on the unit round sphere, satisfy
$$
 X\cdot N=(k^2+|\nabla k|^2)^{-1/2},\qquad
 X\cdot N>r\quad\Longleftrightarrow\quad |\nabla Y|<1 .
$$
The projection of each hard piece onto its angular domain is one-to-one. On the shoulders the horizontal polar angle gives a positive parametrization around each rim, and the spherical elevation at fixed horizontal angle increases strictly with the upward radial parameter by $X\cdot N>0$. On the cap global convex support and positive centered support preclude two cap points on one ray. The pole is an ordinary smooth point.

## The two boundary traces leave strict angular Lipschitz room

For the shoulder rim let $C_L$ be the closed vertical cylinder over its strictly convex horizontal projection, truncated at heights $\pm2$. It contains the centered ball of radius $.4137$, and each original rim point lies on its lateral boundary. For the polar rim let $C_R$ be the intersection of the true global supporting halfspaces of the complete cap, truncated by the centered ball of radius two. The full cap supports proved in the cited disk result put its rim on $\partial C_R$. The support estimate above puts the centered ball of radius $.4418$ inside $C_R$.

For any compact convex body containing the centered ball of radius $b>r$, its reciprocal radial function is its gauge restricted to the unit sphere. At differentiability points the Euclidean gradient of its degree-one homogeneous gauge has norm at most $1/b$ and squared norm $k^2+|\nabla k|^2$. Consequently $Y=\arcsin(rk)$ is globally spherical Lipschitz with constant at most $r/b<1$. This follows also on geodesics through nonsmooth points by the gauge support representation, or by smooth approximation. In particular, pairs of points on the same one of our two hard rims satisfy a strict global Lipschitz bound for their true $Y$ values.

Pairs on opposite rims have a uniform surplus. The upper shoulder rim has horizontal distance greater than $.4137$ and height between $.30(.983)$ and $.30$. Its elevation is less than $.629$ and its $Y$ value lies between $.20$ and $.734$. On the polar rim with $\alpha\le.46$ the horizontal norm is at most $.94(.46)<.433$, and
$$
 z\ge1.43-Sh[1-\cos(.46)\cos(.46/.47)]>1.20 .
$$
Its elevation is greater than $1.22$ and $.20<Y<.288$ there, using $|X|<1.647$. The spherical distance of two such points exceeds $.591$, while the difference of their $Y$ values is below $.534$. Together with the two convex gauges this gives one number $c<1$ bounding every boundary difference divided by the spherical distance. The estimates are independent of angular registration.

## Filling the open annulus and retaining the hard jets

Choose short smooth extensions of both hard radial functions across their own rim. Local charts or compactly supported $C^2$ extensions of the one-sided two-jets suffice. By continuity the extensions have $|\nabla Y|<1$ on fixed open neighborhoods. On the union of two sufficiently small closed collars their restrictions are globally Lipschitz with constant $c_1<1$. To see this, pairs at distance below a fixed small threshold have their shortest geodesic inside a larger one of the two extension neighborhoods. For distances above the threshold compactness and the strict original boundary inequalities persist as the collars shrink. The values on the collars can be kept in an open interval compactly contained in $(\arcsin(r/1.695),\pi/2)$ because the hard norm is below $1.683$.

Extend these scalar data to the angular gap by the spherical McShane formula, with constant $c_1$. Clip its values to a fixed closed subinterval of the indicated open interval containing the collar data. Smooth in the free region, keeping exact subcollars at both borders. For detail, small rotational convolutions on the round sphere preserve the Lipschitz bound since rotations are isometries. They converge uniformly everywhere and in $C^1$ on the interiors of the prescribed collars. Splice using a fixed smooth partition inside those collars. The product-rule term from the cutoffs tends uniformly to zero, leaving a gradient bound strictly below one. The finite mirror group may be averaged at this stage since the prescribed scalar data and collars have the same symmetry. Reflect the upper completion across the waist and keep the exact hard fields everywhere on their original domains.

Now $X(\omega)=r\omega/\sin Y(\omega)$ gives a complete embedded $C^2$ sphere, agrees with the genuine hard data, and has $|X|<1.695$ and $X\cdot N>r$. The original hard material labels extend across each annulus: the two degree-one parametrizations of its boundary may be interpolated by their increasing angular lifts in a collar or extended by an annulus diffeomorphism, keeping the prescribed collar charts. The waist displacement bound concerns the same retained four marked material positions.

For any such complete radial sphere, a future strict bound $\max|\kappa_i|<1/r$ suffices to establish reach at least $r$. Indeed each $X_t=X+tN$, $|t|\le r$, remains a regular immersion and $X_t\cdot N>0$. Its projection onto the unit sphere is a positive local diffeomorphism of a compact sphere and hence a global diffeomorphism. At fixed radial direction the new radius has derivative $1/(N\cdot\omega)>0$ with respect to $t$. Distinct normal fibers cannot meet. Compact strict margins permit small $C^2$ perturbations. The Lipschitz extension alone does not bound the Hessian of $Y$. It proves neither the curvature bound just described nor the common rotational metric on the free annulus.
