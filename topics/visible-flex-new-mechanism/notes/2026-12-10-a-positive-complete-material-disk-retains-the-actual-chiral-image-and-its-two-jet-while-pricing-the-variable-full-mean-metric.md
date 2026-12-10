# A complete positive material disk on the actual returned chiral cap

This construction applies to the literal physical state
2e7b42d1f840cd83f41448782c699876dcb2958ec6c8fe678da4f4bd5d694534,
with the actual single-position shoulder 6047883f and original body 63ec1ad3.
The original body's frequency parameter remains 7. It is distinct from any
frequency chosen for new physical correction fields.

## A global material map with the protected two-jet fixed

Put \(x=(y-b)/(1-b)\), where \(b=.55\), on the complementary polar disk.
Let \(B_j(x,u)\) be the complete even Fourier basis multiplied by clamped
quintic radial B-splines, with the first and last three radial coefficients
zero. For two coefficient vectors \(a,c\), use

\[
\eta_{a,c}(x,u)=\bigl(x+B(x,u)a,\ u+\tau B(x,u)c\bigr).
\]

Here \(\tau\) is the positive angular scaling constant used in the finite
definition. Periodicity is inherited from the Fourier functions. In the
coordinates \((x,u/\tau)\), the displacement derivative has a global infinity
norm bounded by the maximum of the two component row bounds

\[
L_j=\max_i\sum_m
 \frac{5|C_{i+1,m}^{(j)}-C_{i,m}^{(j)}|}{k_{i+6}-k_{i+1}}
+\tau\max_i\sum_m |m C_{i,m}^{(j)}|.
\]

This follows from the nonnegative B-spline partition of unity, its exact
derivative control coefficients and the absolute sine/cosine bounds.
If \(L=\max_j L_j<1\), the lifted map is injective by the contraction estimate
on the difference of two points. The derivative stays invertible along the
whole straight coefficient path \(s(a,c)\), \(0\le s\le1\), so its orientation
is positive. Periodicity descends this to the annulus; the fixed boundary and
degree one give surjectivity.

Both displacements vanish through order two at \(x=0,1\). The map is the
identity through its second jet at the protected seam. Near the polar point,
\(1-x=O(r^2)\), so the radial Cartesian displacement is \(O(r^5)\) and the
angular correction is \(O(r^6)\). Their Cartesian derivatives through order
two vanish at the pole. Thus the map extends as a C2 disk diffeomorphism and
can be extended by the identity on the protected shoulder and waist.
Composing an actual C2 embedding with this map preserves its entire image,
reach, unlabelled image distance and the waist material marks.

This is a material coordinate tool for the already attained world. It supplies
no previously missing reach bound and no new macroscopic image deformation.

## The radial comparison metric is differentiated too

Let \(F\) denote the same actual physical position and let
\(G=(D(F\circ\eta))^T D(F\circ\eta)\), in a fixed radial normalization.
The complete comparison tensor is \(H(x)=\langle G(x,\cdot)\rangle_u\);
all three entries, including the mixed entry, are retained.

For \(Gv=\lambda Hv\), normalized by \(v^THv=1\),

\[
d\lambda=v^T(dG-\lambda\,dH)v,\qquad
dH=\langle dG\rangle_u .
\]

The source computes the actual position, both tangents and all three second
derivatives at the mapped point, differentiates the two pulled-back tangents,
and includes this entire \(dH\). It does not hold the comparison tensor
artificially fixed. The radial normalization is frozen from the restored
physical state and therefore introduces no missing variable term.

The clamped material basis follows the earlier actual sphere registration
source 8ebd1ea9d66112aac5318cecdce7d997fa38cb63. Here the surface, radial
coordinate, variable comparison metric and derivative gate are new. A native
check compares the full two generalized eigenvalue derivatives with central
differences on this actual 2e7 field before any optimization. The final global
Lipschitz estimate is separately evaluated with 90-digit upward Decimal
arithmetic on the exact binary coefficients, with a lower denominator bound.

