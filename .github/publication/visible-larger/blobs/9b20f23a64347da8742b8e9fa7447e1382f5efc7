# R1072. Restoring both diagonal rows on the entire thick R1061 torus and the obstruction to removing the shear inside parallel slices

On the unchanged marked torus and metric of R1061 there is a strong \(C^2\) path of closed embeddings with \(g_{\theta\theta}\) and \(g_{\sigma\sigma}\) exactly the reference over the *entire* surface at every phase. The complete two shoulders and horizontal face at each end move by one translation, with the lower end fixed. Both axial walls undergo signed angular transport measured in each real nonround loop's arclength, and both transports return with their full jets at the upper rim. The terminal lies in the free slab of width 5.40. Its reach, and that of every intermediate surface, is \(>.59\); the original Cauchy labels on the held patch, its diameter, whole-image displacement and Euclidean noncongruence meet the stated geometric bounds. This is a single complementary physical family to R1069, in which the original radial entry still differed by .544375 at a real wall station.

Here the sole unfulfilled first-form entry is the mixed one. We give its actual formula and a macroscopic lower bound on this family. Any parametrization whatsoever of this particular terminal image also fails the full \(10^{-6}\) metric test by a quantitative area gap. A further geometric restriction applies to *arbitrary shapes* of parallel planar angular slices, independent of this construction. With both diagonal rows exact, some mark on each such slice has purely tangential horizontal velocity. With all three rows exact, the full parallel-slice wall is forced to be a rigid image of the original wall. Thus a full spatial solver must be allowed to change the physical image and leave the parallel-slice class. No run or new numerical parameter is declared here.

## 1. Fixed positions and material coordinates

Use the R1061 bare torus of revolution \(P=(r\cos\theta,r\sin\theta,z)\), whose meridian is the Euclidean outer parallel at radius \(R=1.27\) of the planar sum of the rectangle of half-widths \((.15,2.65)\), centered at \((2.95,4)\), and an \(\ell^8\)-disk of radius .08. The full vertical walls are \(r_i=1.45\) and \(r_o=4.45\) for \(z_l=1.35\le z\le z_h=6.65\). The bottom and top faces are at 0 and 8. The closed meridian clock \(\sigma\) and the angular circle \(\theta\) have the same original addresses as R1061. Put
\[
 \beta_r(\theta)=(r\cos\theta+\eta(r\sin\theta),r\sin\theta),\quad
 \eta(y)=.04y+.003y^2+.00055y^3,\quad a(z)=.18\sin(\pi z/4).
\]
The actual reference is \(F_0=(\beta_r+a e_1,z)\), with \(e_1\) the first horizontal direction; the metric is \(g_0=dF_0^T dF_0\). On each wall use its own arclength \(s=s_r(\theta)\bmod\ell_r\), measured from \(\theta=0\), with unit tangent \(T_r(s)=\partial_s\beta_r\) and \(b_r=T_r\cdot e_1\). In this chart
\[
          g_{0,ss}=1,\qquad g_{0,sz}=a'b_r,\qquad g_{0,zz}=1+a'^2 .  \tag{1}
\]
The two periods \(\ell_{r_i},\ell_{r_o}\) need not agree. We only translate a coordinate on its own periodic circle; cap points keep their original \(\theta\).

