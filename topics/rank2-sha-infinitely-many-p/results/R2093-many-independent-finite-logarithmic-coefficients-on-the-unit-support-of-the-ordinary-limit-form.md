# R2093 — Many independent finite logarithmic coefficients on the unit support of the ordinary limit form

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-many-independent-finite-logarithmic-coefficients-on-the-unit-support-of-the-ordinary-limit-form.md)。以下保留全部证明正文。

# Many independent finite logarithmic coefficients on the unit support of the ordinary limit form

Use $K=\mathbf Q(\lambda),\ \lambda=\sqrt{-3}$, the curve $B=E_{2025}$, its Hecke eigenvalues $a_n(B)$, and the notation of [the full logarithmic projection](../notes/2026-12-11-a-uniform-weight-two-projection-of-the-entire-old-logarithmic-table-and-its-classical-first-tests.md). Put
$$
             L_{p,k}=U_p^k(U_p^2-1)H_p,\qquad r=k+2 .
$$
Recall the weight-two limit form $F_p$ has coefficient $a_m(B)$ at $m\equiv1\bmod720,\ p\nmid m$. We make the [finite-stage nonvanishing](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md) simultaneous with a **unit** coefficient of this form.

Let $p$ be sufficiently large on the split ray $p=\pi\bar\pi,\ \pi\equiv1\bmod720$, and $k\ge0$. For every fixed $C>0$, uniformly for $p^r\le(\log X)^C$ and sufficiently large $X$, there is a set of squarefree $m$ in $[X/2,X]$, supported on split primes, satisfying
$$
       m\equiv1\bmod720,\quad p\nmid m,\quad
                          a_m(B)\in\mathbf Z_p^\times
$$
such that the numbers
$$
                         \frac{[q^m]L_{p,k}}{a_m(B)}
$$
are linearly independent over $\mathbf Q$. The set has size
$$
     \gg \frac{X}{(\log X)^{3/2}}\,
         \prod_{\substack{t<X,\ t\ {\rm split\ prime},\ t\nmid30p\\
                          p\mid a_t(B)}}(1-1/t).                   \tag{1}
$$
In particular it has size $\gg X/(\log X)^2$. For $k$ fixed and $X=\exp(p^{1/10})$, the bound is $\gg X/(\log X)^{3/2}$ as $p$ grows on the ray. The result applies also to any fixed $p$ beyond the absolute exclusions and any $k$, by taking $X$ sufficiently large. At a fixed $p$, sets for any finite number of $k$'s can be taken successively at increasing $X$, retaining joint independence.

For the use of the ordinary projection these ratios are all congruent to $6u_B^{k+2}\Lambda_p^*\bmod p^{k+1}$. Linear independence is asserted in characteristic zero, including in the event that this entire residue is zero.

## 1. A prime norm in an ordinary coefficient

Use $a_0,b_0$ in the case actually selected by Section 2 of the finite-stage nonvanishing. Thus choose $a_0=12$ if the quadratic angular term occurs anywhere on the indicated branch, and $a_0=4\lambda$ otherwise. Write $A_0=N(a_0)=144$ or $48$ respectively. In that proof there is a useful strengthening:
$$
           w(a_0,\beta)\ne0\quad\text{whenever}\quad
                           N(\beta)\equiv 1-A_0\bmod720.          \tag{2}
$$
Indeed $\beta$ is a unit at all old primes, and any such $\beta$ is an independent norm-one rotation of $b_0$ at the old level. Thus the single nonzero angular component stays nonzero. For the simultaneous conjugation, $t=\bar\beta/\beta$ always reduces to one modulo $\lambda$, and its quadratic sign at five is $(N\beta/5)=-1$, since the two possible norm residues there are two and three. In either case the factor on the surviving angular component is minus a third root of unity and cannot equal one. This proves (2).

We look for
$$
             m\equiv1\bmod720,\quad X/2\le m\le X,\qquad
                    l=p^r m-A_0\ \text{prime}.                   \tag{3}
$$
Then $l\equiv1\bmod3$ and a prime element $\beta$ above $l$ satisfies (2) with no marking restriction. The product for the logarithmic coefficient at $p^r m$ has valuation $36w(a_0,\beta)$ at $(\beta)$, since every allowed multiple of $\beta$ is its associate and the other coordinate has norm $A_0$. The product for $p^{r-2}m$ has valuation zero there. As in the finite-stage argument, selecting increasing $l$'s separated by more than $A_0$ keeps a fixed positive proportion and gives a triangular valuation matrix. A rational linear relation among the logarithms would give a product with zero logarithm in $K^\times$, a unit at the chosen prime above $p$ and thus torsion, contrary to this matrix. Division by the nonzero rational $a_m(B)$ preserves independence.

