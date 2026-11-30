# R1173. A whole-sphere short macroscopic motion on the spatial R1165 metric, with an exact rank-one deficit and the full normalized two-sided tube

Use the complete actual initial marked sphere $F_0$ of R1165 and its original metric $g_*=F_0^*e$. This article changes the entire movie after its initial frame. The outer turn has one world pose at every longitude; the lower and upper cap poses are different. All five original charts, all angular positions in both channels and both marked poles are filled by one $C^2$ map. Every material tangent vector is short with respect to $g_*$. In coordinates using the original true world height as a transverse variable the two entries involving the other coordinate agree exactly with $g_*$. Everywhere, including where such a chart degenerates, the complete deficit has the tensor formula (6) below. The initial diameter is below $9.90$, the reach is at least $1$ at every phase, the pointwise fixed open grip has diameter at least $2$, the whole-image held displacement exceeds $1.9997$, and the endpoint quotient distance modulo all Euclidean isometries is positive.

The physical residual is substantial. Its relative operator norm is below $.101$ at all phases but exceeds $.098$ at a real terminal station. The advantage over R1165 and R1169 is the sign and rank throughout the complete original metric, the two exact entries on both entire moving channels, and the common three-dimensional return. Shortening every material path, or restoring its missing length in a fourth ambient coordinate, does not give the requested near-isometry in three dimensions.

## 1. The fixed sphere and available depth

The constants are those of R1165: $A=1.37$, $S=2.85$, $a=.32$, $R=1.05$, $\delta=10^{-7}$, $\eta=10^{-6}$ and $\omega=a+\delta$. The original pre-affine lower channel is $(r(l),Y(l))$ with $r'=C=\cos\alpha$, $Y'=s=\sin\alpha$, $r(0)=A$, $Y(0)=0$, and
$$
 \alpha(l)=\Theta(l-2.51)+\delta(2P_7(l/S)-1),\quad 0\le l\le S.
$$
Here $\Theta$ is the original even-kernel smoothing of the clipped line of slope $1/R$, and $P_7$ the clamped septic. There is one interior zero $l_z$ of $\alpha$. Write $Y_m=Y(l_z)$ and $D=-Y_m$ for the depth; $D$ without a subscript in the auxiliary scalar formulas below means this depth, not the diameter. Direct integration of the clipped angle gives
$$
 \big|D-[(2.51-Ra)\sin a+R(1-\cos a)]\big|<.00001,\qquad
                  .736<D<.739 .                                 \tag{1}
$$
In fact the sup angle change from convolution and weak clock together is at most $\eta/R+\delta$. Consequently the change in *minimum value* of the integrated graph is bounded by $S(\eta/R+\delta)$ without differentiating the minimizer. The radius is increasing. On the lower channel at phase zero the true affine and spatially pre-bent coordinates are
$$
 (X,V,z)=(1.003\,r\cos\phi,\ .997\,r\sin\phi,\ Y(l)-g(V)).
$$
The letter $V$ here is a physical horizontal coordinate. The R1165 fixed one-dimensional function has $|g|<.000108$, $|g'|<.000022$, $|g''|\le .54$, the last derivative supported in $|V|<.0851$. The upper channel is the reflection of this formula about $z=H_0/2$, $H_0=J+2Y(S)$, where $3.711<J<3.716$ and $-.684<Y(S)<-.682$. The complete turn is the original R1165 chart with its actual $S_z(Z)g(V)$ variation. The marked caps, their unequal poles and the pointwise grip are also kept.

On the original descending strong front, from the start of the clipped-line transition through $l_z$, the depth above the minimum obeys
$$
        |Y(l)-Y_m-R(1-\cos\alpha(l))|<.00001 .                  \tag{2}
