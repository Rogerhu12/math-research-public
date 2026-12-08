# A weak circular seat constrains the subsequent positive curvature in any thick realization

Let a $C^2$ embedded sphere with normal reach $r>0$ realize the given smooth radial metric $dl^2+J(l)^2ds^2$ on a material collar and cap. The periodic waist angle $s$ is measured in its actual arclength, $J(0)=1$, and the fixed physical cylinder has $J'(0)=0$. On a material arc $I$ of length $L$ its plane cross section has mean signed curvature $k_0$. Choose the unit normal consistently. Write $k,m,n$ for the circumference, mixed, and meridian entries of the second fundamental form in the orthonormal frame $J^{-1}\partial_s,\partial_l$. The intrinsic Gaussian curvature is $K=-J''/J$ for $J>0$.

The Codazzi equation is exactly $(Jk)_l=m_s+J'n$. For $C^2$ realizations it holds distributionally by the weak Gauss–Weingarten equations. Integration over a rectangle is valid by smoothing its characteristic function and using continuity of $k,m,n$. At any latitude where $K(l)>0$, the continuous shape operator is definite and has the same sign on the connected orbit. Since its two eigenvalues are bounded by $1/r$ in absolute value and their product is $K$, we have $|k|\ge rK$ there. At every earlier latitude, including saddle regions, diagonalization gives
$$
 |m|\le \frac{1/r-rK}{2},\qquad |n|\le1/r .
$$
Indeed the maximum eigenvalue separation for fixed product $K$ and both eigenvalues in $[-1/r,1/r]$ is $1/r-rK$. Integrate Codazzi first over $I$ and then over $[0,l]$. The two endpoint mixed terms, the meridian term, and the initial circumference normal curvature give
$$
 r^2\left[J(l)K(l)+\frac1L\int_0^l K\,dt\right]
 \le r|k_0|+\frac lL+\int_0^l|J'|\,dt.                 \tag{1}
$$
The curvature on the preceding interval can have either sign. For the entire periodic orbit the endpoint terms cancel. For a convex plane waist of perimeter $P$ this gives the separate condition
$$
 r^2 J(l)K(l)\le 2\pi r/P+\int_0^l|J'|\,dt.           \tag{2}
$$
When $K>0$ on the entire interval from the cylinder, choose the sign of $k_0$ positive. Then $n>0$ and $J'\le0$, so the total variation term in the original upper estimate can be dropped altogether. For the actual weak arc one may take $|k_0|=1/300$, $L=6.20$, with the same waist arclength as in $J(0)=1$. At fixed $l$ either displayed inequality is a quadratic upper restriction on $r$ if its quadratic coefficient is positive.

In the conformal disk variable $s_0=|q|^2$, write the metric $e^{h(s_0)}|dq|^2$ and $\sigma=2\pi/P$. Starting at $s_0=1$, the integrands are $J=\sigma\sqrt{s_0}e^{h/2}$, $|dl/ds_0|=e^{h/2}/(2\sqrt{s_0})$, and $|dJ/ds_0|=\sigma |1+s_0 h'| e^{h/2}/(2\sqrt{s_0})$. Thus (1)–(2) require only one-dimensional directed integration on the chosen fixed metric. Any strictly violated instance obstructs its exact realization at the stated radius with this registered waist. A positive sampling result alone does not construct an embedding or quantify a nonzero tolerance.
