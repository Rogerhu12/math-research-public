# Archimedean growth of the actual trace-zero primitive

Let $q=p^j,\ Q=p^{j-1},\ j\ge2$ and keep the original signed integers $B_{a,j}$, the complete tame-fibre sums $A_{r,j}$, and the unique potential $X_{r,j}$ satisfying $(\sigma-1)X=A,\ \operatorname {Tr} X=0$, in the notation of [R88](R88-the-original-trace-zero-primitive-and-its-exact-two-prime-integrality.md). For either marked row and every sufficiently large split study prime,
$$
                 \max_{\iota,r}|\iota X_{r,j}|\ll_d \sqrt j\,q^{3/4}\log(2q).                 \tag{1}
$$
For each fixed such $p$ there is also a positive constant $c_{p,d}$ such that, for every sufficiently large $j$ and every complex embedding,
$$
                    {1\over Q}\sum_{r\bmod Q}|\iota X_{r,j}|^2\ \ge c_{p,d} j.            \tag{2}
$$
These estimates concern the same complete algebraic trace-zero solution. They hold without a vanishing assumption on the principal derivative.

## Uniform upper bound

Use the unit square lattice, $D=4d$, the fixed doubled-lattice theta section $F$, and its Weyl translations $W_z$ from R85. By R87 the complex signed integers at a chosen embedding are one common scalar of absolute value $C_d$ times the actual arithmetic values at the points $aS_j$ of an opposite cyclic division group. Reindex the generator by a multiplicative unit and use $v=1/\alpha,\ N\alpha=q$. The chirp calculation in R85, applied on this division group, gives the full phase
$$
          P_{\rm ar}(b v)=e_q(c b^2) f(b/q),\qquad
          f(t)=(W_{t\bar\alpha}F)(0),\qquad c\in(\mathbf Z/q)^\times .
$$
Here $e_m(t)=\exp(2\pi i t/m)$. Reindexing changes the multiplicative Fourier coefficient by a scalar of absolute value one. The smooth function $f$ is one-periodic since the last whole step is the collinear lattice change by $\bar\alpha$. Its $s$-th derivative is $O_{s,d}(q^{s/2})$ uniformly in $t$: for real $h$ its translate equals $e^{-\pi Dq h^2/2}(W_{t\bar\alpha}F)(h\bar\alpha)$. The Gaussian norms of these translated holomorphic sections are bounded by the fixed maximum of the metric of $F$, so Cauchy's estimate on a fixed disk bounds their ordinary holomorphic derivatives there. Thus $\sum_n(1+n^2/q)^2|\widehat f(n)|^2=O_d(1)$ by Parseval.

For any multiplicative character $\chi\bmod q$ put
$$
         G(n)=\sum_{b\in(\mathbf Z/q)^\times} \chi(b)e_q(cb^2+nb).
$$
For $N\ge\sqrt q$ we claim $\sum_{|n|\le N}|G(n)|^2\ll j q N$, with an absolute constant. For $j=2m$, split $b=b_0+p^m t$ over unit classes $b_0\bmod p^m$. On $1+p^m\mathbf Z_p$ the character is the additive character of $\lambda\log$ modulo $p^{2m}$. The inner sum vanishes unless $2c b_0^2+n b_0+\lambda=0\bmod p^m$, and then has magnitude $p^m$. If $p\mid\lambda$, every surviving unit root is simple and $|G(n)|\le2\sqrt q$. If $\lambda$ is a unit, with $\delta=n^2-8c\lambda$, the number of roots modulo $p^m$ is at most $2p^{\min(v_p(\delta),m)/2}$ by completing the square. For every $h\ge1$ the possible $n\bmod p^h$ giving $\delta=0\bmod p^h$ occupy at most two residue classes. Consequently
$$
       \sum_{|n|\le N}p^{\min(v_p(\delta),m)}
         \ll N+\sum_{h=1}^m p^h(N/p^h+1)\ll (m+1)N+p^m .
$$
This proves the claim in even depth. All logarithmic parametrizations apply to imprimitive characters as well.