It remains to prove the lower bound in (1) for (3) with the support requirements. We give the details to retain both the growing prime-power modulus and the restriction on split Hecke eigenvalues. The half-dimensional sieve with a large-prime correction is used as in [K. Matomäki, J. Number Theory 128 (2008), 1195–1210, Section 2, Lemma 2](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf). In the notation of that lemma we use its dimension-$1/2$ lower sieve with bounded divisor weights. The only uniformity needed for its sifting function is at fixed $1<s<3$, where the displayed integral there gives $f(s)\gg\sqrt{s-1}$ near one.

## 2. The local weights and two elementary upper bounds

All sieving primes below are outside $30p$. Call a split prime $t$ bad if $p\mid a_t(B)$, and put
$$
              V(y)=\prod_{t<y,\ {\rm bad}}(1-1/t).
$$
Mertens' theorem in progressions modulo three gives $V(y)\gg(\log y)^{-1/2}$ uniformly, by comparison with all split primes. Only this fixed-modulus Mertens theorem is needed.

We detail a simple upper sieve and a small correction bound used below. Let local events indexed by primes $t<y$ have multiplicative main densities $g(t)<1$, with $g(t)\le3/t$ and $t\ge7$. Split them into bands $y^{2^{-j-1}}\le t<y^{2^{-j}}$, $j\ge0$. The sum of the densities on each band is bounded by an absolute constant $C_0$ by Mertens' theorem. In each band use the even inclusion-exclusion truncation through $2(H+j)$ events, for a fixed integer $H\ge1$, as a majorant. It is nonnegative, and the odd truncation ending one term earlier is a minorant. Their difference is exactly the elementary symmetric sum of that even degree in the event indicators. The product $J^+$ of the majorants exceeds the indicator $J$ of avoiding all events, with
$$
       0\le J^+-J\le E_J ,
$$
where $E_J$ is the sum over bands of that difference times the majorants on all other bands. This follows by telescoping and nonnegativity. Both $J^+$ and $E_J$ expand into squarefree prime products $d\le y^{4H+4}$ in the **indexing primes** since $\sum_{j\ge0}2(H+j)2^{-j}=4H+4$. The coefficients are bounded by $1$ for $J^+$, and by $O(\log\log(3y))$ for $E_J$. Under the multiplicative main densities their expectations satisfy
$$
 \begin{split}
     W &\le {\bf E}J^+\le (1+\delta_H)W,\qquad
        {\bf E} E_J\le\delta_H W,\\
     W&=\prod_{t<y}(1-g(t)).
 \end{split}                                                       \tag{4}
$$
Here $\delta_H$ tends to zero faster than every inverse power of $H$. Indeed each band product is bounded below by a positive absolute constant, and its difference term is bounded in expectation by $C_0^{2(H+j)}/(2(H+j))!$. Multiplying the band expectations and summing the relative differences proves (4), with one common bound on $\delta_H$.

Two consequences are useful for $Y\ge X^{\eta}$ with fixed $\eta>0$. For a positive integer $a$ and a prime $s$, the number of $u\le Y$ with
$$
                  u,\quad p^r a s u-A_0\qquad\text{both prime}
$$
is
$$
            \ll \frac{a}{\varphi(a)}\,\frac{Y}{(\log Y)^2}.        \tag{5}
$$
Here $s$ can be any large prime. Use $J^+$ for fixed $H$ and $y=Y^c$ with $c>0$ so small that $y^{4H+4}\le Y^{1/20}$. Exclude roots of the product of the two linear forms. There are two roots at each retained sieving prime except for one root when it divides $as$. The density product is $\ll (a/\varphi(a))(\log Y)^{-2}$, since omitting one root costs $1+1/t+O(t^{-2})$. The omission of the prime $p$ costs a bounded factor. The count in each residue modulo $d$ has error $O(1)$, with at most $d$ residues. The total error and the cases of a prime value below $y$ are negligible.

The second bound counts **bad split primes** $t\le Y$ with $p^r a t-A_0$ also prime. It is
$$
            \ll \frac{a}{\varphi(a)}\,\frac{Y}{p(\log Y)^2}.       \tag{6}
