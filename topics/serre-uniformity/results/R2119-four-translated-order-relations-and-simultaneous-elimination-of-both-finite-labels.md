# Four translated order relations and simultaneous elimination of both finite labels

Use [the oriented uniqueness theorem](R2119-one-invariant-per-oriented-denominator-at-every-sufficiently-large-coefficient-prime.md) and its notation. In particular $B(J)=\log^+|J|+(\log p)^2$, $s=(p-1)/2$, and $N>1$ is the denominator.

**Theorem.** For every sufficiently large prime $p$, the number of actual nonsplit-normalizer invariants with denominator $N$ satisfying
$$
                  \log N\ge C(\log p)^A
                           \big(p^{5/2}B(J)+p^3\big)                  \tag{1}
$$
is at most $s^{\omega(N)-1}$. Here $C,A$ are absolute effective constants. Each first-label tuple gives at most one invariant. There is no condition on the rotation fields.

For $p\equiv1\bmod4$ the cited theorem already gives the result with fewer logarithms. We treat the other case, where the leading products have no empty square class. We will need only four order cancellations for the same weight. The exponents of the last two translates grow as a power of $\log p$. This allows a height comparison even though the actual finite labels may vary freely with the prime in the denominator.

Write $L=\lceil 100\log p\rceil$ and let $D$ be the least power of two at least $L^{30}$. Below $L^{O(1)}$ denotes an effective polynomial bound, independent of the invariants. We use the absolute logarithmic Weil height $h$, and measure a finite coefficient list over a number field by the projective height with a coordinate one appended. Thus a bound for the list bounds the height of every entry.

## 1. A short rational function and its stabilizer

Let $J,J'$ have the same first-label tuple. Take the units $Z(w)$, reference orders $v_i$ and local labels $a,b$ as in §1 of the cited theorem. There is a nonzero weight $w$ supported on $i=[z^2]$, $1\le z\le L$, with entries $0,2,-2$, of sum zero and satisfying
$$
                  v\cdot(k^2w)=0,\qquad k=1,2,D,2D .                \tag{2}
$$
Here $k^2w$ means translation by the class of $k^2$. The indices are distinct for large $p$. For each subset record its size and its four translated order sums. These data have at most $(L+1)(1+O(Lp^{3/2}))^4$ possibilities since all orders are integers. Take twice the difference of a collision among $2^L$ subsets.

Write
$$
 f(T)=\prod_{z=1}^L (2-T^z-T^{-z})^{12w_{[z^2]}}=P(T)/Q(T),
 \qquad U=Z(w),\quad U_k=\sigma_{k^2}U .