## Actual computation definition

The initial material coefficients are zero. The source has 364 actual
material coefficients, 61-by-123 work and 101-by-211 guard interiors, protected
and near-pole rows, and independent 163-by-317 and 229-by-419 repricings.
Each candidate is checked on both complete nonlinear grids, with a construction
Lipschitz ceiling .8. Accepted maps, every proposed direction, the full progress
record and the exact physical ancestry are saved in native output. No old
physical optimization step or old sphere registration is repeated.

The comparison \(H\) remains a construction variable. A successful map here
does not supply the missing fixed-g closed time family, whole tube proof or
frozen refinement. Native run and outcome will be recorded after actual return.

## Actual return: twelve positive steps on the same 2e7 image

Native **48455712816 / J148843129295**, trigger
`8894c191929ce405fa3a5b4747b62b1b6a8f835a`, source
`092873895e4c85bc2690a491cc45f06ce0e931ea`, configuration
`b7beb2cce6f8de2e9435c67269648aff330c4413`, completed the actual computation
in **609.546065613 seconds**. The complete mean-metric derivative check was
**4.77348623736e-6** relative, below the declared 2e-5 implementation gate;
this is a derivative check, not a whole-domain error certificate.

| Actual grid | Initial peak | Final peak | Final generalized spectrum |
| --- | ---: | ---: | --- |
| Work, 7,749 points | .325798350206 | .265323583740 | [.741550280759,1.265323583740] |
| Guard, 21,733 points | .326440730568 | .265525356658 | [.740948014504,1.265525356658] |
| Independent, 52,305 points | not repriced | .265547226480 | [.740853541544,1.265547226480] |
| Refined independent, 96,789 points | not repriced | **.265587384729** | [.740710885296,1.265587384729] |

Twelve actual steps were accepted. The first four fractions were
1/8, 1/16, 1/16 and 1/8. Later accepted fractions became small as the
single-chart construction bound approached .8. The final outward Decimal
bound is **.799999210375326755849563040600280641040683250235979100576943535929489097631133638928192760**.
Thus the final map is globally positive by the preceding coefficient bound.
The .8 reserve is an optimizer choice; it is not a nonexistence threshold.

Final member **actual-final-positive-material-chiral-cap.npz**, **7,036 bytes**,
SHA-256
`4e2547f49adf255b0d42e15571192d2f0b45d6d218e0f99f553e67ff1aa770f6`.
Artifact **16360410287**, **233,704 bytes**, ZIP SHA-256
`691e560ef9b93cc8718b27fde32f16380f16bcc6a8804f0a27057d1a049c6056`.
All accepted maps, directions and the complete actual trial record are in
that native output. The physical coefficients remain exactly the 2e7 parent;
no new physical surface, reach estimate, fixed-g time interval or frozen
refinement is claimed.

The next material input is this exact saved map. A further individually
positive map can be composed with it. Composition preserves the entire image
and protected two-jet and avoids treating the first chart's coefficient
bound as a restriction on all admissible material coordinates.

## Continuation by literal composition

Source **de4e8ae2e02ea7618ef68cfcad07c980d98948cf** restores the exact
4e2547f4 map, verifies its unchanged physical coefficients and individual
global bound, and treats its composed position and entire two-jet as the
next literal field. A new zero material layer is then corrected. Its start
must reproduce the saved work and guard peaks within 5e-8 before new steps.

For a new map \(\eta\), the new physical evaluation is exactly
\(F_{\mathrm{old}}\circ\eta\). The source includes both chain-rule Hessian
terms: contraction of the old physical Hessian with the two map tangents,
and contraction of the old physical gradient with the map Hessian.
It saves every individual coefficient layer in the actual final NPZ.

Each layer separately has a coefficient-certified Lipschitz displacement
bound less than one; their composition is therefore a global C2 positive
diffeomorphism with the protected second jet fixed. No claim is made that
the displacement of the **composed** map has norm below one. The existing
twelve accepted updates are restored, not repeated. Actual return of this
new continuation is recorded below.

