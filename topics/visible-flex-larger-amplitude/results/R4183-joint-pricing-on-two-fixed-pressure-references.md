# R4183. Joint pricing on two fixed pressure references

Use (I) the R4131 motion with the fixed common height of R3844 and (II) the original R4047 packet on $X$ of R3524. In (II) the additional fields and the common height are identically zero. Use the direct differential and sufficiently small common difference average of R4131 in both cases, choosing the finite lists and the radii once at the outset for each reference. In (II) the initial sphere is exactly $X$ and the signed argument in R4131 holds with the corresponding terms removed. We give the price on all of arc 36, including the stationary splices. Use ppb and $B$ for the still older R3719 metric. All velocity, height and displacement fields in formulas for the price are in nanounits.

The entire 36 and in fact the full motions have price below $8.032$ in (I) and $7.871$ in (II). These are bounds on the indicated physical waves. They improve their earlier upper bounds without counting another level of true descent.

### Pressure and geometry transfer

Write $T,H,K$ for tangent, second derivative and second form of the original B map. On R3719 at clock $u$ use a subscript $u$. The R4051 pressure carrier is $Y$ and $X$ is the R3524 initial map. Apply R3728 before the new fields. To compare the two metrics with the R4131 corrections, use the signed extra matrix
$$
 Q=-\mathcal L_V B-2D K_*+2H_0K+10^{-9}dD_f^t dD_f
$$
where $H_0$ is R3844's common height, $D=D_s+D_f$ splits the moving height into slow and fast, and $K_*$ is specified below. The factor $10^{-9}$ pays for the unit conversion in quadratic terms. We bound the whole matrix after cancellation, retaining the constant, first and second fast harmonics. At this step the phase is held free, after applying all physical first derivatives.

Use the R4143 expansion of the proxy metrics without changing the shape of the initial reference. The following are additive *coordinate* matrix errors. Write $a,d,c,b$ for sums of amplitude bounds on $D,dD_f,V,DV$ respectively, $r$ for a bound on $H_0$ and $p,p_0$ for bounds on $|dD_s|,|dH_0|$.
$$
\begin{aligned}
 \text{omitted normal squares and cross terms}&:\quad10^{-9}(p^2+2pd+p_0^2),\\
 \text{other squares and cross terms}&:\quad10^{-9}\big((3b+8c+10a)^2+100r^2+16c(p+d)\big),\\
 \text{carrier change}&:\quad2(4.22\cdot10^{-6} b+.00133c+.000469(a+r))+.022c,\\
 \text{time variation of second form}&:\quad 2a\sup_u\|K_u-K_*\|.
\end{aligned}
$$
For the carrier change use R4051 in reverse from $Y,X$ and then replace $\mathcal L_V g_u$ by $\mathcal L_V B$ where $g_u$ is R3719 before the mixed field. Indeed $|g_u-B|\le .444445(2.5)^2\cdot10^{-9}$ by R3719. Along a unit coordinate direction the matrix derivative of this difference has Lipschitz constant below $36200$ by R4043's jet masses on both maps. Each has tangent and Hessian norms at most $3,6$, and third derivative norm at most $3000$. Use a one-sided segment of length $5.6\cdot10^{-7}$ inside the reflected support. Twice the amplitude divided by this length plus $18100$ times the length is below $.022$. Thus its directional derivative on $V$ fits $.022c$. The uncontracted multiplication by $DV$ costs twice $2.79\cdot10^{-9} b$, included above. In the second line only the term $D^2Y[V,\cdot]$ has a normal component.

### Time and phase

At a node use R4047 with the height cosine coefficient $A$ and notation $dD_f=\rho(d_1\cos\theta+d_2\sin\theta)$ where $\rho=27u^2(1-u)/4$. The mean of the square contributes $\rho^2 L$ for $L=10^{-9}(d_1^td_1+d_2^td_2)/2$. In the other terms of harmonic two use the half difference and symmetrized product. For either positive harmonic sum the sine and cosine coefficient norms in quadrature, omitting the scalar $\rho$ or $\rho^2$ bounded by one. Combine the remaining mean
$$
 -\mathcal L_{V_s}B-2D_s K_*+2H_0 K+\rho^2 L
$$
in quadratic Bernstein controls on the refined time intervals of R4131. Interpolate $\rho^2$ at endpoints and midpoint, using a further charge $\delta\|L\|_B$ where $\delta$ bounds the seven absolute Bernstein controls of the resulting degree-six difference on each interval. These controls follow by substituting the affine variable and replacing its $k$th power by coefficients $\binom jk/\binom6k$ for $j=0,\ldots,6$. This gives the nodal bound $b_*$.

### Signed prices with the moving second form

