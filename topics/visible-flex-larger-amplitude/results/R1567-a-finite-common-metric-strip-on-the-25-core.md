# R1567. Finite common-metric bending on the entire (2,5) core, with ordered normal balls

For the **one** metric below, take independent real amplitudes $b_2,b_5$ with
$$
 \max(|b_2|,|b_5|)\le 1/40000.
$$
There is a smooth family of actual embeddings of the full compact annulus, including its two bounding circles. All three metric coefficients are fixed. Both complete physical boundary two-jets are outputs. Every open ball of radius $.24$ tangent at any point in either surface-normal direction misses the entire annulus. This is an internal normal-ball statement, not a reach assertion about a set with boundary. The initial annulus diameter is less than $2.02$. No extension to the pole or the exterior, or displacement at the required scale, follows from this result.

The transport and weighted-gradient method is [R734](R734-hyperbolic-core-continuation-computable-width-and-normal-balls.md); see also the earlier [periodic propagation R788](R788-whole-central-periodic-Gauss-Codazzi-transfer-and-directed-normal-balls.md) on a different, degenerate input. The point here is a different actual metric, two simultaneous independently closed Cauchy modes, the normalized two-sided bounds through the full interval, and a normal comparison that accounts for the central hole.

## The physical reference

Use $X\in[-T,T]$, $T=3/4$, angle $q$ of period $2\pi$, $a=\sqrt{10/21}$, $A=13/21$, and $\ell=\sqrt{A-X^2}$. Let
$$
 R''=2aR'-\ell^2 R,\quad R(0)=R'(0)=1,\qquad
 r=R/R(T),\quad p=R'/R.
$$
The slope $w=c e^{-2aX}R'$ is normalized by $w(-T)=1/\sqrt{15}$. Write $h=\sqrt{1+w^2}$, $\nu=w/h$, $ds=h\,dr$, $g=r_s=1/h$. The reference $F_0=r e_r(q)+z(r)e_z$, $z_r=w$, $z(r(0))=0$, has first form $ds^2+r^2dq^2$.

Here $.82<p<1.2$ throughout. Indeed $p'=-(p-a)^2+X^2-1/7$. On the positive half $p\le1+T^3/3<1.141$ and whenever $.82\le p\le1$ we have $p'>-.24$, which prevents a first exit below $.82$. Going backwards with $t=-X$ gives $p\ge1-t^3/3>.859$. Until a hypothetical first crossing of $1.2$, one has $p\le1+.404t-t^3/3<1.18$. Boundedness of the Riccati solution also proves positivity of $R$. Thus
$$
 r(0)>.42,\qquad r(-T)>.17,\qquad w_X/w=-\ell^2/p,
 \qquad 0<w<.259,\quad \nu(0)>.17,\quad \nu\le1/4.
$$
For the lower bounds use $r(0)\ge e^{-1.141 T}$, $r(-T)\ge e^{-(1.141+1.2)T}$ and $w(0)\ge e^{-(AT-T^3/3)/.859}/\sqrt{15}$. All decimal estimates involving elementary functions here can for instance be checked with the exponential series through degree 24, bounding its positive tail for $0\le x\le3$ by the first omitted term divided by $1-3/26$.

Set $u=\ell/(p h)<.961$. In the initial frame $(E,W,n)=(F_s,F_q/r,E\times W)$ the signed shape entries satisfy
$$
 N_0=\nu/r,\quad L_0=\nu_r=-u^2 N_0,\quad M_0=0,\quad k=\sqrt{-K}=u N_0>0.
$$

## Closed Cauchy data

The vertical infinitesimal fields have coefficients
$$
 f_2=e^{aX-X^2},\qquad f_5=X e^{aX-5X^2/2}.
$$
Direct differentiation gives $f_{j,XX}-2af_{j,X}=-j^2\ell^2 f_j$, equivalently $(w f_{j,r})_r=j^2w_r f_j/r$. Put $A_j=w(r f_{j,r}-j^2 f_j)/(j^2-1)$, $\theta_2=2q$, $\theta_5=5q-\pi/2$. Then $A_{j,r}=-w f_{j,r}$. The field
$$
 V_j=A_j\cos\theta_j\,e_r-(A_j/j)\sin\theta_j\,e_q+f_j\cos\theta_j\,e_z
$$
satisfies the three linearized equations by substitution. Here $e_q$ is the unit angular vector.

All quantities in this paragraph are at $X=0$. Set $d=\max |b_j|$,
$$
 z_*=-\sum j b_j f_j\sin\theta_j/r,\qquad
 \tau_*=-\sum(j-1/j)b_j A_j\sin\theta_j/r,\qquad
 \tau=\tau_*+v_1\cos q+v_2\sin q,
$$
$$
 W=\sqrt{1-z_*^2}(\cos\tau\,e_q+\sin\tau\, e_r)+z_* e_z.