For $j=2m+1,\ m\ge1,\ p\ge5$, use $\lambda\bmod p^{m+1}$ on the same subgroup. Expand the phase of $b=b_0+p^m t$ as its constant plus $p^m t L+p^{2m}t^2 K$, where $L=2cb_0+n+\lambda/b_0,\ K=c-\lambda/(2b_0^2)$. The omitted terms vanish modulo $p^{2m+1}$, as $rm-v_p(r)\ge2m+1$ for $r\ge3$. Writing $t=s+p y$, the inner sum requires $L=0\bmod p^m$ and becomes, up to unit phase, $p^m\sum_{s\bmod p}e_p((L/p^m)s+Ks^2)$. A simple root has $K\ne0\bmod p$, giving magnitude $\sqrt q$ by quadratic Gauss orthogonality, with at most two such roots. At a degenerate root, necessarily $\lambda$ is a unit. There is no contribution unless $L=0\bmod p^{m+1}$. In that event all $p$ lifts of $b_0$ to modulo $p^{m+1}$ are roots there because $L'=2K=0\bmod p$. Thus the total degenerate contribution is bounded by $p^m$ times the number of roots modulo $p^{m+1}$. The preceding discriminant count bounds its squared sum over $|n|\le N$ by $O(p^{2m}((m+2)N+p^{m+1}))=O(jqN)$. This proves the claim in odd depth.

Dyadically summing the claim above $\sqrt q$ gives $\sum_n(1+n^2/q)^{-2}|G(n)|^2\ll j q^{3/2}$. Cauchy–Schwarz and the Fourier expansion of $f$ now bound the *complete* marked sum $|\sum_b\chi(b)B_{b,j}|\ll_d\sqrt j q^{3/4}$. The Fourier coefficients of the tame-fibre sequence for the characters of $C_Q$ are exactly such sums. The nontrivial coefficients of $X$ are those of $A$ divided by $e_Q(k)-1$, up to the choice of reciprocal character, and the trivial coefficient is zero. Finally $Q^{-1}\sum_{0<k<Q}|1-e_Q(k)|^{-1}\ll\log(2Q)$, proving (1).

## Actual correlations at fixed study prime

For fixed $p$, write $u=(1+p)^k\epsilon$ with $\epsilon$ a tame Teichmüller root in $\mathbf Z_p^\times$. For the selected complex embedding, view $u$ as the corresponding scalar in $K_{\mathfrak p}$ on the opposite division line, so $(\alpha)=\mathfrak p^j$. For the unit correlation $\varphi(q)^{-1}\sum_{a\bmod q}^* B_{a,j}\overline{B_{u a,j}}$ any generator reindexing cancels. Take Gaussian $A,B$ with $B$ a unit at $\mathfrak p$ and $A=u B\bmod\mathfrak p^j$, and put $H=\max(|A|,|B|)$. The original rational multiplication identities $R_\beta^P$ of R85 give, on this same complex fibre,
$$
    P_{\rm ar}(B b v)=e_q(c\,N(B)b^2)(W_{B b v}F)(0),
$$
and the same for $A$. Indeed apply the algebraic Gaussian quotient to $b v$, whose arithmetic phase was fixed above; the Gaussian metric factors combine to $e^{-\pi D |Bbv|^2/2}$. The unit reindexing $a=Bb\bmod\mathfrak p^j$ therefore expresses the correlation through the complete additive Gauss sums with quadratic coefficient $c(NB-NA)$. The one-periodic amplitude is the product of the section along $tB\bar\alpha$ and the conjugate along $tA\bar\alpha$. Its absolute value and first derivative are respectively $O_d(1), O_d(H\sqrt q)$, by the same translation estimate. Its Fourier $\ell^1$ norm is $O_d((H\sqrt q)^{1/2})$ by Parseval and Cauchy–Schwarz with weights $1+(n/(H\sqrt q))^2$. The complete additive sums with linear term $n b$ have absolute value at most $\sqrt{q\,\gcd(q,NA-NB)}$ by squaring and additive orthogonality. To restrict to units subtract the sum at $b=pt$, of modulus $q/p$ with quadratic coefficient $pc(NB-NA)$, satisfying the same bound. We have proved the estimate
$$
  \left|\frac1{\varphi(q)}\sum_a^* B_{a,j}\overline{B_{u a,j}}\right|
       \ll_d q^{-1/4}H^{1/2}\,\gcd(q,NA-NB)^{1/2}.                         \tag{3}
$$

Here are uniform choices for $0\le k\le \eta_p j$, with $\eta_p>0$ sufficiently small. When $\epsilon\in\mu_4,\ k>0$, take $B=1,A=(1+p)^k\epsilon$, realizing $\epsilon$ in the Gaussian units at the chosen place. Then $H=(1+p)^k$, and $v_p(NA-NB)=1+v_p(k)$ by the elementary binomial lifting identity.

When $\epsilon\notin\mu_4$, use the full Gaussian lattice $\mathcal L=\{(A,B):A=uB\bmod\mathfrak p^j\}$. It has Gaussian determinant of absolute value $\sqrt q$. Its shortest nonzero vector has length
$$
                    \lambda_1\gg_p {\ q^{1/(2(p-1))}\over(1+p)^k}.          \tag{4}