$$
The function is nonconstant: at a primitive root of unity of order the largest supported $z$ only that index contributes to the divisor. We may use coprime integral polynomials $P,Q$ of degree $O(L^2)$ and logarithmic coefficient size $O(L^2)$. Indeed clear monomials, separate positive and negative powers of $1-T^z$, and cancel their common monic factors. All roots are zero or roots of unity of order at most $L$, with leading coefficients of absolute value one. In particular $P(\zeta_p^a),Q(\zeta_p^a)$ are units away from $p$, as is $f(\zeta_p^a)$. The unit $U$ is totally positive by the doubling of the weights. By (2) of the cited theorem applied term by term, or its individual product estimates,
$$
                 h(U)\ll L\sqrt p\,(B(J)+B(J')) .                    \tag{3}
$$
All $U_k$ have exactly this same height $h(U)$.

At each pole $q$ with $m_q=v_q(N)/p$, in the common normalized embedding of §1 of that theorem put $x=\zeta_p^a$, $y=\zeta_p^b$ using any representatives. Since $s$ is odd, the two solutions for the argument of each leading factor are a pair of opposite elements. Equations (2) give the simultaneous congruences
$$
                f(x^k)\equiv U_k f(y^k)\pmod{v_q\ge m_q},
                          \qquad k=1,2,D,2D .                        \tag{4}
$$
The notation means that the difference has normalized valuation at least $m_q$. All these evaluations are independent of signs.

The stabilizer in $\mathcal C$ of $f(\zeta_p)$ is trivial. Indeed the logarithm vector of $G_1$ in §2 of the cited theorem has nonzero Fourier coefficient at **every** nontrivial character by the same Gauss sum argument: all such characters are nonreal here. Hence a stabilizer of the weighted product must stabilize its exponent vector on the classes of $z$, since convolution by that logarithm vector is injective on vectors of sum zero. If a translation permutes the support, it sends each supported $z$ to some supported $z'$ up to sign modulo $p$. For any two such pairs $z_1'z_2\equiv\pm z_2'z_1\bmod p$. All products are positive and at most $L^2<p/2$, so the ratios are equal as positive rational numbers. A positive dilation permuting a finite nonempty set is the identity. This proves the stabilizer assertion.

## 2. A plane equation

Let $R(V,W)$ be the primitive irreducible equation over $\mathbf Q$ of the closure of
$$
                              (f(T),f(T^2)).
$$
This curve is geometrically irreducible by the parametrization. We may take $\deg R\ll L^2$ and logarithmic coefficient size $O(L^5)$. Indeed the resultant in $T$ of $P(T)-VQ(T)$ and $P(T^2)-WQ(T^2)$ is nonzero by independence of the two indeterminates and coprimality. It contains $R$ as a factor, with degree $O(L^2)$ and logarithmic size $O(L^4)$ by the Sylvester determinant. For the factor bound substitute $W=V^b$ with $b$ one greater than the total degree of the resultant. All coefficients of every factor are preserved separately, and the univariate degree is $O(L^4)$. A primitive integral factor has logarithmic size at most the log of the sum of absolute coefficients of the product plus the degree times $\log2$, by multiplicativity of Mahler measure, its bound by that sum and the elementary symmetric functions of the roots. This gives the stated bounds.

The support of $R$ is not collinear. Otherwise, on the torus its equation would force a nontrivial multiplicative relation up to constant between $f(T)$ and $f(T^2)$. At a primitive root of order twice the largest supported index, $f(T)$ is finite and nonzero while $f(T^2)$ has a zero or a pole. Then use nonconstancy of $f$ to rule out the remaining exponent. Thus a translation of the torus preserving the curve has both multipliers roots of unity: the translated irreducible polynomial is proportional to the original, so the two multipliers kill a rank-two lattice of differences of exponents.

For $k=1,D$ and $e=1,-1$ form the polynomial
$$
       H_{k,e}(T)=Q(T)^d Q(T^2)^d
            R\big(f(T)/U_k^e,\ f(T^2)/U_{2k}^e\big),\qquad d=\deg R .
$$
Its coefficients are integral in $F$. The degree is $O(L^4)$, and the coefficient list height is
$$
                            O(L^6(1+h(U))).                          \tag{5}
$$
Indeed at any infinite place one bounds the sum of absolute coefficients using the bounds for $P,Q,R$ and at most $d$ powers of each indicated unit or inverse. Averaging gives (5). If $U\ne1$, every one of the four polynomials is nonzero, by the translation argument and total positivity. Equation (4) implies
$$
       H_{1,+}(x)\equiv H_{D,+}(x^D)\equiv
       H_{1,-}(y)\equiv H_{D,-}(y^D)\equiv0\pmod{v_q\ge m_q}.        \tag{6}
$$
Here $+,-$ denote the two signs. For example the first pair substitutes the values at $y$ and $y^D$ into the curve equation.

## 3. Large unit height

Suppose $h(U)>L^{10}$. In variables $X,Y$ consider the four polynomials in (6) and also
$$
             E(X,Y)=P(X)Q(Y)-U P(Y)Q(X),\qquad
             A(X,Y)=P(X)Q(X)P(Y)Q(Y).
$$
There is no common zero of the four polynomials and $E$ over $\overline{\mathbf Q}$ with $A\ne0$. In fact for any such zero $(x_0,y_0)$ the last translate gives
$$
                D h(x_0),\ D h(y_0)\ \ll L^6(1+h(U))
$$
by the root height bound applied to $H_{D,\pm}$. For clarity, divide all coefficients by the leading coefficient and use the local maximum bound for a root, with a factor two at the infinite places. Averaging by the product formula gives at most the coefficient list height plus $\log2$. On the other hand $E=0$ and $A\ne0$ imply
$$
       h(U)\le h(f(x_0))+h(f(y_0))
                        \ll L^2(1+h(x_0)+h(y_0)).
$$
This contradicts $D\ge L^{30}$ and $h(U)>L^{10}$ for large $p$.

Here are details giving a uniform integral consequence of this nonintersection. Denote the four polynomials of (6) by $g_1(X),g_2(X),g_3(Y),g_4(Y)$ in displayed order. Each has degree at most $n=L^{O(1)}$, with $n$ taken large enough also for $E,A$. There is a polynomial identity
$$
                A^{n^2}=E B+\sum_{i=1}^4 g_i B_i                     \tag{7}
$$
over $F$ with all unknown degrees at most $10(n+1)^3$. Indeed the quotient by the four $g_i$ has dimension at most $n^2$ by separate univariate division. On further quotienting by $E$, $A$ vanishes at all geometric points, hence is nilpotent by the finite-dimensional algebra decomposition over an algebraic closure. Its $n^2$-th power vanishes, which descends by scalar extension. Take $B$ reduced modulo the two univariate gcds, of separate degrees at most $n$, using zero if the first quotient is zero. Divide $A^{n^2}-EB$ by those two gcds in succession. This gives zero remainder by the basis of separate monomials, and substituting their univariate Bézout identities of degrees at most $n$ proves the degree assertion, also if one gcd is constant.

View (7) as linear equations over $F$. Choose independent columns spanning the column space and a nonzero maximal minor $\delta$ on these columns. Cramer's rule gives the identity multiplied by $\delta$ with integral polynomial coefficients on the right since all input entries are integral. The matrix dimensions are bounded by a power of $L$, and the minor satisfies
$$
                  \log|\mathrm N_{F/\mathbf Q}\delta|
                                 \ll pL^{O(1)}(1+h(U)).
$$
This follows by the determinant expansion at each embedding, (5) and the polynomial size of the coefficient lists. The same nonzero integer norm works for every pole. Equations (4), (6) and the unit property of $A(x,y)$ imply $v_q(\delta)\ge m_q$ at the chosen embedding. Thus in this case
$$
                   \sum_{q\mid N}m_q\log q
                      \ll p^{3/2}L^{O(1)}(B(J)+B(J'))                 \tag{8}
$$
by (3).

## 4. Small unit height

Suppose now $h(U)\le L^{10}$. We show that the mass at $a\ne b$ is $O(p^2 L^{O(1)})$. For $U=1$ equation (4) gives divisibility of a conjugate of
$$
                              \sigma_{a/b} f(\zeta_p)-f(\zeta_p)
$$
to depth $m_q$. This is nonzero for $a\ne b$ by §1. Both terms are conjugates, of height $O(L^2)$ by the rational function estimate, and the difference is integral away from $p$. The product formula bounds the sum of its positive finite valuations weighted by logarithms of ideal norms by $[F:\mathbf Q]$ times its height. This gives the assertion upon summing once over the possible ratios.

If $U\ne1$, for each $a$ with $H_{1,+}(\zeta_p^a)\ne0$ use (6). The height is $L^{O(1)}$ by (5), so summing over these $a$ gives the desired bound, even using degree $p-1$ for the full cyclotomic field. There are only $O(L^4)$ remaining $a$ by the degree and nonvanishing of this polynomial. At each such $a$ now sum over $b\ne a$. At least one of the first two differences in (4) is nonzero as an algebraic number. Indeed otherwise
$$
          U=\sigma_a f(\zeta_p)/\sigma_b f(\zeta_p),\qquad
          \sigma_4 U=\sigma_2 U .
$$
The second identity gives $\sigma_2 U=U$. The first would then make the ratio of the two translates fixed by $\sigma_2$. Even when $2$ is not a generator this is impossible. Let $w'$ be the vector on $\mathcal C$ supported at the classes of the positive $z\le L$ with entries $w_{[z^2]}$. The logarithm convolution in §1 implies that the difference of the $a$ and $b$ translates of $w'$ is fixed by multiplication by $2$. This is impossible for a nonzero vector supported on the union of these two translates of $[1,L]$, as shown next.

Indeed put $j=\lceil\log_2(2L)\rceil$. If the support contains a full orbit under doubling it contains $t,2^jt,2^{2j}t$ for some $t$. Two of them must belong to the same one of the two translates. Their ratio would give $2^{j'}z\equiv\pm z'\bmod p$ for $j'=j$ or $2j$ and $1\le z,z'\le L$. This is impossible since $2^{j'}z>L$ and $2^{j'}L+L<p$. Thus the translated difference is zero, which implies $a=b$ by §1. This proves the claimed nonvanishing. The nonzero difference is integral away from $p$ of height $L^{O(1)}$, so its positive finite valuations give $O(p L^{O(1)})$ per pair. The exceptional $a$ therefore cost only $O(p^2 L^{O(1)})$ altogether.

## 5. Final comparison

The mass $M=(\log N)/p$ is at least $C(\log p)^A(p^{3/2}\max(B(J),B(J'))+p^2)$. With sufficiently large absolute $A,C$, (8) is impossible. In the small-height case at least $M/2$ is at $a=b$. Now take a short relation of §3 of [the real-field count](R2119-a-finite-pole-count-for-every-large-coefficient-prime-over-the-common-real-cyclotomic-field.md), of sum zero and order zero with nonzero first derivative. At these poles its comparison unit is congruent to one to depth $m_q$. The norm bound (4) of the oriented uniqueness theorem therefore makes it equal to one. For $J\ne J'$ division of the series difference by $T-T'$ would bound the whole remaining mass by $O(p\log p)$ by the single derivative norm of §4 there. This is again impossible. The first-label count finishes the proof.
