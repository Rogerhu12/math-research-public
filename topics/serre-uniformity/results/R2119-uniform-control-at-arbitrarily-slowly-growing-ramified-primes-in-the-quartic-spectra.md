# Uniform control at arbitrarily slowly growing ramified primes in the quartic spectra

Let $p>37$ be an actual nonsplit Cartan normalizer prime of a non-CM elliptic curve over $\mathbf Q$. Let $q>3$ be a prime ramified in its quadratic Cartan field. Let $B(p,q)$ count the binary isometry classes in the [exact $2p$ spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) for which the principally polarized threefold has decomposable geometric special fibre at $q$. Write $h(-8p)$ for the class number of $\mathbf Q(\sqrt{-2p})$.

**Theorem (proved).** Uniformly in these data,
$$
 B(p,q)\ll_\epsilon h(-8p) q^{-1/2+\epsilon}
                   \qquad (\epsilon>0).                            \tag{1}
$$
The implied constant can be ineffective. In particular the exceptional proportion tends to zero for arbitrarily slowly growing $q$ in any family of size $\gg h(-8p)$. The proof uses the necessary conditions from [the two real coordinates theorem, §§1–3](R2119-counting-the-exceptional-quartics-at-each-ramified-prime-by-two-real-coordinates.md) and the uniform ternary estimate of Duke. The exponent in the large-$q$ range uses Siegel's lower bound.

## 1. The binary representation count and the change of field

The [hyperelliptic reduction theorem](R2119-hyperelliptic-reduction-of-the-original-quartics-at-ramified-cartan-primes.md) disposes of $q\equiv1\pmod4$ and $q>2p$. We may therefore take $q\equiv3\pmod4$, $q\le2p$, $q\ne p$.

Use the notation of the two real coordinates theorem, with $d=m=2p$ there. Each real or imaginary part of $w$ has degree a multiple $kp^2$ for $0\le k\le4$. In the exact $2p$ construction the two-kernel is $(0,y,y)$. Thus $w_1$ vanishes on the full two-torsion. Whether this entry is $z_1$ or $z_1\tau$, the Gaussian integer $z_1$ belongs to $2\mathbf Z[i]$, since $\tau$ is invertible on two-torsion. Both the real and the imaginary binary vectors have even first coordinate. As $P_{22}$ is even, their binary contributions to the degree are even, including when multiplied by $q$. The third term is even as well. Hence $k$ is even. Choose a part with nonzero third integer coordinate $t$. By the cited necessary conditions, $k=2c$ for $c\in\{1,2\}$ and the integral positive binary form $P^*$ of determinant $2p$ represents $2m'$ where
$$
       m'=cp-qt^2>0 \qquad\text{or}\qquad
       m'=\frac{cp-t^2}{q}\in\mathbf Z_{>0}.                       \tag{2}
$$
In both cases $0<|t|<\sqrt{2p}$ and $p\nmid m'$. The transform $P\mapsto P^*$ is injective on integral isometry classes by §3 of the cited theorem.

For a squarefree positive integer $d$ write $a_d(n)$ for the number of integral ideals of norm $n$ in $\mathbf Q(\sqrt{-d})$. The number of integral binary isometry classes of determinant $2p$ representing $n$ is at most
$$
  \sum_{g^2\mid n}\#\{z\bmod n/g^2:z^2\equiv-2p\bmod n/g^2\}
    =a_{2p}(n).                                                     \tag{3}
$$
Indeed remove the content $g$ of a representing vector, complete the primitive vector to a basis, and reduce the off-diagonal entry modulo $n/g^2$. The determinant determines the last diagonal entry. For the equality check prime powers. At odd unramified split primes the root count at each positive exponent is two, and at inert primes it is zero. At either ramified prime $2,p$ the count is one at exponent one and zero thereafter. Summing over the square contents gives the ideal count, including $a_{2p}(2m')=a_{2p}(m')$.

For each odd prime $l\mid m'$ in the first case of (2), one has $l\nmid pqt$ and $cp\equiv qt^2\pmod l$. Thus
$$
                  (-2p/l)=(-2cq/l).
$$
In the second case $cp\equiv t^2\pmod l$ and $l\nmid pt$, giving instead
$$
                  (-2p/l)=(-2c/l).
$$
This formula includes $l=q$ if $q\mid m'$. At two all the fields in these comparisons are ramified except possibly $\mathbf Q(\sqrt{-q})$ in the first case with $c=2$. There $m'$ is odd when $t$ is odd. When $t=2u$, $m'=2(p-2qu^2)$ with odd parenthesis, so remove that factor two **before** changing fields. Consequently the bound (3) for $n=2m'$ is exactly the ideal count in the following table. A row with two parity choices has been split in two.

