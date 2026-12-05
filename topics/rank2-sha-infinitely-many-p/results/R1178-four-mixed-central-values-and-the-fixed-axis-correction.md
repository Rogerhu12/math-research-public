# R1178 — Four mixed central values of the original ray measure give a fifth-place congruence and a fixed nonzero axis correction

Use the notation of [R1173](R1173-the-original-fourth-harmonic-toric-measure-and-one-sided-katz-square.md). Fix $d=137$ or $219$, a sufficiently large split $p=\pi\lambda$ and the embedding with $v_\pi(\pi)=1$. Let $\omega$ be the Teichmüller character in this embedding, $\ell_p=\log(1+p)$, $t_r=(1+p)^r-1$, and $N=e_d\Omega^{-4}M_P M_{P,4}^{\#}$. The ordinary analytic function $N$ has coefficients integral in the unramified coefficient ring, $N(0)=0$, and $N'(0)$ differs from the original $M'_P(0)$ by an explicit unit.

For each unit slope $u\bmod p$ and each original old mark $y$ with $\xi_y\ne0$, take the unique norm-$p$ letter of R1173 and the two rows $(a,b)$ of $G=g_\alpha g_y^t$. Sum over both rows with the same real weight $w=\xi_y\epsilon_\alpha$. Define, for $0\le r\le4$,
$$
 X_r=2\sum_{u,y,\mathrm{row}}w\,\omega(u)^{-r}a^r b^{4-r},\qquad
 D=48X_1-36X_2+16X_3-3X_4 .
$$
The middle $X_2$ is the original $X_1(\omega^{-2})$ in R1173's conductor-index notation. Then
$$
 X_r=\lambda^5 N(t_r),\qquad X_0=0,\qquad
 D\equiv12\lambda^5\ell_p N'(0)\pmod{\pi^5}.                     \tag{1}
$$
In particular $v_\pi(D)<5$ if and only if $v_\pi(M'_P(0))<4$. This gives one same-degree test at four digits of the derivative. Every complex conjugate of $D$ has absolute value $O_d(p^3)$.

For each row on which $a,b$ are both units at $\pi$, take the ordinary $p$-adic logarithm, zero on Teichmüller roots, and set
$$
 L_{d,\pi}(p)=\sum_{u,y,\mathrm{unit\ row}} w\,b^4\log_p(a/b).
$$
Write $g_y=((A_y,B_y),(-\bar B_y,\bar A_y))$, $s_y=NA_y,\ t_y=NB_y$, and $F(v)=48v-36v^2+16v^3-3v^4$. The following fixed number is rational:
$$
 C_d=2\sum_{\xi_y\ne0}\xi_y
 \left\{\bar B_y^4\big(F(-s_y/t_y)-25\big)
       +\bar A_y^4\big(F(-t_y/s_y)-25\big)\right\}.
$$
The same global quartic $D$ satisfies
$$
 D\equiv24L_{d,\pi}(p)+\pi^4 C_d\pmod{\pi^5},\qquad
                      v_{101}(C_{137})=-4.                           \tag{2}
$$
Consequently, if $M'_{P_{137}}(0)=0$, then $v_\pi(L_{137,\pi}(p))=4$ at every sufficiently large such $p$. In fact the same conclusion holds whenever $v_\pi(M'_{P_{137}}(0))\ge4$. The choice of logarithm in this exact-depth conclusion is the one attached to the displayed connected Gaussian prime.

## Proof of the four specializations

Write $B_1(u)$ for the unit ray and $\nu=\mu_U\boxtimes\mu_U$. R1173 gives, for arbitrary coefficient vector $v=(v_1,v_2)^t$, the ray integral of $(v^t X)^4$. Polarize the degree-four polynomial in $v$, taking the coefficient of $v_1^r v_2^{4-r}$ divided by $\binom4r$. At the child the resulting numerator is twice the sum of $a^r b^{4-r}$ over the two true rows of $G$, because $U(0)=1$, its first three derivatives vanish, and $U^{(4)}(0)=2$. The parent subtraction is the similarly polarized old term and vanishes. Indeed
$$
 J_d[r,4-r]=e_d P^{(r)}(0)P^{(4-r)}(0)=0.
$$
Here $P(0)=0$ and $P(iz)=P(z)$ give $P^{(r)}(0)=0$ for $1\le r\le3$ as well. For the signed binary measure $e_d\mu_P\boxtimes\mu_P$, the same integral after summing the rays against $\omega(u)^{-r}$ is $\Omega^4 N(t_r)$ by the definition of $N$: on the units the weight is $y^4\langle x/y\rangle^r=x^r y^{4-r}\omega(x/y)^{-r}$. The unit-root factor in the ray formula is always $\lambda^{-5}$. This proves the first identity of (1), including the same choice of every dyadic sign. The old annular identity gives $M_P(0)=(1-\varepsilon_{d,p}/\lambda)P(0)=0$. This proves the strict equality $X_0=0$.

For $r=1,2,3,4$ apply the displayed four weights defining $D$. Their moments at powers $r^k$ are $12,0,0,0$ for $k=1,2,3,4$ respectively; the constant moment is $25$, multiplying $N(0)=0$. Modulo $\pi^5$ the value $N(\exp(r\ell_p)-1)$ is a polynomial in $r\ell_p$ of degree at most four, with linear term $r\ell_p N'(0)$. To see this directly, retain only the first four powers of the argument in the integral series for $N$ and use the first four exponential terms; $v_p(\ell_p^k/k!)\ge5$ for $k\ge5$, $p\ge7$. This proves the congruence. The factor $\ell_p$ has valuation exactly one. The weight is fixed and $|a|,|b|\le\sqrt{dp}$ at either complex embedding. The $O_d(p)$ terms and roots of unity have the asserted house bound, also after any Galois conjugation.

## Proof of the axis formula and its nonzero coefficient

At $\pi$ the image line of $G^t$ is $(u:1)$. Thus each row $(a,b)$ either consists of units with $a/b\equiv u\bmod\pi$, or consists of two multiples of $\pi$. On a unit row put $v=(a/b)/\omega(u)$. Since $v\in1+\pi\mathcal O_\pi$,
$$
 F(1+x)=25+12x-6x^2+4x^3-3x^4,\qquad
             F(v)\equiv25+12\log_p(a/b)\pmod{\pi^5}.
$$
This is an identity in the one specified local embedding. In $D$ the row contributes $2w b^4F(v)$. Subtract the constant $25X_0=0$ from the entire sum, including the singular rows.

Since $g_y^t$ is invertible at $\pi$, a singular row occurs just when the corresponding row of $g_\alpha$ vanishes mod $\pi$. For a norm-$p$ letter this forces it to be one of the two Gaussian axis letters: if $\pi\mid A,B$, the sum of the two norms after division by $\pi$ is one, and the case $\pi\mid\bar A,\bar B$ is its conjugate. The original primary quaternion normalizations put the odd real coordinate in $A$, hence $B=0$. These two letters are $\pm\operatorname{diag}(\pi,\lambda)$ and $\pm\operatorname{diag}(\lambda,\pi)$, both of sign one. Their overall signs drop from the fourth-degree expression. Each appears once for each old mark: its primitive unit slope comes from the opposite, nonsingular row. The entries of either old row are nonzero whenever $\xi_y\ne0$. For 137 an old axis has vanishing quadratic weight, and 219 is not a Gaussian norm because its 3-adic valuation is odd. Their finitely many old norm divisors can be excluded.

For the first axis the singular row after division by $\pi$ is $(A_y,-\bar B_y)$; the other row has ratio $B_y/\bar A_y$. Interchanging the axes interchanges the two old rows. Hence modulo $\pi$, the ratios of the divided singular row to the Teichmüller lift of its actual slope are respectively $-s_y/t_y$ and $-t_y/s_y$. The external factor $\pi^4$ already accounts for four places. The subtracted constants on these two rows and the unit-row expansion now give (2). Conjugating both old Gaussian entries permutes the old marks and preserves the complete old weight, by the reality and quaternion-unit symmetries used in the original Jacobi separation. Thus $C_d\in\mathbf Q$.

For $d=137$ use the original complete quaternion representatives with odd real coordinate of $A$, primary sign, and both coordinates of $B$ even. A denominator containing 101 must come from $s_y=101$ or $t_y=101$, since the nonzero norms sum to 137. As $4\mid t_y$, only $s_y=101,\ t_y=36$ is possible. Up to the already fixed central sign these are precisely
$$
        A_y=1\pm 10i,\qquad B_y=6,-6,6i,-6i.
$$
They occur as distinct original old directions. Equivalently, the complete norm-137 primary correspondence is bijective with its projective image directions, and these eight quaternions satisfy its parity convention. None of their old image coordinates is zero at 137. Their full weights have the same sign. Indeed the rotations $B\mapsto i B$ and simultaneous conjugation of $A,B$ preserve the original weight in the 137 row by the two explicitly proved symmetries of the [Jacobi separation](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md). One can also see that the quadratic weights are equal from $(101/137)=(36/101)=1$ and $(i/137)=1$. The two rotations and conjugation act transitively on these eight choices.

Since $F(1-137/101)-25$ has highest-denominator term $-3(137/101)^4$, the coefficient after multiplication by $101^4$ is, modulo 101, a nonzero common factor times
$$
       4\{(1+10i)^4+(1-10i)^4\}\equiv4\cdot16\ne0.
$$
Indeed $10^2\equiv-1\bmod 101$. No omitted directions have a denominator containing 101. This proves (2), and $\pi^4 C_{137}$ then has exact valuation four outside a fixed finite set of primes.

## All depths of the same partial-axis logarithm

For each unit slope $u\bmod p^j$, retain the complete original word $G$ of R1173 and its actual sign. For a row $R=(a,b)$ set $k=\min(v_\pi(a),v_\pi(b))$ (valuation of zero is infinite). We have $k\le j$: otherwise both entries of the corresponding row of $Gg_y^{-t}$ would be divisible by $\pi^{j+1}$, contrary to its Hermitian norm $p^j$. Define
$$
 L_j=\sum_{u,y,\mathrm{row}:\ k<j}\xi_y s_{u,y}\,b^4\log_p(a/b),
 \qquad L_0=0 .
$$
For $k<j$ both divided entries are units and $a/b\equiv u\bmod\pi^{j-k}$. Indeed the rows belong to the lattice $a\equiv ub\bmod\pi^j$ because the image of the primitive word transpose mod $\pi^j$ is this unit ray; divide by $\pi^k$ to get the conclusion. Thus $L_1=L_{d,\pi}(p)$.

At every $j\ge1$ one has
$$
 \lambda^{5j}\ell_p N'(0)\equiv
       2(L_j-\pi^5 L_{j-1})+\frac{\pi^{4j}}{12}C_d
                                          \pmod{\pi^{4j+1}}.           \tag{3}
$$
In particular for the 137 source with $N'(0)=0$,
$$
                  \pi^{-4j}L_j\equiv -C_{137}/24\bmod\pi
                                \quad\hbox{for every }j\ge1.           \tag{4}
$$
If $N'(0)\ne0$, then $v_\pi(L_j)=v_\pi(N'(0))+1$ for every sufficiently large $j$.

