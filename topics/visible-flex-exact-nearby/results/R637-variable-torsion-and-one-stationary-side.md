# One stationary open side along a curve of variable torsion

**R637.** Let a smooth simple closed space curve parametrized by arclength have a smooth periodic positively oriented orthonormal frame satisfying
$$
 T'=kN,\qquad N'=-kT+\tau B,\qquad B'=-\tau N,\qquad \tau>0 .
$$
Here $k$ is signed and may have zeros. Suppose $k$ has both signs. Put $q=\tau'/\tau$ and
$$
 V=-\tau^2/2-q'/4+q^2/8.
$$
If $\tau$ is constant, or if $V$ is nonzero at some zero of $k$, then for every integer $m\ge2$ the conclusion of [the one-sided theorem](R636-one-sided-isometric-bending-on-a-fixed-open-half.md) holds along this very curve. In particular there is no condition that the integral of $k$ vanish. The normal of the annulus on the core is $B$. The fixed half can be chosen on either side. The nontrivial deformation need only be $C^{m+1}$ across the seam, with smooth fixed metric.

## Selecting the two free normal jets

For a positive periodic $H$ satisfying $\int kH/\tau=0$ let
$$
 w=\tfrac12(kH/\tau-q),\qquad h' =wh,\quad h(0)=1.
$$
The positive function $h$ is periodic. We want
$$
 J=\overline{h(kq/2+HV/\tau)}\ne0,
$$
where the bar denotes the normalized arclength integral. Such $H$ exists. For constant $\tau$ every admissible $H$ works. In general, first take any positive smooth $H$ with this moment zero, by adding a nonnegative bump where $k$ has the opposite sign from the initial moment. If needed vary this $H$ additively. At a zero of $k$ with $V\ne0$ take a nonnegative bump of integral one on a shrinking interval. Subtract a multiple of a fixed bump supported where $k\ne0$ to make the variation have moment zero as well. The multiplier tends to zero; the variation of $\log h$ tends uniformly to zero because the integral of the absolute value of $k$ times the varying bump tends to zero. Thus the first variation of $J$ tends to the nonzero value of $hV/\tau$ there divided by the period. Fix one sufficiently small interval, then take a sufficiently small scalar multiple of the variation so that positivity persists and $J\ne0$.

Use the smooth actual surface with the prescribed $H=n|_0$ and freely chosen $P=n_v|_0$ in the notation $l,M,n$ of R636. Its construction there, by a quadratic and a cubic normal term followed by intrinsic Fermi coordinates, applies unchanged. The metric is $dv^2+A^2ds^2$ and the seam data are
$$
 A=1,\quad A_v=-k,\quad A_{vv}=\tau^2,\quad
 l=0,\quad M=\tau,\quad K=-\tau^2 .
$$
Let $d=A\sqrt{-K}$, $x_*=-l/(M+d)$, $y_*=-(M+d)/n$ be the exact reference quantities. The two Codazzi equations of [R635](R635-exact-continuous-isometric-annuli-with-a-pinned-nonplanar-circle.md) give on the seam
$$
 l_v=\tau'-kH=-2\tau w,\quad M_v=H'+k\tau,\quad
 l_{vv}=H''+2k'\tau+(2k^2+\tau^2)H-kP.