$$
For such $t$ there is $\gamma\in\mathcal O$ with $N\gamma=t,\ p\mid{\rm Tr}(\gamma)$. Take the value of the CM Hecke character on one prime above $t$. Count lattice points in $N\gamma\le Y$ with this trace condition and sieve out the zeros of
$$
                           N\gamma\, (p^r a N\gamma-A_0).
$$
At a split sieving prime $q$ the first factor has $2q-1$ zeros modulo $q$, and the second has $q-1$ if $q\nmid a$ and none otherwise. At an inert $q$ these counts are one and $q+1$ respectively, again with no second roots if $q\mid a$. The sets are disjoint. Thus $g(q)\le3/q$, with sum of first-order densities giving the product bound $\ll (a/\varphi(a))(\log Y)^{-2}$ by fixed-modulus Mertens. In detail the first-order terms are $3/q,1/q$ at split and inert primes if $q\nmid a$, reduced by $1/q$ if $q\mid a$.

Use the same upper sieve as for (5). For a product $d\le Y^{1/20}$ of the indexing primes the trace condition leaves exactly $p$ residue pairs modulo $p$, independently of the at most $d^2$ pairs at $d$. Counting in each residue modulo $pd$ gives the area main term with total density $g(d)/p$ and total error
$$
                   O\left(d^2 p\left(\frac{\sqrt Y}{pd}+1\right)\right).
$$
The sum of these errors is $o(Y/(p\log^2 Y))$ since $p$ is at most a fixed power of $\log X$. The same bound absorbs prime values below $y$, which require $N\gamma=O(y+A_0)$. This proves (6), with constants in (5) and (6) absolute once $X$ is sufficiently large in terms of the fixed parameters.

## 3. Simultaneous lower sifting

Fix a sufficiently small positive $\epsilon<1/12$, and set
$$
    z=X^{1/2-\epsilon},\quad D=X^{1/2-\epsilon/2},\quad
    y=X^\eta,\qquad \eta=\epsilon/(100(H+1)).
$$
The fixed $H$ will be chosen large in terms of $\epsilon$. On (3) use two disjoint sets of sifting primes.

* $I$ excludes divisibility of $m$ by inert primes below $z$.
* $J$ excludes divisibility of $m$ by bad split primes below $y$, and divisibility by $t^2$ for every other retained split prime $t<y$.

Impose $p\nmid m$ throughout by subtracting those with $p\mid m$. The main term for this prime count before the two sieves is
$$
         M_X=(1-1/p)
 \frac{{\rm Li}(p^r X-A_0)-{\rm Li}(p^r X/2-A_0)}
                {\varphi(720p^r)}
                        \asymp X/\log X.
$$
In fact the primes in (3) have residue $p^r-A_0\bmod720p^r$, prime to the modulus as $1-A_0$ is a unit at the old primes. For the ordinary divisibility event at $t$ the main density is $1/(t-1)$, and for the square event it is $1/(t(t-1))$. This follows by adding the residue $-A_0$ at the corresponding prime or square. All the added residues are units. For the subtracted class use $-A_0\bmod p^{r+1}$ in place of the prescribed residue modulo $p^r$, costing exactly the factor $1/p$.

Use the half-dimensional lower weights $I^-$ at level $D$ on the inert primes, with $s=\log D/\log z$. Here the dimension condition in Lemma 2 cited above follows by Mertens in the fixed class $2\bmod3$, with relative error $O(1/\log w)$ on the interval starting at $w$, and the convergent quadratic corrections to $1/t$. The main product is $\asymp(\log X)^{-1/2}$, and $s-1\asymp\epsilon$. Thus the lower weights have main contribution $\gg \sqrt\epsilon\,(\log X)^{-1/2}$ before multiplication by $M_X$, for $X$ sufficiently large. As usual these are the pointwise lower inclusion-exclusion weights of the half-dimensional sieve. Equivalently one can apply its linear lower bound directly to the nonnegative sequence with multiplicities $J^+$ below.

Use $J^+,E_J$ from (4), and use $I_0^+$ from the same construction on only inert primes below $y$, so $I_0^+\ge I$. The inequality
$$
              IJ\ge I^-J^+-I_0^+E_J
