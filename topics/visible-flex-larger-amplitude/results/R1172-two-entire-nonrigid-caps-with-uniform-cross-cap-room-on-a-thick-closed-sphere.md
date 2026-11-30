# R1172. Two complete nonrigid caps on a new thick closed sphere, with uniform cross-cap room and a fixed marked metric

On a single material sphere, this construction gives a continuous $C^2$ family of embeddings, a pointwise fixed open grip, and two complete disk-shaped parts on which all three entries of the metric are exactly the initial ones throughout the motion. Both boundary circles actually leave their initial planes. The moving upper end supplies a held distance greater than $2.05$. The initial diameter is less than $9.18$ and the reach over the whole family is at least $.94$. The result includes every chord between the two caps, in either angular direction. There is a substantial radial metric error on the side of the comparison field. The prescribed data for this problem differ from the complete rigid collars and the two rigid hemispherical caps considered in R1170.

## 1. Closed reference body and all material coordinates

Use orthonormal coordinates $(X,Y,Z)$, constants
$$
 e=.01,\quad A=1.04,\quad B=.08,\quad C=2.90,\quad R=1.40.
$$
Put $Q=0$ on $(-\infty,0]$, $Q=1$ on $[1,\infty)$, and $Q(v)=10v^3-15v^4+6v^5$ between them. Thus $Q$ is $C^2$, is nondecreasing, and $Q(v)+Q(1-v)=1$. Write
$$
 L(d)=\int_0^{d_+}(d-u)Q(u/e)\,du,\qquad
 G(X)=L(|X|-A),\qquad J(Y)=L(|Y|-B).
$$
Define $M$ on $s\ge0$ by $M(0)=M'(0)=0$ and
$$
 M''(s)=Q(s/e)Q((1+e-s)/e).
$$
The integral of $M''$ is one. Its first moment is $.505$, since the integrand is symmetric about $.505$. From $s=1.01$ onward $M(s)=s-.505$. In $0\le s\le1$ it agrees with $L(s)$. The material surface $S$ is the regular level
$$
 G(X)+J(Y)+M((|Z|-C)_+)=R^2/2=.98.                                      \tag{1}
$$
Throughout this article the coordinates of (1) refer to material labels. The base position $p=(X,Y,Z)$ will occasionally be displaced to obtain the actual initial reference. The ambient defining potential in (1) is convex and $C^4$, including the planes $|Z|=C$. The level is compact and has interior containing the origin. Its outward radial derivative never vanishes on the level by convexity, the strict separation of the origin from the level, and differentiability. Radial projection therefore identifies $S$ with a sphere. This specification includes every mark and every seam.

The two cap disks $D_\sigma$, for $\sigma=\pm1$, are the parts $\sigma Z\ge3.91$. Their *complete* common parameter domain is $G+J\le.475$. The graph heights are
$$
 Z=\sigma(4.385-G(X)-J(Y)).                                                 \tag{2}
