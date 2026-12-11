# R2186 — Generating the second jet lattice by small prime rotations with subexponential loss

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-generating-the-second-jet-lattice-by-small-prime-rotations-with-subexponential-loss.md)。以下保留全部证明正文。

# Generating the second jet lattice by small prime rotations with subexponential loss

Use the [first and second lattices](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md) $\mathcal B_N\subset\mathcal M_N$ in the original degree $90$ frame on $E_1$, through additive degree $N$, and their actual vector $P$ giving $C=s_{225}=UP(X)$, $X=x^{-3}$. All jets have constant zero and only powers divisible by six in the additive variable. Retain primes outside a fixed finite exceptional set $S$ containing all primes through $13$ and the old exclusions. Allow any further fixed finite deletions. Work over $R=\mathcal O_K[1/S]$, $K=\mathbf Q(\sqrt{-3})$, extending both lattices to $R$. All annihilators below mean **least positive rational integer** annihilators, so include both places at a split prime. Write
$$
 r_p=p-\chi_K(p),\quad m_p=\lfloor N/r_p\rfloor,\quad e_p=m_p+v_p(m_p!).
$$
For each rational split prime $\ell$ take a generator $\pi_\ell$ of either prime above it, $g_\ell=\pi_\ell/\bar\pi_\ell$. Write $\rho(g)$ for dilation by $g$ on the section, that is $Uf\mapsto (Uf)(gz)$ followed by return to the same frame. Define a lattice using only the first conditions and ordinary prime rotations,
$$
 \begin{split}
 D_{\ell,N}&=\ell^{2e_\ell}\bar\pi_\ell^N(1-\rho(g_\ell)),\\
 L_N(Y)&=\sum_{\substack{\ell\le Y\\\ell\ {\rm split}}}D_{\ell,N}\mathcal M_N .
 \end{split}                                                        \tag{1}
$$
Include split directions even at deleted primes. No choice of primitive roots depending on the study prime enters (1).

**Theorem.** Let $A>5$ be fixed and $Y=(\log N)^A$. There is a positive integer $b_N$, independent of the vector to be tested, such that for every sufficiently large $N$
$$
         b_N\mathcal B_N\ \subset\ L_N(Y)\ \subset\ \mathcal B_N,\qquad
       \log b_N\ \ll_{A,\epsilon}\
                 \frac{N}{(\log N)^{A-5-\epsilon}}                   \tag{2}
$$
for every $\epsilon>0$. The bound is on the exponent of the entire missing quotient, including the primes larger than $N+1$. At the two complex embeddings, simultaneously in every Euclidean norm diagonal in the additive degrees,
$$
            \log\|D_{\ell,N}\|\le (A/2)N\log\log N+O(N)
            \qquad(\ell\le Y).                                      \tag{3}
$$
In addition, if $Y=N^\lambda$ for fixed $0<\lambda<1$, then (2) holds with $\log b_N\ll_\lambda N^{1-\lambda}\log N$, and (3) with $(\lambda/2)N\log N+O(N)$.

The [two-rotation inverse formulas](../notes/2026-12-11-two-rational-rotations-for-the-whole-factorial-defect-and-the-exact-second-inverse-on-the-ordinary-disk.md) choose directions by congruences that may involve very large integers. The operation in (1) is a sum of direct images. Different prime directions can generate different parts of a single local group.

## The exact local image and the cost of a missing direction

Write $T_p$ for the compact norm-one unit group of $K\otimes\mathbf Q_p$, identified with $\mathbf Z_p^\times$ in the split case by one projection. Its order modulo $p$ is $r_p$. It is the product of its tame group and one principal copy of $\mathbf Z_p$. The action of $T_p$ preserves the first lattice. For any topological generator $u$ we have, locally at $p$,
$$
                    (1-\rho(u))\mathcal M_N=\mathcal B_N .           \tag{4}