Replace the second form of the frozen surrogate by the linear interpolation of the endpoint second forms of every subinterval of R4131. Use the approximate carrier's two tangent columns $T$ and three Hessian columns $H$, before pressure. For their degree-$m$ Chebyshev coefficients use multipliers $2m^2$ and $4m^2(m^2-1)/3$ to take absolute bounds for the first and second derivatives in $u$. These follow by the sharp Chebyshev derivative inequalities after the affine change from $[-1,1]$. Sum absolute values within each Cartesian entry and combine by Euclidean norm, doubling the mixed square. Denote the bounds by $t,h$ and $y,z$ for the first and second derivatives respectively. The normal first derivative costs $d=t/.219$ and the second $y/.219+3d^2$ by the same orthogonality equations as in R4143. Taking $|H|\le6$, the error in a linear interpolation of $K$ on a time interval of length $w$ is bounded by
$$
 \frac{w^2}{8}\{z+2dh+6(y/.219+3d^2)\}.
$$
Add $2\cdot10^{-6}$ to this cost before multiplication by twice the total absolute amplitude of the height. The new spatial interpolations use masses for the whole temporal series and stretch $.219$ also on the moving carrier.

Use the endpoint second forms in the first fast harmonic and take their larger norm, since the coefficient is affine after dividing by $\rho$. For the mean let $W_0,W_1,W_2$ be its quadratic controls after omitting $-2D_s K_*$, write $H_0,H_1,H_2$ locally for twice the three slow height controls, and let $J_0,J_1$ be the endpoint second forms. The four controls including the omitted term become
$$
 W_0-H_0 J_0,\quad
 (W_0-H_0J_1+2W_1-2H_1J_0)/3,\quad
 (2W_1-2H_1J_1+W_2-H_2J_0)/3,\quad
 W_2-H_2 J_1.
$$
These are the exact Bernstein product controls. Take the greatest of the four matrix norms on each time interval.

### Between spatial nodes

Refine each R4051 radial strip by the breaks of R4143, including also the uniform slow radial breaks of R4047. Use the same angular breaks as R4143 and include all gate breaks. Subdivide each side in three, with lengths $w_x,w_q$ after subdivision. Use linear interpolation on each subcell or cubic on its containing span independently in each variable. Let $\ell$ be three times a subcell diagonal, $s$ the larger of $.22$ and the smallest B nodal stretch in the rectangle less $6.1\ell+10^{-6}$. Use $(1+6.1\ell/s+10^{-6})^2$ as the nodal price multiplier by R4143. One may sum separate maxima for the four contributions to $b_*$.

For one spatial variable take bounds $[f]$ for orders zero through four without factorial division. Use the ordinary Leibniz rule with binomial coefficients for products. For the two carriers used in $Q$, use the absolute coefficient sums on the full native test strip, weighting local powers by $(2/d)^i j!/(j-i)!$ for derivative $i$ (zero when $i>j$) in radius on a strip of width $d$, or modes by $m^i$ in angle. Combine entries by Euclidean sums, counting the mixed derivative twice for Hessians. Take the zero-order caps $3,6$ on tangents and Hessians from R4043, also valid for the approximating polynomials by the strict surplus in R4043. For either second form use the normal jet obtained as in R4143, inserting the binomial coefficients in both sums there since here the bounds are on ordinary derivatives. Use stretches $.22$ for B and $.219$ for the moving carrier. For B allow a loss of $2\cdot10^{-9}$ in stretch on passing to the truncated representation, so inflate the jet estimates by another $10^{-7}$ at the end. Indeed each expression involves at most four factors of the reciprocal stretch.

Take R4047's extraction through order five for the packet, with full derivative tensor norms, and use R4131 on the additional fields. For a fast harmonic amplitude use the joint tensor norm in sine and cosine, applying the product rule to include the gate. To bound the jet of its physical differential sum the differential jet of the amplitude and the product of its jet with $jn[d\varphi]$ in harmonic $j$. This bounds differentiation with the angle frozen **after** the first physical derivative. For either coordinate, the interpolation contribution in coordinate matrix units is bounded by
$$
 e=C_i w^i
 \Big[2\big(T^2 b + T H c + K_*a+Kr\big)+10^{-9}d^2\Big]_i,\quad C_2=1/8,\quad C_4=1/24,
$$
where $T,H$ denote the B carrier and the scalar bounds in the price calculation now carry their corresponding jets. This applies at fixed true clock and free phase, including the degree-six time term. For linear and cubic use $i=2,4$ respectively, with absolute row-sum factors $1,1.64$ by R4143. Given factors $a_x,a_q$, multiply the transported nodal bound by their product and add $\min(e_x+a_xe_q,e_q+a_qe_x)$ to the coordinate charges. Take the smallest of the four valid alternatives. Divide the sum and all previous coordinate charges by $s^2$. Off the joint support the added cost is zero. The possible $10^{-14}$ difference between the two last slow knots is covered by the last-cell estimate or by the zero two-jet there and R4131's Hessian bounds.

