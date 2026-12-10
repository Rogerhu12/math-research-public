# R1585. Six short closed spheres with bounded unit-waist response in both resonant modes

**Proved on six separate physical inputs.** There are complete embedded mirror spheres with simultaneous regular modes 2 and 4, diameter $D<3.362$ and reach $>D/10$. Normalize each mode to unit relative change of azimuthal normal curvature at the waist. Over the *entire* meridian its azimuthal response is less than 1.029 and its mixed response less than 1.371, both in units of the local unperturbed azimuthal curvature. Each pair of pole conditions has an invertible two-control derivative. Modes 6 and 8 are nonresonant. One can retain the strict physical bounds and prescribe any finite collection of additional projective angular returns near their natural values, with the normalization below.

This addresses the lost normalization in the [two-line finite attempts](../notes/2026-12-10-polar-angle-coordinates.md) and uses the physical angular equation of [R1484](R1484-a-thick-analytic-sphere-with-three-regular-bending-modes.md). A pole line alone can be nearly regular while the field with fixed waist data becomes very large. The earlier [flat-end control](R1397-prescribed-angular-jacobi-lines-on-one-smooth-metric.md) prescribes projective lines, not this norm. The earlier simultaneous three-mode sphere is a different design. We only claim initial geometry and controlled linear modes on the six inputs, not integration of their resonant mixed product.

## One inverse-radius transfer including the pole

Use world height $z$, material angle $q$ and upper meridian $(r(z),z)$ starting at $(1,0)$ with $r_z=0$. Introduce $t$ by $dz=Lr^2\,dt$, $L>0$. Write $g=1/r$ here only for inverse radius and $Q=L^2r^3r_{zz}$. Then
$$
 g_{tt}+Qg=0,\quad g(0)=1,\quad g_t(0)=0,\qquad
 r_z=-g_t/L,\qquad V=\sqrt{1+(g_t/L)^2}.
$$
For $j\ge2$ let $h=h_j$ solve
$$
 h_{tt}+j^2Qh=0,\qquad h(0)=1,\quad h_t(0)=0.
$$
Then $a=r h/(j^2-1)$ solves $a_{zz}+(j^2-1)(r_{zz}/r)a=0$. In fact $(r^2 h_z)_z+j^2 r r_{zz} h=0$. The first field on $X=(r e_r,z)$ is
$$
 U_j=a\cos(jq)e_r-(a/j)\sin(jq)e_\theta+f\cos(jq)e_z,
 \qquad j^2f=-ra_z-(j^2-1)r_za .
$$
The last formula gives $f_z=-r_z a_z$. Substitution gives the zero derivative of all three Gram entries. Reflection across the waist extends $a$ evenly and $f$ oddly. Angular translation supplies the independent sine phase.

Use the inward meridional normal $(-e_r+r_z e_z)/V$ and the ordered orthonormal coordinate directions $(z,q)$, and put
$$
 \chi=g/V,\qquad \lambda=-Q\chi^2/L^2.
$$
The principal curvatures in these directions are $\chi\lambda,\chi$. In this frame the derivative of the second form in units of $\chi$ is exactly
$$
 \begin{pmatrix}
 -\lambda P_j\cos(jq)&Y_j\sin(jq)\\
 Y_j\sin(jq)&P_j\cos(jq)
 \end{pmatrix},
 \qquad P_j=V^2h_j,\qquad Y_j=Vg\,h_{j,t}/(jL).
$$
Indeed the normal derivative dotted with $X_z,X_q$ is minus the normal dotted with $U_{j,z},U_{j,q}$. Using this in $\delta(N\cdot X_{qq})$ gives $(j^2-1)Va\cos(jq)$, while $\delta(N\cdot X_{zq})$ gives $(j-1/j)V(a_z-r_za/r)\sin(jq)$. Divide by $r^2$ and $Vr$, respectively. The last entry follows from the first variation of the Gauss equation, also valid at $\lambda=0$. In particular $P_j(0)=1$ and $Y_j(0)=0$. The normalization does not divide by the meridian principal curvature.

**Sign correction (2026-12-10).** In the ordered frame with the first vector in the direction of increasing $z$ the mixed sign is positive as written here. In the mass-coordinate solver the first direction is reversed and its mixed variable has the opposite sign. Indeed the two terms in the mixed variation, after multiplying by $V/\sin(jq)$ in the sense of coefficient extraction, are
$
 (j-1/j)a_z-j r_z f_z \quad\hbox{and}\quad
 -(r_z/r)((j-1/j)a-j r_z f).
