# A complete nonrotational polar donor with the flow and origin-radius margins of the wide sphere

Take the axisymmetric intrinsic Smyth disk with inward rim slope $V=-19/20$, $\tau=7/50$, rim radius $P=37/100$ and pole $H e_z$, $H=141/100$. The registered pole normal is $e_z$. Use $S=dN$, $r=153/500$ and $A=\operatorname{diag}(1,1,23/100)$. These are the specific disk placement and transverse flow for the receiving wide-waist Cartesian bridge. The following estimates concern the underlying smooth disk, including its rim. They apply to either principal-axis pose obtained by a quarter turn about the vertical axis.

## The entire disk and its full signed radial support

The [positive-disk estimates](R938-shallow-positive-polar-disks-with-two-normal-balls-and-a-registered-spherical-attachment.md) give $0<S\le\kappa_* I$ and $1/\kappa_*>.84P=.3108>r$. In the outward meridian arclength $s$ the intrinsic radius has $p(0)=0$, $p'(s_D)=.95$, $p''=-Kp<0$ on the punctured disk. Hence $s_D\le P/.95$. Along a true meridian the spherical distance traversed by its normal is at most $\kappa_*s_D<1/(.84\cdot .95)$. It follows that $n=N_z>.31$. For example $1/(.84\cdot.95)<1.254$ and $1-x^2/2+x^4/24-x^6/720>.31$ at $x=1.254$.

The [two-point support inequality](R938-a-convex-Gauss-image-and-a-rolling-ball-completion-of-each-true-shallow-polar-disk.md) with the other normal equal to $e_z$ implies $(X-H e_z)\cdot N\ge(1-n)/\kappa_*$. Reversing these normals gives $Z\le H$. The entire meridian has length at most $P/.95$ and starts at height $H$, so $0<Z\le H$ and $|X_h|\le P/.95$. Put $b=.3108$ and $\lambda=.23$. Then
$$
 N\cdot A(X-rN)
 \ge b(1-n)+\lambda H n-r+r(1-\lambda)n^2
 =.0048+.0135n+.23562n^2>.0316.
$$
For any signed offset $d\in[-r,r]$, the same expression at $X+dN$ increases from the displayed lower bound by $(r+d)N\cdot AN$. The disk therefore supplies the curvature and transversality margins required by the [whole signed normal-tube theorem](R938-a-transverse-flow-certifies-the-entire-signed-normal-tube-of-a-closed-surface.md) on this *piece*. Its own two signed tangent balls at radius $.306$ follow from the cited two-point result. Intersections involving points of the receiving bridge and the opposite reflected disk still require a global check.

## Three genuine Cartesian traces at the hard seam

On the smooth disk, $|X|\le\sqrt{H^2+(P/.95)^2}<1.464$. At the complete material rim extend the closed position by
$$
 Y(d,u)=X_B(u)+e(d)X_s(B,u)+\tfrac12 e(d)^2X_{ss}(B,u).
$$
Here $d$ is outward arclength beyond the rim, $x=\min(d/.06,1)$, and $e=.06(x-x^3+x^4/2)$. Thus $0\le e\le.03$, $(e,e',e'')(0)=(0,1,0)$, and $e$ is constant beyond $.06$ with a $C^2$ join. Along each meridian $|X_s|=1$, $|X_{ss}|\le\kappa_*$. The entire extension has $|Y|<1.464+.03+.03^2/(2b)<1.496$. In particular it fits strictly inside the radius $L=6868847718148713/4503599627370496$ of the previously bounded wide sphere. The three functions in the formula give the whole Cartesian two-jet at the rim by differentiating the angular variable. A quintic weight with value one and zero first and second derivatives at the far seam can replace a receiving sphere by this entire donor. Its convex blend preserves the origin bound, and a further ball automorphism whose parameter has zero two-jet at the seam preserves that seam as well.

The donor is intrinsically rotational. Its two distinct principal curvatures at the pole distinguish it from a smooth spatial surface of revolution there. No complete spatially rotational rim with rotational transverse Cauchy data is required at this hard join. The bridge still must pay the full common-metric and reach conditions.

The numerical input obtained from [Actions 47141500731](https://github.com/Rogerhu12/math-research-public/actions/runs/47141500731) is the registered normalized position and frame file with SHA256 `3502963f9a78950ff8b9d167bb15ef02ad7dc8a57cf448179af48d45bc9d5a05`. Its finite Cartesian realization uses a single angular interpolant for each of the three radial traces and shared radial Hermite jets. That finite disk has a separate rational Bernstein radius test and independent physical Gram, shape and flow readings. Transport of the smooth disk's quantitative margins to every point of this finite approximation requires an error bound in two derivatives.
