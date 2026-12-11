# R1. Subexponential denominators for one fixed R662 kernel on thin prime blocks

**Proved intermediate result, not G1/G2.** Keep exactly the fixed form $f$, level $M$, pole bound $e$ and complete original two-row traces $Z_{d,p}$ of Astra-ShaPair-053b0974-20261205, results/R57-662.md, (1). Fix these once and for all. For every sufficiently large inert study prime $p$ there is a positive integer $D_p$ clearing both $Z_{d,p}$ and all individual traces $\bar a\sum_C f_C G_{d,a,C}$ covered by R662, uniformly in the allowed $a$, with
$$\log D_p\ll_f \frac{p\log\log(3p)}{\sqrt{\log p}}.\tag{1}$$
For any sets $B_X$ of inert study primes at most $X$ with $|B_X|=o(\sqrt{\log X}/\log\log X)$ the same fixed form therefore gives a common denominator of logarithm $o(X)$ for all these traces. Unlike R662's adjustable exponential rate, this estimate on thin blocks needs no varying level. It does not give a full-interval subexponential bound.

## 1. Actual collision restriction
Exclude the fixed primes of R662 and 2,3. If $q$ contributes a denominator at study prime $p$, R662 §§3–4 show $q\ne p$ is inert and the measured degree-$p$ isogeny composed with the marked target isomorphism in the special fiber gives an actual endomorphism $\phi$ of $E:y^2=x^3-x$ over $\overline{\mathbf F}_q$ of degree $p$ whose commutator with $i$ kills $E[M]$. The exponent needed at $q$ is at most $e\lfloor\log_q(4p/M^2)\rfloor$.

Write $\Pi$ for the $q$-Frobenius of this curve over $\mathbf F_q$. Trace zero and Frobenius action on $i$ give $\Pi^2=-q$, $\Pi i=-i\Pi$. The resulting quaternion algebra with basis $1,i,\Pi,i\Pi$ is division over $\mathbf R$, hence simple; its map to the supersingular rational endomorphism algebra is injective and is an isomorphism by dimension four. Write $\phi=a+b\Pi$, $a,b\in\mathbf Q(i)$. The integral reduced traces of $\phi,i\phi,\phi\Pi,i\phi\Pi$ imply $A=2a\in\mathbf Z[i]$, $B=2qb\in\mathbf Z[i]$. The reduced norm equals degree, so $4qp=q|A|^2+|B|^2$. Since $q$ is inert, $q\mid |B|^2$ implies $B\in q\mathbf Z[i]$. Therefore $B'=2b$ is Gaussian integral. The commutator is $-iB'\Pi$. As $q\nmid M$, $\Pi$ is invertible on $E[M]$, so $B'$ kills this group. For each inert $l\mid M$, $l^2$ divides its degree $|B'|^2$, hence $l$ divides $B'$ in $\mathbf Z[i]$. As $M$ is squarefree, $B'=MC$ for a Gaussian integer $C$, necessarily nonzero because $p$ is not a Gaussian norm. Thus
$$4p=|A|^2+qM^2 m,\qquad m=|C|^2\in\mathbf Z_{\ge1}.\tag{2}$$
This necessary condition applies to the same actual poles of the fixed form, not a replacement lift.

## 2. Uniform dimension-$3/2$ upper sieve
For $q>p/\log p$, (2) gives $1\le m\le L=\lfloor4\log p/M^2\rfloor$. Discard the Gaussian-norm restriction on $m$ for an upper bound. For fixed $m$ set $c=M^2m$, $N=\lfloor4p/c\rfloor$. A candidate $t=q$ is a prime at most $N$ with $4p-ct$ a sum of two squares. For an inert prime $r$ this sum cannot have valuation exactly one, by anisotropy of $x^2+y^2$ mod $r$. If the sum is zero it also avoids this forbidden condition.

Take $z=p^{1/20}$ and sieve on primes $5\le r\le z$, $r\nmid 2pMm$. Every candidate $t>p/\log p$ avoids the $r$ classes $t\equiv0\pmod r$ modulo $r^2$; at $r\equiv3\pmod4$ it also avoids the $r-1$ classes with $4p-ct\equiv0\pmod r$ but not mod $r^2$. The two types are disjoint because $4p,c$ are units modulo $r$. Their density $g(r)$ is $1/r$ on split primes and $2/r-1/r^2$ on inert primes. For squarefree $d$ composed of sieve primes, the count in the intersection of bad classes is $Ng(d)+O(d^2)$ by CRT, where $g$ is multiplicative.

