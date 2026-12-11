# R2163 — Heights of principalizing units and the strict Mordell–Weil shift

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-heights-of-principalizing-units-and-the-strict-mordell-weil-shift.md)。以下保留全部证明正文。

# Heights of principalizing units and the strict Mordell–Weil shift

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large split good prime. Choose $\pi\mid p$. At a sufficiently high fixed layer put
$$
 F=K(E[\pi^m]),\qquad k=F^{\mu_{p-1}},\qquad h=[k:K]=p^{m-1},
 \qquad n=[F:k]=p-1,\qquad P=p^m.
$$
Let $W_m$ be the Kummer radical over $F$ of the unramified reflected strict class group in the true-layer comparison. Concretely one takes the ordinary strict class characters on the conjugate division field, restricts to $F F^c=F(\mu_P)$, and applies Kummer duality and descent to $F$. Its members are virtual $P$-units in the true character eigenspace over $F$, so $(a)=I^P$ and $\kappa(a)=[I]\in\mathrm{Cl}(F)[P]$. Use either conjugate orientation consistently. The original strict-group identification is the one for this curve in R1598 and the true-layer Kummer comparison.

Choose an infinite sequence of [R2157](../notes/2026-12-11-any-prescribed-residual-class-line-is-the-exact-kernel-in-a-cyclic-prime-degree-constant-extension.md) principalization fields $F_i=Fk'_i$, cyclic of degree $P$ over $F$. Their tamely and totally ramified auxiliary primes $S_i$ in $k$ split in $F/k$, and the $S_i$ can avoid every previously used prime. Choose
$$
                      Q_i=\sum_{v\in S_i}\log Nv\ \longrightarrow\infty .
$$
The $F_i$ simultaneously turn all members of $W_m$ into unit classes and their restrictions remain independent. We compare heights as $i$ varies, holding $p,m$ fixed. Write $h_{\rm abs}$ for the absolute logarithmic Weil height. Define
$$
 H_i(a)=\min\{h_{\rm abs}(u):u\in\mathcal O_{F_i}^{\times},\
                           [u]=[a]\ \text{in }F_i^\times/F_i^{\times P}\}.
$$
The set is nonempty by principalization and the minimum exists by Northcott's theorem, or one may use an infimum. Then
$$
 \begin{array}{ll}
  \kappa(a)=0 &\Longrightarrow \sup_i H_i(a)<\infty,\\[2pt]
  \kappa(a)\ne0 &\Longrightarrow
       H_i(a)\ge Q_i/(4h)-h_{\rm abs}(a_0)-P\log(2)/2 ,
 \end{array}                                                            \tag{1}
$$
where $a_0\in F^\times$ is any fixed representative, chosen once. In particular the two cases are distinguished already by whether $\liminf_i H_i(a)/Q_i$ is less than $1/(4h)$. The bounds apply to every individual unit representative, without a special choice of principal generator.

## A local separation inequality

Let $F\subset M\subset F_i$ be a nontrivial intermediate field of degree $D$ over $F$. Each $v\in S_i$ has $n$ primes in $F$, each totally ramified in $M$ with the same residue field. For any $x$ generating $M/F$ we claim
$$
                   h_{\rm abs}(x)\ \ge\ Q_i/(4hD)-\log(2)/2.            \tag{2}
$$
Choose $1\ne\sigma\in\mathrm{Gal}(M/F)$. The elements $x$ and $\sigma x$ are distinct. At every such ramified prime $w$ of $M$, inertia acts trivially on the residue field, so their reductions in $\mathbf P^1$ agree. If $x$ is not integral locally, use its inverse. More explicitly, the local negative logarithm of the chordal distance in the maximum norm is
$$
 \log\max(1,|x|_w)+\log\max(1,|\sigma x|_w)-\log|x-\sigma x|_w .
$$
With local weights in the absolute height, agreement of reductions costs at least $\log Nw/[M:\mathbf Q]$ at this place, by integrality of the valuation of the determinant of two primitive coordinate vectors. At every other finite place the contribution is nonnegative. The archimedean contribution is at least $-\log2$ after summing with weights, by the triangle inequality. By the product formula the sum over all places is precisely $h_{\rm abs}(x)+h_{\rm abs}(\sigma x)=2h_{\rm abs}(x)$. The indicated primes have total logarithmic norm $nQ_i$ and $[M:\mathbf Q]=2hnD$. This proves (2), including for nonintegral generators.

If $\kappa(a)=0$, an old unit represents $a$ and gives the first line of (1). Otherwise, any representing unit gives $a_0=u x^P$ in $F_i$. From $(a_0)=I^P$ it follows that $I\mathcal O_{F_i}=(x)$, so $x\notin F$. The field $F(x)$ has degree $D$ dividing $P$. Apply (2) there and use $h_{\rm abs}(u)\ge P h_{\rm abs}(x)-h_{\rm abs}(a_0)$ and $P/D\ge1$. This proves (1). In fact $D$ is a multiple of the order of $\kappa(a)$ by the ideal norm.

## Allowing all strict rational point shifts

