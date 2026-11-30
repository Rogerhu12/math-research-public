# R1183. Periodic parabolic reconstruction on both moving caps and the entire closed turn

Keep the actual R1165 spatial sphere and its one fixed initial metric. The construction below moves both marked caps, starting with the exactly isometric nonrigid spatial disk motion of R1165. It gives a single closed, strongly $C^2$, embedded movie throughout the original two-unit separation change. On every chart, the circumferential metric and the mixed metric agree exactly with their initial entries. This includes both originally pre-bent strips, both entire tapers and channels, the actual nonplanar turn with its original height switch, and the poles. There is no prescribed rigid exit pose on either channel. The outermost horizontal curve of the turn is an output function.

The only remaining metric entry is a specified scalar normal-speed error. For the particular imposed height in this paper its magnitude exceeds eight percent of the initial radial diagonal at a terminal station. This last estimate uses the complete angular period and permits arbitrary horizontal positions with strictly convex projected latitudes there. The moving exact disk cores, fixed open grip, whole-image held displacement, positive Euclidean quotient displacement, and existence of a positive two-sided tube refer to this same movie. Its normalized target-size tube remains unproved.

## 1. A true moving inner disk at each end

Use $k=1.003$, $h=.997$, $A=1.37$, $S=2.85$, the original $r'=C=\cos\alpha>.949$, $Y'=s=\sin\alpha$ from R1165, and $V=hr\sin\phi$. In the radial construction $r$ denotes the pre-affine horizontal radius, which increases from zero through the lower taper and channel and on to the radial maximum of the turn. Write
$$
 x_0=(kr\cos\phi,hr\sin\phi),\qquad z=z_{\rm ref}(r)-g(V)
$$
on the entire lower cap outside the polar mark and through the channel. The taper height $z_{\rm ref}=Z_c(r)$ is flat for $r\le1.01$; on the channel it is $Y(l(r))$. Both satisfy $|(z_{\rm ref})_r|<.333$. The fixed $g$ has $|g|<.000108$, $|g'|<.000022$, $-.54\le g''\le0$, with $g''$ zero outside the original two strips near $.045,.085$. The marks at radii $.015,.019$ have different semiaxes and lie in the portion where the pre-bend and the following angular deflection are identically zero.

Use the nonrigid cross-section already given in R1165 §2. At phase $t\in[0,1]$ rotate $(1,-g'(v))$ in its own oriented plane through angle $-2\,10^{-5}t^2P_7((v-.025)/.1)$. Denote its two components by $\eta_t'(v),\zeta_t'(v)$ and take primitives zero at the origin. Let $\Delta_t(v)=\zeta_t(v)+g(v)$. Then
$$
 |\Delta_t'|<.000021,\qquad |\Delta_t''|<.000440,\qquad
 |\Delta_t(V)|<.000087\quad (|V|\le4.10).
$$
The derivative bounds follow directly from $|(P_7((v-.025)/.1))'|<21.88$ and the bounds for $g$. On the flat core the moving field is $(kr\cos\phi,\eta_t(V),Z_c(0)+\zeta_t(V))$, with the original small polar mark added unchanged. Its two-coordinate metric is exactly $dX^2+(1+g'^2)dV^2$ away from the mark. On the mark and the original long planar open grip it is the original map. The cap bends at every $t>0$, as its directrix curvature changes where the angular deflection has nonzero derivative. Use the reflected bending of the upper core with its own original mark and with the vertical translation $2t^2$.

On the lower taper and channel prescribe the height
$$
 Z=f_t(z)+\chi(l)\Delta_t(V) .                                               \tag{1}
$$
Here $f_t$ is the true R1173 §2 scalar, with $f_t'=m_t=1-t^2(1-m)/D_b$, $1.03<D_b<1.080$, $|f_t'|\le1$, $|f_t''|\le114$. It equals the identity near all initial cap heights and equals $z+t^2$ near the depth minimum. Use the branch $f_t(z)=z+t^2$ on the entire subsequent returning channel segment; the two definitions agree on an open collar. Take $\chi=1$ on the cap and up to $l=.6$, $\chi=1-P_7((l-.6)/1.1)$ between $.6$ and $1.7$, and $\chi=0$ later. Thus $|\chi_r|<2.2$. The original two caps have identical reference heights up to reflection outside the distinct polar marks. Prescribe the reflected height of (1) on the upper taper and channel, with reflecting level $(H_0+2t^2)/2$. On the *entire turn* use its own actual initial height plus $t^2$, including the original $S_z$ switch multiplying $g(V)$. This switch need not be antisymmetric about the middle plane. At every seam (1) already agrees with the specified height on a whole neighboring region in the continuation of the original labels. In particular the moving flat core is an actual two-sided collar at any interior cut near $r=.99$.

