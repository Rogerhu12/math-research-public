# Prescribing the full prime-to-six depth on polynomially many auxiliary levels

Fix any actual exceptional prime $p>37$ on a non-CM elliptic curve over $\mathbf Q$. Take any prime $r>37$ satisfying
$$
          r\equiv-1\pmod{p-1},\qquad
               r\bmod p\text{ generates }\mathbf F_p^\times .        \tag{1}
$$
Use the original $r$-line differences in the negative part of the $r$-new quotient over their projective field, their free good-Hecke span and its restriction to exact level $rp^2$, as in [the arbitrary-image argument](R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime.md).

**Theorem (proved).** At **every** such $r$ the integral Hecke image on this span has an Eisenstein quotient $T_q\mapsto q+1$ for $q\nmid rp$, with modulus $n_r$ satisfying
$$
                n_r\mid (p-1)/2,\qquad p-1\mid 55296\, n_r .
$$
In particular for every prime $s\ge5$ dividing $p-1$, all principal inertia orders $s^j$ for $1\le j\le v_s(p-1)$ occur in this actual exact-level support, with Eisenstein congruence at a place over $s$. There is no condition on the image at $r$.

For every fixed $A>0$, there are at least $p^A$ distinct choices of $r$ below $O_A(p^{L_A})$ for some exponent $L_A$, simultaneously for all actual curves at this $p$. There are infinitely many choices altogether, all but finitely many having full image for each fixed curve.

## Proof

Take an $\mathbf F_p$-model of the geometric good special fibre. On the $r$-lines its Frobenius orbits $O$ have sizes one or two. The discriminant ratios $u_A$ are equivariant functions of a line, so $\prod_{A\in O}u_A\in\mathbf F_p^\times$. Consequently
$$
        \prod_{A\in O}V_A
           = r^{-12|O|}\left(\prod_{A\in O}u_A\right)^{r+1}
           = r^{-12|O|}\quad\text{in }\mathbf F_p^\times .
$$
Their joint order $N$ satisfies $p-1\mid24N$. This calculation does not require $p>r^2$.

By §2 of the arbitrary-image argument, before its final size estimate,
$$
            N\mid 2304 h_r n_r,\qquad
                     h_r=\operatorname{num}((r-1)/12).
$$
Every odd prime of $p-1$ is coprime to $h_r$ by (1), and if $4\mid p-1$ we have $v_2(r-1)=1$, so $h_r$ is odd. When $4\nmid p-1$ the two-part is already covered by the constant. This proves the divisibility. For $s\ge5$ the [inertia polynomial argument](R2119-many-eisenstein-inertia-orders-in-the-actual-thirteen-new-negative-support.md), §§2–4, now requires at least $v_s(p-1)$ distinct $s$-power orders above one. They all divide $p-1$, so this forces the entire list.

Finally choose one generating residue in (1). Lift this invertible class modulo $p(p-1)$ to invertible classes modulo $2^k p(p-1)$ with $2^k$ the least power of two at least $p^A$. There are $2^k$ such classes since the original modulus is even. Y. V. Linnik, [*On the least prime in an arithmetic progression. II. The Deuring–Heilbronn phenomenon*](https://www.mathnet.ru/eng/sm6202) (1944), proves a polynomial bound for the least prime in each class, with absolute exponent. These primes are distinct and at least $p-2>37$. This gives the finite assertion and also infinitude as $k$ grows. For a fixed curve use J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques* (1972), for eventual full image. The exact conductor argument in [the simultaneous rank theorem](R2119-nearly-cubic-free-rank-simultaneously-at-moving-auxiliary-primes.md) realizes the ranks for any finite collection independently on one combined curve.
