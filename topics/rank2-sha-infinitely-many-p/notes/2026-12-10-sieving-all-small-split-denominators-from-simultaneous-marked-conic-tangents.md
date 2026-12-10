# Sieving all small split denominators from simultaneous marked conic tangents

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal R=\mathcal O_K+j\mathcal O_K$, $j^2=-1$, and $H=\mathcal R^\times$ of order twelve. Take the old level $180$ and the actual integer-valued function $w$ of the ordered sections $s_{225}$ and $a_{22500}/a_{22500}(0)$ in [the simultaneous conic point, (1)–(4)](2026-12-10-simultaneous-local-tangents-of-one-global-marked-conic-point-and-the-split-place-height-bound.md). Write $N=\prod_{p\in P}p^{h_p}>1$ for a product of powers of the retained good inert study primes, $h_p\ge1$. Take the fixed auxiliary prime $u=11$ outside $P$. The notation $\mathcal V_N$ means the left $H$-orbits of primitive norm-$N^2$ integral quaternions for these study primes. With
$$
 Q=\begin{pmatrix}\alpha&-\bar\beta\\ \beta&\bar\alpha\end{pmatrix},
 \qquad x_Q=\frac{\alpha\beta}{\bar\alpha\bar\beta},
$$
the cited result identifies $\Omega_N=\prod_{[Q]\in\mathcal V_N}x_Q^{w(Q/N)}$ in $K^\times$. The point $x_Q$ evaluates the marked generalized Jacobian divisor $[1]+[-1]-[Q^{-1}0]-[Q^{-1}\infty]$ on the fixed conic with modulus $\{0,\infty\}$.

For all sufficiently large real $Y$, one can move the two conic points in each term by a rational quaternion rotation, using a single finite list depending only on $Y$. The resulting point $\Omega_{N,Y}$ has these properties:
$$
 \begin{split}
 \Omega_{N,Y}&\equiv\Omega_N\pmod {p^{2h_p}\mathcal O_{K,p}}
                  &&(p\in P),\\
 v_{\mathfrak l}(\Omega_{N,Y})&=0
                  &&(\ell\le Y,\ \mathfrak l\mid\ell).
 \end{split}                                                     \tag{1}
$$
The equality of valuations at the split places holds already for every individual factor. The fixed modulus points $0,\infty$, the reference $[1]+[-1]$, the old letter, and every primitive right study kernel are retained. The rotations use only powers of $11$ in their rational denominators. The resulting sum uses the original old weights and agrees at every indicated study level. At eleven the rotation may leave the integral Hecke sphere, so this constructs a different global point.

All remaining prime-ideal valuations of the norm-one product occur at split rational primes in
$$
                   Y<\ell\le 121\,N^2Y^{16}.                      \tag{2}
$$
In each individual factor their positive part, counted with multiplicity over the prime ideals of $K$, has at most $32+4\log N/\log Y+O(1/\log Y)$ factors. The exponents $w(Q/N)$ are applied after this per-factor bound. In particular $Y=N$ gives a bound independent of the number of study primes and of their exponents for the number of prime factors in each original summand after the move.

## A sphere at eleven and two ordered flags

Put $b=\lceil8\log Y/\log u\rceil$ and use the primitive integral norm-$u^{2b}$ sphere modulo left $H$. There are $X=(u+1)u^{2b-1}$ vertices. A representative $R$ gives the norm-one rotation $u^{-b}R$. Use the old subset where $u^{-b}R\bmod 180$ belongs to $H$. On each such orbit there is exactly one representative for which $u^{-b}R=1\bmod180$, since the twelve units reduce distinctly. This supplies the prospective list of rotations. Every member is integral and invertible at every study prime.

Fix any source $Q$ and a split rational prime $\ell$. The two columns of $Q$ give distinct projective lines at $\ell$, since $\ell\nmid N$. At one place over $\ell$ use the matrix model in the display above. After left rotation the four conditions of divisibility of $\alpha,\beta,\bar\alpha,\bar\beta$ at that place are exactly the condition that at least one of the two new column lines meets one of the two coordinate axes. This condition is independent of the left-unit representative, because $H$ permutes the two axes. Among the $L_\ell=\ell(\ell+1)$ ordered pairs of distinct lines in $\mathbf P^1(\mathbf F_\ell)$ exactly $(\ell-1)(\ell-2)$ avoid the axes. Thus the local density of the undesired event is
$$
             g(\ell)=\frac{4\ell-2}{\ell(\ell+1)}.                  \tag{3}