The two marginal cells at a coincidence of radial nodes can be much narrower than the scale of the floating point overlap tests. For any subspan of width below $2\cdot10^{-14}$, the radius interpolation error is omitted in the program and charged absolutely here. At fixed phase and physical time the R4047 and R4131 Hessian bounds in nanounits give
$$
 |D^2D|<2.40\cdot10^9,\qquad
 |D^2V|<334000,\qquad |dD|<57000.
$$
The same envelopes hold for derivatives of the differentiated fast fields **with the angle subsequently held fixed**, since the envelope then simply omits one phase product. On a unit direction the true non-pressure second forms have derivative at most $3000+36/.219<3200$ by R4043, also for their linear time interpolation. Applying the product rule directly to $Q$ before the carrier truncation gives
$$
 2(2\cdot3\cdot6\cdot25+9\cdot334000+
 (36+3\cdot3000)\cdot.25+3\cdot6\cdot25+
 3200\cdot5+6\cdot58000)+2\cdot10^{-9}(2.40\cdot10^9)57000
 <10^7 .
$$
Thus extend directly in radius at a cost below $10^{-6}$ in coordinate units, also allowing for the conversion of the endpoints. The true-to-stored carrier replacements at both ends are covered by the same arithmetic allowance below. If both ends round to the same value, use the neighboring retained endpoint itself at every angle and clock. The bound just obtained applies across the omitted span by continuity, with the same extra coordinate charge. For other radial spans work in the affine coordinate of the floating-point endpoints, mapping these endpoints back onto the exact original strip. The node movement is below $2\cdot10^{-14}$. The powers of $2/d$ in a carrier mass then use exactly the displayed floating-point length, since the carrier argument ranges from $-1$ to $1$ in that coordinate. For a packet factor expressed in physical radius, multiply its derivative bound instead by the corresponding power of the ratio of exact to displayed length. This is covered in each Leibniz term by increasing the subspan width by $10^{-13}$, because the subspan is contained in the strip. The angular widths are also enlarged by $10^{-13}$. The upper bounds $56300,16.1$ used on $d,b$ for the zeroth-order transfer costs follow directly by adding the R4047 and R4131 differential envelopes. They are not used to differentiate an envelope.

### Arithmetic

Use the R4051 carrier assembly with arithmetic as in R3719 on its original strips. The native and correction polynomials in each jet are converted directly from Arb. Here the temporal Chebyshev weight residual is below $3\cdot10^{-57}$, the weighted displacement jet mass below $.15$. Within one Cartesian jet entry, the summed local power error is below $2\cdot10^{-10}$ by allowing $1000$ unit roundoffs on masses below $500+100+.15$, including the correction contraction and the 120 terms of the spectral change of basis. The additive export floors are below $2^{-120}$ per coefficient and the stored spectral radial tail is below $5\cdot10^{-13}$. For products differentiated in the spatial interpolation errors use the truncated carriers throughout and pay their value error separately. Thus derivatives never apply to a value-only tail estimate. The zero-time coefficients have the same bounds by R4043. The coefficient errors of the truncated polynomials are immaterial there if the **computed coefficients** themselves define the carriers used for interpolation.

Specifically, at all points compare the exact two pairs of tangents and Hessians with the polynomials formed by the stored machine coefficients. The errors in the two tensor norms are below $2\cdot10^{-9}$ by the preceding bound. Taking cross-product normals changes those by less than $2\cdot10^{-8}$ for stretch above $.19$. Thus the corresponding second forms differ by less than $2\cdot10^{-7}$. Componentwise powers on $[-1,1]$ and the angular evaluation cost less than another $10^{-9}$ in each tensor at grid nodes. One can use the summed masses $3,6$ there, allowing $10^4$ unit roundoffs in short products and dot products and absolute angular factor error $10^{-11}$ including the nodal shift. For the small change in local argument due to the physical endpoint conversions, evaluate first on the exact strip at the computed physical argument. R4043's $6,3000$ bounds apply to the exact B carrier and the continuous family at every clock, and the argument error in physical units is below $10^{-14}$. The same coefficient comparison therefore works at the shifted argument. If it lies just beyond a strip end, the local evaluation rounding is covered also by multiplying the derivative masses in the local coordinate by the difference of local arguments.

For the slow fields use the R4131 extraction with $100$ added to the coefficient mass for the rounding allowance. The additional restriction of a time quadratic to a subinterval uses its two endpoints and midpoint before conversion. The computed coefficients are bounded by $30$ before conversion. All clock endpoints use the same R4131 quadratics, including their stored subinterval halves. For the older uniform spatial basis a rounded radial knot moves by less than $10^{-14}$, against step greater than $.016$. To pay for its evaluation at a node use the de Boor recursion, whose affine weights vary by at most $3\cdot10^{-12}$ and on a shifted active cell use continuity. Across three contractions a value of control mass $c$ thus changes by at most $2\cdot10^{-11}c$. For the derivative use the differentiated controls, giving $10^{-8}c$. The fast basis uses R4143 with the current amplitudes, and the time power approximation uses $10^{-10}$ on the Bernstein difference, more than $1000$ roundings on absolute mass $500$. 

