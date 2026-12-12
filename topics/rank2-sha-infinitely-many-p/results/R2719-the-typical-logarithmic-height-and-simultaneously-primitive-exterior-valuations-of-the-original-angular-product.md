# R2719 — The typical logarithmic height and simultaneously primitive exterior valuations of the original angular product

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-typical-logarithmic-height-and-simultaneously-primitive-exterior-valuations-of-the-original-angular-product.md)。以下保留全部证明正文。

# The typical logarithmic height and simultaneously primitive exterior valuations of the original angular product

Write $\beta=(2+\sqrt3)/6$. Let $q=\pi\bar\pi\in[X,2X]$ run over the original strong ray $\pi\equiv1\bmod720\mathcal O_K$, and use its actual norm-one representative $W_q$ of $Z_q^2$. There are a fixed finite set of rational primes $S$, a fixed bound $C$, and a fixed positive $c$ such that, except for $O_D(X/\log^D X)$ indices for each fixed $D>0$, all the following hold. One may enlarge $S$ to include two and three.

* Among the split exterior primes $cq<\ell<q$, those where $v_{\mathfrak l}Q_q$ is a nonzero integer supported on $S$ contribute $\gg X(\log X)^{\beta-1}$ to $h(Q_q)=3h(W_q)$. Here $\mathfrak l$ is one of the places over $\ell$, and the contribution is $\tfrac12|v_{\mathfrak l}Q_q|\log\ell$.
* There are $\gg X/(\log X)^{19/12}$ such distinct $\ell$. For $\gg X/(\log X)^{11/6}$ distinct $\ell$ the complete valuation also has $0<|v_{\mathfrak l}Q_q|\le C$.
* In particular every prime $t\notin S$ simultaneously fails to divide each of the selected nonzero valuations. The same assertion applies to $W_q$ after including three in $S$.

Consequently $h(W_q)=q(\log q)^{\beta-1+o(1)}$ in relative density on the strong ray, and on its intersection with any fixed exterior progression $q\equiv u\bmod H$, $(u,H)=(H,30)=1$. The upper half in this last statement follows by Markov's inequality from [the mean upper bound](../notes/2026-12-12-a-logarithmic-power-saving-in-the-mean-height-of-the-original-angular-product-from-both-five-adic-characters.md). The positively weighted lower bound below holds for all strong-ray primes outside an exceptional set smaller than any fixed negative power of the logarithm times $X$.

## The fixed residue slices of the signed coefficient

Use [the exact mean exponent](../notes/2026-12-12-the-exact-logarithmic-power-in-the-mean-height-of-the-original-angular-values-on-every-exterior-progression.md), writing $s=12$ or $4\sqrt{-3}$, $A=Ns$, $M=720$. It supplies a fixed old unit $y$ for which $g_y(x)=w(x,sy)$ has nonzero projection onto functions even under $x\mapsto\bar x$. Fix an old unit $x_0$ where that projection is nonzero. With the fixed inert obstruction primes $s_j$ for $1\le j<A$ there, a generator $\rho\equiv y\bmod M$ of a prime over $\ell$, and
$$
                q=A\ell+n,\quad 0<n<X/(2(A+1)),\quad
                           v_{s_j}(q-j\ell)=1,
$$
the entire marked valuation is $T_y(n)=6\sum_{Nx=n}g_y(x)$. Here $n$ is taken prime to the old primes.

We describe the residue restrictions with $q$ now fixed. At $2,3,5$ take $\ell$ in a fixed residue class given by the norm of a local lift of $y$, to sufficient abelian conductor precision in the old ray field. At each $s_j$ require a unit class for $\ell$ which is $q/j$ modulo $s_j$ and differs from $q/j$ by exact valuation one. The resulting $n=q-A\ell$ is a unit at $s_j$ because $s_j>A$. There is a common fixed modulus $D_0$ for these classes, including the old modulus and the $s_j^2$. Partition the possible $q$ by their classes modulo $J=A D_0$. In each resulting part we have chosen a fixed unit class $\ell_*\bmod D_0$ and a fixed unit class $n_*=q-A\ell_*\bmod J$. At old primes this last unit agrees with $Nx_0$ modulo $M$ since $q\equiv1\bmod M$ and $Nx_0+A Ny\equiv1\bmod M$. Lift $x_0$ to an element modulo $J\mathcal O_K$ having norm $n_*$. The norm on higher principal units is surjective at unramified old primes, and squaring on rational principal units suffices at three. At the inert $s_j$ the norm on units is surjective, including higher digits. The conjugate of this lift has the same norm. Thus imposing $Nx\equiv n_*\bmod J$ on $g_y(x)$ preserves nonzero even projection.

