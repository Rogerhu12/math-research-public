# R1 — Exact Abel moment threshold and the actual radical law of the original absolute cycle

**Proved intermediate analytic result, using the previously registered actual arithmetic comparisons.** No new successful study prime is produced. The novelty is a uniform bound in the *Dirichlet-weighted* prime average, removing the positive counting-exponent margin in 93e06dda R6. It is not a new fixed-prime density or the clipped natural moment theorem of 2e703ca1 (829d0a73dc4b3260d0cd71df0b0bba716c98adf4).

## 1. Statement

Use the same original \(C_q\) of #52 R39, with the two original signs and usual Kummer conditions. Let \(\mathcal Q\) be the good inert auxiliary primes \(q\equiv3\bmod4\), \(n_q=(q-1)/2\), \(h_q=\operatorname{ord}(C_q)\). Let \(S_0\) be the fixed finite set of exceptions in 93e06dda R6/R7 and #85 R1. Set
\[
 r_q=\operatorname{ord}\big(C_q\bmod\prod_{p\mid n_q,\ p\notin S_0}p\big),\quad
 k_p=\#\{d\in\{137,219\}:\Sha(E_d/\mathbf Q)[p^\infty]=0\},
 \quad Z=\{p\notin S_0:k_p>0\}.
\]
Thus \(r_q\) is the *actual radical coefficient reduction*, not \(\operatorname{rad}(h_q)\); a positive nonunit full-depth coefficient can contribute to the latter but not to the former. Define \(\lambda_p=(1-p^{-k_p})/(p-1)\) for odd \(p\notin S_0\), and zero otherwise. Write
\[
 D(\epsilon)=\sum_{q\in\mathcal Q}q^{-1-\epsilon},\qquad
 {\mathbb E}_\epsilon f=\frac{1}{D(\epsilon)}
                  \sum_{q\in\mathcal Q} f(q)q^{-1-\epsilon}.
\]
All nonnegative sums may initially be interpreted in the extended reals.

**Theorem.** 
1. For every real \(\alpha>0\), the exact extended-real limit is
\[
 \lim_{\epsilon\downarrow0}{\mathbb E}_\epsilon r_q^\alpha
 =\prod_{p\notin S_0}\big(1+\lambda_p(p^\alpha-1)\big).
 \tag{1}
\]
It is finite exactly when \(\sum_{p\in Z}p^{\alpha-1}<\infty\). For \(\alpha>0\) in the divergent case the ordinary prime average of \(r_q^\alpha\) also tends to infinity.
2. For \(0<\alpha<1\) the *full* original \(h_q\), including all higher powers, satisfies the exact boundedness criterion
\[
 \limsup_{\epsilon\downarrow0}{\mathbb E}_\epsilon h_q^\alpha<\infty
 \quad\Longleftrightarrow\quad
 \sum_{p\in Z}p^{\alpha-1}<\infty.
 \tag{2}
\]
If the right series diverges, the full moment tends to infinity, in both the Abel and ordinary averages. The strict counting-exponent margin in R6 is unnecessary for the Abel upper bound, including at the boundary \(\delta_Z=1-\alpha\). We do **not** assert that the ordinary prime upper bound at this boundary follows.
3. If \(\sum_{p\in Z}1/p<\infty\), the actual radical \(r_q\), viewed under \({\mathbb E}_\epsilon\), converges in total variation to the product of independent Bernoulli prime factors with inclusion probabilities \(\lambda_p\). In particular for each squarefree \(m\) supported outside \(S_0\),
\[
 \lim_{\epsilon\downarrow0}{\mathbb P}_\epsilon(r_q=m)
   =\prod_{p\mid m}\lambda_p
     \prod_{p\notin S_0,\ p\nmid m}(1-\lambda_p).
 \tag{3}
\]
The limiting distribution is a probability distribution on positive integers, not on infinite supernatural integers. If \(\sum_{p\in Z}1/p=\infty\), the probability of \(r_q\le H\) tends to zero for every fixed \(H\), in both averages.

## 2. Uniform Abel bound for shifted-prime divisibility