## Actual second layer: eighteen further accepted updates

Native **48458909048/J148853992371**, trigger
91b285feb481bf0faa6ebd468bd77640391662fd, executed de4e8ae2 in
**827.569083984 seconds**. It restored the actual first layer exactly;
the zero new-layer start reproduced both saved peaks. The full
mean-metric directional gate was 3.17457167758e-6.

Eighteen new nonlinear updates were accepted. Work and guard peaks fell
from .265323583740/.265525356658 to
**.226914997418/.227049583641**. Independent 52,305-point and refined
96,789-point peaks are **.227071452916** and **.227048567369**, respectively.
The refined generalized spectrum is [.775654206034,1.227048567369].
Its worst material point is approximately (x,u)=(.297873362445,3.37985883819).
These remain finite-grid diagnostics.

The exact upward bound for the new layer is

.799998490146492660528959052101548297616705831989822776470817175031330395270929804284031817.

Together with the unchanged first-layer bound above, this certifies the
composition as a positive global C2 disk map. Both layers are saved in
**actual-final-positive-material-chiral-cap.npz**, **13,141 bytes**,
SHA-256 **2e12f85ab968bfe5afd3df2880b609c5d75abd90b00f9893c7795e1779d32778**.
Artifact **16360952049**, **576,228 bytes**, ZIP SHA-256
**dd349f7afa37709c87c43f2ffab7fb83ef2181a69a655775cab0381920cc0889**.

The first twelve and these eighteen accepted updates are now registered
history. Continuing this route must restore both actual coefficient layers.
The physical image remains exactly 2e7b42d1, so this result changes neither
its reach nor its macroscopic image. The complete comparison tensor H
remains a construction variable; no fixed-g time family is claimed.

The third-layer continuation uses the unchanged de4e8ae2 source and restores
both layers of the exact 2e12f85a member. Its zero-layer work/guard gate is
.226914997417764/.22704958364121852. Only new updates are executed; the
already accepted twelve plus eighteen steps remain fixed input history.


## Third literal positive layer: thirteen additional accepted steps

Native run **48461511278**, job **148862763739**, trigger **81d5c9493125e5a7693432f2d8d730892d29ef02**, used the unchanged full-composition source **de4e8ae2e02ea7618ef68cfcad07c980d98948cf** and configuration **e1ce260b05681b5a762f707510d18f079a3c4c99**. It restored exactly the two-layer 2e12f85a endpoint. The zero third layer reproduced the old work/guard peaks 0.22691499741776466 and 0.2270495836412183. The complete pulled-back two-eigenvalue and angular-mean derivative check was **6.454148795503813e-7**.

Of 24 new optimization attempts, **13 actual nonlinear steps were accepted**, after the previously registered 12+18 steps. The work peak became **0.20871156170778815** and the guard peak **0.20957744450705995**. The independent 52,305-point peak was **0.209556623800355**; the denser 96,789-point peak was **0.20964092360624376**, with spectrum **[0.7943875793390276, 1.2096409236062438]** and worst material coordinates **[0.17560262008733624, 4.3545773225932525]**. These are finite re-evaluations, not continuous upper bounds.

The third layer's directed decimal displacement-Lipschitz upper bound is **0.799999993027052475549889825240768411924036337780738601680224209920836161354613856191282047**. Together with the two previously proved layer bounds, it certifies another positive complete material disk by composition; it does not assert that the composed displacement has Lipschitz norm below one. The actual image, protected seam two-jet, and inherited waist labels remain the same 2e7b42d1 physical world.

The actual final member **actual-final-positive-material-chiral-cap.npz** has **15,947 bytes**, SHA-256 **82e97f109aada7911d32f3d9b820534a2197bc0458b9fef6e901f73bc03926bf**. Native elapsed time was **642.010156503 seconds**. Artifact **16362532317** has **559,560 bytes**, ZIP SHA-256 **8c95fe6358daab05c41e95f7f8f9c0428e266b5cb06a18181b6ce46282523551**; all new directions and accepted states are retained there. This still varies the complete radial comparison metric H during construction and supplies no frozen-g time family or new physical normal-tube proof.


