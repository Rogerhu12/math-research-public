# A positive lower density from the quantitative base-two determinant

Let $\mathcal N$ consist of rational primes $p>2$ for which $2^{p-1}\not\equiv1\pmod{p^2}$. Write $\vartheta_{\mathcal N}(x)=\sum_{p\le x,\,p\in\mathcal N}\log p$. The quantitative lemmas of Bachmann's verified base-two argument imply
$$
 \liminf_{x\longrightarrow\infty}\frac{\vartheta_{\mathcal N}(x)}x
 =\liminf_{x\longrightarrow\infty}
   \frac{\#\{p\le x:p\in\mathcal N\}}{\pi(x)}\ \ge\ \frac1{54}.       \tag{1}
$$
The proof first gives $1/72$, and retaining the lower endpoint of its prime window gives the stated $1/54$. These are density bounds among all rational primes. In particular one can omit any relative density-zero exceptional set and still obtain infinitely many primes in $\mathcal N$. The bounds give no intersection with a prescribed residue class. No implication between the Robert readings of either curve and this Fermat quotient is used.

## Quantitative input

Fix the audited source revision [f4299ce9096c29d65393aec86c31cfbd94ba0ac7](https://github.com/henrik3141/NonWolstenholmeWieferichLean/tree/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich). Let $\Delta_m=\det K_{1,\mathbf Q}(m)$ be its rational determinant. Write $I_m=(6m+6,24m)$ and
$$
 d_m(p)=2m-\lfloor p/4\rfloor+\lfloor p/6\rfloor,\qquad p\in I_m.
$$
The following input lemmas are at that revision.

- If $q=24m+1$ is a Wieferich prime, $\Delta_m\ne0$. For each Wieferich prime $p\in I_m$, $v_p(\Delta_m)\ge d_m(p)$. Both hypotheses here are local to the indicated prime. [Main1, lines 28–47](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Main1.lean#L28-L47)
- There is a denominator bound $b_m(p)\ge0$ valid for every prime, supported on $p\le6m+1$. For $m\ge2$ one has $|\Delta_m|\le (2m)^{2m}(1000m)^{2m}$. [Bounds1, lines 411–443](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Bounds1.lean#L411-L443), [Main1, lines 48–55](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Main1.lean#L48-L55), [archimedean bound](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Bounds1.lean#L553-L565)
- As $m\to\infty$, $\sum_{p\in I_m}d_m(p)\log p\ge(27/2-o(1))m^2$ and $\sum_{p\le6m+1}b_m(p)\log p\le(13+o(1))m^2$, with sums over primes. These estimates make no Wieferich assumption. [Asymp1, lines 24 and 142](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Asymp1.lean#L24-L147)

## Proof

Consider any Wieferich prime $q=24m+1$ with $m\ge2$. Apply the rational numerator/denominator inequality to $\Delta_m\ne0$ with positive valuation estimates only at the primes in $I_m\setminus\mathcal N$. The numerator of a nonzero rational in lowest terms is divisible by the product of the certified prime powers. Its denominator at all primes is bounded by $\prod p^{b_m(p)}$. Consequently
$$
 \sum_{p\in I_m\setminus\mathcal N}d_m(p)\log p
 \le \log|\Delta_m|+\sum_p b_m(p)\log p
 \le (13+o(1))m^2 .
$$
This use works on any chosen subset, as also stated in [Glue.log_bound](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Glue.lean#L24-L33). Subtracting from the unconditional total gives
$$
 \sum_{p\in I_m\cap\mathcal N}d_m(p)\log p\ge(1/2-o(1))m^2 .
$$
Throughout the window, $0\le d_m(p)\le 2m-p/12+1\le3m/2+1$. Since $I_m\subset(q/4,q]$, we obtain, uniformly along such $q$,
$$
 \vartheta_{\mathcal N}(q)-\vartheta_{\mathcal N}(q/4)
 \ge(1/3-o(1))m=(1/72-o(1))q.                                   \tag{2}
$$

If only finitely many primes $1\bmod24$ are Wieferich, the fixed-progression prime number theorem gives a lower bound $1/\varphi(24)=1/8$ in (1). Otherwise take the largest Wieferich prime $q\equiv1\bmod24$ up to $x$. Then $q\to\infty$ with $x$, and every prime $1\bmod24$ in $(q,x]$ belongs to $\mathcal N$. For the fixed modulus the classical prime number theorem in arithmetic progressions gives $\vartheta(x;24,1)=x/8+o(x)$, whence
$$
 \vartheta_{\mathcal N}(x)\ge (1/72-o(1))q+(x-q)/8+o(x)
 \ge x/72-o(x).
$$
Uniformity in the last occurrence of $q$ follows because $q\le x$, $q\to\infty$ and $o(q)=o(x)$ on these choices. Partial summation and $\vartheta_{\mathcal N}(t)=O(t)$ give
$\#\{p\le x:p\in\mathcal N\}=\vartheta_{\mathcal N}(x)/\log x+O(x/\log^2 x)$. The ordinary prime number theorem proves the equality of lower limits in (1).

For the optional strengthening, put $D=\liminf\vartheta_{\mathcal N}(x)/x$. Keep $\vartheta_{\mathcal N}(q/4)\ge(D-o(1))q/4$ when applying (2). In the infinite-witness case this yields $D\ge\min\{1/8,\,D/4+1/72\}$, since $0\le q/x\le1$. If $D<1/8$, solving gives $D\ge1/54$. The finite-witness case already has $D\ge1/8$. This density deduction is proved here from the checked quantitative lemmas. The Lean terminal theorem recorded in the literature audit formally states infinitude.

## Fixed-ratio windows and the arithmetic scope

For every sufficiently large $X$ there are at least $(1/144-o(1))X/\log X$ primes of $\mathcal N$ in $[X/8,X]$. If a Wieferich prime $q\equiv1\pmod{24}$ lies in $[X/2,X]$, apply (2): its interval $(q/4,q]$ lies inside $[X/8,X]$ and contributes at least $(1/72-o(1))q\ge(1/144-o(1))X$ to the weighted sum. If no such $q$ exists, every prime $1\pmod{24}$ in $[X/2,X]$ is non-Wieferich, and the fixed-progression prime number theorem gives $(1/16+o(1))X$ there. In both cases divide the weighted sum by $\log X$. Thus a density-zero exceptional set, including the $O(X^{2/3+o(1)})$ exceptional primes in a fixed finite union of the R35 windows, can be discarded. This still does not assert that the surviving primes split in $\mathbf Q(i)$.

At these primes the rational prime $2$ generates the cyclotomic principal group: $v_p(\log_p\langle2\rangle)=1$, so $u=\log_p\langle2\rangle/\log_p(1+p)\in\mathbf Z_p^\times$. Substituting $T\mapsto(1+T)^u-1$ in an integral series with zero constant and linear terms multiplies its second coefficient by $u^2$, preserving both zero and valuation. This is an exact change of cyclotomic generator. In the Gaussian anticyclotomic extension, the unique dyadic prime is fixed by conjugation, whereas conjugation inverts its Artin image. The torsion-free principal group therefore forces that Artin image to be trivial. In particular the present supply cannot identify that dyadic Frobenius with a generator of the original R32 anticyclotomic series. No Robert nonvanishing conclusion has been deduced.