$$
For the unsmoothed, unperturbed linear section this follows by integration. The sup bounds just used for $Y$ and its minimum and the bound $R|\cos\alpha-\cos\alpha_{\rm clip}|\le R(\eta/R+\delta)$ give (2), including the extra smoothing interval of length $\eta$ at its start. On that start interval $Y-Y_m$ lies between $.0531$ and $.0536$. Before it $\alpha' \le 2\delta\max P_7'/S<2\cdot10^{-7}$; after it up to $l_z$ the derivative differs from $1/R$ by at most $2\cdot10^{-7}$. In the smoothing interval the derivative lies between zero and $1/R+2\cdot10^{-7}$.

## 2. One scalar contraction with unit end displacement

We specify a smooth function $m(z)\in[-1,1]$, equal to one both near the upper entrance and the bottom of the valley. All transitions can be taken $C^\infty$ by the explicit smoothing rules below. Use $d=-z$ at the shallow end and $x=z-Y_m$ at the deep end.

At $d\le.007$ take $m=1$. On $.007<d<.267$ decrease from $1$ to $-1$ using twice the cumulative of a nonnegative symmetric bump of unit total mass on that interval. Use, for instance, the convolution of the uniform probability distribution on $[.007+.003,.267-.003]$ with the normalized even bump proportional to $\exp(-1/(1-(w/.003)^2))$ on $|w|<.003$. Then $|m'|<7.88$, and the integral of $1+m$ from $d=0$ to $.267$ is $.274$. The number includes the entrance rectangle of width $.007$. Take $m=-1$ beyond this transition until the deep formula begins.

For the deep formula average the following profiles over $h\in[.008,.010]$ with a smooth unit-mass bump vanishing to all orders at both ends:
$$
 m_h(x)=\begin{cases}
             1,&x\le h,\\
             -.82+1.82\sqrt{h/x},&x>h.
          \end{cases}                                           \tag{3}
$$
Denote the average by $m_b(x)$. It is smooth, nonincreasing and satisfies, for $x\ge0$,
$$
 - .82\le m_b+2x m_b'\le1,\qquad |m_b'|\le114 .