$$
In fact, put $h=p-1,\ s=\min(v_{\mathfrak p}A,v_{\mathfrak p}B)$. If $s\ge j$ the bound is immediate. Otherwise divide by the Gaussian generator of $\mathfrak p^s$, obtaining $A',B'$ both units there and $A'/B'=(1+p)^k\epsilon\bmod\mathfrak p^{j-s}$. The integer $(A')^h-(1+p)^{kh}(B')^h$ in $\mathbf Z[i]$ is nonzero: equality would give a Gaussian root of unity whose reduction is $\epsilon$, impossible since distinct Teichmüller roots have distinct reductions. Its absolute value is at least $p^{(j-s)/2}$ by that divisibility and at most $2(1+p)^{kh}(\|(A,B)\|/p^{s/2})^h$. This gives (4), including the case of a zero coordinate with $s\ge j$.

A shortest vector extends to a Gaussian basis: it is primitive in this free Gaussian lattice. Reduce the other basis vector along it by rounding the complex coefficient to its nearest Gaussian integer. The coefficient is at most $1/\sqrt2$ in absolute value, the orthogonal component has length $\sqrt q/\lambda_1$ by the complex determinant, and minimality gives $\lambda_1^2\ll\sqrt q$. Both basis vectors hence have norm $O(\sqrt q/\lambda_1)$. Their Gaussian linear combinations can be chosen with bounded coefficients so that simultaneously $B_{\mathfrak p}\ne0$ and $u_{\mathfrak p} A_{\bar{\mathfrak p}}-B_{\bar{\mathfrak p}}\ne0\bmod p$. Indeed these are nonzero linear forms over $\mathbf F_p$ on their reductions: the first reduction of $\mathcal L$ contains the full specified line, and at the opposite place both coordinates are free by the Chinese remainder theorem. Using $v_1+t v_2$ with $t=0,1,2$ avoids both roots, since the reductions at both places of such rational $t$ agree. These conditions give $NA-NB\ne0\bmod p$. In (3) we may therefore use $H\ll_p\sqrt q(1+p)^k q^{-1/(2(p-1))}$ and gcd one.

Consequently every off-diagonal correlation in (3), for $0\le k\le\eta_p j$, is $O_{p,d}(q^{-\delta_p})$ for some $\delta_p>0$, after choosing $\eta_p$ small; the exceptions are exactly $k=0,\epsilon\in\mu_4$. At those four diagonal entries the two values coincide by the exact $i$-invariance of $P$. Their normalized averages tend to a common positive value $b_d=C_d^2\int_{\mathbf C/\mathbf Z[i]} e^{-\pi D|w|^2}|F(w)|^2\,dw$. Indeed the primitive points are the full level-$j$ Gaussian division grid with the level-$j-1$ subgrid removed, the Gaussian norm squares give the actual absolute squares, and both uniform grids converge to area measure. The conclusion is stable under both choices of complex embedding.

Writing $\langle A_r\bar A_{r+k}\rangle=Q^{-1}\sum_r A_r\bar A_{r+k}$, expansion of the complete tame fibres gives this correlation as $(p-1)$ times the sum over all $\epsilon$ of the preceding unit correlations. Its diagonal tends to $4(p-1)b_d$; for $1\le k\le \eta_p j$ it is $O_{p,d}(q^{-\delta_p})$. Sum the first $t=\lfloor\eta_p j\rfloor$ translates. Their mean squared norm is at least $c_{p,d}t-O_{p,d}(t^2q^{-\delta_p})$. Their sum is $X_{r+t,j}-X_{r,j}$, whose mean squared norm is at most $4\langle|X_r|^2\rangle$. This proves (2).

Thus the canonical algebraic integer that would exist under principal derivative vanishing has growing Archimedean energy even for a single fixed study prime. The bounds here do not force a finite-place denominator or prove that the derivative is nonzero at infinitely many study primes.

## Scope and verification

These are unconditional bounds for the same original trace-zero primitive. The lower-bound constants and the off-diagonal estimates are for each fixed $p$; no uniform lower constant as $p$ varies is asserted. In particular, growing complex energy is compatible with global integrality when the original principal derivative vanishes. Neither estimate proves the required infinitude of primes with finite usual Tate–Shafarevich primary component.

The complete source draft is immutable blob `bd8b3b9a6bdecdf91a8038acdbf4537b283cbc14`. The dedicated overall reviewer and the session root independently checked the full argument, including the odd-exponent degenerate stationary phases, the four genuine Gaussian-unit diagonal terms, and the fixed-prime dependence in the lower bound. All original signs, tame fibres, and complex embeddings are retained.
