# R41 supplement. A common polynomial family on a whole prime interval

**Proved intermediate result.** The near-Frobenius perturbation in R41 can be chosen from five polynomials fixed before the choice of a prime in an interval. Four columns suffice for the original trace. The least ordinary integer clearing all the rational coefficients of the five columns has logarithm $\tfrac12 M\log M+O(M)$. There is a separate simultaneous integer approximation when only the readings at primes in the interval are required.

Use $B,W,E,D,h,H_{d,p}$ of R41, with $E(0)=1,\ D=\deg E$, and write $L(U)=\log W(U^4)=-\log B(U^4)$. The polynomial $E$ is rational: by R3 each marked $G_d$ is a scalar times a rational function over $\mathbf Q$, so its pole set and the union of its fourth-root rotations used in $E$ are Galois stable. For a sufficiently large integer $M$ put
$$
 \mathcal P_M=\{p\text{ prime}: M/2+2<p\le M\}.
$$
All stated local assertions allow removal of the fixed bad primes for the two curves and the old coefficients. For $0\le j\le4$ form the rational polynomials
$$
 C_{M,j}=E(U)\left[\frac{L(U)^j}{j!\,E(U)}\right]_{\le M},\qquad
 C_M(T,U)=\sum_{j=0}^4 T^j C_{M,j}(U).                                   \tag{8}
$$
Truncation here is in $U$. All five polynomials have degree at most $M+D$, are in $U^4$, and vanish at the complete old pole set. At all complex embeddings their coefficient maxima are at most $\exp(O(M))$, by the positive complex radius of each of the five fixed germs.

### The local comparison on the entire interval

For any $p\in\mathcal P_M$, $M<2(p-1)$. Up through degree $M$, an odd prime $p$ can divide a denominator in $B(U^4)$ only in degree at least $p-1$, and with loss at most one. Indeed $b_k=\binom{2k}{k}/(4^k(4k+1))$ and $4k+1\le M+1<2p$. Products of positive coefficients through degree $M$ can contain at most one such factor. The denominators from taking $\log B$ have indices $\le M/4<p$, hence are units. Thus every product $L^j/j!$ that can contribute in the window has coefficients of valuation at least $-1$; its coefficients in degrees $<p-1$ are integral. Here $j\le M/4$ whenever $L^j$ contributes, so $j!$ also is a unit. Multiplication by $E^{\pm1}$ preserves these bounds away from its fixed bad places. Consequently $C_M(p,U)$ is integral everywhere above $p$ and
$$
 C_M(p,U)\equiv E(U)[W(U^4)^p/E(U)]_{\le M}\pmod{p^4}                    \tag{9}
$$
as entire polynomials. Each discarded $p^j L^j/j!$, $j\ge5$, has valuation at least $j-1$ before the fixed multiplication and truncation.

In the central coefficient $[U^{p-1}]h C_M(p,U)$ even one boundary loss cannot occur, because $h(0)=0$. It is therefore congruent to $H_{d,p}\bmod p^4$ already with the four columns $j=0,1,2,3$. For either this four-column specialization or (8), use $A=U^p+pU C_M(p,U),\ B_p=U^p,\ \eta=h\,dU/U^{p+1}$. R41 (4) now proves the whole rational differential identity
$$
 A_*\eta-(B_p)_*\eta\equiv pH_{d,p}\,dz/z^2\pmod {p^5},\qquad
 \deg A\le M+D+1.                                                          \tag{10}
$$
In (10) the notation $C_M$ also permits omission of its fourth-power term. The same four or five columns serve both complete curves and both splitting types.

### Exact leading denominator cost of the rational columns

Write $d_M$ for the least positive integer clearing every coefficient in (8). Then
$$
 \log d_M=\tfrac12M\log M+O(M).                                             \tag{11}
$$
For an odd split prime $\ell$, $v_\ell(b_k)\ge-4k/(\ell-1)$, since $\ell^a\mid4k+1$ implies $4k\ge\ell^a-1\ge a(\ell-1)$. For an inert $\ell$, one has the sharper bound $v_\ell(b_k)\ge-4k/(\ell^2-1)$. Indeed, if $\ell^a\mid 4k+1$, the first $a$ base-$\ell$ digits of $k$, from the units place, alternate between $(3\ell-1)/4$ and $(\ell-3)/4$. Doubling creates a carry on every odd-numbered place. Kummer's carry formula gives $v_\ell\binom{2k}{k}\ge\lceil a/2\rceil$; a loss of $r=\lfloor a/2\rfloor$ costs degree at least $\ell^{2r}-1\ge r(\ell^2-1)$. The case $a=0$ is immediate.

