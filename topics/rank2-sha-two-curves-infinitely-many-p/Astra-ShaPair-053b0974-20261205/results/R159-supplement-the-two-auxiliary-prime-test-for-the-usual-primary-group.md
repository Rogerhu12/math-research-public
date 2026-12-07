# Detecting the usual primary group with at most two auxiliary primes at exponent $p$

Retain the single smoothing, $F,\Delta,e,R,A,U,\ell,r$ of [the exact tame index theorem](R159-the-exact-tame-unit-index-and-the-fourth-local-digit.md), for either original curve and a sufficiently large split or inert good $p$. Use Rubin’s actual elliptic-unit Euler system $\eta_{1}(\mathfrak n)=\Lambda_a(\xi(\Omega/\psi(\mathfrak p\mathfrak n)))$, from the CM lectures, Definition 8.1. For a power $M$ of $p$, allow squarefree products $\mathfrak n$ of distinct primes $\mathfrak q\nmid 6a\mathfrak f_0p$ which split completely in $F(\mu_M)/K$. A primitive generator for each auxiliary cyclic group is fixed across exponents. Let $\kappa_M(\mathfrak n)=\kappa_{1,M}(\mathfrak n)\in F^\times/(F^\times)^M$ be its canonical derivative in Definition 8.7. At $\mathfrak n=(1)$ this is the original unit $\eta_1((1))$. Then
$$
 r=\min\{\#\{\mathfrak q\mid\mathfrak n\}: \ e\kappa_p(\mathfrak n)\ne0\}.
 \tag{1}
$$
Primes in a prescribed finite set may be omitted throughout. Thus $\Sha(E_d/\mathbf Q)[p^\infty]=0$ if and only if an actual derivative at exponent $p$ with at most two auxiliary primes is nonzero. The smoothing unit, the ordinary ray moduli at those primes, and the original tame study field $F$ are part of the construction. No Kolyvagin primitivity hypothesis or higher Fitting-ideal conjecture is required.

**An arbitrary residual witness bounds the number of generators.** Suppose $e\kappa_p(\mathfrak n)\ne0$, and fix one prime $\mathfrak Q_i$ of $F$ above each of the $k$ primes dividing $\mathfrak n$. If their $e$-projected classes span a proper subspace of $A/pA$ over $R/p$, take a nonzero $\mathbf F_p$-linear functional on that quotient annihilating the subspace. Compose it with the projection from $\mathrm{Cl}(F)$. Apply Rubin’s Proposition 9.4 with this character and $e\kappa_p(\mathfrak n)$. It gives a new $\mathfrak q$ and a chosen $\mathfrak Q$ above it whose class is detected by the functional and for which $\phi_{\mathfrak q}(e\kappa_p(\mathfrak n))\ne0$. Both requirements concern the same prime: Lemmas 9.2 and 9.3 preserve the two nonzero characters over $F(\mu_p)$; the Frobenius element lies outside the union of the two proper kernel subgroups. Chebotarev permits avoiding the finitely many previous primes.

By Proposition 8.10 the principal divisor modulo $p$ of $e\kappa_p(\mathfrak n\mathfrak q)$ is supported on $\mathfrak n\mathfrak q$, with $\mathfrak q$-component $\phi_{\mathfrak q}(e\kappa_p(\mathfrak n))$. Since $\mathfrak q$ splits in $F$, the latter belongs to the free rank-one $R/p$-module on $e\mathfrak Q$. A nonzero coefficient is invertible. The principal ideal relation puts $e[\mathfrak Q]$ inside the span of the old $e[\mathfrak Q_i]$ in $A/pA$, a contradiction. Hence $r\le k$.

**An optimal set exists.** Choose $N>\ell$ so large that $p^{N-\ell}$ annihilates the entire $p$-part of $\mathrm{Cl}(F)$; put $M=p^N$. The equality of the single-smoothed-unit index in the tame theorem gives
$$
  t_0=\operatorname{ord}(e\kappa_M((1)))=M/p^\ell .
$$
Indeed the $\chi$-part of $\mu_F$ at $p$ is zero. At split primes $F$ is unramified at the other prime over $p$, so $\mu_p\not\subset F$; at inert primes the action on $\mu_p$ is determinant and the faithful $\chi$ is the distinct two-dimensional irreducible. Also a root of a global unit in $F$ is a global unit.

Inductively, while the residues of the chosen classes fail to generate $A/pA$, take a nonzero functional as in the preceding paragraph, with values now embedded by $1\mapsto M/p$ into $\mathbf Z/M$. Apply Proposition 9.4 to this functional and the entire class $e\kappa_M(\mathfrak n_{i-1})$. It chooses the new class outside the span and detects the full previous additive order $t_{i-1}$ in its local image. Its proof chooses one Frobenius outside the functional’s kernel and the subgroup on which the Kummer character takes values of order less than $t_{i-1}$. In particular one does not prescribe two arbitrary independent Frobenius values. The dimension of the span increases by one each time. After precisely $r$ primes the projected classes $c_i=e[\mathfrak Q_i]$ generate $A$ by Nakayama.

For completeness put $s_i=\operatorname{ord}(c_i\bmod\sum_{j<i} Rc_j)$ and $t_i=\operatorname{ord}(e\kappa_M(\mathfrak n_i))$. Each $s_i$ is a rational power of $p$. The successive cyclic $R$-quotients have lengths $v_p(s_i)$; hence $\prod_i s_i=p^\ell$. Proposition 8.10 and the prime choice give a $\mathfrak q_i$-component of exact order $t_{i-1}$; thus $t_{i-1}\mid t_i$. The faithful part of $F^\times\otimes\mathbf Z_p$ has no $p$-power torsion, so represent $e\kappa_M(\mathfrak n_i)$ as $(M/t_i)\nu_i$ modulo $M$. The principal divisor of $\nu_i$ modulo $t_i$ is supported on the first $i$ auxiliary prime orbits. Its last coefficient, in $R/t_i$, has valuation $v_p(t_i/t_{i-1})$, by the exact local order. Passing to $A/\sum_{j<i}Rc_j$, and using that $t_i$ annihilates $A$, gives $s_i\mid t_i/t_{i-1}$. These are the divisibilities in Rubin’s proof of Theorem 9.5; changing the functional at each step preserves their hypotheses. Now
$$
        M=t_0\prod_i s_i\ \mid\ t_r\ \mid\ M.
$$
This is full order at level $M$.

**Reduction to a first-power test.** For these same auxiliary primes let $D_{\mathfrak n}$ be Rubin’s derivative operator and $x_{\mathfrak n}$ the universal Euler-system symbol. The universal integral division in Proposition 8.4 gives
$$
 \frac{(\sigma-1)D_{\mathfrak n}x_{\mathfrak n}}p
 =\frac Mp\,\frac{(\sigma-1)D_{\mathfrak n}x_{\mathfrak n}}M .
$$
The resulting multiplicative cocycles in Definition 8.7 obey $c_p=c_M^{M/p}$. If $b_M$ is a Hilbert 90 solution, take $b_p=b_M^{M/p}$. Then both descended classes are represented by the same $\eta_1(\mathfrak n)^{D_{\mathfrak n}}/b_M^M$, in the respective power quotients of $F^\times$. This handles possible roots of unity in the auxiliary fields without choosing an arbitrary root there. Since $e\mu_F$ has no $p$-primary part, a class of full order $M$ has nonzero reduction mod $p$ (indeed a $p$-multiple in the exponent-$M$ quotient has order at most $M/p$). This proves (1). The parity calculation in the tame index theorem gives the asserted equivalence with $r\le2$. The auxiliary-prime construction uses $r$ for a given study prime and gives no upper bound on $r$ for new study primes.

Source: Karl Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, Definitions 8.1, 8.3, 8.7, Propositions 8.4, 8.10 and 9.4, proof of Theorem 9.5, pp. 37–46. [Author lectures](https://swc-math.github.io/aws/1999/99RubinCM.pdf).
