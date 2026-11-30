# R938. One common projection from the hard Enneper disk across the two buffered shoulders and the cone

## A projection which separates the actual end circles

Write a spatial point as $(P,z)$, with $P\in\mathbb R^2$. Use the same projection on every moving piece,
$
 \Pi(P,z)=e^{f(-z)}P,\qquad
 f'(t)=\tfrac85\{S_5((t-.13)/.02)-S_5((t-.345)/.01)\},\qquad f(t)=0\quad(t\le .13).
$
Here $S_5$ is the clipped quintic. Its integral on $[0,1]$ is $1/2$. Hence $0\le f\le .336$ and $f(t)=1.6(t-.14)$ on $[.15,.345]$. The yaw action commutes with $\Pi$. For $X=(P,z)$ parametrized by oriented arclength and material angle let $W=X_s\times X_\phi$. Directly expanding its two columns gives
$
 \det((\Pi X)_s,(\Pi X)_\phi)=e^{2f(-z)}[W_z+f'(-z)P\cdot W_h].
$
The projection preserves the physical horizontal azimuth at every nonzero radius.

Use the same double-buffer metric and genuine hard Enneper charts as in *A uniformly regular horizontal projection on the first buffered bridge*. In the present construction use $e=1/2048,w=.02$ for both first-shoulder collars and the tilted end of the second shoulder. Thus the continued arclength is at most $\delta=e+w/2<.0105$. At the first left circle the material radius is less than $.7532$. Since $r_s=1/(1+r^2)$, throughout the continuation $r<.76$. For the entire disk and this collar
$
 |P|^2=(r+r^3/3)^2-\tfrac43 z^2,\quad r+r^3/3<.907.
$
For $0\le t=-z\le .13$ the transformed radius is at most $.907$. For $.13\le t\le .34$ it is at most $g(t)=e^{1.6(t-.13)}\sqrt{.907^2-4t^2/3}$. Differentiate $g^2$ to see that it increases there, since $1.6(.907^2-4(.34)^2/3)>4(.34)/3$. For $t\ge .34$ use $e^{.336}$ times the decreasing square root. Both last bounds are less than $1.15$ at $.34$, using $e^{.336}<1.4$. Positive $z$ costs no dilation. In the physical-angle chart set $k=r^2/3$ and $d=1+2k\cos4\alpha-3k^2>0$. Direct differentiation at fixed physical angle gives
$
 z_r=2r\cos2\alpha\,[1+(4r^2/3)\sin^2(2\alpha)/d].
$
When $f'$ is active, $z<0$ and $z_r<0$. Since $p_r|_\theta>0$ for the unscaled horizontal radius $p$, the projected radius $e^{f(-z)}p$ increases strictly at fixed angle. The map remains a local diffeomorphism at the disk center, where $f=0$.

The entire inclined hard annulus and its two continuations have $.03047<r<.0321$ because $dr/du=[\lambda(1+r^2)]^{-1}$, $38<\lambda<39$, and the actual rims are $63/2048,65/2048$. The bounds for the rotated hard chart in the preceding paper give $1.152<|P|<1.26$ throughout. The explicit tilted height $.16+\lambda[c r^2\cos2\alpha-d_0(r\cos\alpha-r^3\cos3\alpha/3)]$ is positive, using $d_0=2(1/32)/(1+1/32^2)<.063$, $c=(1-1/32^2)/(1+1/32^2)$. Thus $\Pi=P$ on all these charts. Their true polar angular and radial derivatives have strict positive lower bounds there. These comparisons separate the two first-bridge rims at every common azimuth.

## The short cone and its actual finite representation

For the exact complete marked ruling construction use R884, *A full marked transfer of the R877 cone*, §1 (the two displayed material derivative formulas), R895, *A right-hand cone strip and two complete unit-speed shoulders*, §1 (the centered tent integral), and R910, *A short flat component, a wider marked rim and a complete fixed moving metric*, §§1–3 (the actual widened radius, height and longitudinal support). In its generating normal section write $e_o$ for the outward horizontal normal to the directrix and $v$ for the positive vertical speed. The oriented unit surface normal is $(v e_o,-\sqrt{1-v^2})$. The ruling position has horizontal part $P=\Gamma_h+\lambda[-\sqrt{1-v^2}\,e_o+wT]$, where $\lambda\le0$ on the short band. The original marked oval bounds are $D_*>1.198$, $|e_o-e_r|<.108$, $|\Gamma_h-D_* e_r|<.104$, $v>.537$ and $\sqrt{1-v^2}<.844$. Thus
$
 P\cdot e_o\ge\Gamma_h\cdot e_o>1.198(1-.108^2/2)-.104>1.086.
$
The right height satisfies $-.342<Z_c<-.31399$ by R910 §1. On the full cone the rise is $v|\lambda|<.769/8$, so $.2178<-z<.345$ on the entire band, including the right horizontal oval. Consequently the above bracket divided by $|W|$ exceeds $1.6(.537)(1.086)-.844>.08$. The angular tangent of the marked ruling chart, in units of $D$, differs from its generating unit tangent $T$ by less than $.032$; $|P|<1.46$. Hence its polar angle strictly increases, by $\det(P,T)=P\cdot e_o$. Indeed $|F_\phi/D-T|=2|\sin(\delta/2)|<.032$ by R884 §1 and R910 §3. Also $|P|<1.213+.104+\sqrt{1+.4^2}/8<1.46$. The marks wind once by continuation from the oval. R895 §1 and R910 §3 give at the *left* conic boundary the support in the same original material radial direction greater than $1.198(1-.108\pi/4)+.59/8>1.16$. Its transformed radius exceeds $1.16[1+1.6(.2178-.14)]>1.30$. Thus the second tilted rim and left conic rim have a strict common-angle gap.

The R895 executable instead represents the physical cone by finite real Fourier ring positions and common quintic Hermite radial interpolation. In particular it obtains the radial unit tangent at each ring by normalizing a different Fourier series, and subtracts the radial tangent component of the second radial jet before interpolation. Apply the preceding projection formula directly to **this** position and its true derivatives. A sufficient set of finite-representation bounds is
$
 .15<-z<.345,\quad W_z+1.6P\cdot W_h>0,\quad
 \det(P,P_\phi)>0,\quad
 |P|e^{1.6(-z-.14)}>1.27\ \text{on the left continued collar}.
$
Check winding once on one edge by $\Re(e^{-i\phi}P)>0$ on that edge. The entire physical band is covered by its every true radial Hermite cell and angular interval. The same first cell polynomial may be evaluated slightly to the left of the original knot, avoiding an arbitrary new boundary germ. If the strict inequalities hold on the closed cone and the strict radius gap holds on its left boundary, continuity and compactness give a common positive continuation length. An interval cover can select it by original binary coefficients; without that cover the numbers proved above pertain to the exact ruling field. No prior radius or macro score is transferred between these representations.

## Complete bridges, arbitrary heights and the remaining shell

Use precisely the two-mark, fixed-physical-azimuth polar interpolation of the preceding first-bridge paper, now for $\Pi X$. On the second bridge its left germ is the true tilted continuation and its right germ the conic continuation just described. Use collar widths fitting the verified continuation lengths. With unequal widths set
$
 a_j(x)=\int_0^x\chi_j,\quad
 v(x)=\frac{x-a_l(x)+a_r(L-x)-\delta_r}{L-\delta_l-\delta_r}.
$
The collars are disjoint and the denominator is positive. At each common physical angle the radial blend has strictly positive derivative: its three terms are $(1-\sigma)(p_l)_u\chi_l$, $\sigma(p_r)_u\chi_r$, and $\sigma_v(p_r-p_l)(1-\chi_l-\chi_r)/(L-\delta_l-\delta_r)$. Here $p_j$ are the **transformed** radii, $\sigma$ is any positive-density endpoint-preserving weight of the preceding paper, and all derivatives are at fixed physical angle. On either open hard collar one of the first two terms alone is positive. Between them the positive terms cover every point. The genuine lifted angular map has positive derivative and degree one, including its periodic free perturbations. Keep any common $C^2$ height $Z$ matching both actual germs, and define the actual Cartesian position by
$
 Y=(e^{-f(-Z)}p(\cos\psi,\sin\psi),Z).
$
This exactly recovers both hard fields on the open collars. Composing with the original positive material clock preserves all six common jets, including the mixed derivative. On both shoulders, the disk, tilted annulus and short cone the same projection now maps concentric material pieces to nested simple star-shaped domains with disjoint interiors. Increasing radial profile at each angle gives a single embedded physical disk through the **right conic circle**. Compact positive projected determinant and bounded projected derivative give a positive minimum intrinsic singular value away from coordinate polar singularities, where instead use the Cartesian chart of the hard center. For example $\|d\Pi\|\le e^{.336}\sqrt{1+1.6^2|P|^2}$, so a lower projected singular bound divided by this quantity is valid for the actual physical position.

The remaining exterior shoulder, the stationary marked body, and all their pair contacts require the original true observations. The fixed target functions on all three shoulders, all phase parameters and the two material meshes are retained. This projected construction removes a geometric obstruction to regularity and self-intersection on two entire shoulders. Quantitative normal-ball clearance on the warped physical graph, all three target Gram tolerances and the held-set movement still have to be established on this actual input.