$$
This argument applies to both places over $\ell$ at once. The old level is supported at $2,3,5$, none of which split in $K$.

Let $d$ be squarefree with all prime factors split. Count sphere vertices satisfying the old condition and the undesired event at every $\ell\mid d$, writing this count as $A_d(Q)$. We claim that with a fixed $\kappa>0$ and $g(d)=\prod_{\ell\mid d}g(\ell)$,
$$
   A_d(Q)=\kappa X g(d)+
         O_{\rm old}\!\left((2b+1)u^b
                        \prod_{\ell\mid d}\sqrt{4\ell-2}\right).     \tag{4}
$$
Both constants are independent of $Q,N,b,d$. Here and below the count for $d=1$ includes the old condition.

For the proof add the ordered pair of distinct flags at every $\ell\mid d$ to the level-$180$ definite quaternionic set. Its model is $H\backslash(G\times\prod_{\ell\mid d}\mathcal Y_\ell)$ with $G=(\mathcal R/180)^\times$ and $|\mathcal Y_\ell|=L_\ell$. This follows from the same class-number-one parametrization as the single-flag argument in the cited result. Locally the stabilizer reduces to the diagonal group in $\mathrm{GL}_2(\mathbf F_\ell)$ and has all units as determinants. The norm quotient therefore has exactly the same norm characters as at the fixed old level. The conditional distribution on the norm-one old fiber is uniform, and the flags are uniform and independent there. The mass of the specified old coset in this fiber is a fixed $\kappa>0$. Projecting the test onto the norm characters at the starting point consequently gives $\kappa g(d)$. Every normalized norm-$u^{2b}$ sphere element has norm one.

The remaining definite space is cuspidal. Jacquet–Langlands transfer and the weight-two Ramanujan bound at the unramified prime $u$ bound the norm of the unnormalized primitive sphere on it by $u^b(2b+1+(2b-1)/u)$. This is the complete radius-$2b$ Satake sum with the lower same-parity sum subtracted, as in the cited proof of (6). The $L^2$ norm of the test is $O_{\rm old}(\sqrt{g(d)})$. Point evaluation at the prescribed source flags costs $O_{\rm old}(\prod_{\ell\mid d}\sqrt{L_\ell})$, since the action is free on the old factor. Combining these estimates gives (4). In particular the estimate is uniform in the initial ordered flags of $Q$.

## Cost of removing every split prime up to the cutoff

Apply a lower-bound sieve to the multiset of positive integers $\mathrm N_{K/\mathbf Q}(\alpha'\beta')$ formed with the integral quaternions $RQ$, where $R$ runs through the selected old orbits and $\alpha',\beta'$ are the entries of the first column. They are nonzero: at a prime $p\mid N$ the quaternion $RQ$ remains primitive with determinant divisible by $p$, and inertness then forces both entries to be units. For split $\ell$ the divisibility data of this multiset are exactly (3)–(4). The divisibility test is unchanged on replacing an old representative by a left unit.

The split-prime Mertens theorem in the fixed residue class $1\bmod3$ yields
$$
  \prod_{\substack{w\le\ell<z\\ \ell\ {\rm split}}}(1-g(\ell))^{-1}
  \le \left(\frac{\log z}{\log w}\right)^2
                    (1+O(1/\log w)),\qquad
  \prod_{\substack{\ell\le Y\\ \ell\ {\rm split}}}(1-g(\ell))
                        \asymp(\log Y)^{-2}.
