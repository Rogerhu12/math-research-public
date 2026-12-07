# A common integral determinant with an extra Smith relation from the original marked residue

Fix either \(i=137\) or \(i=219\). Use the fixed common curve \(X=X_1(4\cdot137\cdot73)\), the degree-normalized weight-one test \(h\), the polynomial \(y=P(j)\), and the actual derivative \(B_i=\overline{M'_i(0)/b}\) of R169. The bar denotes reduction at the study place, and \(b=1/(2\sqrt2i)\). Choose a fixed number field \(F\) containing \(i=\sqrt{-1}\), all cusp and marked point data and the test coefficients. In formulas below the index on \(\Theta\) denotes the chosen source, not the imaginary unit. The excluded finite set of rational primes is independent of all matrix sizes. Write \(Y=X-\{\text{cusps}\}\).

Let \(s,K\ge1\). There is a nonzero rational integer \(\mathcal D_i(s,K)\) defined by a single characteristic-zero Fourier minor, with
\[
 \log|\mathcal D_i(s,K)|\ll (s+1)(K+1)(s+K+1)\log(2+s+K).                 \tag{1}
\]
The implied constants depend only on the fixed models and test. Set \(d_p=(p-1)/4\) for a good split prime of \(\mathbf Q(i)\), and put
\[
 J_p=(K+1)\sum_{r=1}^s\left\lfloor\frac{r}{d_p+1}\right\rfloor .
\]
Every such prime satisfies \(v_p(\mathcal D_i)\ge[F:\mathbf Q]J_p\). On the original simultaneous old ray of R165 and R171, let \(r_p=\#\{P(j(x)):x\ {\rm supersingular}\}\). For \(s\ge d_p,\ K\ge r_p\) one has the additional bound
\[
 v_p(\mathcal D_i)\ \ge\ [F:\mathbf Q]J_p+(K+1)+(K-r_p)
                   +{\bf1}_{B_i=0}.                                        \tag{2}
\]
We count the extras from a single chosen study place. The final summand results from a specified dimension jump in a subspace of the kernel after column division. Other kernel vectors may contribute to the valuation as well.

## Fixed comparison differentials

Let \(D\) be the reduced union of the interior poles of the original \(h\), all on \(y=0\). On \(Y\) use the modules
\[
 \mathcal M=H^0(Y,\Omega^1(D)),\qquad
 \mathcal M^0=\ker\big(\mathcal M\xrightarrow{\sum_{x\in D}\operatorname{Res}_x} F\big).
\]
The map is \(F[y]\)-linear with \(y\) acting as zero on \(F\). The morphism \(Y\to\mathbf A^1_y\) is finite and flat. Consequently these two modules are finite torsion-free, of the same rank \(e=[F(X):F(y)]\) over the PID \(F[y]\). Choose a fixed basis \(\eta_1,\ldots,\eta_e\) for the second module. The full sum of residues, including all original old marks, is essential. On the affine \(Y\), arbitrary simple principal parts at the reduced divisor \(D\) are realized by the exact sequence for \(\Omega^1\subset\Omega^1(D)\) and affine vanishing of \(H^1\). In particular if \(D\ne\varnothing\), the residue-sum map is onto. Choose one section mapping to 1. After inverting one fixed integer the curve and divisor are smooth over the base with separate marked sections, the finite map and the chosen basis spread, and the residue-sum sequence splits over the base coefficient ring via this section. More explicitly the map of finite modules on the chosen basis into the residue-sum kernel is an isomorphism over \(F[y]\), and its finitely generated kernel and cokernel are killed after localizing the coefficients. Affine sections of the two invertible sheaves commute with this base change. Thus the reduced basis gives precisely the residue-sum kernel on each good geometric fiber. If \(D=\varnothing\), use all of \(\mathcal M\).

Write \(e_c=-v_c(y)>0\) at a cusp \(c\). For every fixed constant \(C\) there is a fixed \(C_0\ge0\), valid in characteristic zero and after discarding finitely many primes, such that any member of \(\mathcal M^0\) with pole order at \(c\) at most \(K e_c+C\) at every cusp is of the form
\[
                  \sum_\nu a_\nu(y)\eta_\nu,\quad \deg a_\nu\le K+C_0.       \tag{3}
\]
Indeed take the field trace-dual of the rational basis \(\eta_\nu/dy\) for \(F(X)/F(y)\). After localization the trace-dual identity and the orders needed at the finitely many cusps persist. For a differential as above, \(y^{-K-C_0}\) times its quotient by \(dy\) times any trace-dual element is integral at all places above infinity, on taking \(C_0\) large enough. Its trace is integral at infinity; since the original coordinates lie in the polynomial ring, this gives (3). This proof also works after extending the residue field.

## The characteristic-zero minor

For \(r\ge1\) put \(\Theta_r=H_{i,-,4r}-H_{i,+,4r}\), the two *un-stabilized* original harmonic theta series in the R165 pure-family normalization. At infinity its \(z\)-summand is \(\eta_{\delta_i}(z)(\bar z^{4r}-z^{4r})/4\), at \(q^{Nz}\), on integral \(z\) with the character extended by zero. All the forms occur at fixed tame level. Each \(\Theta_r\) is nonzero: \((5/137)=(5/73)=-1\), so the coefficient at 5 is
\((\eta(2+i)-\eta(2-i))((2-i)^{4r}-(2+i)^{4r})\), which is nonzero since the quotient of the two Gaussian primes is not a root of unity. Take these columns at the one infinity cusp:
\[
 \bigl\{\ h y^k\Theta_r: 1\le r\le s,\ 0\le k\le K\bigr\},
 \qquad
 \bigl\{\ \operatorname{KS}^{-1}(y^j\eta_\nu): 1\le\nu\le e,\
                                      0\le j\le K+C_0\bigr\}.                \tag{4}
\]
Kodaira--Spencer identifies a differential divided by \(w_c\,dq_c/q_c\) with the coefficient of a weight-two section in the Tate frame. Enlarge \(C\) in (3) once to bound the cusp contribution of \(\operatorname{KS}(hD_i)\) uniformly: \(h\) is fixed and the actual \(D_i\) is holomorphic at the cusps by R169. A polynomial in \(y\) of degree at most \(K\) adds at most \(K e_c\).

To every column apply the same nonzero holomorphic factor
\[
 W_K=D_{\rm old}\Delta^{d(K+C_*)},\qquad
 D_{\rm old}=\prod_{j_0}(E_4^3-j_0\Delta),\quad d=\deg P .
\]
The list includes all marked \(j\)'s with conjugates. The fixed \(C_*\) clears the fixed cusp poles, including those of the comparison basis and the fixed \(C_0\) extra powers of \(y\). Then every entry in (4) is holomorphic after multiplication. In particular no old residue functional is computed after multiplying by \(W_K\); equality of the unmultiplied columns gives equality of their products. Since \(y\Delta^d\), \(\Delta\), \(D_{\rm old}\) are fixed integral forms, a fixed integer \(b_0\) clears the common denominators at infinity. To see this, factor \(y^j\Delta^{d(K+C_*)}=(y\Delta^d)^j\Delta^{d(K+C_*-j)}\), leaving fixed clearing powers of \(\Delta\) with the finitely many fixed sections \(D_{\rm old}h,D_{\rm old}\operatorname{KS}^{-1}\eta_\nu\). These fixed holomorphic forms have bounded denominators at the fixed congruence cusp by the integral \(q\)-expansion lattice (equivalently use eigenforms, their old translates and Eisenstein series at the fixed level and weight). The Gaussian harmonic coefficients above are integral up to the fixed 4. Enlarge \(b_0\) to handle all these fixed coefficients. The same decomposition shows across all archimedean embeddings, for \(n\le R\), a Fourier entry of \(b_0W_K\) times (4) has log absolute value, with positive part, at most
\[
                      O((K+s+1)\log(2+R+K+s)).                              \tag{5}
\]
Indeed each of the \(O(K+1)\) fixed holomorphic factors has coefficients of polynomial growth; there are at most \((1+R)^{O(K+1)}\) summation choices. The Gaussian coefficient has size \(O((1+n)^{2r+1})\).

For completeness one polynomial Fourier cutoff suffices for all columns. Their common base weight after clearing is \(w_0=\mathrm{wt}(W_K)+2\), the remaining weights are \(w_0+4r\). Within the base weight the columns are independent by the polynomial basis. Within each higher weight they are independent by nonvanishing of \(h\Theta_r\) and nonconstancy of \(y\). Groups of distinct weights are independent as analytic functions: apply \(\left(\begin{smallmatrix}1&0\\Nn&1\end{smallmatrix}\right)\) on a fixed principal congruence subgroup for all \(n\), and compare powers of \(Nn\tau+1\).

Given a nonzero linear combination \(f=\sum_w f_w\) of its nonzero weight components, take the functions \(\tau^j f_w(\tau)\), \(0\le j\le w-w_0\). They are independent by applying integral translations by multiples of the level and comparing highest powers of the translation parameter, followed by the distinct-weight argument. Their span is stable under slash of weight \(w_0\): the degree-\(w-w_0\) polynomial transformation uses \((a\tau+b)^j(c\tau+d)^{w-w_0-j}\). Each symmetric-power block has determinant 1. The Wronskian for any basis starting with \(f\) is therefore a nonzero scalar modular form of weight \(D' w_0+D'(D'-1)\), where \(D'\le\sum_{r=0}^s(4r+1)=O((s+1)^2)\). The derivative chain rule gives this weight by triangular row operations. At every cusp the transformed basis functions and their derivatives have polynomial growth in \(\operatorname{Im}\tau\), up to holomorphic Fourier series. The periodic transformed determinant has no pole. At the chosen infinity cusp, order at least \(n\) of \(f\) implies order at least \(n\) of the determinant: positive exponential decay of its first function and derivatives is preserved up to polynomial factors. The valence bound on the fixed subgroup thus gives an integer cutoff \(R\ll (s+1)^2(K+(s+1)^2+1)\), in the chosen cusp parameter, by which every nonzero combination has a nonzero coefficient.

Take the lexicographically first full square row minor of the coefficients through such a cutoff, with columns \(b_0W_K\) times (4), and define \(\mathcal D_i\) to be the absolute field norm of this minor. Equivalently one may take the first independent rows of the infinite matrix in increasing Fourier order. The number of columns is \(s(K+1)+e(K+C_0+1)\). Estimate (5) and Hadamard prove (1). This definition of the integer precedes the choice of study prime.

## Integral column division and the marked kernel

Over any good prime of \(F\) above a rational prime \(p\) split in the Gaussian field, \(u=z^4\) for Gaussian \(z\) reduces to a fourth power in \(\mathbf F_p\). Hence \(L_p(u)=u(u^{d_p}-1)\) lies in \(p\mathbf Z_p\), including when \(z\) is a nonunit. For each \(k\) apply the following monic integral change to its harmonic columns:
\[
     u^r\longmapsto u^d L_p(u)^j,\qquad
     r=j(d_p+1)+d,\quad 0\le d\le d_p.                                     \tag{6}
\]
Degrees \(1,\ldots,s\) are preserved as a triangular family and the difference of the two coordinates kills constants. Its determinant is 1. The same \(h y^kW_K\) multiplies both sides of each column change, so coefficients are divisible by \(p^j\) through the entire chosen minor. Their Fourier products with the fixed Laurent factors are integral away from the fixed exceptions by the clearing just proved. Each prime over \(p\) contributes the stated baseline to the norm. At \(r=d_p\) the monomial is unchanged. A further \(p\) in this column cannot be asserted on the whole set of Gaussian-split primes: if \(\eta(\pi)=-\eta(\bar\pi)\), the two ends at norm \(p\) have different coefficients.

On the original old ray, R171 gives on the same cusp
\[
 \Theta_{d_p}\in p\mathcal O[[q]],\qquad
 p^{-1}\Theta_{d_p}\equiv ((p-1)\log_p(1+p)/p)\,D_i \pmod p.                 \tag{7}
\]
The scalar is a unit. In the string \(\pi^a\bar\pi^{e-a}z_0\) the two endpoint labels agree; nonunit constants cancel between the two sums. This supplies the extra physical term after (6) and divides another \(K+1\) columns by \(p\). At the chosen good place the unscaled differential \(\operatorname{KS}(hD_i)\) has only simple interior poles among \(D\) and the supersingular points, and its total residue on \(D\) is \(B_i\) by R169.

Over the geometric residue field put \(A_p(Y)=\prod_{t\in y(S_p)}(Y-t)\). Its degree is \(r_p\) and \(A_p(0)\ne0\). For any polynomial \(v\) in this field with \(\deg v\le K-r_p\), (7) gives the combination of divided principal columns corresponding to
\(\operatorname{KS}(hD_i)\,A_p(y)v(y)\), up to the same nonzero scalar. This differential has no supersingular pole. Its total residue on \(D\) equals \(A_p(0)v(0)B_i\), so it is representable by the comparison columns in (4) if and only if \(v(0)B_i=0\). Sufficiency uses the uniform cusp bound (3); necessity uses the definition of \(\mathcal M^0\). This equivalence holds for differentials or infinite expansions. Truncating to the chosen rows preserves all the exhibited relations. Their independence survives truncation as *domain* vectors: their principal-column components are the independent coefficient vectors of \(A_pv\). Consequently the reduced matrix after division has nullity at least \(K-r_p+{\bf1}_{B_i=0}\). A square integral matrix of residual nullity \(n\) has valuation of determinant at least \(n\). Extending the residue field in this argument preserves rank. This proves (2).

For instance take \(s=X\) and \(K=CX\) with a fixed \(C\) larger than twice the degree of \(\omega\) on the fixed fine curve plus 2. Then \(K\ge r_p\) for \(X\le p\le2X\) since the supersingular divisor has degree \((p-1)\deg\omega\). The unconditional contribution of (6) summed over good split primes through \(4s\) has logarithm of order \((K+1)s^2\log s\): use \(1/(d_p+1)=4/(p+3)\), the elementary floor error \(O(s)\) per prime, and the prime number theorem in the fixed progression \(1\bmod4\). Both it and the upper bound (1) have order \(X^3\log X\). The exact marked summand in (2) supplies at most \(O(X)\) logarithmic weight from a dyadic window. The estimates here do not control the remaining quotient to that accuracy.

## One simultaneous supersingular polynomial and a smaller determinant

There is also a common integer using only \(O(X)\) columns in a dyadic window. For integer \(X\ge2\) let \(\mathcal P_X\) be the permitted study primes in \([X,2X]\) on the fixed old ray, regardless of the values of their original derivatives. If the set is empty put \(C_X=1\). Otherwise choose \(d_X=1+\max_{p\in\mathcal P_X}r_p\). Each polynomial \(A_p(Y)\) above is rational over \(\mathbf F_p\): \(P\in\mathbf Z[J]\), and Frobenius permutes the distinct supersingular \(j\)-invariants and therefore their distinct \(P\)-values. Prescribe
\[
       C_X(Y)\equiv A_p(Y)\{Y^{d_X-r_p}+A_p(0)^{-1}\}\pmod p
                   \quad (p\in\mathcal P_X).                                \tag{8}
\]
The right sides are monic of degree \(d_X\), with constant 1. Choose the leading and constant coefficients exactly 1 and, for each intermediate coefficient, the centered Chinese remainder lift modulo \(\prod_{p\in\mathcal P_X}p\). The resulting single polynomial over \(\mathbf Z\) has degree \(O(X)\) and \(\log\|C_X\|_1=O(X)\), by the degree bound above and \(\sum_{p\le2X}\log p=O(X)\). It takes the exact value 1 at \(y=0\) in characteristic zero. Its definition is independent of the bad-prime subset being tested.

For \(s=X\), form the columns
\[
      h C_X(y)\Theta_r,\quad 1\le r\le s;\qquad
      \operatorname{KS}^{-1}(y^j\eta_\nu),\quad
                   0\le j\le \deg C_X+C_0,\ \ 1\le\nu\le e.                 \tag{9}
\]
Choose the same clearing factor with \(K=\deg C_X\) and the fixed \(b_0\). Distinct weights and (3) again yield independent columns. The coefficient bound (5) picks up at most \(O(X)\) from \(\log\|C_X\|_1\): expand the polynomial against \((y\Delta^d)^j\) and retain the remaining fixed powers of \(\Delta\). No new denominator occurs. The same Wronskian cutoff and first independent rows define a nonzero integer \(\mathcal E_i(X)\) of log absolute value \(O(X^2\log(2+X))\).

For every good Gaussian-split prime \(p\), including those outside \(\mathcal P_X\), set \(J'_p=\sum_{r=1}^X\lfloor r/(d_p+1)\rfloor\). The entire displayed integer is divisible by \(p^{[F:\mathbf Q]J'_p}\) by (6). For each \(p\in\mathcal P_X\),
\[
        v_p(\mathcal E_i(X))\ \ge\ [F:\mathbf Q]J'_p+1+{\bf1}_{B_i=0}.        \tag{10}
\]
Indeed (7) divides the single principal column by one additional \(p\). After division it represents the same fixed unit times \(\operatorname{KS}(hD_i)C_X(y)\) in the unmultiplied Fourier frame. By (8) there is no supersingular pole. The total residue at the original marks is exactly \(B_i\) because \(C_X(0)=1\), and the cusp pole bound gives the full comparison space (3). Membership there is therefore equivalent to \(B_i=0\). This produces the last independent kernel vector of (10) after all unconditional divisions. The smaller matrix trades the \(K-r_p\) automatic geometric relations in (2) for a common polynomial that clears all the relevant poles in advance. Its unconditional logarithmic divisibility is of order \(X^2\log X\); the additional marked contribution is bounded above by \(\sum_{X\le p\le2X}\log p=O(X)\). No estimate for the remaining quotient on this latter scale follows here.