$$
Choose $v$ so that the horizontal mean of $W$ vanishes. Its derivative in $v$ at zero data is $I/2$; the exact closure solution satisfies $|v|\le100d^2$. Indeed $|z_*|\le4.77d$ and $|\tau_*|\le1.15d$, since the latter amplitudes are $w(4-a)/(2r)$ and $w/(5r)$ times their respective parameters up to sign. At $v=0$ both linear means vanish and the horizontal remainder is bounded by $z_*^2+\tau_*^2/2<24d^2$ for $d>0$. On the stated ball the derivative differs from $I/2$ by at most $\sup(|\tau|+z_*^2)<.001$. Subtraction of twice the horizontal mean is a contraction into that ball (the zero case is immediate). The vertical mean is zero identically.

Take the mean-zero periodic primitive $F_q=rW$ and write
$$
 B=|W_q|^2,\quad \rho=\sqrt{B-g^2},\quad
 E=(-g W_q+\rho W\times W_q)/B,\quad n=E\times W,\quad
 N=\rho/r,\quad M=E_q\cdot n/r .
$$
In particular the angular frame equations hold without fitting any period. To check the margins, $|\tau_q|\le2.67d$, $|\tau_{qq}|\le7.2d$, $|z_{*,q}|\le9.54d$, $|z_{*,qq}|\le19.08d$. Thus
$$
 B=(1-z_*^2)(1-\tau_q)^2+z_{*,q}^2/(1-z_*^2),\quad
 |B-1|\le6d,\quad |B_q|\le16d,\quad |W_{qq}+W|\le29d.
$$
For the last bound the vertical term is $3|z_*|$; the horizontal one is at most
$|m''|+2|m'|(1+|\tau_q|)+|\tau_{qq}|+2|\tau_q|+\tau_q^2$ for $m=\sqrt{1-z_*^2}$, with $|m'|<46d^2$, $|m''|<184d^2$ when $d>0$.
Consequently $\rho>.169$, $|\rho-\nu|\le18d$. In the orthonormal pair $C=W_q/\sqrt B$, $D=W\times C$, differentiation gives
$$
 E_q\cdot n=-C_q\cdot D+g\rho_q/B,\qquad
 |E_q\cdot n|\le 29d/\sqrt B+8d/(\rho B)<78d
$$
for nonzero $d$. In particular, with $u(0)>.76$,
$$
 P=(k+M)/(uN),\quad Q=(k-M)/(uN),\qquad
 \max(|P-1|,|Q-1|)\le (18+78/.76)d/.169<.018.
$$

## Two-sided continuation with a quantitative budget

Use $L=(M^2-k^2)/N$. In meridian arclength the other equations are $N_s=(M_q+g(L-N))/r$ and $M_s=(L_q-2gM)/r$. In the $X$ chart the normalized system above becomes
$$
 (\partial_X+\ell Q\partial_q)P = H(Q-P)+J P(PQ-1),\qquad
 (\partial_X-\ell P\partial_q)Q = H(P-Q)+J Q(PQ-1),
$$
$$
 J=p u^2,\qquad H=p+\tfrac12(\log k)_X
   =p-a-\frac X{2\ell^2}+\frac{\ell^2\nu^2}{p}.
$$
Indeed $s_X/r=ph$, $phu=\ell$, $(\log N_0)_X=-p-J$. This sign-changing exchange coefficient must be treated in the direction of travel.

Let $\Delta=\max_q\max(|P-1|,|Q-1|)$. While $\Delta\le.2$, the upper right derivative of $\Delta$ going to the right is bounded by
$$
 (2H_-+2.64J)\Delta,\qquad H_-=\max(-H,0).
$$
This follows at either extremum by the sign of the exchange and $|PQ-1|\le(2+\Delta)\Delta$. To the left the corresponding bound, in increasing $t=-X$, is $(2H_++ .24J)\Delta$. In fact at the upper face $P=1+\Delta$ the reversed product term is at most $J(1+\Delta)\Delta^2$ because $Q\ge1-\Delta$, and at the lower face it points inward. The same holds for $Q$.

Each side has
$$
 \int J\,|dX|\le(AT-T^3/3)/.82<.396,\qquad
 \int_0^T \frac{X}{A-X^2}\,dX=\tfrac12\log\frac A{A-T^2}<1.20 .
$$
On the right $2H_-\le X/\ell^2$. On the left $2H_+\le t/\ell^2+2(.51+.048)$. The two exponents are therefore at most $1.20+2.64(.396)$ and $1.20+2(.558)T+.24(.396)$, both below $\log 10$. Strict continuation gives $\Delta<.18$ throughout.

For clarity on continuation, write $F,G$ for the two right sides, $D_+,D_-$ for the transports and $S=P+Q$. The weighted derivatives $Y=S P_q$, $Z=S Q_q$ satisfy
$$
 D_+Y=((F+G)/S+F_P)Y+F_Q Z,\quad
 D_-Z=G_P Y+((F+G)/S+G_Q)Z.
