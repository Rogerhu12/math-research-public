# R1181. A closed two-speed spatial elliptic return and the curvature cost of its finite clock

We use the same five charts and initial marked metric as R1165. Each moving angular circle preserves its entire metric, including the true spatial pre-bend. The relative radial diagonal error is below $3.6\,10^{-5}$ on the complete sphere and vanishes where the pre-bend vanishes. A rigid turn and a transported middle reflection give common world positions and two-jets around both entire mouths. The complete embedded family has initial diameter $D_0<9.90$, fixed open grip diameter at least $2$, endpoint whole-image displacement above $1.981$, and positive endpoint quotient distance modulo the full Euclidean group.

The same field gives two negative results at different terminal stations. Its relative mixed entry exceeds $.31$. Its actual normal curvature exceeds $1.045$ at a shallow clock transition, whereas the initial diameter exceeds $9.60$. Thus it fails both the ppm metric target and the normalized radius target. Neither bound is a property of all spatial corrections on this metric.

## 1. The common initial surface and clock

Use $A=1.37$, $S=2.85$, $k=1.003$, $h=.997$, $r(0)=A$, $Y(0)=0$, $r'=C=\cos\alpha$, $Y'=s=\sin\alpha$. The initial angle is $\Theta(l-2.51)+10^{-7}(2P_7(l/S)-1)$, with the actual R1165 smoothed clipped line of slope $1/1.05$ and saturation $.32$. Hence $C>.949$, $|s|<.315$. At the unique zero $l_z<2.511$ the depth $D=-Y(l_z)$ satisfies $.736<D<.739$. Write $d_0=Y(S)\in(-.684,-.682)$, and let $3.711<J<3.716$ be the actual rise across the turn. The original lower channel is
$$
 F_0=(a\cos\phi,b\sin\phi,Y(l)-g(V)),\quad a=kr,\quad b=hr,\quad V=b\sin\phi .
$$
The exact initial pre-bend vanishes on $V\le.0449$, with $|g|<.000108$, $|g'|<.000022$ throughout. The original upper channel is its reflection across $z=H_0/2$ with $H_0=J+2d_0$. The two original marked disks are retained with their distinct polar marks.

Use the precise scalar $m$ of R1173 §2. From shallow depth $d=-Y=.007$ to $.267$ it decreases from one to minus one by twice the cumulative convolution of the uniform probability measure on $[.010,.264]$ and the normalized even smooth bump of support $.003$. At deep height $x=Y+D\le.065$ use the smooth average over $.008\le h_0\le.010$ of the function which equals one up to $h_0$ and $-.82+1.82\sqrt{h_0/x}$ thereafter. The original monotone interpolation with $|m'|\le7.5$ continues this to $-1$ by $x=.205$. The middle plateau joins them. For the actual $D_b=\int_{-D}^0(1-m(z))\,dz$, R1173 proves $D_b>1.03$. For an upper bound start with $2D<1.478$ and subtract the shallow integral of $1+m$, which is $.274$. The deep integral up to $.065$ is at least $.18(.065)+3.64\sqrt{.065(.008)}-1.82(.008)>.0800$, since the expression is increasing in $h_0$ on its averaging interval. At $.065$, $1+m>.818$; the following interval contains the full descending triangle of area $.818^2/15>.0446$. Thus
$$
                          1.03<D_b<1.080 .                                    \tag{1}
$$
For $0\le t\le1$ put $M=1-(t^2/D_b)(1-m(Y(l)))$, $W=\sqrt{1-M^2}$ on $l\le l_z$ and put $M=1,W=0$ thereafter. There are open constant collars at the joins. Direct substitution gives
$$
 \int_0^S sM\,dl=d_0+t^2,\quad \int_0^S |s|\,dl=2D+d_0<.796,\quad
 \int_l^S sM\,dl\ge d_0 .
$$
For the last inequality use $sM\ge s$ on the descending part, $Y(l)\le0$, and $sM=s\ge0$ on the returning part.

Here $W=t\sqrt{(1-m)/D_b}\sqrt{2-t^2(1-m)/D_b}$. The last factor is uniformly positive. At the end where $f=1-m$ starts, it is flat, monotone and nonnegative. On the backward stencil $x-jh_1$, Taylor interpolation gives $|f^{(i)}(x)|\le C_k(f(x)h_1^{-i}+\|f^{(k)}\|_\infty h_1^{k-i})$ for $i<k$. Extend by zero on the flat side and take $h_1=f(x)^{1/k}$. Reversing the stencil proves the same result at a decreasing flat end. The chain rule now gives zero limits for the derivatives of $\sqrt f$ to any prescribed finite order, by taking $k$ sufficiently large. This argument concerns the scalar smooth height clock; composition keeps the actual finite regularity of the material profile. In particular the following positional family is strongly $C^2$ and introduces no third-normal-derivative jumps.

