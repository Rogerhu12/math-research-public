# All-prime third digit of the same fixed marked series

**Proved.** Write $G,W,J_n,c_n(d),L$ as in [the original two critical values](R3-one-fixed-marked-function-for-two-critical-values.md). Put $R_p=\mathcal O_L\otimes\mathbf Z_p$, $B=\log W$, $D=1+Y\,d/dY$ and $D^{-1}f=Y^{-1}\int_0^Y f(t)\,dt$. For every fixed $s\ge0$ define
$$
 \Phi_s=-\tfrac12\sum_{j=0}^sD^{j-s}(GB^j/j!)\in L[[Y]].
$$
For all sufficiently large rational primes $p$, of either splitting type,
$$
 [Y^{p-1}]\Phi_s\in pR_p
 \quad\Longleftrightarrow\quad
 c_p(137),c_p(219)\in p^{s+1}\mathbf Z_p. \tag{1}
$$
In particular for $s=3$ failure of the test on the left gives $v_p(c_p(d))\le3$ for at least one curve. At a good split prime outside finitely many exceptions the published ordinary CM theorem gives finiteness of that curve's usual $p$-primary group over $\mathbf Q$. At inert primes the arithmetic implication uses the integral supersingular comparison for the particular curve selected.

## Removing the possible boundary denominator

We prove $G_d(0)=0$ for both full divisors. The weight-one lattice identity uses the Eisenstein-summed value $E_1^*(P_{d,b})$ in the same complete marked sum as in R3. Indeed for $\Re(s)>3/2$ split the absolutely convergent primary sum with kernel $\bar\alpha|\alpha|^{-2s}$ and Jacobi marking into the finitely many residue classes. In converting between the character and lattice versions one may conjugate all ideals since the norm signs and primitive sum are preserved. Continue each lattice term to $s=1$ to obtain the completed periodic first Eisenstein–Kronecker function. To justify continuation, use its Mellin representation by the theta series of the translated lattice with linear insertion. The Poisson-dual zero frequency integral vanishes by oddness, the other dual terms decay exponentially at small time, and none of the original translated lattices contains zero at the large-time endpoint. The scale at $s=1$ is the weight-one specialization of the scale in R3. Pairing $P$ with $T_0-P$ using $E_1^*(P)+E_1^*(T_0-P)=-v(P)$ gives
$$
 (\beta/\sqrt d)^{-1}L(E_d,1)
 =(\bar\lambda\sqrt d)^{-1}\sum_b\gamma_{d,b}E_1^*(P_{d,b})
 =-G_d(0)/(2\sqrt d).
$$
[Coates and Wiles, *On the conjecture of Birch and Swinnerton-Dyer*, Theorem 1](https://doi.org/10.1007/BF01402975) implies rank zero if this central value is nonzero. Exact rank two thus gives $G_d(0)=0$, and $G(0)=0$ over characteristic zero.

For $p\equiv1\bmod4$ the denominator $4j+1=p$ can first enter $W$ and $B$ in degree $p-1$. In all degrees strictly less than $p-1$ all the $4j+1$ and necessary logarithmic denominators are prime to $p$ and the inversion has constant $1$. This integrality also holds for $p\equiv3\bmod4$. Compute the degree-$p-1$ coefficient of $G\exp(pB)$ after replacing $B$ by its truncation through $p-2$. This replacement is exact over characteristic zero since $G(0)=0$. It is also exact in every degree-$p-1$ coefficient of $GB^j$ used in $\Phi_s$. The truncated $B$ is integral and has order at least four. The terms of the exponential with $j>s$ contribute a multiple of $p^{s+1}$, since any participating term has $j\le(p-1)/4<p$ and $G$ is integral outside fixed denominators. On degree $p-1$ the operator $D$ is multiplication by $p$. Dividing the coefficient identity from R3 by $p^s$ therefore gives
$$
 [Y^{p-1}]\Phi_s-J_p/p^s\in pR_p. \tag{2}
$$
The difference is integral whether or not either individual term is.

## Content over the rational prime

The automorphism $\tau$ fixing $i,\sqrt{137}$ and negating $\sqrt{219}$ exists since $-1,137,219$ are independent rational squareclasses. It preserves $R_p$ even if it permutes the places above $p$. The operators $(1+\tau)/2$ and $(1-\tau)/2$ on
$$
 J_p=137^{p/2}c_p(137)+(1+i)219^{p/2}c_p(219)
$$
isolate its two actual summands. Their prefactors are units of $R_p$ for $p\nmid2\cdot137\cdot219$. Hence $J_p\in p^k R_p$ is equivalent to both rational scalars lying in $p^k\mathbf Z_p$, for any integer $k$. Taking $k=s+1$ in (2) proves (1). At inert primes R3 proves the sharper statement at each individual place.

## Ordinary arithmetic consequence

For a prime $p$ split in $I=\mathbf Q(i)$ use [Coates, Liang and Sujatha, *The Tate-Shafarevich group for elliptic curves with complex multiplication*, (17)–(20) and Theorem 2.2](https://arxiv.org/pdf/0901.3832) for the selected $E_d$. Their $c_p^+$ uses the least positive real period, as in R3. A change from the displayed differential to a minimal-model differential multiplies it by a fixed rational factor to the power $p$, a unit outside finitely many primes. Exclude the primes of bad reduction, those dividing $w=4$ and the fixed nonzero algebraic integer $\alpha(E_d)$ of their (18), and any primes dividing that differential scale. The algebraic rank is two, and the analytic-rank parity is even: apply $2$-parity to the known trivial $2$-primary part and rank two to obtain root number $+1$, then use the functional equation. See [T. and V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf). Thus the parity hypothesis of Theorem 2.2 is satisfied. Its strict bound $v_p(c_p(d))<2+2$ suffices for the usual $p$-primary group over $I$ to be finite. If the notation is taken at one Gaussian prime above $p$, complex conjugation gives finiteness at its conjugate as well. Restriction from $\mathbf Q$ preserves local triviality and has kernel killed by $2$ by corestriction. The original usual $p$-primary group over $\mathbf Q$ is therefore finite.

With the corresponding original supersingular comparisons, failure of the main infinitude statement would force membership on the left of (1) at $s=3$ for all sufficiently large rational primes. This is a congruence of the specified single coefficient per prime, and does not assert generic vanishing of a connection's $p$-curvature.
