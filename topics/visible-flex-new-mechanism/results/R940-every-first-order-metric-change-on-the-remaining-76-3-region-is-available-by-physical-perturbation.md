# Every first-order metric change on the remaining 76.3 ppm region is available by physical perturbation

**Proved with interval verification.** Take the seven-change angular-product sphere at the specific revision below. Let $E$ be its optimal maximum relative error over smooth common metrics. The [two-time witness](./R940-two-real-contact-witnesses-above-78-13867-and-76-36529-ppm-before-and-after-the-physical-changes.md) and the full upper estimate give
$$
                    76.3652913 <10^6 E<76.4 .
$$
For this actual material motion, the set of **all labels** with pointwise optimal error at least 76.3 ppm is contained in two closed rectangles in the octant and their mirror copies. On this union every continuous symmetric tensor field depending continuously on time is uniformly approximable to arbitrary precision by the metric first variation of a continuous family of smooth physical displacements. The fields can have support in an arbitrarily small open neighborhood of the rectangles. The target here is a strain in all three components, with no assumed sign.

In particular arbitrarily small spatial $C^2$ changes supported there, with the initial surface fixed, **strictly decrease the optimal error of this family**. They can preserve the three mirrors, all axial material positions, $D_0<2.9864602$, reach above $.29874$, and $\delta_{\rm mat}>.30018D_0$ simultaneously with $\delta_{\rm E}>0$ at a common time. These statements do not require an assumption about the dimension or regularity of the peak set. The proof does not give the size of an allowed finite step, so it does not by itself guarantee a reduction to 76.3 ppm or the target one ppm.

## A local physical strain test with one noncharacteristic direction

Let $F:M\to\mathbb R^3$ be a $C^2$ immersion and let $K$ be compact. Suppose $K$ is the disjoint union of finitely many compact pieces, each contained in its own chart with real coordinates $(r,s)$. In a neighborhood of each piece assume
$$
               F_{ss}\cdot (F_r\times F_s)\ne0.                        \tag{1}
$$
Assume $F$ and its partial derivatives through order two are continuous in the chart and admit uniformly bounded analytic extensions in $s$ on small closed coordinate rectangles and a complex neighborhood of their $s$ intervals. This holds in particular on real analytic patches. Neither a fixed curvature sign nor small area of $K$ is needed.

Then the physical first variations $\mathcal D_F W=dF^TdW+dW^TdF$ by spatially smooth vector fields $W$ are uniformly dense in **all** continuous symmetric tensors on $K$. The fields may be supported in any prescribed open neighborhood of $K$. For a family continuous into spatial $C^2$ the same holds for continuous target fields in time, allowing a different good direction at each time.

### Proof