$$
At an inert prime this follows on the nontrivial tame components by the unit diagonal. On the tame invariant component including the constant, the integral cyclic description is $\mathcal O_{K,p}[T]/(Q)$ for $T$ the difference of a principal generator and $1$, with $Q=T\prod_{i=1}^{m_p}(T-\alpha_i)$ and $v_p(Q'(0))=e_p$. The zero-constant submodule is $(T)$, and imposing the derivative condition modulo $Q'(0)$ gives $(T^2)$, exactly the image in (4).

At a split prime the first lattice in the physical Euler moment coordinates is the image of mass-zero integral measures on the units, projected to sixth powers, through the given window. A mass-zero measure is a difference $1-[u]$ of an integral measure, by the augmentation ideal of the procyclic group. To represent a jet of the second lattice we can take the mass-zero measure to have logarithmic moment **exactly** zero. Indeed the moment on measures annihilating the window ranges over $p^{e_p}$ times the integer ring, by the optimal logarithm interpolation and the annihilator calculation in the two-type lattice proof. Then the measure being differenced has mass zero, since the normalized logarithm of $u^{p-1}$ is a unit. Conversely such differences have zero logarithmic moment. This proves (4) after the ordinary unramified scalar extension, hence by descent. Both arguments work for the whole finite window, without assuming compatibility of any selected representatives at successive degrees.

Every integral rotation difference maps $\mathcal M_N$ into $\mathcal B_N$ by (4) and continuity. At $p=\ell$ in (1) the factors $\bar\pi_\ell^N(1-g_\ell^n)$ are integral for $0<n\le N$ in both embeddings. Multiplication by these factors in the Euler moment coordinates yields an integral tuple. Any integral tuple of the allowed positive moments, with zeroth moment zero, becomes an element of $\mathcal M_N$ after multiplication by $\ell^{e_\ell}$. For example order the interpolation nodes on the units by repeating the tame roots in full blocks multiplied by successive powers of $1+\ell$. The product of earlier differences at the node of index $i$ starting at zero has valuation $\lfloor i/r_\ell\rfloor+v_\ell(\lfloor i/r_\ell\rfloor!)$, and the associated normalized products are integral on the units by counting the residue classes at each depth. Thus the coefficients of all integral polynomial tests have denominator at most $\ell^{e_\ell}$. The tuple is extended by zeros off multiples of six. One more $\ell^{e_\ell}$ puts the jet in $\mathcal B_N$, proving the right inclusion of (2). The absolute value of the scalar in (1) is $\ell^{N/2+2e_\ell}$, and $e_\ell\log\ell=O(N)$ uniformly, giving (3).

Let $G_p$ be the closed subgroup of $T_p$ generated by $\mu_6$ and the $g_\ell$ in (1) with $\ell\ne p$, and let $d_p$ be the order of its reduction. The local image in (1) contains $(1-\rho(v))\mathcal M_N$ for every $v\in G_p$, since $\mu_6$ acts trivially, all the other retained scalars for $\ell\ne p$ are units and
$$
           1-\rho(uv)=(1-\rho(u))+\rho(u)(1-\rho(v)).
$$
If $G_p=T_p$ this gives equality by (4). If $d_p>N$ a generator of the reduced subgroup gives a unit triangular diagonal in every positive degree and equality also holds. Finally suppose the principal projection of $G_p$ is full. We can choose $v$ generating both the tame image and the principal group, by coprimality. In additive degrees the determinant valuation on the first lattice is then
$$
           \sum_{\substack{1\le n\le N\\6\mid n,\ d_p\mid n}}(1+v_p(n))
             =\lfloor N/d_p\rfloor+v_p(\lfloor N/d_p\rfloor!)
             \le 2N/d_p.                                             \tag{5}
$$
Here $6\mid d_p$. Since the operator is integral on that lattice its determinant annihilates its cokernel. This elementary estimate, used only at sparse exceptional primes, requires no control of a chosen generator's individual Wieferich primes.

## Small split factors and separation of reductions

For $z\in\mathcal O_K$ write $|z|^2=N_K(z)$. A primitive direction will be represented by $z$ with $(z,\bar z)=1$ as ideals. Two such representatives of the same rational line differ by a sign. If $z$ has only split factors of norm at most $Y$, coprime to $p$, then $z/\bar z$ lies in $G_p$, since the class number is one. Two different directions of norms at most $x$ have distinct reductions of their ratios modulo $p^j$ whenever $2x<p^j$. In fact $z\bar w-\bar z w$ is then nonzero of absolute value at most $2x$, whereas any nonzero element of $p^j\mathcal O_K$ has absolute value at least $p^j$.

We give the elementary counting estimates used below. If $x$ is a fixed positive power of $Q$ times a fixed positive constant, and $Y\ge c(\log Q)^A$, one can select at least
$$
                         x^{1-1/A-o(1)}                              \tag{6}
$$
distinct primitive directions with norm at most $x$, all split factors of norm below $Q$ and at most $Y$. Take one generator above each split prime up to $y=c'(\log Q)^A$ with $c'$ sufficiently small, and form squarefree products of $k=\lfloor\log x/\log y\rfloor$ different generators. There are $\gg y/\log y$ available by the prime number theorem in progression $1\bmod3$. The binomial coefficient for this choice has logarithm at least $k(\log(y/\log y)-\log k-O(1))$, proving (6). Unique factorization of ideals prevents duplication of directions.

When $Y\ge Q^\eta$ for any fixed $\eta>0$, the lower bound can be improved to $\gg_\eta x$ (constants also depend on the given power of $Q$). Here are details to keep the linear order. Fix small $0<\zeta<1$ with $x^\zeta<\min(Q,Y)$ for large $Q$. Choose a fixed $k$ and interval $0<a<b<\zeta$ with
$$
                       1-\zeta<ka<kb<1.
$$
Take products of $k$ distinct chosen split primes between $x^a$ and $x^b$, again with one orientation. For each such product of rational norms $h$, multiply the chosen generators by arbitrary primitive elements of norm at most $x/h$ coprime to $3h$. There are $\gg x/h$ such elements uniformly. Indeed primitive integer pairs in a fixed norm ellipse with the fixed congruence exclusion at $3$ have positive density by Möbius inversion, with error $O(\sqrt{x/h}\log(2x/h))$. Coprimality of the two coefficients and removal of the ramified prime give $(z,\bar z)=1$. The multiples of each prime ideal over $\ell\mid h$ in this ellipse number $O(x/(h\ell)+\sqrt{x/(h\ell)}+1)$ by scaling the lattice. Removing them still leaves the asserted lower bound, since $x/h\ge x^{1-kb}$ and $\ell\ge x^a$. All remaining factors are small since $x/h<x^\zeta$. A final product has at most $1/a$ prime factors of the designated size, so multiplicity is bounded. The sum of $1/h$ is bounded below by a positive constant by partial summation of the progression prime number theorem on this fixed power interval, proving the claim.

First, for $p\le c_0Y$ and small enough absolute $c_0$, the whole tame group is present. The map $z\mapsto z/\bar z$ modulo $p$ on units is onto with kernel the rational units, by the elementary cyclic or split description. For each such projective line the inverse image lattice in $\mathcal O_K$ has index $p$. A nonzero element of norm $O(p)$ exists by the planar lattice bound, and is nonzero modulo $p$ for large $p$. Its ratio gives the required direction. Inert rational factors cancel and the ramified factor contributes a sixth root of unity. This also works for the finitely many small primes once $N$ is large, by fixed lifts.

For $p>N^2$ apply (6) with $Q=N$ and $x=N^{3/2}$, which gives more than $N$ directions distinct modulo $p$. Hence $d_p>N$. Now suppose $p\le N^2$. Then $Y\gg(\log p)^A$ in the logarithmic case and $Y\ge p^{\lambda/2}$ in the power case. For all sufficiently large such $p$ take $Q=p$ and $x=p^2/4$ in (6). We obtain more than $p+1$ directions distinct modulo $p^2$. This proves fullness of the principal projection, since the tame subgroup has at most $p+1$ elements and any nonzero first principal digit generates the principal group. The finitely many small $p$ follow by fixed lifts modulo $p^2$ and factorization. With $x=p/4$ instead we have uniformly
$$
 d_p\ge p^{1-1/A-o(1)}\quad\text{or}\quad d_p\gg_\lambda p,            \tag{7}
$$
respectively, where the small error tends to zero as $p$ grows. In particular failures at exterior primes are confined to $p\le N^{A/(A-1)+o(1)}$ or $p\ll_\lambda N$, respectively.

## Counting exceptional tame images

For $Q\le p<2Q$, $p\le N^2$, call $p$ exceptional if $d_p<r_p$. Choose one nontrivial character of the residual torus trivial on the image and pull it back to $(\mathcal O_K/p)^\times$ by $z\mapsto z/\bar z$. Denote by $\chi_p$ its extension by zero on nonunits. This is a nontrivial character, of mean zero. At split primes it is the product of a nontrivial character and its inverse. In either case its normalized additive Fourier coefficients have squared norm at most one by Parseval and the coefficient at the zero frequency vanishes.

In a fixed integral basis use one representative from each of the small-factor directions with $x=Q^4$ above, using factors strictly below $Q$. They give a set $\mathcal D$ of $M$ lattice points in a box of side $O(Q^2)$. Every point satisfies $\chi_p(z)=1$ for every exceptional prime in this interval. With $e(t)=\exp(2\pi i t)$ put $V(t)=\sum_{z\in\mathcal D}e(z\cdot t)$. Fourier expansion and Cauchy give
$$
 M^2\le\sum_{a\in(\mathbf Z/p)^2\setminus\{0\}} |V(a/p)|^2.
$$
All these nonzero frequencies, over all the primes in the interval, are distinct and separated on the two-torus in the maximum metric by at least $1/(4Q^2)$. Thus the sum over the exceptional primes of the right side is $O(Q^4 M)$. For a direct proof, majorize the indicator of the coefficient box by a constant times a product of squared sinc functions in $z_i/(C Q^2)$, with $C$ large enough for both the majorization and Fourier support in the open separation box. Poisson summation makes all off-diagonal terms vanish in the dual quadratic form and bounds each diagonal by $O(Q^4)$. Finite-dimensional duality gives the asserted estimate for $V$.

Consequently the number of exceptional primes in that interval is
$$
              O(Q^4/M)\ \le\ Q^{4/A+o(1)}
                   \quad\text{or}\quad O_\lambda(1),                 \tag{8}
$$
respectively. The estimates are uniform in the relevant intervals as $Q$ grows. The lower bounds on $Y$ used in (6) and its linear variant hold there with fixed constants.

## Annihilation and the original obstruction

Take the product of $p$ to the integer exponent in (5) over exceptional retained primes $p\le N^2$ with $d_p\le N$. This is one choice of $b_N$ and uses no values of the physical derivative. All local inclusions were proved above, so they give (2) by localization. For the size, sum dyadically starting at a constant times $Y$. By (5), (7) and (8) the contribution of one interval to $\log b_N$ is at most
$$
       N Q^{-1+5/A+o(1)}\quad\text{or}\quad O_\lambda(N\log Q/Q).
$$
Both series are dominated by the corresponding initial bound with arbitrarily small exponent slack in the first case. This proves the two estimates.

Write $J_N(Y)$ for the annihilator of $P$ in $\mathcal M_N/L_N(Y)$ and use $t_p$ of the two-rotation formulas. Then
$$
 G_N=\prod_{p\notin S}p^{(e_p-t_p)_+}
       \ \mid\ J_N(Y)\ \mid\ b_N G_N .
$$
In particular for every fixed deletion one obtains an **actual limit**, allowing infinity,
$$
 \lim_{N\to\infty}\frac{\log J_N((\log N)^A)}{N}
   =\sum_{\substack{p\notin S\\\#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty}}
             \frac{p\log p}{(p-1)(p-\chi_K(p))}.                    \tag{9}
$$
Indeed the displayed summands dominate the normalized prime contributions to $\log G_N$ and are their individual limits. Use finite partial sums for the lower bound, and domination when the sum is finite. Consequently the target for this curve is equivalent to a positive limsup in (9) after **every** further finite deletion. The number of allowed directions grows only as a power of $\log N$, and the other primes in their integral image calculation contribute sublinearly even when taken all together. A lower bound for the minimum multiplier of the physical vector in this sum of images is still required.
