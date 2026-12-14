# R4631 — Discrete cuspidal spectrum at the critical exterior primes of the integral Fermat heat product

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-discrete-cuspidal-spectrum-at-the-critical-exterior-primes-of-the-integral-fermat-heat-product.md)。以下保留全部证明正文。

# Discrete cuspidal spectrum at the critical exterior primes of the integral Fermat heat product

Fix one of the marked norm-one rows $V_q(m)$ for $q=19,37$ and all its marked levels, and use the integral product $Z(Y)$, coefficients $c_m(Y)$ and multiplier $A(Y)=3^{h_Y}$ of [the heat estimate](../notes/2026-12-14-a-bounded-total-exterior-height-per-unit-of-the-original-fermat-hecke-multiplier.md). We calculate a mean square at the primes $s\asymp Y$ that contribute to its actual denominator. The calculation retains the signed sum over all shell multipliers. Both the marked levels and their exponents are fixed before $Y$ tends to infinity.

**Proved.** The entire continuous automorphic spectrum contributes $o(Y^2)$ in the sum of absolute exterior valuations, including at the critical primes. For the discrete spectrum the critical prime mean square is the integral of an explicit nonnegative function (3). For a fixed marked input there is a dichotomy. Either that function vanishes almost everywhere and $h(Z(Y))=o(Y^2)$, or $\liminf_{Y\to\infty} h(Z(Y))/Y^2>0$. Here $h$ is the ordinary absolute logarithmic height of the integral product. The second alternative can already be detected on one compact interval of $s/Y$. The result identifies which actual cuspidal contributions have to cancel to improve the order of this height. We do not assume their vanishing.

## The variable at a critical prime