$$
The level $G+J=.475$ is one regular closed Jordan curve. It bounds the convex planar sublevel. Its straight pieces where one derivative vanishes are included. For each horizontal primitive $P=G$ or $J$ one has
$$
 2P-e^2\le (P')^2\le2P.
$$
Indeed in the increasing branch the derivative of $(P')^2-2P$ is $2P'(P''-1)\le0$. Its loss on the interval $0<d<e$ is at most $\int_0^e2d\,dd=e^2$ and it is constant thereafter. Thus on the whole rim the squared slope of (2) lies in $[.9498,.95]$. The tangent planes turn by more than $44$ degrees from the horizontal there. One may also take a seam a positive distance inside this graph, for example $\sigma Z=3.92$. The annular interval between these two seams has the exact graph on both sides of the inner seam. No jump in a second jet is needed at either seam.

## 2. Initial intrinsic data and a quantitative diameter and tube on the base level

Let $\Phi$ denote the ambient potential in (1). Its Hessian has operator norm at most one. For $s=(|Z|-C)_+\le1$ the same primitive estimate gives $|\nabla\Phi|^2\ge 1.96-3e^2$ everywhere on the level. For $s\ge1$, $M'(s)\ge M'(1)=1-e/2=.995$. The full level therefore has $|\nabla\Phi|\ge.995$. For $r<.995$ the interior ball centered at $p-rN$ is contained in $\{\Phi\le.98\}$, where $N=\nabla\Phi/|\nabla\Phi|$. Indeed in this ball $N\cdot(q-p)\le-|q-p|^2/(2r)$, and the upper second-order support bound for $\Phi$ proves strict inequality away from $p$. The outer ball is disjoint by convexity. In particular signed normals of lengths at most $.97$ are injective and nonsingular. To see the global assertion directly, the two ball inequalities at $p$ imply that $p$ is the unique nearest point to $p+\ell N(p)$ when $|\ell|\le.97$. A second representation would give another nearest point. The curvature bound follows from $|\nabla\Phi|^{-1}\|\nabla^2\Phi\|$.

Here is a bound for the diameter using all three coordinates at once. Put $d_x=(|X|-A)_+$, $d_y=(|Y|-B)_+$. Since $L(d)\ge(d-e)_+^2/2$, when $s\le1$ the distance to the box of half widths $(A,B,C)$ is at most $R+\sqrt3\,e$. When $s\ge1$, the tangent lower bound $M(s)\ge s-.505$ gives $s\le1.485$ and
$$
 (d_x-e)_+^2+(d_y-e)_+^2+s^2\le1.96+.01+(s-1)^2\le2.205225 .
$$
Restoring at most $\sqrt2\,e$ to the norm gives a distance less than $1.50$ in this case also. Hence
$$
 D_{\rm base}\le 2\sqrt{1.04^2+.08^2+2.90^2}+3<9.17,\qquad |Y|\le1.49 .    \tag{3}
$$

In the central extrusion $|Z|\le C$, parametrize the full horizontal boundary $G+J=.98$ by periodic arclength $a$ with counterclockwise planar trace $c(a)$, outward unit normal $n(a)$ and curvature $\kappa(a)\ge0$. Define
$$
 w(z)=\sin^6(\pi(z+2.70)/1.80)\quad(|z|\le2.70),\qquad w=0\quad\text{outside}.
$$
For one positive $\epsilon$, fixed before any phase is selected, the actual initial immersion $P_\epsilon$ is $(c(a)+\epsilon w(z)n(a),z)$ on the central side and is the inclusion elsewhere. There is a full open stationary overlap near each end of this side. In particular the cap labels and their initial locations do not change. The metric on the side is
$$
 g_*=(1+\epsilon\kappa w)^2 da^2+(1+\epsilon^2 w'^2)dz^2 .                  \tag{4}
$$
Its intrinsic curvature is
$$
 K=-\frac{\kappa\epsilon w''}{(1+\epsilon\kappa w)(1+\epsilon^2 w'^2)^2}.
$$
There are genuine regions of each sign on every curved horizontal sector. Straight horizontal sectors have $K=0$. On (2) the metric components are $(1+G'^2,G'J',1+J'^2)$. On the other parts they are those of the actual inclusion (1). For example where $s>0$ the height derivatives in an $(X,Y)$ chart are $-\sigma(G',J')/M'(s)$ and $g_{ij}=\delta_{ij}+Z_iZ_j$. At $s=0$ one uses the regular $(a,z)$ coordinates or solves (1) for a horizontal coordinate with nonzero derivative. These formulas determine one fixed metric on all the charts, including open sets with nonzero mixed component. Later choices of cap deformations do not change it.

## 3. A finite motion of the entire carrier and its signed tube

Set $b=2.88$, $d=.06$, $N_c=1.51$ and $\Theta=.83t^2$, $0\le t\le1$. On $[-b,-b+d]$ use the rising window $Q((z+b)/d)$, on $[-b+d,b-d]$ use one, on $[b-d,b]$ use its reflection, and outside $[-b,b]$ use zero. Denote this even function by $\chi$. Its mass is $2b-d=5.70$. Put $k=\Theta\chi/5.70$ and $\phi(z)=\int_{-\infty}^z k$. Thus $0\le k<.146$, $0\le\phi\le\Theta$, and $\phi(-z)=\Theta-\phi(z)$. In the $(y,z)$ plane let
$$
 U=(\sin\phi,\cos\phi),\quad E=(\cos\phi,-\sin\phi),\quad
 A_n'=U,\quad A_n(z)=z e_z\ \ (z\le-b),\qquad
 \Gamma=A_n+N_c(E-e_y).
$$
The ambient map used at this step is
$$
 B_t(X,Y,z)=X e_x+\Gamma(z)+Y E(z).                                          \tag{5}
$$
Its spatial columns are $e_x,E,A_Y U$, with $A_Y=1-(N_c+Y)k$. For $|Y|\le1.49$, $.56<A_Y\le1$. The full solid contracts in volume for $t>0$: the Jacobian $A_Y$ is strictly smaller than one on a nonempty open set inside it and is never greater than one. Global injectivity on this solid follows from the argument in the next paragraph. Thus the terminal image of the base boundary is incongruent to the original base boundary, including under orientation reversal. In fact the infimum of surface Hausdorff distance over all rigid motions is positive. A sequence of motions attaining zero in the limit would have bounded translations, so a subsequence would converge in the full Euclidean group and give congruence.

We verify the full signed normal product for $B_t(S)$ at $\epsilon=0$ before perturbing it. Cut in the real straight collars at $z=\pm2.89$. In the central section the side normal is the horizontal planar normal resolved in the frame $e_x,E(z)$. Its signed product is (5) evaluated at the corresponding horizontal point $c(a)+\ell n(a)$, for $|\ell|\le.97$. The planar contour is regular and has the same rolling balls as in Section 2, in its own plane. Its signed product is embedded and regular on this interval. The whole horizontal range of the displaced labels is $|Y|\le2.46$. On this range $(N_c+Y)k\le3.97(.146)<.58$. Map (5) is injective on this enlarged horizontal band for all $z$. Indeed at fixed $Y$ the world vertical coordinate has derivative $A_Y\cos\phi>0$ and spans the real line on extending the two straight carrier axes. At fixed world vertical coordinate the world horizontal $y$ coordinate is strictly increasing in $Y$ with derivative $1/\cos\phi$, by the two-dimensional Jacobian and the preceding vertical derivative. The $X$ coordinate is preserved. This proves central injectivity and nonsingularity for nonadjacent as well as adjacent sections.

Beyond either cut the surface is a rigid image of its base end. Cap normals cannot bring an end point across its own cut plane. In the upper end write $z=C+s$. Since $0\le M'(s)\le s$ and $|\nabla\Phi|\ge.995$, one has $z-.97N_z\ge C+s(1-.97/.995)\ge C$ in the original coordinates. In the straight collar below $C$ the normal is horizontal. The lower end has the reflected inequality. The interior of the central product stays strictly between the respective cut half-planes: its signed coordinates in the axial cut directions have $z$ derivative $A_Y\cos(\phi-\phi_{\rm cut})>0$ at each fixed enlarged horizontal label. The two exterior products are also mutually disjoint. In world vertical coordinate $\Gamma(2.89)_z\ge-2.89+5.78(1-1.51\cdot.146)\cos(.83)>.13$. Relative to that center the upper signed normal product has vertical coordinate at least $-2.46\sin(.83)>-1.82$ because its original axial coordinate relative to the cut is nonnegative. The lower product lies in $z\le-2.89$. At each common cut the descriptions agree on a genuine open straight collar. These arguments prove that the *entire* signed product of the unperturbed bent sphere is an embedded regular three-dimensional product through radius $.97$ for all phases.

The terminal displacement can be bounded by a support of the entire moving image. Use $v=-E(+\infty)=(-\cos\Theta,\sin\Theta)$ in the vertical plane. The original upper flat mark with $Y=-.08$ and $Z=4.385$ gives
$$
 h_0(v)\ge4.385\sin\Theta+.08\cos\Theta .
$$
Here $h$ is the supremum of the scalar product over the whole image. The carrier contribution $\Gamma\cdot v$ is nondecreasing in $z$, since its derivative is $(1-N_c k)\sin(\Theta-\phi)$, and is constant above the bend. Also $|Y|\le1.49$. By the reflection identity for $\phi$, the two reflected sine values sum to $2\sin(\Theta/2)\cos(\Theta/2-\phi)\le2\sin(\Theta/2)$. It follows that
$$
 h_1(v)\le-b\sin\Theta+2b\sin(\Theta/2)-N_c(1-\cos\Theta)+1.49 .
$$
At $\Theta=.83$ the difference is greater than $2.08$ (for instance use $.7378<\sin(.83)<.7381$, $.6747<\cos(.83)<.6751$ and $\sin(.415)<.4033$). It bounds the distance of the indicated old mark to the entire terminal image and thus bounds the symmetric Hausdorff distance from below. It uses no tracking of a free single material point in place of the whole image.

## 4. Releasing both full caps in actual space

Take one sufficiently small $\eta>0$ and set $\lambda=1+\eta t^2$. On a compact coordinate interval containing the body and a fixed neighborhood of it, form the odd increasing functions
$$
 x_\lambda(X)=\int_0^X\sqrt{1+(1-\lambda^2)G'(\xi)^2}\,d\xi,\qquad
 y_\lambda(Y)=\int_0^Y\sqrt{1+(1-\lambda^{-2})J'(\xi)^2}\,d\xi .           \tag{6}
$$
The radicands are bounded below by $.9$ after decreasing a single upper bound for $\eta$. Let $m(z)=2Q((z+1)/2)-1$. It is odd and equals the sign of $z$ for $|z|\ge1$. In the following definition $(X,Y,z)$ are the components of the *actual marked initial point* $P_\epsilon$, including its side displacement wherever present. The position on the whole sphere is the single vector
$$
 \begin{split}
 H_\lambda(X,Y,z)&=-m(z)\big[(\lambda-1)G(X)+(\lambda^{-1}-1)J(Y)\big],\\
 F_t&=x_\lambda(X)e_x+\Gamma(z)+y_\lambda(Y)E(z)+H_\lambda(X,Y,z)U(z).
 \end{split}                                                                 \tag{7}
$$
The entire middle, both return shoulders and both faces use the same clocks and the same carrier. In particular the carrier is evaluated at the original $z$. Its derivatives are not those obtained by substituting $z+H_\lambda$ into (5). At $t=0$, (7) is exactly $P_\epsilon$. Quotient labels at period $a+|c|=a$ agree as marks with their entire jets. The ingredients are at least $C^2$ together in time and material coordinates and give a strong $C^2$-continuous curve on the compact surface. The definition extends across all old cut lines. At the saturation circle of the cap the function $M$ and its derivatives through order two join their affine continuation. Thus the actual positions and their full two-jets there come from a single formula.

On $D_\sigma$, in its own rigid end frame, (7) is
$$
 \left(x_\lambda(X),y_\lambda(Y),\,\sigma[4.385-\lambda G(X)-\lambda^{-1}J(Y)]\right).       \tag{8}
$$
In this expression the constant translation identifying the end frame is included. Its $XX$ and $YY$ first-form entries are exactly $1+G'^2$ and $1+J'^2$. The mixed entry is $(\lambda G')(\lambda^{-1}J')=G'J'$. These are the original marked coefficients on the complete cap. Thus each full disk and any cap-internal path retains the marked intrinsic metric for every phase. The angular and radial loop periods on each disk are those of the single-valued Cartesian map (8). For clarity, its full two-jet in this frame is given by the first columns $(x_\lambda',0,-\sigma\lambda G')$, $(0,y_\lambda',-\sigma\lambda^{-1}J')$ and the second columns $(x_\lambda'',0,-\sigma\lambda G'')$, zero, $(0,y_\lambda'',-\sigma\lambda^{-1}J'')$. These formulas describe the edge values as well as the interior.

At every positive phase each entire rim is nonplanar. On its horizontal coordinate axes the two opposite pairs have $(G,J)=(.475,0)$ and $(0,.475)$ respectively. In the end frame each pair lies on a horizontal line in its own independent horizontal direction. Any affine plane containing both such directions would be horizontal, whereas their heights differ by $.475(\lambda-\lambda^{-1})$. This also excludes a material relabeling of the initial planar rim. The same test works for any level $G+J=\mathrm{const}>0$ on the exact graph. In the straight carrier collars $2.88<|z|<2.90$ the level is $.98$ and $H_\lambda$ again separates the two opposite pairs in height. Thus the two released rims are not hiding a complete unaltered rigid central collar immediately below them. On the lower planar open rectangle $|X|<1$, $|Y|<.03$ the two functions $G,J$ vanish, the integrals in (6) are the identity, and the entire lower frame is fixed. This is a pointwise open grip of diameter greater than $2$.

## 5. Every upper-to-lower material chord

In the unperturbed reference choose arbitrary points $p_-,p_+$ in the two complete disks, of any two angular labels. Write $d=p_+-p_-$ and $d_z\ge7.82$. The initial locations of these points coincide with the actual $P_\epsilon$ locations for every $\epsilon$. The Euclidean segment between them lies in $|Y|\le1.49$. The squared speed along its image under (5), in affine parameter $\xi\in[0,1]$, is $|d|^2-(1-A_Y^2)d_z^2$. Using $1-A_Y^2=(N_c+Y)k(1+A_Y)\ge.02k$ everywhere along the segment and integrating through the whole bend gives
$$
 |d|-\operatorname{length}(B_t([p_-,p_+]))
 \ \ge\ \frac{.02\,d_z^2}{2|d|}\int_0^1 k(z_-+\xi d_z)d\xi
 \ =\ \frac{.02\,d_z}{2|d|}\Theta
 \ >\ .007\,t^2 .                                                          \tag{9}
$$
Here $|d|<9.17$. No straight segment is asserted to be a material path on the sphere. It is an ambient comparison whose endpoints are correct. The two physical endpoint perturbations (6)–(7) have combined norm at most $C_1\eta t^2$ uniformly on both disks by bounded parameter derivatives on a compact set. For instance $C_1$ can be defined as twice the maximum of the norm of the $\lambda$ derivative of (8) on the two disk domains and $1\le\lambda\le1+\eta_0$, with $\eta_0$ chosen for the radicand bound above. The end rotations and translations do not amplify this norm. Choose $\eta$ also so $C_1\eta<.003$. The terminal-to-initial separation estimate is then uniform in time, including the strong zero-phase limit:
$$
 |F_t(p_+)-F_t(p_-)|\le|P_\epsilon(p_+)-P_\epsilon(p_-)|-.004t^2 .
$$
In particular every cross-cap chord is shorter than every original surface path between the same pair for $t>0$. This includes either angular orientation and all crossed labels. A chord between two marks *of the same cap* has the intrinsic upper bound from (8) along paths in that cap. Formula (9) is only about intercap pairs.

## 6. One choice of the parameters with all the geometric conclusions

The map $(t,\epsilon,\eta)\mapsto F_t$ is continuous into $C^2(S,\mathbb R^3)$ uniformly over $t\in[0,1]$. The signed product determined from its exterior unit normal is continuous in the $C^1$ topology on $S\times[-.94,.94]$. At $\epsilon=\eta=0$ Section 3 gives an injective regular product even on the larger compact interval $[-.97,.97]$. Here is the stability argument. In finitely many material product coordinate neighborhoods the smallest singular value of the derivative on the inner compact product has a common strictly positive lower bound. By uniform continuity of the derivative, integration along a coordinate segment gives a uniform lower Lipschitz bound for close pairs after shrinking the neighborhoods. The same estimate, with a smaller positive constant, applies to sufficiently $C^1$-close products. For pairs at least the resulting chart distance apart, the minimum baseline spatial separation on the compact set of pairs *at equal time* is strictly positive. A small uniform $C^0$ change preserves it. These two estimates prove injectivity and regularity for every phase at once. Any point at distance less than $.94$ from a closed embedded smooth surface has a nearest point, and lies on its signed normal at that distance. Two nearest points would contradict this injectivity. Thus $\operatorname{reach}(F_t(S))\ge.94$. The same perturbation argument on the positions, with (3), gives $D_0<9.18$ and the terminal held distance $>2.05$. Consequently $.94>.1D_0$ and each of the grip and held diameters is greater than $.2D_0$.

At the two baseline phases $0,1$ the enclosed volumes differ strictly by Section 3. Any Euclidean isometry, allowing an orthogonal transformation of determinant $-1$, preserves enclosed volume and carries the bounded complement component to the bounded one. The infimum of the Hausdorff distance over these transformations is attained: the orthogonal group is compact and translations in a bounded-distance minimizing sequence stay bounded. The baseline quotient distance is therefore strictly positive. Uniform perturbation of the two compact endpoint images changes that quotient distance by at most the sum of their Hausdorff perturbations. This proves $\delta_{\rm E}>0$ also for the actual (7). Equivalently continuity of the bounded enclosed volume follows here directly from the integral of the oriented position against its area normal. Choose $\epsilon,\eta$ once in the intersection of the positive neighborhoods just proved, with $\eta$ satisfying (9). This is an existence specification of parameters, with actual definite diameter, reach, grip and held bounds; it does not certify an arbitrary numerical choice made afterward.

The initial curvature signs on the strictly curved parts of the two true caps are preserved also on the deformed disks: their two normal second-form diagonal entries have the same sign there. More explicitly, for a graph parametrized by (8), the unsigned diagonal factors are proportional to $\lambda G''/(x_\lambda')$ and $\lambda^{-1}J''/(y_\lambda')$, multiplied by the positive other horizontal derivative and divided by the area density. The mixed entry of the second form is zero. The two cap normal images both start within angular radius $\arctan\sqrt{.95}$ of their respective axial directions. At positive $\eta$ this radius increases by an arbitrarily small amount uniformly, as follows from (8) and its derivatives. The two end axes remain separated by at least $\pi-.83$. Thus the two actual cap normal images stay disjoint, with a strict angular gap, throughout the motion. This explains exactly why the overlapping complete positive hemispheres in R1170 do not give the same obstruction to these two cap data. The normal image of the whole side and the intrinsic curvature of any further solution still enter a full Gauss budget.

## 7. What the side still costs

Take the positive $Y$ extreme in the central section and $z=0$. In the baseline this mark has $Y=B+L^{-1}(.98)>1.48$, and the terminal curvature rate is $k=.83/5.70$. The coefficient on the unit original vertical material direction for (5) is $[1-(1.51+Y)k]^2<.33$. The initial coefficient is one. The ratio varies continuously also for the fixed-mark perturbation (7), with the actual metric (4). Decreasing the common upper bounds for $\epsilon,\eta$ if necessary, the relative error on this one true station is greater than $.60$ for the changed field. The result gives no whole-metric one-part-per-million endpoint or limiting family. In particular the tube proof is for (7); a different side solving the metric equations requires its own thickness estimate.

For a reconstruction on the remaining domain the given Cauchy circles are the two full vectors (8) with the displayed first and second derivatives. The side has the metric (4) through its central part and that of (1) through its two return shoulders. In any local material coordinates it must have a single Cartesian field $X$ satisfying $X_i\cdot X_j=(g_*)_{ij}$ for all three pairs, with complete periodic trace and the two cap collars above. The sign-changing and flat sectors found after (4) belong to this same boundary problem. Iterating along independent fixed-angle lines does not solve the mixed coefficient or the angular period. Both entire disks, the all-pair intercap estimates and the complete normal tube already established refer to a common material sphere and a common physical comparison, so they can be used as boundary data and quantitative geometry for this specific remaining problem.
