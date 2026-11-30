# R1192. A physical axial perturbation pays both original signed curvature budgets at the terminal phase while preserving the full-time area form and thick tube

On the fixed R1176 three-lobe sphere let $g_0$ be its actual initial first fundamental form and put $B_0=\int(-K_{g_0})_+dA_{g_0}$. We prove that the terminal area-restored R1190 bodies, for every expansion parameter, have $B<1.34$, whereas $1.83<B_0<1.972$. This mismatch cannot be repaired by a material re-marking of those physical images. We then change the physical image. Two controls in the axial level potential suffice to obtain the following on the **same** closed sphere.

* At every phase the complete two finite moving graph caps keep their original metric, the open grip is fixed, the pointwise material area form is the original one, and the entire signed normal tube has radius at least $.94>.1D_0$. At the terminal phase the initial and terminal bodies have whole-image Hausdorff distance at least $1.92$ and positive distance modulo all Euclidean motions including reflection.
* At the terminal phase the actual geometric integrals of both the positive and the negative parts of Gaussian curvature equal their initial values. In fact the two controls can achieve every terminal negative-curvature integral between $1.34$ and $2.06$ under the same area, thickness and cap constraints.

The first control is a horizontal expansion at fixed height. The second is a finite, periodized axial second derivative. Its family has bounded second derivatives with an explicit amplitude allowance. Large frequency serves to make its displacement, first derivative and influence on area small. The frequency is chosen once for the whole family. No limit of high-frequency surfaces is asserted to be isometric. Intermediate-time matching of the curvature integrals, the pointwise marked curvature, and the complete first fundamental form remain open in this construction.

## 1. Original negative mass and the obstruction on the area-restored seed

We recall the actual material and spatial conventions to make the comparison precise. The initial sphere bounds
$$
 G(X)+J(Y)+M((|z|-2.90)_+)+p(z)\le .98.
$$
Here $G=L((|X|-1.04)_+)$, $J=L((|Y|-.08)_+)$, $L(0)=L'(0)=0$, and $L''(s)$ is the step $10u^3-15u^4+6u^5$ at $u=s/.01$, extended by zero and one. Take $L=0$ on the negative half-axis, and $M(s)=L(s)-L(s-1)$. The three original lobes of $p$ adjoin in $[-2.80,2.80]$, each of length $4b$, with $b=.25,.90,.25$. In each lobe its four consecutive cells of length $b$ have second derivative with signs $+,-,-,+$, absolute height $.15$, eased from and to zero by the same two width-$.01$ steps. At the left endpoint $p=p'=0$. Thus the integral of the absolute second derivative on one cell is $.15(b-.01)$, giving successively $.036,.1335,.036$ for the three lobes. Each lobe returns to $p=p'=0$ and $0\le p\le.12015$. These facts also follow directly by reflection about its midpoint.

