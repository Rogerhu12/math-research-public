# R2177 — A logarithmic family of rotation denominators with the exact common inert defect and large individual growth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-logarithmic-family-of-rotation-denominators-with-the-exact-common-inert-defect-and-large-individual-growth.md)。以下保留全部证明正文。

# A logarithmic family of rotation denominators with the exact common inert defect and large individual growth

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $E_1:y^2=x^3+1$. Use the single fixed $C=s_{225}=U P(X)$ with $X=w^6=x^{-3}$, $U=(\sigma/w)^{90}$ and $w=x^{-1/2}$, in the [two-type comparison](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md). We clear one fixed scalar in $C$ if needed to take $P\in\mathbf Z[X]$. Thus $P(0)=0$ and $C$ is nonzero. Write $u_n=C^{(n)}(0)$, so the support is in positive multiples of six. Omit a fixed finite set $S$ as in that comparison, enlarging it to include all primes through $13$. All common denominators below refer to rational integers and to all places over each retained prime, unless explicitly stated otherwise.

For a nontorsion $g\in K^1=\{g\in K:g\bar g=1\}$, take the [directed potential](../notes/2026-12-11-the-directed-cm-rotation-potential-its-ordinary-weight-constant-and-transcendence-over-the-universal-vector-tower.md) with one generator, and define
$$
 B_g(z)=\sum_{6\mid n,\ n>0}\frac{u_n}{1-g^n}\frac{z^n}{n!},
 \qquad f_g(X)=B_g(z)/U(z),\qquad
 D_N(g)=\operatorname{den}_{S^c}\big([X^i]f_g:1\le i\le N/6\big).
$$
The quotient defines a formal series over $K$ since $X=z^6+\cdots$. We prove two different size statements about these **same** ordinary common denominators.

* For every $N\ge6$, one can select at most $O(\log(2N)\log\log(4N))$ integers $1\le a\le 16(N+1)^2$ using only elementary order tests and the primes in a finite list independent of $C$. With $g_a=(a+\delta)/(a-\delta)$, remove the torsion choices. The resulting nonempty family $\mathcal A_N$ gives
$$
 \gcd_{a\in\mathcal A_N} D_N(g_a)
 =\gcd_{g\in K^1\setminus\mu_6}D_N(g)
 =\prod_{\substack{p\notin S\\p\ {\rm inert}}}
        p^{(m_p+v_p(m_p!)-t_p)_+},
 \qquad m_p=\lfloor N/(p+1)\rfloor .                                 \tag{1}
