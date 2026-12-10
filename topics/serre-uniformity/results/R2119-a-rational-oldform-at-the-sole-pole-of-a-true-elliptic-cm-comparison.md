# A rational oldform at the sole pole of a true elliptic CM comparison

**Proved.** Fix a rational CM elliptic curve $A$ and a non-CM $E/\mathbf Q$. Let $p>37$ be an actual exceptional nonsplit-normalizer prime for $E$, good supersingular for $A$, and $W=p^h$ an attained level. Suppose some rational quadratic twist $E'$ satisfies $E'[W]\simeq A[W]$ as $G_{\mathbf Q}$-modules. Then effectively
$$
                 \operatorname{rad}(\operatorname{den}j(E))\gg_A W^2 .
$$
For an integral invariant the radical is one. In particular a sole pole $q$, of either splitting type and any pole order, satisfies $W\ll_A\sqrt q$. This applies even if the binary and ternary modules of the two curves agree.

## Reduction types after the quadratic normalization

Let $S$ consist of two, three and the bad primes of $A$. At $\ell\notin S\cup\{p\}$ where $E'$ is potentially good, its finite inertia is trivial on $E'[p]$ and consequently on the good model: finite geometric inertia acts faithfully on prime-to-$\ell$ torsion of order $p>37$. Thus $E'$ is good there. A potentially multiplicative prime outside $S$ has a quadratic twist of the Tate representation; unramified mod-$p$ representation forces the twisting sign to be unramified since $p$ is odd. It is an actual multiplicative prime of $E'$, of conductor exponent one and coefficient $a_q(E')=\pm1$.

At the coefficient prime the [own-prime inertia formula](R2119-one-common-quadratic-row-on-all-actual-cartans-with-the-same-moving-field.md) gives the inertia constituent $\omega_2^{1-n(p^2-1)/12}$ and its $p$-conjugate, with $n=v_p(\Delta_{\min}(E'))$. The good supersingular curve $A$ has constituents $\omega_2,\omega_2^p$. Equality with $\omega_2^p$ for the displayed constituent would force $p+1\mid12$ on taking twelfth powers. Equality with $\omega_2$ gives $12\mid n$. At a potentially good prime $p\ge5$ the minimal discriminant valuation divisible by twelve is zero by the tame minimal types. Thus $E'$ also has good supersingular reduction at $p$, and both newform coefficients there vanish.

Deplete the newforms of $E'$ and $A$ at $S$. At a good $\ell$ use $1-a_\ell V_\ell+\ell V_\ell^2$, at a multiplicative $\ell$ use $1-a_\ell V_\ell$, and at an additive $\ell$ use the identity, where $V_\ell f(z)=f(\ell z)$. The Euler recurrences show that each depletion sets all coefficients at multiples of $\ell$ to zero and retains the others. All conductor exponents at the fixed primes are bounded absolutely for rational elliptic curves. Thus the contributions of $S$, including the indicated degeneracy operations, divide a fixed effective level $L_A$ supported there; exponent ten at each such prime suffices.

If $j(E)$ is integral the depleted forms have common level $L_A$. They differ by nonisogeny and strong multiplicity one. The characteristic-zero weight-two Sturm bound supplies a differing coefficient at a bounded index, and multiplicativity and the good prime-power recurrence supply a differing good prime $\ell\ll_A1$. The coefficient cannot be $p$. The actual $W$ divides its nonzero trace difference, bounded by $4\sqrt\ell$. This proves the integral case. At any pole the primitive Tate line gives $q\equiv\pm1\bmod W$, with the outside case detected by trace and the Cartan case scalar on a primitive eigenline. A sole pole lying in $S$ therefore bounds $W$ in terms of $A$.

## Matching the first Euler coefficient at the variable prime

Suppose the sole pole is $q\notin S$. Let $f,a$ be the depleted forms of $E',A$, of respective levels dividing $L_Aq,L_A$. In the rational oldspace at $q$ use
$$
                 g=a+(a_q(E')-a_q(A))V_q a
                         \quad\text{at level }L_Aq .
$$
The nonisogenous curves have differing good coefficients outside $Sq$ by multiplicity one, so $f-g\ne0$. The weight-two Sturm bound on $\Gamma_0(L_Aq)$ supplies a differing index $n\le[\mathrm{SL}_2(\mathbf Z):\Gamma_0(L_Aq)]/6\le C_Aq$. If $q\le C_A$, use $W\le q+1$. Otherwise $n<q^2$. An index meeting $S$ has both coefficients zero. At an index prime to $q$, $g$ has the coefficients of $a$; at $n=qm$, $(m,q)=1$, the coefficients of $g,f$ are $a_q(E')a_m(A)$ and $a_q(E')a_m(E')$, respectively. These exhaust all possibilities. Multiplicativity and the common good recurrence $a_{\ell^{j+1}}=a_\ell a_{\ell^j}-\ell a_{\ell^{j-1}}$ therefore supply a prime $\ell\le C_Aq$, outside $Sq$, with differing traces. They coincide at $p$, so the genuine representation congruence gives
$$
              W\le |a_\ell(E')-a_\ell(A)|\le4\sqrt{C_Aq}.
$$
Only the first Euler coefficient at $q$ is needed. For at least two poles their product is at least $(W-1)^2$, proving the remaining case. The constants may be maximized over any fixed finite list of references.


For the coefficient bound see J. Sturm, *On the congruence of modular forms* (1987), Theorem 1, applied to integral coefficients modulo all primes, or equivalently the usual valence inequality in characteristic zero.
