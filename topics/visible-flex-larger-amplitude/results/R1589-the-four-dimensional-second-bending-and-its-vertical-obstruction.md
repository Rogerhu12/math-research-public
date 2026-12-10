# R1589. Six thick spheres with the entire mixed second bending for frequencies two and four

The finite continuation below tests whether the paired modes can supply a long waist gap with regular poles. The exact obstruction is a selection test for any such motion starting tangent to the stated mixed space on a single input. It rules out using the six older roots for this purpose and gives fixed controls on which the full nonlinear equations can instead be posed. No limit across different reference surfaces is used.

**Proved.** On each of six new closed physical spheres the four-dimensional real first space from the regular mirror harmonics 2 and 4 extends through order two **for every linear combination**. The extension is a single homogeneous quadratic map on that space. The full fixed metric, initial normal tube greater than a tenth of the actual diameter, and this bending all refer to the same surface in each row. In particular one row has diameter below 3.652. The first fields are not Euclidean motions.

The six earlier [R1585](R1585-bounded-unit-waist-response-of-two-regular-bending-modes.md) spheres have a different property: no twice differentiable isometric departure whose first term is in this four-dimensional space with a nonzero second harmonic is possible, even after any positive rescaling of axial height. We prove both assertions below. They concern second jets, not an exclusion of continuous motions or a construction at finite macroscopic amplitude. The upper diameter bound does not certify displacement.

## What must vanish

Use the R1585 variables $dz=Lr^2\,dt$, $g=1/r$, $Q=L^2r^3r_{zz}$, with the dimensionless auxiliary time $t$ running from the mirror waist to the upper pole. Denote the regular normalized solutions by $h=h_2$ and $k=h_4$. Thus
$$
 g''=-Qg,\qquad h''=-4Qh,\qquad k''=-16Qk.
$$
Primes are $t$ derivatives and subscripts $z$ are true height derivatives. Each solution has value 1 and derivative zero at the waist. For this calculation use the amplitude convention
$$
 Y_j=(a\cos(jq),-(a/j)\sin(jq),f\cos(jq)),\qquad
 a=r h_j,\qquad j^2 f=-ra_z-(j^2-1)r_z a ,
$$
in the moving cylindrical frame. This is $j^2-1$ times the unit-response convention of R1585. Include both angular phases.

For $X+sY+s^2 Z$ put
$$
 P=-|Y_z|^2/2,\quad A=-|Y_q|^2/2,\quad B=-Y_z\cdot Y_q .
$$
These are the prescribed $zz,qq$ and **sum** of the mixed entries for $dX\cdot dZ$. The scalar range condition in angular order $j$ with a regular mirror line is
$$
 I_j=\int_0^{z_p}\big[h_{j,z}(A_z-2r_z A/r-jB)+j^2 h_j P\big]\,dz=0,
$$
where the cosine coefficients of $P,A$ and the sine coefficient of $B$ are used. For a translated phase take the same projection in the translated variable. In fact, by the equation for $h_j$ and one integration by parts, $I_j/j$ is exactly the scalar test of [R1485](R1485-a-global-second-order-bending-on-the-thick-sphere.md) with homogeneous tangential test amplitude $r h_j$. In particular the sign of the mixed term is negative. The test is sufficient in this mode. For completeness, writing the unknown coefficients of $Z$ as $(u\cos(jq),v\sin(jq),w\cos(jq))$ gives
$$
 u=A/r-jv,\qquad
 jw=rv_z+(j^2-1)r_zv-jr_z A/r-B,
$$
$$
 v_{zz}+(j^2-1)(r_{zz}/r)v=jP/r+jr_{zz}A/r^2+B_z/r .
$$
Subtract the solution equations after pairing with $r h_j$. At the waist the result fixes the derivative $v_z(0)$ of a pole-regular particular solution, exactly the compatibility above. If the regular homogeneous solution instead has nonzero waist derivative, its coefficient can be adjusted uniquely to make $v_z(0)=0$.