## A new rotational-reference diagnostic for the actual complete mean

The next calculation uses the literal 2e7b42d1 physical surface, first with no material map and then with the actual three-layer 82e97f10 map. It evaluates the full angular mean \(H=E\,dt^2+2F\,dt\,du+G\,du^2\) from one actual position field, including the protected negative shoulder, and obtains \(G_t=2\langle X_u,X_{tu}\rangle\) from that field's second jet. A separate finite-difference comparison checks this defining derivative.

A possible rotational reference has radius \(R=\sqrt G\), twist derivative \(\alpha_t=F/G\), and squared height derivative
\[
 Z_t^2=E-\frac{F^2}{G}-\frac{G_t^2}{4G}.
\]
The sign of this last expression is a genuine construction constraint and is not replaced by clipping. Two separate radial/angular grids price it and, only when nonnegative at every sampled node, integrate a truncated profile. The saved output labels pole limits, diameter and waist ratio as finite diagnostics. A smooth pole completion, the true closed initial surface, its reach and D0, and a full same-g family would all still have to be established before changing any geometric budget. The previously proved reference-disk bounds for a different H are not transferred.


## New whole-disk boundary energy on the actual physical parent

No boundary-energy computation was previously registered for the complete 6047883f negative shoulder joined to the actual 2e7b42d1 cap. The next source therefore prices this frozen material disk on three genuine actual-vertex triangulations. Its P1 energy and exact vertex-load algebra is taken from a820e543771e07fd000057c8307ccec8ec9b14d2, but none of that branch's retired support-position formula is used. All positions, including the unique pole and true waist, come from the current literal physical evaluator.

For any smooth rotational disk metric, the boundary traces \(\cos(ju)/\sqrt{\pi j}\), \(\sin(ju)/\sqrt{\pi j}\) have identity Dirichlet energy matrix: a radial isothermal coordinate and a radial twist leave the boundary angle fixed. Hence these energies test a constraint that an interior material diffeomorphism fixing the boundary cannot change. The program reports both the continuum identity normalization and a same-mesh flat reference; the latter is a discretization comparison, not a proof about the smooth metric.

The discrete harmonic solutions provide exact finite vertex forces for all twelve modes. Those forces are contracted with the 1,180 actual C² Cartesian position fields vanishing with their two jets at the protected shoulder, and a separate full finite-difference solve checks the resulting shape derivative. Each actual mesh is saved below five megabytes. These new nonlocal rows may guide a subsequent physical correction; P1 prices alone are not asserted to be continuous Dirichlet bounds or a full common-g family.


## Actual angular-mean references: real sampled profiles, but no improved diameter budget

Native **48466153353 / J148878585132**, trigger **26bc25ed1e816d068fdd9222289a4c8f9b8a2589**, source **32a531652975152774555e45c677ae1cbe2a1cae**, configuration **772d1cd4d5c46be4790b972715610266c61fbea7** evaluated the full actual mean, including the negative shoulder. The independently differenced G derivative errors were **2.6885909465729245e-10** without a material map and **2.03936423075956e-10** with all three maps.

Both **269 by 384** and **525 by 768** grids had no negative squared-height nodes. The minimum ratio to E was about **1.254838867e-7** at t=2^-13, as expected for a polar vanishing height derivative; the one-sided squared-height/t² values approached **429.0910**. This is finite data, not a continuous sign certificate.

| Actual registration | Coarse sampled reflected diameter | Denser sampled reflected diameter | Denser truncated pole height | Denser nominal waist ratio |
| --- | ---: | ---: | ---: | ---: |
| no material layer | 2.9137265394669702 | 2.913797734563657 | 1.405338972680949 | 0.29484362288058846 |
| three saved positive layers | 2.9122450184504043 | 2.912309532525456 | 1.4043949286452908 | 0.29499428917330944 |

