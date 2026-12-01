# A free finite rotation from the actual projective spatial Taylor fields

The projective meridian construction on the fixed sphere supplies a position $X$ and material Cartesian coefficients $Z_i$. Its two conjugate legs use the same static tensor. A saved numerical path can have a different error at each Taylor order. The construction below takes the actual coefficients from each saved path, including the full polar and Cartesian fields. It fits a new position on that same tensor. The closed-sphere quaternion formula and its finite denominator calculation are already given in [the material rotation paper](R940B-quadratic-time-controls-for-a-rational-rotation-field-on-the-material-sphere.md). The two-unit-axis experiment uses [four closed Cartesian coefficients](R940B-finite-temporal-Fourier-coframes-and-their-material-rotation-axes.md).

## 1. Recovering a free rotation through any fixed order

Write $Z_0=X$ and use ordinary Taylor coefficients, with no factorials in $Y(t)=\sum_j t^jZ_j$. All formulas at the middle are read in the ring of real polynomials modulo $t^{m+1}$. In any material chart let $L$ whiten the two rows of $dX$, so $E=LdX$ has orthonormal rows. Let $D(t)=L\sum_{j=0}^m t^j dZ_j$. With $H=DD^T-I$ we have $H(0)=0$. Form the actual truncated product

$$
C=(I+H)^{-1/2}D=\sum_{r=0}^{m}{-1/2\choose r}H^rD
\quad\pmod{t^{m+1}} .
$$

The two rows $C_1,C_2$ are orthonormal in this ring. Set

$$
R=C^TE+(C_1\times C_2)(E_1\times E_2)^T.
$$

Here $C_i,E_i$ in the last product are physical column vectors. Thus $R$ is the unique oriented rotation taking $E_i$ to $C_i$ through order $m$, and $R_0=I$. Another whitening changes $E,D,C$ by the same orthogonal two-dimensional matrix, and changes both cross products by its determinant. Hence $R$ defines the same ambient field on every chart, including charts through either pole. For smooth $X,Z_j$ it is smooth over the whole middle. For spatial $C^2$ data it is $C^1$.

Let $a_j$ be the axial vector of $R_j-R_j^T$, in the convention $[v]_\times x=v\times x$. The Taylor coefficients of the Cayley vector are obtained by division by $1+\operatorname{tr}R$, whose constant coefficient is four. Explicitly $u_0=0$ and

$$
4u_j=a_j-\sum_{i=1}^{j-1}\operatorname{tr}(R_i)u_{j-i}.
$$

Use the finite physical rotation $Q(u(t))$, $u(t)=\sum_{j=1}^m t^ju_j$, with
$Q(u)v=v+2\{u\times v+u\times(u\times v)\}/(1+|u|^2)$. Its denominator is at least one for every real $t$. It agrees with $R$ through order $m$, by the Cayley identities around the identity rotation. If the actual Taylor coefficients of $dY\,dY^T-dX\,dX^T$ vanish up to and including degree $m$, then $H=0$ in the truncated ring. It follows that $dY$ and $Q(u)dX$ agree through that order. Conversely, agreement of these two coframes through order $m$ gives the same vanishing metric coefficients. This applies to each fixed set of formal fields satisfying those equations. It imposes no orthogonality or length relation on the ambient angular acceleration beyond the actual metric equations. For the archived binary inputs we record the separate metric coefficient errors and coframe errors at every order and on each true leg.

## 2. Whole-time Cartesian changes of the same position

On a material label use the normalized initial tangent $E=LdX$. The polynomial numerator of the coframe defect for the whole actual candidate is

$$
N=(1+|u|^2)L(dY-dX)-2u\times E-2u\times(u\times E).
$$

Cross products act on each physical tangent row. Set $h=1+|u|^2$. On a time cell write both $N$ and $h$ in the Bernstein basis of the same degree, with controls $N_i,h_i$. If every $h_i>0$, then $N/h$ is a convex combination of $N_i/h_i$. Otherwise $h\ge 1$ still gives $\|N/h\|_F\le\max_i\|N_i\|_F$. Thus a supremum $e$ for these control ratios gives a normalized Gram operator bound $2e+e^2$, by expanding $(Q E+N/h)(Q E+N/h)^T$. The finite implementation uses floating controls at listed material points. A bound on all material points still requires their full spatial cover and rounding bounds.

For fixed $u$ add scalar or vector modes of the same physical position by

$$
Y_{\rm new}=Y+t^{m+1}A+t^{m+1}(1-t)B .
$$

The entire numerator changes by $h t^{m+1}LdA+h t^{m+1}(1-t)LdB$. Its Bernstein controls are affine in the Cartesian coefficients without linearizing the finite position. One least-squares system uses both conjugate legs, all time cells, both tangent rows and the same physical coefficient arrays. It also uses the original curvature, contact, material-displacement and diameter rows, and measures their finite values after each proposed change. Both positions at the external load-one endpoints can move. The first $m$ Taylor coefficients are retained exactly by the chosen powers. When changing the order in a later iteration the saved position supplies the next Taylor expansion.

The two-unit-axis comparison starts from the common static middle and uses its own material endpoint convention. The free Cayley fit retains the archived two-leg endpoints as its starting field. Both methods share one restoration of the same frozen descriptor and actual polar fields on the three new grids. Their accepted positions, physical diameters and costs are recorded separately. Curvature, reach, the required material motion and the Hausdorff distinction are assessed for each candidate with its own initial image.

