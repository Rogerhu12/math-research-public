# R2424 — An unconditional density-one lower scale for the first active prime and for two simultaneous CM rows

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-unconditional-density-one-lower-scale-for-the-first-active-prime-and-for-two-simultaneous-cm-rows.md)。以下保留全部证明正文。

# An unconditional density-one lower scale for the first active prime and for two simultaneous CM rows

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. At a sufficiently large rational study prime $p$, call a different good rational prime $\ell$ active if at least one of its $K$-places has scalar $1$ on the chosen residual CM slot, as in [R2420](../notes/2026-12-12-both-study-prime-types-and-the-forced-single-inert-rational-auxiliary-in-an-optimal-permanent-cm-test.md). A split rational auxiliary can provide two rows only when both places are active, equivalently its CM Frobenius is $1\bmod p\mathcal O_K$ and the full $E[p]$ is rational over $\mathbf F_\ell$. This includes ordinary study primes using both slots at a split auxiliary, and supersingular study primes for which the activity at a split auxiliary is always paired.

Uniformly for $1\le H\le\log X$ and sufficiently large $X$,
$$
\begin{aligned}
 \#\{X<p\le 2X:\ &\text{some active }\ell\le Hp\}
                              &\ll_E\frac{HX}{(\log X)^2},\\
 \#\{X<p\le 2X:\ &\text{some split }\ell\le Hp^2
                    \text{ has full }E[p]\text{ rational over }\mathbf F_\ell\}
                              &\ll_E\frac{HX}{(\log X)^2}.               \tag{1}
\end{aligned}
$$
In particular for any $H(X)=o(\log X)$ at least one, or respectively two, active rows at such a single small rational auxiliary are unavailable for a density-one proportion of study primes. The same density-one conclusion holds separately among the ordinary and supersingular study primes. For a sufficiently small fixed $c>0$, a positive proportion in each type have no auxiliary at the respective bounds $cp\log p$ and $cp^2\log p$. The bounds concern the actual linear phases required even to inspect an old row; they do not assume that any unknown usual group has positive corank.

## Sieve estimates used below

