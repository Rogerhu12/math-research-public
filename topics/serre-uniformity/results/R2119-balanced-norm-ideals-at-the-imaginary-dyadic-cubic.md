# Balanced norm ideals at the imaginary dyadic cubic

**Proved.** Let a non-CM elliptic curve over the rationals have an actual Gaussian coefficient above $37$, let $P$ be the selected product of Gaussian prime-power levels, and suppose its nontriple positive contact support $U$ outside six is empty. Write $F$ for the sign field of its binary representation and $D=|\operatorname{disc}F|$. For each $0<c<1/\log 2$, for all sufficiently large $P$,
$$
             D\gg_c P^2\exp\{c\log\log P\,\log\log\log P\}.       \tag{1}
$$
The constants and thresholds are effective, including at a possible exceptional quadratic field. Outside at most one fixed imaginary quadratic field one has the effective power bound $D\gg P^3$. More precisely, the latter holds whenever $F$ is real, the cubic is unramified at two, the class group has exponent greater than two, or no prime divisor of $D$ exceeds $D^{2/3}$. It also holds for $D\le5460$ after changing the absolute constant.

The local and representation-theoretic inputs are the [effective odd binary witness](R2119-effective-binary-witnesses-for-real-sign-and-unramified-dyadic-cubic.md) and the [quadratic difference bound for all Gaussian levels](R2119-quadratic-and-cubic-differences-on-the-same-gaussian-levels.md). In particular, in the real or dyadically unramified case $D\gg_\epsilon P^{2\sqrt{\mathrm e}-\epsilon}$ already. In the remaining case $F$ is imaginary, $2$ is inert, and the anticyclotomic character $\theta$ of $\mathbf Q(E[2])/F$ has order three, is ramified at two and has conductor dividing $2\mathcal O_F$. The actual curve has $v_2(j)=9$ here. Thus $-D$ is an odd fundamental discriminant congruent to $5$ modulo eight and $D$ is squarefree.

## Division by an ideal of prescribed norm

For every odd integer $n$, the element
$$
                      \alpha_n=(n+\sqrt{-D})/2
$$
of $\mathcal O_F$ reduces in $\mathbf F_4$ to one of its two nonscalar elements. Its residue has order three. The nontrivial tame cubic unit character and principal-idèle reciprocity give $\theta((\alpha_n))\ne1$. Both its ideal and its absolute norm $(n^2+D)/4$ are odd. Every odd prime ideal fixed by quadratic conjugation has trivial value, since conjugation inverts $\theta$. Hence an odd integral ideal detected by $\theta$ has a split prime divisor whose rational prime has a three-cycle in $\mathbf Q(E[2])$.

For each divisor $b\mid D$ take $n=b$. The product of the ramified prime ideals above $b$ divides $(\alpha_b)$ and has norm $b$ and trivial character. Thus some odd three-cycle prime satisfies
$$
                         r\le (b+D/b)/4.                         \tag{2}
$$
This covers $b=1$ as well.

Suppose instead that $\ell$ is any odd split prime with $\ell\ll\sqrt D$. If one of its primes has nontrivial value take $r=\ell$. Otherwise choose a power $b=\ell^a$ as follows. If $\ell>D^{1/3}$ take $a=1$. Otherwise take the first power at least $D^{1/3}$. Then $D^{1/3}\le b\ll D^{2/3}$. Lift a square root of $-D\bmod\ell$ to a root modulo $b$ and take an odd integer $n$ in its class with $|n|\le b$. Exactly one of the primes above $\ell$ divides $\alpha_n$, since $\ell$ divides neither $2$ nor $D$, and its $a$th power divides $(\alpha_n)$. Division by this power leaves a detected integral ideal of norm at most $(b+D/b)/4$. In particular
$$
                                 r\ll D^{2/3}.                    \tag{3}
$$
Rounding $\log(\sqrt D)/\log\ell$ to the nearest integer instead gives $r\ll\sqrt{D\ell}$, also allowing $a=0$. This gives $r\ll\sqrt D$ if a bounded odd prime splits.