$$
These follow on each side of each breakpoint before averaging; continuity gives no delta mass in its first derivative. Keep $m=m_b$ up to $x=.065$. To reach $-1$ smoothly by $x=.205$, prescribe $-m'$ thereafter. Let $U$ rise smoothly from zero to one on $[.065,.075]$ and $V_1$ rise in the same way on $[.195,.205]$, both clamped and flat outside. For example use the cumulative of the normalized smooth even bump rescaled to each interval. Take
$$
 -m'=(1-U)(-m_b')+k U(1-V_1),\qquad
 \int_{.065}^{.205}(-m')=1+m_b(.065).
$$
The denominator for $k$ exceeds $.120$ and $1+m_b(.065)<.895$. The known first term has integral below $.056$, less than $1+m_b(.065)$, so $0<k<7.46$. Both terms form a bounded interpolation; $|m'|<7.5$ here. Extend by $-1$ at $x\ge.205$ until meeting the shallow prescription. The two transitions are disjoint by (1).

The displacement at full bare strength is
$$
 D_b=\int_{Y_m}^0 (1-m(z))\,dz>1.03 .
$$
To check the margin, subtract the losses from $2D$. The shallow loss is $.274$. On $[0,.065]$ the integral of $1+m_h$ is $.18(.065)+3.64\sqrt{.065h}-1.82h<.087$, increasing for the indicated $h$. On $[.065,.205]$ use $1+m\le\min(.895,7.5(.205-x))$. Its integral is at most $.895(.14)-.895^2/15<.073$. Thus $D_b>1.472-.274-.087-.073>1.03$. Also $D_b\le2D<1.478$.

For $0\le t\le1$ put $\tau=t^2/D_b$ and define the scalar function
$$
 f_t(z)=z+\tau\int_0^z(m(\zeta)-1)\,d\zeta,\qquad
 f_t'(z)=m_t=1+\tau(m-1).                                      \tag{4}
$$
At the shallow end $f_t(z)=z$; at every $z\le Y_m+.008$ it equals $z+t^2$. These are open constant-derivative collars. On the entire real line $|m_t|\le1$.

## 3. The closed Cartesian field and its metric

Keep the whole lower cap fixed. On its first channel portion $l\le l_z$ send the **actual original** $(X,V,z)$ to $(X,V,f_t(z))$. Do not replace $z$ by the meridional average. On the remaining lower channel, the entire original spatial turn, and the remaining upper channel $l\ge l_z$, apply the one rigid translation $+t^2 e_z$. On the upper first channel use the true original reflected height $\bar z=H_0-z$ and put
$$
             (X,V,H_0+2t^2-f_t(\bar z)).
$$
Translate the complete upper cap by $2t^2 e_z$. The cap collars are unchanged up to these rigid motions, since the original lower inner mouth at $l=0$ has height $-g(V)\ge-.000108>-.007$. On the *entire* circle $l=l_z$ one has $|z-Y_m|<.000108$ in lower coordinates and likewise in the reflected upper coordinates. Thus one formula on each side of each cut is exactly the same rigid motion throughout a material neighborhood, including both positional derivatives of order two. The far-mouth and turn seams retain their actual original two-jets in one common rigid frame. The disk centers use their original Cartesian pole charts. These facts prove joint strong $C^2$ continuity and actual azimuthal periods on the original sphere; no new meridional labels have been introduced.

On the lower changing piece its derivative and squared metric are exactly
$$
       dF_t=(dX,dV,m_t\,dz),\qquad
       g_*-F_t^*e=(1-m_t^2)\,dz\otimes dz .                    \tag{5}
$$
The upper formula has the identical deficit with $d\bar z$ in place of $dz$. Elsewhere the deficit vanishes. In particular, globally in all charts, the relative spectral norm is
$$
       (1-m_t^2)\,|\nabla_{g_*}z|^2                             \tag{6}
$$
on the active regions. In any regular $(q,z)$ chart both the $qq$ and $qz$ entries are precisely the original ones. Every initial path gives an upper bound for the actual chord of its material ends at the corresponding phase. This holds also for crossed longitudes, for routes traversing any collection of the pieces, and for paths revisiting a seam. It resolves the wrong-sign distance requirement for the incompatible opposite-side poses of R1169 without constraining an intermediate angular slice to be rigidly tilted.

The original graph slope with respect to $(X,V)$ has norm at most $\tan\omega/.997+.000022<.3332$. Thus (6) is below $.101$ by the graph identity $|\nabla_g z|^2=|\nabla_{\rm plane}z|^2/(1+|\nabla_{\rm plane}z|^2)$. At the final phase $1/D_b>1/2$. In the shallow transition $m_t$ therefore crosses zero. At $V=0,\phi=0$ this real station is on the initial weak plateau: $Y(l)\in[-.267,-.007]$ implies $l<.86$, well before the strong front. There
$$
 |\nabla_{g_*} z|^2=\frac{\sin^2\alpha}{1.003^2\cos^2\alpha+\sin^2\alpha}>.098 .
$$
This uniformly short field does not improve the maximum full error of R1165. It concentrates the *complete* error in the single intrinsic direction (6), leaving both full-circle mixed and tangential equations along the real height levels already satisfied.

## 4. A bound for the axisymmetric comparison with a frozen transverse height

For estimates first consider at any particular longitude the reference meridional curve *before* the horizontal affine map, with any constant height adjustment $g_c$, $|g_c|\le .000108$, on an active piece:
$$
                 (r(l),f_t(Y(l)-g_c)).
$$
Its slope in the original arclength parameter is $(C,m_t s)$, with $m_t$ evaluated at $Y-g_c$. Its absolute meridional curvature is the absolute value of
$$
 \frac{m_t\alpha'+m_t' C s^2}{(C^2+m_t^2s^2)^{3/2}}.          \tag{7}
$$
Here $m_t'$ denotes derivative with respect to its *height* argument. Since $|s|<.315$, $C>\cos(.321)>.948$, and in fact $C>.949$, one has
$$
    \frac{|m_t|}{(C^2+m_t^2s^2)^{3/2}}\le1 .
$$
Differentiate with respect to $|m_t|$ to get a positive factor $C^2-2m_t^2s^2$. On the shallow weak region $|m_t'|<7.88$; hence (7) has magnitude below $.88$, using $s^2/C^2=\tan^2\omega<.111$. The same bound holds on the deep weak part $x\ge.0531$, since there the raw derivative before $.065$ is bounded by $.91\sqrt{.010}/(.0531)^{3/2}<7.5$, and the later transition has the bound already computed. A weak interval with $m_t'=0$ is immediate.

On the original strong front, $x=Y-g_c-Y_m$ differs from $R(1-C)$ by less than $.000118$ by (2). Here $m_t'\le0$. The positive part of (7) is at most $\alpha'<.953$ by the preceding monotonicity. For the negative part use
$$
 C s^2=C(1+C)(1-C)\le 2(x+.000118)/R .
$$
When $\alpha'=1/R+e$, $|e|\le2\cdot10^{-7}$, the numerator of (7) is at least
$$
 R^{-1}(m_t+2x m_t'-2(.000118)(114))-2\cdot10^{-7}
 \ \ge\ -(.82+.027)/R-2\cdot10^{-7}.
$$
The possible $x<0$ lies in the constant $m_t=1$ core. For $x\ge0$ in this range the lower bound $m_t+2xm_t'\ge-.82$ follows also at intermediate phases by convex combination. Dividing the last estimate in absolute value by $.949^3$ costs less than $.946$. In the little entry smoothing interval $\alpha'$ varies from essentially zero to $1/R+2\cdot10^{-7}$. At the zero endpoint the derivative term has magnitude less than $7.6\tan^2\omega<.844$ by (2) and the raw formula near $x=.053$. At the other endpoint the strong argument applies. Linearity of the numerator in $\alpha'$ at a given $(\alpha,x)$ bounds every intermediate value. The bottom of the valley and all later portions carry the reference rigid motion. Consequently the absolute meridional curvature throughout each of these frozen-offset model evaluations is below $.954$. The angular principal curvature of the corresponding surface of revolution is at most $|\tan\omega|/r<.333/1.37<.244$ on the channels.

In particular, take $g_c=0$ on the active regions to define an axisymmetric whole comparison before applying $L=\operatorname{diag}(1.003,.997,1)$. Use the original pre-affine caps and turn in their indicated rigid poses. The old pre-affine meridian and angular curvature bounds on the inactive pieces are those of R1165. The entire signed normal product has radius $1.04$ on this axisymmetric field, as one can check directly. For any signed distance $|v|\le1.04$ the shifted channel radii increase strictly with $l$, since $r'>0$ and $1-v\kappa>0$ in the meridional normal orientation. The two shifted branches have equal radii at equal labels; their vertical gap is
$$
 J+2(Z_t(S)-Z_t(l))-2v\,r'/\sqrt{r'^2+Z_t'^2}
$$
up to the common normal sign convention, where $Z_t$ denotes the lower comparison height. On $l<l_z$ the original slope is negative, so $Z_t'\ge Y'$, and beyond this part it equals $Y'$. The tail integral is at least its original value, which is at least $Y(S)>-.684$. Thus the displayed gap is strictly positive. The offset cap radii and the turn match their channel mouths and stay respectively inside and outside them as in R1165; the opposite caps have gained separation and the turn merely translates. This proves simplicity at each offset. Regularity, local nesting and compact continuation give disjointness at different signed parameters just as in R1165 §1. The ordinary polar charts give the two regular endpoints. After applying $L$, the two-sided tangent-ball inequality yields the same uniform baseline radius
$$
                         R_b=1.04(.997)^2/1.003>1.0306 .         \tag{8}
$$

## 5. The actual spatial pre-bend, short and long ordered pairs

We give the details since a vertical stroke by itself does not preserve reach. On a channel at a marked point, freeze $g_c=g(V)$ in §4 and compare that intermediate surface, after $L$, to the *actual* position. Locally the difference is a vertical graph shear, with height function on the world horizontal plane
$$
 \chi(X,V)=f_t(Y(l(r))-g(V))-f_t(Y(l(r))-g_c).
$$
At the selected point the differential is $-m_t g'\,dV$. The Hessian there is
$$
   -m_t g''\,dV^2-2m_t'g'\,dV\mathbin{\odot}dY+
                         m_t'(g')^2\,dV^2,                     \tag{9}
$$
where $Y$ in $dY$ is the undistorted original meridional height and $\odot$ is symmetrization. Its world horizontal differential has norm below $\tan\omega/.997<.3332$. Thus all of (9) except the first rank-one term has operator norm less than $.00168$. The shear derivative differs from the identity by less than $.000022$ at the chosen point. The pre-affine orthonormal meridional-angular basis from §4 after applying $L$ has $dV$ components of magnitude at most $|V|/r$ and $.997$: in the first bound the factor $C/\sqrt{C^2+m_t^2s^2}$ is at most one. On support of the first term, $|V|<.0851$. The original shape form in this basis acquires a positive scalar at most $1.003(1+.000022)$ by the normal transformation rule for the composed derivative. Therefore a componentwise absolute upper bound for the resulting symmetric second-form matrix, before the $.00168(1.003)^2$ remainder, has diagonal entries below $.960$ and $.783$, and off diagonal below $.034$. Indeed the first includes $.954(1.003)(1+.000022)+.54(.0851/1.37)^2$, and the second includes $.244(1.003)(1+.000022)+.54(.997)^2$. Adding the remainder and dividing by the metric lower bound $[.997(1-.000022)]^2$ puts the true operator norm below $.984$. With $g''=0$ the estimate only improves. The unchanged caps and rigidly translated original turn have their actual original absolute curvature bound below $.980$ from R1165 §3. Hence $.984$ controls the entire signed shape operator in every phase.

For the long-pair comparison now use (8) with $g_c=0$, not the pointwise frozen intermediate graph of (9). Positions differ by at most $\delta_p=.000108$ everywhere. On an active graph the derivative of this vertical difference with respect to the same world $(X,V)$ coordinates is bounded by
$$
 .000022+.000108\,\sup_{\zeta}|m_t'(\zeta)|\,|\nabla Y|.
$$
The intermediate $\zeta$ is between $Y$ and $Y-g(V)$. One must not take the independent suprema $114$ and $.3332$ in the deep window. Within the full front (2) gives
$$
 |\nabla Y|\le \frac{1}{.997\,C}\sqrt{2(x+.000118)/R},
 \quad x=\zeta-Y_m .
$$
For $x<.008$ the derivative vanishes; on $[.008,.010]$ use $|m_t'|\le .91/x$, by averaging only $h\le x$ in (3). On $[.010,.065]$ use $.091/x^{3/2}$. In both cases $|m_t'\nabla Y|<16$ by the displayed estimate, whose maximum after substitution occurs at the left endpoint of each bound. Off the strong front the slope is below $.3332$ and the shallow and deep weak derivative bounds are below $7.88$; on the small clipped entry seam either bound works. In particular the differential of the actual-minus-baseline position, measured on baseline unit tangents whose horizontal projections have norm at most one, is below $.00176$. On the inactive pieces the actual vertical change relative to the baseline is $S_z(Z)g(V)$ as on the initial reference, transported by translation. Its tangential derivative is bounded by $.000022+2.28(.000108)<.00027$. These estimates apply on both seam sides. We may use the conservative global derivative error $\delta_1=.0020$.

The actual surface is embedded. On both channel and cap graphs the horizontal labels are unchanged, and the two opposite sheets are vertically separated by more than $2$ before the tiny pre-bend correction. The turn and its two immediate mouth neighborhoods are one translated original embedded surface. Its strictly exterior radii except at the two mouths exclude all points at smaller channel radii. The unchanged true polar charts cover the ends.

The unit oriented normals of the actual and baseline surfaces at matching material points differ by at most $2\delta_1/(1-\delta_1)$ (project a unit perturbed normal on the old tangent plane, then use the continuous orientation). For old chord $d\ge.80$ the absolute two-sided ordered normal-chord ratio is therefore at most
$$
 \frac{d^2/R_b+4\delta_1d/(1-\delta_1)+4\delta_p}
      {(d-2\delta_p)^2}<1 ,                                    \tag{10}
$$
by (8), with the largest bound at $d=.80$. For $d<.80$ project the straight old chord onto the baseline sphere: it stays within distance $.40$ and the projection derivative is at most $(1-.40/R_b)^{-1}$. The actual intrinsic distance is thus at most $(1+\delta_1)d/(1-.40/R_b)<1.32$. A true minimizing arclength geodesic in the actual sphere has world curvature $\le k=.984$. Its length $h<1.32$ satisfies $kh<\pi/2$. Integrating tangent projections onto the middle tangent gives chord length at least $2\sin(kh/2)/k$; projection onto either initial unit normal gives normal displacement at most $(1-\cos(kh))/k$. Their ratio $2|\text{normal displacement}|/|\text{chord}|^2$ is at most $k$. With (10) this proves the actual reach bound $1$ for both signs and every pair, including pairs on different pieces.

## 6. Whole-image displacement, shape and the unsolved spatial correction

The actual upper pole at $t=1$ lies two units vertically above its old height $Z_P=H_0-h+10^{-9}$, with $0<h<.121$. Its horizontal radius is zero. At world horizontal radius $\rho<1$ any initial upper point is on the flattened disk, since its pre-affine radius is below $1/.997<1.01$. Its height is at most $Z_P+.000108$. Lower-head points there lie below it. For $1\le\rho\le1.5$, the initial top height exceeds $Z_P$ by at most
$$
 .121+\tan\omega\,(1.5/.997-1.37)_++ .000108<.167 .
$$
Thus the squared distance exceeds $1+(2-.167)^2>4$. For $1.5\le\rho<2$ use the upper excess $.121+\tan\omega(2/.997-1.37)+.000108<.334$, giving squared distance above $1.5^2+(2-.334)^2>4$. These height bounds follow from $|dY/dr|\le\tan\omega$ and the taper maximum; no turn occurs within radius $2$. Larger radii already give distance at least $2$. Hence the terminal pole's distance to the whole initial image exceeds $1.9997$. Its normalized held distance exceeds $.2019$ by $D_0<9.90$. The original long planar lower open grip of diameter at least $2$ remains pointwise fixed. The two distinct non-$C^3$ ellipse marks remain isometrically intact with center distance changed by $2$; no additional third-normal-derivative jumps are created by the smooth scalar profiles. They are label-independent *image* features as in R1165, so the full Euclidean quotient distance is positive, also allowing reflections.

The remaining correction has an exact algebraic size. For example it can be realized on the closed surface in **four** Euclidean coordinates: add to the lower field on its changing chart the primitive $k_t(z)$ with $k_t'= \sqrt{1-m_t^2}$, zero near the shallow entrance. Extend by its constant deep value across the entire central block. Use $k_t(\bar z)$ on the upper chart and zero on the upper cap. Its contribution $dk_t^2$ is exactly (5), with genuine common values and open collars at every seam. A smooth square root can be taken on the active interval with the flat cutoff ends here (alternatively the first-derivative identity follows directly from the continuous nonnegative square root). This observation localizes the loss to one physical length function. It does not supply an extra normal direction inside $\mathbb R^3$. For the actual Euclidean three-dimensional problem the spatial level curves or their developing frames must compensate this scalar while preserving the two length identities, true closed return and tube. Improving the discretization of the fixed field (4) cannot remove its $.098$ terminal deficit.