$
Their sum is $(j-1/j)V^2(a_z-r_z a/r)$. This corrects the two symmetric entries and the intermediate mixed derivative in the original text. All enclosures in the table use absolute values. The computed $Y_j$ itself, the two shooting equations, and the source and proof of the bounds are unchanged.

Take $Q=-B^2$ after $t=1$, $B>0$, and write $g_e=g(1)$, $d_e=g_t(1)$,
$$
 w=\exp(-B(t-1)),\quad
 G=(g_e+d_e/B+(g_e-d_e/B)w^2)/2,\quad
 T=(g_e+d_e/B-(g_e-d_e/B)w^2)/2.
$$
As $g_e>0$ and $g_e+d_e/B>0$, $G>0$ throughout. With $\widehat V=\sqrt{w^2+(BT/L)^2}$ we have
$$
 r=w/G,\quad z=z_e+\frac{L(1-w^2)}{2B g_eG},\quad g=G/w,\quad g_t=BT/w,\quad \chi=G/\widehat V .
$$
These identities are regular through $w=0$ for the physical surface: $r$ is odd with nonzero derivative there and $z$ is even analytic. The regular condition is $F_j=h_{j,t}(1)+jB h_j(1)=0$, giving $h_j=h_j(1)w^j$. The growing line produces a singular horizontal field. On the regular line $a=O(w^{j+1})$ and $f=O(w^j)$ with the corresponding analytic parity. Rotation into Cartesian coordinates adds horizontal orders $j\pm1$, so both horizontal components and the height are smooth at the pole. The normalized responses on the closed outer chart are
$$
 P_j=\widehat V^2 w^{j-2}h_j(1),\qquad
 Y_j=-B G\widehat V w^{j-2}h_j(1)/L .
$$
A bound on one of these quantities alone would not bound the full second form.

## Complete inputs and directed cover

Use [the four original sources and their receipts](../notes/2026-12-10-r1585-physical-polar-responses.md). Each specified original seed gives a center of integers divided by $10^{13}$. The first two entries are $L,B$. Start the list of $Q$ knots at entry 2 (zero based), append $-B^2$, and interpolate at $t=(i+x)/N$ by $Q_i+(Q_{i+1}-Q_i)(3x^2-2x^3)$, $0\le x\le1$. Reflect at zero. This has continuous first derivative on all joins. Only the two identified interior control entries may vary, each by at most $10^{-9}$. Their values are fixed by $F_2=F_4=0$. The center-finding iteration is not a root certificate.

For each of $j=1,2,4,6,8$ expand the solution and the two parameter derivatives in $x$. The local value and derivative are propagated into the next piece. The recurrence is
$$
 (n+1)(n+2)c_{n+2}=-(j/N)^2
 \sum_{i=0,2,3}(Q_{[i]} c_{n-i}+U_{[i]} h_{n-i}).
$$
Here $Q_{[i]}$ is the local polynomial coefficient, $U_{[i]}$ its derivative for a differentiated column and zero for the original column, and $h$ in the source is the original column. Negative indices vanish. Every calculated coefficient through 140 obeys $2^n|c_n|<10^{19}$. The direct comparison
$$
 4(j/N)^2\sum_i 2^i(|Q_{[i]}|+|U_{[i]}|)<140\cdot141
$$
proves this bound by induction on all higher coefficients. Thus the omitted value and local derivative are enclosed by radii $e=10^{19}/2^{140}$ and $142e$ on $[0,1]$. Derivatives passed back to the $t$ variable carry the factor $N$. These estimates apply to the center and to the full box.

For $F=(F_2,F_4)$ the interval Jacobian has determinant bounded away from zero by $10^{-7}$. With $H$ the inverse at the center, the same intervals verify $\|HF(\mathrm{center})\|_\infty<10^{-9}/8$ and $\|I-HDF\|_\infty<1/8$ throughout the box. The interval inverse in the source contains this fixed $H$. The map $x\mapsto x-HF(x)$ therefore contracts the closed box into itself. In each case both displayed endpoint enclosures for 6 and 8 exclude zero; more conservatively $F_6>52,F_8>150$. The printed values here refer to a derivative in $t$, not in physical $z$.

In each finite polynomial piece subdivide into 512 closed intervals and evaluate by interval Horner, adding the indicated tails. The script checks $g>1/4$, $h_2>0$ on this part, and $g_e+d_e/B>1/8$. The integral of $L/g^2$ over each whole subcell is enclosed by its width times the range. Its cumulative upper endpoint bounds the height on that subcell by monotonicity. The last chart uses 512 closed $w$ intervals with the explicit formulas above. The following are strict upper integers, all to be divided by 10000, including the column for the **square** of the diameter. Each floating choice of an upper integer is checked by a strict Arb comparison. $C$ is the largest absolute principal curvature. The angular-response columns are bounds on absolute value.

