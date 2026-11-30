# R1184. The two translated almost rigid caps force a material chord longer than its whole route, and finite nonrigid cap data can instead shorten every cross-cap chord

On the same finite three-lobe metric as R1176, the R1180 returned meridians and complete moving caps are genuine. The particular parallel translation chosen there cannot be a limit of globally isometric tenth-diameter-thick completions as the cap amplitude tends to zero. The obstruction uses the **actual positive-curvature continuations of both caps** followed by an original path through the middle. Its endpoints lie well inside the two marked cap rim heights. We also give different finite cap functions on this same material that preserve the grip, keep a whole signed-chord radius $.94$ on their union, and shorten every cross-cap chord. They have a genuine vertical support displacement $1.92$ at the terminal pole. This cap construction does not determine the missing side field.

## 1. The marked route and the rigid continuations

In the notation and literal fixed Cartesian coordinates of R1176 and R1180 write the original equation as
$$
 G(X)+J(Y)+h(z)=.98,\qquad h=M((|z|-2.90)_+)+p(z).
$$
Set $d=.0001/14$, $r(z)=\sqrt{1.96-2h(z)-d}$. In the first quadrant well beyond the two $.01$ soft corners the horizontal section is exactly
$$
 X=1.045+r(z)\cos a,\qquad Y=.085+r(z)\sin a .                         \tag{1}
$$
Indeed the two saturated primitives contribute $G=\tfrac12(X-1.045)^2+.0001/56$, $J=\tfrac12(Y-.085)^2+.0001/56$. Take $a=\pi/4$ and the strip $|a-\pi/4|<.05$. These same marked equations remain valid on the whole strip $|z|<3.96$: even at the outermost height $G+J=4.385-3.96=.425$, so $r>.92$ in the cap and the two coordinates are far beyond their soft edges. The moving caps are prescribed, as actual positional maps on open sets, for $|z|\ge3.91$. Let $P_\pm$ be the material points in (1) at $a=\pi/4$, $z=\pm2.90$.

The initial Gaussian curvature is positive on each of the strips $2.90<\pm z<3.96$. In the ambient tangent Hessian formula for a level, the $X,Y$ diagonal entries of its Hessian are one here, the $z$ entry is $M''\ge0$, and $|h'|>0$ there. Even where $M''=0$ on the graph end, a tangent with both horizontal components zero must vanish, since $h'\ne0$. Where $0<|z|-2.9<1.01$, the formulas $M''(v)=Q(v/.01)-Q((v-1)/.01)$ and $M'(v)>0$ give the asserted positivity, including the two soft easings. None is claimed at $P_\pm$. The comparison geometry in each strip is regular, of at least class $C^{3,1}$ across its internal easing-piece joins, and smooth inside each piece.

At zero cap amplitude the two complete cap fields at terminal time are the identity and the translation $T$ of R1180. By the open-agreement theorem on a strictly positive connected material region (R848), an exact $C^2$ isometric immersion agreeing on either marked cap agrees in that pose throughout the corresponding strip. Only the open overlaps $3.91<\pm z<3.96$ are required. Equivalently, in a small positive patch and three nearby normal spatial directions the Darboux height lies on a strictly elliptic branch. Partial Legendre transformation in a nonzero normal-curvature direction gives the elliptic height comparison with locally Lipschitz principal coefficients in R848; agreement continues along the positive component. The soft joins stay strictly positive, with the indicated regularity of the reference. No continuation across a parabolic circle or into a hyperbolic waist is involved. Continuity to $z=\pm2.90$ suffices to fix the two **positions** $P_-$ and $P_+$ at the old poses. This is a consequence of the complete proposed metric, not a further hard boundary condition.