## A class-group criterion and a divisor criterion

If the ordinary class group has exponent greater than two, choose a class outside its subgroup of elements killed by two. Minkowski supplies an integral ideal in that class of norm $\ll\sqrt D$. Inert prime ideals are principal and ramified prime ideals have order dividing two, so this ideal has a split prime factor. The inert dyadic prime is excluded automatically. This proves (3).

Also, unless $D$ has a prime factor greater than $D^{2/3}$, there is a divisor $b$ between $D^{1/3}$ and $D^{2/3}$. Either one prime is in that interval, or multiply factors below its lower endpoint until the product first reaches that endpoint. Equation (2) gives (3) again.

By the quadratic difference result, two sufficiently large different quartic parts give $D\gg_\epsilon P^{2\sqrt{\mathrm e}-\epsilon}$. Otherwise a single true quartic companion covers a product $m$ with $P/m$ bounded effectively by an absolute constant, fixing a small positive tolerance with $2\sqrt{\mathrm e}-\epsilon>3$. At every odd three-cycle the trace of the binary curve is odd and that of the companion is even, and $m$ divides their nonzero difference, of absolute value at most $4\sqrt r$. This includes a prime of additive reduction by the good-model comparison in the linked witness result. Thus (3) gives $D\gg P^3$ for this alternative. A bounded split prime gives the stronger $D\gg_\epsilon P^{2\sqrt{\mathrm e}-\epsilon}$ in the full-level statement.

Weinberger's Theorem 1 gives at most one imaginary quadratic field of discriminant magnitude greater than $5460$ whose class group has exponent two. The nine class-number-one fields have discriminant magnitude at most $163$. The bound $r\le(D+1)/4$ from (2) covers all bounded discriminants in this remaining signature and local type. These facts prove the stated exception count with a uniform effective constant on its complement. [Weinberger, *Exponents of the class groups of complex quadratic fields*, Acta Arith. 22 (1973), Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa22/aa2221.pdf).

## An effective saving even at the possible exceptional field

It suffices to treat a class group killed by two, with $D=sb$ and $b>D^{2/3}$ prime. Write $k=\omega(D)-1$. Genus theory gives $h(-D)=2^k$. The unconditional effective class number bound of Oesterlé gives
$$
 2^k\gg (\log D)\prod_{p\mid D}\left(1-\frac{2\sqrt p}{p+1}\right)
       \gg(\log D)\exp(-C\sqrt{k+1}).
