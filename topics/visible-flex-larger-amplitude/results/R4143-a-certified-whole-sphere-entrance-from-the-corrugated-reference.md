# R4143. Pricing the independent entrance on all labels

Use the fixed material field of R4087, taking as exact quintic coefficients the six columns of `C` from [the extraction](https://github.com/Rogerhu12/math-research-public/actions/runs/49251127646). Thus this particular fixed initial map uses binary64 controls on the exact R4047 knot partitions. The knots of the slow radial splines are the stored binary64 vector, with the R3844 conventions. No identification with a real-arithmetic interpolant of the samples is needed.

On the whole entrance $1\ge a\ge0$ of R4087, with its common difference averaging of radius $5\cdot10^{-13}$, the maximum relative metric error against the new initial metric is below **$.007927$ ppb**, with principal curvatures in absolute value below $3.0238$. This is an entrance only. The final position includes a compensating slow field which any continuation must match. No comparison is asserted with motions having a different initial surface.

The [saved controls](https://github.com/Rogerhu12/math-research-public/actions/runs/49251127646/artifacts/16734361713) give, through second order,
$$
 |h|,|dh|,|D^2h|<4.676\cdot10^{-10},\ 6.179\cdot10^{-6},\ .21211,
 \qquad
 |V|,|DV|,|D^2V|<3.149\cdot10^{-12},\ 1.189\cdot10^{-9},\ .00003460 .
$$
These are the R4047 derivative hulls with both slow contributions included. Use the exact initial B carrier before adding pressure for the local calculations, as in R4043 at time zero. Its native column is 26, the spectral columns are 0 and 17. Pressure is restored below.

### Signed difference at frozen phase

Write $Y$ for the R3524 initial pressure carrier, $T=dY,H=D^2Y,K=\mathrm{II}_Y$. Work first with the R3995 proxy on this carrier,
$$
 U=T+Ndh+Z,\qquad Z=-T\,DV-H[V,\cdot]+h\,dN .
$$
For $\operatorname{sym}(M)=(M+M^t)/2$ set
$$
 \mathcal L(V,h)=-2\operatorname{sym}\big(T^tT\,DV+T^t H[V,\cdot]\big)-2hK,
 \qquad P=\mathcal L(V,h)+dh^tdh .
$$
Then $U^tU-g_Y=P+Z^tZ+2\operatorname{sym}((Ndh)^t Z)$, with only $-H[V,\cdot]$ contributing to $N^tZ$. Compute the difference $\Delta P=P(a)-P(1)$ on the original B initial map first. A fast coefficient is differentiated with $d\theta=n_0\,d\varphi_0$ before freezing the angle.

At a grid point let $d h_1=c\cos\theta+s\sin\theta$, $D=dh_b$, $S=dh_s$, and $[d,e]=\operatorname{sym}(d^t e)$. The part independent of angle is
$$
 (1-a^2)\{\mathcal L(V_b,h_b)+2[D,S]-(c^tc+s^ts)/2\}
 +(1-a^2)^2 D^tD .
$$
At frequency one take $a-1$ times the coefficient pair of $\mathcal L(V_1,h_1)+2[S,dh_1]$, plus $a(1-a^2)$ times that of $2[D,dh_1]$. At frequency two take $a^2-1$ times the pair of $\mathcal L(V_2,0)+(dh_1)^tdh_1$. These formulas follow by expansion. Sum separate norms for the two constant terms and separate hypotenuses for the three coefficient pairs, each coefficient measured in the B metric and all scalar multipliers bounded by one. This gives the nodal bound $b$ for every $a$ and phase.

### From nodes to rectangles

Split each coordinate at every native and static knot, both spline partitions and each break of the gates. Use $p=5$ equal subintervals per rectangle in each variable. Use the four closest consecutive nodes for cubic interpolation, retaining the first or last four at an end. The absolute row sum is below $1.64$. In the interior use R3227. On the first interval the only negative weight has absolute value $s(1-s)(3-s)/2$ for $0\le s\le1$, and the last follows by reflection. The fourth derivative error in units of the fourth derivative divided by $4!$ is at most the fourth power of the subinterval width since
$$
 s(s-1)(s-2)(s-3)=(s^2-3s+1)^2-1
$$
on the span from zero to three.

For either coordinate write $[f]$ for the five bounds on $|\partial^j f|/j!$, with tensor norms and truncated convolution as product. In nanounits write $h,V$ for the sum of the amplitude bounds on the bridge and fast components, with $d=dh,v=DV$ the corresponding sums on physical differentials. The slow common $h_s$ is excluded from these four sums. For example a fast coefficient $A$ in harmonic $l$ with its gate contributes
$$
 [dA]+l n_0[A][d\varphi_0]
$$
to its differential bound. Write $T,H,K$ now for the B carrier. With $N_0=1$ the normal jet bounds for $j>0$ may be taken as
$$
 N_j=\frac{\sum_{i=1}^j [T]_iN_{j-i}}{.22}
       +\frac12\sum_{i=1}^{j-1}N_iN_{j-i},\qquad [K]=N[H].
$$
Indeed differentiate $T^tN=0$ and $N^tN=1$ and use the lower stretch $.22$. For subinterval width $w$ charge
$$
 e=w^4\left(2([T]^2[v]+[T][H][V]+[K][h])
       +10^{-9}[d](2[dh_s]+[d])\right)_4 .
$$
The coefficient difference of every quadratic product has magnitude at most one because the two scalar fractions are each in $[0,1]$. This proves the formula at fixed $a,\theta$ including the square. Apply the two interpolation operators in either order. Their joint error is bounded by $e_*=\max(e_x,e_q)+1.64\min(e_x,e_q)$ by telescoping.

Let $\ell$ be three times the diagonal of a subinterval pair and $m=\max(.22,\min_{\rm nodes}\sigma_{\min}(T)-6\ell-10^{-6})$. The B tangent is $6$-Lipschitz by R4043. A B-unit direction at any interior point therefore has Euclidean norm at most $1/m$ and B length at most $1+6\ell/m$ at each contributing node. The upper price for $\Delta P$ is consequently
$$
 1.64^2(1+6\ell/m+10^{-6})^2\max b+(1.0001 e_*+.000020)/m^2
$$
with arithmetic allowances below. The free parameters $(a,\theta)$ can be chosen after this estimate.

### Restoring the physical metric

For values of the same bounds in order zero add the following ppb amounts before division by $m^2$:
$$
 2(4.21\cdot10^{-6}v+.00133 V+.000469h),\quad
 10^{-9}\big(2z^2+32(|dh_s|+d)V\big),\quad
 z=3v+8V+10(h+1).
$$
The first comes from R4051's changes in $T^tT,T^tH,K$ on passing to the pressure carrier. The second pays the two omitted squares and cross terms on that carrier using $|h_s|<1$ in nanounits. The proxy at $a=1$ dominates $g_B/1.00002$: the pressure differential changes by less than $7\cdot10^{-7}$, $Z$ has norm below $1.6\cdot10^{-7}$ by R4087, and $Ndh$ is normal. Apply the factor $1.00002$ to the sum and add R4087's $.00028$ ppb realization cost.

### Signed test on the same rectangles

Take $k=3.0238$. For either sign of the B test $kg_B\pm K_B$ use tensor **linear** interpolation on the subintervals. Pay in each direction
$$
 c=w^2([K]+k[T]^2)_2/4.
$$
The second derivative costs twice the jet and the one-dimensional interpolation factor is $1/8$. Positivity of the weights gives the sum of these two losses. For $b_*$ the least signed eigenvalue at the nodes we have, before adding $D^2h$,
$$
 kU^tU\pm K \ \succeq\
 \max\big(.00012098-3.1\cdot10^{-6},\ b_*-.000486-1.0001(c_x+c_q)\big) I
$$
where the left-hand $K$ is now the pressure second form. Indeed its change is below $.000469$ by R4051 and the Gram loss costs at most $6k(7\cdot10^{-7}+1.6\cdot10^{-7})$. Alternatively use R3524's $.00015436$ margin on its affected strips and R3442's $.00012099$ on all other strips before charging $6k(1.6\cdot10^{-7})$ only. In each case drop the positive square of the whole change of tangent.

From this estimate subtract the three R4047 Hessian bounds for common height, bridge and wave. In the nodal alternative one can instead use R4051's rank-one test. With its $F,D,S,P,Q$ for the fast term, use $z=n_0\sqrt F\,d\varphi_0$ and the scalar loss $S+QF+\min(2PD,2D^2/F)$ at full strength. This covers every $a\in[0,1]$. Use the box hull for $z$ and largest scalar loss over all intersecting quintic rectangles. For each spectral sign take the least eigenvalue after subtracting $zz^t$ at every corner of that box and every node, and subtract the largest scalar loss. The same interpolation charge applies since the corner is held fixed. In this alternative charge only the two slow Hessians separately. In the report the fast bound is added back to this alternative before the common subtraction. A sufficient reserve is
$$
 \min(.00242,.000020+38\,|dh|_{\rm loc})
$$
using a local upper bound in the original units. Indeed each disk containing this sample has slopes at most $|dh|_{\rm loc}+9r$. Use $\eta\le7.1\cdot10^{-7}+4.57|dh|_{\rm loc}$ in R4087 alongside its original uniform bound. This proves the indicated alternative.

### Bounds and arithmetic

Use R4047's extraction with exact rational de Boor rows also on the saved nonuniform knots. Forward differences through total order five take the same allowance times $2^j$, followed by the exact degree factors and reciprocal powers of each width. In each coordinate the last three gate bounds, before dividing by powers of the transition width, are $60.01,360.01,720.01$ for orders three through five by differentiating the quintic. Use one-sided formulas at the breaks. Take the largest bound on all pieces intersecting a rectangle enlarged by $10^{-12}$ and enlarge the widths used for interpolation by $10^{-12}$ before subdivision. Breaks are interpreted in exact increasing order, allowing repetitions. The sorted entries differ from the computed sorted entries by less than $10^{-14}$. In particular adjacent indistinguishable breaks can be kept as zero-width numerical cells, or the node shared when rounded endpoints agree. The same overlap and width margins still cover the exact spans.

Use R4055's B rows but differentiate on their original native and static cells. For $T$ use the two tangents, for $H$ use the radial derivative of the first and the angular derivatives of both, counting the mixed entry twice in the squared sum. Angular differentiation multiplies by the integer mode. Bound each entry by its coefficient sum, combine Euclideanly, and add the layers. For the spectral term use the Chebyshev recurrence on the whole radial interval as in R4043. Through degree five in differentiation the unnormalized derivative error is below
$$
 2\cdot10^{-11}\,9000^i58^j
$$
for $i$ radial and $j$ angular differentiations. Indeed the recurrence has norm at most $2(119)^2/3.2<9000$ on the absolute coefficient sum, and fewer than $10^5$ binary64 roundings per term with combined mass below $.15$ including both controls. For $H$ differentiated angularly the largest extra factor is $9000$. Nonnegative norms, products, scaled widths and coefficient sums incur less than $10^{-8}$ relative error as in R4043. The native and static powers are nonnegative in absolute value and their original widths exceed $10^{-8}$, so even five divisions on the $2^{-142}$ additive export floors cost under $10^4$ per fifth derivative before step scaling. With at most five layers, 184 angles, six powers and degree factors bounded by 120, the fourth-order error from floors in the Hessian jet is at most $10^4$ before step scaling. For radial steps below $.0016$ its contribution to the height product is below $10^{-7}$ with $h<.20$. Lower orders carry another factor of $10^{-8}$ for each missing radial derivative.

At nodes calculate trigonometric factors and the B-spline values and first derivatives in Arb before conversion. For each active row of degree $k$, the normalized convolution uses nonnegative weights summing to one, with absolute derivative sum at most $2k/.002$. Its two sparse products have at most six terms each. On a component with control bound $c$, use $10^{-13}(c+10^{-14})$ for the value and 5000 times this for a first derivative. These are the allowances before gate multiplication and differentiation. Indeed numerical endpoint and width errors of the gate are below $10^{-15}$, and on either transition the normalized quintic has first and second derivative bounds $1.876,5.775$. After the gate use $3\cdot10^{-12}c,2\cdot10^{-8}c$ respectively with $c$ enlarged by $10^{-14}$. The displayed coefficient bounds for phase, first height, first shift and second shift are $2.402,4.06\cdot10^{-6},2.05\cdot10^{-5},6.5\cdot10^{-12}$, combining the vector components in quadrature. In particular the absolute error on the phase gradient is below $10^{-8}$. For displacements of evaluation nodes by $10^{-14}$ one can use the next derivative. The ungated phase gradient and Hessian are bounded by $1.974,79$. For the other components the ungated first and second derivative bounds are $.001,.08$ and for the slow fields use $77,40000$ in nanounits. For the tiny second shift coefficients specifically, use $3\cdot10^{-10},5\cdot10^{-8}$ before gating and scaling.

For the B map use the coefficient and angular bounds above with R4055’s native convention. The six tangent entries and nine Hessian entries have combined arithmetic error below $10^{-9}$ and $3\cdot10^{-8}$ respectively. For the native and static parts there are fewer than $10^4$ operations per term, on angular and local power sums bounded by the reported combined masses. A rounded cell endpoint shifts the local argument in material units by less than $10^{-14}$, so its jet displacement costs below $6\cdot10^{-14},3\cdot10^{-11}$. For the spectral derivative use the recurrence with factor $9000$ applied only to the input error, which is below $3\cdot10^{-15}$ in coefficient sum. The nonnegative propagation of individual modes through a first derivative and fewer than $500$ operations on each path give another $500\cdot2^{-53}\cdot9000\cdot.15$. In evaluation a Clenshaw recurrence of length $120$ on $[-1,1]$ has intermediate magnitudes bounded by 120 times its absolute coefficient sum, by the Chebyshev polynomials of the second kind. Local recurrence errors propagate with weight at most one, so even charging $10^6$ unit roundoffs on the value and derivative masses suffices. The final angular sums have length at most 184. At the nodes the normal error is consequently below $5\cdot10^{-9}$ by projection with stretch $.22$, the second form error below $6\cdot10^{-8}$. 

For clarity, after scaling to nanounits the sum of the fast bounds on $h,V,dh,DV$ is componentwise below $.177,.000038,6102,1.126$ and those on the bridge below $.015,.00312,.479,.064$. Also $|dh_s|<77$. The nodal error in the differentiated first shift from phase gradient error alone is at most $(10^9/23000)(2.05\cdot10^{-5})10^{-8}$, that for the second at most $2\cdot10^9(6.5\cdot10^{-12})10^{-8}$. The analogous cost for $dh_1$ is below $.000041$. With the preceding spline and gate allowances, including the node displacement, one can use total errors
$$
 10^{-9},\quad 10^{-10},\quad .0001,\quad 3\cdot10^{-8}
$$
on the four sums in order, and $10^{-8}$ on $dh_s$. In the linear terms of the nodal bound these cost less than
$$
 2(2.38^2\,3\cdot10^{-8}+2.38\cdot 6\,10^{-10}+6\,10^{-9}).
$$
The carrier errors cost less than $10^{-7}$ using the displayed field bounds, and the differentiated square costs less than $10^{-7}$ even summing the bounds for all harmonics. The use of the metric at the computed point rather than the exact one is covered by the $10^{-6}$ stretch allowances. In the two-dimensional norm evaluation $\det g_B>.22^4$, $E=(g_B)_{11}>.22^2$, and the rounding error in $EG-F^2$ is below $10^{-13}$. The divisions used to transform a matrix $(a,b;b,d)$ have entries $a/E,(b-Fa/E)/\sqrt{\det g_B},(Ed-2Fb+F^2a/E)/\det g_B$. For a matrix of measured relative norm $t$ its entries have magnitudes at most $Et,\sqrt{EG}t,Gt$, respectively. Thus the conversion and eigenvalue formulas cost less than $10^{-8}$ in relative norm units for these nodal sums below $.002$, with the matrix assembly roundoff below $10^{-10}$ in coordinate units by fewer than $10^3$ operations on absolute term sums below $100$. In all, $4\cdot10^{-6}$ in coordinate units before multiplication by $1.64^2$ and the transport factor below $1.259$ fits the $.000020$ allowance, including the export floors above. The signed test has more than $10^{-6}$ spare in $.000486$ even after charging $6\cdot10^{-8}$ on the second form, $2\cdot 3.0238\cdot2.38\cdot10^{-9}$ on the metric term, and $10^{-9}$ on the corner eigenvalue formulas.

Over $1851$ radial and $523$ angular rectangles the smallest signed surplus after subtracting the applicable reserve exceeds $.00009728$, and the largest total price is below $.007926682$ ppb before final upward rounding. Off the support both unaveraged fields are stationary throughout. R4087 compares disks also across the support boundary, so this covers the realized surface.

SHA-256 of the control state and report

    c200099b64b70f2094568d60bc90ee07ed93d0a2a5662454ee13bdd3b9fec4c8
    ef500c9a94163f106342803187c6a75a5f760cfacc6498c88c8926fb676bca90
