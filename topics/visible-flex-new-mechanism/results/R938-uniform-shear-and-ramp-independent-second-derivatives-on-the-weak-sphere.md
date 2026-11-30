# A uniform shear and a bound on second derivatives for the complete weakly bent sphere

Use the fixed weak reference and original closed material sphere of [the weak-reference construction](R938-rigid-labelled-cross-sections-and-the-polynomial-velocity-on-the-weakly-bent-sphere.md). Write $u,y,h$ for its undeformed material Cartesian coordinates with $h=z+1$, $\epsilon=1/4096$, and $\alpha$ for its angle increasing from $0$ to $\pi$ between $A=-.4$ and $B=A+\pi r+e$, $r=.28$, $e=1/256$. In the $xz$ plane put $T_\vartheta=(\cos\vartheta,-\sin\vartheta)$ and $N_\vartheta=(\sin\vartheta,\cos\vartheta)$. Use the centerline $C_a'=T_{a\alpha}$ with the same affine left end. For the present family $a=\epsilon+(1-\epsilon)S(t)$ is constant on each whole shell at time $t$. Set $m=\alpha-\pi/2$, $w=u+h\epsilon m(u)$ and define $v$ by
$$
v+ha m(v)=w,\qquad X=(C_a(v)+hN_{a\alpha(v)},y).
$$
The last notation puts $y$ in the original middle Cartesian coordinate. This is an angular arclength change on each horizontal layer. Its derivative with respect to $v$ is $1+ha\alpha'(v)$. On the material with $h\ge0$ this is at least one. All material with $h<0$ belongs to the shallow left marks; there $u,v<A$, where $\alpha=0$, and the formula is affine. More generally $|h|$ on these marks is at most $2^{-41}$ and $\|\alpha'\|_\infty\le1/r$, giving a positive derivative even on a whole small negative layer. Existence and uniqueness on the entire real line follow also from the affine ends. These maps are global reparametrizations of each horizontal plane followed by the embedded exterior-normal bending of [the complete turned-back sphere](R938-a-complete-turned-back-bending-sphere-with-a-large-labelled-amplitude.md). In particular its supported convex offset $h_*=-.02$ has positive speed $1+h_*a\alpha'>0$. All material has $h>h_*$, and nearest projection onto this offset recovers the foot of each exterior-normal ray and its distance $h-h_*$. The middle coordinate then recovers $y$ after the horizontal inverse, including in the negative marked layers. Thus the complete seeds are embeddings.

## The exact differential

The input orthonormal ambient frame is $(T_{\epsilon\alpha(u)},e_y,N_{\epsilon\alpha(u)})$. Write its differential components as $(x,y_1,z)=((1+h\epsilon\alpha'(u))du,dy,dh)$. In the analogous target frame the differential of $X$ is
$$
(x+bz,y_1,z),\qquad b=\epsilon m(u)-a m(v).
$$
This follows by differentiating the implicit equation and using $N_\vartheta'=T_\vartheta$ with respect to $\vartheta$. In particular every two horizontal tangents have their exact original inner product. For $u\ge (A+B)/2$, $m(u)\ge0$. The two inverse maps are increasing and have the same fixed central point, whence $(A+B)/2\le v\le u$ for $h\ge0$. Also $ha m(v)-h\epsilon m(u)=u-v\ge0$. These inequalities show $0\le am(v)-\epsilon m(u)\le (a-\epsilon)\pi/2$. Reflection about the center gives the opposite sign on the other half. At $h=0$ and on the marked affine ends the same absolute bound holds directly.

The singular values of this shear are one and the two numbers $(\sqrt{4+b^2}\pm |b|)/2$. On the whole sphere all are between $.48$ and $2.06$ and the relative Gram operator error is less than $3.25$. The same pointwise upper and lower bounds hold after restriction to the material tangent plane by the Rayleigh quotient. At $h=0$ horizontal distances on that layer agree even though the two derivatives transverse to that layer can differ.

## Independence of the ramp width in the ambient second derivative

Fix a straight source line with unit direction $V$ and decompose its velocity in the moving source frame as $(x,y_1,z)$. Put $k_0=\epsilon\alpha'(u)/(1+h\epsilon\alpha'(u))$ and $k=a\alpha'(v)/(1+ha\alpha'(v))$. The two angles have line derivatives $\vartheta_0'=k_0 x$ and $\vartheta'=k(x+bz)$. At fixed time $a$ is constant. Hence $b'=\vartheta_0'-\vartheta'$, $x'=-z\vartheta_0'$ and $z'=x\vartheta_0'$. Differentiating the differential in the target frame cancels the angular derivative terms in its tangential component and gives
$$
D^2X[V,V]=b k_0 x^2 T_{\vartheta}
 +(k_0x^2-k(x+bz)^2)N_{\vartheta}.
$$
Here $X$ is regarded as a map of initial ambient position. On $h\ge0$, $k_0\le\epsilon/r$ and $k\le1/r$. The marked negative layers have $k=k_0=0$. Since $|x+bz|^2\le 1+b^2$, the norm is at most $\big((1+\pi/2)\epsilon+1+\pi^2/4\big)/.28<12.5$. This calculation contains no derivative of the ramp slope and applies to ramps of any positive width with the same stated bounds. The curvature of the final surface also involves the input surface second fundamental form and the distorted tangent metric. The value $12.5$ alone gives no reach certificate for the target.

## Rotating actual horizontal planes through different angles

There is a second direction that changes physical $y$. For a specified smooth angle $\beta(h,t)$ put
$$
(z_1,y')=O_{\beta(h,t)}(w,y),\qquad v+ha m(v)=z_1,\qquad
Y=(C_a(v)+hN_{a\alpha(v)},y').
$$
Take $\beta=.08 S(t)S((h-.08)/.72)$, with the usual clipped quintic $S$. Each horizontal change is a proper Euclidean motion in its arclength coordinates, so $Y$ is another embedded sphere with exactly the same horizontal-layer metric. At $t=0$ the entire initial position agrees. The marked centers have negative height. At each of the two $5/32$ lower-quarter material labels, $h=j(5/32)<.042$ by the weak initial reference's explicit quarter integral. Hence at these actual labels $\beta=0$. The opposite right and left tail quarter shifts have equal spatial displacement at the final time, protecting their labelled chord discrepancy. The two marked center depths shear by $(1-\epsilon)\pi h/2$ in the left affine region, so their distinguished-center chord changes by the positive amount in [the nested turn construction](R938-nested-turning-curves-preserve-the-entire-upper-cap-and-the-lower-material-witness.md). These statements apply to the mathematical seeds. Subsequent spatial corrections have their material amplitude and image tests on their individual fields.

In the same orthonormal frames horizontal differential $\xi=(x,y_1)$ becomes $O_\beta\xi+\mathbf b z$, and the normal differential is still $z$, where
$$
\mathbf b=O_\beta(\epsilon m(u),0)+\beta_h J O_\beta(w,y)-(a m(v),0)
$$
and $J$ is the counterclockwise quarter turn. This yields exactly the shear singular values above with $|b|$ replaced by $|\mathbf b|$. For the actual material the previously established horizontal radius gives $|(u,y)|<1.312$, and $|w-u|<.001$ (the complete reference has $|h|<2$). Since $\max S'=15/8$, one has $|\beta_h|<.209$ and $|\mathbf b|<1.86$. The new complete seed is uniformly nonsingular. It permits actual physical motion of all three Cartesian coordinates. The equal-height isometry, embeddedness and labelled displacement established here leave the full two-dimensional metric, the ordered normal-ball conditions and the optimized spatial states to be assessed separately.