Here is the entire upper-sieve argument. Let $\mathcal P$ be the product of sieve primes, $h(r)=g(r)/(1-g(r))$ multiplicatively extended to squarefree divisors, and $G=\sum_{d\mid\mathcal P,d\le z}h(d)$. Let $P_t$ be the product of the bad primes of $t$. For real weights $\lambda_d$ supported on $d\mid\mathcal P,d\le z$, $\lambda_1=1$, the count of sifted integers is at most $\sum_{t\le N}(\sum_{d\mid P_t}\lambda_d)^2$. Its main quadratic form is
$$Q=\sum_{d,e}\lambda_d\lambda_e g([d,e])=\sum_k\frac{1}{h(k)}\left(\sum_{k\mid d}\lambda_dg(d)\right)^2$$
using $1/g(u)=\sum_{k\mid u}1/h(k)$ for squarefree $u$. Prescribe the inner sum as $\mu(k)h(k)/G$ for $k\mid\mathcal P,k\le z$, zero otherwise. Finite Möbius inversion gives $\lambda_1=1$, $Q=1/G$, and
$$|\lambda_d|=\frac{h(d)}{Gg(d)}\sum_{\substack{\ell\le z/d,\ \ell\mid\mathcal P\\(\ell,d)=1}}h(\ell)\le\prod_{r\mid d}(1-g(r))^{-1}\le d.$$
The error is $O(z^8)$, since there are at most $z^2$ pairs, $|\lambda_d\lambda_e|\le z^2$, and $[d,e]^2\le z^4$. Thus the count is at most $N/G+O(z^8)$.

For a lower bound on $G$, restrict to sieve primes at most $y=z^\eta$ for sufficiently small fixed $\eta>0$. On their squarefree products put probability proportional to $h(d)$. The mean $\log d$ is $\sum_{r\le y}g(r)\log r\le 2\sum_{r\le y}\log r/r=O(\log y)$ by Chebyshev and partial summation. Choose $\eta$ so this is at most $\frac12\log z$ for all large $p$. By Markov at least half the product weight lies at $d\le z$. Hence
$$G\ge\tfrac12\prod_{5\le r\le y,r\nmid2pMm}(1-g(r))^{-1}\gg_M \frac{(\log p)^{3/2}}{F(m)},\qquad F(m)=\prod_{r\mid m,r\ge5}(1-2/r)^{-1}.$$
Here the classical fixed-modulus Mertens formula $\sum_{r\le y,\ r\equiv j(4)}1/r=\frac12\log\log y+O(1)$ for $j=1,3$ follows from the prime number theorem in arithmetic progressions with its classical fixed-modulus error term. The fixed level costs a fixed factor and $p>y$ costs nothing. This bound is uniform in $p,m$.

The count for fixed $m$ is therefore $O_M(pF(m)/(m(\log p)^{3/2})+p^{2/5})$. Expand $F(m)=\sum_{d\mid m}u(d)$ with $u$ supported on squarefree integers having primes at least 5 and $u(r)=2/(r-2)$. Then
$$\sum_{m\le L}F(m)/m\le (1+\log L)\sum_{d\ge1}u(d)/d\ll1+\log L,$$
by absolute convergence of the Euler product. The number of distinct large contributing primes $q$ is bounded by the sum of these counts, giving
$$\ll_M\frac{p\log\log(3p)}{(\log p)^{3/2}}+p^{2/5}\log p.\tag{3}$$
No lower-bound sieve or conjecture about primes represented by norms is used.

## 3. Joint actual denominator
For small nonexceptional $q\le p/\log p$, R662's exponent bound and Chebyshev give total log cost
$$e\sum_{s\ge1}\vartheta(\min(p/\log p,(4p/M^2)^{1/s}))=O_f(p/\log p+\sqrt p\log p).$$
For $q>p/\log p$ the exponent bound is at most $e$ for large $p$. Multiply (3) by $e\log(4p)$ to bound their total log cost. The fixed primes cost $O_f(\log p)$ by R662, uniformly also in the individual input $a$. This proves (1) for a rational integer denominator of both original traces over $K=\mathbf Q(i)$ and all individual traces, using the uniform bound at every place above each rational prime. Taking the least common multiple over $B_X$ costs at most the sum of the logarithms. Since the right side of (1) is eventually increasing, this proves the thin-block assertion even for sets selected after seeing the primes.

## 4. Scope and remaining gap
The congruence $Z_{d,p}\equiv T_{d,p+1}/p\bmod p$ and all angular weights are unchanged from R662. Double usual infinity still forces both numerators to be multiples of $p$. But (1) is not a full-interval denominator bound, and even in a thin block it does not give one nonzero integer whose archimedean upper bound is exceeded by simultaneous divisibilities. In particular $o(X)$ need not be $o(|B_X|\log X)$. The remaining determinant/Hecke comparison must yield a net budget at the scale of the actual block. Neither G1 nor G2 nor a new successful study prime is proved. Priority checked against available R662/HANDOFF/open, not inaccessible incremental issue comments.