## 2. All angular labels and the five-chart closure

Let $d=\sqrt{(k/h)^2-1}$, so $.109<d<.111$. Write $\gamma=k/h$, $u=sW/a$ and $\nu=sM$. With $[v]_\times x=v\times x$ define
$$
 R'=R[u(d,0,1)]_\times,\quad R(0)=I,\qquad T'=\nu Rn,\quad T(0)=0 .
$$
This is one rotation about the fixed axis $(d,0,1)/\gamma$ through angle $\gamma\int_0^l u$. Define
$$
 P=(kC,au,0),\quad Q=(-bu,hC,bdu),\quad
 n=\frac{P\times Q}{|P\times Q|}
   =\frac{(dq^2,-dq,1+q^2)}{\sqrt{(1+q^2)(1+\gamma^2q^2)}},\qquad q=ru/C .
$$
Use the true lower spatial position
$$
 F=T+R(a\cos\phi,b\sin\phi,-g(V)).
$$
If $w=P\cos\phi+Q\sin\phi+\nu n$, then $P\cdot Q=0$, $|P|^2-k^2 C^2=|Q|^2-h^2 C^2=a^2u^2$, and $a^2u^2+\nu^2=s^2$. In particular
$$
 |w|^2=C^2(k^2\cos^2\phi+h^2\sin^2\phi)+s^2 .                              \tag{2}
