# R44 supplement: entire zero discs and deep resultants of the original Jacobi moments

**已证明的中间结论。** Exact ordinary Mellin vanishing gives increasing quadratic divisibility in the true original moments. The same fixed positive matrix realizes this divisibility even if the binary resultants themselves vanish. The paid height still exceeds the guaranteed prime budget.

Sources: [R43 original integral measures](R43-supplement-the-original-integral-sigma-measures-and-signed-moments.md), [R43 full original autocorrelation](R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md), [R44 positive beta model](R44-supplement-one-integral-positive-beta-model-for-the-entire-prime-window.md), and [the genuine conditional row](R44-supplement-one-conditional-row-in-a-fixed-positive-determinant.md).

Use the **actual** one-variable Jacobi factors $P_d,\ d=137,219$ of R43, and write $P_{d,n}=P_d^{(n)}(0)\in\mathbb Z$. The integral sigma-measure supplement to R43, (2), supplies a common unit $\Omega\in W(\overline{\mathbb F}_p)^\times$ and bounded measures $\mu_d$ on $\mathbb Z_p$ for every allowed good split $p$, with
$$
 \int_{\mathbb Z_p}x^n\,d\mu_d(x)=\Omega^nP_{d,n},\quad
 \mu_d(\mathbb Z_p^\times)=0,\quad
 \mathcal M'_{d,p}(0)=\int_{\mathbb Z_p^\times}
                         \frac{\log\langle x\rangle}{\log(1+p)}\,d\mu_d(x).
$$
By R43's full toric autocorrelation and the usual Selmer order bound, infinitude of the usual $p$-primary Sha on both original curves forces $\mathcal M'_{137,p}(0)=\mathcal M'_{219,p}(0)=0$. We use precisely this characteristic-zero vanishing. Merely knowing both quadratic residues vanish does not give the following arbitrary depths.

Let $3\le r<p-1,\ R=r-2,\ h=p-1,\ U=\Omega^h$. Define, for every positive integer $h_0$ even before choosing a prime, the two rational coefficient polynomials
$$
 F_{d,h_0,r}(X)=\sum_{k=1}^{r-1}
       \frac{(-1)^{k-1}}{k}{r-1\choose k}P_{d,kh_0}X^{k-1}.
                                                                         \tag{1}
$$
Their formal homogeneous degree is $R$. Suppose both indicated Mellin derivatives vanish. Then
$$
 F_{d,h,r}(U+pY)\in p^r W[Y],\qquad
 v_p\!\left(\operatorname{Res}_{R,R}(F_{137,h,r},F_{219,h,r})\right)
                  \ \ge\ R^2+4R.                                         \tag{2}
$$
The resultant is the Sylvester determinant of the two degree-$R$ binary homogenizations, with missing leading coefficients left zero. A vanishing resultant is permitted and has infinite valuation.

Indeed, for $Y\in W$ one has on the unit layer
$$
 \int_{\mathbb Z_p^\times}\log((1+pY)x^h)\,d\mu_d(x)=0 .
$$
The constant $\log(1+pY)$ disappears by the exact mass and the remainder equals $h\log(1+p)\mathcal M'_{d,p}(0)$. Uniformly on this layer the logarithm may be replaced modulo $p^r$ by its Taylor terms $j=1,\ldots,r-1$ in $((1+pY)x^h-1)^j$. For the infinite tail $j-v_p(j)\ge r$ for all $j\ge r$, because $r<p-1$; this uses the integrality and boundedness of the measure. On expanding, the constant again has zero integral. For $k\ge1$ replacing the integrated unit power $x^{kh}$ by the full moment introduces an error in $p^{kh}W\subset p^rW$. The coefficient of the $k$-th power after the logarithmic sum is $(-1)^{k-1}{r-1\choose k}/k$, by $\sum_{j=k}^{r-1}{j\choose k}/j={r-1\choose k}/k$. Thus $U(1+pY)F_{d,h,r}(U(1+pY))\in p^r W$ for every $Y$, including the factor $U(1+pY)$ from indexing by $k-1$. That factor is a unit and $U(1+pW)=U+pW$. A polynomial integral on this entire disc to precision $p^r$ has each coefficient divisible by $p^r$ after the change $X=U+pY$: reduce first at the smallest coefficient valuation and use the infinite residue field. This proves the first assertion.

