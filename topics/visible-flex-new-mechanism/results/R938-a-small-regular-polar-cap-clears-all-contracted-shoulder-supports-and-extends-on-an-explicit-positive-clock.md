# A small regular polar cap clears all contracted shoulder supports

The [registered physical support test](../notes/2026-12-04-47318712294-the-new-ruled-rim-does-not-support-either-receiving-core-at-the-admitted-height.md) found positive violations for both earlier receivers on the measured $.008$ flat rim. The corresponding positive-tail condition on a true rim is [proved separately](R938-the-relieved-rim-admits-a-convex-closure-and-forces-support-inequalities-on-a-positive-polar-tail.md). Varying the scale and the angular cut of the polar core independently supplies a different true receiver. The example below satisfies every cross supporting-plane inequality for the **contracted** hard pieces at radius $r=.25$. There is also a positive design interval on which an actual nonrotational polar disk can be continued isometrically. Neither conclusion constructs the remaining middle annulus.

## Two scalar supports for an entire round disk

The pole is $He_z$. First use a round spherical cap of spatial radius $S>r$ and polar half-angle $0<\alpha<\pi/2$. Write $A=(X,N)$ for any original left material point and outward normal, $C=X-rN$. The contracted right points are exactly
\[
 C_R=(H-S)e_z+(S-r)n,\qquad |n|=1,\quad n_z\ge\cos\alpha .
\]
Suppose $N_z\le0$ and $C_z<H-S$. Then the two maxima over the **entire** right cap, with all longitudes, are
\[
 \begin{split}
 \sup_n N\cdot(C_R-C)
   &=(H-S)N_z+(S-r)(|N_h|\sin\alpha+N_z\cos\alpha)-N\cdot C,\\
 \sup_n n\cdot(C-C_R)
   &=|C_h|\sin\alpha+(C_z-H+S)\cos\alpha-S+r .
 \end{split}                                                       \tag{1}
\]
To obtain each maximum, align the horizontal vectors and increase the polar angle to $\alpha$. For general signs the same scalar maximum also tests the polar endpoint and the stationary angle in $[0,\alpha]$. For fixed $\alpha$ the displayed tests are affine in $S,H$ on their stated domains. Maximizing over the source labels therefore selects a range of physically admissible cap scales without sampling a family of angular circle radii inside each candidate. Each true spindle of fixed $S,\alpha$ with $h$ sufficiently close to one inherits any strict margin, by uniform convergence of its explicit position and normal, including the pole. Every held candidate must use the actual nonround data in any final verification.

## A quantitative safe input for the true shoulder

Take $S=.34$, $\alpha=.40$, $H=1.20$, $r=.25$. The complete upper relieved shoulder lies in height $0\le z\le.24$, with the bounds on its horizontal ring coordinates from the [proved shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md). At every such point write $w=-N_z\in[0,.5832]$, $a=|e_h|>.9978$. Relative to the projected outward normal and tangent, $X_h=(h_L,b_L)$ with $h_L>.293,\ |b_L|\le1.184$, whereas $N_h=(T_z/a,-e_z N_z/a)$, $|e_z|\le.1104 w$, $T_z^2=1-w^2-e_z^2$. Hence
\[
 N_h\cdot C_h
 \ge .293\sqrt{1-(1+.1104^2)w^2}-.25+
      (.25-1.184\cdot.1104/.9978)w^2 .                            \tag{2}
\]
We have $C_z\le.24+.25(.5832)<.386$, $|X_h|\le1.184$, and $X_h\cdot N_h>.83(.293)-1.184(.039)>.196$. Therefore $|C_h|^2\le1.184^2+.25^2-2(.25)(.196)<1.17^2$. On the round receiver, $|C_{R,h}|\le.09\sin(.4)<.0351$ and $C_{R,z}\ge .86+.09\cos(.4)>.942$. Subtracting the left center's vertical coordinate leaves more than $.55$. The right side of (2) plus $.55w$ is concave on $[0,.5832]$ (differentiate twice); at zero it equals $.043$ and at the other end it exceeds $.30$. Thus the left outward scalar product in (1) is less than $.0351-.043<-.0078$. For the opposite order the right side of (1) is below
\[
 1.17(.390)+(.386-.86)(.920)-.09<-.069 .
\]
The same margins apply to all angles and all upper-shoulder heights. In particular they hold on its $.24$ rim and persist on a sufficiently short true extension into the flat sleeve. The actual finite $.008$ rim still needs its own measured or directed comparison to those original bounds. This example pays every upper cross **contracted support** for all sufficiently close $h<1$, a stronger test than just the two ordinary mirror chords. An explicit nonround value can be chosen by evaluating the elementary analytic spindle formula; the assertion here permits a fixed sufficiently small $1-h>0$.

