# R1186. A fixed finite deformation of both graph caps closes through the entire periodic waist at tenth-diameter reach and preserves every angular line element

On the original finite three-lobe sphere of R1176, take the actual two complete cap functions of R1184 with $\lambda_{\rm cap}=1+.01t^2$ and upper displacement $-1.92t^2e_z$. There is a single explicit strong-$C^2$ path through all material sectors with precisely those caps, a signed normal tube of radius **at least $.94$ at every phase**, fixed open grip and terminal support drop $1.92$. Its distance modulo all Euclidean isometries is positive. Every angular line element on every horizontal material section, including each true flat facet, has its original length. The caps have their entire original metric; on the central open portion the only error is an explicit rank-one axial compression. The full metric still fails, with an actual terminal material error greater than $.61$. This field uses the stated finite cap parameter throughout the terminal disks. No estimate of thickness is inherited by sending that parameter to zero.

## 1. The closed field and the axial clock

We retain the actual marking $\{G(X)+J(Y)+h(z)=.98\}$, with $h=M((|z|-2.90)_+)+p(z)$ and every constant, soft corner and waist lobe as in R1176 and R1182. In particular $G=L((|X|-1.04)_+)$, $J=L((|Y|-.08)_+)$, $0\le G'',J''\le1$, $q=\sqrt{G'^2+J'^2}\le1.4$, $|X|\le2.445$, $|Y|\le1.485$. Where one of these last two upper bounds would be approached, the corresponding maximum coordinate follows from $.085+\sqrt{1.96-.0001/28}<1.485$ or $1.045+\sqrt{1.96-.0001/28}<2.445$. The polar graph height is $\pm(4.385-G-J)$. At $|z|\le2.80$, $p\in[0,.12015]$, $|p''|\le.15$, $|p'|\le.1335$ with $|p'|\le.036$ on $1.80\le|z|\le2.80$. Then $q>1.31$, and $|zp'|<.241$. The actual original diameter lies in $[8.77,9.17)$, as the two axial poles and the original containing box plus ball show.

Let $\tau=t^2$, $d=1.92\tau$. Use the extended quintic step $Q(v)=10v^3-15v^4+6v^5$ between 0 and 1. Set $b(z)=1$ on $|z|\le2.30$, $b(z)=1-Q((|z|-2.30)/.50)$ above that range, so $b=0$ at $|z|\ge2.80$. Its full mass is $5.10$ by symmetry of the quintic. Define
$$
 P(z)=5.10^{-1}\int_{-\infty}^z b(v)\,dv,\qquad
 Z=\zeta(z)=z-dP(z),\qquad k=\zeta'=1-db/5.10.
$$
Thus $\zeta$ is a global increasing $C^3$ diffeomorphism, $k>.623$, $|\zeta''|<1.413$. Also $o=-d e_z/2$ is its material midheight, and for $z\ge0$
$$
 0\le\zeta(z)+d/2=\int_0^z k(v)\,dv\le z k(z).
                                                                         \tag{1}
$$
The final inequality uses the monotone nondecreasing $k$ on the upper half. The absolute version holds on the lower half.

Choose
$$
 \chi(z)=Q((|z|-.10)/2.10),\qquad
 \lambda=1+.01\tau\chi(z),\quad a_0=\lambda-1,\quad c_0=\lambda^{-1}-1,
 \quad \sigma=\operatorname{sgn}z.