Thus neither direct mean reference is adopted as a new initial diameter budget. Their finite diameters do not improve the 2.86 construction target, and the nominal marked waist ratio is still below 0.3. This does not exclude changing the initial reference metric or the physical cap jointly. The denser profile members have SHA-256 **326726e3d2069f35c8dbd32ff9bfea08fa61f3f36adbe80c08b4914c9a859eb8** and **1f599d95a3f2b1b47a9bffeefc12a307bd85fca56226c5b53d077df49ba478fc**, respectively.

Artifact **16364650092**, **317,630 bytes**, ZIP SHA-256 **5375b25a293a929c673c1dde3ff23d517a9ee1fa05459aa8b183a2e43c7c71e5** retains all four profiles and the exact input identities. Native elapsed time was **494.987747084 seconds**. No pole-completion, full reference reach, or common-g movie is asserted by this diagnostic.

### The average admits a second derivative using only the actual second jet

For a C² periodic position field X(t,u), write angular mean as brackets. The identities
\[
 G_{tt}=2\langle |X_{tu}|^2-X_{uu}\mathbin{\cdot}X_{tt}\rangle,\qquad
 F_t=\langle X_{tt}\mathbin{\cdot}X_u\rangle,\qquad
 E_t=2\langle X_t\mathbin{\cdot}X_{tt}\rangle
\]
follow by periodic integration by parts. In particular no third position derivative is required. For merely C² X, the first identity follows first in the distribution sense and its right side is continuous, so G is C². Where G and the squared-height quantity are strictly positive, R=sqrt(G), the twist integral, and the height integral therefore give a C² rotational reference. The polar completion still requires its own limiting calculation. This supplies a direct route to the reference's actual meridian and parallel curvatures; it does not import the old reference's curvature or reach.


## Complete meridian reduction and fixed new height profiles

