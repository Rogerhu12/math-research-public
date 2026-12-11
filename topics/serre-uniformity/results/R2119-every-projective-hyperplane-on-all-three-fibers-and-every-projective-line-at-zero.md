# Every projective hyperplane on all three fibers and every projective line at zero

Assume the double-zero hypotheses of [the endpoint true pole estimate](R2119-divided-powers-beyond-the-coefficient-prime-and-the-endpoint-dispersion-of-true-poles.md) and [the two elliptic fiber estimates](R2119-large-taylor-orders-at-the-two-elliptic-fibers.md). Use $J=A/B$, $T=A-1728B$, $H=h(J)$, with the same charts and residue exponent vectors $\theta$ in dimension $d=3$ for $B,T$ and $d=4$ for $A$. At $B$ allow also zero coordinates and the zero vector. At $A,T$ take $q\nmid6p$. Write $w_q=v_q(U)\log q$ for $U=B,T,A$ respectively.

**Theorem.** In any fixed chart and for any nonzero $a\in\mathbf F_p^d$,
$$
                       \sum_{\theta\cdot a=0} w_q\ll H/p .             \tag{1}
$$
There is no dependence on the size of a lift of $a$. At $U=A$, for any two-dimensional subspace $W\subset\mathbf F_p^4$,
$$
                \sum_{\theta\in W^\perp}w_q
                    \ll \frac{H}{M},\qquad
              M=\min\{p^2,p^{-1}(p^3H/\log p)^{3/7}\}
                         \gg p^{9/7}.                               \tag{2}
$$
Each sum uses the rational primes where any of the places under consideration realizes the specified condition, counting such a prime once. The zero vector belongs to all the conditions.

In particular $o(p)$ arbitrary hyperplanes cannot cover a positive proportion of the mass in any of the three fibers, even when chosen after the point. At zero the same holds for $o(M)$ projective lines. For any fixed positive integer $k$ one may choose $k$ vectors on each main set so that any at most $d$ chosen vectors on that fiber are independent. In fact sampling independently with the prime weights on one such main set in a chart of mass $\gg H$ gives this property with probability $1-O_k(1/p)$, by testing the span at each extension of a tuple and taking a union bound. Here choose one vector per prime. The total main masses are from [the simultaneous splitting theorem](R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors.md).

## 1. A common rank calculation on a whole hyperplane

Take as exponents the $p$ centered integral representatives of the multiples of $a$. All have norm at most $p/2$ and their columns are the same centered series as in the two endpoint proofs. At every prime in (1) they evaluate to the actual monomials in the chosen $p$-th roots, since their residues are one. This remains true for sums of exponents and for adding any element of $p\mathbf Z^d$.

In an elliptic chart take an embedding over $p$ where the linear slope on $a$ is nonzero modulo $p$. The conjugate rows span by §1 of [the elliptic chart calculation](R2119-superlinear-dispersion-at-both-elliptic-fibers-including-the-phase-classes.md) and separability, also modulo all sufficiently large primes. The $p$ colors are then distinct. At $z=px$ the coefficient of $x^j$ multiplied by $j!$ reduces to the $j$-th power of the color for $0\le j<p$ by §3 of the two elliptic fiber estimates. Vandermonde gives full rank through $p-1$.

At the cusp let $a=(a_1,a_2,a_3)$. If $a_1=a_2=0$, the columns are powers of $(1-\lambda)^{1/p}$. In parameter $\lambda$ they have rank $p$ through order $p-1$, by Vandermonde on the exponents in characteristic zero using the binomial polynomials. The actual valuation of $\lambda$ is $n_q/2$ where $n_q=-v_qJ$. We can translate by a multiple of $p e_3$ here, with $e_i$ the coordinate vectors.

Otherwise choose one of the two embeddings of the Eisenstein field for which
$$
                  (1-\omega)a_1+(1-\omega^2)a_2\ne0\bmod p .
$$
The two rows have nonzero determinant away from three. Again all $p$ colors are distinct. With the cusp parameter of the endpoint true pole proof, (3) there gives rank $k+1$ through order $2k$ on the even rows for every $0\le k<p$. Thus the ordinary vanishing orders of the characteristic-zero span have positive lower density in each prefix through $p$, after including a formal order one. We can adjoin the columns of $p e_1,p e_3$: the first minus one has order two and the second minus one has order three. Their use does not require any independence of the centered representatives over $\mathbf Q$. The prefix sumset argument of §3 there gives full rank on orders $0,2,3,\ldots,p$ using bounded products. Every exponent still has norm $O(p)$ and reduction in the line spanned by $a$.

## 2. Two independent relations at zero

Use the exponent box
$$
             \mathcal A=\{v\in[-L,L]^4\cap\mathbf Z^4:\bar v\in W\},
        \qquad L=\lfloor c(pM)^{1/3}\rfloor
$$
with $c>0$ small enough, so $L<p/2$. By pigeonholing differences in the $p^2$ cosets, $N=|\mathcal A|\gg L^4/p^2$. Choose an embedding for which the linear log coefficient is nonzero on $W$, using the same conjugate rows. The color fibers in $W$ are now of cardinality at most $p$, since the kernel on this two-dimensional rational residue space has dimension at most one. As reduction is injective on the box, the small-color calculation of §§2–3 of the two elliptic fiber estimates applies directly. In detail, for any $s\le N$ columns one retains $\gg s$ after capping each color at a small constant times $p$. The relative columns at that color give independent polynomial reductions after rescaling, and derivative evaluations of orders below $p$ at the distinct colors give rank $\gg s$ through order $O(s)$. The linear slope is rationally independent in characteristic zero, so order one is available. The prefix argument gives full Taylor rank through $N$ using exponents of size $O(L)$ still reducing into $W$.

Use just the orders through $n=\lfloor c' L^4/p^2\rfloor\le N$, with small fixed $c'>0$. We have
$$
            n\ll p^2,\qquad n^2\log p\ll c^7 LH/p,\qquad
                           np/L\asymp M .
$$
Here the known bound $H\gg p^{7/3}\log p$ gives $M\gg p^{9/7}$ and ensures that $n$ grows.

## 3. One global test for each specified subspace

In §1 use $L=p$, $n=p-1$, so $n^2\log p=o(LH/p)$ by the same height lower bound. In both sections translate the exponent set by a sufficiently large fixed multiple of an allowable exponent of length between $L$ and $2L$, available as $p e_i$ in §1 and by taking multiples of a nonzero box vector in §2. Take $i=3$ when working in $\lambda$. The valuation rows of the cited endpoint proofs then give valuation at least $Ln_l/p$ on **every** translated monomial at some place over each true pole $l$. Translation preserves the ranks since the multiplier is an invertible series and in the ordinary cusp parameter it has no linear term.

As in §4 of both endpoint proofs, solve on a full minor to cancel the constant one through order $n$. The joint coefficient height including one is $O(n^2\log p)$ over the fixed coefficient field. At the actual roots the resulting expression with one is nonzero by the translated valuations and $\log B\sim H$, choosing $c$ small in §2. Its height is $O(LH/p)$. At all contributing primes in the specified set it has valuation at least $(n+1)v_q(U)/6$ less the local coefficient loss. The normalized losses sum to $O(n^2\log p)$. The same expression serves the entire set, so summing and using the product formula in bounded degree gives total weight $\ll LH/(np)$. This proves both bounds.
