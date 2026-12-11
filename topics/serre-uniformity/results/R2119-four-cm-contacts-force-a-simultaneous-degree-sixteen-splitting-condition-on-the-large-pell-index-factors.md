# Four CM contacts force a simultaneous degree-sixteen splitting condition on the large Pell index factors

Work on the aligned integral three and four marking with $K=D=K_3$ and $n_0=0,-1$ in [the five-row table](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md). Let $p$ be sufficiently large and put
$$
    H=\log|J|,\quad m=|n-n_0|,\quad
    \epsilon=2+\sqrt3,\quad R=\operatorname{ord}_p(\epsilon).
$$
Here $R$ is the order in the units of the reduced quadratic algebra. Write $J_j$ for the Pell invariant at any signed index $j$.

**Theorem.** There is an absolute $c>0$ such that if
$$
                               H\le c p\log R,                      \tag{1}
$$
then $p$ is inert in **all four** fields of discriminants $-3,-7,-11,-19$. Moreover $m=B L$ for coprime positive integers satisfying
$$
 \log B\ll H/p,\qquad L>1 ,
$$
where every prime $\ell\mid L$ splits completely in the real field
$$
                    \mathbf Q(\sqrt3,\sqrt7,\sqrt{11},\sqrt{19})
$$
and satisfies
$$
                    \ell\equiv(-4/\ell)\bmod\operatorname{lcm}(12,R).
                                                                    \tag{2}
$$
In particular $J\equiv J_{n_0+B}$ or $J_{n_0-B}\bmod p$. The possible primes before the progression (2) have density $1/16$ by the independence of the four square classes. All prime factors of $m$ not satisfying both requirements go into the same bounded product $B$ with their full multiplicities.

For every fixed $0<\delta<1/2$, the number of primes $P\le p<2P$ for which $R\le P^\delta$ is $O_\delta(P^{2\delta}/\log P)$. Thus away from these primes the theorem applies with the height threshold $c\delta p\log P$. If $1/3<\delta<1/2$, the factor $L$ then has at most two prime factors with multiplicities.

## 1. Removing the small orders

Let $U=163\prod_{3\le q\le89,\ q\ \mathrm{prime}}q$. Write $m=2^a3^b V$ with $(V,6)=1$. We have $4U\mid m$ by [the common modulus](R2119-a-common-pell-modulus-for-every-aligned-three-and-four-row-and-every-aligned-eight-row.md). In particular $a\ge2$, $b\ge1$. By [the fourth, third and sixth roots](R2119-a-third-mandatory-inert-cm-field-and-an-order-test-from-the-fourth-third-and-sixth-roots-on-the-aligned-pell-rows.md), $p$ is inert for $d=3,11,19$ in $\mathbf Q(\sqrt{-d})$, and splitting for $d=7$ would imply $R\mid 2\cdot3^b$. Also $v_2(R)\le1$ since $p\equiv2\bmod3$ and $R\mid p-(3/p)$.

Apply [the prime-power order restriction](R2119-a-prime-power-order-restriction-on-all-thirteen-aligned-pell-rows-by-counting-singular-branches.md) first with the actual CM representative. For $\ell=3$ its modulus $r$ has $v_3(r)=1$. For $1\le j\le b-1$ with $3^j\le R^{1/2}$ it charges $j\log3$ in the total $O((H+\log p)/p)$. In this proof charging an index means including its stated weight in such a bound. The order $R$ tends to infinity with $p$ because $\epsilon$ is fixed and not torsion. Thus under (1) we have
$$
                             3^b<R^{1/4}.
$$
Otherwise the preceding sum would be $\gg(\log R)^2$. This proves inertness for $d=7$ too. Likewise under (1) every power of each fixed prime $\ell\le 163$ in $m$ can be included at weight $\log\ell$, at a total cost $O(H/p)$. Indeed $H\gg p$ already follows from charging the fixed prime $17$ at exponent one for large $R$, or from the integral height lower bound. For a fixed $\ell$ all powers in $m/r$ with $\ell^j\le R^{1/2}$ are charged by the prime-power restriction since the reduced order exceeds both $4U$ and $2(\ell+1)$. If the exponent extended beyond this range their total cost would be at least $\tfrac13\log R$, impossible on taking $c$ small. Restoring the fixed factor $r$ costs $O(1)$.

## 2. Four common tests

Here are the choices of the base unit $\gamma=\epsilon^T$, the order $r$, and the index $M$ in the norm test. We vary $d$, writing $J^{(d)}$ for the corresponding CM invariant of discriminant $-d$. All $M$ are positive integers.
$$
\begin{array}{c|c|c|c|c}
 d & n_0 &T&r&M\\ \hline
 3,19 & J_{n_0}=J^{(d)} &1&r_d&m/r_d\\
 3,19 & J_{n_0}\ne J^{(d)} &2^{a-1}&r_d&2m/(T r_d)\\
 11 &0,-1&2^a&132&m/(33T)\\
 7 &0&2^{a-1}3^b&84&m/(14T)\\
 7 &-1&2^{a-2}3^b&84&m/(28T)
\end{array}
       \qquad r_3=12,\quad r_{19}=228 .
