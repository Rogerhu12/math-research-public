# Two explicit developable annuli extend the actual nonplanar equatorial solution

**分类**　已证独立完整纬带。对原 $a=1.22,\ h=.08$ 非平面赤道和原 $R=.46,\ H=1.035$ 四分之一转角卷盘，不指定外部镜线。直接从已证的同一个真实赤道解在 $|t|\le 1/2048$ 的两端继续。两条新的全角真材料纬圈位于 $t=\pm (1/2048+2^{-22}+.119)$。整带所有异材料、异偏距的闭 $\pm.28$ 法线段单射，并与两张完整极盘的同宽法管分离。尚须在这一实际外圈与极盘之间实现一张同度量的上连接环。

Use the [registered equator, polar placements, Cauchy equations, and Wiener estimates](R938-a-complete-positive-curvature-equatorial-band-between-the-quarter-turned-rolled-polar-disks.md). The variables are the original spatial azimuth $\phi$, its original arclength label $u$, and meridional distance $t$ increasing south. Write $t_0=1/2048$, $t_b=t_0+2^{-22}<.000489$, and choose a smooth monotone step from one to zero on $[t_0,t_b]$, flat at its endpoints. For example, with $\eta(x)=e^{-1/x}$ for $x>0$ and zero otherwise, take $\eta(1-x)/(\eta(x)+\eta(1-x))$ at $x=(|t|-t_0)/(t_b-t_0)$. Call the resulting even curvature $K(t)$, equal to one before the step and zero after it. Set $p''=-Kp$, $p(0)=p_c$, $p'(0)=0$. This gives exactly the old metric and old solution on the entire certified band. In particular the construction works with one new fixed reference on the enlarged region.

## Transport through the step

On $|t|\le t_b$ elementary integration gives $p_c(1-t^2/2)\le p(t)\le p_c$, $|p'|\le p_c|t|$ and $|p'/p|<.000490$. The physical angular derivative reciprocal is $b=p_c/(p\sqrt Q)$ in the original azimuth notation of the cited proof. For $A=1/\ell,\ B=m/\ell$ the principal terms are $b(BA_\phi-AB_\phi)$ and $b(KAA_\phi+BB_\phi)$, and the source terms are $-(p'/p)A(KA^2+B^2-1)$ and $-(p'/p)B(1+B^2+KA^2)$. There is no $K'$ in either equation. The same Fourier projections and decreasing strip $\rho=.1-2|t|$ give $\|A\|_\rho+\|B\|_\rho<2.05$, since $|K|\le1$, $\|b\|_\rho<.833$ and the integrated source term is smaller than in the previous estimate. This constructs a real periodic classical solution. Its frame and spatial position continue by the flat Gauss–Weingarten equations from their registered actual initial data.

In particular the real time variation of $A,B$ together from $t=0$ is below $16.3t_b<.0080$. For an angular derivative, keep the intermediate strip $.05$. There $\|A_t\|+\|B_t\|<.833(2.05)^2/[e(.099-.05)]+.000490(2.05+2.05^3)<26.4$. Another strip loss gives $\|(B-B_0)_\phi\|_\infty<26.4t_b/(e\cdot.05)<.096$. To bound its starting value, set $q=4h^2/a^2<.0173$. Then
$$
 B_0=(6h/a)\sin 2\phi\,
 \left(\frac{1+q\sin^2 2\phi}{1+q+3q\cos^2 2\phi}\right)^{3/2}.
$$
The factor in parentheses is at most one and its logarithmic derivative has magnitude at most $8q$. Hence $|B_0|<.394$ and $|(B_0)_\phi|<.870$. Both ends have $|\beta|=|B|<.411$, $|\partial_l\beta|<.80$, where $dl=U\,d\phi$ and $U=(p/p_c)\sqrt Q>1.2199$ on the step. The initial bounds and the variation give $|\ell|<.86$, $|m|<.36$, $|n|<1.73$, with $n=(K+m^2)/\ell=KA+B^2/A$. The signs and spatial swap follow by uniqueness.