$$
Here $t_p=v_p(\delta^{-1}F'_p(0))$ is the valuation of the original inert derivative, taken infinite at zero. The family may include any fixed finite list of extra rotations without altering (1). In particular no common coefficient field for varying old theta reference values is needed.
* For **each fixed** nontorsion $g\in K^1$ and after any fixed finite exclusions,
$$
             \limsup_{N\to\infty}\frac{\log D_N(g)}{N\log N}
                              \ \ge\ \frac14 .                       \tag{2}
$$
There is no weighting of the denominator by the inverse of the first degree at which a prime occurs. Formula (2) uses ordinary prefix least common multiples. It also applies to the single generators of the original directed construction. We include a direct proof using derivatives in the algebraic coordinate.

## The lower bound common to every rotation

Fix an inert $p\notin S$. The integral norm-one action $\rho(g)$ in the $U$ frame has diagonal $g^n$ in additive degree $n$. The same action applies for every local norm-one unit. Write $r=p+1$, $m=m_p$, $e=m+v_p(m!)$, $\epsilon$ for the full tame averaging idempotent, and
$$
 u=(1+p\delta)/(1-p\delta),\qquad T=\rho(u)-1,\qquad
 Q(T)=T\prod_{i=1}^m (T-(u^{ri}-1)).
$$
By the cyclic tame-invariant presentation (4)–(5) of the two-type comparison, over $\mathcal O=\mathbf Z_p[\delta]$ the invariant jets, now **including** the constant, are $\mathcal O[T]/(Q)$ with generator $\epsilon U$. Evaluation at $T=0$ is the value at the origin. We have $v_p(Q'(0))=e$. Write $\epsilon C=b(T)\epsilon U$ with $b(0)=0$. In this presentation $b'(0)$ is the actual derivative up to a unit modulo $p^e$. In particular $\min(e,v_p b'(0))=\min(e,t_p)$.

On this component $\rho(g)=(1+T)^s$ for some $s\in\mathbf Z_p$, since $u$ generates the principal norm-one group. If $p^h B_g$ is integral in the $U$ frame through $N$, its invariant part is represented by some $c(T)$ with $c(0)=0$. Then
$$
                   (1-(1+T)^s)c(T)=p^h b(T)\pmod{Q(T)} .
$$
The left has zero derivative at zero. Taking derivatives modulo $Q'(0)$ forces $h\ge(e-t_p)_+$. This requires no generation assumption on $g$.

If $g$ generates the complete local norm-one group topologically, $s$ is a unit and the reduction of $g$ has order $r$. On all nontrivial tame components $1-\rho(g)$ is invertible integrally, by the triangular diagonal or the tame decomposition. On the invariant component let $h=(e-t_p)_+$. Subtract a multiple of $Q(T)$ from $p^h b(T)$ to make its derivative at zero **exactly** zero. Since $1-(1+T)^s$ is $T$ times a unit, it can now be divided out leaving an integral element of zero constant. These operations can be made in $\mathcal O[[T]]$ before passage to the distinguished quotient. This solves the entire equation integrally. In positive additive degrees the solution with zero constant is unique over the fraction field because $g$ is nontorsion. Thus the actual denominator attains this lower bound. In particular when $m=0$ there is no invariant obstruction.

## Removing every split prime

At a split $p\notin S$ suppose $g$ maps to a topological generator of $\mathbf Z_p^\times$ at one place. It does at the other too, by inversion. The unit restriction $\nu$ of the Amice measure of $C$ is integral and of mass zero, with moments
$$
       \int x^n\,d\nu=(1-\kappa q^n)\Omega^n u_n,\quad n>0,
       \qquad v_p(q)=1,\quad |\kappa|_p=|\Omega|_p=1
$$
by the [ordinary connected trace](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). Thus $\nu=(1-[g]_*)\tau$ for an integral bounded measure on the units. Indeed, in the completed group algebra on the procyclic group, the augmentation ideal is generated by $1-[g]$. On nontrivial tame characters this is a unit, and on the trivial component a formal variable times a unit. No zero of the logarithmic moment is needed.

The formal Amice series
$$
   \sum_{j\ge0}\kappa^j\int\big((1+Z)^{q^j x}-1\big)\,d\tau(x)
$$
has integral coefficients. Each fixed coefficient tends to zero in the summands since $\binom{q^j x}{i}\to0$ uniformly for fixed $i>0$. Its positive moments are exactly $\Omega^n u_n/(1-g^n)$ and the constant is zero. Changing back by the integral ordinary formal isomorphism and dividing by the integral unit $U$ shows that $D_N(g)$ is prime to $p$. Conjugating the chosen rotation changes the potential from $B_g$ to $C-B_g$, since $(1-g^{-n})^{-1}=1-(1-g^n)^{-1}$. This also verifies the simultaneous assertion at both places.

## A small finite family for all primes, including the large exterior primes

Write $A=16(N+1)^2$ here. Choose $a$ uniformly in $[1,A]$ omitting the torsion choices, of which there are at most six since $a\mapsto g_a$ is injective. A sufficient event at $p\le N+1$ is to generate the local torus topologically. At $p>N+1$ it suffices to be a unit with reduced order $>N$: all the differences $1-\rho(g_a)$ are then invertible in positive degrees through $N$. This follows at either type by the integral norm-one action in the inert case and by the ordinary formal coordinate in the split case. More directly, for $p>N+1$ every formal coordinate and the frame are integral and invertible through $N$ and $n!$ is a unit there.

Modulo a good $p$ the Cayley parametrization runs once through the norm-one group except for the identity, omitting two bad parameters at split primes. Its derivative is a unit on this set. The group has order $p-\chi_K(p)$, and above each generator all but one of the $p$ lifts modulo $p^2$ have principal logarithm of valuation one. Consequently for $p\le N+1$ the success probability is $\gg1/\log\log(4N)$ by the classical lower bound for $\varphi(l)/l$, using complete blocks of length $p^2$. The same bound holds for $N+1<p\le A$ by using generators modulo $p$ and complete blocks of length $p$ (the prime-to-$p$ order exceeds $N$). Torsion choices do not contribute to these successes. For $p>A$ the parameters are distinct modulo $p$ and at most $2+\sum_{n=1}^N n$ have bad reduction or order at most $N$, giving a success probability bounded below absolutely.

Only polynomially many primes need ever be considered. Include one fixed nontorsion choice, say $a=2$, first. For $p>N+1$ any remaining failure divides the norm of
$$
              (2+\delta)(2-\delta)\prod_{1\le n\le N}
                              ((2+\delta)^n-(2-\delta)^n).
$$
The logarithm of its absolute norm is $O(N^2)$ and it is nonzero. At every stage averaging permits a choice removing at least a constant times $1/\log\log(4N)$ of the outstanding primes. Greedy choice therefore gives the asserted size, and the proof of (1) is complete.

## A lower bound for the individual common denominators

The function $f=f_g$ is not D-finite over $\mathbf C(X)$. For a generator in the directed construction this is immediate from the [elliptic differential obstruction](../notes/2026-12-11-no-finite-rank-elliptic-differential-system-for-the-directed-ordinary-rotation-potential.md), since $X$ and $U/\sigma^{90}=x^{45}$ are elliptic. The proof there for one generator uses only a nontorsion norm-one rotation with commensurable lattice, so applies unchanged here. To spell out the dependence on the generator, multiplication by any such $g$ maps the lattice to a commensurable one, its positive powers have distinct arguments modulo the finite unit group, and an entire function invariant under this rotation is constant. The finite retraction used in that proof is invariant under **all** of $K^1$ on the sixth-root invariant part. In particular $g$ need not be supported on a single split prime. The conjugate series is $P-f$. At either complex embedding $B_g$ is entire with $|B_g(z)|\le\exp(C_g(1+|z|^2))$. Indeed writing $g=b/\bar b$ with a fixed integral $b$, we have $|1-g^n|\ge |b|^{-n}$ from the nonzero algebraic integer numerator. Apply the Gaussian derivative bound to $C$.

Consider the $k^2$ linearly independent series
$$
                 X^j\partial_X^i f,\qquad 0\le i,j<k .
$$
Independence over $\mathbf C$ is exactly the absence of a polynomial linear differential equation for arbitrary finite bounds. Take the first $k^2$ indices $l_1<\cdots<l_{k^2}$ at which the coefficient rows increase rank. Their square determinant $D$ is a nonzero element of $K$. Put $n_s=6(l_s+k)$. Each row is cleared outside $S$ by $D_{n_s}(g)$ because differentiation uses only integer falling factorials. At each omitted place an extra factor of logarithmic size $O_{S,g}(n_s)$ suffices. In fact the coefficients of $B_g$ in $z$ have valuations at least $-O_{g,p}(n+1)$ from the factorials, the ordinary Hurwitz integrality up to fixed constants and the field norm of $b^n-\bar b^n$. Substitution by the fixed inverse elliptic integral and division by the fixed analytic unit $U$ preserve positive local radius. Thus the norm of the determinant gives
$$
     0\le \sum_s \log D_{n_s}(g)+O_{S,g}\Big(\sum_s n_s\Big)
                         +\frac12\sum_{\iota:K\to\mathbf C}
                                      \log|\iota D|.                 \tag{7}
$$

Here is the required uniform complex bound. Put $A=x\sigma^2$, $Z=\sigma^6$, $H=Z'A^3-Z(A^3)'$ so $X=Z/A^3$ and $\partial_X=(A^6/H)\partial_z$. Multiply all the displayed functions after substitution by
$$
                         L_k=(UH)^{2k} A^{3k}.
$$
The results are entire and on each disk of radius $R\ge1$ their maxima at either embedding are bounded by
$$
                      \exp\big(C_g(k R^2+k\log(2k))\big).            \tag{8}
$$
For details start from $B_g/U$. After $i$ applications the derivative can be written $M_i/(UH)^{2i+1}$, with $M_0=B_g H$, and
$$
 M_{i+1}=A^6 U\big((UH)M_i'-(2i+1)(UH)' M_i\big).
$$
Expanding this recurrence gives products of $O(k)$ fixed entire factors and their derivatives, with total derivative order $O(k)$, and sum of absolute scalar coefficients at most $\exp(O(k\log(2k)))$ by the product rule. The fixed entire functions have Gaussian growth. Cauchy on the unit circle about each point bounds each derivative of order $a$ by $a!\exp(C(1+R^2))$, proving (8). The powers from $X^j$ are cleared by $A^{3k}$.

The coefficient rows at $z^{6l_s+v}$, $v={\rm ord}_0 L_k$, have determinant $\operatorname{lc}_0(L_k)^{k^2}D$, where the initial coefficient is $6^{2k}$ since $H=6z^5+\cdots$ and $A(0)=U(0)=1$. Indeed $X=z^6+\cdots$ and every lower row belongs to the span of preceding selected rows. This triangular statement also holds after either field embedding, since all the ranks are algebraic. Take $R_s=\max(1,\sqrt{l_s/k})$ in (8) for each row separately. Cauchy and Hadamard give
$$
 \log|\iota D|\le -3\sum_{l_s\ge k} l_s\log(l_s/k)
                   +O_g\Big(\sum_s l_s+k^3\log(2k)\Big).            \tag{9}
$$
The sum $\sum_s l_s\log(2+l_s)$ is $\gg k^4\log k$ since the indices are distinct. On $l_s\ge k^2/\log k$ we have $\log(l_s/k)\ge(1/2-o(1))\log l_s$. The omitted smaller indices contribute $o(\sum_s l_s\log(2+l_s))$ by their number and size. Also $\sum_s n_s\log n_s=(6+o(1))\sum_s l_s\log(2+l_s)$. It follows that the right side of (9) is at most
$$
                   -(1/4-o(1))\sum_s n_s\log n_s.
$$
Substitute in (7) and note that $\min n_s\ge6k$. This proves (2).

## What the two estimates separate

Let $G_N$ denote (1). The literal quotient $D_N(g)/G_N$ is integral for every nontorsion $g$. If only finitely many inert primes have finite whole usual primary, then $\log G_N=O(N)$ by (1), whereas every one of these quotients still has limsup at least $1/4$ after logarithmic normalization by $N\log N$. This statement survives further fixed deletions. The common divisor detects the entire usual primary because the [original comparison](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md) identifies $t_p<\infty$ exactly with its finiteness. In particular unbounded prime support of $G_N$ would give the desired conclusion for the fixed rank-two curve. The individual denominator bound does not supply that common support.
