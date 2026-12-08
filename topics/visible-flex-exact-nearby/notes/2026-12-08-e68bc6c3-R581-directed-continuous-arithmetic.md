# Directed arithmetic for the two physical meridian comparisons

The trial space is the actual R580 material $H^1$ annulus in the angular modes $0\le j\le354$, with arbitrary meridional functions and Euclidean coordinates $(16\,\delta\eta,\delta\kappa)$. Integrate the squared value and both squared coordinate derivatives against $d\theta\,d\tau/(2\pi)$. The range uses its field dual and the two scalar gauge rows. The polar boundary terms retain both full cut maps and their means.

### From exact symbol integrals to dyadic matrices

On each element use $1,P_1,(P_k-P_{k-2})/(2k-1)$ for $2\le k\le6$ on the normalized interval. The first two coordinates are the half-sum and half-difference of the endpoint values. The [two moment checks](2026-12-08-e68bc6c3-R581-two-critical-radial-schur-tests.md) give actual sample maxima below $(2.800,.731,2.285,3.514)$ and errors below $(3.267,.742,2.250,3.529)10^{-14}$ for $D,S,X,V$. These are angular Wiener bounds and enclose all $13$ signed time moments on each crossing of an element and a bank cell. The value, derivative and relative quadrature-weight costs are $3.875,3.342,2.066$ times $10^{-15}$. Accordingly the quadratic form error from samples, basis and weights is at most
$$
 4.010\,10^{-14}+
 3.531\left[(1+3.875\,10^{-15})^2(1+2.066\,10^{-15})-1\right]
 <8\,10^{-14}
$$
per squared material norm. The four parameter rows use their own maxima $(7.675,1.783,5.485,.775)$ and errors $(6.860,1.629,5.672,.690)10^{-14}$, the last over the curvature row. The first three rows carry the metric scale $1/16$. Cauchy–Schwarz over the interval of length less than 12 bounds each resulting column error by $10^{-12}$ in the field dual.

Here is a direct norm bound for the ordinary products after centering. Put $b_0=1,b_1=1/\sqrt3$, and $b_k=\sqrt{1/(2k+1)+1/(2k-3)}$ for $k\ge2$. If $a_l$ are the Legendre coefficients, the coefficient of $P_k-P_{k-2}$ is $\sum_{l\ge k,\, l-k\ {\rm even}}a_l$, with the same cumulative expression for $P_0,P_1$. Taking absolute values of each centered time-basis contribution increases its value norm by at most
$$
 \sqrt{\sum_{l=0}^{6}(2l+1)
       \left(\sum_{k\le l,\,l-k\ {\rm even}} b_k\right)^2}<16.007 .
$$
Derivative orthogonality gives the derivative gain $\sqrt6$. These inequalities hold separately at each angular Fourier coordinate. Applying the Wiener multiplication bounds after reflection of the frequency indices controls the products of absolute coordinate vectors. All quadrature squares used in these norm estimates are exact at the 13 nodes. Fewer than 80 ordinary extended-precision operations multiply or accumulate an individual scalar monomial. The resulting field cost is below $80(2^{-64})(1+10^{-12})16.007^2(3.531)<4.0\,10^{-15}$. Allow $10^{-12}$ on the physical field and $2\,10^{-12}$ on each ordinary parameter coupling for the preceding costs, gauge coefficients, and the decimal boundary weights. The $H^{1/2}$ cut trace estimate in the complete material comparison applies to the last two terms. The final half-sum and half-difference transformations use twofold arithmetic. The composition checker also measures the largest pullback of every positive radial weight to the endpoint weights and the five original bubble weights. With the actual element widths this bounds the last twofold additions even if left and right entries cancel.

The dyadic diagonal field weight $K$ is selected by the directed physical budgets. Its extra relative allowance is at least $10^{-10}$ at the upper comparison and $10^{-9}$ at the lower comparison. Assembly of time masses and their columns uses the same absolute-basis inequality in the $K$ energy. With $\Gamma=Q^*KQ$, the two signed columns have error at most $10^{-13}\sqrt{\Gamma_{ii}}$ in the dual $K$ norm. This follows by using the 80-operation estimate on each mass pairing. For $\Gamma$, the final cell dot product contains at most 2,485 terms and uses extended precision; the same inequality gives error below $10^{-12}\sqrt{\Gamma_{ii}\Gamma_{jj}}$ after summing all cell values in extended precision and rounding their segment sums to binary64. The terminal checker verifies $\max |\Gamma_{ij}|<.01$. Young's inequality prices these errors within $10^{-12}K$ on the field and $10^{-10}$ on each artificial signed coordinate.

The size of the chosen coefficient does not require another field integration. In the 577-row R580 tape with SHA-256 `eb2144198e18b67149e8bc52e410aaf0a75a6e78c39e7145d53ba30f1aeb7fa0` the minimum stored radial and angular prices exceed $4.90\,10^{-9},1.04\,10^{-8}$, and the four maximum prices are below $(1.120,1.022,2.835,17.16)10^{-6}$. These are bounds on the selected numerical budgets. The [original 9,659 closed bank cells](2026-12-07-e68bc6c3-R581-physical-terminal-coefficients.md) add at most $(.2946,.01493,.3086,.9416)10^{-6}$. For $d,m,g,v$ their respective total prices, the three selected weights are computed from $(d+m\sqrt{d/g},g+m\sqrt{g/d},v)$. Including the relative cushions gives the uniform upper bounds $(1.351,2.942,1.811)10^{-5}$. In particular the term with six copies of the selected weight is below $.000177$. In pricing the last twofold endpoint additions one may use $h\ge10^{-7}$ and $56/h^2$ for the pullback of a derivative diagonal to the original endpoint value weight. The finite width checks in the terminal program apply to every panel. For the recovered rank-two term the norm after taking entrywise absolute values is at most $2.00001(1.25/.015)$ in the diagonal $H$ scale, by the same Hilbert–Schmidt estimate given below. Thus even $3000(2^{-53})^2$ times the final change-of-basis majorant $200\,10^{12}+56(4+.000177)/10^{-14}$ costs less than $9\,10^{-13}$ in the field form. This fits within the $3\,10^{-11}$ original-coordinate assembly reserve.