Let Gamma be the complete signed meridian section of a closed surface of revolution S: both positive and negative radial branches are included. Then
\[
 \operatorname{reach}_{\mathbb R^3}(S)=\operatorname{reach}_{\mathbb R^2}(\Gamma).
\]
Indeed, rotate an arbitrary spatial point Q into the meridian plane, q=(a,z) with a>=0. Minimizing over the angle on a circle of radius r gives squared distance \((a-r)^2+(z-z')^2\), exactly the distance to Gamma. If a>0 and r>0, the minimizing angular position is unique and a negative radial foot is strictly farther than its positive reflection. Axis feet are single physical points. If a=0, any nonaxis nearest circle corresponds to the two opposite signed feet of Gamma and is nonunique in both spaces; nearest axis points have the same multiplicity in both. Thus the distance and nearest-point uniqueness agree at every distance level, which proves the reach equality. The assertion concerns the complete section as a set, with no extra tails or omitted reflected branch.

The next actual calculation uses the proved second-jet identity for Gtt to evaluate Rtt and the new reference's two principal curvatures. It also prices all sampled normal-chord pairs in the complete reflected meridian, including the true cylindrical waist. These finite calculations do not by themselves prove the continuous reach equality's hypothesis or a positive lower reach bound for a new profile.

For each declared compression a, set \(c(t)=1-a\chi((\cos t-b)/(1-b))\), with the clamped quintic smoothstep chi. Keep R=sqrt(G) and the twist derivative F/G, and define
\[
 Z_t=-c\sqrt Q,\qquad
 Q=E-F^2/G-G_t^2/(4G),\qquad
 E_{\rm new}=R_t^2+c^2Q+F^2/G.
\]
The exact reference is defined by this integral, not by its sampled polyline. The multiplier is identically one on the protected negative shoulder and matches its first two cutoff derivatives at b. The resulting fixed positive reference metric is priced against the actual three-layer physical cap; its diameter and curvature are also independently priced. This is a joint choice of a new initial metric, not a change in a supposedly frozen family. Pole completion and continuous two-foot enclosures remain required before adopting any D0 or reach budget.

## Actual whole-disk energy results and the new nonlocal physical rows

Native **48467948013 / J148884654423**, trigger **b28a131f7d301bfd0f932309ff5ee6b236c3690a**, source **d5a433d888e3b8acaa365effdd96b76711ff3e0f**, restored the actual 6047883f shoulder and 2e7b42d1 cap. The boundary traces and each triangulated vertex used the same literal physical position; the three saved material layers were not used to change this image.

| Radial rings by angles | Actual vertices | Energy spectrum relative to the same flat mesh | Energy spectrum relative to the continuum identity | Flat reference error |
| --- | ---: | --- | --- | ---: |
| 48 by 192 | 9,217 | [0.956672366070577, 1.0472643327514195] | [0.9564725888941965, 1.0470441192006226] | 0.0014545540186646805 |
| 96 by 384 | 36,865 | [0.9567360466058736, 1.0457261232407566] | [0.9566858987514367, 1.0456711983340503] | 0.00036302787661509484 |
| 192 by 768 | 147,457 | [0.9567500990744562, 1.0453323788139777] | [0.9567375473974297, 1.0453186576666806] | 0.00009071859707389721 |

The differing angular phases were 0.173, 0.377 and 0.619. These finite prices give a nonlocal physical defect to correct. They are neither a rigorous smooth-metric energy enclosure nor a continuous impossibility certificate. In particular the displayed 0.0443058755 distortion conversion is a discrete diagnostic, not an established lower bound for the smooth cap.

At the middle grid, all twelve logarithmic generalized-eigenvalue loads were projected onto the **1,180 actual C² physical position fields** with zero protected seam two-jet. A complete independent plus/minus physical solve verified the derivative to **6.392923022555119e-10** relative error. The largest logarithmic row norm is **0.06653654955912619**. The file **actual-full-boundary-energy-and-1180-physical-loads.npz**, **115,557 bytes**, SHA-256 **3cb042a98ff1be43296ceded08b05eda3ac42a6cc3a18598df3242e8586b260e**, retains the full energy matrix, eigenvectors, flat reference and actual physical rows. These rows supply new physical information; an interior boundary-fixing material change cannot remove the continuum energy defect.

The three actual meshes contain **202,642**, **819,522** and **2,935,783 bytes**, with respective SHA-256 **cd6f268af2c51e8314673e1f70af4b3f49111a874365923666b3780e7e3d1ab1**, **33ec4e1d39dc94e082e72985cd8584c6d06f1a24dc28b0b960add2b762de9a72**, and **8c2ce24b47e2e68691a94c3737358100a8ac9696ba465c021b1e0c4565fecb00**. Each is below the five-megabyte mesh limit. Artifact **16365061617**, **3,022,194 bytes**, ZIP SHA-256 **5feed524dafcae05e97ba10e5fa6ed3609bf02c14d3ed11aaab65e7f62e89368**, retains all outputs. Native scientific elapsed time was **182.536383910 seconds**. The calculation executed no repeated physical optimization and did not change the retained cap.

### Failed first second-jet gate and a discriminating repair

Run **48470709929 / J148893901296**, source **b27776b5**, stopped before evaluating any reference candidate: the 511-angle periodic integration-by-parts check had relative error **0.0006749055564931022**, above the unchanged **2e-5** gate. Artifact **16365053814**, ZIP SHA-256 **fe9baddd7097cab5bbdc17cb05387a1fd14d943c4ef4a8fda2776a316a2f4fde**, retains its identity and failure receipt. No curvature, diameter or normal-pair result is inferred from that failure. The successor first checks all literal first and second jet relations at independent actual points, then compares the integral identity at new angular refinements and two separate radial differences. Only a passing identity can enable the actual candidate calculation. The reference construction and acceptance threshold are unchanged.

## A new joint physical correction uses both the full material metric and boundary energy

The successor keeps the literal 2e7b42d1 position field as its exact background and adds new C² Cartesian position fields from the 1,180-column space. It preserves all three actual positive 82e97f10 material maps. Their complete six-jet chain rule is applied to every physical basis field, and the full angular comparison tensor varies with the physical field and is differentiated in every generalized metric eigenvalue row.

The optimization objective is the maximum of the two actual material-spectrum defects on both independent working grids and five times the twelve-mode logarithmic energy defect. This is one declared construction objective; it does not require every auxiliary RMS or every separate component to decrease. All physical curvature, support, diameter and immersion constraints are independently recomputed on the actual image, including the saved old contacts, recorded trial extrema and newly located feet. The literal boundary-energy mesh and verified initial shape rows are restored from artifact16365061617; only new nonlinear physical updates are attempted.

The true protected seam geodesic curvature is also priced directly from the same actual position second jet. Zero-seam physical increments cannot alter it. The output is explicitly a finite diagnostic, and any nonconstant value would need to be addressed before claiming that this fixed seam belongs to an exactly rotational common metric. No boundary obstruction from another physical branch is imported.

Every accepted and rejected physical increment is retained as an explicit coefficient member with the exact old background hash. The final result receives a separate material grid, geometry bank and finer actual whole-disk energy mesh. This does not freeze a full-time common metric or transfer any earlier tube certificate.

## Eight actual joint physical steps with full material metric and boundary energy

Native **48475047335/J148908438013**, trigger **b54eff785aa450a27c96d3c28d347c1f3ee9b3e7**, source **39149a16223fd076b3d1b0d9b469771f34805d40**, completes **eight new physical steps** from the literal 2e7b42d1 background and all three fixed 82e97f10 material layers. This is a different physical branch from the unregistered 20711329 nested endpoint. The true six position jets, both full generalized metric eigenvalues and the twelve-mode boundary-energy operator enter the nonlinear acceptance. The energy operator is re-solved on each new field, not replaced by its old derivative.

| Actual quantity | Literal initial state | New eight-step state |
| --- | ---: | ---: |
| Working full Gram peak | .208711561708 | .199242830761 |
| Guard full Gram peak | .209577444507 | .199498217812 |
| Medium-grid relative energy spectrum | [.956736046606,1.045726123241] | [.960928198746,1.041186030290] |
| Work located focal ratio, radius .286 | .987780286824 | .989980097718 |
| Centered physical diameter price | 2.838994944293 | 2.856290248804 |

The separate final grid finds full Gram peak **.2068010924617112**, spectrum **[.8012320965156491,1.2068010924617112]**, and RMS .12373941681637848. Its energy spectrum is **[.9609481479495071,1.0407712785097536]**. The finite spectrum improves from the old independently priced parent but is still far from one ppm. The independent metric peak exceeds the work/guard prices; none may stand in for a whole-domain maximum.

The independent geometry bank contains **451,567** feet and finds focal **.994948313787164** at (t,u)=(.7529168642246503,1.2866807087052952), equivalently (y,u)=(.7296975113422465,1.2866807087052952). This is below one but above the extra .99 construction reserve. Its search stops with coordinate step .0046819563, so the value is not a global upper bound. The final work bank retains **6,952** located addresses; the independent bank retains **127**. The next correction must restore both banks and reprice their actual endpoint. The independent support is .010479320412934147 and centered diameter 2.8562901503014624. No continuous tube is transferred.

The new true full-material and geometry derivative gates are **8.3198e-9**, **3.1552e-9**, and **1.7185e-9**; the retained independently checked energy-load gate is 6.3929e-10. A separate actual fixed-seam diagnostic finds geodesic curvature between **-.130747491262** and **-.130746049583**, and angular metric between 1.036188912946 and 1.036188913022. This is a finite diagnostic of the protected literal seam; a zero-seam correction does not change those values. It does not certify a continuous obstruction or rule out other physical seams, initial metrics or whole families.

The true final member **actual-final-joint-energy-physical-cap.npz**, **11,949 bytes**, is
**defda36ff853958aec7d61d1d30d6cb061fefc185294fe9f47e15a5195210633**.
The independent actual mesh **actual-independent-joint-energy-cap-mesh.npz**, **2,936,414 bytes**, has SHA-256
**341dd834005f803f332072418cd30d9fca812ec37370afd04965ead22e451f59**.
All eight steps and the true geometry/energy branches remain in artifact **16371010943**, **2,869,729 bytes**, ZIP
**df025c0fb3023cd092f1f969034eaf53449b01bb53c6340169fed0de5466733b**.
Elapsed science time is **2996.156611368 seconds**. The previously certified polar material matrix belongs to 2e7b42d1 and must be recomputed from the new polar first jet before application to this endpoint.

This run still supplies no single frozen initial metric for all times, no whole normal tube, and no fixed-object refinement to the solver limit. The physical terminal-diameter ceiling used here is a construction restriction; the README budget itself constrains only the initial D0. A successor may release the terminal diameter while separately paying the actual initial reference and its radius requirement.


## 2026-12-10 08:45 UTC：真实三图末物只收四步，第五次尝试暴露旧场新峰

源 `eb9ebecc7777503a93c22b55ba6505504c734e35`，触发 `466c16251b724a8e1c724cfa1fb18a9444fd0cfa`，[原生48483485279](https://github.com/Rogerhu12/math-research-public/actions/runs/48483485279) / J148936565736 / art16384916609。ZIP 3028555 B，SHA256 `85f32a11b4e075d18fd9bf6b7f2d8388e113d1e9a81df07e62d07da69391be12`，科学段9845.654283004 s。恢复八步末场defda36f、两库和试峰，在2e7完整物上继续1180列真位移，三个实际正材图固定。完整均值谱导、真实几何导和新能导的数值差分误差分别2.643e−8、1.477e−9、1.120e−8以内。每步最大信赖2，以下四步均为几何修复步。

|新步|折半次数|接受当次最大焦|组合目标|实际物SHA256|
|---|---|---|---|---|
|0|4|0.9930790412851374|0.2068684232811533|`aa6fcd12cb0e7abcb366369e15e0b2fe04884c19e830e743db88ad8490d301c0`|
|1|4|0.9925015257905029|0.2069559440786195|`9ffda8d1f083969dd609bce7e4c93dd085472ef803069ff8b721634077fd3516`|
|2|2|0.9919429295988798|0.20643093520607447|`9a66b5978413a7bb015726adaac087e5b3183f3d1a3358a0ed6015fa416ad2d8`|
|3|1|0.9908918970448369|0.20564744939697377|`b6f3da0feba0d265a208a668d20bf2998d8d6f09f3c4c25f6511a5afeae8e39c`|

第五步无接受，未进行第六步。后续试场所留地址令末次同场复价在工作467295足（保留15855）发现 **.9971285441901077**，(y,u)=(.5946035575013563,4.99571021079655)，高于接受记录及.99修复靶；P=.010479308917288929，径代理2.862835206509809。独立918945足（保留7287）另得焦.9908918970448234，(y,u)=(.5755345593371204,5.0201732439110796)，最大未消坐标步.00004817211502683。须把工作新峰及两库全部送入下一次求解，不能只继承较小的独立价。未得连续管。

末次工作/守卫谱.2056474494/.2021503951，独立相对完整角均值谱 **[.8006298099039627,1.203887526297742]**，峰.20388752629774198，RMS .12394761404637。独立12模能谱[.9610876647946588,1.0406205690799883]。这些数不是f349固定度量价格。实际末场 `actual-final-joint-energy-physical-cap.npz` 12380 B，SHA256 `b6f3da0feba0d265a208a668d20bf2998d8d6f09f3c4c25f6511a5afeae8e39c`；独立网格 `actual-independent-joint-energy-cap-mesh.npz` 2935983 B，SHA256 `156e7e41b0e61a1660b18e633adc9f0ed2fe18f6ba2b89656cc928efaaf20c7e`。后续从此末场和实际保留足继续，不重复已做的八加四步，不挪用51d4线的结果。