$$
Indeed $g(\ell)=4/\ell+O(\ell^{-2})$. The sieve has dimension two. Use the Diamond–Halberstam lower bound, Theorem 9.1 and Table 17.1 of [A Higher-Dimensional Sieve Method](https://doi.org/10.1017/CBO9780511542909), at $D=Y^5$. Its lower function is positive at $\log D/\log Y=5$; the dimension-two limit is below $4.27$, also tabulated by [Franze, Table 1](https://arxiv.org/pdf/1012.3809#page=2). Taking a cutoff inclusive of a possible prime $Y$ gives the same bound, for instance by replacing the sieving limit by $Y+1/2$ for integral $Y$ and retaining $\log D/\log(Y+1)>4.27$ for large $Y$.

The sum of the absolute remainders, including the fixed divisor weights in that theorem, is bounded for each $\epsilon>0$ by
$$
  O_{{\rm old},\epsilon}\big((2b+1)u^bD^{3/2+\epsilon}\big).
$$
This follows directly from $\prod_{\ell\mid d}\sqrt{4\ell-2}\le2^{\omega(d)}\sqrt d$ and $C^{\omega(d)}\ll_{\epsilon,C}d^\epsilon$ for each fixed $C$. Since $Y^8\le u^b<11Y^8$, this is $o(X/(\log Y)^2)$ upon taking $\epsilon<1/10$. The sieve therefore counts $\gg_{\rm old}X/(\log Y)^2$ choices of $R$ removing *all* split prime factors up to $Y$, for every source $Q$. In particular the pool of all fixed old rotations works simultaneously for all $N$ under consideration. A row may use a different member of that same pool from another row.

## Keeping the twelve lifts and the arithmetic scale

For a deterministic choice, fix a complex embedding of $K$ and an order on the finite lists of integral quaternions in their integral coordinates. In each left-$H$ source orbit take $Q_*$ with $\mathrm N\alpha<\mathrm N\beta$ and $\arg\alpha$ in a fixed half-open sector of angle $\pi/3$. The two norms cannot agree because their sum $N^2$ is odd. The antidiagonal unit interchanges them, and the six diagonal units give the unique sector representative. Take the first permissible rotation $V_{Q_*}=u^{-b}R$ in the list. If $Q=hQ_*$ use $V_Q=hV_{Q_*}h^{-1}$, so that $V_QQ=h V_{Q_*}Q_*$. The conjugated rotation is still integral away from $11$ and has old reduction one. The product over all twelve physical lifts is exactly the twelfth power of the orbit product. Define
$$
       \Omega_{N,Y}=\prod_{[Q]\in\mathcal V_N}
                        x_{V_QQ}^{\,w(V_QQ/N)}
                    \in K^\times .
$$
The old weight equals $w(Q/N)$ term by term. The rational rotation changes both moving points by the indicated quaternion action, so the value really is the generalized Jacobian evaluation $x_{V_QQ}$. At $p\mid N$ the invertible left factor preserves the full right kernel modulo $p^{2h_p}$. By inertness the first-column coordinates remain units there. In the original kernel chart $\theta=-\beta/\bar\alpha$, the angular value equals $\theta/\bar\theta$ modulo $p^{2h_p}$. This proves the first assertion of (1) including all original multiplicities. At the split places the second assertion follows from the selected local units and at nonsplit places it follows from the norm-one condition.

In particular, with $c_{p,h}=(-p)^h(1+1/p)$, $C_N=\prod_{p\mid N}c_{p,h_p}$ and the original scalar $L(p)=-4D_*\log_p(g_p)F'_p(0)/\delta$, the moved product satisfies
$$
         \log_p\Omega_{N,Y}\equiv C_N L(p)\pmod {p^{2h_p}}
                      \quad(p\mid N).
$$
It lies in $1+p\mathcal O_{K,p}$. The possible cross-costs $v_p(q+1)$ on dividing by $C_N$ are exactly as in the original simultaneous formula. No fractional power occurs in the construction.

For the height bound clear the single rational denominator $u^b$ in each moving quaternion. Then $\mathrm N\alpha'+\mathrm N\beta'=u^{2b}N^2$, giving (2). Every split rational prime in the two field norms exceeds $Y$, and their product is at most $u^{4b}N^4/4$. Taking logarithms gives the stated bound for their total multiplicity. The positive divisor of $x_{V_QQ}$ is bounded termwise by the norm of $\alpha'\beta'$; cancellation can only decrease it. The absolute logarithmic height therefore satisfies
$$
 h(\Omega_{N,Y})\le
 \|w\|_\infty N^2\prod_{p\mid N}(1+1/p)
                  \log(u^{2b}N^2/2).                                \tag{5}
$$
For $Y$ a fixed power of $N$, removing all small split valuations keeps (5) of order $O(\|w\|_\infty|\mathcal V_N|\log N)$. Under the infinite-primary alternative at a subset of the study primes, the integral numerator difference of this point in lowest terms incurs at least $2\sum_{\rm bad}h_p\log p$ in divisibility, whenever a retained witness ensures that the difference is nonzero. Formula (5) includes the cost at the remaining split primes and is larger than that divisibility scale. The restriction to a bounded number of large prime factors in each summand gives no fixed finite support for their combined product and no infinitude theorem for the original derivative.
