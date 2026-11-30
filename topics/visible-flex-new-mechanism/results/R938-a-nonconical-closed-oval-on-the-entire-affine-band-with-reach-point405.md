# A closed nonconical realization of the full affine band with reach at least .405

Use the [actual R938 material](R938-the-half-radius-disk-a-wider-wall-and-both-interior-ball-budgets.md) and the [closed spherical band](R938-closed-spherical-directrices-and-two-sided-balls-on-the-full-affine-component.md). Write $w=-d'\in(.35,.40)$, $r=d/w$, $r_L-r_R=1.5$, $r_R>2.36$, $r_0=(r_L+r_R)/2$, $d_*=w r_0$. Throughout $wr\le d(s_L)<1.8$: the original edge value is $d_0<1.02$ and the transition adds $(v-w)/2$ with $v<1.56$. The exact ruling construction used in [R283](../../visible-flexible-closed-surface/results/R283-nonelliptic-accurate-rulings-global-reach.md) applies on both sides of this interior material circle. We give explicit inverse, curvature and all-pair estimates for the full width of this material. The physical two-jets on its two exterior shoulders remain to be matched to the hard pieces.

## One closed physical circle of data and both radial continuations

Take $0<|\epsilon|\le1/1024$. In an oriented horizontal plane write $E=(\cos\theta,\sin\theta,0)$, $V=(-\sin\theta,\cos\theta,0)$, $b=(0,0,1)$. For $a=1+\epsilon\cos2\theta$, set
$$
 Y=d_*\big((1-\epsilon/2)\cos\theta+(\epsilon/6)\cos3\theta,\ 
            (1+\epsilon/2)\sin\theta+(\epsilon/6)\sin3\theta,\ 0\big),
 \qquad\lambda=\theta+(\epsilon/2)\sin2\theta .
$$
Then $Y_\theta=d_*aV$, $\lambda_\theta=a>0$ and $Y_\lambda=d_*V$. This is a simple strictly convex plane oval. With $h=wa$, $z=(1-h^2)^{1/2}$, put
$$
 T=-hE+zb,\quad N=T\times V=-zE-hb,\quad
 k=\frac{T_\lambda\cdot N}{V_\lambda\cdot N}
   =\frac{-2w\epsilon\sin 2\theta}{z^2},\qquad H=T-kV.
$$
Thus $H_\lambda$ has no normal component. In the orthonormal frame $T,V$, $T_\lambda\cdot V=-w$ and $V_\lambda\cdot T=w$. These are exactly the connection entries of the developed frame $-e_r,e_\theta$ along the reference circle at developed angle $w\lambda$. For parameter $v$ take the spatial position $Y+vH$ and the developed point $r_0e_r+v(-e_r-ke_\theta)$. Their $v$ derivatives correspond in these frames, as do their $\lambda$ derivatives: the latter are $d_* V+vH_\lambda$ and its developed counterpart. Consequently their Gram matrices are exactly equal.

At a prescribed radius $r$, the solution on the branch through $v=0$ is
$$
 v=\frac{r_0^2-r^2}{r_0+\sqrt{r^2+(r^2-r_0^2)k^2}},
 \qquad p=\lambda+\frac{\alpha-\arcsin((r_0/r)\sin\alpha)}w,\qquad
 \alpha=\arctan k.
$$
The angle formula follows from $r\sin(\delta-\alpha)=-r_0\sin\alpha$ for the developed angular displacement $\delta$. The square root is positive and the displayed functions return the exact original $p=\lambda$ at $r=r_0$. Here $h<.401$, $z>.91$, $|k|<.001$, $|k_\theta|<.0020$ and $|k_\lambda|<.0021$. For the derivative bounds differentiate the displayed $k$, using $|h_\theta|\le2w|\epsilon|$, $z^2>.83$ and $a>1-1/1024$. Also $r_0/r<1.32$, so the square root exceeds $.999r$, $|v|\le.751$, and $|v-(r_0-r)|<.001$. The last two inequalities follow by comparison of the denominator with $r_0+r$: its difference from $r_0+r$ is less than $.001r$, as $|1-(r_0/r)^2|\,k^2<10^{-6}$. Differentiating the inverse angle gives
$$
 p_\theta\ge 1-|\epsilon|-\frac{|k_\theta|}{w}
 \left(1+\frac{1.32}{\sqrt{1-(1.32\cdot.001)^2}}\right)>.98 .
$$
It has degree one. This defines a smooth periodic immersion $X(s,p)$ on the **whole** closed annulus, with exact $ds^2+d(s)^2dp^2$. All angular and radial derivatives come from this same inverse. In particular the field and both end two-jets are determined for every angle.

