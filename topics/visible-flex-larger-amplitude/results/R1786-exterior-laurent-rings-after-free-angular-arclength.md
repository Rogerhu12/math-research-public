# R1786. Free angular arclength still excludes a finite exterior Laurent chart

Use a radial metric $ds^2+R(s)^2dq^2$, $R>0$, at a horizontal waist $s=0$ with unit transverse tangent $e_3$ in material coordinates. Suppose the first nonconstant jet of $R$ has order $j\ge2$, with one-sided $C^{j+3}$ data. Let $u$ be **any** smooth moving circle parameter, with $q=q(s,u)$ a degree-one diffeomorphism. Let $Y(s,u)$ be the position in this chart.

**Theorem.** Suppose the horizontal complex coordinate has the form
$$
 Y_1+iY_2=a(s)\zeta+\sum_{l=0}^m A_l(s)\zeta^{-l},\qquad
                 \zeta=e^{iu},\quad a(0)\ne0,
$$
and $Y_3$ is a real trigonometric polynomial of locally bounded order including at zero. Then the waist is circular. In particular this excludes a noncircular ellipse even when there are arbitrarily many higher modes off the waist, provided their orders stay bounded there. No univalence in a complex exterior domain is required. There is no assumption of analytic dependence on $s$.

The nonuniform speed and its changing angular origin need not have finite spectra in material coordinates. Thus the constant-speed result [R257](R257-finite-unit-speed-Fourier-and-material-circle-Jacobian.md) does not give this assertion. Nor does a finite cutoff on the true material height as in [R1676](R1676-single-circle-rigidity-from-finite-angular-height.md) follow from the hypothesis.

## Two identities at the upper exponents

Suppose the waist is noncircular. By the frame calculation in [R1782](R1782-first-varying-radius-jet-at-a-normalized-waist.md), $U=\partial_sY|_q$ has horizontal part $O(s^{j-1})$. For clarity, the signed turning $k$ of the unit tangent per material radian need only be nonzero on a dense set for the induction there. Here it is real analytic in the raw angle, from the planar Fourier curve and its strictly positive speed. It cannot vanish identically on a regular closed planar curve. The vanishings of the derivatives through order $j-2$ on these arcs extend by continuity. Since $|U|=1$ and $U(0)=e_3$, the vertical derivative at fixed $q$ is $1+O(s^{2j-2})$. In particular, writing $Z=Y_3$,
$$
 Z(s,u)=Z(0)+s+O(s^{2j-1}),\qquad Z_s|_u=1+O(s^{2j-2}).
$$
For the second estimate one can use $U_3-1=-|U_h|^2/(1+U_3)$ with one angular derivative, and integrate at fixed $q$ before making the smooth moving substitution.

Put $D=\zeta\partial_\zeta=\partial_u/i$, $G=DY\cdot DY$, $H=Y_s\cdot DY$, $E=Y_s\cdot Y_s$ in raw coordinates, using the complex bilinear dot product. The metric gives $G=R^2(Dq)^2$ and $H/G=q_s/(Dq)$. Thus
$$
 (E-1)G=H^2,\qquad G_s-2DH+(H/G)DG=2\lambda G,\qquad
                         \lambda=R_s/R .                                  \tag{1}
$$
All identities are Laurent identities after clearing denominators. The second one follows by differentiating $Dq$.

Take $m$ maximal as a germ on the right, shrinking the interval to discard identically vanishing higher coefficients. Noncircularity requires $m\ge1$. Let $b=\overline{A_m}$, and let $l$ be the highest positive exponent of $Z$ as a germ, or zero if it is angularly constant. The maximum possible order in (1) for each of $E,G,H$ is $d=\max(m+1,2l)$ because the horizontal product pairs the complex coordinate with its conjugate. Denote the coefficients at $d$ by $e,g,h$, respectively. Then
$$
                         eg=h^2,\qquad g'=d h+2\lambda g.                    \tag{2}
$$
The first follows by taking order $2d$. The second follows at $g\ne0$ by taking the same order after multiplication by $G$. At $g=0$ one has $h=0$, and $g'=0$ on the interior of that zero set. Continuity covers its boundary. This treatment allows exact leading cancellations.