## 2. The position equation and a priori bounds for this input

For the initial true lower metric write $E=g_{rr}$, $M=g_{r\phi}$ and $G=g_{\phi\phi}$. Define
$$
 W=(G-Z_\phi^2)^{1/2},\qquad a=(M-Z_rZ_\phi)/W,\qquad Q=W_r-a_\phi.         \tag{2}
$$
For a horizontal position $x$, let $T=(\cos\theta,\sin\theta)$ be the positive unit tangent and $n=(\sin\theta,-\cos\theta)$ its outward normal. With $w=\theta_\phi$ the following actual velocities reconstruct $x$:
$$
 x_\phi=WT,\qquad x_r=aT+B n,\qquad B=Q/w,\qquad
 \theta_r=(a w-B_\phi)/W.                                                   \tag{3}
$$
Indeed $\partial_\phi x_r=(a_\phi+B w)T+(B_\phi-a w)n=\partial_r(WT)$. No material angle has been reidentified across the seam. The identities $|F_\phi|^2=G$ and $F_r\cdot F_\phi=M$ for $F=(x,Z)$ follow directly.

We verify strictly positive actual coefficients over the whole $r\in[.99,r(S)]$ where $r(S)<4.10$. For the initial horizontal ellipses put
$$
 p=(k^2\sin^2\phi+h^2\cos^2\phi)^{1/2},\quad W_0=rp,\quad
 a_0=(h^2-k^2)\sin\phi\cos\phi/p,\quad Q_0=k^2h^2/p^3 .
$$
Here $W_0Q_0\ge .994\,r$ (indeed its minimum divided by $r$ is $h^2>.994$). With subscripts denoting real material differentiation, the cancellations in (2) give
$$
 WQ=\tfrac12G_r-M_\phi+Z_r Z_{\phi\phi}+aW_\phi .                          \tag{4}
$$
For the original projection replace $Z$ by $z$ on the right. This cancels the mixed second derivative of the chosen height; an estimate on its unsigned full Hessian would lose the useful sign below.

Write $m_*=f_t'(z)$, or one on the translated branch. Then $|z_r|<.334$, $|z_\phi|<.000091$, $-.000091<z_{\phi\phi}<9.10$, $|Z_r-m_*z_r|<.000214$, $|Z_\phi|<.000178$. Also
$$
 |Z_{\phi\phi}-m_*z_{\phi\phi}|
 \le114(.000091)^2+.000440(4.10)^2+.000021(4.10)<.00749 .
$$
In the only region where $m_*^2<1$, the underlying channel is descending and $z_r\le .000022$. This uses the branch selection at the actual depth minimum and the constant branch on the cap. Therefore $(m_*^2-1)z_r z_{\phi\phi}>-.000202$: either $z_{\phi\phi}\ge0$ and the only unfavorable $z_r$ is at most $.000022$, or $z_{\phi\phi}<0$ and its magnitude is at most $.000091$. The remaining loss in the product $Z_r Z_{\phi\phi}-z_r z_{\phi\phi}$ is at most $.000214(9.10)+.335(.00749)$. From $W^2-W_0^2=z_\phi^2-Z_\phi^2$ one has $W>.985$, $|W-W_0|<.00000003$, $W<1.004r$. The defining equation for $a$, after subtracting the initial one, gives $|a-a_0|<.00011$ and $|a|<.0063$. Using $WW_\phi-W_0(W_0)_\phi=z_\phi z_{\phi\phi}-Z_\phi Z_{\phi\phi}$ gives $|W_\phi-(W_0)_\phi|<.0026$. Since $|(W_0)_\phi|<.026$, (4) now yields
$$
 WQ>.994r-.006,\qquad Q>.98 .                                               \tag{5}
$$
All estimates include the angular strips in which $g''$ is of order one. The coefficients in (2) and their fixed finite derivatives are uniformly bounded on the compact parameter set; derivative bounds of the narrow strips need not be small.

Start (3) on $r=.99$ with the tangent angle of the true moving disk of §1. Its projected derivative has positive speed and strictly positive turning density. For example the outward curvature numerator of $(kr\cos\phi,\eta_t(hr\sin\phi))$ is $kh r^2\eta_t'-kr\sin\phi\,\eta_t''(hr\cos\phi)^2$. Here $\eta_t'>.99999$, $|\eta_t''|<.00002$, from the actual rotation. Thus this is a simple, strictly convex curve with turning number one, uniformly over the movie.

