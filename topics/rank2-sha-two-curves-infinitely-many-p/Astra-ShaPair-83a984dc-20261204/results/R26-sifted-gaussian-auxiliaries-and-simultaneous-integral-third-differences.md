# R26 — All Gaussian auxiliaries and simultaneous integral third differences

**Proved intermediate result. Failure of the original infinitude assertion has the explicit consequence below. A contradiction to that consequence is not proved.**

For $d=137,219$ keep the actual two labelled Gaussian Robert functions $f_d$ and denominator $C$ in the [first-derivative note](R25-supplement-original-projection-and-integral-budget.md). Let $\mathfrak l$ be a Gaussian prime ideal outside the fixed exceptions, of norm $Q$, $m=Q-1$, $S\in E[\mathfrak l]$ a generator, and $r$ a generator of $(\mathcal O_K/\mathfrak l)^\times$. Write $F=K(\sqrt{137},\sqrt{219})$, $H=F(E[\mathfrak l])$, and $\sigma$ for the multiplier $r$ in $\operatorname{Gal}(H/F)$. Original CM reciprocity gives this entire cyclic group of order $m$. Indeed the ray group with the fixed primary dyadic mark exhausts $(\mathcal O_K/\mathfrak l)^\times$, and $F$ is disjoint from the division field because all three nontrivial quadratic characters of $F/K$ ramify at an old odd prime. The conjugate ideal when $Q$ is split in $K/\mathbf Q$ is allowed separately.

Set $B_k=\sum_{j=0}^{m-1}\binom jk f_d([r^j]S)$. For every sufficiently large ordinary prime $p\mid m$,
\[
 C B_k\in p\mathcal O_H
 \quad\text{if } k<\min\{r_{d,p},p\},
 \qquad r_{d,p}=\dim_{\mathbf F_p}
   (\operatorname{Cl}(K(E_d[\mathfrak p]))/p)^\psi.
 \tag{1}
\]
Here $\psi$ is the lift of the action on $E_d[\mathfrak p]$ and either prime over $p$ may be used. There is **no** condition that $\mathfrak l$ split in the $p$-division field.

To prove (1), use precisely the finite complex, smoothed unit and first jet in the [one-prime second-moment proof](R25-two-original-binomial-moments-at-one-auxiliary-prime.md), taking the degree $p^{v_p(m)}$ subfield of the ray field of conductor $\mathfrak l$. It is totally ramified there and disjoint from $B=K(E_d[\mathfrak p])$. For the descended $\Sigma$-class group of $B$, put $e=1$ if the action at $\operatorname{Fr}_{\mathfrak l}$ is trivial in $\xi$, and $e=0$ otherwise. The module of divisors at $\mathfrak l$ has a $\psi$ part of rank exactly $e$ since it is the permutation module on the cosets of its decomposition group. Ordinary $\Sigma$-classes lose at most $e$ generators at $\mathfrak l$; the archimedean and $\mathfrak l$ terms of $X_{B,\Sigma}^\psi$ have exactly $1+e$ generators. The other finite places have the same nontrivial $\psi$ decomposition as in the preceding proof. The resulting residual cokernel after the archimedean zero row is removed has dimension at least $(r_{d,p}-e)+(1+e)-1=r_{d,p}$, whether $e=0$ or $1$. Bley and BKS then give the same maximal-ideal power, and the semilocal first jet and binomial-operator proof apply verbatim with the actual $\mathfrak l$-multipliers. There is no Kolyvagin admissibility assumption in this determinant argument.

The unweighted moment is exactly zero. For the primary generator $\lambda$ of $\mathfrak l$, multiplication by $\lambda$ on the original tame marked divisor $D_d$ permutes the terms with scalar $\chi_d(N\lambda)$, since its dyadic component is one. Thus the norm of $R_d$ along $[\lambda]$ is a constant times $R_d^{\chi_d(N\lambda)}$. Taking the logarithmic derivative at $O$ gives the sum over $\ker[\lambda]$ as a scalar times $f_d(O)=0$; its $O$ term is zero. This proves $B_0=0$. In a complex uniformization the lattice of $\mathfrak l$-division points is $\lambda^{-1}\Lambda/\Lambda$ of spacing $\asymp Q^{-1/2}$. This remains true for the conjugate ideal. The previous annulus estimate of the reciprocal distances to the fixed tame poles gives $\sum_{v\ne0}|f_d(vS)|\ll Q$ and $|CB_k|\ll_k m^{k+1}$. The same denominator $C$ works also at primes above the rational prime below $\mathfrak l$: the auxiliary point reduces either to zero or a point of its original prime order, whereas every tame pole has fixed nontrivial order coprime to that prime. The previous exact cyclic identities and the $[2]$-argument prove nonzero characteristic-zero moments $B_1,B_2$, and their content at the indicated $p$ has valuation at most $v_p(m)$.

### Sifted auxiliaries