$$
Use the norm factors $\mathrm N_{\mathbf Q(\zeta_r)/\mathbf Q(\sqrt{-d})}(\gamma^v-\zeta_r)$ with $v\mid M$. The first row is the original order restriction. In the second row $(\epsilon^T)^v$ having order $r$ gives $\epsilon^{n-n_0}=-1$ on reduction, since $M/v$ is odd. These primes give the invariant at the reversed sign. For the last three rows the same order condition gives the fourth, sixth or third roots, respectively. In the fourth and fifth rows $M/v$ is prime to six, and in the third row it is odd. Thus all contacts in each row give precisely the designated CM invariant. In each case the primes of a norm factor split completely in $\mathbf Q(\zeta_r)$ by the same order test at $2,3,d$ and $q-(3/q)$ as in the two cited calculations. They split also in $K=D$ by the sign at that invariant.

We record why the entire prime-power argument still works for these varying $T$. At each contact the depth of $\gamma^{rM}-1$ is bounded above by the depth of $J-J^{(d)}$. Indeed $q\nmid r$, so $\gamma^v$ agrees to the full depth of $\gamma^{rM}-1$ with a root of order $r$ when $q\nmid M/v$. More generally $\epsilon^{n-n_0}$ agrees to that depth with its designated root of order $1,2,4,6$ or $3$ directly, since $rTM$ equals $m$ times that order and $q$ is prime to six. Substituting in the two Pell coordinates gives the depth assertion. This is sufficient also for the repeated-prime step of the order restriction. The bad mass bound applies at each of the four fixed invariants by inertness and the same rectangular determinant. The rational functions and singular-branch tests depend only on $r$, and the extra values $r=84,132$ pass the squarefreeness check of §3 of the order restriction verbatim, by adding $84,132$ to its list. When testing any $\ell>163$ the needed divisors $us$ in its §4 (use $s=5$) are still available since $M$ contains every odd prime of $U$ away from $r$. The proof of (1) of that result therefore applies for these $\ell$ with
$$
         R_d=\operatorname{ord}_p(\epsilon^T),\qquad
                   \chi_d'=\chi_{12}\chi_{-d}.
$$
All four orders are at least $R/(2\cdot3^b)>R^{3/4}/2$ and divide $R$. They have a common odd divisor at least $R/(2\cdot3^b)$, since all $T$ divide $2^a3^b$. Their two-parts are at most two. Thus in the two alternatives of that result the one requiring exact two-part $2^{1+v_2(\ell+\chi_d'(\ell))}$ cannot occur.

## 3. Taking full prime powers

For $\ell>163$ dividing $m$, write $\beta=v_\ell(m)$. The test at $d$ includes each $j=1,\ldots,\beta$ of weight $\log\ell$ whenever
$$
     R_d/\gcd(R_d,\ell^{j-1})>4U,\qquad
     R_d/\gcd(R_d,\ell^{j-1})\nmid\ell-\chi_d'(\ell).                 \tag{3}
$$
All these weights over all four fields total $O(H/p)$.

If $\ell\mid R_d$, every exponent is charged under (1) for $c$ small. To see this, put $\nu=v_\ell(R_d)$. All $j\le\min(\beta,\nu)$ satisfy the nondivisibility in (3). Unless they all satisfy the size condition too, the preceding charged powers would already cost at least $\log(R_d/(4U))$, impossible. If $\beta>\nu$, we therefore have $\nu\log\ell\le C H/p<\tfrac14\log R$ on shrinking $c$. Thus $R_d/\ell^\nu>R^{1/2}/2$ and $\ell<R^{1/4}$. All later exponents satisfy (3) as well.

If $\ell$ is coprime to all four orders and one divisibility $R_d\mid\ell-\chi_d'(\ell)$ fails, again all exponents are charged. Otherwise the four signs must coincide since the orders have a common divisor greater than two. Also include all $\ell$ with $(3/\ell)=-1$ at their full multiplicities by [the incompatible phase test](R2119-a-prime-power-cost-in-the-aligned-pell-index-even-when-both-cm-fields-are-inert.md). On the remaining primes we have $(3/\ell)=1$ and
$$
      \chi_d'(\ell)=(-4/\ell)\quad(d=3,7,11,19).
$$
Here we used that $\chi_3'$ is the restriction of $\chi_{-4}$. Substituting $\chi_{12}(\ell)=1$ gives $(d/\ell)=1$ for each of the four $d$. The signs at three and four give the congruence in (2) modulo twelve. One $T$ in the table is one, so the same congruence holds modulo $R$.

Put into $B$ all the full prime powers included above and set $L=m/B$. The combined bounds give $\log B\le C' H/p$. Since $H\asymp m$ by the Pell height expansion, $H\gg p$ and $R\le p+1$, shrinking $c$ once more gives $B<m$. This proves the factorization. Multiplying (2) over $L$ yields $L\equiv\pm1\bmod R$, and the invariant congruence follows immediately from the Pell pair.

Finally primes with $R\le P^\delta$ divide the nonzero norms of $\epsilon^j-1$ for $j\le P^\delta$, whose total logarithmic size is $O(P^{2\delta})$. This proves the prime count. In the complementary range every prime of $L$ is at least $R-1>P^\delta-1$, so three such factors would exceed $m\ll P\log P$ when $\delta>1/3$.
