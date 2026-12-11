# A polynomial Runge bound independent of the sizes of the detecting character orbits

**Theorem (proved).** Let $p\equiv3\bmod4$ be a sufficiently large nonsplit-normalizer prime for a non-CM curve with **odd integral** invariant $J$. Use the computable test (1) of [the splitting theorem](R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point.md). Suppose it gives at least two Frobenius orbits, or a single orbit with zero bit in (3) there. Then
$$
                             \boxed{\ h(J)\ll p^8\log p.\ }              \tag{1}
$$
The constant is absolute and effective. No bounded divisor of $(p-1)/2$ is required. In particular the degree $2^f$ of the simultaneous rational lift does not enter the bound. The hypothesis is a finite-field condition on $p$ alone: with only one orbit it is self-inverse, so its bit is independent of the real type. That at least one orbit exists was proved in the splitting theorem.

We give the quantitative argument including the case when the auxiliary function vanishes at the putative point.

## 1. One square root over the cusp field

Use $X=X_{\rm ns}^+(p)$, $F=\mathbf Q(\zeta_p)^+$, $s=[F:\mathbf Q]=(p-1)/2$, and $D=ps=\deg(j)$. At all $s$ cusps, which are defined over $F$ and permuted freely by $\operatorname{Gal}(F/\mathbf Q)$, use a Tate parameter $w$ over $F$ with $w^p=Q$, where $Q$ is the Tate parameter on the $j$-line. See [the cusp and sheet calculation](R2119-a-rational-conic-pullback-and-a-trace-separating-every-geometric-sheet-at-the-first-correction.md) and §1 of [the leading coefficient calculation](R2119-all-simultaneous-quadratic-lifts-from-the-sylow-two-quotient-still-have-one-rational-cusp-orbit.md). At the real cusp $c$ of the actual path take the real parameter. In proving a polynomial bound we can assume $H=\log|J|$ exceeds a sufficiently large absolute multiple of $p\log p$. Then $P$ is in this cusp neighborhood and
$$
                            -\log|w(P)|=(H+O(1))/p.                    \tag{2}
$$

By §§2–3 of the splitting theorem there is a product $W$ of distinct adjacent signed ratios $R_i$ (take binary representatives of the exponents) such that $W$ has even order at $c$, odd order at another cusp, and
$$
                           W(P)/\lambda\in F^{\times2},\qquad
                           \lambda=\operatorname{lead}_c(W).
$$
The leading coefficient is an ordinary unit: in odd color order each half color has exactly one opposite pair on the distinguished line, and the sine factors have identical order at the unique prime over $p$. In particular the square root $Z$ on
$$
                              Z^2=W/\lambda
$$
is defined on a geometrically connected double cover $Y$ of $X_F$ and gives a lift $\widetilde P\in Y(F)$ with $Z(\widetilde P)$ an ordinary unit. At $c$ there are two $F$-rational branches, with leading coefficients $\pm1$. Keep the branch containing $\widetilde P$ in the analytic neighborhood and designate the other as the only allowed pole. Over every other cusp we keep both branches, allowing half-integral exponents in the base parameter. The prescription is on the curve over $F$, so we only need one quadratic extension even when a simultaneous rational construction has large degree.

## 2. Expansions with uniform bounds

Let $t$ be the rational trace in the cusp and sheet calculation. Its order at each cusp is $-k$ with $k=(p^2-1)/24$, and $1,t,\ldots,t^{D-1}$ are independent over $F(j)$. For a large absolute constant $C_1$ put
$$
           L=\lceil C_1 p^4\rceil,\qquad
           A=\lceil8s(L+1)/p\rceil,\qquad K=pA+L .
$$
Use the $2D(A+1)$ independent monomials
$$
                   j^a t^b Z^\delta,\qquad 0\le a\le A,\quad
                            0\le b<D,\quad 0\le\delta\le1 .              \tag{3}
$$
They have no poles off the cusps. At each cusp the pole order in $w$ of $t^b Z^\delta$ is at most $L$. Indeed $Dk=O(p^4)$ and each $R_i$ has order $O(p^2)$ by the Bernoulli sum for each half color of size $p+1$, so $W$ has order $O(p^3)$. The pole order in $w$ of (3) is at most $K=O(p^5)$.

Here are coefficient bounds used in the linear algebra and evaluation. At $c$ expand in $w$ with either sign of the series of $Z$. At any other cusp one can factor off a square root of the constant leading coefficient of $W/\lambda$ from all terms containing $Z$. In these stripped series the coefficients lie in $F$, and at each embedding the coefficient of exponent $l\ge-K$ in (3) has absolute value at most
$$
                       \exp(C_2(K+|l|)\log p).                          \tag{4}
$$
The same estimate holds with the constant square root restored. For $|l|\le 2K$ all stripped coefficients have a common rational integer denominator of logarithm $O(K\log p)$. The exponents can be half-integral in a ramified branch.