$$
For the second inequality, remove primes below 17 with an absolute constant and use $-\log(1-2\sqrt p/(p+1))\ll p^{-1/2}$ on the rest. The sum of the inverse square roots of $k+1$ distinct primes is $O(\sqrt{k+1})$. See [Oesterlé, *Nombres de classes des corps quadratiques imaginaires*, Théorème 1 and §5.1](https://www.numdam.org/item/SB_1983-1984__26__309_0/). His estimate with a floor and with the largest factor omitted implies the displayed weaker product.

It follows effectively that $k\ge(1/\log2-o(1))\log\log D$ as $D$ increases. Since $s$ has $k$ distinct prime divisors, $s\ge k!$. Stirling's bound gives, for every fixed $c<1/\log2$ and sufficiently large $D$,
$$
                 s\ge\exp\{c\log\log D\,\log\log\log D\}.
$$
Now $s<D^{1/3}$, so (2) with divisor $s$ gives $r\ll D/s$. A common companion with $m\gg P$ yields $D\gg P^2s$. In particular $D\ge P$ for sufficiently large $P$, allowing $P$ in both iterated logarithms. The other quartic alternative and (3) already give a power saving beyond $P^2$. This proves (1).

## Testing the sign at the coefficient primes using the poles

In the genuinely ramified imaginary case write $D=R S_0$, where $S_0$ consists of the primes dividing $D$ at which $j$ has a pole and $R$ is the complementary factor. For every selected coefficient prime $p$,
$$
                 -D\equiv R\chi_{-4}(R)\pmod p,\qquad
                 \left(\frac{-D}{p}\right)=\left(\frac{p}{R}\right).
                                                               \tag{4}
$$
The symbol on the right is Jacobi, with value one for $R=1$. At a pole $q\mid S_0$ the prime $q$ is odd and differs from the potentially supersingular coefficient $p$. The two mod-$p$ Tate Frobenius eigenvalues are $\eta$ and $\eta q$, with $\eta=\pm1$. If $q$ splits in $\mathbf Q(i)$, Frobenius belongs to a nonsplit Cartan, where an element having rational eigenvalues is scalar, so $q\equiv1\bmod p$. If $q$ is inert, Frobenius lies in the other normalizer coset and has trace zero, so $q\equiv-1\bmod p$. Thus $S_0\equiv\chi_{-4}(S_0)\bmod p$. Since $D\equiv3\bmod4$, the claimed congruence follows, and quadratic reciprocity gives the symbol identity.

In particular, if $R=1$ every selected coefficient prime splits in $F$. More generally, if one selected prime $p$ has $(p/R)=1$, the split-power construction gives $r\ll\sqrt{Dp}$, using $p\le P\ll\sqrt D$ from the preceding bounds. A common companion with $m\gg P$ then gives $D\gg P^4/p$, and the other quartic alternative gives $D\gg_\epsilon P^{2\sqrt{\mathrm e}-\epsilon}$. For $R=1$ this gives the effective full-level exponent three in every case and $2\sqrt{\mathrm e}-\epsilon$ whenever $P$ is composite, since then its smallest prime factor is at most $\sqrt P$. In the possible large exceptional field of exponent two every split prime $\ell$ satisfies $\ell\ge\sqrt D/2$: the square of a prime above $\ell$ is principal but cannot be generated by a rational integer, and the norm of a nonrational algebraic integer of $F$ is at least $D/4$. By (1), all selected primes are below $\sqrt D/2$ for sufficiently large $P$. Thus all symbols $(p/R)$ must be zero or negative there.

If $D=bd$ with $d$ a prime pole and $b>1$ supported entirely on selected coefficient primes, the class group has positive four-rank. Put $d^*=\chi_{-4}(d)d$ and $b^*=\chi_{-4}(b)b$, so $d^*b^*=-D$. The pole congruence gives $d^*\equiv1\bmod p$ for every $p\mid b$. Conversely $(b^*/d)=(d/b)=(\chi_{-4}(d)/b)=1$: when $d\equiv3\bmod4$, the relation $D\equiv3\bmod4$ gives $b\equiv1\bmod4$. Thus this nontrivial factorization of the odd fundamental discriminant is of the second kind in the Rédei four-rank criterion. It cannot occur in a class group killed by two.

## Removing all coefficient primes

Let $V$ be the odd positive $1728$-contact product outside six and $S$ the radical of the poles outside six of odd order. Then the following stronger conclusion about external prime support holds uniformly in the inactive case:
$$
            \prod_{\substack{q\mid VS\\q\nmid P}}q\gg P^2.      \tag{5}
$$
Indeed $D\mid24VS$. In the real or dyadically unramified cases, and in the case of two sufficiently large different quartic parts, $D\gg_\epsilon P^{2\sqrt{\mathrm e}-\epsilon}$. Deleting the selected primes costs at most $P$, up to the fixed dyadic and triadic factors; take $\epsilon<2\sqrt{\mathrm e}-3$. In the remaining case take $b=\gcd(D,\operatorname{rad}P)$ in (2). The discriminant is odd and squarefree here. A common companion of size $m\gg P$ forces $r\gg P^2$, whereas $b\le P$. Thus $D/b\gg P^2$ directly, giving (5). The implicit constant in (5) is absolute and effective. These estimates constrain effective height and prime support while the general uniformity problem remains open.