The tail of every input is analytic through the pole with nonzero polar curvature. Indeed $r=w/G$ and $z_p-z$ is an analytic function of $w^2$ with a strictly positive leading coefficient, where here $w$ is the R1585 exponential variable. A local analytic solution of the forced strain system exists: in graph coordinates $(x,y,F)$ write $U=Z_{\rm hor}+Z_3\nabla F$. Then $\operatorname{sym}\nabla U=S+Z_3\operatorname{Hess} F$ for the prescribed strain $S$. The planar compatibility equation is a scalar second order equation for $Z_3$ with definite cofactor principal matrix. Solve locally with analytic Cauchy data on a noncharacteristic line, then integrate the compatible planar strain. Project to the required mode and parity by rotations and reflection. This gives a true regular particular solution. The Wronskian endpoint terms vanish at the pole: $r h_j=O(r^{j+1}),\,v=O(r^{j-1})$, each height derivative loses at most two powers, and $h_jB$ tends to zero. For the integration by parts also $h_{j,z}A\to0$ since $A=O(r^2)$. At zero $B=0$ by parity. The interior joins have $C^1$ potential, hence $r$ and the horizontal modes are $C^3$, and $f_z=-r_z a_z$ gives $C^3$ first fields. The displayed transfer therefore gives a $C^2$ second field across each join. Reflection enforces the same lower cap. At mode zero the mixed mean vanishes by angular orthogonality and reflection of each individual input phase; use $u=A/r$, zero torsion and $w_z=P-r_zu_z$ with $w(0)=0$. The local pole solution differs there by at most the rigid gauges.

## The single vertical coefficient

For $Y=Y_2$ use $a=r h$, $4f=-ra_z-3r_z a$. Projection onto order 4 gives
$$
 P=-\tfrac14(\tfrac34+r_z^2)a_z^2,\quad
 A=\tfrac9{16}a^2+f^2,\quad B=\tfrac34aa_z+ff_z .
$$
Introduce $\rho=g'/g$, $d=g h'-g'h$, $U=g'h-g h'/4$. Thus
$$
 a_z=d/L,\quad f=U/(gL),\quad f_z=g'd/L^2,\quad
 U'=\tfrac34g'h'=\rho(U+d).