Let $M_m\subset W_m$ be the image of the original rational point Kummer classes whose localization is zero at $p$, transported by the strict isomorphism. Define
$$
 H_i^{\rm MW}(a)=\min_{b\in M_m}H_i(a-b),\qquad
 R_m=\{a\in W_m:\liminf_i H_i^{\rm MW}(a)/Q_i<1/(4h)\}.
$$
At this fixed $m$ there are only finitely many $b$, so the constants in (1) for their differences can be taken uniform. It follows that
$$
            R_m=M_m+\ker(\kappa|_{W_m}).                               \tag{3}
$$
Every class in $R_m$ admits a bounded-height unit after a point shift. Every class outside it has lower limiting slope at least $1/(4h)$ after *any* such shifts, even shifts chosen separately for each field. In particular the definition and the subgroup are independent of the auxiliary sequence subject to the stated hypotheses.

Write $r_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$ and take lengths over $\mathbf Z_p$. Then the following are equivalent at a fixed sufficiently large ordinary $p$.

* The whole usual primary Sha is finite.
* $\ell(W_m/R_m)$ stays bounded.
* $\ell(W_m/R_m)=o(m)$ along a cofinal subsequence.

If $r_p>0$, then unconditionally
$$
                 \ell(W_m/R_m)\ge(r_p-1)m-O_p(1) .                     \tag{4}
$$
Thus infinitely many primes for which the third condition holds would solve the original problem.

For the proof, R1598 gives $\ell(W_m)=m+\ell\Sha(E/\mathbf Q)[p^m]+d_m$, where $d_m$ is the finite local Selmer image index in the rank-one local Kummer group. It is bounded for fixed $p$ by the local logarithmic index of a fixed nontorsion point. In particular $\ell W_m=(1+r_p)m+O_p(1)$. The subgroup $M_m$ has length between $m$ and $m+O_p(1)$: the two rational point coordinates have total length $2m$, their image in the local Kummer group has length at most $m$, and the same fixed point bounds its index. The original $\psi_m$-eigenpart of the global units modulo $p^m$ has length at most $m$. To verify this last bound directly, remove the prime-to-$p$ torsion from the tame $\widetilde\psi$ unit component and take the integral $p$-adic lattice. On its rational span the wild group of $F/K$ of order $e=p^{m-1}$ acts by one regular representation by the unit theorem. A generator $g$ of this group has characteristic polynomial $X^e-1$. For $m>1$ lift its true character value to $u\in1+p\mathbf Z_p$ with $v_p(u-1)=1$. Then $v_p(\det(g-u))=v_p(u^e-1)=m$. The Smith exponents of $g-u$ are nonnegative with sum $m$, so its kernel modulo $p^m$ has length $m$. When $m=1$ the tame unit space is one line. There is no $p$-power torsion in $F$, which is unramified at the conjugate study place. The kernel of $\kappa$ on $W_m$ is contained in this unit eigenspace. Thus $\ell R_m\le2m+O_p(1)$ by (3), proving (4). If $r_p=0$, the inclusion $M_m\subset R_m$ gives bounded quotient. Conversely a positive $r_p$ is even by the parity theorem for this fixed rank-two curve, so (4) excludes sublinear growth. The argument neither assumes that the point direction is a global unit nor counts it twice when the two subgroups meet.

## What fixed elliptic geometry supplies

For a fixed elliptic curve $D/F$ in Weierstrass form, every $T_i\in D(F_i)\setminus D(F)$ satisfies
$$
             \widehat h_D(T_i)\ge Q_i/(8h [F(T_i):F])-O_D(1).
                                                                         \tag{5}
$$
Indeed $F(T_i)=F(x(T_i))$ since the degree over the $x$-coordinate field divides two and $F_i/F$ has odd prime-power degree. Now (2) and the fixed-curve bound $|\widehat h_D(T)-\frac12 h_{\rm abs}(x(T))|\le C_D$ give (5). Thus for fixed $p,m$, a sequence of points of height $o(Q_i)$ in these fields belongs to $D(F)$ eventually. In particular division points of any fixed finite set of old points, even allowing arbitrary torsion translates, have uniformly bounded height by quadraticity of the canonical height. If such division points lie in the $F_i$, (5) applies to them. The argument extends coordinate by coordinate to fixed products of elliptic curves.

More generally, take a fixed rational function on such a product, regular and finite at the points being evaluated. On the domain of definition its output has logarithmic height at most a constant times the sum of the coordinate canonical heights plus a constant. This follows by a projective embedding and homogeneous formulas for the rational map, using the fixed height comparison on each elliptic factor. If the evaluated quantity is a **unit representative** of the shifted radical and the inputs have total height $o(Q_i)$, (1)–(3) apply immediately. Evaluating a function to an arbitrary representative in $F_i^\times$ can have small height even for a nonprincipal radical: already $a_0$ is such a representative. Dividing by a $P$-th power to make it a unit is the step measured by (1). The ordinary point subgroup itself is accounted for unconditionally by the shifts. A fixed-geometry construction of unit representatives with this height control for the remaining original classes at infinitely many primes is still needed.