Between these endpoints take exactly (1) at $a=\pi/4$. Its material length in the frozen initial metric is
$$
 L_*=\int_{-2.90}^{2.90}\sqrt{1+r'(z)^2}\,dz,\qquad r'=-p'/r .
$$
On the active three lobes $r>1.31$. The slope on each of the four cells of a lobe of quarterlength $b$ starts at zero or ends at zero, and $|p''|\le.15$. Thus over that cell the integral of $p'^2$ is at most $.15^2b^3/3$, whether its zero is at the left or right end. The two outer lobes have $b=.25$, the middle one $b=.90$. The remaining $.20$ of the route has $r'=0$. Consequently
$$
  5.80\le L_*\le5.80+
 {4(.15)^2[2(.25)^3+(.90)^3]\over 6(1.31)^2}<5.807.                     \tag{2}
$$
Both locations have identical $X,Y$, including the sector-center offsets. The rigid lower point is its original location, the rigid upper point is its original location plus $T$. Write $\theta=.34$ at terminal phase. The clock is equal to $\theta$ on length $5.60$, and each of the two end transitions of length $1.09$ has mean angle $\theta/2$ by reflection of its integrated symmetric density. Concavity of sine and convexity of $1-\cos$ on $[0,\theta]$ give
$$
 T_y\ge6.69\sin(.34)>2.23,\qquad
 0<-T_z\le6.69(1-\cos(.34))<.384 .
$$
In particular
$$
 |P_+ +T-P_-|^2\ge [6.69\sin(.34)]^2+
               [5.80-6.69(1-\cos(.34))]^2>5.85^2.                        \tag{3}
$$
The lower bound follows, for example, from $\sin(.34)>.3334$ and $\cos(.34)>.9427$. Equations (2)–(3) contradict the length inequality for the actual image of that path. The gap in the two spatial endpoint distances is more than $.043$. All material addresses, both propagation directions and both rigid poses have been specified on the one sphere. A radial-row calculation whose meridians have different end addresses does not affect the inequality.

## 2. Nonquantitative stability for the prescribed small nonrigid caps at fixed reach

Fix any $r_*>0$, in particular $r_*=.1D_0$ for this metric. Let $U_\pm$ be two fixed small closed material disks with nonempty interior in the respective cap-strip overlaps. For every marked $C^2$ embedding $V$ of the entire sphere with reach at least $r_*$ there exists a uniform $c(r_*)>0$, independent of $V$, such that
$$
 \max\left\{
 \sup_M\|g_0^{-1/2}(V^*e-g_0)g_0^{-1/2}\|,\ 
 D_0^{-1}\sup_{U_-}|V-F_0|,\ 
 D_0^{-1}\sup_{U_+}|V-F_0-T|
 \right\}\ge c(r_*).                                                        \tag{4}
$$
The compactness argument of R1087 applies with a material **route** in place of that paper's common boundary point. Here are its relevant steps to specify exactly what regularity is being used. If all three errors tend to zero, the maps are uniformly material-Lipschitz, pinned at one point, and converge along a subsequence uniformly to $V_*$. Intrinsic distances $d_j$ on the actual images differ multiplicatively from the original $d_0$ by factors between $\sqrt{1-e_j}$ and $\sqrt{1+e_j}$. Each image has $|\kappa_i|\le1/r_*$, by the two tangent balls. A minimizing spatial geodesic of length $d_j$ therefore has unit tangent Lipschitz constant at most $1/r_*$. Such geodesics are $C^2$ for the induced $C^1$ metric: the Euler–Lagrange equation first gives continuous velocity from the absolutely continuous momentum, and then continuous acceleration. Integrating $T(l)\cdot T(l')=1-\tfrac12|T(l)-T(l')|^2$ gives
$$
 d_j^2-d_j^4/(12r_*^2)\le |V_j(p)-V_j(q)|^2\le d_j^2.
$$
Only **after taking the limit** does this imply $O(h^2)$ centered second differences on geodesics of the original smooth metric: for the original points at $-h,0,h$ use the two upper bounds for the short chords and the lower bound for the double chord in the parallelogram identity. Original chart-coordinate lines differ by $O(h^2)$ in their endpoints, which the limiting Lipschitz map absorbs. Testing divided second differences against smooth compactly supported functions and using polarization gives $V_*\in W^{2,\infty}_{\rm loc}$. Infinitesimal chords then give $V_*^*e=g_0$ pointwise for its $C^{1,1}$ representative. The proof asserts no uniform marked Hessian bounds on the input almost-isometries.

On the strict positive strips this is sufficient for the local upgrade used in R1087. For completeness, Conti, De Lellis and Székelyhidi, *h-principle and rigidity for $C^{1,\alpha}$ isometric embeddings*, Corollary 4, gives local uniformly convex $C^{2,\beta}$ image graphs for a $C^{1,\alpha}$ isometric immersion of a positive $C^{2,\beta}$ metric if $\alpha>2/3$. These conditions hold on compact interiors of the above strips, including across the quintic easing joins, with for instance $\alpha=3/4,\ \beta=1/2$. The theorem is a local statement with open planar domain. On a small graph the material-to-planar coordinate map is $C^{1,1}$ with $C^{1,1}$ inverse. The graph second form therefore pulls back to a continuous Hölder second form $b$ in the original material coordinates. The a.e. Gauss formula $\partial_{ij}V_*=\Gamma^k_{ij}(g_0)\partial_k V_*+b_{ij}N$ follows by differentiating the exact first form and projecting its Hessian. Its right side is continuous, hence is the classical second derivative on the patch. Now $V_*$ is a marked $C^2$ exact immersion on both strict-positive components, and agrees exactly in the two specified poses on the two open disks. Apply the open-agreement propagation of Section 1 separately and take the continuous endpoint limits. The metric of $V_*$ is exact also on the connecting route. Equations (2)–(3) again contradict its length bound. This proves (4). The printed local regularity corollary and hypotheses are available in the authors' manuscript, Section 1.1.2, pp. 4–5: https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/iso60.pdf .

In particular there exist $\eta_*>0$, $e_*>0$ such that, for any $0\le\eta<\eta_*$, **no** completion of the terminal R1180 cap data at reach $r_*$ has relative metric error $<e_*$. Indeed the genuine two reciprocal graph functions on the two disks converge to their two respective rigid poses, uniformly as $\eta\downarrow0$. Choose their errors less than $c(r_*)D_0/2$ and apply (4). No numerical value of $e_*$ relative to $10^{-6}$ follows. For $\eta=0$ exact obstruction did not need a reach bound. For positive $\eta$ we have not applied positive-$K$ uniqueness to a nonisometric rigid comparison. Only the limiting isometric immersion has those rigid cap poses. The original field's exact meridian metric, two exact side strips, full-cap isometries, macro shape and R1182 nonlocal tube criterion remain valid. In particular the signed tube of the comparison itself can be studied on the original Run149 independently.

## 3. A changed pose and finite changes of both complete caps

Here is a different pair of caps on that same original metric. Write $\tau=t^2$, $\lambda=1+.01\tau$, $d=1.92\tau$. The lower and upper graphs retain the actual closed domains $G+J\le.475$. Use the positive horizontal primitives, anchored at zero,
$$
 x_\lambda'^2=1+(1-\lambda^2)G'^2,\qquad
 y_\lambda'^2=1+(1-\lambda^{-2})J'^2 .
$$
Set the actual maps to
$$
 (x_\lambda(X),y_\lambda(Y),\ \pm[4.385-\lambda G-\lambda^{-1}J])
             -\mathbf1_{\{+\}}d\,e_z .                                       \tag{5}
$$
There is no residual horizontal displacement of one cap relative to the other. The parameter amplitude $.01$ is specified and its costs here are proved directly. Both graphs meet the original maps at $t=0$ and depend continuously in strong $C^2$ through the whole phase. The lower open rectangle $|X|<1.04, |Y|<.08$ is fixed pointwise. On both disks the two diagonal metric entries return by the definitions of $x_\lambda',y_\lambda'$; the mixed term returns because $\lambda\lambda^{-1}=1$. These are complete nonrigid marked caps for each $t>0$: their polar tangent plane is fixed up to the stated translation, while horizontal distances from the origin of the two marked $X$-axis and $Y$-axis rim points change in opposite directions, and the values of the two principal graph curvatures on interior one-coordinate bends change. A planar open subset of the original flat rectangular face fixes the rigid motion if the cap were congruent **as a marked map**, so, for example, $x_\lambda(X)\ne X$ on the open bending portion rules this out.

Every signed normal chord test at $r=.94$ is satisfied strictly for two distinct points of the same complete cap. In fact write $a=x_\lambda'$, $b=y_\lambda'$, and $P=\lambda G\circ x_\lambda^{-1}$, $Q_c=\lambda^{-1}J\circ y_\lambda^{-1}$. In these physical Cartesian planar coordinates the height is a constant plus or minus $P+Q_c$. Its Hessian is diagonal with magnitudes
$$
 P''=\lambda G''/a^4,\qquad Q_c''=\lambda^{-1}J''/b^4 .
$$
This follows by differentiating the two actual primitives, including the derivative of the denominator. On the complete cap $G'^2+J'^2\le.95$, $a^2\ge1-.0201(.95)>.9809$, $b^2\ge1$. Thus the planar Hessian operator norm is at most $1.01/.9809^2<1.050$. The planar domain is convex: the defining terms $G\circ x_\lambda^{-1}$ and $J\circ y_\lambda^{-1}$ have the nonnegative second derivatives just found up to positive constants, hence have convex sublevel sum. Along the full planar segment between any two marks Taylor's integral formula bounds twice the absolute normal component of their chord by $1.050$ times the squared planar chord, after division by the base-point graph length factor, at least one. The actual squared spatial chord is at least this planar square. The strict radius works because $.94(1.050)<1$. This includes cap edge points and chords from an interior mark to a different sector. A signed test for cap-to-cap pairs follows even more directly from their minimum vertical separation, at least $7.82-1.92-.0095>5.89>2(.94)$. These assertions concern the actual full unit normals of the graph caps; interaction with the yet-to-be-attached side cannot be inferred from a cap-only chord estimate.

All initial material paths joining the two caps are consistent with the new two complete terminal graphs as far as their length inequalities are concerned. In fact for **any** upper point and independently any lower point, the squared Euclidean chord decreases by more than $20\tau$ for $t>0$. To see this, let $Z\ge7.82$ be the original vertical separation and let its decrease be $b_0$. From (5), $1.9105\tau\le b_0\le1.9295\tau$ since each cap has $G+J\le.475$. The $X$ chord is nonexpansive; every $x_\lambda'$ is positive and at most one on the required segment between the two labels. On the same horizontal bounding rectangle, $y_\lambda'^2\le1+.019\tau$ since $1-\lambda^{-2}\le.02\tau$ and the maximum $J'^2$ reached between any two cap labels is at most $.95$. Each cap has $|Y|<1.07$, so the possible gain in horizontal squared chord is at most $.019\tau(2.14)^2$. The actual axial squared decrease is $2Zb_0-b_0^2\ge[2(7.82)(1.9105)-1.9295^2]\tau$. Subtracting the horizontal cost leaves more than $20\tau$. The original Euclidean chord is bounded by the length of **every** original material path between those labels. The same conclusion, with its strict margin, therefore applies to every such path, including diagonally crossed cap marks, without claiming that a particular meridian minimizes length. The initial high pole and the highest new cap point are separated in height by $1.92$ at terminal time. Only a full same-field bound on the height of the intervening side could turn this cap fact into a whole-image held lower bound.

For the rigid limit of the *new* pose the original two protected shoulder strips can be taken in their respective rigid poses and every cross-shoulder Euclidean chord decreases: their original vertical separation is at least $5.80$ and it is decreased by $1.92\tau$ with horizontal coordinates unchanged. Thus the specific obstruction (3) is removed on its entire strip and on every cross-strip pair. At finite amplitude no global positive-shoulder continuation is assumed to be rigid. Equations (5) provide the actual two moving marked boundary functions and their first two derivatives; constructing the whole returning field with the original three metric entries and the required signed tube is a further spatial problem. No cap-only estimate proves this completion.