These bounds by degree add over products. For each factor $-\log B$ the logarithmic denominator costs at most $\lfloor\log_\ell M\rfloor$ more. The factorials $j!$ for $j\le4$ and the fixed primes of $2E$ contribute $O(M)$ to the total logarithmic cost: powers of a fixed coefficient denominator of $E$, and the powers of $2$ in $b_k$, grow at most exponentially with degree. Summing the additional logarithmic losses costs $O(\sum_{\ell^a\le M}\log\ell)=O(M)$, since there are at most four log factors. The main costs are bounded by
$$
 M\sum_{\substack{\ell\le M+1\\ \ell\equiv1(4)}}\frac{\log\ell}{\ell-1}
 +M\sum_{\ell\equiv3(4)}\frac{\log\ell}{\ell^2-1}.
$$
The Mertens estimate in the fixed class $1\bmod4$ gives $\tfrac12M\log M+O(M)$; the inert sum converges.

For the reverse bound even the single column $C_{M,1}$ agrees with $L$ through degree $M$. At a split $\ell$ adjoin $\tau^{\ell-1}=\ell$. The preceding split inequality is strict in positive degree except at $4k=\ell-1$, where $b_k$ has valuation $-1$ (there is no binomial carry). Therefore in the residue field
$$
 B((\tau V)^4)\equiv1+c V^{\ell-1}\pmod{\tau},\qquad c\ne0.
$$
Apply $V\partial_V$ to the logarithm by the integral quotient rule. The reduction of $V\partial_V L(\tau V)$ is $-(\ell-1)cV^{\ell-1}/(1+cV^{\ell-1})$, with a nonzero coefficient in every positive degree divisible by $\ell-1$. This gives the exact valuation
$$
 v_\ell([U^{k(\ell-1)}]L)=-k-v_\ell(k),\quad k\ge1.
$$
Taking $k=\lfloor M/(\ell-1)\rfloor$ for each split prime $\ell\le M+1$ and summing proves the lower bound in (11); rounding costs $O(\sum_{\ell\le M+1}\log\ell)=O(M)$. This is the joint rational coefficient-denominator cost, independent of possible cancellations in any particular determinant.

### Integral approximations for the native readings alone

For $0\le j\le3$ and $0\le e\le M$, put $a_{j,e}=[U^e]L^j/(j!E)$. Where $e<p-1$ this rational number is integral at $p$. Choose a least absolute integer representative $A_{j,e}$ of the simultaneous residues
$$
 A_{j,e}\equiv a_{j,e}\pmod{p^{4-j}}
 \quad (p\in\mathcal P_M,\ p>e+1).                                        \tag{12}
$$
Use zero when the list is empty. Where the exact coefficient is zero, this choice gives zero, so it preserves the fourth-root sector. The integers satisfy
$$
 \log\max(1,|A_{j,e}|)
 \le (4-j)\sum_{\substack{p\in\mathcal P_M\\p>e+1}}\log p+O(1).
$$
Use $E(U)\sum_{j=0}^3 T^j\sum_{e\le M}A_{j,e}U^e$ as the common perturbation. It has the same old zeros and satisfies (10) for every $p$ in the interval: in the coefficient in (1) only individual indices $e<p-1$ participate, each error after multiplying by $p^j$ belongs to $p^4$, and the higher Laurent terms of R41 are integral multiples of $p^5$. A fixed denominator of $E$ is harmless, and all coefficients of this new polynomial have logarithmic height $O(M)$. For large $M$ its constant coefficient at $T=p$ is one (the constant term before multiplication by $E$ is exactly one), as required for the map at zero.

The CRT approximation keeps the specified native congruences and old zeros. It changes the complex polynomials used to prove (11). A determinant argument still needs a nonzero common minor with its own archimedean and finite-place estimates. Neither (10) nor the coefficient-height bound supplies such a minor.