$$
The sign multiplies a quantity identically zero on $|z|\le.10$. For each parameter value use the primitives
$$
 x_\lambda(X)=\int_0^X \sqrt{1+(1-\lambda^2)G'(v)^2}\,dv,\qquad
 y_\lambda(Y)=\int_0^Y \sqrt{1+(1-\lambda^{-2})J'(v)^2}\,dv .
$$
The integrands stay positive on the whole required horizontal rectangle. Put
$$
 B(X,Y,z)=-\sigma[a_0G(X)+c_0J(Y)],\qquad
 F_t=(x_\lambda(X),y_\lambda(Y),\zeta(z)+B(X,Y,z)).                       \tag{2}
$$
This is a single ambient Cartesian formula restricted to the original sphere. It does not prescribe different end poses to different material longitudes. It is $C^2$ on all horizontal seams, both cap overlaps and across $z=0$. At $t=0$ it is the original inclusion. Its dependence on $t$ is continuous in strong $C^2$, by the compact material domain, positive primitive radicands and the fixed real cutoff widths. For $|z|\ge3.91$ formula (2) is exactly (5) of R1184, on both full disks and all their boundary labels. On the lower open rectangular face $|X|<1.04,|Y|<.08$ the map is the identity. That open face has diameter greater than two.

## 2. Metric equations, including the cost at a real material station

On $dz=0$ write $A=G'dX,\ C=J'dY$ for a tangent. The material level forces $A+C=0$. The squared horizontal speed change is $(1-\lambda^2)A^2+(1-\lambda^{-2})C^2$, and the added axial speed is $-\sigma[a_0 A+c_0 C]$. These terms cancel exactly, since $(\lambda-\lambda^{-1})^2=\lambda^2+\lambda^{-2}-2$. This proves the original angular form everywhere including the soft-coordinate strips; it uses no angular sampling. On the caps the full three entries agree as in R1184.

For the full tensor on the rest, let $x_{,\lambda}, y_{,\lambda}$ denote derivatives of the two primitives with respect to the parameter and $a=x_\lambda'(X),\ b_1=y_\lambda'(Y)$. The complete induced form is
$$
 (a\,dX+x_{,\lambda}\lambda' dz)^2+(b_1\,dY+y_{,\lambda}\lambda' dz)^2+
 \big[(k-\sigma\lambda'(G-\lambda^{-2}J))dz-\sigma(a_0 A+c_0 C)\big]^2.
                                                                         \tag{3}
$$
At $\lambda'=0$, subtracting the original $dX^2+dY^2+dz^2$, the expression on material tangents reduces to
$$
 (k^2-1)dz^2+2(h'-\sigma k)(a_0 A+c_0 C)\,dz.                            \tag{4}
$$
This follows by using $A+C=-h'dz$; it accounts for the mixed term even at a station where $\lambda$ is constant but different from one. On $|z|<.10$, (4) becomes exactly $(k^2-1)dz^2$. At $z=0$, $p'=0$ and $e_z$ itself is an actual original unit tangent. At $t=1$ its squared image speed is $(1-1.92/5.10)^2$, with relative discrepancy greater than $.61$. The field has restored all angular lengths while the true two-dimensional system (3) still requires a further spatial repair.

## 3. A uniform curvature bound on the axis-compressed reference

First map the sphere by $(X,Y,z)\mapsto(X,Y,Z)$, $Z=\zeta(z)$. On $|z|\le2.80$ the level gradient in these spatial coordinates is $n^0=(G',J',p'/k)$, and the Hessian is diagonal with the same first two entries as before and final entry
$$
                       p''/k^2-p'\zeta''/k^3.
$$
On $|z|\le2.30$ the second summand vanishes. Outside that range the smaller bound $|p'|\le.036$ gives absolute value $<.15/.623^2+.036(1.413)/.623^3<.60$. Therefore the whole level Hessian has operator norm at most one and $|n^0|\ge q>1.31$. Both compressed principal curvatures have magnitude $<1/1.31<.764$, including the concave portions.

For $2.80\le|z|\le3.91$, the map is a translation. With $v=(|z|-2.90)_+$ the gradient norm satisfies
$$
 |n^0|^2=q^2+M'^2\ge1.96-.0002-(2M-M'^2)>1.938 .
$$
Indeed on $0\le v\le1$ the last deficit is at most $.0001$, while on $1\le v\le1.01$ its derivative $2M'(1-M'')$ lies between zero and two. The Hessian norm is at most one. Hence the local curvature bound there is $<.719$. On the high polar graphs we will use their actual finite, already-deformed heights, not a perturbative polar estimate.

## 4. The finite cap warp on top of that compressed reference

View (2) as the previous axis compression followed by $\Psi(X,Y,Z)=(x_\lambda,y_\lambda,Z+B)$, with $\lambda$ evaluated at the unique $z=\zeta^{-1}(Z)$. We give all estimates on the material level; for embedding we also give a full solid extension below. In what follows differentiate $\Psi$ with respect to the physical Cartesian coordinates $(X,Y,Z)$. Since $1\le\lambda\le1.01$ and $|G'|,|J'|\le1.4$,
$$
 .980<a\le1,\qquad 1\le b_1<1.020,\qquad
 |a_X|<.029,\quad |(b_1)_Y|<.028 .
$$
On the $\lambda$ transition, $|Q'|\le1.875$ and $|Q''|\le 10/\sqrt3<5.78$. That transition lies strictly inside $|z|<2.30$, where $k$ is constant. Hence
$$
 |\lambda_Z|<.0144,\qquad
 |\lambda_{ZZ}|<.034 .
$$
For instance the second bound follows from $.01(5.78)/(2.10^2(.623)^2)<.034$. Everywhere else these derivatives vanish. The parameter derivatives of the horizontal primitives obey
$$
 |x_{,\lambda}|<.96,\quad |y_{,\lambda}|<.93,\quad
 |x_{,\lambda\lambda}|,\ |y_{,\lambda\lambda}|<5.
$$
To check the first two, use $|\partial_\lambda a|\le1.01\,G'^2/.980$, $|\partial_\lambda b_1|\le J'^2$, and $\int_0^{1.405}v^2\,dv<.925$. Indeed only the interval beyond its own flat halfwidth contributes and $|L'(v)|\le v$. For the second two, differentiating the radicands twice gives bounds for the integrands $G'^2/.980+(1.01)^2G'^4/.980^3$ and $3J'^2+J'^4$ respectively. Integrate using $G'^4,J'^4\le1.96 G'^2,1.96J'^2$. This also checks terms in which both $\lambda_Z$ and the coordinate derivatives are present.

The horizontal $Z$ column has length $<.0194$, the horizontal gradient of $B$ length at most $.01q\le.014$, and $|B_Z|<.0144(.98)<.0142$, $|B|\le.0098$. The diagonal horizontal deviations are each at most $.020$. By the Frobenius bound,
$$
              \|D\Psi-I\|<.045,\qquad \sigma_{\min}(D\Psi)>.955.           \tag{5}
$$
For any spatial unit vector $v$, the quadratic Hessian of the first output coordinate has norm below $.067$. Its only possible nonzero entries are $XX$, $XZ$, $ZZ$, bounded respectively by $.029$, $(1.01)(1.96)(.0144)/.980<.030$, and $.96(.034)+5(.0144)^2<.034$. The symmetric row sums give the asserted bound. The same reasoning for the second output coordinate gives $.067$. For the last coordinate, the horizontal block norm is at most $.01$, the mixed column norm at most $.0144q<.0202$, and the $ZZ$ entry at most $.98(.034)+2(.98)(.0144)^2<.034$. Thus its quadratic norm is $<.055$. It follows that $|D^2\Psi[v,v]|<.111$. These are ambient bounds with the actual derivatives of the material-dependent phase. They are also valid at the constant-parameter portions, where many summands are zero.

A unit-speed intrinsic geodesic of the compressed reference has spatial acceleration bounded by its maximum absolute principal curvature $K_0$. After applying $\Psi$ its normal acceleration divided by squared speed is bounded by
$$
       [(1.045)K_0+.111]/.955^2 .
$$
Every transformed tangent occurs this way, and tangential reparametrization acceleration does not enter the normal quotient. Taking $K_0<.764$ or $.719$ from Section 3 gives a uniform bound below $1.00$ or $.95$ respectively (with $.764$ the numerator is $.90938$ and $.955^2=.912025$). On $|z|\ge3.91$ the graph estimate in R1184 gives directly both actual principal curvatures at most $1.050$; its physical planar Hessian is diagonal with entries of magnitude at most $\lambda G''/a^4$ or $\lambda^{-1}J''/b_1^4$, and $a^2>.9809$ there. Thus on the whole material sphere throughout time
$
 .94\,\max_i|\kappa_i|\le.94(1.050)<1.                                  \tag{6}
$

For global embedding, the original solid and the two horizontal primitives are also defined on the full rectangle $|X|\le2.445$, $|Y|\le1.485$. There $G,J$ are each at most $.98$ (or enlarge this endpoint bound to $.981$), $\sqrt{G'^2+J'^2}\le1.99$. The preceding first-derivative argument on this larger rectangle uses $|B_Z|\le.0144(1.962)<.029$, $|\nabla_{XY}B|<.020$. Even there $\|D\Psi-I\|<.06$. Extend over the whole Cartesian $Z$ interval between the two extreme poles, a convex box. Integration along straight segments gives $|\Psi(P)-\Psi(Q)|\ge.94|P-Q|$. The axis compression is independently one-to-one. This proves embeddedness of (2), including contact between any distinct charts, before using the normal-tube criterion.

## 5. All signed normal pairs at the same finite amplitude

Put $n^*=(D\Psi)^{-T}n^0$ and write its vertical component as $w$. Then
$$
 n^*_x=(G'-w B_X)/a,\quad n^*_y=(J'-w B_Y)/b_1,\qquad
 w=\frac{h'/k-(G'/a)x_Z-(J'/b_1)y_Z}
          {1+B_Z-(B_X/a)x_Z-(B_Y/b_1)y_Z}.                                \tag{7}
$$
These equations use derivatives in the compressed coordinates and the outward normal of the same Cartesian map. On the core $|z|\le2.80$ the denominator differs from one by less than $.0142+.014(.0194)/.980<.0145$. It follows that $|w|<.248$ and
$$
 |w-p'/k|<
 \big[.0145(.1335/.623)+(1.4/.980)(.0194)\big]/.9855<.032 .
$$
Since $a\le1$, $b_1<1.020$, and both primitives preserve coordinate sign, we have $x_\lambda(X)/X\ge a(X)$ when $X\ne0$ (the integrand $a$ decreases with $|X|$); $|y_\lambda(Y)|\ge |Y|$. With $|B_X|\le.01|G'|$, $|B_Y|\le.01|J'|$, the horizontal contribution to $n^*\cdot(F-o)$ is at least
$$
 (1-.01|w|)(G'X+J'Y)/1.020>.977(q^2+.08q).
$$
The vertical contribution $(\zeta+d/2+B)w$ is bounded below by $-.241-2.80(.032)-.0098(.248)>-.334$, using (1) on both halves. The normal length is at most $\sqrt{[(1+.00248)q/.980]^2+.248^2}<1.024q+.024$ since $q>1.31$. At $q=1.31$ one has $.977(q^2+.08q)-.334>.94(1.024q+.024)$, and the difference only increases with $q$. This proves the strict support inequality in the entire finite concave waist.

For $|z|\ge2.80$, $\lambda$ and $B$ are independent of $Z$, $k=1$, $w=h'$, and $|w|\le1$. The horizontal contribution is at least $.970(q^2+.08q)$ and the vertical contribution at least $(|z|-.96-.0098)|h'|$. In this region $|n^*|\le\sqrt{(1.031q)^2+h'^2}\le1.444$ because $q^2+h'^2\le1.96$ (integrate $2M-M'^2$ as in R1182). For $|h'|\le.50$, the actual primitive has $v=(|z|-2.9)_+\le.51$, so $q^2\ge1.96-.51^2-.0002>1.699$; the horizontal part alone exceeds $.94(1.444)$. If $|h'|\ge.50$ and $|z|\le3.91$, then $q^2\ge.95-.0002$ from the graph seam and the vertical part is at least $1.83(.50)$. Their sum exceeds $.94(1.444)$. On the entire remaining pole graph $|h'|=1$ and the vertical contribution exceeds $2.94-.01$. All signs and both pole flat rectangles are covered. Hence on the whole sphere
$$
                 (F-o)\cdot N>.94.
$$
Together with (6), the signed normal lemma of R1182 now proves reach at least $.94$ on the complete sphere for all phases. Explicitly every offset of distance at most $.94$ has positive radial support and nonsingular tangent map; its radial projection covers the direction sphere with one sheet, and its radius along a fixed ray increases strictly with signed offset. This prevents collisions even between opposite signed sheets and different charts, not only those involving the cap disks.

## 6. Diameter, whole-image displacement and scope

At $t=1$ the upper pole is the highest mark of the entire new sphere. On its own graph this follows from $G,J\ge0$. At $2.80\le z\le3.91$ the height is at most $3.91-1.92+.0098$. Throughout the core $\zeta(z)$ is increasing and its highest value there is $2.80-1.92$, with at most $.0098$ added. Lower parts lie below the upper-pole height as well. The old top pole therefore has distance at least $1.92$ from every new mark, and the new top pole with the same $X=Y=0$ realizes exactly that distance. Thus the required whole-image held lower bound is $1.92>.2D_0$. The fixed open face also has diameter $>2>.2D_0$.

For shape modulo reflection and translations, the original whole body is in the box with halfwidths $(1.04,.08,2.90)$ plus a ball of radius $1.50$ (R1172, and $p\ge0$ reduces the waist). At terminal phase subtract $o$ from the compressed reference. It now lies in the box with halfwidths $(1.04,.08,1.94)$ plus the same ball. For $|z|\ge2.80$, outward vertical excess above the new box is exactly the old vertical excess, and for smaller $|z|$ the centered coordinate has magnitude at most $1.84$ and hence zero excess. Horizontal excess coordinates are unchanged. The finite warp $\Psi$ on the actual surface displaces it by less than $.05$ relative to this box: the two primitive differences have absolute value at most $.020(1.405)$ since only the active coordinate beyond its own flat halfwidth contributes, and the added height is at most $.0098$. Therefore the terminal diameter is bounded by $2[\sqrt{1.04^2+.08^2+1.94^2}+1.55]<7.52$. The original poles have distance $8.77$. For any rigid motion including reflection the Hausdorff distance between the two whole images is at least half the difference between their diameters. In particular $\delta_E>(8.77-7.52)/2>0$.

Equations (2)–(7) use the same spatial field for the whole tube, the changed cap poses, the grip, both amplitude witnesses and every exact angular metric. The across-cap chord inequalities from R1184 apply at every pair of true cap marks because their actual position maps were used without alteration. No claim of isometry on the rest of the positive shoulders is needed for that cap constraint. In the core (3) has a true macroscopic radial deficit, and in the cap-transition regions it also has true mixed costs. Controlling those functions requires independent finite spatial corrections on this same or on a newly specified physical input.