For the local recovery of radial Schur loss use the diagonal positive weight $H$ from the midpoint and half-jump comparison. After normalizing a selected pair, the diagonal entries of its Gram are one and its correlation has absolute value at most .985. Only two columns are used. The normalized Gram roundoff from its 2,485 positive products has operator norm below $6\,10^{-16}$, including the normalization by its two diagonal square roots. The code adds $2\,10^{-14}I$ before the small inverse. The chosen excess $e$ always lies in $[.005,.25]$ and is a permissible dyadic choice independently of the auxiliary eigenvalue used to select it. The exact two-column denominator has smallest eigenvalue at least $.015e$. Its determinant is at least $(1-.985^2)$ times the diagonal product. Computing the displayed two-by-two adjugate and determinant therefore gives relative error below $10^{-15}$ in each entry of the inverse, including cancellation. The normalized columns have squared Hilbert–Schmidt norm at most $2.00001$, and $\|e(1+e)V^{-1}\|\le1.25/.015$. The resulting local rank-update error is below $10^{-10}H$ in form order, within the dedicated $3\,10^{-9}H$ reserve. The cleaner one-column bound follows by scalar division. Entries supported in the null space of $H$ vanish.

### Original-coordinate block bounds

Write $A,B,C$ for one pivot, off-diagonal and surviving block. All captured limbs are exact dyadics. The stored symmetric $S$ and dyadic $Y$ define the exact reconstructor
$$
 \begin{pmatrix}I&0\\Y^*&I\end{pmatrix}
 \begin{pmatrix}A&0\\0&S\end{pmatrix}
 \begin{pmatrix}I&Y\\0&I\end{pmatrix}.
$$
The checker encloses $B-AY$ and $C-S-Y^*AY$. It evaluates the second through the construction $S=\mathrm{sym}(C-Y^*B)$ and $Y^*(B-AY)$. Product contractions split leading words in base $2^{20}$. Each retained integer diagonal has partial magnitude below $5\cdot355\cdot2^{40}<2^{53}$. The omitted diagonals, both low-word cross products, the low-low product, low-word accumulation and subnormal terms have explicit bounds. An approximate inverse $G$ certifies $\|A^{-1}\|_\infty\le \|G\|_\infty/(1-\|I-AG\|_\infty)$. Multiplying by the Cholesky or pivoted LDL reconstruction defect must give a strict upper bound below one. The signs of all two-by-two diagonal pivots use their exact dyadic determinants.

An error on $S$ re-enters on the same surviving coordinates in the displayed reconstructor. Consequently errors on successive panel eliminations add in original coordinates. For an entrywise symmetric defect majorant $E$ and a diagonal positive budget $W$, the normalized row charge is $[W^{-1/2}EW^{-1/2}{\bf1}]_i$. At an original endpoint use $(h_L+h_R)w_j(1+9j^2)/56$ with a missing outside length zero. The two endpoint functionals on degree six have Gram matrix $\left(\begin{smallmatrix}49&7\\7&49\end{smallmatrix}\right)$ in $L^2(0,1)$. Each interior bubble gets $4w_j/[h(2k-1)]$ by exact derivative orthogonality. These weights together are bounded by the material $H^1$ norm squared. Add the two incident row charges at every shared height. The four physical rows and two auxiliary rows keep their individual accumulated costs through all joins.

### Passing a gap to the full material norm

The [graded complement proof](2026-12-08-e68bc6c3-R581-refined-positive-wing-comparison.md) gives .09990270 in the squared derivative norm on every parent panel. The retained Schur prices use .0998. For a field $v+z$ with $v$ its polynomial derivative projection and $z$ the zero-trace complement,
$$
 \|v+z\|_{H^1}^2\le 2\|v\|_{H^1}^2+
    2[1+(1+1062^2)(h/11)^2]\|z_\tau\|_2^2 .
$$
For either sign of a Riesz shift $\sigma$, the adverse complementary square has denominator at least $.09990270-2\sigma[1+(1+1062^2)(h/11)^2]$. The favorable complementary square keeps its sign. Thus the existing load and field loss prices remain valid while the displayed quantity exceeds .0998, provided the finite field reserve pays $2\sigma$ and each physical border pays $\sigma$. This criterion measures the gap in the continuous material norms specified above.

For a specific forcing $g$, ordered dilation endpoints $T_-\le T-\sigma I\le T+\sigma I\le T_+$ with a common gap give
$$
 \|T^{-1}g\|^2\le
 \left\langle g,\frac{T_-^{-1}-T_+^{-1}}{2\sigma}g\right\rangle .
$$
Indeed $(T^2-\sigma^2 I)^{-1}\succeq T^{-2}$ by spectral calculus, and ordered inversion holds along a nonsingular segment. A source with a complementary component also contributes its inhomogeneous radial Schur term in evaluating these two scalar forms.

[Physical assembly](r508_physical_material_integral/material_terminal_centered_scalar.py) · [Directed block operations](r508_physical_material_integral/material_terminal_dyadic_blocks.py) · [Radial composition](r508_physical_material_integral/material_terminal_merge_backward.py)