The same derivative vanishing gives $P_{d,kh}\in p^2\mathbb Z_p$ for the $k$ in (1), either from R43's signed-moment comparison or by expanding the unit exponential $\exp(k\log(x^h))$ to first order and using both zero integrals. Thus $f_d=F_{d,h,r}/p^2$ is integral and $f_d(U+pY)\in p^R W[Y]$. For the binary forms the substitution $(X,Z)=(pY+UZ,Z)$ multiplies the homogeneous resultant by $p^{R^2}$; this is the standard covariance identity, alternatively verified on products of linear factors and then by polynomial continuation. Homogeneity in the two coefficient rows gives $p^{2R^2}$ in the transformed resultant, hence $p^{R^2}$ in that of the normalized $f_d$. Restoring $p^2$ in each row adds $4R$. If both leading coefficients vanish both homogeneous forms have a common root at infinity and the binary determinant is zero. For nonzero polynomials of actual degrees $m_1,m_2$ the same computation with actual resultants gives $R(m_1+m_2)-m_1m_2$ for the normalized pair. Its conclusion does not assume either leading coefficient is a unit.

## One fixed positive matrix, even when some resultants vanish

Let $l_r={\rm lcm}(1,\ldots,r-1)$, $D=R^2+4R$. In the window $N/2+2<p\le N$ choose $r<N/2$, keep split primes only, and take one of the two fixed parities $\delta=s\bmod2$, $p=4s+1$. Use the R44 beta model $G=A/B$ with local CRT precision $p^{2D}$ at every tested prime. Its construction permits this arbitrary integer precision, with joint numerator and dyadic-denominator logarithms $O(DN+N)$. Put $q=\lceil(N+1)/8\rceil$. For each $0\le i<q$ take the **fixed** index $h_i=4(2i+\delta)$. Define the nonnegative integer
$$
 t_i=\operatorname{Res}_{R,R}(l_rF_{137,h_i,r},l_rF_{219,h_i,r})^2 .
$$
At the possible $h_i=0$ use $P_{d,0}=0$, so $t_i=0$. The matrix
$$
 C_{ij}=[x^iy^j]\frac{x^{1-\delta}A(x)B(y)-y^{1-\delta}A(y)B(x)}{x-y}
               +\mathbf1_{i=j}\,t_i,\qquad 0\le i,j<q
$$
is strictly positive definite by the beta Gram congruence of the one-row supplement, regardless of zero resultants. Clear the single dyadic denominator of the first matrix to obtain a positive integer determinant. At every selected prime with $k=\lfloor s/2\rfloor<q$, the first matrix is supported on $i,j<k$ modulo $p^{2D}$ by the complete Gaussian or shifted-Radau reduction. The diagonal term for $i=k$ has $h_i=p-1$; since $p\nmid l_r$, (2) makes the **whole row** zero modulo $p^{2D}$. The conclusion concerns one fixed nonzero determinant across the window and does not require a separate archimedean nonvanishing theorem for the binary resultants. It still guarantees only one such marked row per prime.

The heights increase with the precision. The fixed theta descriptions in R42–R43 give $|P_{d,j}|\le C^j\sqrt{j!}$ up to a harmless constant: $P_d$ is a fixed fourth derivative in the second slot of the finite sum of two entire theta factors composed with the original fixed linear maps. Gaussian growth of those factors and Cauchy's estimate in both slots give the bound (enlarge $C$ for the finitely many small $j$). Thus the largest involved index is $O(rN)$, every coefficient in the integral inputs has logarithmic height $O(rN\log(rN))$, and the $2R$-square Sylvester determinant has logarithmic height $O(r^2N\log(rN))$ by Hadamard. The positive $q$-square global determinant has logarithmic height $O(r^2 N^2\log(rN))$, including the $O(DNq)$ contribution from the CRT dyadic denominator. All the guaranteed marked divisibilities together supply no more than $O(r^2N)$ in logarithmic lower-bound terms. The exact zero can therefore be used at increasing precision on the original curves, but this calculation gives no contradiction or cross-prime nonvanishing.

## Restricting to the actual tested principal rows

One can reduce the matrix size without any new quadrature. In a fixed parity class, retain only the indices $k_p=\lfloor(p-1)/8\rfloor$ belonging to the tested split primes in the window. They are distinct: the two fixed values of $\delta$ are treated separately. The corresponding principal submatrix remains strictly positive definite, and each original conditional row remains divisible by $p^{2D}$. There are $O(N/\log N)$ such rows by the elementary prime counting upper bound. The diagonal-resultant contribution to the logarithmic integer height is therefore $O(r^2N^2\log(rN)/\log N)$, and the CRT contribution is $O(r^2N^2/\log N)$. For $3\le r<N/2$ these are $O(r^2N^2)$. The accumulated guaranteed marked divisibility remains $O(r^2N)$. Thus a smaller actual positive determinant removes the unnecessary extra logarithm in the coarse bound but does not produce the required strict inequality. The same principal-submatrix restriction applies to the fixed four-digit conditional-row result.