|word|N|controls|$D^2$|$C$|$P_2$|$P_4$|$Y_2$|$Y_4$|
|---|---|---|---|---|---|---|---|---|
|0|8|4,8|112963|25922|10134|10281|10290|12508|
|1|10|3,6|106446|28010|10158|10002|12058|13078|
|2|12|3,7|107165|27398|10260|10002|11514|13633|
|3|14|3,8|108054|28776|10090|10002|12323|11194|
|4|14|3,8|104155|28560|10255|10002|13054|13706|
|5|16|3,10|108506|29147|10078|10002|12959|11081|

Reflection and the half-turn give central symmetry. Thus $D^2=4\max(r^2+z^2)$ exactly. The table yields $D^2 C^2<100$ separately in each row. For the right generating curve in arclength let its unit tangent be $(p,v)$, $v>0$ away from the poles. At distance $\tau$ along the outer normal it becomes $(r+\tau v,z-\tau p)$. For $|\tau|<1/C$ its derivative is a positive multiple of $(p,v)$ and its radius stays positive in the interior since $v/r=\chi$. At fixed regular height the derivative of its radius in $\tau$ is $1/v>0$. The polar heights move strictly apart with increasing $\tau$. The parallels are therefore embedded and mutually disjoint, proving reach $\ge1/C$ by nearest-point normality.

## Finite independent pole adjustments, with the waist held fixed

Make additional smooth changes of $Q$ with compact support in $1<t<2$, returning to $-B^2$ after 2, retaining the metric on the unaltered core. The statement here concerns local *projective* endpoint errors at $t=2$, not the sizes of two independently assigned Cauchy entries for one harmonic. For any finite set of distinct integers $j\ge2$ including 2 and 4, consider the lines $[h_j(2):h_{j,t}(2)]$. Differentiating the Wronskian gives their local angular derivatives in the direction $U$ as
$$
 -\frac{j^2}{h_j(2)^2+h_{j,t}(2)^2}\int_1^2 U(t) h_j(t)^2\,dt .
$$
No denominator vanishes by uniqueness. In this common window every $h_j$ is a combination of $e^{jBt}$ and $e^{-jBt}$, not both coefficients zero. The squares are linearly independent even if one exponential coefficient vanishes: the nonconstant exponents of distinct squares are disjoint. Consequently the displayed functionals are independent on the space of smooth perturbations supported in any smaller open subinterval. Choosing a finite dual set and applying the ordinary inverse function theorem gives all nearby lines simultaneously, in particular with the two original regular lines kept fixed. The cap remains regular after the window: its positive leading coefficient persists and the same formulas now start at 2. Compact-interval dependence and the explicit last chart preserve the stated strict bounds for sufficiently small changes. No uniform claim over the number of controlled harmonics follows.

There also exist arbitrarily small such changes for which no other integer $j\ge2$ is regular. In the complete Fréchet space of smooth real functions supported on a fixed nondegenerate closed subinterval of $(1,2)$, take the common kernel of the two line differentials. The restriction of every other line differential there is nonzero by the preceding independence. Baire gives one direction in this kernel missing all the remaining kernels. Follow its scalar multiple and correct by the two fixed dual controls to retain the regular lines of 2 and 4. The correction is analytic with zero first derivative by analytic dependence of the finite ODE on its potential parameters. For each other $j$, the resulting regularity determinant is analytic and, if initially zero, has nonzero derivative. Avoiding the countable union of its discrete exceptional sets proves the assertion. This perturbation is an existence statement distinct from the six certified centers.

For example the homogeneous equation gives a necessary moment test even after such purging. For the positive $h_2$, $u=h_2^4$ satisfies $u_{tt}+16Qu=12h_2^2 h_{2,t}^2$. Pairing with $h_4$ and integrating from the waist to the pole gives
$$
 \int_0^\infty h_4 h_2^2 h_{2,t}^2\,dt=0.
$$
Both endpoint brackets vanish. In particular the fourth mode must sample both signs with this weight. The identity survives arbitrary changes of height scale $L$. It is not the quadratic nonlinear compatibility condition.

The finite target still requires a closed fixed-metric motion, an actual large registered displacement, unmarked change, all-time normal geometry and a common-input refinement. None follows from controlling the first derivatives alone.
