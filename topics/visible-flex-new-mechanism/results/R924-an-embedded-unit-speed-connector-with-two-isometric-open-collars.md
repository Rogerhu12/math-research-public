# R924. A complete unit-speed first connector on a material matching both open Enneper collars

## 1. The fixed material at the two actual rims

Keep R917's original held Enneper disk, tilted second Enneper annulus, 47/40 first meridian, short noncircular cone, remaining two connectors, positive clock and R910 stationary body. Let \(a_0=1/200,\ L=47/40,\ x=s-a_0,\ \epsilon=1/2048,\ \delta=3\epsilon/2\). In this section \(P(x)\) denotes the first R917 quintic radius, in physical arclength. Write \(D_l(x)=r+r^3\), where \(r+r^3/3=3/4+(3/4)^3/3+a_0+x\). At the other end put \(D_r(x)=\lambda(r+r^3)\), where \(r+r^3/3=r_-+r_-^3/3+(x-L)/\lambda\), \(r_-=63/2048,\ \lambda=(6/5)/(1/32+(1/32)^3)\). These are the genuine radii of the two oriented Enneper continuations.

In a fully inserted R920 polar shoulder the open intervals \(0<x<\epsilon\) and \(L-\epsilon<x<L\) are genuine Cartesian continuations at every material angle. Its two material marking windows, two blending directions and ten height directions cannot change either open region. Here the original target is \(ds^2+P(x)^2d\phi^2\). A putative match on any open part of either collar would give the polynomial identity
\[
       P(c+\lambda_0(r+r^3/3))=\lambda_0(r+r^3)
\]
with \(\lambda_0=1\) or \(\lambda\). Both radii are positive. Comparing degrees forces \(P\) to be linear. Comparing the coefficients of \(r\) and \(r^3\) then gives two different linear slopes. Thus matching two full boundary jets did leave a genuine angular-metric error on each open collar. This statement concerns full insertion and the specified open continuation. Blending the spatial insert with another world changes the argument.