$$
Indeed $D_+S=F+G+\ell S Q_q$ and $D_-S=F+G-\ell S P_q$. Thus the R734 cancellation applies, not a separate small-gradient hypothesis. Both characteristics stay distinct, $S>1.6$, coefficients remain bounded, and the periodic linear integral system bounds both derivatives. The usual local characteristic construction applies at the initial circle and each continuation point: freeze the two speeds at the previous iterate, integrate the inhomogeneous scalar transports with their preceding sources, and on a sufficiently short interval the differentiated equations keep a common first-derivative bound while the value differences contract in sup norm. Higher derivative estimates on short intervals follow by differentiating, with highest derivatives entering linearly; they give compactness one order lower and smooth local limits for smooth data. Along the solution these linear estimates continue every fixed order whenever the first derivatives are bounded. Time derivatives then follow from the equations. Differentiating in the data gives the same local linear estimates, or taking differences gives continuous dependence in each fixed smooth norm with one extra derivative of the data. This gives the claimed whole compact interval without a separate analytic-radius assumption.

Integrate $E_s=Ln$, $W_s=Mn$, $n_s=-LE-MW$, $F_s=E$ with the actual periodic Cauchy frame and position. The angular equations are $E_q=gW+rMn$, $W_q=-gE+rNn$, $n_q=-rME-rNW$ and $F_q=rW$. They hold initially; by Gauss and Codazzi their defects satisfy a homogeneous linear system in $s$. The solution is periodic by uniqueness and is exactly isometric. Differentiation at zero gives $V_2,V_5$: their angular position derivatives are the specified tangent derivatives, their means on the initial circle are zero, and the positive initial $N$ determines the transverse frame. Linearized uniqueness propagates them. Neither a pure nonzero mode nor a nonzero combination is an ambient infinitesimal motion, since the vertical component of such a motion on a rotational circle uses only frequencies $0,1$.

## Whole-annulus chords

Use the conservative $\Delta<.2$. Relative to the reference,
$$
 L/L_0=2PQ/(P+Q),\quad M/k=(P-Q)/(P+Q),\quad N/N_0=2/(P+Q).
$$
The first ratio lies in $[.8,1.2]$, the second has absolute value at most $.2$, and the last differs from one by at most $.25$. Let $O$ take each initial reference orthonormal frame to its deformed counterpart at the same material point. The identical intrinsic connection cancels, so for a unit material direction $v$, $\|\partial_v O\|_{\rm op}=|(\mathrm{II}-\mathrm{II}_0)v|$ in these orthonormal components. For the row sums use the proved sharper $.18$: they are bounded by $(.18+.18/.82)N_0<.4N_0<.589$.

At the initial circle $\|O-I\|<.004$. For example $|W-e_q|\le6d$, $|W_q+e_r|\le20d$ by the tangent formula, and substitution in $E$ bounds its difference from the reference by $60d$; the normal difference is bounded by the sum. In either meridian direction the accumulated rotation difference is at most
$$
 .2\int\sqrt{L_0^2+k^2}\,|ds|
 \le .2(1.36)(.259)(1.2)T<.064 ,
$$
since $N_0\,ds=wp\,dX$. In particular $\|O-I\|<.07$ everywhere.

For any two material locations let $D$ denote their planar coordinate distance in the original graph. They are joined within the graph by a path of length at most $1.626D$: replace the part of the straight chord inside the missing disk by its shorter circular arc, then lift with Lipschitz factor $\sup h<1.034$. This proves
$$
 |F(b)-F(a)|\ge(1-.07\cdot1.626)D .
$$
Hence there is global embedding. To control the normal projection, extend the reference graph over the hole for the estimate only, using slope $w(r_-)\,r/r_-$ for $r<r_-=r(-T)$. Its gradient has Lipschitz constant $1.53$ since $w/r<.259/.17$, $|w_r|=\ell^2w/(r p^2)<1.53$, and the gradients match. Thus the original normal projection is bounded by $1.53D^2/2$. Along the lifted path, $O$ differs from its value at $a$ by at most $.589$ times the distance traveled. Integrating $dF=O\,dF_0$ and taking normal projections gives
$$
 2|n(a)\cdot(F(b)-F(a))|\le(1.53+.589\cdot1.626^2)D^2
 < |F(b)-F(a)|^2/.24
$$
for every distinct pair. The initial diameter estimate follows from horizontal diameter $2$ and vertical range less than $.259$. This proves all assertions on the stated annulus.

[Original finite ring and PDE budgets](../notes/2026-12-10-nonlinear-core25.md) explore larger amplitudes. The proof uses no rounded PDE solution, and the external cap data of a linear or formal construction are not imposed on its two output circles.