To prove (3), set $S_4(v)=\sum_{m=1}^4(-1)^{m-1}(v-1)^m/m=(F(v)-25)/12$. Choose any unit lift $t$ of each slope $u\bmod p^j$ and on its cell replace $y^4\log_p(x/y)$ by the homogeneous polynomial
$$
          Q_t(x,y)=y^4\{\log_p(t)+S_4(x/(ty))\}.
$$
For $\operatorname{ord}_\pi(z)\ge m\ge1$, the remainder in the four-term expansion of $\log(1+z)$ has valuation at least $5m$ for $p\ge7$. Indeed the $k$-th term for $k\ge5$ has valuation at least $km-v_p(k)\ge5m$. Hence the replaced integrand differs on its cell by a multiple of $\pi^{5j}$. The signed binary measure is integral. The full normalized integral is $\ell_p N'(0)$ because the derivative on the principal ray factor is integration against $h(x/y)$. Constants and signs are the same as in (1).

Apply the exact R1173 ray formula by linearity to $Q_t$, once for each child. The child term after multiplication by $\lambda^{5j}$ is $2\sum\xi_y s_{u,y} Q_t(a,b)$; the parent term is subtracted with the same normalization and the additional multiplier $\pi^4/\lambda$. At the child, every $k<j$ gives
$$
             Q_t(a,b)\equiv b^4\log_p(a/b)
                         \pmod{\pi^{4k+5(j-k)}}.