These rulings do not share an apex. At $\theta=0,\pi$ their two extensions meet on the vertical axis at height $d_*(1-\epsilon/3)z_x/h_x$, with $h_x=w(1+\epsilon)$, $z_x=\sqrt{1-h_x^2}$. At $\theta=\pi/2,3\pi/2$ they meet at height $d_*(1+\epsilon/3)z_y/h_y$ with $h_y=w(1-\epsilon)$. The two heights are unequal, since $\sqrt{1-h^2}/h$ is strictly decreasing and the two prefactors have opposite order to the $h$ values. Below we bound the sole nonzero principal curvature away from a sign change: $V_\lambda\cdot N=z/a>0$ and the ruling Jacobian stays positive. Hence the null direction is unique, and the four lines are intrinsic to the spatial surface. The oval deformation is a genuine change of image.

## Curvature and all boundary and interior points

As in R283 the signed area coefficient of $X_v,X_\lambda$ is
$$
 J=d_*+v[-w(1+k^2)-k_\lambda]
   =w(r_0-v)-v(wk^2+k_\lambda)>.823 .
$$
Indeed $r_0-v>2.359$ and the possible second loss is less than $.751(.000001+.0021)$. The normal is constant along each ruling. The normal curvature has a zero principal value and the other has magnitude $(V_\lambda\cdot N)(1+k^2)/J<1.23$. To verify the latter expression directly, $X_\lambda$ and $H$ form a tangent basis with determinant $J$; $N_\lambda\cdot H=0$ and $N_\lambda\cdot V=-V_\lambda\cdot N$. Solving for the derivative of $N$ on the direction perpendicular to $H$ gives the stated eigenvalue. The actual spatial curvature of an inner boundary circle is at most $\sqrt{1.23^2+r_R^{-2}}<1.31$ by its intrinsic geodesic curvature $1/r_R$.

Compare $X$ in the same material coordinates with
$$
 X^0(r,p)=wr E(p)+(r_0-r)\sqrt{1-w^2}\,b .
$$
The plane oval differs from $d_* E(\theta)$ by at most $2d_*|\epsilon|/3<.0012$. The tangent $T$ differs from $-wE(\theta)+\sqrt{1-w^2}\,b$ by less than $.0006$, since $|h-w|\le .4/1024$ and the vertical change is at most $|h-w|(h+w)/(z+\sqrt{1-w^2})$. The $kV$ term adds less than $.001$ before multiplication by $|v|\le.751$. Finally $|\delta|\le |vk|/(r_0-v)<.00033$, whence $|p-\theta|<.0015$ modulo $2\pi$. The radial error $|v-(r_0-r)|<.001$ and angular error $wr|p-\theta|<.0027$ now give $|X-X^0|<.007$.

Consider any two labels whose actual chord is at most $.81$. The reference chord has length $l_0<.825$. Write $t\in[0,\pi]$ for their shorter material angular separation. The identity
$$
 l_0^2=(r_1-r_2)^2+4r_1r_2w^2\sin^2(t/2)
$$
implies $t<1.08$ from $w>.35$, $r_i>2.36$. Thus $t/(2\sin(t/2))<1.06$ (value one at zero) and $\sqrt{r_{\max}/r_{\min}}<1.17$ since $|r_1-r_2|<.825$. The path linear in $r,p$ has intrinsic length bounded by
$$
 \sqrt{(r_1-r_2)^2+w^2r_{\max}^2t^2}\le1.17\cdot1.06\,l_0<1.03.
$$
In the developed sector of opening $wt<\pi$ a shortest path is either a segment or two tangent segments joined by the shorter inner circle arc. It remains below $r_L$ and between the two rays, as in R283. It lifts to these same material endpoints, and its image has length $L<1.03$ and unit tangent Lipschitz with constant $K=1.31$, including both tangent joins. In particular $KL<\pi/2$.

If $A$ is any unit direction with $A\cdot T(0)\le0$ for this path, $A\cdot T(v)\le\sin(Kv)$. Also $T(t_1)\cdot T(t_2)\ge\cos(K|t_1-t_2|)$. Integrating respectively once and twice gives
$$
 A\cdot\Delta X\le (1-\cos(KL))/K,\qquad
 |\Delta X|^2\ge 2(1-\cos(KL))/K^2 .
$$
Distinct material points cannot coincide. At either endpoint either sign of the surface normal qualifies, and $2|n\cdot\Delta X|\le K|\Delta X|^2$. Chords longer than $.81$ clear both open balls of radius $.405$ directly. For the closed annular subset itself take a point at positive distance less than $.405$ with two closest points. Their chord is shorter than $.81$, and the unit vector from one closest point toward the chosen point has nonpositive projection on the initial tangent of the admissible path, even at a boundary. Equal distances would give $2A\cdot\Delta X=|\Delta X|^2/{\rm dist}$, contrary to $K<1/.405$. Thus the full closed annular subset has reach at least $.405$. This covers both signs of $\epsilon$ and any common rigid placement, including a placement matching one chosen material point and oriented frame. Additional point pairs and strain from attaching the two shoulders and closing the shell still require evaluation on that full surface.
