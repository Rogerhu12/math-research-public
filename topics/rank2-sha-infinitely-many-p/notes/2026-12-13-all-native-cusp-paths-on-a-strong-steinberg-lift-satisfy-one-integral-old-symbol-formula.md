# All native cusp paths on a strong Steinberg lift satisfy one integral old-symbol formula

Let $E:y^2=x^3+225$, let $N$ be its conductor, and let $g$ be a genuine characteristic-zero strong double Steinberg lift at $M=Nqr$ and a sufficiently large split ordinary study prime $p$. Use its chosen completion $\mathbf Q_p$, its congruence to $T_pE$ modulo $p^a$, and its unchanged old local types. In the [two-place construction](2026-12-13-arbitrarily-deep-strong-double-level-raising-with-rational-p-adic-coefficients-exact-tame-depths-and-the-entire-original-truncated-usual-sha.md) the signs are $s_q=U_q(g)=1$ and $s_r=U_r(g)\in\{1,-1\}$, with $q\not\equiv\pm1\bmod p$ and $r\equiv-1\bmod p^a$. The result applies separately to either branch that is present.

Let $\Phi_h^\epsilon$ be the native weight-two modular-symbol functional of a form $h$, primitive on the integral absolute homology of complex sign $\epsilon$, extended to paths by projection to that sign and the non-Eisenstein summand. Denote the two degeneracy maps deleting a prime $v$ by $d_{v,1},d_{v,v}$, induced by $z\mapsto z,vz$. For each $\epsilon\in\{+,-\}$ there is **one scalar** $u_\epsilon\in\mathbf Z_p^\times$ such that for every integral relative homology class $\xi$ of $X_0(M)$
$$
 \Phi_g^\epsilon(\xi)\equiv
 u_\epsilon\,\Phi_E^\epsilon\!\left(
      (d_{q,1,*}-s_q d_{q,q,*})(d_{r,1,*}-s_r d_{r,r,*})\xi
                         \right)\pmod {p^a}.                          \tag{1}
$$
The maps in the product have the successive source levels. Formula (1) is simultaneous in the actual paths, including paths with denominator divisible by $p,q$ or $r$. In particular, writing $F_h^\epsilon(t)=\Phi_h^\epsilon(\{t,\infty\})$, the table is
$$
 F_g^\epsilon(t)\equiv u_\epsilon
 \{F_E^\epsilon(t)-s_q F_E^\epsilon(qt)-s_r F_E^\epsilon(rt)
                          +s_qs_r F_E^\epsilon(qrt)\}\pmod {p^a}.      \tag{2}
$$

## The two old roots and the full Hecke algebra

At $v=q,r$ the polynomial $X^2-a_v(E)X+v$ has distinct roots modulo $p$. Modulo $p^a$ the root selected by $s_v$ is $s_v$, since $a_v(E)\equiv s_v(v+1)\bmod p^a$. By Hensel its lift $\lambda_v\in\mathbf Z_p^\times$ satisfies $\lambda_v\equiv s_v\bmod p^a$. On native cohomology pull back the old symbol successively by
$$
                  d_{v,1}^*-\lambda_v^{-1}d_{v,v}^*.
$$
On the differential this is $f(z)\,dz-(v/\lambda_v)f(vz)\,dz$. Thus it is the genuine old stabilization with $U_v$-eigenvalue $\lambda_v$. The resulting integral functional is primitive. Indeed the two degeneracy pullbacks from one level to the next are jointly injective on mod-$p$ cohomology localized at the irreducible good-prime residual system, by Ihara's lemma. Starting with a nonzero residual native class, the first coordinate in $(\Phi,-\lambda_v^{-1}\Phi)$ is nonzero, so its stabilized pullback stays nonzero at each step. This argument holds independently in both complex signs. [Ribet's proof of Ihara's lemma, Lemma 3.2](https://math.berkeley.edu/~ribet/Articles/icm.pdf).

At level $M$ use the **full** Hecke algebra, with the bad-prime $U$ operators. The stabilized old character and the new character agree modulo $p^a$. At the new places this is the root computation. The fixed old bad operators are zero for the unchanged additive types of this curve. At good primes away from $p$ it follows from the congruence of representations. At $p$ the ordinary unramified quotients agree modulo $p^a$, since an inertia element distinguishing the two residual characters singles out the connected line integrally on the finite module. Their unit roots $\alpha$ agree, hence so do the two traces $\alpha+p/\alpha$. The two systems therefore have the same maximal ideal $\mathfrak m$ for the full algebra and agree on every integral Hecke operator at this precision.

