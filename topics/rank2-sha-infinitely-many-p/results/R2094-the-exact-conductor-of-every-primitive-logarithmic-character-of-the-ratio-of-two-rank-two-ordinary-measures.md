# R2094 — The exact conductor of every primitive logarithmic character of the ratio of two rank-two ordinary measures

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-conductor-of-every-primitive-logarithmic-character-of-the-ratio-of-two-rank-two-ordinary-measures.md)。以下保留全部证明正文。

# The exact conductor of every primitive logarithmic character of the ratio of two rank-two ordinary measures

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $\lambda=2+\delta$. Use the physical ordinary place $\mathfrak p=(\pi)$ and the opposite place $(V)=(\bar\pi)$ on the split ray of [the two original mass rows](../notes/2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md), including the ray fixing the old divisors. Take $p>8$ outside the fixed old exceptions. The curves are $E_{225}$ and $E_{-200}$, with their common degree-360 sections $s_A,s_B$ on $E_1$. At each primitive label $c$ of level $p^k$, their unit masses satisfy
$$
 b^A_{k,c}/b^B_{k,c}=U([c]P_k),\qquad U=s_A/s_B,\qquad U(O)=1.
$$
Here $P_k$ is the actual opposite-axis point $Q_{k,1}$, of exact $V^k$-order, and $G_k=(\mathcal O_K/(V^k))^\times$ acts with this orientation. The two lists of multipliers in the unnormalized sigma ratio are
$$
 I=(4\delta,10,2\lambda,2\bar\lambda),\qquad
 J=(\delta,5\delta,3\lambda,3\bar\lambda),\qquad
 \rho_0=\prod_{a\in I}a/\prod_{b\in J}b=-32\delta/27.
$$
There is also a single fixed integer tame weight which works already at the first wild layer for every sufficiently large study prime. Let $\omega_V$ be the Teichmüller lift for reduction at $(V)$, with its character values embedded compatibly, and let $\chi_w$ be any primitive wild character at any $k\ge2$. Then
$
 M(\omega_V^6\chi_w)\equiv \sum_{a\in I}a^6-\sum_{b\in J}b^6
                  =1501500\pmod{\mathfrak m_{\mathbf C_p}}.             \tag{0}
$
The reduction on the right uses the $V$-embedding of the fixed multipliers. Every wild character value reduces to one. The sixth-power sum is the same integer that gives the sixth Taylor coefficient $7150$ of the original $U$ in the Néron frame (it equals $210\cdot7150$). Moreover $\omega_V^6$ is trivial on $\mu_6$. Consequently outside the fixed divisors of $1501500$ the multiplier is a unit at this embedding and (1) gives a nonzero physical logarithmic resolvent for every one of these characters, at all depths without (3). This statement concerns characteristic-zero nonvanishing of the logarithmic resolvent. No uniform unit valuation for the resolvent itself is required. The integer weight six is fixed although the order of its Teichmüller character can grow with $p$.

The physical logarithm uses one embedding taking $K$ to the $\mathfrak p$-completion. For $k\ge2$ and every character $\chi$ of exact ray conductor $(V^k)$ trivial on $\mu_6$, write $\chi=\eta\chi_w$ with tame part $\eta$ and wild part of order $p^{k-1}$. Then
$$
 \sum_{c\in G_k}\chi(c)^{-1}\log_{\mathfrak p} U([c]P_k)\ne0
 \quad\Longleftrightarrow\quad
 M(\chi):=\sum_{a\in I}\chi(a)-\sum_{b\in J}\chi(b)\ne0.                 \tag{1}
$$
Thus each individual primitive character is decided by eight fixed elements of $K$. For $\eta=1$ the last possible vanishing level is the explicit integer
$$
 k_0(p)=\max_{\sigma\in S_4}\min_{1\le i\le4}
 v_V\!\left(I_i^{p-1}-J_{\sigma(i)}^{p-1}\right).
                                                                         \tag{2}
$$
It is normalized by $v_V(p)=1$. The primitive pure wild logarithms vanish exactly when $2\le k\le k_0(p)$. In particular
$$
 k_0(p)\le v_V(\rho_0^{p-1}-1).