$$
Here $4k+5(j-k)\ge4j+1$. For $k=j$, invert the old matrix at $p$. A row of the norm-$p^j$ primitive new word is divisible by $\pi^j$; after that division its Hermitian norm is one. Its matrix is a Gaussian axis of length $j$. More explicitly it is the repeated pure Gaussian letter: the primitive graph omits backtracking, so for the axial image line the unique path is $j$ copies of the corresponding Gaussian letter. The primary sign has no effect in degree four, and every letter on this path has dyadic sign one. Conversely each of the two repeated Gaussian letters gives a unit slope after the fixed old matrix, exactly as at depth one. The two divided rows are the two original old rows. The leading term of $Q_t/\pi^{4j}$ on the singular row is $b'^4 S_4((a'/b')/u)\bmod\pi$ because $\log_p(t)\in\pi\mathcal O_\pi$. Their contributions are exactly $\pi^{4j} C_d/12$ modulo $\pi^{4j+1}$.

For $j\ge2$, each parent unit ray has $p$ unit children, all with the same reduction modulo $\pi^{j-1}$. A parent row with $k<j-1$ gives $b^4\log_p(a/b)$ plus an error whose valuation after multiplication by $\pi^4/\lambda$ is at least $4+4k+5(j-1-k)=5j-1-k\ge4j+1$. A parent row with $k=j-1$, including the external multiplier, already has valuation $4j$. Its $p$ normalized leading terms coincide modulo $\pi$, since the lifts $t$ have the same residue and $\log_p(t)\equiv0\bmod\pi$. Thus their sum contributes zero at the requested precision. The remaining parent main sum therefore carries factor $p\pi^4/\lambda=\pi^5$. For $j=1$ the polarized parent vanishes for every degree-four polynomial by the five mixed old moments established above. This proves (3). When $N'=0$, induction starting with $L_0=0$ proves (4), because $\pi^5 L_{j-1}$ then has valuation at least $4j+1$. For $t_0=v_\pi(N')+1<\infty$, (3) first gives $v_\pi(L_j)\ge\min(t_0,4j)$ inductively. Once $4j>t_0$, only its fixed integral term has valuation $t_0$, giving the asserted stabilization.