Use \(S(v)=10v^3-15v^4+6v^5\) on \([0,1]\), extended by 0 and 1 at the two sides. It is \(C^2\), monotone, flat to second order at 0 and 1 and \(|S'|\le1.875\). Set \(u=z-4\). Let \(j\) be the even cutoff equal to one for \(|u|\le2.30\), zero for \(|u|\ge2.60\), and \(1-S((|u|-2.30)/.30)\) between. Define the odd \(W\) by
\[
 W(u)=\operatorname{sgn}(u)\,S(|u|/.12)\,[1-S((|u|-2.15)/.13)] .
\]
It is \(C^2\) at zero as well, and \(|W|=1\) on each \(.12\le|u|\le2.15\). It vanishes outside \(|u|<2.28\), in particular on neighborhoods of both true wall rims. For \(0\le t\le1\) let \(\lambda=S(2t)\), \(\gamma=\gamma_* S(2t-1)\), where the one positive constant \(\gamma_*<.99\) is specified below.

Use these actual scalar derivatives on the axial material interval:
\[
 \begin{split}
 A'(z)&=(1-\lambda j(z-4))\,a'(z),\\
 \Omega'(z)&=\gamma W(z-4)\sqrt{1+a'(z)^2},\\
 h'(z)&=\sqrt{1+a'(z)^2-A'(z)^2-\Omega'(z)^2},\\
 A(z_l)&=a(z_l),\qquad \Omega(z_l)=0,\qquad h(z_l)=z_l.            \tag{2}
 \end{split}
\]
Here \(j(z-4)\) denotes the even cutoff with argument \(u\) just defined. Before \(t=1/2\), \(\Omega'\) vanishes identically. For the later stage \(\lambda=1\), \(A'=0\) on \(|u|\le2.30\), including the entire support of \(\Omega'\). This proves \(A'\Omega'=0\) at *every* material point and phase. In the zero-twist regions \(h'^2=1+a'^2-A'^2\ge1\). On the support of the twist \(h'^2=(1+a'^2)(1-\gamma^2 W^2)\ge1-.99^2>0\). All primitives have at least the spatial and time regularity required by the two-jet calculation. In particular the square root is taken on one uniformly positive interval.

The time-independent full-height integral \(I(\gamma)=\int_{z_l}^{z_h}h'(z)\,dz\) in the second stage, with \(\lambda=1\), is continuous and strictly decreasing for \(0\le\gamma\le.99\). It is at least 5.30 at zero. At .99 use the two plateaus of combined length \(2(2.15-.12)=4.06\); the remaining length is 1.24 and \(1+a'^2<1.021\). Thus
\[
          I(.99)\le1.011\,[\,4.06\sqrt{1-.99^2}+1.24\,]<1.84<2.70 .
\]
There is exactly one \(\gamma_*\in(0,.99)\) with \(I(\gamma_*)=2.70\). The same fixed root is used on both walls for every phase. This is a material arclength and endpoint shooting equation for the actual position, not a sampled mean.

The angular primitive itself also vanishes at \(z_h\). Indeed \(a'(4+u)=a'(4-u)\), so \(\Omega'\) is odd about 4. It follows that \(\Omega=0\) on *both* \(|u|\ge2.28\) rim neighborhoods. It need not vanish in the interval between the lobes of \(W\), even where the derivative happens to vanish. In that entire interval \(A'=0\) whenever \(\gamma\ne0\). All occurrences of \(\Omega\) below use its actual integrated value.

## 2. The single Cartesian field and its first forms