The original round cap is in the ball of radius $H$ and its own normal tube is valid well past $.25$ since $S=.34$. For nearby spindle parameters the same assertions with strict room in $B(1.25)$ and at radius $.25$ follow from compact $C^2$ convergence on an enlarged disk. Upper cap offsets are above $H-S(1-\cos\alpha)-.25>.92$ in the round limit, while the signed upper and lower shoulder offsets have absolute height at most $.49$. The two true polar caps are also separated. The [original protected waist and material marking region](R938-one-smooth-moving-bump-and-a-uniform-reach-buffer-transfer-a-static-carrier-to-all-refinements.md) are unmodified. They still require a completed carrier with reach at least $D/10$ and the appropriate whole diameter.


## Exact nonrotational continuation on a prescribed positive interval

Let $t=-P_s$ increase towards the pole; $s$ increases from the shoulder towards the pole. Put $b=\sqrt{1-t^2}$, choose $0<t_m<t_R=\cos\alpha$, and let $P(t)>0$ be smooth with $P_t<0$ and $P=Sb$ on an open collar of $t_R$. Write $\Lambda=ds/dt=-P_t/t$. The rotational comparison has horizontal radius $P$ and height determined by $z_t=\Lambda b$ and $z(t_R)=H-S(1-t_R)$. Its arclength is $ds$. Its principal curvatures are $b/P,\ 1/(\Lambda b)$ and $K=1/(P\Lambda)$. The following strict condition gives an isometric nonrotational continuation from the true spindle for every $h<1$ sufficiently close to one, on the **whole** prescribed interval:
\[
 J=\int_{t_m}^{t_R}\frac{\sqrt{\Lambda/P}}{b}\,dt
 < \operatorname{arctanh}t_R,\qquad
 J^2\le \log(P(t_m)/P(t_R))\log[(t_R/b_R)/(t_m/b_m)].                 \tag{3}
\]
The bound follows from Cauchy–Schwarz applied to $\sqrt{-P_t/P}/(\sqrt t\,b)$. The profile can be extended slightly at its lower end while keeping the strict condition.

The polar spindle has rotated angular coordinates $z_*=\sin\alpha\sin u$, $\varphi=\arg(\cos\alpha+i\sin\alpha\cos u)$. At fixed $\alpha$ the factors $\cos\alpha\pm i\sin\alpha\cos u$ have no zeros on $|\Im u|<\operatorname{arctanh}t_R$ and zero winding on its real period. The square roots of $1-z_*^2$ and $1-h^2z_*^2$ have analytic branches positive on the real circle for $h$ near one. The position, frame and two-form data of the [explicit regular polar disk](R938-three-genuinely-different-spatial-polar-caps-on-one-round-metric-and-their-complete-receiving-traces.md) are consequently analytic perturbations of their round values on every strictly narrower strip. Their angular Fourier series converge in the absolutely weighted norm on a still narrower strip.