## A local check on spherical averaging

At a primitive norm-$p^j$ matrix $G$ in the chosen marking consider the finite function of one row that equals $\omega(a/b)^{-r}$ when $a,b$ are units and zero otherwise. Here $1\le r\le4$. Average this finite factor over the left action of $K_p=\mathrm{GL}_2(\mathbf Z_p)$ with total mass one, leaving the Archimedean polynomial in the theta datum unchanged. The new first row modulo $p$ is the product of a uniformly distributed nonzero vector by $G\bmod p$. Its left kernel is precisely one of $p+1$ projective lines. Outside that line the row has the original unit slope $u$. Its average is therefore exactly
$$
                       \frac{p}{p+1}\omega(u)^{-r}.
$$
The same holds when starting from the other row. If $G\bmod p$ is invertible instead, the $p-1$ unit slopes have equal multiplicity and their character sum is zero. Thus on primitive unit rays this finite spherical averaging restores the same complete angular weight on both Archimedean rows, including a row which had no unit restriction contribution before averaging. After normalization it recovers the complete mixed numerators in (1). In particular treating the exact four-per-step valuation of the partially restricted logarithm as the slope of this spherically projected coefficient would discard the axis correction. No overconvergence property of the partially restricted logarithmic kernel is required for (1)–(4).

The tame Fourier coefficients in (1) lie in the moving cyclotomic field $K(\mu_{p-1})$. Congruence (2) gives a fixed rational correction, while the unit-row sum ranges over norm $137p$ and its logarithms are taken at the specified $\pi$. Establishing the failure of the resulting exact-depth law for infinitely many different $p$ would suffice for the original question.