Differentiating the lifted equation for $\theta$ in $\phi$ and writing $v=w/Q$ gives
$$
 v_r=\frac1Q\partial_\phi\!\left(\frac{v_\phi}{Wv^2}\right)
     +\frac aWv_\phi+c\,v,\qquad
 c=\big[(aQ/W)_\phi-Q_r\big]/Q .
$$
At extrema the diffusion has the required sign. Therefore the positive minimum and finite maximum of the initial $v$ propagate with factors $\exp(\mp \int\|c\|_\infty dr)$. This is a possibly expensive but finite full-width estimate; it is uniform in the physical phase. To see continuation, the bounded positive reciprocal $B=1/v$ satisfies
$$
 B_r=\frac{B^2}{QW}B_{\phi\phi}
       +\left(\frac aW+\frac{B^2}Q(1/W)_\phi\right)B_\phi-cB .
$$
Its leading coefficient is now bounded above and below by strictly positive constants, its drift and source bounded. The interior parabolic Hölder estimate applied before any possible finite last time supplies a common Hölder modulus of $B$. Linear Schauder estimates on smaller cylinders now bound $B$ in $C^{2+\beta,1+\beta/2}$ for a positive $\beta$; the coefficients are Hölder following the previous estimate. This continues the classical solution. Local estimates up to the initial circle are available from the original regular disk data. Equivalently one can smooth the fixed coefficients, keep (5) and the above uniform estimates, and pass to the stated finite regularity. Differentiating in the smooth angular variable and using the equation gives the extra derivatives required for the positional jets; uniqueness and these estimates give continuous dependence on phase in $C^2$ for the position. In detail, $x_{rr}$ uses $B_r$ and $\theta_r$, $x_{r\phi}$ uses $B_\phi,w$, and $x_{\phi\phi}$ uses $w,W_\phi$. For regularity off the polar marks one further radial derivative uses the differentiated linear parabolic equation for $B_r$. Here (4) involves at most one radial derivative of the meridional height and two angular derivatives of the prescribed spatial bend. The third original meridional height jets match at the taper/channel seam, $g''$ and the angle cutoffs have three continuous derivatives and bounded one-sided next derivatives, providing the needed differentiated coefficients. In the terminal region (2) reduces exactly to smooth planar elliptic data. No uniqueness of a merely continuous characteristic vector field is being used.

The cited short-time and interior tools are the quasilinear parabolic existence/continuity theorem on closed manifolds of Mantegazza–Martinazzi, *A Note on Quasilinear Parabolic Equations on Manifolds* (2010), and the Krylov–Safonov parabolic Hölder estimate (*Mathematics of the USSR-Izvestiya* 16 (1981), 151–164), followed by ordinary linear parabolic Schauder regularity. The preceding uniform separation is what permits application on this full interval. Sources: https://arxiv.org/abs/1010.0733 and https://doi.org/10.1070/IM1981v016n01ABEH001283 .

Recover the additive angular constant in the lift of $\theta$ from its equation at $\phi=0$ and the horizontal position from $x_r$ there. Equation (3) then gives the unique same-label solution. In particular $\partial_r\int WT\,d\phi=0$ by periodicity of $aT+Bn$; since its initial value is zero, the reconstructed angular curve has zero translation period at every station. Likewise $\int w=2\pi$ by its divergence equation. With positive $w$ these are regular strictly convex simple curves. The prescribed disk coincides with this solution in the overlapping flat collar by uniqueness of (3). At $t=0$ uniqueness gives the actual initial horizontal position on every chart. The upper marked disk has the same horizontal data and reflected derivative of the lower height outside its mark; its $M,G,W,a,Q$ there are identical. Thus both sides give the same horizontal output at the outer mouth.

## 3. Through the whole original spatial turn

On the open translated part of each channel and the *entire* material turn $(v,\phi)$, the prescribed height differs from the actual original by exactly $t^2$. Hence the horizontal target entries in any material coordinate are just those of the original planar ellipses. Use the smooth $r$ equation $W=rp$, $a=a_0$, $Q=Q_0$ up to the maximum turn radius, including the small central dwell of R1165. The reconstruction is regular for all $r$ in this compact interval; the same estimates apply. Define the world horizontal position on the whole turn by $x(r(v),\phi)$, using this same solved function first in the increasing direction and then in the decreasing direction. Its height is the actual $Z_0(v,\phi)+t^2$, including the true $S_z$ switch. In the $v$ chart $x_v=r'(v)x_r$ and $x_{vv}=r''x_r+(r')^2x_{rr}$. At the maximum $x_v=0$ while the true $Z_v>0$. Indeed the unbent turn angle stays in $[\omega,\pi-\omega]$, $\omega=.32+10^{-7}$, and the original factor is $1+S_z' g+S_z g' V_v/(Z_{\rm ref})_v> .999$ by $|V_v/(Z_{\rm ref})_v|\le h\cot\omega$. This also orders the two distinct original heights at every repeated radius and angle. All mixed and angular metric identities persist at the maximum by the chain rule, where the radial coordinate itself is not a chart. On both mouths the same functions $x(r,\phi)$ and the actual material heights give common two-jets. The original meridional arclength transitions are used at these seams.

