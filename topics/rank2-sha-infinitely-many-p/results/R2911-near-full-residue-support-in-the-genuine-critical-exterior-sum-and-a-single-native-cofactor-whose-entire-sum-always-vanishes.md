# R2911 — Near-full residue support in the genuine critical exterior sum and a single native cofactor whose entire sum always vanishes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-near-full-residue-support-in-the-genuine-critical-exterior-sum-and-a-single-native-cofactor-whose-entire-sum-always-vanishes.md)。以下保留全部证明正文。

# Near-full residue support in the genuine critical exterior sum and a single native cofactor whose entire sum always vanishes

Let $A:y^2=x^3+225$, $B=E_{2025}$, and $K=\mathbf Q(\omega)$ with $\omega$ a primitive cube root. Fix $h\ge1$, $r\ge h+1$ and $d\equiv1\bmod720$ positive. At a sufficiently large strong prime $q$ put $Y=q^r$, $n=q^h$ and
$$
 U_d=\left(\frac{Q_{dq^r}Q_{dq^{r-2}}}{Q_{dq^{r-1}}^2}\right)^2.
$$
For $\mathfrak b\mid l$ at a split exterior prime, let $k_{q,j}(\mathfrak b)$ be the [fixed cubic unit power-residue sum](../notes/2026-12-13-a-fixed-cubic-cyclotomic-unit-evaluates-the-entire-original-ordinary-logarithm-on-its-actual-exterior-prime-divisors.md) at level $q^j$. The actual summand $t_{l,j}=v_{\mathfrak b}(U_d)k_{q,j}(\mathfrak b)$ is independent of orientation. The levels are compatible under reduction.

For every fixed positive $B_0$, outside $O_{h,r,d,B_0}(X/\log^{B_0}X)$ strong primes $q\in[X,2X]$, there is a set $\mathcal L_d$ of $\gg_{r,d}Y/(\log Y)^{11/6}$ rational primes in one native band $l\asymp_d Y$, all with nonzero valuations bounded in absolute value by a constant depending on $d$. For every $1\le j\le h$, every $S\subseteq\mathbf Z/q^j$ and this same set,
$$
       \#\{l\in\mathcal L_d:t_{l,j}\in S\}
                \ll_d |S|\left(q+\frac{Y}{q^j}\right).                    \tag{1}
$$
In particular at the critical depth $r=h+1$ the sum still has $\gg_{h,d}Y/(\log Y)^{11/6}$ unit summands in this band. Its unit summands there already take $\gg_{h,d}q^h/(\log Y)^{11/6}$ distinct values. These estimates apply simultaneously on any fixed finite set of cofactors.

Two single native angles exhibit different total sums with this same dispersion. For $d=1$ the sum measures the original derivative to depth $h$. For $d=uv$ with $u,v$ distinct primes congruent to $-1\bmod720$, its total is zero modulo $q^h$ at **every** sufficiently large strong $q$ and every permitted depth. No subtraction of different samples is used in the zero example.

## The angular lattice at the critical depth

Write $Q=q^{j+1}$ in this paragraph. Since $q$ splits in $K$, the two coordinates modulo $Q$ identify $\mathcal O_K/Q$ with $(\mathbf Z/Q)^2$. For a prime ideal $\mathfrak b$ over a split $l\ne q$, choose a generator $\beta$; write $\beta=x+y\omega$ with $x,y\in\mathbf Z$. Such a pair is primitive because its norm is prime. In the ratio of the two split coordinates the generator gives $\beta/\bar\beta\bmod\pi^{j+1}$. Replacing the generator by a unit only supplies a prime-to-$q$ root of unity. The exterior reciprocity theorem applied to $U=\beta/\bar\beta$, which has exactly one rational prime divisor, gives
$$
 k_{q,j}(\mathfrak b)\equiv (1-q^{-1})d_0\log_q(\beta/\bar\beta)\pmod{q^j},
 \qquad d_0=-(1+\omega)/(1-\omega).
$$
On units modulo $Q$ the map $x\mapsto (1-q^{-1})d_0\log_q x\bmod q^j$ is onto with kernel of order $q-1$. Thus specifying a value of $k_{q,j}$ allows precisely $q-1$ ratios of two unit coordinates. Each fixed ratio defines a single projective line modulo $Q$. The linear change from the split coordinates to the basis $1,\omega$ has unit determinant modulo $Q$ since $q\ne3$.

In the disk $N\beta\le C_dY$, a fixed projective line contains at most $O_d(1+Y/Q)$ primitive integral directions. Indeed two distinct directions, with signs identified, have a nonzero integral determinant divisible by $Q$. Both vectors have Euclidean length $O_d(\sqrt Y)$, so their unoriented angular separation modulo $\pi$ is $\gg_d Q/Y$ whenever both occur. Identical primitive directions coincide up to sign. This spacing argument retains its strength when $Y=Q$. For each prescribed residue of $k_{q,j}$ there are consequently $O_d(q+Y/q^j)$ possible directions.

## Applying the spacing to the original columns

The [bounded-valuation bands on prime-power indices](../notes/2026-12-12-the-actual-native-kummer-extensions-at-prime-power-indices-and-their-exact-inertia-at-the-ordinary-prime.md) supply $\mathcal L_d$ as above: their logarithmic prime weight is $\gg_{r,d}Y/(\log Y)^{5/6}$ and all these primes have size $\asymp_d Y$. If that argument uses a cofactor list containing $1$ and $d$, use the diagonal band for $d$. The two lower-depth factors of $U_d$ have zero valuation there. For any of the finitely many possible signed nonzero values $b=v_{\mathfrak b}(U_d)$, multiplication by $b$ is invertible modulo $q^j$ for sufficiently large $q$. The allowable unweighted residues for $t_{l,j}\in S$ thus form at most $|S|$ classes per valuation. The spacing bound proves (1).

For the nonunits take $j=1$ and $S=\{0\}$, obtaining $O_d(q+Y/q)=o(Y/(\log Y)^{11/6})$. For each individual residue at $j=h$, use $q\le Y/q^h$; dividing the count of unit summands by the maximal occupancy proves the stated size of the support.

The normalization of the exact total is
$$
    \sum_l t_{l,h}\equiv
 12(1-q^{-1})d_0\log_q(1+q)\,u_B^r a_d(B)\Lambda_q^*\pmod {q^h}.
$$
When $d=1$ its multiplier of $\Lambda_q^*$ is a unit. When $d=uv$ as above, Dirichlet's theorem supplies the two distinct primes, each is inert in $K$ and of good reduction for $B$. The CM newform of $B$ has $a_u(B)=a_v(B)=0$, and coprime multiplicativity gives $a_{uv}(B)=0$. Such $d$ is $1\bmod720$, so all the band and residue conclusions apply to the single $U_{uv}$ itself. This supplies an unconditional fully dispersed zero control at the same critical depth as the genuine central reading. Establishing nonzero totals for infinitely many study primes requires information about the signed correlation distinguishing these cofactors.