For the symbol comparison we use Ribet's Theorem 5.2(b), applicable since $p\nmid2M$ and the residual representation is irreducible. The full Hecke kernel $J_0(M)[\mathfrak m]$ has dimension two and carries that representation. As $p$ is odd its two complex signs each have dimension one. On $H_1$ the $\mathfrak m$-quotient is dual to the annihilator of the adjoint ideal modulo $p$. The perfect intersection pairing and the Fricke involution identify this with the preceding dimension calculation: the adjoint of each double-coset operator is its conjugate by $W_M$, including $U$ at level primes. The orientation reversal may exchange the complex signs, both of dimension one. Nakayama now gives a cyclic module of absolute homology in each sign over the completed full Hecke algebra at $\mathfrak m$. Reduced cusp homology has only Eisenstein systems, so the same localized module is obtained from relative homology. [Ribet, Invent. Math. 100 (1990), §5](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf).

Take a generator of this cyclic module. Each primitive integral eigenfunctional takes a unit on it: its value on any Hecke multiple is an integral eigenvalue times the value on the generator. Scale the two functionals to agree on that generator. Their congruent Hecke characters then make them agree modulo $p^a$ on the entire module. Both functionals kill the complementary local summands. Substituting the exact stabilized old pullbacks and reducing $\lambda_v^{-1}$ to $s_v$ proves (1). The same proof works for any finite number of new Steinberg places with distinct residual roots, a strong congruence for the full system as above, and unchanged old local types.

## One fixed closed path is primitive on both signed branches

There is an odd integer $D$, prime to $N$, an odd-order residue $h\in(\mathbf Z/D)^\times$ and one fixed $x$ coprime to $D$ with the following property. For all sufficiently large study primes and both genuine branches with
$$
                              q\equiv r\equiv h\bmod D,                 \tag{3}
$$
the single integral plus cycle
$$
                   \{0,x/D\}+\{0,-x/D\}
$$
has unit evaluation under the native plus cohomology functional. It is a closed cycle on every such $X_0(M)$ because each endpoint of denominator prime to $M$ is in the cusp class of $0$.

To choose the data, use Rohrlich's vertical nonvanishing theorem for a fixed good auxiliary prime, say $7$. Take a primitive character $\eta$ of odd $7$-power order and conductor $D=7^n$ with $L(E,\eta,1)\ne0$. Choose $h$ of odd order with $\eta(h)\ne1$. The Birch modular-symbol formula gives a nonzero $\eta$-Fourier coefficient of the fixed rational plus table $x\mapsto F_E^+(x/D)$, with one fixed old rational modular period. Consequently it is nonconstant on at least one $h$-orbit. Write the values around such an orbit as $A_i$, and set $b_i=A_i-A_{i+1}$. For the two signs in (2) the values are respectively $b_i-b_{i+1}$ and $b_i+b_{i+1}$. If their product vanished at every position, $b_i^2$ would be constant around the orbit. Since the orbit has odd length and $\sum b_i=0$, every $b_i$ would be zero. Thus choose a single position $x$ at which the two fixed rational differences are both nonzero. Their numerators and denominators exclude only finitely many study primes. The fixed rational plus period and the primitive old $p$-integral normalization agree up to a unit for all sufficiently large $p$. Finally (2) gives $F_g^+(0)\equiv0\bmod p^a$ from $s_q=1$, while the two endpoint contributions at $\pm x/D$ are equal in the plus sign. This proves the unit assertion. [Rohrlich, On L-functions of elliptic curves and cyclotomic towers, Invent. Math. 75 (1984), 409–423](https://doi.org/10.1007/BF01388636).

Condition (3) can be imposed on the positive-density families of the [joint study-prime theorem](2026-12-13-many-study-primes-share-one-double-steinberg-level-with-a-product-density-and-one-integral-winding-quotient.md), retaining its relative product bound in the corresponding comparison fiber. The fixed cyclotomic marking has conductor $7^n$, disjoint from the good study-prime division conductors there; more explicitly it is totally ramified at $7$ and the old CM division fields are unramified at $7$. The Kummer and obstruction translations survive over its compositum by the joint theorem. At the positive double branch the [pairing-index theorem](2026-12-13-the-two-steinberg-congruence-factors-are-exactly-the-pairing-index-of-one-saturated-winding-line-on-the-classical-modular-curve.md) sends the signed residual projection of this calibrated cycle, by its integral two-inertia Hecke operator, to a primitive generator of the saturated homology line, up to a unit.

## Prescribing vanishing on finite tables

Conversely, given any finite list of rational cusp paths with endpoint denominators dividing $D_0$ prime to all the study primes, imposing $q\equiv1\bmod D_0$ makes (1) zero on every listed path, in both complex signs on the branches with $s_q=1$. Indeed $F_E^\epsilon(t)$ is invariant under $t\mapsto t+1$ and a general path is a difference of two paths to $\infty$. These Frobenius conditions are compatible with the split raising conditions: the two inertia groups over the study prime in $K$ generate the two local CM Cartan factors and fix the prime-to-study cyclotomic marking, so the required division data can be prescribed independently on the split component. Use the joint product bound on this refined fiber. If a simultaneous primitive reference is desired, choose its auxiliary prime in the previous construction prime to $ND_0$ and the study primes, and impose (3) there as well. Formula (1) has precision $p^a$. The original unshifted winding requires its higher $p^{2a}$ pairing index and a further bound to test finiteness of the original usual primary group.