Let $T(n)=T_y(n)$ on this norm slice and zero elsewhere. For $n$ prime to $J$, write
$$
                              T(n)=\sum_\chi c_\chi r_\chi(n)
$$
with conjugate ray characters merged and with at least one nonzero $c_\chi$, as proved in the exact mean exponent. The norm slice amounts to norm-character twists and does not change any angular character. On the chosen stratum only one angular pair and its inverse occur: for $s=12$ the valuation two excludes $F_6$, and $s=4\sqrt{-3}$ was used when $F_2$ is entirely absent. All $\chi/\chi^c$ in the expansion are therefore a single order-six character $\phi$ or its inverse. This follows directly by evaluating the common angular character on $v/\bar v$.

If $m$ is squarefree and supported on split primes $v$ for which $\phi(\mathfrak v)\ne-1$, every $r_\chi(m)$ is a common positive number
$$
                        b(m)=\prod_{v\mid m}|1+\phi(\mathfrak v)|
$$
times a root of unity in one fixed finite group. Indeed at $v$ the central factor has phase one of the twelfth roots times a ray-character value, and conjugation does not change its absolute value. The factors of $b(m)$ lie in $\{1,\sqrt3,2\}$. For a rational split prime $r\nmid mJ$ and the ideal class $h$ of a place above $r$,
$$
                 T(mr)=\sum_\chi c_\chi r_\chi(m)
                                      \big(\chi(h)+\chi^c(h)\big).  \tag{2}
$$
Finite character orthogonality on the ray class group shows that for at least one $h$, $|T(mr)|\gg b(m)$. Indeed the distinct traces in (2) are pairwise orthogonal, of positive squared norm, and a fixed $c_\chi$ is nonzero. The choice of $h$ may depend on $m$ and uses only finitely many possibilities. Rational primes in its Frobenius conjugacy class give exactly the desired trace, with either orientation.

All nonzero values in (2) are $b(m)$ times one of finitely many nonzero algebraic numbers, because every phase above comes from the same finite group. The values $T(mr)$ are integers. Excluding rational primes below any zeros or poles of the finitely many algebraic numbers, and excluding two and three, proves that these integers are supported on one finite $S$. When $\phi(\mathfrak v)$ is a primitive cube root for every $v\mid m$, one has $b(m)=1$ and they are bounded by a fixed $C$. The finitely many residue slices can all use the same constants $S,C$.

## A lower bound at every prime index for Kane's positive model

Let $G$ be the prime weight $\log\ell$ at the primes $\ell\le2X$ with the required old ray Frobenius and $\ell\equiv\ell_*\bmod D_0$, and zero elsewhere. This is a fixed Chebotarev class in the old ray and cyclotomic compositum (or a fixed finite union). The class exists by the choice of the old local norm and the independent exterior residues. Its elementary approximation $G^\#$ in [Kane, definition preceding Theorem 4](https://cseweb.ucsd.edu/~dakane/chebGold.pdf) is nonnegative. On $\ell\equiv\ell_*\bmod D_0$ it equals a fixed positive constant times
$$
                 \prod_{v<z}(1-1/v)^{-1}\,
                          \mathbf1_{(\ell,\prod_{v<z}v)=1},
                   \qquad z=(\log(2X))^B,                           \tag{3}
$$
taking $D_0$ to include a conductor for the old maximal abelian subfield. Adjoining $\mathbf Q(\mu_{D_0})$ adds exactly its cyclotomic abelian constraints here: the intersection with the old field is its already included maximal abelian subfield, and its commutator subgroup is still the old commutator subgroup. This also follows by projecting an arbitrary lift of an old group element to the compatible cyclotomic component and taking commutators. The harmless difference between $v<z$ and $v\le z$ can be resolved by choosing the same endpoint throughout.

Consider three nonnegative functions $f(n)$ on $0<n<X/(2(A+1))$, zero off the norm slice. Use respectively $|T(n)|$ on the nonzero $S$-supported values, the indicator of such values, and the indicator of such values of absolute value at most $C$. For each we lower-bound
$$
                      S^\#(q)=\sum_{n+A\ell=q}f(n)G^\#(\ell).
$$
Take $n=mr$ with squarefree $m\le X^{1/3}$ as above, coprime to the fixed ramified primes of the fields being used, and choose the Frobenius class for $r$ furnished by (2). For the bounded-value indicator use only the primitive-cube-root primes in $m$. Restrict $c_1X/m<r<2c_1X/m$ with a sufficiently small fixed $c_1>0$. Then $r$ is the unique prime factor of $n$ greater than $X^{1/2}$; different $m,r$ produce different $n$. The selected class guarantees $T(mr)\ne0$, hence $n\equiv n_*\bmod J$ automatically. Thus $\ell=(q-mr)/A$ is integral and in its marked unit progression.