Throughout this short part $|X-\Gamma|<.0005$, $|T-T_0|<.00085$, $|e-e_0|<.00018$, $|N-N_0|<.00087$. Thus $T_z<-.965$, $|T_h|<.261$, $|e_z|<.133$, $|N_z|<.261$, and $|N\cdot e_\phi|<.054$ in the original cylindrical frame. In this text a subscript $h$ on a spatial vector denotes horizontal projection. We retain the surface normal $N=T\times e$ in both hemispheres.

## The actual world rulings and the actual material latitudes

At either $t_*=\pm t_b$ let $X_*,T,e,N,\beta$ denote these registered full functions, $v=p'(t_*)$, $P=p(t_*)$ and $g=v/P$. For signed ruling parameter $\sigma$ continue the physical surface by
$$
 Y(\sigma,u)=X_*(u)+\sigma D(u),\qquad D=T-\beta e .
$$
Here $\sigma$ is positive at the southern exit and negative at the northern exit. The end has $n=m^2/\ell$ and $N$ extends constantly along each straight ruling. The latitude Darboux equations give
$$
 D_l=g\beta D+[g(1+\beta^2)-\beta_l]e,\qquad
 N_l=-\ell\beta D-\ell(1+\beta^2)e .
$$
In particular $-1.055<D_z<-.910$ and $|D_h|<.674$. To identify the true intrinsic metric, develop the linear clock $p=P+v(t-t_*)$ in the Euclidean plane on its angular universal cover. The initial position there is $(P/v)e_r(vu)$ and the ruling vector is $e_r(vu)-\beta e_\theta(vu)$. The two displayed derivative identities for $D_l$ and the corresponding Euclidean development have the same coefficients and the same inner products of $e,D$. Thus the planar map and the world map have identical induced metrics all along a ruling. Explicitly, the true material labels satisfy
$$
 P'= \sqrt{(P+v\sigma)^2+(v\beta\sigma)^2},\quad
 t'=t_*+(P'-P)/v,\quad
 u'=u+\frac1v\arctan\!\frac{-v\beta\sigma}{P+v\sigma}.
