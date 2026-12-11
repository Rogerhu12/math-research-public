# An explicit moving polar disk with all three metric errors below one part per million

**Status: proved for one fixed binary-defined material disk over its entire time interval.** Use the high Cartesian return of R1872 at the finite representative $d_0=2.9430145053315812\,10^{-6}$ and $b=.004$. There is an explicit center correction giving a strong $C^2$ path $P_t$ of embedded disks. In the normalized polar basis $(\partial_y,y^{-1}\partial_q)$ let $(E_t,f_t,G_t)$ be the Gram components of this one position. Everywhere in the closed material disk and for every $0\le t\le1$,
$$
 {|E_t-E_0|\over E_0}<2.904\,10^{-8},\qquad
 {|f_t-f_0|\over\sqrt{E_0G_0}}<4.862\,10^{-7},\qquad
 {|G_t-G_0|\over G_0}<2.274\,10^{-7}.
$$
All angular limits are included at the polar center. The horizontal projection has symmetric differential greater than $.370I$ on the material Cartesian unit disk. At the outer rim every position, first and second derivative of the uncorrected position polynomial is retained. This gives a single explicit approximate common-metric cap for attaching an annulus. R1958 proves reach for the exact balanced elliptic cap at $d^*$; the finite cap here has its own initial metric.

## Fixed material field and exact polar correction

Assign the 25 by 145 by 257 stored three-component position values as exact binary numbers to the ideal tensor nodes. The time and normalized radial nodes are $(1-\cos(\pi j/n))/2$, with $n=24,144$ respectively. The angular nodes are $2\pi j/257$. Let $P$ be their polynomial interpolant in time and radius and their periodic real trigonometric interpolant of order 128 in angle. All stored positions on the center row are exactly the same for all angles at each time. Denote the center by $P_0(t)$. Set $B=(P-P_0)/y$, of radial degree at most 143, extended by its derivative value at zero. Let $\Pi_1$ project onto $\cos q,\sin q$ and $\Pi_{02}$ onto $1,\cos2q,\sin2q$. Put
$$
 c_1=(\Pi_1-I)B(0),\quad c_2=(\Pi_{02}-I)B_y(0),\qquad
 \chi(y)=(1-y)^{128}(1+128y+128\cdot129y^2/2).
$$
The required map is $\widehat P=P+\chi(y)(yc_1+y^2c_2)$. In particular $\chi=1+O(y^3)$ at zero. Its terms through degree two are precisely the restrictions of a Cartesian quadratic polynomial in $(y\cos q,y\sin q)$. Higher terms $y^j a(q)$, $j\ge3$, have both Cartesian second derivatives tending to zero. The construction is polynomial in time in the strong $C^2$ topology. At $y=1$ the correction and all derivatives through order two vanish. Stored floating boundary derivatives in R1872 are numerical evaluations of the position field.

## Directed reconstruction and full-domain estimates

The actual material derivatives $U=\widehat P_y$ and $V=\widehat P_q/y$ are
$$
 U=B+yB_y+(\chi+y\chi')c_1+(2y\chi+y^2\chi')c_2,\qquad
 V=B_q+\chi(c_{1q}+yc_{2q}).
$$
They have degrees at most $143,128,24$ in $y,q,t$. All three Gram differences therefore have degrees at most $(286,256,48)$, with the middle degree trigonometric. The grid has 577 radial Lobatto nodes, 1,024 periodic angular nodes, and 97 temporal Lobatto nodes. Six contiguous ranges of 17 time nodes, with common endpoints, cover this one grid.

For an algebraic polynomial on an interval write its variable as a cosine. At the angle attaining the absolute maximum the first angular derivative vanishes, including a cosine endpoint. The second derivative has norm at most $n^2$ times the sup norm by Bernstein's inequality for trigonometric polynomials. At the nearest of $N+1$ Lobatto nodes Taylor's theorem gives the norm factor $(1-\pi^2n^2/(8N^2))^{-1}$. For $M$ equally spaced periodic nodes the factor becomes $(1-\pi^2n^2/(2M^2))^{-1}$. Applying the three factors successively gives a total gain less than $3.004761$ on each Gram difference. The supremum uses the union of all six time ranges before the time gain is applied.

The supplied producer uses 180-bit Arb to build the real barycentric value and derivative rows and the odd Fourier cardinal rows and derivatives. It handles exact coincidences separately. It computes the nonzero $B_i$ with extended binary precision from $(P_i-P_0)/y_i$. The center value of $B$ is the endpoint differentiation row applied to $P_i-P_0$. The derivative $B_y(0)$ is that same row applied to $B_i-B(0)$. The largest component errors allowed for these center quantities are $1.104\,10^{-14}$ and $3.052\,10^{-10}$. The discrete Fourier projections are exact on the prescribed polynomial in exact arithmetic. Including rounding, the maximal center corrections on the source grid are below $3.443\,10^{-11}$ and $6.301\,10^{-8}$ respectively. Their values at all other angles and times are obtained by the same finite interpolation.

The radial derivative is applied before interpolation in angle and time. This keeps angle interpolation roundoff out of the large endpoint differentiation weights. For a matrix-vector midpoint multiply the propagated radius includes the absolute row sum times the input radius and a length-dependent bound for every floating product and sum. Binary64 epsilon is checked below $2.23\,10^{-16}$ and extended epsilon below $1.09\,10^{-19}$; the code uses these epsilons as conservative unit roundoff bounds together with explicit guards for basis conversion and tiny absolute terms. The endpoint column uncertainty and the other columns are carried separately in the radial derivative. All raw node errors, propagated rounding allowances and norm factors are retained in the section outputs. A nonfinite intermediate in the final bounds is rejected.

At the original time let $e=(\cos q,\sin q)$ and $e^\perp=(-\sin q,\cos q)$. Bounds on $U_{0,xy}\cdot e$ and $V_{0,xy}\cdot e^\perp$ give lower bounds $.6215589$ and $1.1828908$ on $|U_0|$ and $|V_0|$. To obtain each one, subtract the midpoint of its enclosed signed sample range and apply the radial and angular norm factors to that centered polynomial. Dividing the verified absolute Gram errors by the appropriate two lower bounds gives the three claims.

## Embedding at every time

In the basis $e,e^\perp$, the diagonal entries of the horizontal Cartesian differential are $U_{xy}\cdot e$ and $V_{xy}\cdot e^\perp$. Its two off-diagonal entries sum to $U_{xy}\cdot e^\perp+V_{xy}\cdot e$. Their grid enclosures over all six sections are respectively
$$
 [.705149,1.664535],\qquad [1.183048,1.196184],\qquad [-.319612,.319612].
$$
Their degrees are at most $(143,129,24)$. Applying the corresponding three-variable factor $<1.272368$ to each centered sampled range gives a global diagonal lower bound greater than $.574$ and an off-diagonal sum in absolute value less than $.407$. Using the same unrounded interval calculations gives a symmetric-part lower bound $>.370$. The estimates extend to the origin by the proved Cartesian second-order regularity. For two material points $a,b$ the material disk contains their segment. Integrating the lower bound along it gives
$$
 (\widehat P_{xy}(a)-\widehat P_{xy}(b))\cdot(a-b)\ge .370\,|a-b|^2.
$$
This proves injectivity and regularity, including the boundary. The new infinite-domain estimates pertain to the single finite input specified above. The global joining annuli, their metric and the quantitative reach of a complete closed realization remain to be constructed.