On each wall use the position
\[
       F_t(s,z)=(\beta_r(s+\Omega(z))+A(z)e_1,\ h(z)).              \tag{3}
\]
Here \(\beta_r(s+\Omega)\) is expressly \(\beta_r\bigl(s_r^{-1}(s_r(\theta)+\Omega)\bigr)\) in the original material label. Translating the old angle by a common amount would generally give different speeds on these nonround sections. On the lower complement \(z\le z_l\) use \(F_0\). On the upper complement \(z\ge z_h\) use \(F_0+(A(z_h)-a(z_h),0,h(z_h)-z_h)\), one rigid translation on the entire upper face and both of its rounded shoulders. These formulas agree as true analytic-form positions on one-sided neighborhoods of both meets, up to the same translation on that whole end: on the rim bands \(|u|>2.60\) we have \(\Omega=0,\ A'=a',\ h'=1\). Thus the true position and all first and second derivatives match in the original material charts, including the differences between the two wall arclength labels. At \(t=0\), \(\Omega=0,A=a,h=z\) and both end translations are zero. Compact smooth dependence of (2) and the arclength inverse gives strong \(C^2\) continuity. No differentiation of independent normal or jet data is involved.

Its two axial wall derivatives from this same position are
\[
       F_s=(T_r(s+\Omega),0),\qquad
       F_z=(\Omega'T_r(s+\Omega)+A'e_1,\ h').
\]
Therefore the exact physical metric of (3) satisfies
\[
 \begin{split}
 g_{ss}&=1,\qquad
 g_{zz}=\Omega'^2+A'^2+h'^2+2\Omega'A'b_r(s+\Omega)=1+a'^2,\\
 g_{sz}&=\Omega'+A'b_r(s+\Omega).                                  \tag{4}
 \end{split}
\]
In particular both original diagonal rows hold point by point on the two *complete* walls for every phase. Multiplying by \(s_\theta^2\) and \(z_\sigma^2\) yields both exact original diagonal rows in the fixed meridional and angular variables on these walls. On the complementary caps and shoulders all three entries are exact. The formula for the only residual on a wall is
\[
              \Delta g_{sz}=\Omega'+A'b_r(s+\Omega)-a'b_r(s).        \tag{5}
\]
If \(\Omega\ne0\) with \(\Omega'=0\) between the active lobes, the wall still has an arclength-shifted physical labeling, as (3) specifies. The return proof, rather than a derivative support condition alone, supplies agreement with each original cap label. These genuine moving labels at positive interior phase differ from marked congruence on noncircular loops.


## 3. Reach of the actual full image, including caps, seams and different walls

For each fixed \(z\) on each side, the material arclength translation is onto the *whole* loop. Because \(h\) is increasing, one can describe the image using its physical height \(w=h(z)\) on the walls. Start with a new *comparison bare body* \(P_t\) made by changing only the vertical length of the centered rectangular portion of the bare rounded torus from 5.30 to \(I_t=h(z_h)-z_l>0\). Keep the rectangle's lower endpoint, both half radial widths, the \(\ell^8\) rounding and the Euclidean \(1.27\)-parallel. Equivalently the lower rounded end is unchanged, the upper one translates by \((I_t-5.30)e_3\), and the two vertical sides occupy \(z_l\le w\le z_l+I_t\). The core remains a convex planar body for every such length, and minimum rotation radius remains 1.45.

Each \(P_t\) has reach at least 1.27. Outside the parallel its closest boundary point is the unique convex projection. Inside the parallel but at distance less than 1.27 from it, a point is exterior to the core and its nearest boundary point is the continued ray from its unique closest point in the core, by equality in the triangle inequality. In three dimensions the minimizing polar angle is unique away from the axis, while every axial point is at least 1.45 from the surface. This applies to every ordered pair of the *whole* bare torus. We use \(P_t\) only to bound physical positions and normals, never to redefine the original target.

Now write \(\bar a_t(w)=A(h^{-1}(w))\) on the wall-height interval; extend on the lower end by \(a(w)\), and on the upper end by \(a(w-I_t+5.30)+A(z_h)-a(z_h)\). The formulas coincide on end neighborhoods by §2. On all relevant intervening chords \( |\bar a_t'|<.142\). Where \(\Omega'\ne0\), \(A\) is constant on a neighborhood except possibly at an endpoint where its first two derivatives are still zero. Elsewhere \(h'\ge1\) and \( |\bar a_t'|=|A'/h'|\le |a'|<.142\). The smoothing cost in the second derivative can be bounded uniformly. On the taper of \(j\), \(2.30\le|z-4|\le2.60\), so \(|a'|<.067\) there by the cosine on \(1.40\le z\le1.70\) and its reflected interval. Consequently \(|A''|\le.112+(.067)(1.875/.30)<.531\). Where \(A'\) can be nonzero, \(|h''|=|a'a''-A'A''|/h'\le .142(.112+.531)<.092\). Hence on the walls and both end extensions
\[
              |\bar a_t''|=\left|A''/(h')^2-A'h''/(h')^3\right|
                             <.545
\]
whenever the wall inverse expression is needed. In a neighborhood where \(A\) is constant the second derivative is exactly zero, however rapidly the material angle changes there. The original caps have \(|a''|<.112\).

The actual full spatial image of (3) and its two cap complements is the image of \(P_t\) under the single shear
\[
                   (x,y,w)\longmapsto (x+\eta(y)+\bar a_t(w),y,w).   \tag{6}
\]
For proof, apply it to each full angular section on the two walls, and then to the translated upper bare cap and the unchanged lower bare cap. On the upper one the shifted argument \(w-I_t+5.30\) is exactly its original height. The nonzero interior values of \(\Omega\) are compatible with the equality of these *sets* because every material circle is mapped bijectively onto the corresponding nonround loop. The maps are global embeddings: outside the walls they agree with the embedded translated ends under (6), and inside the walls the monotone height and actual bijective arclength maps give a diffeomorphism of each open cylinder. The coinciding collars identify one actual closed torus, excluding self contacts also at the seams.

On complete Euclidean chord intervals \( |\eta'|<.10,\ |\eta''|<.021\) and the preceding bounds apply to \(\bar a_t\). The derivative and each secant shear of (6) have singular values in \((1/1.092,1.092)\), using the two-dimensional shear formula with transverse row length at most \(\sqrt{.10^2+.142^2}\). Its Hessian norm on the chord box is \(<.545\). Transport a bare beginning normal by \(DU^{-T}\) and normalize; Taylor estimation of its pairing with the new chord, using the two original radius-1.27 tangent balls, yields
\[
        \operatorname{reach} F_t(M)
       \ \ge\ \frac{1/1.092^2}{1.092/1.27+.545}>.59 .              \tag{7}
\]
More explicitly the ordered quotient \(2|N(p)\cdot(q-p)|/|q-p|^2\) is bounded from above by the reciprocal of the right side, by that same chord calculation starting at either point. Two nearest points to an ambient point at smaller distance violate this inequality after subtracting squared distances. This proof includes the complete inner and outer walls, distinct caps, all rounded joins and all pair directions. It does not assign a shape estimate from a material arclength gauge.

The initial diameter still has \(D_0<12.60\): for the original bare body the horizontal diameter is at most 8.9, the \(\eta\) shear costs at most a factor 1.052, the centers add at most .36, and the vertical extent is 8. The lower horizontal grip \(2.99\le r\le3.09,\ |\theta|\le.52\) is fixed pointwise; its two \(r=3.05,\theta=\pm.51\) points give diameter \(>2.97\). The terminal top is \(1.35+2.70+1.35=5.40\) and the bottom is 0, so the original top has distance \(\ge2.60\) from the *entire* new image. The original convex hull contains the product of the centered disk of radius 2.85 and \([0,8]\): at both ends the \(r=3.08\) loop encloses that disk since the shear moves its original centered circle by \(<.17\). Thus every reference width is \(\ge5.70\); the terminal has width \(\le5.40\) in one direction, even after any isometry when that direction is rotated accordingly. The support functions give \(\delta_{\rm E}\ge.15\) with all reflections admitted. In particular (7) is strictly above \(.03D_0\); \(\delta_{\rm hold}\ge2.60>.20D_0\). The path here uses the original terminal slab. The preliminary stage can slightly increase the physical cap separation before the second stage reduces it and is not asserted to lie in a chosen numerical subset with a smaller phase-dependent ceiling.

## 4. Quantifying the missing mixed row and the physical area deficit

On some wall height \(z_*\) of the terminal realization, \(h'(z_*)=2.70/5.30\), by the mean value theorem. Here \(\Omega'\ne0\) because \(h'\ge1\) everywhere without the twist. Thus \(A'=0\) and
\[
 |\Omega'|=\sqrt{1+a'(z_*)^2-(2.70/5.30)^2}>.86 .
\]
On each actual loop there is a mark with \(b_r=0\): maximize or minimize its first coordinate. At such a material mark the mixed error magnitude in arclength-height coordinates exceeds .86. Its normalized mixed error, divided by \(\sqrt{g_{0,ss}g_{0,zz}}\), exceeds \(.86/1.011>.85\). This residual is present on this precise full image and moving labeling even though *both* original diagonal constraints are exact, also at that mark.

There is also a bound independent of how one relabels this terminal image. Each original full wall has area at least \(5.30\ell_r\), by (1). Each terminal wall's area is
\[
 \int_{z_l}^{z_h}\int_0^{\ell_r}
       \sqrt{h'^2+A'^2(1-b_r(s)^2)}\,ds\,dz
 \le \ell_r\left(2.70+\int_{z_l}^{z_h}|A'|\,dz\right)<2.80\ell_r .
\]
The integral uses the image's unshifted arclength variable and the physical tangent plane; equivalently the shear terms cancel in the Gram determinant and the integration is periodic. At the terminal \(A'\) is supported within total width .70 and has magnitude \(<.142\). The entire rest of the torus has exactly its original area. Hence the full area decreases by more than \(2.50(\ell_{r_i}+\ell_{r_o})\). The lower bound \(\ell_r\ge 2\pi r/1.052\) already makes the decrease greater than 88. The reference has area below 735. Indeed the convex bare planar meridian is contained in a \(3\times8\) rectangle; its perimeter is at most 22 because the length of a convex closed curve is half the integral of its directional widths over the full normal circle. That identity follows by integrating the absolute projection of its unit tangent over all unit directions and exchanging the two integrals, using twice the directional width for the total variation of each projected coordinate along the convex curve. Rotation at radius at most 4.45 gives bare area at most \(2\pi(4.45)(22)\); the original ambient shear has upper norm \(1.092\) and hence area multiplier at most \(1.092^2\). Thus for any regular one-to-one reparametrization of the same terminal physical image its whole relative Gram error is \(>88/735>.119\): quadratic-form error \(\le d<1\) would give both metric eigenvalues at least \(1-d\), and therefore area at least \((1-d)\operatorname{area}(F_0)\). For \(d\ge1\) the stated lower bound is automatic. The shortfall arises in *physical surface area*, even with the exact radial velocity just constructed. Altering the nonround parametrization of the same closed shape cannot repair it.

## 5. Parallel-slice obstruction without assuming mutually congruent angular curves

Consider any \(C^2\) embedding of the marked full wall with all its angular loops in parallel planes. The common normal of the planes may be chosen freely in space for this one surface. Write \(F(s,z)=(C(s,z),h(z))\) in the corresponding fixed orthonormal coordinates, with \(C\) a plane vector. Suppose first just the two diagonal entries in (1) are exact. Then \(|C_s|=1\), and \(|C_z|=R_z=\sqrt{1+a'(z)^2-h'(z)^2}\) is independent of \(s\). At a fixed height let \(T=C_s,\ N=J_2T,\ T_s=\kappa N\), where the planar curvature is signed. Write \(C_z=fT+nN\). Differentiating the exact unit angular speed in \(z\) gives
\[
                     f_s=\kappa n,\qquad f^2+n^2=R_z^2 .           \tag{8}
\]
If \(R_z=0\), \(n=0\) everywhere. Otherwise, if \(n\) had no zero, its sign on the circle would be constant. Thus \(\kappa=\operatorname{sgn}(n)\,\partial_s\arcsin(f/R_z)\) everywhere, since \(|f|<R_z\) there. Its integral over a period would be zero. The closed simple regular plane curve has tangent turning number \(+1\) or \(-1\), so \(\int\kappa\,ds=\pm2\pi\). This elementary turning theorem applies to the full embedded angular section (for example approximate a regular Jordan curve in a tubular neighborhood by inscribed simple polygons and pass to the tangent turning number). Consequently some true material mark has \(n=0\) and \(|f|=R_z\). Independently of the shape of the slice,
\[
           \sup_s |g_{sz}-a'b_r(s)|
                    \ \ge\ \sqrt{1+a'^2-h'^2}-|a'| .              \tag{9}
\]
In particular (9) alone forces an order-one mixed discrepancy on any such family with the two terminal end heights used in §2 and both diagonal rows exact. It does not require those sections to be copies of the same nonround boundary.

If all three original rows are exact, \(f=a'b_r(s)\). At the tangent mark (9) implies \(R_z\le |a'|\), hence \(h'^2\ge1\). Conversely \(\max |b_r|=1\) because a closed regular plane curve has a tangent in the horizontal first direction (use a height extremum in the perpendicular direction); hence \(|C_z|\ge |a'|\) and \(h'^2\le1\). It follows that \(h'=\pm1\) on the entire connected interval, with constant sign. On any height with \(a'\ne0\), (8) now gives
\[
       |n|=|a'|\,|\beta'_{r,y}|,\qquad
       |\kappa|=|b'_r|/|\beta'_{r,y}|=k_{\beta_r}
       \quad\hbox{where }\beta'_{r,y}\ne0 .
\]
Here the original curve is strictly convex: the angular determinant \(r^2-\eta''(r\sin\theta)(r\cos\theta)^3\) is positive and the original regular speed is bounded below. The two simple zeros of \(\beta'_{r,y}\) extend the last curvature equality there by continuity. Thus the new signed curvature on the circle is everywhere a single sign times the original positive curvature. Integrating its planar unit tangent in arclength and then its position shows that the whole marked section is a plane-rigid image of the original, allowing reflection. Heights with \(a'=0\) follow by continuity of the curve from neighboring heights, or by taking limits of the plane poses determined by three noncollinear marked points. Consequently every such parallel-slice exact wall has congruent marked sections, with that property now *deduced* from the metric.

For clarity, the final pose also follows directly. In the common plane write \(C(s,z)=Q(z)\beta_r(s)+d(z)\). Use three marked noncollinear points to obtain smooth plane poses of one orientation type. The instantaneous planar angular velocity contributes \(\omega(z)(J_2\beta_r)\cdot\beta'_r\) to the mixed entry in body coordinates; translations contribute \(v(z)\cdot\beta'_r\). Integrating the mixed equation around the loop gives \(2\omega(z)\operatorname{area}(\beta_r)=0\) with its signed orientation; all translation integrals vanish. Hence \(Q\) is fixed, and the original mixed entry then gives \(v=a'e_1\), since the tangents span the plane. With \(h'=\pm1\), the entire wall is one ambient isometric copy of the reference.

This is prohibited for the exterior wall in the terminal slab with the required reach, even when its pose and the plane normal are free. To recall the quantitative argument, let \(H^2+V^2=1\) be the horizontal and unsigned vertical components of the slab normal in the wall's original coordinates. The horizontal convex hull of each real exterior rim contains a disk of radius \(>4.16\) because the shear moves its radius-4.45 circle by less than .29. A supporting mark on each rim gives projected separation at least \(7.96H+5.30V\) after allowing the possible .36 difference of their centers. At either mark \(|N\cdot{\rm axis}|\le H+.142V\) since \((a',0,1)\) is tangent. An inward normal ball of radius \(r_*=.24\) at each mark lies in the closed bounded component, itself contained in the slab. These two balls force the projected total width to be at least \(7.96H+5.30V+2r_*(1-H-.142V)\ge5.30+1.716r_*>5.71\), contradicting 5.40. The requested tube exceeds .24 since the original diameter exceeds 8. The classification in the preceding paragraphs is for exact diagonal rows and, where stated, an exact mixed row; it gives no unconditional \(10^{-6}\) rigidity for arbitrary nearly isometric moving plane slices. The area obstruction in §4 is a quantitative positive-tolerance result for the specific whole terminal image in §2.

A successful continuation must change the physical terminal area and allow genuinely spatial angular sections; neither condition conflicts with the free 133 Cartesian field. The present family restores the true radial speed over both complete walls and the full cap/shoulder regions of one thick moving torus. A different family in R1069 supplies genuine spatial periodic annuli but has the specified large radial discrepancy outside them. Joining those results to obtain all three rows on the same entire surface remains unresolved.