We use the upper-bound fundamental lemma of the sieve, for example the upper beta sieve of Friedlander–Iwaniec, *Opera de Cribro* (2010), Theorem 11.12; see the [publisher's book page](https://doi.org/10.1090/coll/057). We recall the form needed to specify all uniformity. For a sequence of size parameter $V$ with squarefree divisor counts $Vg(d)+r_d$, take $g$ multiplicative, $0\le g(t)<1$ on rational sieving primes $t\ge7$, with $g(t)\le4/t$. With $D=X^{1/5}$ and $z=D^{1/u}$ for a sufficiently large fixed $u$, the sifted count is
$$
                   \ll V\prod_{7\le t<z}(1-g(t))
                                      +\sum_{d\le D}|r_d|.
$$
The sieve constants are absolute here: the usual product bound on every sieving interval follows from $g(t)\le4/t$ by Mertens' theorem, enlarging a constant for the fixed small primes. Omitting $2,3,5$ is harmless for upper bounds. We use Mertens for the fixed classes modulo three; in particular the sum of reciprocals of split rational primes through $z$ is $\tfrac12\log\log z+O(1)$.

For a fixed absolute $C>0$ write $w(n)=\prod_{t\mid n,\ t\ge7,\ t\ {\rm split}}(1+C/t)$ for positive integers $n$. Constants $C$ may be enlarged in successive upper bounds. For $\omega$ an integral generator of $\mathcal O_K$ over $\mathbf Z$, the following estimates hold:
$$
 \sum_{0<N\beta\le B} w(N\beta)^2\ll B,\qquad
 \sum_{\substack{0<N\beta\le B\\ \beta=a+b\omega,\ b\ne0}}
                                      w(|b|)^2\ll B .                   \tag{2}
$$
In the first estimate majorize each split rational factor of $w(N\beta)^2$ by the product of $1+C'/N\mathfrak t$ over the split prime ideals dividing $\beta$. Expand over squarefree ideal divisors. For $N\mathfrak d\le B$ there are $\ll B/N\mathfrak d$ nonzero multiples in the norm disk, since $\mathcal O_K$ is principal and the count of nonzero integers of norm at most $Y\ge1$ is $\ll Y$. The resulting Euler product $\prod_{\mathfrak t}(1+C'/(N\mathfrak t)^2)$ converges. For the second estimate both integer coordinates are $O(\sqrt B)$; for each $b$ there are $O(\sqrt B)$ possible $a$. The rational analogue $\sum_{b\le B'} w(b)^2\ll B'$ follows by the same divisor expansion. In particular the sum of $w(N\beta)w(|b|)$ in the second range is $\ll B$ by Cauchy–Schwarz.

## One active scalar

At a rational inert auxiliary $\ell$, activity requires $\ell+1=hp$ since the square of rational Frobenius is $-\ell$. If $\ell\le Hp$ then $h\le H+1$. Count rational primes $u$ in $(X,2X]$ for which $hu-1$ is also prime. The two forbidden roots modulo a sieving prime coalesce to just one forbidden residue when the prime divides $h$ (the second polynomial is then a unit). Consequently the sieve product is
$$
               \ll (\log X)^{-2}\prod_{t\mid h,\ t\ge7}(1+C/t).
$$
The remainder at squarefree $d$ is $O(2^{\omega(d)})$ by counting interval residues. The divisor expansion gives mean bounded weight as $h$ varies, now over all rational prime divisors. This bounds the total by $O(HX/\log^2X)$. All output primes that are being counted exceed $z$.

At a split auxiliary its CM Frobenius is represented, in the required orientation, by an algebraic integer $\alpha\in\mathcal O_K$ with $N\alpha=\ell$. For an inert study prime, activity forces $\alpha=1+p\beta$ with nonzero $\beta\in\mathcal O_K$, whence $\ell\ge(p-1)^2>Hp$ in the first range. At a split study prime choose a generator $\gamma$ of the active prime ideal of $K$ over $p$. Write $\alpha=1+\gamma\beta$. Then $N\gamma=p$, $\beta\ne0$, and $N\beta\ll H$. It suffices to bound simultaneously prime values of $N\gamma$ and $N(1+\beta\gamma)$ for $\gamma$ in the norm shell $X<N\gamma\le2X$. Ignoring the fixed CM choice of unit in Frobenius and counting all generators gives an upper bound. Both norms that are prime exceed $z$ since $|\gamma|>\sqrt X$ and $|\beta|\ge1$ in the complex embedding.

For fixed $\beta$ sieve the two integer coordinates of $\gamma$. At a split sieving prime $t$, write $\mathcal O_K/t=\mathbf F_t\times\mathbf F_t$. In each coordinate the forbidden residues are zero and $-1/\beta_i$ if $\beta_i\ne0$. Thus the allowed proportion is $(1-2/t)^2$ when $t\nmid N\beta$ and can inflate from that value by at most $1+C/t$ when $t\mid N\beta$. At inert sieving primes omitting the local factor only enlarges the product; at most two residue vectors are forbidden since the residue algebra is a field. The product is therefore $\ll w(N\beta)/(\log X)^2$.

For clarity, the number $\rho(d)$ of forbidden residue vectors in the divisor count, meaning vectors for which every prime dividing $d$ divides the product of the two norms, is multiplicative and at most $4^{\omega(d)}d$. Each residue vector modulo $d$ contributes the area main term of the norm shell divided by $d^2$, with an error $O(\sqrt X/d+1)$ by covering its elliptical boundary with fundamental squares. The coordinates have a fixed lattice independent of $\beta$. Hence $\sum_{d\le D}|r_d|\ll_\epsilon \sqrt X D^{1+\epsilon}+D^{2+\epsilon}$, which is $O(X^{4/5})$ for a fixed small $\epsilon$. Summation over $N\beta\ll H$ by (2) proves the first line of (1).

## Two active scalars at one split auxiliary

At full residual splitting, including for ordinary $p$, one has $\alpha=1+p\beta$. If $\ell\le Hp^2$ then $0<N\beta\ll H$. For $\beta=a+b\omega$, $b=0$ would give the square $(1+pa)^2$, never a prime. For each remaining $\beta$ sieve the ordinary integer $u\in(X,2X]$ for which both
$$
                       u,\qquad N(1+\beta u)
                         =1+\operatorname{Tr}(\beta)u+N(\beta)u^2
$$
are prime. The second value is at least $(u-1)^2$ and both primes exceed $z$. Its quadratic discriminant is $-3b^2$ for the standard Eisenstein integer basis; thus no varying quadratic field or varying quadratic character estimate is needed.

At a split sieving prime with $t\nmid bN\beta$, the two coordinates of $\beta$ are distinct and nonzero. We must remove three distinct residues, zero and the two negative inverses. At the remaining split sieving primes at least zero is removed; the inflation of the allowed factor is bounded by $1+C/t$ for each $t\mid bN\beta$. At inert sieving primes at least zero is removed. These give a sieve product
$$
    \ll w(N\beta)w(|b|)
       \prod_{\substack{7\le t<z\\t\ {\rm split}}}(1-3/t)
       \prod_{\substack{7\le t<z\\t\ {\rm inert}}}(1-1/t)
       \ll \frac{w(N\beta)w(|b|)}{(\log X)^2}.
$$
The interval remainder is $O(3^{\omega(d)})$. Now apply (2), including the mean bound for the product of exceptional weights. This proves the second line with the same uniform dependence on $H$. The density consequences follow from the prime number theorem for each fixed class modulo three. In particular this obstruction to very small testing primes persists when every usual primary group in the tested set is finite.