$$
follows from $IJ\ge I J^+-I_0^+E_J$ before using the lower sieve. The split main product in (4) is $\asymp V(y)$ uniformly, since the good-square factors and the changes from $1/t$ to $1/(t-1)$ have bounded positive products. The correction main term is $O(\delta_H(\eta\log X)^{-1/2}V(y))$ before multiplication by $M_X$. Choose $H$ so large that $\delta_H/\sqrt\eta$ is sufficiently small compared with $\sqrt\epsilon$.

For the remainder bounds the split indexing modulus is at most $y^{4H+4}$, hence its actual modulus at most $y^{8H+8}$. All prime-counting moduli are at most
$$
                   720p^{r+1} D y^{8H+8}.
$$
They are distinct within each sieve term after expansion and collection: factor out $720p^r$ or $720p^{r+1}$, separate inert from split and use the specified first or second power at each split prime. The weights have size $O(\log\log X)$. With $Y_0=p^r X$, the modulus bound lies below $Y_0^{1/2}/(\log Y_0)^B$ for **every fixed** $B$ for sufficiently large $X$, by the power saving in $D y^{8H+8}$ and $p^r\le(\log X)^C$. The classical Bombieri–Vinogradov theorem, with saving exponent $C+10$ and its corresponding $B$, thus bounds the summed error by
$$
        O_C\left((\log\log X)\,Y_0/(\log Y_0)^{C+10}\right)
                                =o(X/(\log X)^2).
$$
This is small on the $X$ scale even when $p^r$ grows, and $V(y)\gg(\log X)^{-1/2}$. We have therefore counted
$$
               \gg \sqrt\epsilon\,
                           \frac{X\, V(y)}{(\log X)^{3/2}}          \tag{7}
$$
members of (3) satisfying both small-prime sieves. The implied lower constant here can be taken absolute with the successive choices just made.

## 4. The unsifted tails

Any inert factor remaining in a member of (7) must come with a second one, with multiplicity, since $m\equiv1\bmod3$. There cannot be three factors of size at least $z$. Thus
$$
       m=a s_1 s_2,\qquad z\le s_1\le s_2,\quad
                       a\le X^{2\epsilon},
$$
where all primes of $a$ are split and none of them is bad below $y$. Use (5) with $s=s_1$ and $Y=X/(a s_1)\ge z$. We have
$$
 \begin{split}
    \sum_{z\le s_1\le\sqrt X}\frac1{s_1}&\ll\epsilon,\\
    \sum_{a\le X^{2\epsilon}}\frac1{\varphi(a)}
              &\ll \sqrt{\epsilon\log X}\,V(y)
                \quad\text{under the stated restrictions on }a.
 \end{split}
$$
The first sum is over primes and uses Mertens' theorem for fixed $\epsilon$. The second follows by the Euler product over split primes up to $X^{2\epsilon}$, with local factors $1+1/t+O(1/t^2)$ and the indicated deletions. As $\log Y\gg\log X$ here, this tail costs
$$
                      \ll\epsilon^{3/2}
                         \frac{X\,V(y)}{(\log X)^{3/2}} .
$$
Its absolute constant permits the initial choice of a small enough $\epsilon$, before $H$.

Now all factors of $m$ are split. If there is a large bad prime $t\ge y$, write $m=a t$ with $a\le X/y$. Use (6) with $Y=X/a\ge y$. Again $a$ has only split factors and none bad below $y$, so the sum of $1/\varphi(a)$ is $O(\sqrt{\log X}\,V(y))$. The cost is
$$
                  \ll \frac{1}{p\,\eta^2}
                         \frac{X\,V(y)}{(\log X)^{3/2}},
$$
absorbed for all sufficiently large $p$ by the now fixed choices. All remaining square factors of primes at least $y$ can be discarded at a total cost $O(X/y)$ by the elementary square-divisor bound. We have proved (1), since $V(y)\ge V(X)$. Multiplicativity gives the unit assertion from squarefreeness and the exclusion of all bad primes.

Finally, when $X=\exp(p^{1/10})$, each bad prime is at least $p^2/4$, since its CM trace is a nonzero multiple of $p$. It cannot be zero: a trace-zero integer of $K$ has norm three times a square. For $Y\ge p^2/4$, counting norm at most $Y$ with trace in $p\mathbf Z$ gives $O(Y/p)$ lattice points by the elementary trace and imaginary coordinates. Thus $\sum_{t<X,\ {\rm bad}}1/t\ll(\log X)/p=o(1)$, proving the last size assertion. This argument controls the divisibility of the limit **form** at the selected indices. It does not bound the common factor $\Lambda_p^*$ in its coefficient congruences.