If $2l>m+1$, then with $c$ the coefficient of $Z$ at $l$ one has $g=l^2c^2$, $h=lcc'$. Equation (2) would give $\lambda g=0$, impossible since $\lambda$ is nonzero on a small punctured interval. If $2l<m+1$, then
$$
 g=mab,\qquad h=(ma'b+ab')/2,\qquad e=a'b'.
$$
The determinant equation forces $ma'b=ab'$, so $g'=d h$, again impossible.

## Equal orders with possible cancellation and flat starts

Now $2l=m+1=2k$. We have
$$
 g=mab+k^2c^2,\qquad h=(ma'b+ab')/2+kcc',\qquad
 e=a'b'+(c')^2 .
$$
For $m=1$ the identity $g'=2h$ contradicts (2) since $b(0)\ne0$ for a noncircular waist in that case and $c(0)=0$. Thus $k>1$. Normalize $B=b/a^m,\ C=c/a^k,\ L=mB+k^2 C^2$. Equations (2) become
$$
 B'=\frac{2\lambda}{k-1}L,\qquad
 mB(C')^2-k B' C C'-(B')^2/4=0 .                                         \tag{3}
$$
Indeed $g=a^{2k}L$, and subtracting $(a'/a)DY$ from the transverse derivative leaves the top determinant invariant while removing the derivative of the leading horizontal term.

If $B(0)\ne0$, the first equation gives $B'$ of exact order $j-1$, whereas $C=O(s^{2j-1})$ and $C'=O(s^{2j-2})$. The last term in the second equation then cannot cancel.

Suppose $B(0)=0$. On any component of $L\ne0$ inside the small punctured interval, both $B'$ and $C'$ are nonzero by (3). Put
$$
 W=kC+B'/(2C'),\quad P=W-kC,\quad Q=W-(k-1)C.
$$
Equation (3) gives $W^2=L$. From $2WW'=m B'+2k^2 C C'$ one obtains
$$
 P'=(k-1)P C'/W=\lambda W,\qquad Q'=k Q C'/W.
$$
Here $P$ is nonzero, so $Q^{k-1}/P^k$ is constant, including the zero possibility. At the left endpoint of the component $W\to0$. If $C$ has a nonzero limit there, $P$ stays away from zero, and $C'=\lambda W^2/((k-1)P)$ gives $|L'|\le M|L|$ via (3), impossible from zero. If $C\to0$ then $P\to0$, and the constant ratio gives $|Q|=O(|P|^{k/(k-1)})$. Thus $W=kQ-(k-1)P=O(|P|)$, so $|P'|\le M|P|$, equally impossible. Both estimates use bounded $\lambda$ and the elementary integral uniqueness inequality from the left endpoint.

There is no such component. Hence $L=0$, $B'=0$, and $B=C=0$ on a neighborhood. This contradicts maximality and proves the claim. In particular a coefficient switched on with every transverse Taylor coefficient zero cannot evade the calculation.

## Entire inverse designs

The [source](../scripts/r1786-exterior-rings-in-arclength.py) uses the R1600 reference $r,H,b,z$ in coordinate $x$, with $H$ the reference decay. Use the clamped quintics in $1-\operatorname{sech}(k_0x)$ from R1782 on $N$ cells. Put $v=\tanh(dx)$ and use independent splines $L_0,f_i,p_i$. With $\alpha=\mathrm{head}$ and $\nu$ the lock column,
$$
\begin{aligned}
 Y_1+iY_2&=r(1+L_0)e^{iu}+\alpha rH e^{-iu}
     + r^3\left[f_1e^{-iu}+v^{2\nu}\sum_{i=2}^J f_i e^{(1-2i)\,\mathrm{i}u}\right],\\
 Y_3&=\mathrm{height}\,z+\alpha b\cos(2u)
             +v^3\left[r^2p_1\cos(2u)+r^3\sum_{i=2}^J p_i\cos(2iu)\right].
\end{aligned}
$$
The locked traces are ellipses. Reflect through the waist. Where the leading scale has a positive polar limit, using $r(1+L_0)$ as polar radius gives horizontal corrections of order three and the vertical terms through order two are Cartesian quadratics plus a constant. The same expansions with two scaled derivatives follow from R1600. Normalizing the ring to its arclength angle changes the angle by $O(r^2)$ with the same scaled derivative control, preserving $C^2$ at the poles.

For any exact embedded fit with positive initial leading coefficient, $R$ cannot be constant to all orders at the waist. The first cell and its material chart are analytic there. If all radius derivatives vanish, the frame induction used above gives all derivatives of $U-e_3$ zero at fixed material angle. The initial rings are then vertical translates. Their signed projected area is constant and nonzero by embeddedness of the planar waist. But the raw signed area is analytic upon continuing the same spline piece to every positive $x$ and tends to zero at infinity. This contradiction also justifies the finite-order hypothesis when the first radial derivatives are free.

Use [R741](R741-angle-arclength-and-free-radial-Killing-field-equations.md) on the entire surface. With $w=|Y_u|$, $R=\langle w\rangle$, $p=Y_x\cdot Y_u/w$, define
$$
 V=|Y_x|^2-p^2,\quad A=\langle V\rangle,\quad
 B=p-\mathcal I(w_x-w R_x/R)
$$
where $\mathcal I$ takes the zero-mean periodic primitive in raw angle. The two mirrors fix the angular origin. The normalized residual against $A\,dx^2+R^2dq^2$ is $(V/A-1+B^2/A,B/\sqrt A,0)$. The raw-angle maximum over the whole circle equals the material maximum. A phase shift through a quarter turn gives the opposite-chord test of R1778, with the two axes remaining a quarter of the perimeter apart. This tests moving material for one unmarked static design. A congruence-breaking region would still be needed. The design target changes during optimization.

|HIGHER_POWER|height|$k_0$|$d$|$N$|$J$|head|penalty|lock|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.90|.47|1.4|16|7|.272|.030|1|
|1|.93|.54|1.7|19|9|.312|.012|0|
|2|.94|.57|2.1|22|10|.332|.042|0|
|3|.84|.54|1.1|19|9|.251|.018|0|
|4|.97|.53|1.6|18|8|.321|.060|1|
|5|.89|.65|2.4|20|9|.332|.024|1|

Initialize $L_0=.017$, other splines zero. Use the R1782 training meridians and two audits, $8J+16$ half-turn angles during training, centered differential check at seed 1786, and analytic sparse Gauss–Newton. Use the same geometry thresholds as R1782 with weights on the curvature multiplied by $.41,.55,.63,1.10,1.7$. Contrast targets are $.46,.53,.586,.635,.665$ for 0 and 3, $.564,.598,.628,.649,.665$ for 1 and 4, $.665$ throughout for 2 and 5. The stage budgets head these paired coarse and fine grid spectral errors, followed by the final fine entries. The angular column measures the pointwise speed normalization identity. Quadrature error in evaluating the moving chart is separate.

|case|60c|60f|86c|86f|112c|112f|154c|154f|220c|220f|$xx$|$xq$|$qq$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.01900956656466457|0.018998641357903967|0.010940236457610553|0.010943488919204825|0.014200107665942374|0.014201639823340217|0.013919845628584181|0.013910212427848977|0.014557958715647783|0.014576184277338247|0.01388958759802561|0.011805619765511673|2.220446049250313e-16|
|1|0.002000640014486077|0.002000640014486077|0.0050909514543060475|0.0050909514543060475|0.006178053151838059|0.006178053151838059|0.01046766172715552|0.010467661727155742|0.01392067865217217|0.013920678652172391|0.013920678652172391|0.002408755768032598|2.220446049250313e-16|
|2|0.013391210107424945|0.013338699658340447|0.01422383283326245|0.014178569127960117|0.01456197716439167|0.014520409740584217|0.015711987421094253|0.01568755267146993|0.016298174017215006|0.016294365367747643|0.016294365367747643|0.003547264375265747|2.220446049250313e-16|
|3|0.00010868273879549584|0.0001085764117747523|0.0014326148395564786|0.0014326148395562566|0.0036930367926117924|0.003696807984198802|0.00999366761339382|0.010081835692239416|0.015037859534410503|0.015158496197586802|0.015158496197586802|0.0032977906093857407|2.220446049250313e-16|
|4|0.012809293048125836|0.01286761589335672|0.011083016119105338|0.01108255355824328|0.012889252489739045|0.012904826637728517|0.014912906525411662|0.014931852391183664|0.014649443108412097|0.014651643634013611|0.014651643634013611|0.010915130941511633|2.220446049250313e-16|
|5|0.013660604495872301|0.013853133288986418|0.014211679759109419|0.014224693598673843|0.014550223218563918|0.014554962846003328|0.015329066323672036|0.015331672832840093|0.015569926560398795|0.015579155981904735|0.015579155981904735|0.012006146083087036|2.220446049250313e-16|

The final fine checks give maximum absolute curvature, maximum norm, minimum weighted support margin, waist contrast, raw peak location, minima of $\sqrt A/R,V/A,w/R,1+L_0$, contrast divided by twice maximum norm and curvature times twice maximum norm. The diameter formula follows by central symmetry for continuum extrema.

|case|curvature|norm|support|gap|$x$|$u$|speed|det|angular|leading|ratio|product|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|3.3462075415921273|1.6248578833802951|0.11532218839955428|0.6560105621232598|2.2|0.13744467859455345|0.2232840001686376|0.9884166189887362|0.6335646879440374|0.7072591673590369|0.2018670582926672|10.874223406765129|
|1|3.624712920941528|1.6246590217040782|0.12049409005819461|0.6603918955084316|0.2|0.0|0.20263876617822|0.990059182601012|0.5965209881457345|0.671252466979779|0.20324015276010265|11.777845096189989|
|2|3.2451272865137897|1.6253736260068188|0.12221832783133788|0.6557882423612489|0.18333333333333332|0.0|0.20453225937170413|0.9875116412827737|0.616627307983287|0.7041069970597684|0.20173461408143264|10.549088609069175|
|3|25.267512212984627|1.6250462331907845|0.10495607965370396|0.6577740797983118|0.21666666666666667|0.0|0.18326130739777252|0.988009256569737|0.6030859215644374|0.1997451297478785|0.20238626642233123|82.12175108762563|
|4|3.497090509307276|1.6276478842759408|0.12738995173809484|0.6461188804041349|2.1|0.0|0.2471972957808969|0.989360150897924|0.6288937430884309|0.7146252091790374|0.19848238880350982|11.38406393719092|
|5|3.5735635159849286|1.6159447040688077|0.1135982604329615|0.6512720721572445|2.283333333333333|0.0|0.2118203463301736|0.9884563329630296|0.6241040901576747|0.6894677170574808|0.2015143434417645|11.549362076618706|

The six maximum absolute directional discrepancies are below $1.7\cdot10^{-9}$. Every locked ellipse peaks away from the waist at $x\ge2.1$, while the three released traces peak at $x\le .217$. The smallest final sampled error is $.01392067$ in case 1. All but case 4 clear the sampled chord ratio, but even the lowest curvature product exceeds $10.54$. Case 3 has a large curvature spike and a small leading scale. No tube follows from these grids. Neither the finite theorem nor the design failures exclude convergence with increasing orders.

[The six jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48705992149) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-threaded BLAS. The untracked exterior-ring-inverse.npz contains case, all five coefficient states, training meridians, knots, history and audits.

|case|job|accepted steps|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149717215119|60/86/96/154/74|15562|87f5de8007304523794c696fcf781425c2aefd2ce28e2d305b8a951a00a400ac|
|1|149717215060|60/86/38/28/18|21142|61e136d2516168ccb9c0fd1c326785e0b872859674fbbbab66e6aef5be358a61|
|2|149717214848|60/36/29/40/38|25459|8d4bdd97efd78eaedce1cd8d458bf5b8849804c5a957731a4ab7cf70be1a0eec|
|3|149717215183|60/86/38/23/28|21182|fd0c009b50908c742f706b6105450b9ce3888507e64f5d315ff3d737a785122a|
|4|149717215252|60/83/32/117/45|18513|e3ce6b6d37058f72bce2cd5dc55a19269c6fcc2fae0470bcfff0d1ee277abf72|
|5|149717215256|60/83/51/154/220|21948|d0e63e409b0d2039fac999963a6b3b81859dc8e09d29a0e0b65eb1cbb7254593|
