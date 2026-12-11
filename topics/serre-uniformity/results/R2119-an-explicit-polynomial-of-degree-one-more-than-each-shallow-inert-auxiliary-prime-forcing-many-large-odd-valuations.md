# An explicit polynomial of degree one more than each shallow inert auxiliary prime forcing many large odd valuations

Let $E/\mathbf Q$ be non-CM of integral invariant $J$, with an actual nonsplit-normalizer prime $p>37$ of rotation field $M=\mathbf Q(\sqrt{-3})$, $p\equiv2\bmod3$, and $E[p]\simeq A_C[p]$ for $A_C:y^2=x^3+C$. Take any prime
$$
              5\le\ell<p^2/16,\qquad \ell\ne p,\qquad
              \ell\equiv2\bmod3,\qquad w=v_\ell J\in\{1,2\}.
$$
No assumption on the global image at $\ell$ is required. Choose an integral short model $y^2=x^3+A x+B$ and define
$$
       h=v_\ell\Delta,\qquad d=(\ell-1)/2,\qquad a=hd/6-1+w/3.
$$
For every line $V$ of $E[\ell]$ put
$$
      Z_V=\frac{3}{\ell^a}
                 \prod_{P\in(V\setminus\{0\})/\{\pm1\}} x(P),\qquad
      G(U)=\prod_{V}(U+Z_V).
$$
The finite product uses one point per unordered pair.

**Theorem.** We have $a\in\mathbf Z$ and $G\in\mathbf Z[U]$. There is a nonzero $\lambda\in\mathbf F_\ell$, given explicitly by the coefficient of $U^\ell$ modulo $\ell$, with
$$
      G(U)\equiv U^\ell(U+\lambda)\pmod\ell,\qquad
      G(U)\equiv U^{\ell+1}\pmod3 .
$$
Take $U=1+3n$ with $U(U+\lambda)$ nonsquare modulo $\ell$. Every such $G(U)$ has a prime divisor $q$ to **odd** valuation with
$$
 \begin{gathered}
       q>p^2/16,\qquad 3\mid v_qJ,\qquad
        \left(\frac{q}{\ell}\right)\left(\frac q3\right)^d=-1,\\
                q>p^2/4\quad\text{when }q\equiv2\bmod3 .           \tag{1}
 \end{gathered}
$$
In any interval of $X=\lfloor p^2/16\rfloor$ consecutive integers $n$, the number of distinct such primes is at least
$$
                      \frac{\ell-1}{2(\ell+1)}
                       \left\lfloor\frac X\ell\right\rfloor
                                         \gg \frac{p^2}{\ell}.     \tag{2}
$$
These are divisors of the auxiliary values. The conclusion does not require them to divide $J$.

## 1. One distinguished factor

Use the two Newton slopes of [the inert inertia computation](R2119-exact-inertia-in-the-real-cyclotomic-class-extension-at-every-inert-auxiliary-prime.md), §2. That local computation uses only the comparison at $p$ and $w=1,2$. In particular $h$ is even, $h\equiv-w\bmod3$, so $a$ is integral. Scaling by $\pi=\ell^{h/12}$ gives a good model, and for a torsion point the formal parameter $z$ on the scaled model satisfies
$$
     v_\ell z=
       \begin{cases}
          (1-w/3)/(\ell-1)&\text{on the nonzero canonical line},\\
          w/(3\ell(\ell-1))&\text{off that line}.
       \end{cases}
$$
Here the canonical line consists of zero and the $\ell-1$ points with larger valuation. In the original model $v_\ell x(P)=h/6-2v_\ell z$, since the abscissa on the good model begins with $z^{-2}$. The product of the $d$ abscissas has valuation exactly $a$ on the canonical line, and strictly larger valuation on every other line. Thus at each chosen place over $\ell$ exactly one $Z_V$ is a unit and all others have positive valuation.

At any prime different from $\ell$ the $\ell$-torsion abscissas on the integral model are integral. Indeed a negative abscissa valuation would put a nonzero point in the formal kernel at infinity, where multiplication by $\ell$ is invertible. All the $Z_V$ are therefore integral everywhere and divisible by three over three. Galois permutes the factors, proving the integrality and the two polynomial congruences. The one nonzero residue over $\ell$ belongs to $\mathbf F_\ell^\times$ by the rational coefficient of $U^\ell$.

## 2. A character on the line stabilizer

Use the quadratic character
$$
      \psi=\left(\delta_\ell\chi\right)^d
$$
where $\delta_\ell$ is the mod-$\ell$ determinant and $\chi$ the sign of $M$. At $q\nmid3\ell$ its value is the product of symbols in (1). For each of the following rational primes $q\nmid3\ell$, the character is trivial on the intersection of a decomposition group at $q$ with **any** line stabilizer:
$$
           q<p^2/16,\qquad\text{or}\qquad
           3\nmid v_qJ,\qquad\text{or}\qquad
           q\equiv2\bmod3,\quad q<p^2/4 .                         \tag{3}
$$
For the first two conditions use §1 of the inert inertia computation. The local assertion there is independent of global fullness. On a decomposition element $g$, if $\chi(g)=1$ the polynomial on $E[\ell]$ is that of multiplication on $\mathbf F_{\ell^2}$. An eigenvalue $u\in\mathbf F_\ell$ must be double. If $\chi(g)=-1$ the trace is zero and the two roots are $u,-u$. In both cases a stable line gives $\delta_\ell(g)=\chi(g)u^2$, hence $\psi(g)=1$.

For the last condition only the range $p^2/16\le q<p^2/4$ needs checking. Here $q\ne p,\ell$ and the companion trace at **every** arithmetic Frobenius lift is zero since $q$ is inert. Hence the traces for the source agree integrally at all these lifts by $2\sqrt q<p$. Inertia traces already agree by their bound two. The same Cayley–Hamilton argument as in [the five-torsion calculation](R2119-a-real-cyclic-quartic-class-extension-over-the-five-torsion-pair-field.md), §1, gives the required characteristic polynomials on the decomposition group.

Now factor $G(U)$ over Galois orbits of lines. For any orbit take a representative $V$ and its line field $D_V$ fixed by the stabilizer. The corresponding product is the norm from $D_V$ of $U+Z_V$, even if several different lines have the same value. At any prime of $D_V$ over $q$ of residue degree $f$, the local line stabilizer contains a lift of the $f$-th power of rational Frobenius. Thus for $q$ in (3) with $\psi(q)=-1$, every such $f$ is even. Consequently $v_q G(U)$ must be even whenever the value is nonzero.

## 3. Counting the required primes

For the specified integers $U$, the nonzero value $G(U)$ is prime to $3\ell$ and has $\psi(G(U))=-1$ by the polynomial congruences. The character is even, so the sign of the integer has no effect. Some prime of odd valuation with $\psi(q)=-1$ must occur. By §2 this prime fails all conditions in (3), proving (1) since the rational thresholds cannot be prime integers.

There are precisely $(\ell-1)/2$ allowed classes of $n\bmod\ell$. Indeed away from $U=-\lambda$ the test is nonsquareness of $U/(U+\lambda)$, and this fractional linear map attains every nonsquare exactly once. Each $q$ of (1) divides at most $\ell+1$ of the values on the interval, since $X<q$ and $G(1+3n)$ has degree $\ell+1$ modulo $q$ with nonzero leading coefficient. Counting full blocks of length $\ell$ proves (2).