$$
Differentiating $d^2=M^2-ln$ gives $d_v=H'+k\tau+wH$. Thus for $x_*=wv+w_2 v^2+O(v^3)$ and $y_0=y_*|_0$,
$$
 2w_2=-\frac{l_{vv}}{2\tau}-w\frac{2H'+2k\tau+wH}{\tau},
 \qquad y_0=-2\tau/H.
$$
The coefficient $c=\overline{hw_2}$ depends affinely on $P$ with linear part $\overline{hkP/\tau}/4$, a nonzero functional. Choose $P$ once for all so that
$$
 c=\frac{J}{(m+2)(m+3)}.
$$
The periodic coordinate $r=v/h+\beta(s)(v/h)^2$, $\beta'=c-hw_2$, normalizes the fast radial speed to $cr^2+O(r^3)$. The slow radial speed starts at $b_0=y_0/h$, never zero.

## An exact divergence identity for the linearization

Use $F,D,W,B_1^g=A_v/A,\lambda$ as in the slope equation of R635 ($B_1^g$ denotes its metric coefficient $B$, not the frame vector). Write $X=\partial_s+x_*\partial_v$, $Y=\partial_s+y_*\partial_v$. Put
$$
 G=\frac{(y_*-x_*)^2}{A(-K)^{3/4}}>0 .
$$
Then
$$
 F_y(x_*,y_*)=X\log G-2\partial_v x_* .
$$
Indeed $X\log|y_*-x_*|=D+(x_*+y_*)B_1^g+2\lambda_s+(x_*+y_*)\lambda_v+\partial_v x_*$ by subtracting $Yx_*=F(y_*,x_*)$ from $Xy_*=F(x_*,y_*)$ and correcting the transport direction. Subtracting $X\log(A(-K)^{3/4})$ from twice this identity gives the claim.

For the errors put
$$
 y-y_*=g(s)\eta,\qquad x-x_*=r\chi,\qquad g=G(s,0)/h^2 .
$$
Thus the fast equation for $\eta$ has no zeroth-order diagonal coefficient at the seam. Its coefficient at the next order, in undivided station transport form, is
$$
 A_1=h[(\partial_v\log G)' + w\partial_v\log G-4w_2]_{v=0},
 \qquad \overline{A_1}=-4c.
$$
This follows by differentiating the identity and using $h'=wh$. It is essential here that $g$ need not be constant.

Write $B_*^{\rm lin}$ for the coefficient of $r\chi$ in this equation before dividing the original error by $g$, and $D_*^{\rm lin}$ for the coefficient of $g\eta$ on the right in the leading slow relation $(j+1)\chi_j=D_*^{\rm lin}g\eta_j+\text{known}$. Then
$$
 B_*^{\rm lin}=6k\tau/H+2w+3H'/H-q/2-2\tau P/H^2,\qquad
 D_*^{\rm lin}=hkH^2/(4\tau^2).
$$
In fact $\lambda_s=q/2$, $\lambda_v=k+(wH+H')/(2\tau)$ at the core. The first expression is $F_x(0,y_0)-y_{*,v}$, the second $(F_x(y_0,0)-w)/b_0=(-q/2-w)/b_0$. The two reciprocal $g$ factors cancel in the product. Direct substitution gives
$$
 \overline{B_*^{\rm lin}D_*^{\rm lin}}+2c=J.
$$
For clarity, in the average of $B_*^{\rm lin}D_*^{\rm lin}+2hw_2$ cancel the two $P$ terms, integrate $-hk'$ and $-hH''/(2\tau)$ by parts, and use $kH/(2\tau)=w+q/2$. The remaining integrand is
$$
 h\left[\frac{kq}{2}-\frac{\tau H}{2}+\frac{qH'}{4\tau}+
 \frac{H}{\tau}\left(\frac{wq}4-\frac{q^2}8\right)\right].
$$
One more integration by parts on $q(hH)'/(4\tau)$ gives the displayed formula.

## Resonance and passage to an embedded strip

At degree $j$ the transport equation of the fast correction gives its station derivative; the leading slow relation fixes $\chi_j$ once $\eta_j$ is assigned. The coefficient on the undetermined mean of $\eta_j$ at fast order $j+1$ is consequently
$$
 cj-\overline{A_1}-\frac{\overline{B_*^{\rm lin}D_*^{\rm lin}}}{j+1}
 =\frac{c(j+2)(j+3)-J}{j+1}
 =\frac{c(j-m)(j+m+5)}{j+1}.
$$
Start with no corrections below order $m$ and choose $\eta_m$ to be an arbitrary constant parameter in a compact interval containing zero. The recurrence of R636 gives periodic coefficients to every order: at $m+1$ the average is automatically zero, thereafter it determines each preceding free mean uniquely. Quadratic terms at first resonance have degree at least $2m>m+1$. All coefficients depend smoothly on the parameter and vanish for the zero parameter.

Apply the common Borel extension and flat-error construction of R635 in this same coordinate. We detail the one change in its energy estimate. For the fast variable use the error divided by the same $g$ after subtracting the extended profile. In the undivided equation the coefficient of that error is the averaged $F_y$ on the segment of the slope errors minus $g'/g$. At the seam it vanishes, and under the $H^p$ bootstrap $E\le |r|^4$ it is $O_{H^p}(|r|)$ for each fixed $p\ge3$ by smooth composition. Here the extended profile differs from the reference by $O(r^m)$ in $y$ and $O(r^{m+1})$ in $x$. Thus no uniform vanishing of $F_y(0,y)$ as a function of arbitrary $y$ is needed. The fast coefficient of the scaled slow error still contains a factor $r$; the undivided slow coefficients are bounded before the usual division by $r$. Since $g$ and $1/g$ are smooth bounded, the difference inequalities also retain at most $C E_{\rm diff}/|r|$ loss. The fast speed still has constant quadratic coefficient $c\ne0$ and the other speed is separated from zero. The remaining estimates and reconstruction of R635 therefore apply on the positive or the negative side independently, reversing the independent variable on the negative side. Glue to the original smooth reference on the other side by the jet agreement of R636. This proves the asserted embedding and parameter continuity, including across the fixed side. The leading change in $y$ is $g(s)\eta_m r^m$, so distinct parameters give distinct second forms.
