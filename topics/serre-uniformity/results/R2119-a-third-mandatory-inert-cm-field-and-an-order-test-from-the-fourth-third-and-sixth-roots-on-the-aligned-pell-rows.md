# A third mandatory inert CM field and an order test from the fourth, third and sixth roots on the aligned Pell rows

Use the sign equalities and markings of [the five aligned Pell rows](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md), with $p>6833$ and $n_0\in\{0,-1\}$. Write
$$
     \epsilon=2+\sqrt3,\qquad m=|n-n_0|,\qquad
     a=v_2(m),\quad b=v_3(m).
$$

**Theorem.** The prime $p$ is inert in all three fields of discriminants $-3,-19,-11$. If it splits in the field of discriminant $-7$, then
$$
         p\equiv5\bmod12,\qquad
         \operatorname{ord}_p(\epsilon)\mid 2\cdot 3^b,\qquad
         J\equiv J_0\bmod p,
$$
where $J_0$ denotes the value at $n_0$. The number of such split primes $p\le X$ is $O(\sqrt X/\log X)$.

The first two inertness assertions follow from [the sign-reversed comparison](R2119-the-sign-reversed-cm-test-on-four-of-the-five-aligned-pell-rows.md). We continue the comparison with two further rational CM values.

## 1. Three more rotations of the Pell pair

For $(1+\sqrt3)\epsilon^n=x+w\sqrt3$ and $z=\epsilon^{n-n_0}$ one has
$$
         x=x_0(z+z^{-1})/2+\sqrt3(z-z^{-1})/2,
$$
because the second coordinate at either $n_0$ is one. Here $x_0=1$ for $n_0=0$ and $x_0=-1$ for $n_0=-1$. Use $s=x-1$ and $J=[4s(4-s^3)]^3$.

* If $z$ has order four, $x=\pm\sqrt{-3}$, so $s$ is twice a primitive cube root, $s^3=8$, and $J=-32768$.
* If $z$ has order six when $n_0=0$, or order three when $n_0=-1$, then $x=(1\pm3\mathrm i)/2$, where $\mathrm i^2=-1$. Thus $s=(-1\pm3\mathrm i)/2$, $4s(4-s^3)=-15$, and $J=-3375$.

These identities hold also in residue fields of characteristic greater than three. The two resulting invariants have CM by the maximal orders of $k=\mathbf Q(\sqrt{-d})$ for $d=11,7$ respectively by [Table 5](https://mathstats.uncg.edu/sites/yasaki/publications/neg23paper.pdf#page=18).

## 2. Three exact tests for each field

Put $r=12d$. Use the following exponents and multipliers.
$$
\begin{array}{c|c|c|c}
 d & n_0 & t & u\\ \hline
 11&0,-1&2^a &1,5,7\\
 7&0&2^{a-1}3^b&1,5,11\\
 7&-1&2^{a-2}3^b&1,5,11
\end{array}
$$
These choices use $a\ge2$ and $3\cdot5\cdot7\cdot11\mid m$ from the original modulus. Suppose $p$ splits in the tested field $k$. In $\mathbf Q(\zeta_r)$ put $y=\epsilon^t$ and
$$
           \alpha_u=\mathrm N_{\mathbf Q(\zeta_r)/k}(y^u-\zeta_r).
$$
Every prime $q$ under a prime of $y^u-\zeta_r$ satisfies $q\equiv1\bmod r$. At two and three the order of $\epsilon$ on reduction is at most two while $\zeta_r$ retains orders $3d,4d$ respectively. At $d$ the order of $\epsilon$ divides $10$ or $8$ for $d=11,7$ respectively, while $\zeta_r$ retains order twelve. At all remaining $q$ we have $r\mid q-(3/q)$, forcing the assertion.

The order of $(y^u)^{m/(tu)}$ at such a prime is exactly four, six or three, respectively. Indeed the gcd of $m/(tu)$ with $r$ in the three rows is $33,14,28$. Thus §1 forces the indicated CM residue. Since $q\ge r+1$, neither invariant nor its difference with $1728$ vanishes at $q$ by direct factorization. The latter difference has class $[-d]$, so $q$ splits in $K=D$ and $q\ne p$. The Frobenius argument of §2 of the sign-reversed comparison now applies: at such an ordinary contact a Frobenius lift acts through the marked nonsplit Cartan and through a split Cartan by CM and splitting of $p$. It is scalar, so each prime over $q$ has a generator in $\mathbf Z+p\mathcal O_k$. Both fields have only sign units, whence $\alpha_u\in\mathbf Z+p\mathcal O_k$.

## 3. Elimination

The same relative norm calculation as in §3 of the sign-reversed comparison gives
$$
   \alpha_u=(y^u)^{-(d-1)}
       \big(A(y^u)+\sqrt{-3d}B(y^u)\big),\qquad
   A(X)+\sqrt{-3d}B(X)=
     \prod_{\chi_{12}(c)\chi_{-d}(c)=1}(X-\zeta_r^c),
$$
where the product is over units modulo $r$. Here $B$ is, up to a sign,
$$
\begin{aligned}
 d=11:\ &X-5X^3+6X^5+X^7-9X^9+9X^{11}-X^{13}
                              -6X^{15}+5X^{17}-X^{19},\\
 d=7:\ &X-3X^3+2X^5-2X^7+3X^9-X^{11}.
\end{aligned}
$$
These coefficients can be checked by the Newton recurrence in the cited §3. For $H(X)=B(X)/(X^3-X)$ the gcd of the two resultants of $H(X)$ against $B(X^5)$ and $B(X^v)$, with $v=7,11$ respectively, is $2^{50}5^4$ and $2^{22}3^{12}11^4$ respectively. This uses exactly the same recurrence and resultant code with pairs $(d,v)=(11,7),(7,11)$ and the substitution exponent seven replaced by $v$. Consequently $B(y^u)=0\bmod p$ for all three multipliers forces $y^2=1\bmod p$.

Since $p$ is inert in the field of discriminant $-3$, the integer $p-(3/p)$ has two-part two. In the first row the order of $\epsilon$ would divide two, impossible since $|\mathrm N(\epsilon^2-1)|=12$. Thus $p$ must be inert for $d=11$. For $d=7$ the order divides $2\cdot3^b$ and exceeds two. Therefore $3\mid p-(3/p)$, forcing $p\equiv5\bmod12$. Since $2\cdot3^b\mid m$, we obtain the invariant congruence.

For the count, primes with order dividing $2\cdot3^j$ for some $3^j\le\sqrt X$ divide the respective nonzero norms of $\epsilon^{2\cdot3^j}-1$, with sum of logarithmic sizes $O(\sqrt X)$. The prime number theorem for the smaller primes and division by $\tfrac12\log X$ for those above $\sqrt X$ give the stated bound. Larger orders require $p\equiv-1\bmod 3^{\lfloor(\log_3 X)/2\rfloor}$ and the Brun–Titchmarsh bound finishes.