For a level $U(x)+V(y)+H(Z)=.98$ write $q=(U'^2+V'^2)^{1/2}$ and let $\kappa_h$ and $d\ell$ be the nonnegative plane curvature and arclength of a horizontal section. On its regular part $q>0$,
$$
 K=\frac{\kappa_h q^3 H''+H'^2 U''V''}{(q^2+H'^2)^2},
 \qquad dA=\frac{(q^2+H'^2)^{1/2}}q\,d\ell\,dZ.                 \tag{1}
$$
Indeed the cofactor matrix of the diagonal Hessian paired twice against the level gradient gives the numerator, and $q^3\kappa_h=U''V'^2+V''U'^2$. The section moves at horizontal normal speed $-H'/q$ per unit height. For convex $U,V$, the only contribution to $B$ can come from $H''<0$. Integrating (1) and using $\int\kappa_h d\ell=2\pi$ on the entire convex section gives
$$
 B\le 2\pi\int\frac{(-H'')_+}{q_{\min}(Z)}\,dZ.                 \tag{2}
$$
The top and bottom are ordinary graphs, have nonnegative curvature in the affine tail, and introduce no singular measure. In the original active core, $q^2\le2(.98-p)\le1.96$ since $L'^2\le2L$. The ease estimate $L'^2\ge2L-.0001$ gives $q^2\ge 2(.98-.12015)-.0002>1.31^2$. Consequently (2) gives $B_0<2\pi(.411)/1.31<1.972$.

For a matching lower bound, parameterize the horizontal Gauss normal by its angle $\theta$, away from the four axial directions where a section may have a flat interval. For all other directions each positive-curvature quadrant has a unique support point with that direction. The horizontal Hessian is positive there since both excess coordinates are positive. The sphere Gauss normal has that azimuth and vertical coordinate $w=p'/\sqrt{q^2+p'^2}$. Spherical area in $(\theta,w)$ is $d\theta\,dw$; with outward orientation, increasing $w$ for increasing height has positive degree, as can also be checked on a round sphere. At fixed azimuth the total negative variation of $w$ between the end of the first cell and the end of the third cell of each lobe is at least $2c/\sqrt{1.4^2+c^2}$, with $c=.15(b-.01)$, since the two slopes are $+c,-c$. This is an integral lower bound with multiplicity and does not require monotonicity along the interval. Omitting the four measure-zero axial directions,
$$
 B_0\ge\frac{2\pi(.411)}{\sqrt{1.4^2+.1335^2}}>1.83 .           \tag{3}
$$

Write $\tau=t^2$, $d=1.92\tau$, $\lambda=1+.01\tau$. The R1190 surface in centered coordinates $(x,y,Z)$ has physical height $Z-d/2$. Its two positive horizontal coordinate primitives, anchored at zero, satisfy
$$
 x_\lambda'^2=1+(1-\lambda^2)G'^2,\qquad
 y_\lambda'^2=1+(1-\lambda^{-2})J'^2,
 \quad U(x_\lambda(X))=\lambda G(X),\quad V(y_\lambda(Y))=\lambda^{-1}J(Y).
$$
With $c=2.90-.96\tau,\ k=1-.96\tau/2.80,\ \rho=1-.02\tau,\ c'=c+.505(1-\rho)$ the height function is $H=(1-v)H_n+vH_w$, where
$$
 H_n=\rho M((|Z|-c')_+/\rho)+(1-.60\tau)p(Z/k),\qquad
 H_w=S(|Z|)-(c+.505),\qquad 0\le v\le1 .
$$
The even convex $S$ equals $|Z|$ outside $w=.65$, and has $S''=Q((w-|Z|)/.08)/.61$ inside, with the step above. On the core $l=\sqrt{2(.98-H)}>1.31$ and $q>.90l$ by the horizontal primitive estimates of R1190 Section 2; elsewhere $H''\ge0$. At $\tau=1$, negative mass of $H''$ is at most $(.4/k)(.411)$, because $S$ and the shoulder are convex and the rescaled waist has second derivative $.4p''(Z/k)/k^2$. Thus
$$
 B(1,v,0)\le \frac{2\pi(.4)(.411)}{(1-.96/2.8)(.90)(1.31)}<1.34
 \quad\text{for every }v.                                          \tag{4}
$$
The last argument denotes zero amplitude of the new physical perturbation. For a fixed one of these terminal images every exact metric re-marking preserves $B$ and contradicts (3). Even a sequence of re-markings with uniform relative metric error tending to zero would, along a subsequence, converge to a distance isometry from the compact original surface to this fixed compact physical image: lengths of all curves are distorted by factors between $\sqrt{1-\epsilon}$ and $\sqrt{1+\epsilon}$, and the identical estimates for inverses give inverse limiting maps. A distance isometry between these regular metrics is differentiable to the order needed for curvature invariance: in a sufficiently small convex normal ball one can use distances squared to two nearby auxiliary points with independent gradients as local coordinates on either side, whose regularities follow from the local geodesic equations; equivalently use the Riemannian isometry regularity theorem. Thus the mismatch persists. This last argument supplies no specific tolerance such as $10^{-6}$. It applies to a prescribed physical image, and gives no obstruction to actually changing that image.

## 2. A finite physical control with a uniform curvature margin

Take an even smooth cutoff $\chi$, supported in $.652<|Z|<1.836$, with values in $[0,1]$, identically one on $.66\le|Z|\le1.83$. This support lies above $w=.65$ and inside $2.80k\ge1.84$ at every phase. Take an even smooth periodic $\Phi$ of period one and mean zero such that $|\Phi''|\le1$ and $\Phi''=-1$ on more than $.49$ of a period. For example start with the even periodic square wave, $-1$ on the central half-period, $+1$ on the rest. Convolve with an even nonnegative periodic mollifier of integral one and support of radius less than $.004$. The result has zero mean, and hence has a unique periodic twice-antiderivative of zero mean; this is $\Phi$. All derivatives and sup norms used below are for this one fixed function. The support of $\chi$ is strictly inside the region of positive $l$, so $\chi l$ extended by zero is well defined and has uniformly bounded derivatives through the required orders, including one $v$ derivative.

For one finite integer $m$ and $a\in[0,1]$ define the actual new level potential
$$
 \widehat H=H+\frac{.82\,a\tau}{m^2}\chi(Z)l(Z)\Phi(mZ).          \tag{5}
$$
The real surface is the whole level $U(x)+V(y)+\widehat H(Z)=.98$. The outward orientation, horizontal potentials and finite cap poses have not been selected phase by phase. On the support, uniformly in $(\tau,v,a)$, the change of the potential itself is $O(a\tau/m^2)$, its first derivative is $O(a\tau/m)$, and
$$
 \widehat H''=H''+.82a\tau\chi l\Phi''(mZ)+O(a\tau/m).            \tag{6}
$$
All such estimates follow by the product rule, with constants depending only on the stated fixed smooth profiles on a compact set. The first two estimates also hold on taking one $v$ derivative. Outside the support the surfaces agree at the same height, to all orders available on their common collars.

The horizontal sections on this region are regular convex curves with positive radial derivative uniformly bounded below. This follows from the true convex gradient and strict support at the unperturbed levels and compactness, or directly by the polar ray derivative of $U+V$. Hence (5) changes the marked physical positions and first derivatives at fixed angle and height by $O(a\tau/m)$. It also changes their mixed derivatives with respect to $v$ and one spatial parameter by $O(a\tau/m)$: in these section coordinates the implicitly solved radius is a fixed smooth function of angle, $\tau$ and the horizontal level $.98-\widehat H$. Only $\widehat H,\widehat H'$ and their $v$ derivatives enter. No bound $O(a\tau/m)$ for second spatial derivatives is used.

The uniform bound on the absolute principal curvatures follows from the **actual** Hessian in (6). On the support, $|H''|<.161$ because $S$ is affine there and the only narrow second derivative is the damped waist. With $l>1.31$ and $q>.90l$ before perturbation, the quotient of the perturbed vertical Hessian magnitude by the physical full gradient is at most
$$
       \frac{.82+.161/1.31}{.90}+O(1/m)<1.049+O(1/m).
$$
The horizontal Hessian entries $U'',V''$ and the horizontal gradient change uniformly by $o(1)$ at corresponding physical section points, since the horizontal positions there change by $O(m^{-2})$ and their functions are uniformly continuous on the actual compact coordinate ranges. On the original support these horizontal Hessian ratios are $<.985$: for $l\le1.8$ use $U''<1.16,V''\le1,q>.90l$; for $l\ge1.8$ use $U''<1.51,V''\le1,q>.90l$. All estimates here divide by at least $q$ and so still bound the operator norm of the diagonal level Hessian divided by the full gradient. For a level hypersurface this bounds both absolute principal curvatures. Choose a single finite $m$ sufficiently large that every changed patch has $.94|\kappa_i|<1$. On the entire complement the full R1190 bounds give the same strict inequality.

The strict support inequality $(F-o)\cdot N>.94$, $o=-de_z/2$, established in R1190 for every $(\tau,v)$, has a positive uniform margin by compactness. The uniform physical first-derivative estimate preserves it for all $a$ when $m$ is large. The new sections remain convex Jordan curves at every changing height; their two graph ends are literally unchanged. The smoothly joined level is a closed embedded sphere. To see why the support and curvature tests suffice even for distant sheets, every offset $F+sN$, $|s|\le .94$, is regular, keeps the same oriented normal and has positive support. Its radial projection about $o$ is a local diffeomorphism of a compact sphere onto the direction sphere, hence a global diffeomorphism. At fixed direction $\omega$ its radial distance has derivative $1/(N\cdot\omega)>0$ in $s$ by taking the normal component of the offset derivative. Thus different signed offsets cannot meet on any ray. This proves the single global normal tube, rather than a patchwise curvature radius bound. The initial diameter has $8.77\le D_0<9.17$, hence $.94>.1D_0$.

The original marked lower grip of intrinsic diameter larger than two is on the identical exact lower graph. Both full graph caps, including the top material maximum and both sides of their joins, are unchanged from R1190. They explicitly map to
$$
 (x_\lambda(X),y_\lambda(Y),
   \sigma(4.385-\lambda G(X)-\lambda^{-1}J(Y))-{\bf1}_{\sigma=+1}d).
$$
For these maps the mixed row is $G'J'$ and the two diagonal metric rows are the original ones by the primitive identities. The original highest point has distance at least $1.92$ from the entire terminal physical sphere, whose maximal height is its true top cap at $4.385-1.92$. Indeed the altered centered heights satisfy $|Z|<1.836$ and the remaining surface is the original bounded-height comparison. The Hausdorff lower bound therefore exceeds $.2D_0$. Terminal diameter of every R1190 body is $<8.50$ by Section 5 there. A uniform $O(m^{-2})$ perturbation of positions of the images preserves a strict diameter deficit from the initial $8.77$; equivalently every matched pair of compacts satisfies $2d_H\ge|\operatorname{diam}S-\operatorname{diam}S_0|$. This gives positive quotient distance for translations, rotations and reflections. All these assertions hold for every provisional $v,a$ and every sufficiently large $m$.

## 3. The genuine common area root and relative marking

Let $\widehat A(\tau,v,a)$ denote the complete physical area. On the changed annulus use the regular charts at angle and centered physical height of Section 2, and elsewhere the original surface charts. The Jacobian as a function of their first derivatives is smooth with positive lower bound locally uniformly. The position and derivative estimates, including the mixed $v$ derivatives just proved, imply
$$
 |\widehat A-A|+|\partial_v\widehat A-\partial_v A|
                                      \le C a\tau/m.                \tag{7}
$$
Here $A$ is the full unperturbed area. This argument uses the area integrand in fixed-height coordinates rather than assuming the perturbed mean curvature keeps the signs of the old profile. R1190 Sections 2–3 yield, uniformly, $A_v\ge c_1>0$, $A(\tau,0)\le A_0-3.8\tau$, and $A(\tau,1)>125>A_0+.5$, with $A_0<124.5$. Strengthen the same finite choice of $m$ so (7) preserves the strict derivative and both endpoint signs for positive $\tau$. At zero the perturbation vanishes. For every $(\tau,a)$ there is precisely one root $v(\tau,a)\in[0,1]$ of $\widehat A=A_0$. Its value is zero for $\tau=0$, and lies strictly inside for $\tau>0$. Positive $v$ derivative gives continuous smooth parameter dependence to the order of the data, one-sided at the boundary. The section definitions have neighborhoods in $v$ for application of the scalar implicit function theorem.

For completeness the marking required after fixing this area is on the actual surface (5). Choose the material belt polar angle and centered height map from R1190 Section 5. It is an annular coordinate diffeomorphism independent of $v$ and $a$. Evaluate its outgoing angle and height on the new physical level using the positive radius above. On the old graph collars this is precisely the cap marking, including its two jets. Thus its new and old area forms coincide there and on the unchanged caps. Write their difference on the material annulus as $\delta(\theta,z)d\theta\,dz$, supported off its boundary, with total integral zero by the common root. With $\bar\delta$ its angle mean, set
$$
 W^\theta=-\int_0^\theta(\delta(\alpha,z)-\bar\delta(z))\,d\alpha,\quad
 W^z=-\int_{z_{\rm low}}^z\bar\delta(t)\,dt .
$$
The vector density $W$ is smooth periodic and identically zero on both boundary collars, including the upper one by the zero total. For the positive area density $\rho_s=\rho_0+s\delta$, integrate $W/\rho_s$ in auxiliary time $0\le s\le1$. Since $\operatorname{div}W=-\delta$, differentiating its pulled-back form gives zero. Its time-one diffeomorphism composed with the actual material map therefore restores the reference area form pointwise without altering either graph. All coefficients and their needed spatial derivatives are regular and continuous on the compact parameter domain at fixed finite $m$. At phase zero the form difference vanishes and the maps are the identity in initial physical labels. The physical field, after this marking, is continuous in its full spatial $C^2$ norm through the initial phase. No numerical quadrature root or truncated ODE trajectory serves as an exact metric assertion here.

## 4. Crossing the terminal negative-curvature integral on the true physical area root

At $\tau=1,a=1$ take $I=\{.66\le|Z|\le1.83\}$, two plateaux of total length $2.34$. Here $\chi=1$. The narrow derivative is bounded by $.082$, its second derivative by $.140$, and the wide profile is affine with slope $\pm1$. Thus $|H'|\le h_v=.082+.918v$, $|H''|\le.140(1-v)$. Before the small change of level,
$$
 L_v^2=1.7197+(3.19-1.7197)v\le l^2<2.352^2.
$$
The narrow scale squared is at least $1.96-2(.12015)=1.7197$, and the wide scale squared is $2(3.425-|Z|)\in[3.19,5.53]$. The mixed squared scale is their convex combination. The new sections satisfy, uniformly on $I$,
$$
 .93l-o(1)\le q\le1.08l+o(1),\qquad \max(U'',V'')<1.29 .
$$
Indeed at the old level $l^2/1.01-.0002\le G'^2+J'^2\le1.01l^2$. The minimum horizontal gradient factor is at least $\lambda^{-1}/\sqrt{1+.02(1.01)(2.352)^2}$, the maximum is at most $\lambda/\sqrt{1-.0201(1.01)(2.352)^2}$. With $l>1.31$ these give the two stated constants. The horizontal Hessian formulas of Section 2 yield the $1.29$ bound. At the new level the points move radially by $O(m^{-2})$; uniform continuity on a compact regular parameter range controls all horizontal derivatives in these estimates.

Let $I_m\subset I$ be the set where $\Phi''(mZ)=-1$. There
$$
 -\widehat H''\ge .82l-.140(1-v)-O(1/m),\qquad
 |\widehat H'|\le h_v+O(1/m).
$$
The horizontal Hessians are nonnegative, and $q\kappa_h=(U''V'^2+V''U'^2)/q^2$ is a weighted mean of them. Thus $U''V''\le \max(U'',V'')q\kappa_h$ including where $\kappa_h=0$. Inserting this in the true Gaussian curvature and slice density formulas, the density of $(-K)_+$ on $I_m$ is at least $\kappa_h d\ell\,dZ$ times
$$
 \frac{-\widehat H''-\max(U'',V'')\widehat H'^2/q^2}
      {q[1+(\widehat H'/q)^2]^{3/2}}
 \ \ge\
 \frac{\displaystyle .82-.140(1-v)/L_v-1.29h_v^2/(.93^2L_v^3)}
      {\displaystyle 1.08[1+(h_v/(.93L_v))^2]^{3/2}}-o(1).       \tag{8}
$$
All the errors tend to zero uniformly in $v$. Positivity of the numerator of the last expression, used to bound its denominator from above, follows from the next two estimates. For $0\le v\le.5$, $h_v\le.541$, $L_v>1.31$, so $h_v/(.93L_v)<.445$. The two subtractions in the numerator are $<.107$ and $<.196$. The resulting fraction exceeds $.36$. For $.5\le v\le1$, $h_v/L_v$ and $h_v^2/L_v^3$ are increasing, by taking logarithmic derivatives with $h_v'=.918$, $(L_v^2)'=1.4703$, $L_v^2\ge2.45485$. Hence $h_v/(.93L_v)<.603$, the last subtraction is at most $1.29/(.93^2\,3.19^{3/2})<.263$, and the first is $<.045$. This fraction exceeds $.295$. Taking the single finite $m$ sufficiently large gives a uniform lower bound $.292$ for (8).

Each complete spatial period contributes a fraction greater than $.49$ to $I_m$. Discarding at most two incomplete periods at the ends of each component of $I$ gives $|I_m|>.485(2.34)$ for all sufficiently large $m$. Every complete horizontal section still has total curvature $2\pi$. Ignoring any additional negative curvature outside these plateaux gives the explicit bound
$$
                 B(1,v,1)\ge2\pi(.292)|I_m|
                      >2\pi(.292)(.485)(2.34)>2.06                   \tag{9}
$$
on all $0\le v\le1$. Only finitely many uniform large-$m$ conditions were used. Fix the same integer above their maximum for all provisional surfaces and all material labels.

On the genuine area root $v(1,a)$ the integral $B$ is continuous in $a$, because its density in a finite regular fixed-domain atlas is continuous in the first and second derivatives, even at zero curvature. By (4) its initial value as a function of $a$ is below $1.34$, and by (9) its last value exceeds $2.06$. Therefore for an $a_*\in(0,1)$ it equals the original $B_0$ of (2)–(3). More generally every target in the indicated closed interval occurs. This uses no monotonicity of $B$. Take this one amplitude for the whole time path: at $\tau=0$ the prefactor in (5) makes the field exactly original. The area root and relative area marking apply throughout. The Gauss–Bonnet identity on a closed sphere gives $\int K_+\,dA=4\pi+B$, proving the second signed-curvature equality at the terminal phase.

The terminal obstruction (4) is removed by a genuine change of the embedded body. The locations of its positive and negative curvature in the marked material have not been matched. In particular equality of the two totals supplies no identity for the remaining trace-free metric rows. Choosing a scalar terminal amplitude by the intermediate value theorem also supplies no continuous all-time curvature-matching amplitude. The normal radius for the surfaces used in this proof was paid directly in Section 2.