$$
Put $U=hC\sin\phi$. Differentiating the true position gives $R^TF_l=w+dug e_y-g'U e_z$, $R^TF_\phi=(-a\sin\phi,b\cos\phi,-g'b\cos\phi)$. Its metric relative to the initial covariant entries consequently satisfies
$$
 \begin{split}
 \delta g_{\phi\phi}&=0,\\
 \delta g_{ll}&=2g'U(s-w_z)+2dug\,w_y+(dug)^2,\\
 \delta g_{l\phi}&=abu+\nu(-a n_x\sin\phi+b n_y\cos\phi)
                   +b\cos\phi\{dug-g'(w_z-s)\}.
 \end{split}                                                                \tag{3}
$$
In particular the $g'^2$ terms cancel exactly. By (2) $|w|\le1.003$, $|w_z|\le .315+.111(.315)<.3500$, $|u|<.230$. The absolute radial error is less than $3.5\,10^{-5}$ and the initial diagonal is at least $.997^2-2(.315)(.000022)>.9939$. Where $g=g'=0$ the radial metric is exact.

Let $T_S=T(S)$, $R_S=R(S)$, $N=R_S e_z$, and $B(x)=T_S+R_S(x-d_0 e_z)$. On the far open collar, $R=R_S$ and $T=T_S+(Y-d_0)N$. Use $B$ on the entire original turn, including its actual pre-bend height switch. With $J_0$ reflection across $z=H_0/2$, put $J_t=BJ_0B^{-1}$; its plane has normal $N$ and passes through $T_S+(J/2)N$. Reflect the entire lower channel by $J_t$ for the upper channel, and use $J_tJ_0$ on the upper disk's own initial chart. Keep the whole lower disk pointwise fixed. These formulas coincide with the respective original chart transitions on open collars, giving the required full real positions and six Cartesian jets at both ends. The original regular polar disk charts undergo rigid motions. At phase zero $R=I,T=Y e_z$. A single rigid pose closes the whole turn, including when the exit axis tilts. This proves (3) on both full moving channels and exactness of every metric entry on the remaining three charts.

## 3. The complete images

For any two stations in the channel,
$$
 |R(l)^TR(l')e_z-e_z|\le d\int_0^{l_z}|u|\,dl
 \le\frac{.111(.315)}{1.003(.949)}
        \log\frac{A+.949(2.511)}A <.0375 .
$$
The integral estimate follows from $r(l)\ge A+.949l$. Here the component of the rotation generator perpendicular to $e_z$ has magnitude $d|u|$. Also $|n_{xy}|=d|q|/\sqrt{1+\gamma^2q^2}<.037$, and $|n-e_z|<.0372$. Therefore $|Rn-e_z|<.0748$, $|T_{S,xy}|<.060$, and $|T_{S,z}-(d_0+t^2)|<.0023$. These bounds continue to hold relative to the final axis for subinterval differences of the translation: $|Rn-N|<.0748$.

Project onto $N^\perp$. On each lower latitude the projected curve is the image of the initial planar ellipse under a linear map of least singular value $>.999$ on its own plane, plus a correction with Lipschitz constant at most $.000022$ on that ellipse. Indeed the relative plane normal differs from $N$ by at most $.0375$. Thus each is a simple Jordan curve. The signed projected Jacobian has one strict sign: the $z$ component of the lower cross-product in the rotating frame exceeds $.93r$. The main term is $kh C r$, its oscillatory correction has magnitude at most $(k^2-h^2)r^2|u|/2$, and the translation term is bounded by $k r(.315)(.037)$. The $g$ correction in this component has magnitude at most $kr d|ug|$. Use $r|u|\le.315/k$. Its horizontal component has norm less than $.36r$, from $|w_z|<.3500$, the true $g'$ slope and $|\partial_\phi (a\cos\phi,b\sin\phi)|\le kr$. Hence the projection along $N$ retains the strict sign. These simple circles are nested as $l$ increases: transverse positive oriented velocity strictly pushes each compact regular Jordan boundary outwards for a whole sufficiently small interval, and compact subdivision composes the strict inclusions. The initial lower cap has planar graph slope $<.34$ and projects one-to-one along $N$ (use the Lipschitz graph inequality on its convex elliptic disk); it fills the first Jordan boundary. The reflected upper graph projects to the same nested region.

The sheets are separated by the middle plane. For the channel, the signed gap to its reflected counterpart is $J+2N\cdot(T_S-T-R(a\cos\phi,b\sin\phi,-g))$. Its lower bound exceeds $3.711-1.368-2(.0023)-2(.165)>2.00$: use $\int_l^S sM\ge d_0$, the bound on $Rn-N$, and $kr<1.003(A+S)$. On the lower cap the maximum projection on $N$ is below $.121+.0375(1.003A)+.000108<.174$, yielding a gap above $1.98$. The rigid turn projects beyond the final ellipse except on its two boundary circles: in its own original coordinates the radius strictly exceeds $r(S)$ in its interior and $g$ only modifies its height. The original turn is itself embedded. This proves global embedding, including all cross-chart pairs. Compactness of this strongly $C^2$ embedded family gives a positive uniform two-sided reach: in finitely many regular charts Taylor's formula and the uniform lower singular-value bound control $2|n(p)\cdot(F(q)-F(p))|/|F(q)-F(p)|^2$ near the diagonal; compactness and injectivity bound it off those neighborhoods. This argument supplies no target-size uniform radius.

The original upper pole is $J_0p$, $p=(0,0,h_P-10^{-9})$ with $0<h_P<.121$. The terminal pole is
$$
 J_1 p=p+[J+2N\cdot(T_S-p)]N .
$$
At $t=1$ its horizontal radius is below $.167$ and its gain over the original pole in world $z$ exceeds $1.986$. Indeed $|T_{S,xy}|<.060$, $1-N_z<.00071$, $|T_{S,z}-(d_0+1)|<.0023$, $|T_{S,z}-p_z|<.322$, and the scalar coefficient has magnitude $<4.37$. Hence the possible loss from the ideal gain $2$ is below $2(.0023+.0375(.060)+.00071(.322))+4.37(.00071)<.013$. For original world radius $\rho<1$ the top height exceeds the original pole by at most $.000108$. For $1\le\rho\le1.5$ the excess is less than $.167$, by the actual lower-cap taper bound $.121$ and the slope bound $\tan(.320001)$ beyond pre-affine radius $1.37$. For $1.5\le\rho<2.15$ it is below $.384$ by the same formula $.121+\tan(.320001)(2.15/.997-1.37)+.000108$. No turn point projects in this radial range. The lower cap and lower sheet there are below the corresponding upper height bound. The resulting three lower distance bounds are $1.986-.000108$, $\sqrt{(.833)^2+(1.986-.167)^2}$, and $\sqrt{(1.333)^2+(1.986-.384)^2}$. For $\rho\ge2.15$ the horizontal distance is at least $2.15-.167$. Thus the endpoint pole has distance $>1.981$ from the *whole original image*. The fixed open lower grip has diameter at least $2$. Both ratios exceed $.2$ at the original $D_0<9.90$.

The two different intrinsically unlabelled non-$C^3$ image marks are carried by rigid motions on their respective caps. No other such mark is introduced, by the square-root argument and original regularity. Their centers were initially on the same vertical axis; each center is in a small ellipse about its own pole in the original polar plane, with center heights at the corresponding cap base levels. The extra polar bump heights have magnitude at most $10^{-9}$. The terminal upper center gains more than $1.985$ in vertical separation from the fixed lower center by the preceding pole estimate. Consequently their center distance strictly increases. A rigid congruence, even orientation reversing, preserves the unordered pair and its center distance. Compactness after bounding translations gives positive endpoint Hausdorff quotient distance.

## 4. The two distinct obstructions for this clock

At phase one the shallow transition passes through $M=0$ while $|s|>.3145$ in its weak-angle portion. At $\phi=3\pi/2$ one has $g=g'=0$, $\nu=0$ and the initial two coordinate tangents are orthogonal. The relative mixed entry of (3) is $b|s|/(a\sqrt{h^2 C^2+s^2})>.31$. Its sign cannot be changed by improving the radial quadrature. The cross term contains the full constant circulation $abu$, in addition to the normal translation contribution.

For the curvature witness retain $\phi=3\pi/2$ and take the different station $Y=-.013$. This lies in the initial weak part with $.3145<-s<.3146$, $.9491<C<.9493$, $|\alpha'|<2\,10^{-7}$. The symmetric kernel is wholly inside the linear part of the shallow uniform cumulative distribution at this abscissa (one endpoint equality has zero measure). Therefore $m=1-2(.003)/.254$ and $m_Y=2/.254$. Writing $\tau=1/D_b$ in the following terminal estimates yields
$$
 .9259<\tau<.971,\quad .9770<M<.9782,\quad .207<W<.214,\quad
 7.29- .01<M_Y<7.65,\qquad -2.41<M_l<-2.288 .
$$
More precisely $M_Y>2/(1.080\cdot .254)>7.29- .001$ and $W_l=-MM_l/W>10.44$. For the normal computation it suffices that $-.071<q<-.068$, $-3.79<q_l<-3.44$ by $q=(s/(kC))W$ and its derivative, using $W_l<11.40$. From the displayed exact $n$ one obtains $n_z>.99996$, $|n_z'|<.0035$, $0<n_y<.008$, $n_y'>.36$. For the last inequality differentiate $-dq/\sqrt{(1+q^2)(1+\gamma^2q^2)}$: the positive derivative factor multiplying $-d q_l$ is greater than $.98$ in this interval.

At this marked point $R^TF_l=w=\nu n-Q$ and $R^TF_\phi=ae_x$. In the rotating frame the true second derivative is
$$
 R^TF_{ll}=\nu'n+\nu n'-Q'+u(d,0,1)\times w =: v .
$$
Here $w_y=\nu n_y-hC<-.946$, $-.310<w_z=\nu n_z-(h/k)d sW<-.298$, $\nu<-.3070$, $|u|<.05$, and $|w_x|<.070$. The normal with positive vertical component in that frame is $(0,w_z,-w_y)/\sqrt{w_y^2+w_z^2}$, with last component $>.950$ and middle component $<-.295$ (use also $|w_y|<.950$). The vertical second derivative has the lower bound
$$
 v_z=(s'M+s^2M_Y)n_z+\nu n_z'-(h/k)d(s'W+sW_l)+duw_y
 > .3145^2(7.289)(.99996)-.315(.0035)
    +(.997/1.003)(.109)(.3145)(10.44)-.000001>1.073 .
$$
Both $u$ and $w_y$ are negative. For the other component,
$$
 v_y=\nu'n_y+\nu n_y'-hC'+u(w_x-dw_z)
 <.759(.008)-.3070(.36)+.05(.070+.111(.310))+.000001<-.098 .
$$
One may enlarge $.759$ to $.760$ without changing this bound. The actual normal curvature in the material $l$ direction accordingly exceeds
$$
 \frac{.950(1.073)+.295(.098)}{|w|^2}>1.045 ,
$$
using (2) at this longitude to obtain $|w|^2=h^2C^2+s^2<1$. The original outer turn contains opposite horizontal extremities in the long axis at radius at least $k[A+.949 S+1.06(1-\sin(.320001))]$, using the actual exterior turn as an outward parallel of the seed with the nonnegative seed advance. Their horizontal separation is greater than $9.60$. The original R1165 turn uses the terminal angle $\omega=.32+10^{-7}$ in this estimate. Thus the terminal focal radius is below $1/1.045<.960<.1D_0$. This is an obstruction to the actual signed normal tube of the complete field, without any supposition about which remote pair minimizes the reach.

The analytic diagonal restoration here does not satisfy the physical target. The held and grip margins are realized on the same field as the mixed and curvature witnesses. An unmarked or rigidly aligned subset of the surface was not used for these comparisons. A subsequent correction must address both the nonzero angular circulation and the shallow true curvature; unchanged fully rigid poses on both open channel collars additionally retain the exact obstruction in R1177.
