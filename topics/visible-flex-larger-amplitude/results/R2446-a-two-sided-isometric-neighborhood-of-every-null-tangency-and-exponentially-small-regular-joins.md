# R2446. A two-sided isometric neighborhood of every null tangency and exponentially small regular joins

**Collar with exact open pieces on both sides.** Let the immersion, parabolic material circle and nearby target of R2414 be real analytic, with rank one along the original circle and with some non-null tangent. Use smallness on fixed complex neighborhoods of a finite atlas. For every fixed positive integer $q$ there are a positive collar width, finitely many regular points $s_i$, and a single smooth immersion on the collar such that, writing $H=Y^*e-G$ in target Fermi coordinates,
$$
 H=0\quad\text{outside }\bigcup_i\{ |s-s_i|\le C|n|\},
 \qquad
 \|D^j H(s,n)\|\le C_j\exp(-c/|n|^q)\quad (0<|n|\ll1).
$$
In particular there are genuine two-sided open neighborhoods of **all old null tangencies** with exact metric, without a simplicity restriction. The physical surface can be made as close in any fixed finite norm as desired by restricting the input neighborhood. One may cut the perturbation off farther out. All estimates concern the smaller, uncut collar. The constants and width can depend on $q$. This result makes no analytic regularity assumption about the computed splines by implication.

### Analytic solves and the closed trace

In the frame of R2414, where $E\ne0$, substitute $L=(K_G+M^2)/E$ into
$$
 E_n=A^{-1}M_s+u(L-E),\qquad M_n=A^{-1} L_s-2uM,\qquad u=A_n/A .
$$
This is a first-order analytic Cauchy system solved for the two normal derivatives. Given analytic traces for $E,M$ on a regular segment, Cauchy–Kowalevski and integration of the compatible frame and position equations give a unique local analytic immersion once a point and oriented frame have been specified. The frame equations are those in R2414 in the tangential direction with the Fermi factors restored and $Y_n=W$, $T_n=MN$, $W_n=LN$, $N_n=-MT-LW$. Their mixed derivatives agree by the displayed system and Gauss. The same construction works from another analytic initial arc with its own Fermi coordinates, whether or not that arc is parabolic.

The original tangencies are isolated by analyticity, hence finite. Near each, take a transverse analytic initial curve on which the original tangential normal curvature is nonzero, possible by rank one. In its own target orthonormal frame use the original $E,M$ traces under material identification. This gives a true analytic immersion in a small disk across the given circle, close to the old immersion up to rigid motion. Read its second form back in the circle coordinates. It has rank one on the circle by $K_G=0$ there and closeness. Retain this trace near the tangency. Take disjoint disks small enough to reserve an independent regular interval for closing the periods.

Use the old rank-one entries in the identified frame elsewhere. Join the two traces on regular intervals lying inside the disks by interpolating $E,M$ and using $L=M^2/E$. On each transition interval in rescaled coordinate $0<x<1$ use the weight
$$
 \frac{e^{-1/x^q}}{e^{-1/x^q}+e^{-1/(1-x)^q}} .
$$
Now close all periods as in R2414. The six controls there can be taken analytic on the interior of one common regular interval and zero off it, with the same exponential flatness at its ends. In fact multiply polynomials by $\exp(-1/x^q-1/(1-x)^q)$ in that interval. These approximate the required compactly supported controls in the uniform norm by polynomial approximation after division, so six independent endpoint differentials persist. The implicit solution tends to zero at unchanged data. Develop the whole closed trace. A rigid motion of each disk makes its position and frame coincide along the retained arc by uniqueness of the frame equations.

### What happens at the finitely many regular joins

At any join put $x=0$ there and take the side with the analytic transition factor to be $x>0$. On $x\le0$ the trace has analytic continuation past zero. Call the corresponding continued analytic immersion $Y_b$. On $x>0$ the new data differ from the continued data by $O(\exp(-c/x^q))$ even on the complex disks of radius $\rho x$ about each sufficiently small positive $x$, for a sufficiently small fixed $\rho>0$. Indeed $\operatorname{Re}(z^{-q})\ge c/x^q$ on these disks, and the other exponential in the denominator remains bounded away from zero. The position and frame traces have the same estimate. Integrate their linear equations first on the real interval from zero with common initial values and then on the disk from its real center. Decreasing $c$ absorbs fixed factors.

For precision, the analytic Cauchy solutions on this side exist on $|s-s_i-x|<a x$, $|n|<a x$ for a common $a>0$, with difference from $Y_b$ at most $C\exp(-c'/x^q)$ there. To see the uniformity, rescale both independent variables by $x$ about the real center. The tangential first derivatives retain bounded analytic coefficients, and the zeroth-order terms gain a factor $x$. The denominator $E$ stays uniformly separated from zero in the initial data. The usual power-series majorant in Cauchy–Kowalevski therefore has common radii, since the analytic data are bounded on fixed rescaled disks and the rational right sides are bounded on a common neighborhood of those data and their rescaled first derivatives. One can include a bounded complex parameter multiplying the exponentially small initial difference **after** dividing that difference by $\exp(-c'/x^q)$ with $0<c'<c$. This is a uniformly small analytic perturbation for parameters in the unit disk. At parameter zero we have the continued solution. A Cauchy estimate in the parameter at the actual value $\exp(-c'/x^q)$ gives the claimed difference. For the normal frame and position ODEs use the same parameter with their initial traces. Spatial derivatives of order $j$ cost at most $C_j x^{-j}$ on smaller disks. Uniqueness on the real initial interval identifies all overlapping developments. Compact subsets away from joins use the ordinary fixed-size neighborhoods.

### One smooth position, with the remaining error confined to wedges

For $x>0$ take the just-developed solution $Y_a$ when $|n|\le a x/4$. For $|n|\ge a x/2$ use $Y_b$. In between use
$$
 Y=Y_b+\chi(n/(a x))(Y_a-Y_b)
$$
with a smooth cutoff one on $[-1/4,1/4]$ and zero outside $(-1/2,1/2)$. On $x\le0$ use $Y_b$. Shrink the common width so each such transition occurs inside the join chart and the two analytic solutions are available where called. These formulas agree with the exact solutions at the outer chart boundaries. Every differentiated difference from $Y_b$ on the shrinking part is bounded by a power of $1/x$ times $\exp(-c'/x^q)$. Thus the position extends smoothly at the vertex. Where a derivative of the cutoff can contribute, $x$ is comparable to $|n|$. The first form and all its derivatives satisfy the asserted bounds after decreasing the exponent constant. Elsewhere the position is exactly isometric. This also gives an angular support length $O(|n|)$ for the remaining errors on each parallel.

For nearby input, constants in these local estimates can be chosen uniformly by the same majorants. To see finite-norm closeness first restrict to tiny join neighborhoods, where the difference from the analytic continuation is uniformly small to the desired order. On their complement use ordinary analytic dependence and the period construction. At unchanged data all solutions agree with the old immersion. The cutoff outside the smaller collar can use a fixed width. The argument works uniformly for a compact parameter family near the same original data. It supplies neither a numerical width for the global problem nor a way of removing the remaining wedges for a fixed input.