For odd \(m\ge1\), set \(A_m(\epsilon)={\mathbb P}_\epsilon(m\mid n_q)\). We prove a single absolute constant \(C\) such that
\[
 A_m(\epsilon)\le C/\varphi(m)\quad(0<\epsilon\le1/2,\ m\text{ odd}),\qquad
 \lim_{\epsilon\downarrow0}A_m(\epsilon)=1/\varphi(m).
 \tag{4}
\]
Indeed \(D(\epsilon)=\frac12\log(1/\epsilon)+O(1)\) by the prime number theorem in the fixed progression \(3\bmod4\) and partial summation. In particular \(D(\epsilon)\gg1+\log(1/\epsilon)\) on this entire range (use positivity and compactness away from zero). For \(m>1\), bound the numerator by the larger sum over all primes \(q\equiv1\bmod m\). None are at most \(m\), and there is at most one in \((m,2m]\). Writing \(P_m(x)=\pi(x;m,1)\), partial summation and the Brun–Titchmarsh bound \(P_m(x)\le 2x/(\varphi(m)\log(x/m))\) for \(x>m\) give
\[
\begin{split}
 \sum_{q\equiv1\bmod m}q^{-1-\epsilon}
 &= (1+\epsilon)\int_m^\infty P_m(x)x^{-2-\epsilon}\,dx\\
 &\ll m^{-1-\epsilon}
     +\frac{m^{-\epsilon}}{\varphi(m)}
                \int_2^\infty\frac{u^{-1-\epsilon}}{\log u}\,du\\
 &\ll \frac{m^{-\epsilon}}{\varphi(m)}(1+\log(1/\epsilon)).
\end{split}
\]
The last integral equals \(\int_{\log2}^\infty e^{-\epsilon v}dv/v\); split at \(v=1/\epsilon\). This proves the uniform bound, including arbitrarily large moving \(m\); \(m=1\) is immediate. For the limit, \(q\equiv3\bmod4\), \(m\mid n_q\) is exactly \(q\equiv1+2m\bmod4m\). This is a reduced class, of relative natural density \(1/\varphi(m)\) among the inert primes. A relative natural prime density is also its relative Abel density: if \(B(x)=\delta\,\#\mathcal Q(x)+o(\#\mathcal Q(x))\), apply partial summation, splitting at a fixed large \(x_0\) where the error is bounded by an arbitrarily small multiple of \(\#\mathcal Q(x)\). The finite part is \(O(1)\) while \(D(\epsilon)\to\infty\). This proves (4). No simultaneous prime-field discriminant estimate or uniform Chebotarev in growing fields was used.

## 3. Exact law for finite prime windows

By the original radical comparison of [#85 R1](../../Astra-ShaPair-053b0974-20261205/results/R1-all-study-prime-support-of-original-radical-cycle.md), \(p\mid r_q\) is the original unit event and implies \(p\in Z\). By [93e06dda R7](../../Astra-ShaPair-93e06dda-20261205/results/R7-distribution-of-original-unit-classes-on-all-inert-auxiliaries.md), conditional on \(p\mid n_q\) its relative natural probability is \(1-p^{-k_p}\). For a fixed finite set of primes the events are independent conditional on simultaneous divisibility of \(n_q\) by these primes. Combining with the fixed CRT congruences gives, for every squarefree \(m\) outside \(S_0\),
\[
 \delta_{\mathcal Q}(m\mid r_q)=\prod_{p\mid m}\lambda_p .
 \tag{5}
\]
This uses the R7 simultaneous theorem only in fixed finite windows. Intersections of any subset of the events are given by (5); inclusion-exclusion supplies the complete independent Bernoulli law in each window, including absences. By the partial-summation argument above the same holds in the Abel limit.

For \(\alpha>0\), \(r_q^\alpha=\prod_{p\mid r_q}(1+(p^\alpha-1))=\sum_{m\mid r_q}b_\alpha(m)\), with \(b_\alpha(m)=\prod_{p\mid m}(p^\alpha-1)\) on squarefree integers supported in \(Z\), and zero on other integers (and \(b_\alpha(1)=1\)). All terms are nonnegative. If \(\sum_{p\in Z}p^{\alpha-1}<\infty\), then
\[
 \sum_m b_\alpha(m)/\varphi(m)=
 \prod_{p\in Z}\left(1+\frac{p^\alpha-1}{p-1}\right)<\infty.
\]
Since \(m\mid r_q\) implies \(m\mid n_q\), (4) dominates the Abel expectations by this summable series, and (5) allows termwise passage to the limit. This proves (1) when the series converges. If it diverges, each finite-window product gives a lower bound for the liminf in either averaging convention. Because \(k_p\in\{1,2\}\) on \(Z\), \(\lambda_p\) lies between \(1/p\) and \((1-p^{-2})/(p-1)\). Thus \(\sum_{p\in Z}(p^\alpha-1)\lambda_p=\infty\). For nonnegative factors, divergence of this sum implies divergence of their product (if infinitely many terms are at least 1 this is immediate; otherwise \(\log(1+x)\ge x/2\)). Taking increasing finite windows establishes (1) in the divergent case and the ordinary lower divergence claim.

## 4. Full original order, without losing the critical case

Use the proved ground usual Fitting size inequality of [93e06dda R6](../../Astra-ShaPair-93e06dda-20261205/results/R6-fractional-moments-and-vanishing-primary-counting-exponent.md) (whose inputs are #52 R37 and #85 R3), not a numerical Selmer model. For \(p\notin S_0\), if \(p^j\parallel n_q\), \(e=v_p(h_q)>0\), then for at least one original curve the actual usual primary is finite of length at most \(j-e\). If \(p\notin Z\) this finite primary is nonzero and has length at least 2 by the alternating Cassels–Tate pairing on the finite primary (the rest of Sha need not be finite). Consequently \(e\le \max(j-2,0)\) for \(p\notin Z\cup S_0\). Let \(u_p=0\) on \(Z\cup S_0\) and 2 elsewhere for odd primes. For \(0<\alpha<1\) define the nonnegative multiplicative majorant \(F\) on odd integers by \(F(p^j)=p^{\alpha\max(j-u_p,0)}\). Then \(r_q^\alpha\le h_q^\alpha\le F(n_q)\).

For \(g=F*\mu\), \(g(1)=1\), \(g(p^k)=0\) if \(1\le k\le u_p\), and otherwise
\[
 g(p^k)=(p^\alpha-1)p^{\alpha(k-u_p-1)}.
\]
Thus \(g\ge0\). The exact local series at the denominator needed in (4) is
\[
 \sum_{k\ge1}\frac{g(p^k)}{\varphi(p^k)}
 =\frac{p^\alpha-1}{p^{u_p}(p-1)(1-p^{\alpha-1})}.
 \tag{6}
\]
For \(u_p=2\) this is \(O_\alpha(p^{\alpha-3})\), whose sum converges; the finitely many odd exceptional primes give finite factors. For \(u_p=0\) on \(Z\) it is comparable to \(p^{\alpha-1}\) for large \(p\), with fixed \(\alpha\). Hence \(\sum_m g(m)/\varphi(m)<\infty\) exactly in the convergent case of (2). In this case (4) dominates the expansion \(F(n_q)=\sum_{m\mid n_q}g(m)\), and gives the exact majorant mean
\[
 \lim_{\epsilon\downarrow0}{\mathbb E}_\epsilon F(n_q)=
 \prod_{p\text{ odd}}\left(1+
 \frac{p^\alpha-1}{p^{u_p}(p-1)(1-p^{\alpha-1})}\right).
 \tag{7}
\]
This bounds the limsup of the *actual* full moment. The divergent case follows from \(h_q\ge r_q\) and (1). We neither claim the majorant (7) is the actual full moment nor assert an ordinary-prime limit from the Abel upper bound. In particular the proof avoids the unsupported inference from \(\sum g(m)/m<\infty\) to a small ordinary-prime tail multiplied by \(\log X\).

## 5. The actual limiting law

Suppose first \(\sum_{p\in Z}1/p<\infty\). The independent Bernoulli process with the finite-dimensional laws (5) has finitely many nonzero coordinates almost surely, by the union bound on its tails (equivalently the first Borel–Cantelli lemma). For the actual \(r_q\),
\[
 {\mathbb P}_\epsilon(\exists p>Y:p\mid r_q)
 \le \sum_{p\in Z,\ p>Y} A_p(\epsilon)
 \le C\sum_{p\in Z,\ p>Y}(p-1)^{-1},
\]
uniformly in \(\epsilon\). Its truncated product over \(p\le Y\) converges in total variation for each fixed \(Y\) because that distribution has finite support and all its atom probabilities converge by (5). The total variation distance between an integer-valued variable and its own truncation is at most the probability they differ, by coupling. Apply this to the actual variables and the limiting independent Bernoulli process, then let \(Y\to\infty\). This proves total variation convergence and (3). If \(\sum_{p\in Z}1/p=\infty\), for any \(Y>H\) the event \(r_q\le H\) requires no included prime in \((H,Y]\). Its limsup in either averaging convention is bounded by \(\prod_{H<p\le Y}(1-\lambda_p)\), which tends to zero. This proves the escape claim.

As another consequence, the exact extended-real Abel mean of \(\log r_q\) is \(\sum_{p\notin S_0}\lambda_p\log p\): expand additively, use (4) to dominate when convergent, and finite-window lower bounds when divergent. The escape and moment laws are implications of the actual unknown zero-primary set, not estimates of its size.

## 6. Scope and remaining original step

For fixed \(0<\alpha<1\), (2) upgrades the one-way sufficient criterion of R6 to an exact Abel convergence criterion, including the strict-series boundary; (1) supplies the actual radical Euler factors, not only upper and lower comparison products. Both keep the full original cycle as input and use usual Sha throughout. None proves that the series on the right of (2) diverges for even one \(\alpha\). Arbitrarily sparse infinitely many finite (possibly nonzero) primaries are still possible under these estimates, so (2) is not asserted to be equivalent to the original first target. To use this route, a new direct lower estimate on the actual arithmetic sums, independent of the unknown \(Z\), is required. Neither target is complete.

References: the prime-number theorem in arithmetic progressions, and Montgomery–Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, Thm. 2 (Brun–Titchmarsh), as used in R6. All arithmetic inputs are the registered proofs linked in §§3–4; no external unproved positive-rank BSD, Lean axiom, or RH input is invoked.