$$
Here $v\ne0$ since the original positive band has positive width. The quotient for $t'-t_*$ may be rationalized. The lift of $u'$ respects the $2\pi$ period. At each fixed $u$, $dt'/d\sigma=[P+v\sigma(1+\beta^2)]/P'>.9998$ for $|\sigma|\le .12$. The coordinate determinant is positive because $1+\sigma[g(1+\beta^2)-\beta_l]>0$, and the material angular lift at fixed $t'$ increases with degree one. Since $|t'-t_*-\sigma|\le |v|\beta^2\sigma^2/(P'+P+v\sigma)<10^{-6}$, both true latitudes at additional distance $.119$ exist over the full angular period. After changing to these coordinates the fixed metric is $dt'^2+p(t')^2du'^2$. The common first form, frame and three entries of the second form at the joint give a $C^2$ world surface in the true material chart. Fixed $\sigma$ need not be a latitude.

## All offsets on the enlarged band

For $|d|\le.28$, set $F=Y+dN$ on the rulers. On each side extend the rulers provisionally to $|\sigma|=.51$ for the inverse proof. Let $\lambda$ travel south through the northern rulers, central solution, and southern rulers, using the signed ruling variable on each outside piece and $t$ inside. At the central solution $F_\lambda=(1-dn)T-dme$, so $F_{\lambda,z}<-.47$. On either ruling it equals $D$, with vertical component below $-.910$. Thus physical height at fixed $(\phi,d)$ decreases strictly throughout. Every true point with $|\sigma|\le.12$, or in the central part, satisfies $|z|<.281$ since $.08+.0005+.12(1.055)+.28(.261)<.281$. For all $\phi,d$ the extended northern and southern heights lie on opposite sides of this whole interval, by $.51(.910)-(.08+.0005+.28\cdot.261)>.30$.

For each such $z$ solve uniquely for $\lambda$ at each $\phi,d$. Along the outer pieces differentiation at fixed height gives
$$
 (\partial_\phi F_h)_z
  =U J_d\left(e_h-D_h e_z/D_z\right),\qquad
 J_d=1-d\ell(1+\beta^2)+\sigma[g(1+\beta^2)-\beta_l]>.30.
$$
The lower bound follows from $1-.28(.86)(1+.411^2)-.51[.000490(1+.411^2)+.80]>.30$. The horizontal radial component of $F$ in the original frame stays greater than $.595$ and its tangential component has magnitude below $.360$. Its physical azimuth differs from $\phi$ by less than $.55$. Consequently the vector in parentheses has physical azimuth component greater than $.73$, using $e_0\cdot e_\phi>.991$, $e_0\cdot e_r=0$, $|e-e_0|<.00018$ and $.674(.133)/.910<.099$.

The same positive azimuth derivative holds in the center. Before keeping height fixed, $F_\phi=U[(1-d\ell)e-dmT]$ has physical azimuth component above $.58U$ there, as the azimuth shift is below $.03$. Its vertical component has magnitude below $.268U$. Keeping height fixed costs at most $|F_{\lambda,h}|\cdot .268 U/.47$, with $|F_{\lambda,h}|\le(1+.28\cdot1.73).261+.28\cdot.36<.49$. Thus each fixed $(z,d)$ slice has strictly increasing physical azimuth of degree one. The positive radial component throughout fixes that degree.

Finally $\det(F_\lambda,F_\phi,F_d)>0$ at every inner point, by the actual shape bound and the signed tube determinant. On a ruler the same determinant is $U J_d\det(D,e,N)=U J_d>0$. At fixed height the horizontal derivative in $(\phi,d)$ has negative determinant since $F_{\lambda,z}<0$. In physical polar coordinates this says the physical horizontal radius strictly increases with $d$ at fixed height and physical azimuth. The signs hold on both sides of each seam. Equivalently use the true material chart there: the map $X+dN$ is $C^1$ and locally invertible and both positive one-sided changes of coordinates describe the same horizontal level sets. It follows that height, physical azimuth and horizontal radius recover $d,\phi,\lambda$ uniquely on the entire actual piece. This includes different offsets on opposite sides of the equator.

## Separation and the next actual receiving circle

Every actual band offset has horizontal radius above $1.22-.0005-.28-.12(.674)>.858$. For an upper rolled disk point put $x=|r\cos u|$. Its signed offsets satisfy
$$
 z\ge 1.035-d_{\rm roll}(x)-.28|\cos\theta(x)|,\qquad
 |F_h|\le\sqrt{(.468+.28)^2+1-x^2}.
$$
For $x\le.008$ the height is above $.74$. For $.008\le x\le .91$ use the [true rolled profile](R938-a-quarter-turned-rolled-sphere-has-one-closed-bridge-position-and-an-explicit-common-clock-on-both-whole-mirrors.md) $\theta=(x-.006)/.46$ and $d_{\rm roll}\le .000035+.46(1-\cos\theta)$. If $\cos\theta\ge0$ the height exceeds $.574$. Otherwise its lower bound is $1.035-.000035-.46+.74\cos((.91-.006)/.46)>.285$. For $x\ge .91$ its horizontal radius is below $\sqrt{.748^2+1-.91^2}<.856$. These estimates exclude every intersection of any upper disk fiber with any actual band fiber. The lower disk follows by the swap. The two disk tubes were already disjoint. Strict compact separation permits small extensions of the two polar pieces.

The distance from an actual band point to its starting equatorial point is below $.0005+.12\sqrt{1+.411^2}<.131$. Its pairwise diameter with the other hard pieces is therefore below $2.73$: center-to-disk chords were below $2.59$, center-to-center below $2.45$, and disk-to-disk below $2.70$. These bounds preserve the four material witnesses and their strict diameter margin. No point on the remaining free annulus is included in the signed-tube assertion. The new outer boundary is computable from the actual full Cauchy fields at $t_b$, the scalar root for $\sigma(t',u)$, and the angular degree-one inverse above. All higher radial continuation must now fit this one registered whole circle, or start from its actual state; the outer polar donor and the remaining intrinsic clock may be chosen to fit it.