| Case of (2) | $c$ and parity | $d$ | Argument of $a_d$ |
|---|---|---|---|
| First | $1$ | $2q$ | $p-qt^2$ |
| First | $2$, $t$ odd | $q$ | $2p-qt^2$ |
| First | $2$, $t=2u$ | $q$ | $p-2qu^2$ |
| Second | $1$ | $2$ | $(p-t^2)/q$ |
| Second | $2$ | $1$ | $(2p-t^2)/q$ |

## 2. Five ternary counts

In each auxiliary field of fundamental discriminant $d_K$ choose one integral ideal $J$ in each class and a basis $\xi_1,\xi_2$ of $J$. The form
$$
             F(X,Y)=N(X\xi_1+Y\xi_2)/NJ
$$
is positive integral of discriminant $d_K$, hence has Hessian determinant $|d_K|$. Its integrality follows from $(X\xi_1+Y\xi_2)\subseteq J$ and the discriminant identity follows from the lattice index $NJ$. The elements of $J$ of norm $rNJ$ represent exactly the ideals of norm $r$ in the inverse class by sending $z$ to $(z)/J$, up to a choice of unit. Therefore $a_d(r)$ is bounded above by the sum of the representation counts of these forms at $r$.

Summing the bounds of §1 over $t$ and dropping parity and nonzero-coordinate restrictions gives the following five positive integral ternary forms $Q$, evaluated at squarefree $n$. We use the Hessian determinant $\Delta=\det(\partial_i\partial_j Q)$.

| $d$ | $Q(X,Y,Z)$ | $n$ | $\Delta$ |
|---|---|---|---|
| $2q$ | $F(X,Y)+qZ^2$ | $p$ | $16q^2$ |
| $q$ | $F(X,Y)+qZ^2$ | $2p$ | $2q^2$ |
| $q$ | $F(X,Y)+2qZ^2$ | $p$ | $4q^2$ |
| $2$ | $qF(X,Y)+Z^2$ | $p$ | $16q^2$ |
| $1$ | $qF(X,Y)+Z^2$ | $2p$ | $8q^2$ |

The total number of forms in the table, counting all auxiliary ideal classes, is $O(\sqrt q\log(2q))$ by the imaginary quadratic class number formula and the elementary upper bound for $L(1,\chi)$.

## 3. Uniform representation estimates