For the slow rows of additional controls the highest combined input magnitude is below $3$ in nanounits by R4047 and R4131 before time conversion. Even the converted controls have absolute bound $9$. R4143 therefore gives absolute errors less than $10^{-9}$ in values and $3\cdot10^{-7}$ in derivatives after the two contractions. Here the stored nonuniform knots are used exactly. The uniform knots differ from the exact ones by less than $10^{-14}$, and their $10^{-8}c$ derivative allowance suffices. Take $10^{-9}$ on the ungated phase gradient. Indeed the phase controls are below $1.84$ and the derivative rows have absolute sum below $5000$. The extra shift of a node uses the reported bound on the phase Hessian times $2\cdot10^{-14}$. For the gated coefficients use R4143's $(3\cdot10^{-12},2\cdot10^{-8})$ multiples on control magnitudes bounded by $4.5\cdot10^{-5},.00060,5.7\cdot10^{-10}$ for the height and the two vector harmonics. In particular the errors propagated through the phase factors are less than $5\cdot10^{-5}$ for the fast height gradient and $3.1\cdot10^{-8}$ for the velocity gradient, before adding the separate amplitude errors. The coordinate drift from evaluating the differentiated fast terms at a shifted node is covered by $2\cdot10^{-14}$ times the R4047 Hessian hulls. Thus use total errors of $.001$ on the fast height derivative, $1.2\cdot10^{-6}$ on the velocity derivative and $5\cdot10^{-9}$ on all values including the slow parts. These bounds are on the sums for both harmonics.

For clarity, with $a+r<5,\ b<25,\ c<.25,\ d<57000$, even using $10^{-8}$ on computed carrier tangents and Hessians and $10^{-6}$ on computed second forms, the nodal errors in coordinate metric terms are bounded by
$$
 2(3^2\,1.2\cdot10^{-6}+6\cdot10^{-8}\cdot25
 +18\cdot5\cdot10^{-9}+9\cdot10^{-8}\cdot.25
 +5\cdot10^{-6}+6\cdot5\cdot10^{-9})
 +4\cdot10^{-9}(.001)(57001)<.000040.
$$
Matrix arithmetic costs less than an additional $10^{-6}$ in these units using fewer than $10^4$ roundings on absolute sums below $2000$. Use R4143's norm argument with denominator error absorbed in the stretch allowances. Positive derivative-mass arithmetic enlargements of $10^{-8}$ for the fields and $10^{-9}$ with $10^{-8}$ additive per carrier mass dominate the fewer than $10^6$ roundings on each path in those sums. Thus the $.00035$ in the coordinate estimate covers these effects with nodal transport multiplier below $2$ and interpolation norm at most $1.64^2$. The angular multipliers are checked by Arb to $2\cdot10^{-13}$ for arguments formed from the rounded nodes.

### Whole return

Use [49267778106](https://github.com/Rogerhu12/math-research-public/actions/runs/49267778106). On $1234$ strips the Bernstein remainder $\delta$ is below $.012029$, the two first time derivative estimates $t,h$ below $.054858,.493206$. The two total bounds after the spatial tests, columns 3 and 29 counting from zero of the maximum vector in TRANSFER_SUM, are below $7.060308$ and $6.898959$ in the B metric. Entries over $4$ were also listed separately, with the same test throughout. There is no exclusion of those strips.

For either number $A$ the price on 36 before changing to the new initial metric is at most $.9711+A/(1-2.2\cdot10^{-9})$, by R3728 and R3580, also on the disk. For (I) divide in addition by $1-2.379\cdot10^{-9}$ by R4131. Use a common difference average sufficiently small to retain these comparisons with extra allowance $.000001$. Each transition in (I) is a straight segment from the unshifted carrier to the moving endpoint after averaging. The old carrier at that endpoint costs below $3.542$ against the new initial metric. By R4131 the difference of differentials on an initial unit vector is less than $6.82\cdot10^{-7}$ including change of reference and averaging. Hence the chord variance costs at most $10^9(6.82\cdot10^{-7})^2/4<.00012$. There is no transition cost in (II). Outside 36 use R4131's $3.542$ for (I), and R3732's exterior unchanged for (II). Here (II) means R3732 with its small patch on 36 removed and the R4047 wave used there. Its ends match the original pressure endpoints.

SHA-256 of the report

    775992b14f5ede0bbd3a07c86c77d49251bb32c70b403543f689542270d71223