The lower projected circles move strictly outward since their outward normal speed is $Q/w>0$. Compact local graph neighborhoods of each Jordan circle give strict nesting for small positive increments and subdivision gives strict nesting throughout. The deformed planar core projection is one-to-one by $\eta_t'>0$. Both channels project with the same positive nesting. The upper and lower heights in the channel remain separated by more than $2$ minus $.000174$: the original R1173 height comparison gives $J+2\int_l^S s m_t(Y)\,dl\ge J+2d_0>2.34$ on the reference label, replacing $Y$ by $Y-g$ costs at most $.000108$ per sheet, and the disk term costs at most $.000087$ per sheet. On the two cap tapers and cores the original $h_P<.121$ bound gives separation greater than $2$. On the turn the repeated projected radius and angle have the height ordering just proved. The common middle circle is regular. This establishes embedding of the complete sphere, including cross-chart pairs.

The terminal upper pole is exactly two units above its original position at the same world horizontal center, as the prescribed disk motion vanishes on the small polar marks. The four original radial comparisons in R1173 §6, which use only the old entire sphere, give terminal pole to whole original image distance $>1.9997$. The initial diameter is $<9.90$; the long lower planar open grip has diameter at least $2$. The two geometrically different polar non-$C^3$ ellipse marks retain their sizes and their center separation increases by $2$. The other charts are $C^3$ off these marks by the preceding regularity and matching. This gives positive endpoint quotient distance including reflections. A common positive two-sided reach follows by the compact strongly $C^2$ embedded chart family and the near-diagonal Taylor and off-diagonal compactness estimates on the two-sided normal chord ratio. Its comparison to $.1D_0$ over the whole movie is not obtained from (5).

## 4. The remaining scalar on the actual field

The sole remaining covariant error on the radial charts is
$$
                  \delta E=Z_r^2+a^2+(Q/w)^2-E .                            \tag{6}
$$
In a returning $v$ chart it is multiplied by $(dr/dv)^2$ where the actual height differs from the initial by a translation. Since $M,G$ are exact, the relative operator norm in a regular radial chart is exactly $|\delta E|/(E-M^2/G)$.

At phase one choose the unique shallow weak-angle station with $m_*(Y)=0$ (here $m_*$ denotes $f_1'$ evaluated at the indicated height). It lies inside the unsaturated linear middle of the shallow cumulative function and before the steep angle front. Throughout the real ring $|f_1'(Y-g)|<.00086$ by the shallow Lipschitz bound $7.88$ and $D_b>1.03$. Therefore $|Z_r|<.00051$, $|a|<.0063$. The real initial $E$ exceeds $1.102$: its planar part is at least $.997^2$, and $|Y_r-g'V_r|>.3311$ by the actual weak angle and its $2\,10^{-7}$ perturbation. Also $W_r<1.004$ at every angle here. Indeed
$$
 WW_r=W_0(W_0)_r+z_\phi z_{r\phi}-Z_\phi Z_{r\phi},
$$
with $(W_0)_r\le1.003$, $|z_{r\phi}|<2.24$, $|Z_{r\phi}|<2.26$ by differentiating (1), $W>.985$ and the earlier angular derivative bounds. If $\delta E\ge-.08E$ everywhere on this ring, (6) gives $Q/w\ge\sqrt{.92(1.102)-.00051^2-.0063^2}>1.006$. But
$$
           \int Q\,d\phi=\int W_r\,d\phi<2\pi(1.004),\qquad
           \int w\,d\phi=2\pi .
$$
This contradicts $Q>0$. At least one true longitude thus has $\delta E<-.08E$. The argument applies to *any* strictly convex horizontally projected full curve with the same prescribed height and the two exact coordinate entries; it is independent of the starting angular curve within that class. It gives no obstruction to an angularly varying vertical speed of substantial amplitude. In particular a height fitted only through the same meridional contraction cannot finish this fixed input by more accurate parabolic integration. A spatially varying height must change (6) while preserving both the angular turning and the translation return; the construction above already accounts for the genuine nonrigid caps, actual full free turn and original metric to which such a correction would be applied.