## 3. A position with a positive material-dependent time denominator

A fixed finite polynomial path of spatial positions can only give a common metric at every time in an interval if all positive-order coefficient fields have zero material derivative. Indeed the highest nonzero material coefficient contributes its positive semidefinite square alone at the leading time power. Descending in degree gives the assertion. The polynomial parent remains a usable finite trial. A preliminary spatial correction on each of its two real legs uses

$$
H(n)=\frac{3+n_z}{4},\qquad h=1-3H(n)t(1-t),\qquad Y=B(t,n)+Z(t,n)/h.
$$

Here $B$ is the complete archived position, $Z$ has free Cartesian coefficients, and $1/2\le H\le1$ gives $h\ge1/4$ throughout $0\le t\le1$. This single expression has smooth spatial derivatives across both poles. At either temporal endpoint $h=1$ and all of its material derivatives vanish. Hence the entire endpoint maps and their two-jets agree with those of $B+Z$ at the corresponding endpoint. Each updated numerator starts in order $m+1$ and retains the selected $m$ physical Taylor coefficients. For the next rotation calculation the true coefficients of $h^{-1}$ satisfy $b_0=1$, $b_{-1}=0$, $b_j=3H(b_{j-1}-b_{j-2})$. Multiplication of their full material two-jets with the actual numerator coefficients reconstructs the successive positions entering section 1.

Let $d$ denote material differentiation and $k=1+|u|^2$. If $N_B=kL(dB-Q(u)dX)$, the complete coframe numerator and its positive denominator are

$$
\mathcal N=h^2N_B+k(h LdZ-(Ldh)\otimes Z),\qquad \mathcal D=k h^2\ge 1/16 .
$$

For fixed $u$ each time-cell Bernstein coefficient of $\mathcal N$ is affine in all Cartesian fields of $Z$. Both their position and tangent enter through the $dh$ term. A protected finite proposal uses $t^{m+1}A+t^{m+1}(1-t)B_1$ as numerator changes, retains the actual $Z$ after each accepted change, and divides its material two-jets before calculating curvature and ordered normal balls. The Bernstein control ratios in section 2 apply with the complete $\mathcal D$. On a label with a nonpositive denominator control the absolute numerator bound is multiplied by 16. In this particular representation the endpoint routines may sum the two independently stored coefficient lists after exact conversion. A possible material dependence of the time denominator is therefore present in the actual intermediate positions and vanishes identically at both endpoints.

## 4. Independent complete numerators on the frozen metric

The preceding restricted trial has a further exact obstruction. If its fixed $B$ and adjustable $Z$ have time degree at most seven, division by the quadratic $h$ leaves the sixth and seventh polynomial coefficients of $Y$ unchanged. Exact Gram equality on an open interval extends by clearing the denominator to real time. Since $h$ has no real zero, each material derivative is bounded on that real line. Each positive-degree polynomial coefficient of that derivative must therefore vanish. In particular a nonconstant archived spatial coefficient at degree seven or six rules out exact equality in that restricted family. Preserving a nonzero binary low-order Gram error also prevents it being removed by a higher-order correction.

For the primary search retain $X$ as the fixed middle and take
$$
Y(t,n)=X(n)+\frac{A(t,n)+H(n)B(t,n)}{1+H(n)f(t)},\qquad f(t)=-3t+3t^2 .
$$
Both numerators are true Cartesian fields with independent controls at every positive power from one through nine; their constants vanish. This gives an exact starting representation of each archived degree-seven displacement $P$ by setting $A=P$, $B=fP$. It also permits deleting every high numerator coefficient including the two new degree-eight and degree-nine contributions. For example, retaining only coefficients one and two gives an entire real-time bounded position with exactly the same middle. The solver compares this bounded proposal with the actual finite parent, retains its coordinates independently, and also changes the first and second spatial rates in the free branch. It can change the third and fifth order residuals. A separate proposal intentionally protects the first five archived Taylor coefficients for a finite test. Exact equality in either finite dictionary still requires all its metric, global position and physical constraints.

For $d$ in a material direction the correction to $h^2dY$ at fixed $X$ is
$$
h\,dA-f(dH)\otimes A+hH\,dB+(dH)\otimes B .
$$
The last coefficient is one since $h-Hf=1$. Thus each fixed rotation numerator supplies exact affine coframe rows in both complete XYZ numerators, including both position terms. The real first and second material derivatives of the whole field are obtained from the product and quotient rules for that same position. With numerator degree nine and the rotation vector of degree $m$, a common all-time polynomial degree $2m+11$ suffices for the full coframe numerator and its positive denominator. This count includes $h$ times both spatial derivatives and the two value terms. The denominator is still $(1+|u|^2)h^2\ge1/16$.

At load one the two endpoints on the two conjugate legs are evaluated from $X+A(1)+HB(1)$. In the direct full-diameter calculation the two separately archived lists are summed after exact binary-to-rational conversion. The interval enclosure then multiplies the second displacement by $(3+n_z)/4$ on the actual latitude cell. The same position is used for all marked witnesses. An endpoint with a spatially varying $H$ is never identified with a single sum of the old Cartesian coefficients.