Fix *arbitrarily* a finite set of odd study primes $S_0$ including the fixed exclusions. For $\gg_{S_0} X/(\log X)^{3/2}$ rational primes $\ell\le X$ one has
\[
 \ell\equiv1\bmod4,\qquad
 m=\ell-1=2^a M,\qquad 2\le a\le3,\qquad
 M\ \text{squarefree and supported on primes }p\equiv1\bmod4,\ p\notin S_0.
 \tag{2}
\]
Use Proposition 3.8 of Fuchs–Hsu–Rickards–Schindler–Stange, with $A=1,B=4$, primitive form $x^2+y^2$, discriminant $-4$, $\bar m=\prod_{p\in S_0}p$ and residue $l=-1$ modulo $\bar m$. Both $l$ and $l-A=-2$ are units there, and $\bar m$ is prime to $2DB$. Also $2\mid AB$. The precise $S_{\rm sq}$ of their §3.1 counts $\ell$ in that residue class for which $(\ell-1)/4=n$ is squarefree outside $\{2,3\}$ and primitively represented by a form in the genus of $x^2+y^2$. Its genus has this one proper class. Thus $n=x^2+y^2$ with $\gcd(x,y)=1$. Any $p\equiv3\bmod4$ dividing $n$ would divide both $x$ and $y$, so no such prime occurs, including 3. If $n$ is even then both $x,y$ are odd and $n=2\bmod 8$. This gives (2). The lower bound is the proposition's bound for this actual squarefree counting function, not an inference from a lower bound without squarefreeness. [Fuchs et al., Acta Arith. 222 (2026), 371–391, §3.1 and Proposition 3.8](https://doi.org/10.4064/aa250502-24-10).

The same conclusion allows any fixed residue $c$ modulo $\bar m$ with $\gcd(c(c-1),\bar m)=1$, since these are precisely the two coprimality conditions in Proposition 3.8. In particular, after including 5 in $S_0$, one may require $\ell\equiv2$ or $3\pmod5$ and $\ell\equiv-1$ at all other primes of $S_0$. The squarefree and ordinary-support conclusions are unchanged.

Choose either $\mathfrak l\mid\ell$ in (2), now of degree one, so that $N\mathfrak l=\ell$. For either row let $P_d=\{p:p\equiv1\bmod4,\ r_{d,p}\ge3\}$. If $M$ is supported on $P_d$, both $CB_1$ and $CB_2$ belong to $M\mathcal O_H$, and at each $p\mid M$ each has rational integral content of valuation exactly one. Define $\delta=\sigma-1$. Since $B_0=0$,
\[
 \delta B_1=m f_d(S),\qquad
 \delta B_2=-B_1+m(m-3) f_d(S)/2,\qquad
 \operatorname{Tr}_{H/F}B_1=\operatorname{Tr}_{H/F}B_2=0.
\]
It follows that
\[
 Z_{d,1}=16C B_1/m,\qquad
 Z_{d,2}=16C\big(-B_2/m+(m-3)B_1/(2m)\big)
 \tag{3}
\]
are genuine algebraic integers of trace zero, and
\[
 \delta Z_{d,1}=16C f_d(S),\qquad \delta Z_{d,2}=Z_{d,1}.
 \tag{4}
\]
The common multiplier 16 works at 2 because $v_2(m)\le3$ and $1/2$ occurs in (3).

In fact $8 Z_{d,2}$ has an *integral* additive Hilbert 90 primitive. The obstruction belongs to the finite group $\ker(\operatorname{Tr}:\mathcal O_H\to\mathcal O_F)/\delta\mathcal O_H=\widehat H^{-1}(\langle\sigma\rangle,\mathcal O_H)$, annihilated by $m$. At every odd prime dividing $m$ the extension $H/F$ is unramified: $E_1$ has good reduction outside 2 and this is a division field of prime level $\mathfrak l$ coprime to $m$. The semilocal integral ring there is induced from the unramified local rings, each of which has an integral normal basis over its base. Hence its negative Tate cohomology vanishes. The only possible primary obstruction is at 2 and is killed by $2^a\mid8$. Equivalently localize the finite obstruction group at rational primes. Thus for some $W_d\in\mathcal O_H$,
\[
                 (\sigma-1)^3 W_d=128C f_d(S).                    \tag{5}
\]

If the original infinitude assertion fails, both curves have $\operatorname{Sel}_p$ of dimension at least four at all sufficiently large ordinary $p$ (infinite $p$-primary Sha gives positive even surplus, by parity). Then both $P_d$ contain all ordinary primes outside a fixed finite $S_0$, using $r_{d,p}\ge\dim\operatorname{Sel}_p-1$. Consequently **on a set of $\gg_{S_0}X/(\log X)^{3/2}$ split auxiliary primes, (3)–(5) hold simultaneously in the same integer ring, for both original marked functions and each choice of the prime above $\ell$**. The two primitives are required to exist in the actual integer ring over the common marking field, with one fixed multiplier. The preliminary input from each $p$ is only a mod $p$ jet; squarefreeness in (2) is what permits the integral assembly. An infinite supply of these $\mathfrak l$ violating (5) outside each finite $S_0$, or another argument contradicting this simultaneous integrality, has not been proved.


### Source and verification receipt

The lead read the published journal record and the authors' full original Proposition 3.8 together with the definition of S_sq in §3.1; the count really includes the stated squarefreeness. The Gaussian extension argument uses the same independently audited finite determinant and jet as R25, with the explicit cancellation of the auxiliary divisor rank e against the possible loss of e class-group generators. The two trace-zero primitives and the factor 128 are checked over the actual common integer ring. No RH, general Dedekind GRH, smooth-prime conjecture, or nonvanishing assumption is used to prove this necessary consequence. The missing input is a failure of the simultaneous third-difference condition on sufficiently many of these actual auxiliaries.