$$
Substitution separates $I_4=L^{-1}I^{(0)}+L^{-3}I^{(2)}$, where
$$
 I^{(0)}=\int_0^\infty
 \left[k'(-15hh'/8+3\rho h^2)-3k(h'-\rho h)^2\right]\,dt,
$$
$$
 I^{(2)}=\int_0^\infty
 \left[k'(4\rho U^2-2UU')-4k(U'-\rho U)^2\right]\,dt.
$$
Here the first expression uses the horizontal part of $Y$, the second its vertical part. All subsequent endpoint terms vanish by evenness at zero and exponential decay of $h,k,U$ on the last chart. Write $\rho'=-Q-\rho^2$. Integrating away the $\rho$ terms in the first expression and then $k'hh'$ gives
$$
 I^{(0)}=-\tfrac98\int k\{(h')^2+4Qh^2\}\,dt=0 .
$$
Indeed integrating $k(h^2)''$ twice gives precisely the last equality using $k''=-16Qk$.

Integrating the second expression in the same way gives $-4\int k\{(U')^2+3QU^2\}\,dt$. Now $U''=-(3/4)Q(gh'+4g'h)$ and $\int k(UU')'\,dt=-8\int k Q U^2\,dt$. Hence the entire scalar is
$$
 \boxed{\displaystyle L^3 I_4=\mathcal J=-8\int_0^\infty k Q
 (g'h-g h'/4)(g h'-g'h)\,dt .}
$$
The right side is independent of axial scale. This cancellation is needed for the new three-control search.

On the tail put $P_+=g(1)+g'(1)/B_*$, $P_-=g(1)-g'(1)/B_*$ where $Q=-B_*^2$ and $B_*>0$ is the tail parameter, not the mixed strain. With $w=e^{-B_*(t-1)}$, $g=G/w$ and $g'=B_*T/w$ use $G=(P_++P_-w^2)/2$, $T=(P_+-P_-w^2)/2$. Since $h=h(1)w^2$, $k=k(1)w^4$,
$$
 U=B_*h(1)w(T+G/2),\qquad d=-B_*h(1)w(2G+T).
$$
Their product uses $(T+G/2)(2G+T)=(9P_+^2-P_-^2w^4)/8$. Consequently
$$
 \mathcal J_{\rm tail}=-B_*^3 h(1)^2 k(1)
 \left(\tfrac32 P_+^2-\tfrac1{10}P_-^2\right).
$$
This is the exact contribution all the way to the pole. Away from the two linear zeros it defines a smooth extension of the residual, by appending the regular decaying values without imposing derivative matching. Only the simultaneous zero represents a physical second-order solution.

## Why this also solves the mixed condition

Use the rotation stress of [R1494](R1494-exact-rotation-stresses-and-reduced-mean-curvature-potential.md). For a genuine first field $E$, $dE=\Omega_E\times dX$. The density $\sigma_E$ has ambient rows $\partial_q\Omega_E,-\partial_z\Omega_E$ in positive coordinates $(z,q)$. Using the inward normal, these are the rows of the cofactor of the variation of the coordinate second form divided by $|X_z\times X_q|$. This follows by differentiating $dE$ and cancelling the rotation of the normal. For $E=Y_j$ the entries are
$$
 (\sigma_E^{zz},\sigma_E^{zq},\sigma_E^{qq})
 =(j^2-1)(h_j\cos(jq),-h_{j,z}\sin(jq)/j,
       (r_{zz}/r)h_j\cos(jq)).
$$
This uses the **increasing** height frame, with the positive mixed sign in the corrected R1585 second-form formula. Contracting with the tensor $(P,B/2;B/2,A)$ on the upper half gives $\pi(j^2-1)I_j/j^2$ by the integration by parts above. The other half contributes equally. The same identity holds in each translated angular phase.

For three such fields the form
$$
 T(E,F,G)=\int\sigma_E^{ij}\,\partial_iF\cdot\partial_jG
$$
is fully symmetric. Symmetry in $F,G$ follows from that of the density. In differential form notation it is $\int dF\cdot\wedge(\Omega_G\times d\Omega_E)$, meaning the wedge of the one-forms and a dot product of their vector coefficients. The difference upon exchanging $E,G$ is the integral of $dF\cdot\wedge d(\Omega_G\times\Omega_E)$, which vanishes on a closed surface by Stokes. Here the first fields have the requisite derivatives globally; the identity also follows by applying Stokes on the two caps and cancelling their boundary terms.

The order-four test of a pure second harmonic vanishes for every phase when $\mathcal J=0$. Indeed the complementary sine test vanishes by reflection, and translation gives all phases. Polarizing in the two frequency-two fields and permuting the three entries of $T$ gives both order-two tests of the mixed source. The remaining nonzero orders 6 and 8 are nonresonant by the directed tests below. Thus one may solve once for each coefficient of the quadratic source and superpose the results. This proves the asserted four-real-variable quadratic extension. Conversely, when $\mathcal J\ne0$ the order-four test sees only the square of the second harmonic; the mixed forcing has orders 2 and 6, and the fourth harmonic squared gives 0 and 8. Thus no choice of the fourth phase or amplitude removes the obstruction to a nonzero second harmonic. This necessary part applies even to an unsymmetrized second field by the global stress identity, since $\int\sigma_E^{ij} X_i\cdot Z_j=0$ by the divergence of the ambient rows. Adding a first-order rigid motion changes nothing by undoing it with a smooth ambient rigid path.

## Directed physical inputs and verification of the functional

All computations in this section are covered by [the numerical inputs and outputs](../notes/2026-12-10-r1589-coupled-physical-budgets.md). On the **unchanged** original six R1585 control boxes, the lower and upper integers for $10^4\mathcal J$ are:

|R1585 word|lower|upper|
|---|---|---|
|0|332|336|
|1|309|313|
|2|304|308|
|3|340|344|
|4|285|289|
|5|320|324|

The sign result is independent of any new fit. For the **new** inputs select exactly the three control indices and the corrected potential center of the three-control verifier. It reads the original physical output of run 48539829364 and uses each selected coefficient rounded to denominator $10^{14}$. The scalar $L$ and the tail parameter are entries 0 and 1. The other entries are the initial knots as in R1585 with the same continuous cubic interpolation and appended negative tail value. Allow the three displayed zero-based controls to vary by $10^{-9}$ apiece. No one of the old control boxes is used as a proved bound on these new shapes.

|word|seed|N|controls|$D^2$|$C$|$P_2$|$P_4$|$Y_2$|$Y_4$|
|---|---|---|---|---|---|---|---|---|---|
|0|2|16|4,7,14|193947|21962|10141|27612|8866|26491|
|1|1|14|3,4,13|136405|26387|10604|40482|11585|37560|
|2|2|16|3,4,14|197619|22067|10132|31724|8953|29034|
|3|3|20|5,8,19|229323|20388|10039|34307|8624|27846|
|4|2|18|5,7,15|193669|21952|10165|24035|9461|23939|
|5|1|18|3,5,16|133305|26322|10673|37098|11835|35491|

Divide each of the last six columns by 10000 to get strict upper bounds. $P_j,Y_j$ use R1585 unit waist normalization in this table only. The maximum curvature $C$ satisfies $C^2D^2<100$ separately in each row. As in R1585, the 1024 closed subcells on each polynomial piece and 1024 on the last exponential chart cover $g>0$, positive growth coefficient, the whole physical diameter and the curvatures. Nested normal parallels give reach $\ge 1/C$ for each of these closed initial surfaces.

Here are the additional verification details. For the old test and the new boxes the transfer and its parameter columns through Taylor degree 140 have the same checked tail estimates as R1585 with the actual $N$ of the individual run. The direct polynomial convolution for the moment represents a function by a finite polynomial and an absolute remainder bound. For $(p,e)$ and $(q,f)$ on the unit interval the product remainder is at most $\|p\|_1 f+\|q\|_1 e+ef$, with coefficient one-norms. Coefficient radii are retained by ball arithmetic. Integrate each polynomial coefficient of degree $j$ with weight $1/(j+1)$, add the remainder bound and divide by $N$. Append the displayed analytic tail. Parameter columns use exactly the product rule both on the intervals and on the continuation term. This also explains why it is legitimate to differentiate the off-root extension, rather than requiring the as yet unproved regular line on an open box.

For $F=(h'(1)+2B_*h(1),k'(1)+4B_*k(1),\mathcal J)$ use the three-control Jacobian. The cyclic adjugate calculation encloses its inverse at the center, with absolute determinant above $10^{-9}$ on the whole box. For this fixed center inverse $H$ the direct checks are
$$
 \|HF(\text{center})\|_\infty<10^{-9}/4,\qquad
 \|I-HDF\|_\infty<1/2 .
$$
Thus $x-HF(x)$ maps the box into itself and contracts. Each root is unique within its own box. The same transfer excludes orders 6 and 8 by direct absolute separation of both regularity determinants above $10^{-6}$. This supplies every range assumption in the preceding argument.

On any one of the six new spheres the resulting true polynomial embeddings are spatially $C^2$ and have full Gram errors of order three in amplitude, uniformly over bounded first coefficients. Small amplitudes preserve the strict tube by compact stability on a slightly smaller closed normal bundle. This does not imply fixed-positive-amplitude refinement, a large displacement or an exact finite family. Those requirements remain open.