$$
Every allowed tame part has a nonzero primitive logarithm for every
$$
 k>\max_{\substack{a,b\in I\cup J\\a\ne b}}v_V(a^{p-1}-b^{p-1})
 \ \le\ \frac{\log 4+(p-1)\log 100}{\log p}.                           \tag{3}
$$
The second inequality bounds the maximum, independently of the split study prime. The trivial character of the whole level has the exact value
$$
 \frac1{\varphi(p^k)}\sum_{c\in G_k}\log_{\mathfrak p}U([c]P_k)
             =-\log_{\mathfrak p}\rho_0\ne0.                            \tag{4}
$$

## From the actual section to both logarithms

By the unit-rotation symmetry of the sigma quotient, $U$ is $\mu_6$-invariant. The labeled values belong to the original division field, and the CM action over $K$ realizes every multiplication by $c\in G_k$ on this orbit, as in the cited two-measure construction. At primes away from $p$, every ratio $U([a]P_k)/U([b]P_k)$ is a unit. To see this even at old bad places, make a finite extension giving $E_1$ good reduction and defining the old marks. This is possible since $j=0$. The divisors of $U$ have fixed old torsion support, with coefficient zero at $O$. The prime-to-residue-characteristic point of exact $p^k$-order reduces with that same order. For $p$ outside the primes in the orders of the old marks it misses all their reductions. The smooth elliptic special fiber is irreducible, so the vertical valuation is common to all the points and cancels. At places over $p$ the model and divisor are good. At $(V)$ the points reduce to $O$, where $U$ is a unit, and at $(\pi)$ they have their full order after reduction. The same arguments hold above these places after finite extension. In particular all the quotients just considered are global units, and the individual $U([c]P_k)$ are physical $p$-units.

At the complex embedding let $g(z)=-\log|\widehat\sigma(z)|$, using the reduced sigma metric on the equianharmonic torus. This is a Green function up to a constant. The lists have the same length and the same sum of norms, so the Gaussian corrections and constant terms cancel in the nontrivial character sum. Reindexing $c\mapsto ac$ gives
$$
 \sum_{c\in G_k}\chi(c)^{-1}\log|U([c]P_k)|
 =-M(\chi)\sum_{c\in G_k}\chi(c)^{-1}g([c]P_k).                      \tag{5}
$$
The second factor is nonzero. Here are details of the primitive calculation. Write the lattice as a complex multiple of $\mathcal O_K$ and represent $P_k$ by a primitive generator divided by $V^k$. The nonconstant Fourier coefficient of $g$ at a dual lattice element $w$ is a common nonzero constant times $|w|^{-2}$, by applying the Laplacian to $g$. First use $|w|^{-2s}$ for real $s>1$ and pass to $s=1$ by the heat-kernel representation of these Green sums. Near heat time zero the finite combination at the indicated nonzero points has exponential decay after removing the common mean, or equivalently its constant term cancels under the nontrivial character. At large time the zero mode has been removed. Mellin continuation therefore gives exactly the value in (5). Under the angular pairing on $\mathcal O_K$, the additive characters of $\mathcal O_K/(V^k)$ coming from $w$ have label equal to a fixed primitive unit times $w$ or $\bar w$ in an ideal identification of the dual lattice. This follows from the trace-dual lattice $\mathfrak d^{-1}$ and cancellation of its generator in the pairing. Nonprimitive labels have Gauss sum zero, by primitivity of $\chi$. All primitive labels give one nonzero Gauss sum multiplied by the character of that label, up to inversion if the dual labeling is reversed. The remaining series is a nonzero common constant times the Hecke $L$-series of the corresponding primitive nontrivial finite character (or its conjugate or inverse) at $s$. Indeed the norm is $|w|^2$ up to a fixed scale, ideal generators are counted six times, the class number is one and $\chi|_{\mu_6}=1$. The classical nonvanishing at $s=1$ also follows by factoring the Dedekind zeta function of the ray class field and comparing its simple pole with that of $\zeta_K$. All other nontrivial abelian factors are holomorphic at one.