For outward $dN$ in the orthonormal circumferential and meridional frame set $A=1/\ell$, $B=m/\ell$. The two Codazzi equations with $n=(K+m^2)/\ell$, in the conventions of the [positive taper](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md), read
\[
 P A_s=B A_u-A B_u-vA(K A^2+B^2-1),\quad
 P B_s=K A A_u+B B_u-vB(1+B^2+K A^2),\quad v=-t .
\]
The rotational solution is $A_0=P/b,\ B_0=0$. For $\xi=(\sqrt K(A-A_0),B)$ the unperturbed angular principal matrix is $(\sqrt K/b)\bigl(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\bigr)$. Its operator norm is $\sqrt K/b$ in either time direction. On the prescribed compact positive interval the remaining principal coefficients and the zero-order terms have Wiener norm at most $C E$ when $E=\sum_k e^{\rho |k|}|\xi_k|_2\le1$, by the algebra inequality. The constant may depend on the fixed profile, $K_s$ and a positive lower bound for $K$. For reversed arclength $\sigma$ from the polar disk a periodic Fourier truncation satisfies
\[
 D^+ E\le CE+(\rho_\sigma+\sqrt K/b+CE)
               \sum_k|k| e^{\rho |k|}|\xi_k|_2 .
\]
The cumulative leading loss is $J$. Start strictly inside the initial strip and shrink at rate $\sqrt K/b+\varepsilon$, leaving positive width. Sufficiently small initial $E$ gives $CE<\varepsilon$ throughout by Grönwall. The estimates are uniform under Fourier truncation. Compactness on narrower strips gives a real periodic solution with uniform convergence of angular derivatives. The equations give all radial derivatives for this smooth prescribed metric. On the overlapping spherical collar uniqueness follows by the same difference estimate on a narrower strip (the derivative of a previously constructed solution is bounded there). The flat Gauss–Weingarten connection has trivial holonomy from the registered true disk. Its integrated position is $C^2$-close to the comparison in the same pose, with **exact** metric $ds^2+P^2du^2$. This argument gives a fixed nonround $h$ for a fixed positive profile. It does not give an explicit lower bound on the allowed $1-h$.

## A one-variable spatial construction of the complete upper interval

Let $\rho=P-rb\ge0$, $Z=z-rt$. Its contracted centers run over a horizontal circle. For any hard left label with center $C$ and normal $N$, the two contracted support errors, maximized over the new circle, equal
\[
 |N_h|\rho-N_h\cdot C_h+N_z(Z-C_z),\qquad
 b(|C_h|-\rho)+t(C_z-Z).                                               \tag{4}
\]
Set $\eta=\Lambda-r/b$. Its contracted meridian satisfies $(\rho,Z)_t=\eta(-t,b)$. All constraints (4) enter affinely in the single unknown $\eta$, over the full continuum of prescribed labels and times. The bound $\eta\ge (S-r)/b$ gives both principal radii at least $S$ by integration back from $t_R$; a position bound $|(P,z)|\le R_0$ is convex. A strictly feasible entire comparison and (3) yield a nearby genuine nonrotational upper disk with these properties at any $r<S$.

For the small true example take $t_m=.91$, $P(t_m)=.145$, $P=Sb+c\psi(t)$ with $c=.145-Sb_m>0$ and $\psi$ smooth nonincreasing, equal to one near $t_m$ and zero near $t_R$. Then $\Lambda\ge S/b$, $\rho\le .145-.25b_m<.0415$ and $z(t_R)-z(t)\le S(t_R-t_m)+c b_m/t_m<.006$. Hence $Z>.936$ and $Z-C_z>.55$. Equations (2),(4) give margins exceeding $.0014$ on the left and $.013$ on the right. Formula (3) gives $J<.10$ against an available strip wider than $1.5$. The added physical arclength exceeds $(.145-.133)/.922>.013$. The extension has nonconstant curvature on a prescribed interval. The comparison disk and extension have injective closed normal fibers at radius $.25$. Indeed their Gauss domain is the spherical cap $n_z\ge t_m>0$, containing the minor great circle between any two of its points. Integrating $h''+h\ge S$ along these arcs gives
\[
 (X(n)-X(m))\cdot(n-m)\ge S|n-m|^2 .
\]
If two offset fibers agree at offsets $d,d'$ with absolute values at most $r$, the left side equals $-(d+d')|n-m|^2/2$, a contradiction for $n\ne m$. The same bound holds on an enlarged disk up to some $r'>.25$. Compactness for separated points and the local offset Jacobian for near points preserve normal injectivity at $.25$ under a sufficiently small $C^2$ perturbation. On the new band $P\le.145$, $z\le1.20$; the nearby disk stays in $B(1.25)$ and all signed offsets are above $.91$, disjoint from both shoulder strips.