The error on that original material is detectable before a refinement limit. In the left collar write the endpoint radius jets of \(P\) as \((d,u,a),(e,v,b)\). The actual source has \(1.17<d<1.19,\ 1.17<e<1.19,\ u>1.71,\ v>1,\ a>0,\ 0<b<.005\); all six Bernstein controls are between 0 and 2. Consequently
\[
 P'''(0)={60\over L^3}\{e-d-(2v+3u)L/5+(b-3a)L^2/20\}<-58.
\]
The fourth derivative has absolute value at most \(120\cdot16\cdot2/L^4<3840\) by the fourth forward differences of these controls. Hence \(P'''<-54\) through \(2\epsilon\). The left exact radius satisfies \(D_l'''=4(1-5r^2)/(1+r^2)^5>-2\). The lower two jets and the value agree at zero, so \(D_l(\epsilon)-P(\epsilon)>52\epsilon^3/6>10^{-9}\). Since \(P<2\), the relative angular Gram error there exceeds \(10^{-9}\). This bound by itself leaves the \(10^{-6}\) threshold open.

Use \(S(t)=10t^3-15t^4+6t^5\), continued constantly outside \([0,1]\). On the left \(0\le x\le2\epsilon\) set \(D=(1-S((x-\epsilon)/\epsilon))D_l+S((x-\epsilon)/\epsilon)P\). On the right use the same formula with \(L-x,D_r\). Between the two layers keep \(D=P\). All other portions keep their original target. This is one positive fixed \(C^2\) radius, with identical values and two derivatives at every material junction. Each transition is a convex combination of positive terms, with \(D>.708\) on the bridge. Its \(ds^2\) coefficient, five-span material clock and every arclength between hard pieces are unchanged. This construction selects a new complete metric before the phase family starts. It attains all three Gram equations on both open layers exactly at every angle and phase.

## 2. A ruled horizontal projection with two genuine open continuations

Put \(\chi(x)=1-S((x-\epsilon)/\epsilon)\), \(a(x)=\int_0^x\chi(w)\,dw\). Then \(0\le a\le\delta\), \(a=x\) on \(0\le x\le\epsilon\) and \(a=\delta\) for \(x\ge2\epsilon\). Put \(v=[x-a(x)+a(L-x)-\delta]/(L-2\delta)\). In this section \(x\) first labels the unnormalized physical curves; their final material arclength is assigned in §3. Let \(A=E_l(a(x),\phi)\), \(B=E_r(-a(L-x),\phi)\) be the actual continued Enneper positions anchored on their respective rims at the same original material label. For the right use the same tilted, scaled and translated spatial field as R917. Define
\[
       Y(x,\phi)=(1-v)A+v B+4b(\phi)v(1-v)e_z .                 \tag{1}
\]
There is no angular nearest-point pairing. Horizontal projection does not depend on \(b\). Position and both full derivative orders agree with the prescribed pieces throughout each open collar for every smooth periodic \(b\).

Here is a global check that (1) projects one-to-one. Identify horizontal vectors with complex numbers, with \(e=e^{i\phi},\ u=e^{-3i\phi}\). On the left
\[
 A_h=re-r^3u/3,\quad A_{h,\phi}=i(re+r^3u),\quad
 A_{h,s}=(e-r^2u)/(1+r^2),\qquad .75<r<.755 .
\]
The right point differs from \(ae\) by at most \(.005a\), and its angular derivative from \(iae\) by at most \(.008a\), where in these two estimates \(a=\lambda r_r\in(1.17,1.20)\). Its outward unit material derivative differs horizontally from \(e\) by less than .009. Indeed the unrotated horizontal derivative differs from \(e\) by at most \(2r_r^2/(1+r_r^2)\), and the tilt adds at most \(1-\cos\theta_0+2r_r\sin\theta_0\), with \(r_r<.033,\ \sin\theta_0<.063,\ 1-\cos\theta_0<.002\); the sum is less than .009. In the estimates below use the latter bound .009.

Use \([p,q]=\det(p,q)\). The ideal cross product of \(ae-A_h\) with \(A_{h,\phi}\) is bounded below by
\[
       (a-r-r^3/3)(r-r^3)>.08 .
\]
The change from the exact right position costs at most \(.005a(r+r^3)<.0072\). Its ideal cross product with \(iae\) is at least \(a(a-r-r^3/3)>.31\); the error from both right point and tangent is at most \(.005a^2+.008a(a+r+r^3/3+.005a)<.028\). Thus the chord has positive cross product with either angular tangent. The same property holds for both outward unit material derivatives. The two matching-side cross products are positive projected area densities, given in R920 §1. For \(A_{h,s}\) against the true right angular tangent, the bound is \(a(1-r^2)/(1+r^2)-.008a>0\); for \(B_{h,s}\) against the left angular tangent it is \(r-r^3-.009(r+r^3)>0\).

At fixed \(x\) the angular derivative is the convex combination of the two real angular tangents. The horizontal \(x\) derivative is the sum of their paired radial terms with coefficients \((1-v)\chi(x),v\chi(L-x)\), and the chord with coefficient \(v'\). These coefficients are nonnegative and at least one is positive, including at the two endpoint collars. Therefore the Jacobian is strictly positive on the entire closed cylinder. Its two boundary images are embedded degree-one star curves with disjoint radial ranges. The oriented count of interior preimages of a regular planar point equals the outer boundary winding minus the inner boundary winding. This count equals one between the circles and zero on either other complementary component. A hypothetical interior preimage of a boundary point would by local invertibility give preimages in the zero-count side. The resulting annulus is a single graph, attached smoothly to the full inner disk and second tilted annulus. This also proves regularity of every marked meridian in (1).

## 3. A single periodic field with the correct radial Gram everywhere

Let \(\ell(b,\phi)=\int_0^L |Y_x(x,\phi)|\,dx\), treating \(b\) as constant in this one integral. The true marked boundary chord \(\Delta=B(L,\phi)-A(0,\phi)\) has length less than 1.025 throughout the circle (R917). In \(Y_x\), the two endpoint-profile derivatives cost at most \(2\delta\) in total. Where \(v'\) is nonzero replace \(B-A\) by \(\Delta\) at integrated cost at most \(2\delta\). Cauchy–Schwarz in the remaining integral over \(0\le v\le1\), using \(\int_0^1(4-8v)\,dv=0\), gives
\[
       \ell(.22,\phi)\le4\delta+
       \sqrt{1.025^2+16(.22)^2/3}<1.15<47/40 .
\]
At \(b=3\) the height at \(v=1/2\) exceeds \(3-.570\); the endpoint heights are below \(.570,.275\), respectively. Their two vertical excursions already exceed \(L\). The norm integral is convex in \(b\), with smooth parameter dependence because the horizontal meridian derivative never vanishes. For every \(\phi\) there is exactly one root \(b(\phi)\in(.22,3)\) of \(\ell=L\), and at the root \(\ell_b\ge (L-1.15)/(3-.22)>.008\). This yields a single smooth periodic root; no independently relabeled meridians are chosen across an angular seam.

Define \(t_\phi(x)=\int_0^x |Y_x(w,\phi)|\,dw\), and set \(\widehat Y(\xi,\phi)=Y(t_\phi^{-1}(\xi),\phi)\). The input \(\xi\) is now the original prescribed material arclength \(s-a_0\), on the same interval of length \(L\) for every \(\phi\). Both ends have unit speed on a full \(\epsilon\)-collar. The total length constraint gives \(t_\phi(x)=x\) on both these collars. In particular the inverse preserves the hard material marks, the two open sections, every first derivative and all three second derivatives on each seam. Everywhere on this entire embedded bridge \(|\widehat Y_\xi|^2=1\) exactly. The relative angular and mixed Gram conditions still impose two independent functions in the interior. The complete first connector is the same spatial image before and after the positive radial registration. Rotating it and evaluating it at the original \(\phi-\beta\) material phase supplies all phases with the same target and the same two complete rims.

## 4. Full-angle mixed normal balls on this world

Use \(e\) in the horizontal support direction belonging to each particular cone comparison point. For each \(h,k\ge0,\ h^2+k^2\le1\), R910's true radial gain .59 and vertical gain at most .769 per unit of inward run on the 1/8 cone give
\[
 Q(h,k)=1.198(1-(22/7)(.108)/4)h+.31399k+
                   \min(0,.59h-.769k)/8
 \le (he,-k)\cdot X_{\rm cone}.
\]
The unrotated circular outgoing reference has the same lower bound, since its radius exceeds \(1.198-.068\), and its height is at most \(-.31399\). At any independent comparison angle,
\[
 (he,-k)\cdot A\le U=.897\sqrt{h^2+3k^2/4}+\delta,\qquad
 (he,-k)\cdot B\le V=1.224h-.0445k.
\]
The first inequality uses the whole projected Enneper ellipsoid and the full true continuation length. Combining (1) with \(b>.22\) gives the directional separation lower bound
\[
 Q-(1-v)U-vV+.88k v(1-v).
\]
This is concave in \(v\). The following strict bounds use just the two endpoints of each interval; the displayed rational upper bounds for \(U\) follow by squaring.

| \(v\) interval | \(h,k\) | upper \(U\) | separation |
|---|---|---:|---:|
| \([0,.14]\) | \(.96,.28\) | .890 | \(>.24\) |
| \([.14,.46]\) | \(.90,.435\) | .877 | \(>.24\) |
| \([.46,.72]\) | \(.8,.6\) | .857 | \(>.24\) |

For \(.72\le v\le1\) the lower height is the concave quadratic \(-.570(1-v)+.0445v+.88v(1-v)\). Both endpoints exceed .044, while the cone is below \(-.2178\). This also clears the circular outgoing reference. For the static side, \(v\le.53\) gives horizontal radius at most \((1-v).898+v(1.224)<1.071\), and the upper side starts beyond 1.319. On \(v\ge.53\) the two endpoint tests on the same quadratic give height above \(-.03\); all static points have height at most \(-.61\). At every \(v\) the marked bottom lies farther below \(-1.81\) than the downward continuation of the first connector at \(-.570\). These strict Euclidean separations exceed \(2(.12)\) and give both ball signs in both material orders, for all phases and every pair in the stated sets.

The unchanged geometry and the length of each of the three material intervals keep the R917 conditional bound \(D_{\rm ref}<3.99\) under the complete metric premise. The new bridge and its adjacent two pieces form one embedded disk. Curvature and short mixed normal chords within this disk, contacts with the unbuilt portions of the other two bridges, the two residual metric equations, and the global finite-to-continuous limit still require evidence. The true cone's own nonzero amplitude at every phase and eigenvalue tests for a completed closed imaged family retain their original scope.