Put $u_c=U([c]P_k)$ and consider $y_\chi=\sum_c\chi(c)^{-1}[u_c]$ in the group of algebraic numbers under multiplication tensored with $\overline{\mathbf Q}$. Since $\chi\ne1$, the same vector is $\sum_c\chi(c)^{-1}[u_c/u_1]$ and belongs to global units tensored with $\overline{\mathbf Q}$. Its archimedean logarithms at the embeddings over the chosen embedding of $K$ are scalar multiples of (5), by Galois permutation. Complex conjugating an embedding does not change an absolute value, and this accounts for all the other archimedean places. Dirichlet's unit theorem makes the full archimedean logarithm map injective after scalar extension to $\mathbf C$ on the unit lattice. It follows that $y_\chi=0$ precisely when $M(\chi)=0$. On any fixed finite-rank group of algebraic $p$-units, a rational linear relation between physical $p$-adic logarithms gives a product that is a root of unity. Brumer's $p$-adic linear independence theorem consequently makes the physical logarithm injective on that group modulo torsion after scalar extension to $\overline{\mathbf Q}$. This proves (1), including the vanishing direction at the specified embedding. Reference: A. Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967), 121–124, [publisher](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784).

## The exact conductor test

Write the wild values as powers of a primitive $p^{k-1}$th root. Two exponents coincide exactly when $a^{p-1}\equiv b^{p-1}\pmod{V^k}$, since $p-1$ acts invertibly on the principal units and the wild character is faithful there modulo $V^k$. Reduce $M(\chi)$ to a polynomial of degree below $p^{k-1}$ in that primitive root, with coefficients in $\mathbf Q(\mu_{p-1})$. Its coefficient for each principal-unit class is the sum of the corresponding $\eta(a)$ on $I$ minus the sum on $J$. Since the two cyclotomic fields have coprime conductors, the minimal polynomial is $\Phi_{p^{k-1}}$. A nonzero multiple of that polynomial of degree below $p^{k-1}$ has at least $p$ nonzero coefficients: its quotient has degree below $p^{k-2}$, and each of its nonzero coefficients repeats in $p$ distinct indices. There are only eight input terms. Thus vanishing requires every class coefficient to vanish and this condition suffices. This is also an exact test at every depth for every tame part. With $\eta=1$ it says that the two multisets agree, equivalently (2). Multiplying the four matched congruences proves the bound using $\rho_0$.

The eight elements have pairwise non-torsion ratios. Their norms are $48,100,28,28$ and $3,75,63,63$, and within either equal-norm pair $\lambda/\bar\lambda$ has nontrivial divisor. Thus each difference in (3) is a nonzero algebraic integer with absolute norm at most $4\cdot100^{p-1}$. This proves (3). Finally the full kernel norm of the unnormalized $\rho=\rho_0U$ equals $\rho_0$ at $O$ by the original distribution formula. Divide the product for the full kernel of $V^k$ by that for $V^{k-1}$ and restore the normalizations. The primitive product is exactly $\rho_0^{-\varphi(p^k)}$, proving (4).

## Precision at the two usual Selmer tests

For either actual mass row write $m^i_{k,c}=\int_{c+p^k\mathbf Z_p}x\,d\mu_i(x)/b^i_{k,c}$. Use the integral normalization of the cited ordinary construction, under which primitive masses are units. On a unit cell $m^i_{k,c}\equiv c\pmod{p^k}$. The first Taylor term of $\log x$ about $m^i_{k,c}$ integrates to zero by definition. Every term of order $n\ge2$ is integral to precision $nk-v_p(n)\ge2k$, since $p>8$. Consequently
$$
 \int_{\mathbf Z_p^\times}\log_p x\,d\mu_i
 \equiv \sum_{c\in G_k} b^i_{k,c}\log_p m^i_{k,c}\pmod{p^{2k}}.       \tag{6}
$$
Simultaneous vanishing forces both of these separate sums to vanish to that precision. The raw uniform mean in (4) costs $k-1$ digits at level $k$. Even after that loss, (6) retains $k+1$ digits if an actual identity converting the two sums to that mean is supplied. Presently the exact formulas act on different arguments: (6) pairs a conditional-mean logarithm with the actual theta mass and (4) averages the logarithm of the mass ratio itself. The nonzero primitive character calculations and (4) establish a fixed nonzero logarithm at every prime of the ray. They leave open the implication from simultaneous vanishing of the two usual Selmer tests to vanishing of this logarithm.
