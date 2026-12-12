# Small total height and a common collision set for all horizontal targets

Fix $p$ and a retained profile of [the horizontal theta theorem](R2119-uniform-theta-contact-and-the-horizontal-hyperelliptic-divisor.md). Use the open modular curve carrying the level-eight elliptic frame and the oriented Cartan graph, allowing all components obtained by changing the level pairing. Denote by $\mathcal T$ the set of geometric points of this curve at which at least one of the thirty-six theta-nulls vanishes, and put $e_m(x)$ equal to the order of the weight-eight form $s_m$ on the curve at $x$. Write $j_x$ for the source elliptic invariant at $x$.

**Theorem (proved).** With absolute constants, uniformly in the retained profile,
$$
             \sum_{x\in\mathcal T}\sum_m e_m(x)(1+h(j_x))
                                      \ll p^2\log(2p).             \tag{1}
$$
There is a set of rational primes $\mathcal B$, depending only on this modular family and with
$$
                     \sum_{q\in\mathcal B}\log q\ll p^2\log(2p),   \tag{2}
$$
containing every $q\nmid2p$ where, at some geometric specialization of any $x\in\mathcal T$, a mark with $e_n(x)=0$ becomes vanishing. In particular every specialization of a smooth hyperelliptic target to a product is included. The set is independent of the actual exceptional rational elliptic curve used to evaluate the profile.

## 1. The marked family and its norm polynomials

For clarity the level problem over $\mathbf Q$ can be written using an ordered basis of $E[8]$ and an endomorphism $u$ of $E[p]$ conjugate to the selected trace-zero nonsplit matrix. Its conjugacy orbit is the set of frames modulo the nonsplit Cartan, since this is exactly the centralizer. The graph uses the operator itself at $p$ and the identity at two. In particular no primitive $p$th root of unity is needed to specify this level problem. On fixing the pairing of the eight-frame, the geometric action is transitive on the Cartan markings by surjectivity of the Cartan determinant, and on both levels together by the Chinese remainder theorem. Thus there are only boundedly many components, each as in the horizontal theorem. The construction and the full collection of marks are Galois stable. All counts in this note include geometric points, so include their conjugates.

Use the individual modular functions $W_m=s_m/\Delta_E^2$ with isogeny differential comparison as in [the pairwise height theorem](R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md). On a component of $j$-degree $\mu$ put
$$
                 F_m(X)=\operatorname{Norm}_{j=X}(W_m).
$$
The norm here is along the function field extension of the $j$-line. The functions have no interior poles, so $F_m$ is a nonzero polynomial, of degree at most $2\mu$ by the cusp orders. The proof of (6) in the pairwise height theorem applied directly to the norm gives
$$
                         h_{\rm proj}(F_m)\ll\mu\log(2p).
$$
Indeed at roots of unity in $X$ all the factors in the norm have archimedean size $p^{O(1)}$, and at every finite place their absolute values are bounded by $|2|_v^{-C}$, since the source is potentially good. Finite Fourier inversion at each place recovers all coefficients with the same bounds raised to the power $\mu$. This argument does not require that the values in a fibre be distinct.

For a finite $X$ the multiplicity of that root of the norm is the sum of the orders $e_m(x)$ over the geometric points above it, by the pushforward formula for principal divisors (local residue degrees are one over the algebraic closure). For a univariate polynomial of degree $d$, the sum of the absolute heights of its $d$ roots counted with multiplicity is its global logarithmic Mahler measure. It is at most the projective height of the coefficient vector plus $\log(d+1)$, by the product formula, finite Gauss norm multiplicativity and the triangle inequality on the complex unit circle. Summing over marks and components proves (1) since $\mu\asymp p^2$.

## 2. Gaining an extra vanishing mark

At every $q\nmid 2p$ the elliptic sources of all $x\in\mathcal T$ have potential good reduction by [the horizontal denominator bound](R2119-uniform-small-height-of-every-horizontal-elliptic-parameter.md). All polarizations and markings therefore have geometric good specialization. In a primitive local Hodge basis the marked sections are integral, and at least one of the thirty-six is a unit by the geometric vanishing classification of [the individual mass calculation](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md). The differential comparison and the elliptic discriminant are units since $q\nmid 2p$ and we can take a good elliptic model. For each $x$ and each ordered pair $n,l$ with $e_n(x)=e_l(x)=0$ put
$$
                     f_{nl}(x)=s_n(x)/s_l(x).
$$
Uniformly on this locus we have
$$
                  h(f_{nl}(x))\ll 1+h(j_x)+\log(2p).              \tag{3}
$$
One can use the fixed-level height argument of [the matching theorem, §1](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). It applies without requiring the other theta values to be nonzero. The chosen quotient is regular wherever the denominator section does not vanish, the marked Siegel moduli problem and functions are fixed, and the degree $(2p)^2$ graph isogeny changes the stable height by $O(\log(2p))$. Neither a bounded field degree nor a non-CM hypothesis on this elliptic source is needed.

Choose one embedding of $\overline{\mathbf Q}$ into $\overline{\mathbf Q}_q$ for each $q$ and normalize $v_q(q)=1$. Any specialization at a prime over $q$ is accounted for using this embedding because the points and the set of marks are Galois stable. If $n$ gains a zero, choose $l$ that is a unit in the closed fibre. It was also nonzero generically. Then $v_q(f_{nl}(x))>0$. A positive valuation of a single algebraic number can be arbitrarily small in this normalization. We use all conjugates to account for this.

Let $\mathcal A$ be the Galois-stable multiset of all displayed nonzero values $f_{nl}(x)$. Then
$$
              \sum_q\log q\sum_{\alpha\in\mathcal A}
                            \max(0,v_q(\alpha))
                    \le \sum_{\alpha\in\mathcal A}h(\alpha)
                    \ll p^2\log(2p)
$$
by (1), (3) and $|\mathcal T|=O(p^2)$. The first inequality follows by grouping the conjugates of each number field element, since the local embeddings occur with their local degree multiplicities. For every $q$ the inner sum is a nonnegative integer. In fact on each complete orbit the positive terms group at the primes of the number field and give sums of positive discrete ideal valuations times residue degrees. Every prime in question makes this integer at least one. This proves (2), with the bound also valid for the indicated full weighted intersection sum. At a smooth hyperelliptic target just one mark vanishes, while a product has at least six, proving the last assertion.