By the [equilibrium argument](./R940-a-locally-optimal-physical-motion-needs-an-open-set-of-peak-labels.md#the-equilibrium-problem-on-a-closed-set), a failure at one time gives a nonzero symmetric tensor measure $T$, supported on the indicated set, with $\partial_i(F_j T^{ij})=0$. Disjoint compact pieces allow separate cutoffs. Take one with nonzero measure. In this chart set $a=T^{rr}, b=T^{rs}, c=T^{ss}$. The normal equation and (1) give
$$
                     c=p a+q b,\quad
       p=-\frac{F_{rr}\cdot N}{F_{ss}\cdot N},\qquad
       q=-\frac{2F_{rs}\cdot N}{F_{ss}\cdot N},\qquad
       N=F_r\times F_s .
$$
In tangential components, for $\mu=(a,b)^T$ the two equations now take the form
$$
   \partial_r\mu+\partial_s(A\mu)+B\mu=0,\qquad
               A=\begin{pmatrix}0&1\\p&q\end{pmatrix}.                 \tag{2}
$$
The two rows of $B\mu$ are the components of the tangent projection of $F_{rr}a+2F_{rs}b+F_{ss}c$ in the basis $F_r,F_s$. Testing with the $C^1$ dual tangent fields times scalar tests justifies these identities at $C^2$ regularity. The coefficients of $A,B$ are continuous in $r$ and have the claimed analytic extension property in $s$ by the formulas, shrinking the complex neighborhood to avoid denominator zeros. On a smaller complex neighborhood the extensions and their derivatives in $s$ are continuous in $r$. Indeed every sequence with convergent $r$ admits locally uniformly convergent subsequences by uniform boundedness and Cauchy estimates, with unique limit determined by its values on the real interval.

For clarity we prove that (2) has no such nonzero measure of compact support. Let $r_0$ be the smallest $r$ of its support. Cover the compact slice at $r_0$ by a finite union of bounded open intervals in $s$ whose closures lie in the chart at $r_0$. Merge the overlapping intervals. We may choose disjoint closures with endpoints outside the support there. By compactness the nearby support is contained in the interiors of these intervals and stays away from their endpoints. Restrict to a resulting rectangle meeting the support at $r_0$. On this rectangle assume bounds $M$ on $A,B$ in the complex $\rho$-neighborhood of the closed $s$ interval, by reducing $\rho$ and the $r$ width if needed. We may take $0<\rho<1$.

Take a vector test $\psi_0(r,s)$ polynomial in $s$, with smooth coefficients supported in $r_0-\ell<r<r_0+\ell$ for small $\ell>0$. For $j\ge0$ put
$$
 Z_j(r,s)=\int_r^{r_0+\ell}\psi_j(x,s)\,dx,\qquad
       \psi_{j+1}(r,s)=A(r,s)^T\partial_s Z_j(r,s)-B(r,s)^T Z_j(r,s).
$$
Pairing $Z_j$ with (2) and using $\partial_r Z_j=-\psi_j$ shows
$\langle\mu,\psi_j\rangle=\langle\mu,\psi_{j+1}\rangle$.
The tests $Z_j$ are $C^1$ and may be cut off near the two lateral sides and below $r_0$ where there is no support. They vanish near the upper side. In particular all pairings concern $r_0\le r\le r_0+\ell$.

Iterate $n$ times, shrinking the complex neighborhood by $\rho/n$ at each step. Cauchy's inequality bounds one derivative by $n/\rho$ times the preceding supremum. The ordered integrations give the factorial, so on the real interval
$$
        \|\psi_n(r,\cdot)\|_\infty
        \le \|\psi_0\|_\rho\,
          \frac{[M(1+n/\rho)(r_0+\ell-r)]^n}{n!} .
$$
If $2eM\ell/\rho<1$, the bound tends to zero for every initial polynomial test. The width is independent of its degree. Finiteness of the measure and uniform density of these test functions on compact subrectangles give zero measure near the chosen support point, a contradiction. Thus the measure vanishes.

The spatial density follows. To obtain uniform time approximation, choose fields at individual times, extend each to a small open interval on which its error is still acceptable, and take a finite time partition of unity. If the target vanishes at time zero we can take the approximating family zero near zero. Finite equivariance follows by averaging when the data and support have the symmetry.


## The actual material rectangle

Keep the [angular-product family of 16831d1202b5b1a07f230f6598497bee5c550c62](https://github.com/Rogerhu12/math-research-public/blob/16831d1202b5b1a07f230f6598497bee5c550c62/topics/visible-flex-new-mechanism/results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change). This specifies which of the successive physical replacements is used. Its upper bound is strictly below 76.4 ppm globally, and strictly below 76.3 ppm on all closed paired cells except $(59,76)$. In the octant use
$$
      x=480\phi/\pi,\qquad y=(v-v_{76})/(v_{77}-v_{76}).
$$
Define $\mathcal R$ by taking **both**
$$
 \begin{array}{ll}
       59+12/32\le x\le59+23/32,&19/32\le y\le23/32,\\
      180+9/32\le x\le180+20/32,&19/32\le y\le23/32,
 \end{array}
$$
and all their spatial mirror images. Each closed rectangle lies strictly in one open cell. On these patches every fixed-time embedding is analytic in space. The original angular functions are analytic on their open panel, as are the material angular splines restricted to it. The meridian is polynomial within its span. The extra physical terms on these cells are polynomials. Time interpolation preserves this spatial property.

[Program](../scripts/r940_each_remaining_material_label_above_the_76_3_threshold_on_the_seven_patch_movie.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/1090e67a8ae18bb4f93e40244e757ea2c584d029/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 1090e67a8ae18bb4f93e40244e757ea2c584d029, [run 49295536135](https://github.com/Rogerhu12/math-research-public/actions/runs/49295536135), job 151673812932. The 72 by 5649 input array in the physical reader has SHA-256 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. Of the seven additional fields only $c=55$ contributes. Use $(c,w,l,a,b,r,v_*)=(55,4,73,76,77,79,.275425)$ in the notation of that construction. The field comes from the unchanged original two-function records at this center. The integer coefficients multiply the two spatial functions at factor $10^{-10}$ before common scaling. The additional field is affine between vertices including on each cubic link.

| Object | SHA-256 |
|---|---|
| Input archive 16748972983 | c5939517b91f98bd4f964e397ee0ecc815fe1ff3170d524fb833f64658307d4c |
| chosen-55.json | 2fbb990be629658de8da1c0776978cb4d1dd3abf7fb4c504f7d1acc82220176c |
| Output archive 16755091741 | 334b74fa1ac1483769b7fd77cfcda28ef0063ef31f53281db9ea3484039419d2 |
| pressure-59.json | 2a9504789a84f6197f332c71b6600e67d934aabb1a27f7df4261dc06d57758e6 |

Use the [joint enclosure of all time links against a single comparison](./R940-a-free-common-tensor-on-the-entire-79-target-motion-and-two-enclosed-physical-prices.md#joint-verification-on-the-full-motion). The program uses the same outward checks with the sharpened comparison proposals of the [radial registration proof](./R940-the-original-forty-span-images-below-77-25-ppm-by-moving-only-the-radial-material-coordinate.md). This time the input coordinates have no shift. Start with the representative paired cell at $x=59$ and test 76.3 ppm. If inconclusive, divide both spatial variables in half, to a maximum of five steps. The angular operation is substitution of an affine argument, the radial operation is de Casteljau subdivision of each six-entry row. The data being subdivided are already the physical first derivatives in the original fixed frame. Thus there are no derivative scale changes on subdivision. Each node checks the full 142 links for both time orientations of the panel pair.

There are 41 accepted leaves and 38 unresolved elementary squares of side $1/32$ in the local coordinates. The four-way recursion and the program's count of covered elementary squares give the whole cell. The smallest enclosing coordinate rectangle of the unresolved squares is the first one in $\mathcal R$. The other arises by $x\mapsto240-x$, including the reversal of the local angle. Hence the pointwise optimum is strictly below 76.3 ppm everywhere off $\mathcal R$.

## Directional verification

For each of the two closed rectangles use the actual physical coordinates of its first-half patches before common positive scale, with no angular argument reversal in this step. Write $D_1=\partial_v/L$, $D_2=\partial_\phi/C$. For each of the 71 links enclose
$$
       \frac{(D_1F\times D_2F)\cdot (aD_1+bD_2)^2F}{a^2+b^2}
$$
for $(a,b)=(1,0),(0,1),(1,\pm1),(1,\pm2),(2,\pm1),(1,\pm4),(4,\pm1)$. The programs use the same interval derivatives of the actual positions through order two as the original signed curvature checks. In detail the derivatives of a radial Bernstein row use consecutive differences times degree divided by $L(v_{77}-v_{76})$. Each angular derivative differentiates the original high-order angle representation and divides by the local half-width times $C$, before interval evaluation on the restricted angular argument. For each derivative row restrict the radial Bernstein coefficients to the rectangle, taking its coefficient of index $j$ at degree $n$ by $j$ interpolation steps at the upper endpoint and $n-j$ at the lower endpoint. Take the hull within each derivative component including the two affine or four cubic time controls. The triple products formed from these hulls therefore enclose the full continuous link.

Every one of the $2\cdot71$ tests has some direction with absolute interval lower bound above $.00001$. The numerical minima among the selected lower bounds, in this unscaled determinant, were 6.01693 and 6.86974 respectively to five decimal places rounded down. Only the strict sign test is needed. The second half uses orthogonal exchange and the reflected first-half patches. The spatial mirrors likewise preserve nonvanishing in the corresponding direction. Thus (1) holds on a neighborhood of every closed rectangle at each time, in a linear chart with $\partial_s=aD_1+bD_2$. Distinct directions at distinct times are harmless in the approximation argument.


## Applying the strain approximation

Let $h_p$ be a pointwise optimum at each material point, with $e(p)$ its error. Only its pointwise existence is needed. The [strict interpolation argument](./R940-interior-times-need-stationary-area-on-an-open-patch-to-support-a-positive-physical-optimum.md#a-simultaneous-linear-alternative) gives $\max e=E$. On $\mathcal R$ apply the approximation to the continuous target $G_0-G_t$ and choose errors sufficiently small that
$$
              \tfrac12 E\,G_0 \ \pm\ (G_t+\mathcal D_{F_t}W_t-G_0)>0
$$
there, with uniform positive slack. The target vanishes at time zero. Take $W_t=0$ near that time and average over the spatial reflection group. This preserves the strict test. The support neighborhoods can avoid the entire mirror network.

The same test holds on a neighborhood of the compact union, since $t$ ranges over a compact interval. On that neighborhood compare the physical motion $F_t+\lambda W_t$ to $(1-\lambda)h_p+\lambda G_0$. The first form equals
$$
         G_t+\lambda\mathcal D_{F_t}W_t+\lambda^2 dW_t^T dW_t .
$$
For sufficiently small $\lambda>0$, the strict linear gain at tolerance $E$ absorbs the uniformly bounded quadratic remainder. On the closed complement of the neighborhood the old pointwise optimum is below 76.3 ppm, so the old comparison keeps strict slack at tolerance $E$ for small enough $\lambda$. Local extension of the strict tests and a finite smooth partition of unity give one smooth tensor with error strictly below $E$ everywhere. This proves the claim for the full time domain. Alternatively one can impose the extra reversal-with-exchange symmetry instead of fixing the initial shape, by approximating the target with the symmetric middle metric in place of $G_0$ and averaging in space and time.

The initial diameter assertion follows directly in the fixed-start version. The original reach is at least $.298749$ and the simultaneous displacements satisfy the stated strict tests. Uniform spatial $C^2$ stability of the two-sided chord criterion and the displacement margins is justified in the [physical graph proof](./R940-a-graph-of-peak-costs-on-a-locally-optimal-physical-motion-must-support-balanced-straight-bars.md#a-common-strict-decrease). In either version the changes can be taken sufficiently small to retain the claimed geometry.

## The original forty-interval sphere

The same conclusion holds for the **unmodified** forty-interval motion, keeping the initial surface and the axial marks fixed. Here the two rectangles in the octant are
$$
 \begin{array}{ll}
       110+16/32\le x\le110+19/32,&8/32\le y\le9/32,\\
       129+13/32\le x\le129+16/32,&8/32\le y\le9/32 .
 \end{array}
$$
They and their spatial reflections contain every label of optimal error at least 78.13867 ppm. This threshold is strictly below the optimum by the [original four directions](./R940-two-real-contact-witnesses-above-78-13867-and-76-36529-ppm-before-and-after-the-physical-changes.md). The [unmodified scan](./R940-three-disjoint-physical-patches-lower-the-uniform-price-of-the-entire-142-link-motion.md#exterior) already covers all closed pairs at 77.25 ppm or below except $(109,76),(110,76),(111,76)$.

The [recheck](../scripts/r940_subdivide_every_physical_contact_above_78_13867_and_certify_one_direction_through_its_support.py) uses the [workflow at aae898b9b](https://github.com/Rogerhu12/math-research-public/blob/aae898b9bcb95a2d9acf8478ba4b0d9994473e29/.github/workflows/angular-projection-at-seventeen-spheres.yml), [run 49297363728](https://github.com/Rogerhu12/math-research-public/actions/runs/49297363728), job 151680232096. Here the reader uses the same forty-interval field, with **no** additional physical field. The checks use the same joint comparison, quartering, analytic continuation and transverse determinant as above, now at threshold $0.00007813867$. At angular indices 109, 110, 111 the counts of accepted boxes were 4, 22, 7 respectively. Three depth-five squares remained, all at 110 and covered by the first rectangle and its paired reflection. For each of the two rectangles, split both space coordinates into four equal parts and bound each transverse determinant by the hull across all 16 subrectangles at each link. Every first-half link on each rectangle passed the absolute lower test $10^{-7}$ for some direction from the same list. No temporal split was necessary. The smallest selected lower bounds exceeded .10032 and .01245 respectively. By (1) and the preceding interpolation argument, arbitrarily small supported physical changes can therefore strictly reduce the optimal uniform error, with the same reach and displacement margins specified in the statement above.

| Object | SHA-256 |
|---|---|
| Output archive 16757390156 | 50df5c645117f12a0182a0cad6e117cc626114f014dcfbafee456e246715be60 |
| stronger-direction.json | a021bc5a4be78e4d1a6d53c08130157fd9364511a48e37fdac20bf2e88dcd943 |