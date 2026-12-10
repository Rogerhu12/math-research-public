# Many rank-one Cartan quotients with distinct large study primes and no short rational local relation

Use $E:y^2=x^3+225$, a fixed basis $P,Q$ modulo rational torsion and $K=\mathbf Q(\sqrt{-3})$. Fix any integer $d$ divisible by $6$, for instance also divisible by the discriminants of any finite list of auxiliary imaginary quadratic fields in the [rational Cartan evaluation](2026-12-10-the-cartan-residue-factors-through-the-primitive-cm-quotients-of-auxiliary-conductor.md). We use the average Brun–Titchmarsh bound specified below.

For all large $X$ there are $\gg_d X/\log X$ primes $\ell\le X$, $\ell\equiv-1\bmod d$, with the following simultaneous properties:

1. There is a prime $p>X^{67/100}$ dividing $\ell+1$, with $v_p(\ell+1)=1$. As $\ell$ varies there are $\gg_d X^{67/100}/\log X$ **distinct study primes** $p$.
2. For $0<\max(|a|,|b|)\le X^{1/500}$ the point $aP+bQ$ is nonzero in $E(\mathbf F_\ell)/pE(\mathbf F_\ell)$.
3. The exact order-$p$ CM orbit of conductor $\ell$ gives an optimal Cartan quotient $A$ of dimension $p-1$ with Mordell–Weil rank one over its Hecke field and finite Tate–Shafarevich group. At its unique $\lambda\mid p$,
$$
            \dim_{\mathbf F_p}\Sha(A/\mathbf Q)[\lambda]
                   =\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p].         \tag{1}
$$
In particular, nonzero original residual obstruction forces nonzero finite auxiliary obstruction on this family. If the entire original primary group is infinite, the left side is at least two by parity. For each of the fixed eligible imaginary quadratic fields the rational derivative modulo $p$, if nonzero, has no representative of the above small coordinate size.

## Keeping the fixed progression in the large-prime-factor argument

For precision, the analytic input used here is the **almost-all-moduli** bound of [R. Li, An average Brun–Titchmarsh theorem and shifted primes with a large prime factor, (4), §§2 and 6.10–6.11, (55)–(56)](https://runbolicarey.com/assets/downloads/An_average_Brun__Titchmarsh_theorem_and_shifted_primes_with_a_large_prime_factor.pdf), in the cited preprint version. We use the bound for the fixed residue $-1$, with the general moduli $q$, not the final statement about unrestricted shifted primes alone.
 In the notation there, on dyadic ranges $q\asymp X^\theta$ the upper bound is $(C(\theta)+o(1))X/(\varphi(q)\log X)$ apart from $O_A(X^\theta/\log^A X)$ exceptions, with a bounded piecewise majorant having
$$
                       \int_{1/2}^{0.679} C(t)\,dt<1/2 .
$$
An arbitrarily small fixed slack in the constants is harmless. We spell out the deduction so the analytic dependency and the need for moduli $dp$ are explicit.

The prime number theorem in the fixed progression gives
$$
 \sum_{\substack{\ell\le X\ {\rm prime}\\ \ell\equiv-1\bmod d}}
       \log(\ell+1) \sim X/\varphi(d).
$$
Expand by prime powers. The terms from primes dividing $d$ are $o_d(X)$, and so are those from powers of exponent at least two. Indeed for powers up to $\sqrt X$ use the ordinary Brun–Titchmarsh bound and convergence of the reciprocal prime-power sums with logarithmic weights (for primes dividing $d$ also include their first powers). For larger powers of exponent at least two use the elementary bound $X/p^a+1$ and the $O(\sqrt X\log X)$ count of such powers, with the convergent tail.

For $p\nmid d$ the two divisibilities are the single progression $-1\bmod dp$. The contribution from $p\le\sqrt X$ is
$$
        \sum_{\substack{p\le\sqrt X\\p\nmid d}}\pi(X;dp,-1)\log p
                               \sim X/(2\varphi(d)).
$$
Use Bombieri–Vinogradov up to $dp\le\sqrt X/\log^B X$ with $B$ sufficiently large, then Brun–Titchmarsh over the omitted strip, whose cost is $O_d(X\log\log X/\log X)$. The main sum uses $\varphi(dp)=\varphi(d)(p-1)$ and $\sum_{p\le y}\log p/(p-1)=\log y+O(1)$.

For $\sqrt X<p\le X^{0.67}$ apply the stated average input to $q=dp$. The exceptional moduli contribute $o_d(X)$ even with logarithmic weights: on a dyadic block $q\asymp Q$ use $O(X/Q+1)$ per modulus before the weight, take $A>4$, and sum over $O(\log X)$ blocks. For the others, summation gives an upper bound
$$
          \frac{X}{\varphi(d)}
                    \left(\int_{1/2}^{0.67} C(t)\,dt+o(1)\right)
$$
with the allowed arbitrary slack. Indeed $\log(dp)/\log X$ differs from $\log p/\log X$ by $o(1)$ and the weighted prime sum above gives the Riemann integral, using upper sums on the pieces. The range stays below $0.679$. This leaves a positive multiple of $X$ from $p>X^{0.67}$. Each remaining $\ell+1$ has room for at most one such factor, exactly to exponent one. This proves the count of pairs. Each $p$ occurs for $O(X^{0.33})$ possible $\ell$.

## Simultaneous rational localization

Write $g=(\ell+1)/p\le 2X^{0.33}$, $T=X^{1/500}$. The curve has $a_\ell=0$ by inertness and hence exactly $gp$ points over $\mathbf F_\ell$. If $R=aP+bQ$ lies in $pE(\mathbf F_\ell)$ after reduction then $gR$ reduces to the origin. The nonzero rational multiple $gR$ is not torsion. Thus $\ell$ divides the denominator of its $x$-coordinate. The logarithm of that denominator is at most $O_{E,P,Q}(1+g^2(a^2+b^2))$ by bounded difference of the naive and twice the canonical height and the quadratic form on the rational lattice. The number of exceptional primes, over all $g$ and all indicated nonzero pairs, is at most a constant times
$$
        \sum_{g\le 2X^{0.33}}\ \sum_{0<\max(|a|,|b|)\le T}
                          (1+g^2(a^2+b^2))
                  \ll X^{0.99}T^4=X^{0.998}.
$$
This is $o(X/\log X)$. The result applies to the whole box simultaneously. In particular $\epsilon_\ell=1$ in the [residual defect formula](2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md).

Finally $6\mid g$ and $g\le2\ell^{0.33}<\ell^{0.331}$ for all sufficiently large $\ell$. Apply the shifted-prime average of [R1582](../results/R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md) with $b=0.331<1/3$. It gives an exact order-$p$ character at this $\ell$ with $L'(1,\psi_E\chi)\ne0$. The rank and finiteness assertions and (1) now follow from the residual defect theorem. For every listed auxiliary field $F$ the congruence on $\ell$ forces $\chi_F(\ell)=\chi_F(-1)=-1$. The rational derivative reduces to zero in $E(\mathbf F_\ell)/p$ by the [prime-power descent](2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md), proving the short-representative assertion.

Equality (1) transfers the exact original residual dimension to finite groups for an unbounded set of different $p$. Finiteness of those groups alone does not bound their $\lambda$-ranks below two. The desired infinitude of finite original primary groups remains open.