Index the finitely many terms in the full split-valuation formula by $i$. Denote their fixed scalar, index, theta character, dilated weight-one forms and weight-minus-one input by $c_i,L_i,C_i,F_i,B_i,H_i$, respectively. Thus $H_i=\overline{(L_i f_0^{[M]}(L_i z))^\#}\,B_i^\#$, with the same finite translations if there is an old residue projection. All multiplicities, the two $q$ charts, and both old $3$ masks belong in this list. Finite fixed integral Hecke filters act on the list before any norm is taken. They can increase both the level and the numbers $L_i$. The characters $C_i$ are finite-order Hecke characters of $K=\mathbf Q(\omega)$ on the theta side of the valuation formula. At a good split $s=\lambda\bar\lambda$ set $\Delta_i(\lambda)=C_i(\lambda)-C_i(\bar\lambda)$. Swapping the marked place changes all signs simultaneously. Write
$$
 J_{i,v}(U)=\int_0^1 U(x+iv)F_i^\#(x+iv)\,dx .
$$
With $t=s/Y$, the rescaled prime term is
$$
 P_s(t)=\sum_i c_i L_i\Delta_i(\lambda)
                   J_{i,t/L_i}(T_s^{\rm u}H_i).                         \tag{1}
$$
We set it to zero at inert $s$ and omit the finitely many bad $s$. The choice of coefficients $c_i$ is for the valuation at one of the two split places, before multiplying by $\log s$. In degree two the height is half the sum of the absolute valuations at one prime in each split pair times $\log s$.

In fact the real heat with native multiplier $S_Y=\sum a_m^2 e^{-4\pi m/Y}$ has normalized signed exterior divisor, in weighted $\ell^1$ and on every compact subinterval of $0<t<\infty$, equal to $(P_s(s/Y)/s)_s+o(1)$ after division by $Y^2$. This follows from (4)–(8) of the heat estimate. The omitted prime powers with exponent at least two and the omitted Hecke branches converge to zero in weighted $\ell^1$ by the summable bounds there. For the integer product multiply the leading vector by $u_Y=A(Y)/S_Y\in[1,3)$; rounding, the cutoff and the final correction at $m=1$ together contribute $o(1)$. The normalized absolute mass of the true product outside a compact $[a,b]$ is $O_{V,M}(a^\delta+e^{-c_{V,M}b})$ as $a\downarrow0$, $b\uparrow\infty$. These conclusions control the total exterior height. A mean square below concerns the leading vector (1); no prime-by-prime mean-square assertion about the rounding error is needed.

## Removal of the continuous spectrum before taking absolute values

Put the fixed forms on a common congruence space, allowing its finitely many character sectors. On any $0<a\le t\le b<\infty$, $U\mapsto J_{i,t/L_i}(U)$ is a continuous family in the dual of a fixed sufficiently high invariant Sobolev space. The family is norm-continuous: the horizontal loops lie in a compact set, and a bound for one additional invariant derivative bounds the change under moving the loop. Give the Sobolev norm by powers of the Casimir on the fixed weight and finite level, with a positive shift if needed. Its dual Riesz representatives form a compact set in the corresponding Hilbert realization.

The weight excludes the one-dimensional residual spectrum. In each continuous channel the eigenvalue of $T_s^{\rm u}$ is $\xi_1(s)s^{iv}+\xi_2(s)s^{-iv}$, with $v\in\mathbf R$, finite characters $\xi_j$ and a constant multiple of Lebesgue Plancherel measure in the unitary induced model. Old multiplicities form a finite-dimensional fiber. See M. Young, [*Explicit calculations with Eisenstein series*](https://arxiv.org/abs/1710.03624), especially Sections 4 and 6. Pair the transform of the continuous part of $H_i$ with the Sobolev dual representative. Cauchy–Schwarz gives an $L^1(dv)$ function, and norm continuity gives a compact family in $L^1$ as $t$ ranges over $[a,b]$. The Riemann–Lebesgue lemma, uniformly on this compact family, gives
$$
 \sup_{a\le t\le b}
       |J_{i,t/L_i}(T_s^{\rm u}H_{i,\rm cont})|=o(1)
                    \qquad(s\to\infty).                                \tag{2}
$$
The finite character factors have absolute value one. In particular the continuous contribution on each compact band is small even if an independent sign is chosen at every exterior prime. For the full tails the same estimates as (6)–(8) of the heat estimate apply to $H_{i,\rm cont}$. Its pairing with the cuspidal $F_i^\#$ is zero by spectral orthogonality, Sobolev projection is bounded, and all continuous Hecke eigenvalues have absolute value at most two. Thus its contribution on the entire prime range is $o(1)$ in the normalized leading divisor. In particular the argument removes even continuous pieces of individual inputs with nonzero constant Fourier coefficients at a cusp.

## A prime mean square with the original old sum

Let $\tau$ range over cuspidal isotypes over $\mathbf Q$ occurring in the fixed unitary weight-minus-one spaces. Write $H_{i,\tau}$ for the full orthogonal isotypic projection, including the old vectors. Let $[\Pi]$ denote the vector of cuspidal multiplicities of an isobaric representation over $K$, with the cuspidal representations an orthonormal basis. Unitary idele class characters are included as degree-one basis elements. For $c$ the nontrivial automorphism of $K/\mathbf Q$ put
$$
 \mathcal D(t)=
  \sum_{\tau,i} c_i L_i J_{i,t/L_i}(H_{i,\tau})
   \left([\operatorname{BC}_K(\tau)\otimes C_i]
                  -[\operatorname{BC}_K(\tau)\otimes C_i^c]\right).
$$
Take the limit of simultaneous finite cuspidal spectral truncations in $L^2([a,b],dt/t;\ell^2)$ for every compact interval. Then
$$
 \boxed{\displaystyle
 \lim_{Y\to\infty}\ 
     \sum_{aY<s\le bY,\ s\ {\rm split}}
       \frac{\log s}{s}|P_s(s/Y)|^2
        =\frac12\int_a^b\|\mathcal D(t)\|_2^2\,\frac{dt}{t}.}           \tag{3}
$$
In particular the factors $c_iL_i$, at their actual arguments $t/L_i$, are added before squaring for each common constituent. Increased old levels may change this function; no level-independent bound on the entire right side is asserted.

Here are details of prime orthogonality. For a finite truncation the Hecke operator at good $s$ acts on the full $\tau$ space by its unitary trace. The value $\lambda_\tau(s)\Delta_i(\lambda)$ is exactly the difference of the two base-change traces with the twists displayed above. We use quadratic base change in R. Langlands, [*Base Change for GL(2)*](https://publications.ias.edu/rpl/section/23), 1980. Apply the prime ideal theorem for the products of traces of the finitely many resulting cuspidal constituents over $K$. Its Gram matrix is identity on inequivalent constituents and identity pairing on duplicates. For clarity, for any fixed complex coefficients $d_\sigma$ use the logarithmic-derivative Dirichlet series of the Rankin–Selberg pairs with coefficients $d_\sigma\bar d_{\sigma'}$. Outside a fixed finite set its coefficients are $\log N\mathfrak l$ times
$|\sum d_\sigma\operatorname{tr}(\operatorname{Sat}_\sigma(\mathfrak l)^k)|^2$ at prime ideal powers. The series is holomorphic at $\Re s=1$ away from $1$ and at $1$ has principal part $\sum|d_\sigma|^2/(s-1)$, by the simple-pole criterion and nonvanishing there (F. Shahidi, *On nonvanishing of L-functions*, Bull. AMS 2 (1980), 462–464). All constituents have trivial positive-real central exponent. In the dihedral base change split into two conjugate characters their radial exponents agree and their product has exponent zero. Consequently there are no extra poles from imaginary norm twists. Finite Euler deletions preserve these assertions. Wiener–Ikehara and polarization give the fixed-constituent asymptotic. The contribution of powers $k\ge2$ is $o(x)$ by the unramified bound $|\operatorname{Sat}|\le (N\mathfrak l)^{7/64}$ inherited by quadratic base change, also at the inert primes. Degree-two primes can be deleted for the same reason: their number through norm $x$ is $O(\sqrt x)$ and each squared trace is $O(x^{14/64})$. The two degree-one primes at split $s$ have opposite signed values and equal squares, giving the factor $1/2$. Step approximation in $t$ and partial summation give (3) for a finite truncation, including complex cross coefficients.

To pass to the full spectrum, for every smooth vector $U$ on the fixed space and any fixed compact $[a,b]$ use
$$
 \sum_{aY<s\le bY}\frac{\log s}{s}
 |J_{i,s/(YL_i)}(T_s^{\rm u}U)|^2
       \ll_{a,b,V,M}\|U\|_{\mathrm{Sob},d}^2 .
$$
The compact horocycle family is Sobolev bounded. The squared version of the dyadic bound proved before (6) in the heat estimate follows by integrating the polynomial-conductor Rankin–Selberg prime second-moment bound against the squared spectral transform of $U$. Increasing the fixed order $d$ absorbs this polynomial. Thus a smooth spectral tail tends to zero uniformly in this prime mean square. Applying the finite-truncation identity to differences proves existence of the stated $L^2$ limit for $\mathcal D$. Equation (2) removes the continuous part.

To obtain the height dichotomy, finite truncations of (1) have bounded prime fourth moments on $[a,b]$. Indeed the coefficients there are bounded and for each fixed $\tau$ one has $|\lambda_\tau(s)|^4\ll 1+|\lambda_{\operatorname{Ad}\tau}(s)|^2$. This follows from the unramified identity $\lambda_{\operatorname{Ad}\tau}(s)=|\lambda_\tau(s)|^2-1$. The adjoint lift is unitary isobaric by S. Gelbart and H. Jacquet, [*A relation between automorphic representations of GL(2) and GL(3)*](https://doi.org/10.24033/asens.1355), 1978. Apply the diagonal Rankin–Selberg upper bound to each fixed constituent and Cauchy–Schwarz to their sum. The finite fourth moment plus the preceding uniform $L^2$ approximation implies uniform integrability of the squares of (1) in the limit $Y\to\infty$: first approximate with arbitrarily small $L^2$ error, then truncate the approximant in value. Equivalently, on any subset of prime mass $\eta$, its squared contribution is bounded by twice that error squared plus $O_{\rm approximant}(\sqrt\eta)$. The prime measures $\sum_{aY<s\le bY}(\log s)/s$ have bounded mass. Hence if the mean square limit is positive then the prime $L^1$ norms have positive liminf; an $L^1$-vanishing subsequence would converge in measure and, by uniform integrability, in $L^2$. If all compact mean squares vanish, Cauchy–Schwarz gives convergence to zero in $L^1$ on compacts and the small and large prime tail bounds give the same for the whole normalized leading divisor. The integral rounding errors are already controlled in weighted $\ell^1$. This proves the dichotomy for $Z(Y)$ itself.

## The integer and its precision at the marked primes

For the six-factor test at a single study prime $p$ and depth $t_0\ge7$, in the vanishing case the original local inequality on this product is
$$
       Z(Y)^{p-(\frac{-3}p)}\equiv1\pmod{p^{2t_0-12}} .
$$
The good-index test is multiplied by its actual $a_m$ with all old markings held fixed; the integral combination preserves this depth. This is the [split and inert six-factor test](../notes/2026-12-14-the-same-six-global-fermat-products-detect-the-original-derivative-at-every-large-split-or-inert-prime.md), with its tame exponent intact.

For the [simultaneous tame-cleared interval row](../notes/2026-12-14-a-common-norm-one-fermat-product-with-trivial-tame-residues-on-an-entire-interval-of-split-and-inert-primes.md), let $k$ be its even inert depth, $k_r\in\{k,k+1\}$ its split depths, $C$ the exact total $11$-valuation of the foreign multipliers, and $j=C+k$ its witness parameter. At every selected place the finite residue of every retained good-index term is one. The foreign multiplier is $a_m$, including in the witness congruence modulo $11^{2j}$. Thus in the vanishing cases the original integral $Z(Y)$ satisfies
$$
 v_r(Z(Y)-1)\ge k\quad(r\ {\rm inert}),\qquad
 v_r(Z(Y)-1)\ge k_r-3\quad(r\ {\rm split}),\qquad
 v_{11}(Z(Y)-1)=j+C .
$$
The last equality follows from $j+C<2j$ and $A(Y)=3^{h_Y}$ being a unit at $11$. The integer $(ca-\overline{ca})/\sqrt{-3}$ associated to $Z(Y)=ca/\overline{ca}$ in the interval result therefore gives the **undivided** inequality
$$
 h(Z(Y))\ \ge\
 k\sum_{r\in S_i}\log r+
 \sum_{r\in S_s}(k_r-3)\log r+(j+C)\log11-\log2 ,
$$
where $S_i,S_s$ are the selected vanishing primes. Indeed $2h(Z(Y))=\log N(\operatorname{den} Z(Y))$ and the witness makes the integer nonzero. The same argument applies with the specified native multipliers for any additional filters only when they preserve its witness. The factor $3^{h_Y}$ changes none of these guaranteed depths at primes greater than three. For fixed markings even the first alternative $h(Z(Y))=o(Y^2)$ permits this fixed lower bound. To force nonvanishing by comparing heights requires an upper bound for the integral product below the displayed lower bound on a sequence of growing marked sets, with its actual levels and scales controlled.