We use [W. Duke, *On ternary quadratic forms*, J. Number Theory 110 (2005), 37–43, Theorem 2 and equations (3)–(4), p. 2 of the preprint](https://www.math.ucla.edu/~wdduke/preprints/ternary.pdf#page=2). For positive definite integral ternary $Q$ and squarefree $n$, this gives
$$
 r_Q(n)\ll_\eta
    L(1,\chi)\,\mathcal N(n;Q)\sqrt{n/\Delta}
       +\Delta^{11/2}n^{1/2-1/28}(n\Delta)^\eta ,
$$
where $\chi=(\frac{-2\Delta n^*}{\cdot})$ for $n^*=\operatorname{disc}\mathbf Q(\sqrt n)$ and $\mathcal N(n;Q)$ is the solution count modulo $(2\Delta)^3$ divided by $(2\Delta)^6$. The implied constant depends only on $\eta>0$.

In all five rows $-2\Delta n^*$ has square class $-2p$. The primitive character thus has discriminant $-8p$, and the only possible additional omitted Euler factor is at $q$. In particular
$$
                 L(1,\chi)\ll h(-8p)/\sqrt p.
$$
At $q$ each ternary form has rank one modulo $q$. In the first three rows the binary Hessian determinant has $q$-valuation one, and in the last two rows the coefficient of $Z^2$ is one. Since $q\nmid n$, there are at most $2q^2$ solutions modulo $q$, all nonsingular. Thus the local factor at $q$ is at most two by lifting. At two the modulus has exponent at most $15$, so the local factor is at most $2^{15}$ by the trivial bound. Consequently each main term is $O(h(-8p)/q)$ with an absolute constant.

Summing over the five rows and over classes gives
$$
 B(p,q)\ll_\eta
     \frac{h(-8p)\log(2q)}{\sqrt q}
       +q^{23/2}\log(2q)\,p^{1/2-1/28}(pq^2)^\eta.                 \tag{4}
$$
For $q\le p^{1/1000}$ take $\eta=1/1000$. The error is $O(p^{0.48})$, absorbed into $h(-8p)/\sqrt q$ by Siegel's lower bound. For $p^{1/1000}<q\le2p$, the original two real coordinates bound gives
$$
 B(p,q)\ll_\eta p^\eta(1+\sqrt{p/q})
     \ll_\eta h(-8p) p^{2\eta}/\sqrt q
$$
by Siegel again. Taking $\eta=\epsilon/3000$ and absorbing the logarithm in the small-$q$ range proves (1).

## 4. Both earlier families

For the glued [R1885](R1885-common-rational-threefold-class-number-quartics-and-unique-bitangent.md) row the proof above is unchanged. In fact the two-kernel is again $(0,y,y)$ and $P_{22}$ is even, so $k$ is even by the same degree argument. The change of active axis at $p$ does not alter (2).

For the unglued row write $h_p^-$ for the class number of $\mathbf Q(\sqrt{-p})$. The analogous bound is
$$
                 B_{\rm unglued}(p,q)\ll_\epsilon
                       h_p^- q^{-1/2+\epsilon}.                      \tag{5}
$$
Here the binary determinant is $p$, and the two possible represented positive integers are
$$
                 m'=p-qt^2 \quad\text{or}\quad m'=(p-t^2)/q,
                 \qquad 0<|t|<\sqrt p .
$$
The root sum of (3) now uses $-p$. At odd primes it agrees with the ideal count in $\mathbf Q(\sqrt{-q})$ in the first case and $\mathbf Q(i)$ in the second, by exactly the indicated two reductions modulo odd divisors. Both arguments are prime to $p$.

For $e=v_2(m')$ the local factor of this root sum is
$$
      \sum_{0\le j\le e/2}\#\{z\bmod 2^{e-2j}:z^2\equiv-p\bmod2^{e-2j}\}.
$$
It is $O(1)$ unless $p\equiv7\pmod8$, since otherwise there are no roots at exponents at least three. In the exceptional residue it is $O(e+1)$ by the bound of four roots at positive exponents. In the second case $p\equiv7\pmod8$ gives $e\le1$, sufficient since two ramifies in $\mathbf Q(i)$. In the first case $p\equiv7\pmod8$ and $e\ge3$ force $t$ odd and $q\equiv7\pmod8$. Then two splits in $\mathbf Q(\sqrt{-q})$ and $a_q(2^e)=e+1$. For inert two in this field remove a single factor of two when $e$ is odd, leaving an even exponent with ideal count one. Thus the representation counts in this row are bounded by an absolute constant times the sum of the following ternary counts. All have target $p$.

| Auxiliary field | Ternary form | Hessian determinant |
|---|---|---|
| $\mathbf Q(\sqrt{-q})$ | $F(X,Y)+qZ^2$ | $2q^2$ |
| $\mathbf Q(\sqrt{-q})$ | $2F(X,Y)+qZ^2$ | $8q^2$ |
| $\mathbf Q(i)$ | $qF(X,Y)+Z^2$ | $8q^2$ |

Now $-2\Delta n^*$ has square class $-p$ and at most the Euler factors at $2,q$ are additionally omitted. The two local bounds from §3 are unchanged. Hence (4) holds with $h_p^-$ in place of $h(-8p)$, and the same two ranges give (5).

## 5. A consequence for every large actual nonprincipal field

Let $p\to\infty$ through actual exceptional pairs whose sign field has ordinary class number greater than one. By [the fixed-power discriminant bound](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md), its absolute fundamental discriminant tends to infinity. Its largest prime divisor $q$ therefore tends to infinity, since the odd part is squarefree and the exponent at two is bounded. No growth rate for $q$ in terms of $p$ is required.

In each of the indicated families the proportion of decomposable reductions at this $q$ tends to zero by (1) or (5) with $\epsilon=1/4$, using the genus counts in their defining theorems. In particular a proportion $1-o(1)$ in the exact spectrum simultaneously has all 28 ordinary bitangents, rational bitangent contact algebra a quadratic field ramified at $q$, a [specified infinite-order rational coordinate on the combined twist](R2119-a-primitive-rational-contact-coordinate-and-its-totally-ramified-quartic-of-halves.md), and [full two-adic Kummer translation over all original torsion](R2119-the-full-two-adic-translation-of-the-rational-contact-over-all-original-torsion.md). The proportion here is in the family of actual polarizations **for each curve**, with no exceptional set of curves. There is no claim that all these twists or all their Kummer fields are distinct.