For each $m,q$, the number of these $r$ for which no prime below $z$ divides $\ell$ is
$$
                    \gg \frac{X}{m\log X\log z}.                    \tag{4}
$$
Here are the sieve details. At primes dividing $D_0$ the progression already makes $\ell$ a unit. For each remaining $v<z$, if $v\mid m$ there is no restriction since $q\ge X$ is prime. Otherwise a single class $r=q/m\bmod v$ is forbidden among the $v-1$ unit classes. Use the dimension-one lower-bound sieve with level $z^k$ for a sufficiently large fixed $k$. Its density product is at least a fixed multiple of $1/\log z$, by Mertens and convergence of the correction $\prod_{v>2}(1-(v-1)^{-2})$. Removing restrictions at primes of $m$ only increases the product and preserves the dimension-one interval bound. For the required level of distribution one may use the [Murty–Murty theorem as stated by Murty and Vatwani, §2](https://mast.queensu.ca/~murty/Remark.pdf), or its prime-to-discriminant formulation in [Ji, Kazdan and McDonald, Theorem 4.1](https://www.sciencedirect.com/science/article/pii/S0022314X20300901). The variable moduli are prime to the ray discriminant since their prime factors lie outside $D_0$. For a squarefree modulus there is a single forbidden joint class by Chinese remaindering. The sum of progression remainders up to $z^k$ is $O_E((X/m)/\log^E X)$ for every fixed $E$, uniformly since $X/m\ge X^{2/3}$. This is negligible in (4), and there are only finitely many choices for the Frobenius class. This proves (4).

After multiplication by the factor $\asymp\log z$ in (3), the three lower bounds are respectively a constant times
$$
              \frac X{\log X}\sum_{m\le X^{1/3}}\frac{b(m)}m,\qquad
              \frac X{\log X}\sum_{m\le X^{1/3}}\frac1m,\qquad
              \frac X{\log X}\sum_{m\le X^{1/3}}'\frac1m.           \tag{5}
$$
The sums refer to the squarefree allowed $m$, the prime on the last sum imposing the primitive-cube-root restriction. Their logarithmic exponents are $\beta,5/12,1/6$, respectively. For the first this is the six-value average of $|1+\phi|$ over split primes; the second counts five of the six values and the last counts two. Split rational primes have density one half, and prime ideals in the six character cosets are equidistributed by the fixed ray prime ideal theorem. The lower bounds for the harmonic sums follow by multiplying the squarefree Euler factors up to $X^\eta$ and retaining $m\le X^{1/3}$. As in [the harmonic lower bound, formula (6)](../notes/2026-12-12-a-square-root-logarithmic-lower-bound-for-the-mean-height-of-the-original-angular-values-in-every-exterior-progression.md), their normalized mean of $\log m$ is at most $3\eta\log X$, so a sufficiently small fixed $\eta$ suffices.

## Returning to the actual prime and the entire valuation

Write $S(q)=\sum_{n+A\ell=q}f(n)G(\ell)$. Take $B$ in (3) sufficiently large depending on $E$. Kane's Theorem 4 gives $\sup_\alpha|\widehat G(\alpha)-\widehat{G^\#}(\alpha)|\ll_E X/\log^E X$ with the ordinary additive Fourier series. Dilating its argument by the fixed coefficient $A$ preserves this bound. All three $f$ satisfy $\sum f(n)^2\ll X\log^3 X$, since $|T(n)|\ll d(n)$ and $d(n)^2\le d_4(n)$. Parseval gives
$$
                \sum_q |S(q)-S^\#(q)|^2
                       \ll_E X^3(\log X)^{3-2E}.                    \tag{6}
$$
Thus outside $O_D(X/\log^D X)$ integers $q$ the discrepancy is at most $X/\log^2 X$, by choosing $E$ sufficiently large. Take the union over the fixed residue slices and three functions. On prime $q$ the model lower bounds (5) dominate this error. Each actual pair counted in $S(q)$ has exactly the signed valuation (2) of the exact mean exponent, since all smaller exterior norm shells have been excluded by the inert congruences. For fixed $q$ each such $n$ gives a different rational prime $\ell\asymp q$. The logarithmic prime weight in $S(q)$ supplies the height weight in the first assertion; dividing by $\log(2X)$ gives the other two counts. This proves all assertions.

The estimates concern simultaneous indivisibility of global signed valuations. Orders after reduction of each $W_q$ at its own prime $q$ remain to be controlled to settle the usual primary-group question.