For details, the Siegel products with their monomials and initial factors removed are products of $1-\zeta_p^i w^n$ for $n\ge1$, with integer powers. Changing the parameter by a $p$-th root does not affect these estimates. For $R_i$ one may first use $R_i^p=Y_i$ from [signed descent](R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md). The normalized products for $Y_i$, $W^p$ and the line product defining $t$ have total absolute exponents at each index bounded by a fixed power of $p$ by counting the factors. The two terms of $t$ have initial coefficients of modulus at most $p$ at every embedding, integral by the exceptional sine product. For the leading factors of $W$ and their inverses, the bound $\exp(O(p\log p))$ follows by comparing at most $2s$ nonzero sines, each of absolute size between $c_1/p$ and 2. The same holds for $\lambda$.

Taking $|w|\le p^{-C_3}$ for an absolute sufficiently large $C_3$, the sums of the logarithms after removing the leading terms are bounded by an absolute constant by geometric summation. The power series for $w^p j$ is integral and bounded on this disk by the usual series for $E_4^3/\Delta$. Removing separately $w^{-pa}$, $w^{-kb}$ and the leading power for $Z^\delta$ leaves bounds $\exp(O((A+D+p)\log p))$ for the monomials. Cauchy's coefficient bound gives (4), as the removed exponent has absolute value $O(K)$ (including possible zeros of $Z$). For integrality, extract the normalized root for $Z$ by the binomial series with exponent $1/(2p)$ from the series for $W^p$ after stripping its initial term. Up to index $O(K)$ a common denominator divides $(2p)^{C_4 K}(C_4 K)!$ for a sufficiently large absolute integer $C_4$. The line product defining $t$ itself uses integral powers and its two initial terms are integral. This proves all the asserted coefficient bounds.

## 3. The auxiliary function

Seek a linear combination $f$ of (3) over $F$ vanishing at all kept places. Impose at $c$ on the kept branch vanishing through exponent zero inclusive, at most $K+1$ equations. At each other cusp impose vanishing through zero separately on the terms without $Z$ and the stripped terms with $Z$. Each group uses at most $K+1$ equations, and this implies the required vanishing for either choice of the root. Thus the number of variables $V$ and the upper bound $U$ on equations over $F$ satisfy
$$
                 V=2sp(A+1),\qquad U=(2s-1)(K+1),\qquad
                       V-U\ge pA-2s(L+1)>0,\qquad
                       V/(V-U)\ll p .
$$
We can choose nonzero coefficients collectively in $\mathcal O_F$ with every conjugate bounded by $\exp(O(pK\log p))$. To see this explicitly, the elements $\zeta_p^i+\zeta_p^{-i}$ for $1\le i\le s$ are an integral basis: in the full cyclotomic ring use the basis $\zeta_p,\ldots,\zeta_p^{p-1}$ and take invariants. Write the variables in this basis, clear the common denominator and expand into $sU$ integer equations on $sV$ variables. The entries have logarithm $O(K\log p)$ by (4): in the full ring the integral coordinates are recovered by finite Fourier inversion on all embeddings, taking the constant coefficient zero (subtract the zeroth Fourier coefficient). Multiplication by a basis vector costs only a bounded factor in the embedding bound. The elementary box pigeonhole bound now gives the assertion: coefficient vectors in $[0,B_1]^{sV}$ have at most $(1+2sV B_1\exp(O(K\log p)))^{sU}$ outputs, so the difference of two equal outputs suffices with $\log B_1=O(pK\log p)$.

Independence in (3) makes $f$ nonzero. Its only possible pole is the omitted branch at $c$, of order at most $K$. In particular its positive order $h$ on the kept branch of $c$ is at most $K$ by degree of a principal divisor.

## 4. Simultaneous smallness and the zero case

The value $f(\widetilde P)$ is an algebraic integer of $F$: $J$ is an integer, $t(P)$ is an integer by [the norm minus p theorem](R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md), and $Z(\widetilde P)$ is a unit. For each embedding apply it to the functions and the lifted point. The underlying rational point $P$ is unchanged, hence still approaches $c$ in the fixed complex curve. Under the identity we kept its branch. Under any other embedding the only allowed pole is above a different cusp because the action on the original cusps is free. Thus the expansion at $P$ for every conjugate has first possible exponent at least $1/2$. By (4) and the coefficient bound for $f$, every conjugate has absolute value less than one if $-\log|w(P)|>C_5 pK\log p$. The series bound follows by summing a geometric majorant, with the restored leading constants included. In that range $f(\widetilde P)=0$.

But on the kept branch at $c$ its nonzero coefficient of $w^h$ belongs to $F$ and has absolute value at least $\exp(-C_6 p^2 K\log p)$ by the common denominator, (4), and the nonzero integral norm after clearing the denominator. For the tail after division by $w^h$ the coefficient at index $i\ge1$ is bounded by $\exp(O((pK+i)\log p))$, since $h\le K$. Hence if $-\log|w(P)|>C_7 p^2 K\log p$ the leading term strictly dominates the tail, ruling out that zero. Together with (2) this gives $H\ll p^3K\log p\ll p^8\log p$.

This height bound still permits heights well above the known linear lower bound. It does not address every character configuration, even integral points, or arbitrary poles.