Run 47321413886 supplies a different measured example: $S=.568036293251147$, $\alpha=.7289686567971111$, $H=1.20$, $h=.99$. Its measured mouth is $P=.3783694009168971$, $t_R=.7458617773788708$. On its finite $16384$-angle shoulder representation the round cap had approximate margins $.01859,.02829$; the sampled nonround pairs had margins $.01640,.02023$. For these same scales take $t_m=.740$, $P=Sb+.001\psi$ as above. From the round mouth the increase of $\rho$ is below $.0032$ and the drop of $Z$ below $.005$. To bound the opposite ordering in (4), the change of $b$ is below $.0066$, of $t$ below $.0059$, and both center vectors in the recorded test have norm below one. Retaining the negative terms from increasing $\rho$ and decreasing $b_R-b$ gives the simpler change bound $2(.0066)+2(.0059)+.005$ if no better center data are used; the actual stored extrema can use (4) directly. A sharper direct bound uses $|C_h|\le.897,\ |C_z-Z|\le1.85$, $t\le.746$: the increase in the opposite error is at most $.0066(.897)+.0059(1.85)+.746(.005)<.021$. The original round finite margin exceeds this bound. The other error increases by at most $.0032+.005$. Condition (3) allows some fixed sufficiently near-round $h<1$. For the specific $h=.99$ an actual or validated elliptic continuation must supply its own range. None of these finite left-rim comparisons transfers the saved discrete shoulder to a continuous claim.

The remaining annular interval still needs a common metric, both true registered two-jets, a thick embedded spatial bridge, and all crossing pairs. In particular the independent signed constraint supplied by the Killing field on the left rim, when applicable, tests the entire positive finish independently of these compatible upper pieces.


For the **specific** $h=.99$ one can increase the underlying spherical cut to $\arccos(.740)$ first, retaining every original hard point and the pose exactly. The added meridional arclength is less than $.00501$. On that full larger disk the explicit principal curvatures satisfy $1.72<\kappa_i<1.80$: square their formulas using $S>.5680$, $S<.5681$, $h=.99$, $1-z_*^2\ge .740^2$. Hence along each added meridian a contracted center at $r=.25$ moves by less than $.00286$ and its unit normal changes by less than $.00902$. Against an original center at distance below $1.85$, the reverse-order support error increases by less than $.00286+1.85(.00902)<.01955$, and the forward error by less than $.00286$. This applies to the actual labels for which those old margins and the distance bound are available. Passing from an angular point sample to a uniform estimate at the old rim remains a separate requirement.

At the end of this explicit spherical extension one may also make a nonconstant-curvature continuation for this fixed $h$. Keep a short terminal subinterval for new data, starting from a genuine slightly larger polar circle within the explicit spherical formula. Pick positive smooth $K(s)$ which agrees with $1/S^2$ on the joining collar and changes thereafter, with values in a fixed compact positive interval. Integrate $P''=-KP$ from its true two radius data. On a strictly positive angular strip the two displayed Codazzi equations in $A,B$ have analytic initial data and coefficients continuous in $s$, with bounded reciprocal $P$ and no derivative of $K$ in the right-hand side. The shrinking-strip estimate for their absolute norm with sufficiently large linear width loss (as in the positive taper) gives a uniform positive local time depending on the initial strip and the indicated bounds. Choosing the transition and its continuation within that time gives a genuinely nonconstant positive clock and an actual fixed-$h$ band. The spatial offset charts, support and height keep their previous strict margins after shortening the band. This argument asserts a positive new width for this fixed nonround receiver; (3) is the separately quantified prescription across a preselected interval in the near-round regime.
