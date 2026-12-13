# R3165 — Prescribing arbitrary fixed entries of the true tame table independently of its formal jet

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-prescribing-arbitrary-fixed-entries-of-the-true-tame-table-independently-of-its-formal-jet.md)。以下保留全部证明正文。

# Prescribing arbitrary fixed entries of the true tame table independently of its formal jet

On $A:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$ take the [first derivative reading](../notes/2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md), with the fixed conductor $f=90$. Use the row **before** clearing its fixed old denominators:
$$
       U_a(J)=\frac1\pi\sum_{T\in A[\pi]\setminus\{O\}} J(T) D_a(T),
       \qquad D_a(Z)=(\partial G)([a]Z).
$$
Here $a$ can be any positive integer prime to $p$. For any fixed $n,l\ge1$ there is a single positive-density ray of degree-one primes of $K$ such that the following simultaneous prescriptions are possible.

* Choose freely $P_a\in K[X,Y]$ in the span of $1,X,Y,X^2$ for $1\le a\le n$.
* Choose freely the order-$l$ jet of $J$ at $O$ over $K$ with zero constant term.

There is one $J\in K(A)$ with the prescribed jet, **only simple torsion poles**, and
$$
                     U_a(J)=P_a(\pi,\bar\pi)\qquad(1\le a\le n)        \tag{1}
$$
on this whole ray outside finitely many places. The possible poles and the ray are independent of the prescriptions. In particular one can obtain simultaneously $U_1=1$, $U_2=\pi$, $U_3=\pi^2$ with linear coefficient one. For such a table the integral entries after one fixed clearing $b$ generate an ideal containing $(b)$, even though the marked sum is always divisible by $\pi^2$. The construction also gives, with the same prescribed entries, a row with linear coefficient zero. At the marked character its reading has valuation at least one higher than that of the first row. Thus even arbitrary fixed initial segments of the actual integral correlations, in the presence of the full old-field structure, do not determine the marked valuation when the dual function varies this way.

## The old poles and the trace formula

Use $z$ for the complex parameter in the invariant differential $dx/(2y)$, $\wp=x$, $\wp'=2y$, and $E_1^*(z)=\zeta(z)-\bar z/A_\Lambda$ for the periodic completed zeta function of the hexagonal lattice. All its values at nonzero torsion are algebraic and equivariant for Galois over $K$. Indeed $E_1^*(rz)-rE_1^*(z)$ is a rational function over $K$ by the addition formula (an integer $r\ge2$); at a torsion point $P$ take $r>1$ congruent to one modulo its order. The left side at $P$ equals $(1-r)E_1^*(P)$.

For each $a\le n$ let $S_a$ be the set of double poles of $D_a$. Their union $S$ consists of nonzero torsion points. If $M$ is a common multiple of $f$ and their orders, we shall take $\pi\equiv1\bmod M$. For $F_a=JD_a$ with poles of order at most three away from $O$ write
$$
 F_a(Z)=C_a+\sum_P\{h_{a,P}\wp'(Z-P)+q_{a,P}\wp(Z-P)
                                    +r_{a,P}E_1^*(Z-P)\}.              \tag{2}
$$
The principal parts uniquely specify the three coefficients, with $\sum_P r_{a,P}=0$; the difference is holomorphic and constant. The term $C_a$ is in $K$ for $K$-rational data by evaluation at $O$, since $F_a(O)=0$. All the coefficient sums here are linear in $J$.

The full kernel trace of $E_1^*(Z-P)$ is $\pi E_1^*(\pi Z-\pi P)$. Indeed the antiholomorphic derivatives match, the poles and residues match, and oddness for the unshifted variable removes the constant. Holomorphic differentiation gives the factors $\pi^2$ and $\pi^3$ for the next two rows. If all poles of order at least two belong to $S$, evaluation at zero gives
$$
 U_a(J)=\pi^2\sum_{P\in S}h_{a,P}\wp'(-P)+
       \pi\sum_{P\in S}q_{a,P}\wp(-P)+
       \bar\pi C_a+\sum_P r_{a,P}E_1^*(-\pi P).                        \tag{3}
$$

## Prescribing the two holomorphic powers

For every $a$, $S_a$ contains points of exact additive order $fa$ which lie in no $S_i$ for $1\le i<a$. For example the point of parameter $\Omega/(fa)$ maps to $\Omega/f$ with nonzero old mark. Use the full subset of this exact order. There $\wp$ and $\wp'$ are nonzero since their zeros have order three and two respectively. Locally $D_a$ has nonzero double coefficient $d_{a,P}$ and no residue. The pole and constant coefficients of $J$ in $z-z_P$ thus prescribe respectively $h_{a,P}$ and $q_{a,P}$ with multipliers $-d_{a,P}/2$ and $d_{a,P}$. The resulting two sums can be assigned independently: prescribe the required increment divided by the size of the exact-order subset at each of its points, dividing also by the indicated nonzero factors in (3). Make these assignments in increasing order of $a$ and use zero data on the other points. This is Galois equivariant and triangular. A sufficiently large auxiliary set of simple torsion poles disjoint from $S\cup\{O\}$ permits all these principal parts, constant coefficients and the jet at $O$ simultaneously by Riemann–Roch. In detail, allowing simple poles at $S$ and the auxiliary set, subtraction of $2\sum_{P\in S}(P)+(l+1)(O)$ still leaves positive degree, so the evaluation map is onto. The linear equations descend to $K$.

## Two further independent functionals for each index

It remains to adjust the last two coefficients in (3) using functions $J_0$ vanishing at least twice on $S$ and to order $l+1$ at $O$. Fix a sufficiently large rational prime $k$ prime to $M$. The auxiliary set will be the nonzero $N$-torsion, for one large $N$ coprime to $kM$, and impose $\pi\equiv k\bmod N$. These two ray conditions are compatible. Since $f\mid M$, their principal generators have trivial old character, hence are the prescribed CM generators. The ray class theorem gives positive density and restricting to degree one does not change it.

We claim that the adjustments can give all $2n$ values of $C_a$ and the last sum in (3). Write $V$ for a variable auxiliary pole and $\rho_V$ for the residue of $J_0$ in $dz$. For $\sum_V\rho_V=0$ the unique function with these principal parts and value zero at $O$ is
$$
                    \sum_V\rho_V(E_1^*(Z-V)-E_1^*(-V)).
$$
The homogeneous constraints on $\rho$ are sums against a fixed finite list of **meromorphic** functions of $V$ with poles only at $S\cup\{O\}$. They consist of the constant one, evaluations and first derivatives at $S$, and derivatives of orders one through $l$ at $O$. Meromorphicity of the differences follows directly by cancellation of antiholomorphic derivatives. For $J_0D_a$ only the simple poles at $V$ remain. Evaluation of (2) at $O$ shows that the two additional functions defining the required pair of linear forms are
$$
             -D_a(V)E_1^*(-V),\qquad D_a(V)E_1^*(-kV).                 \tag{4}
$$

These $2n$ functions are independent modulo the constraint list. First, $D_1,\ldots,D_n$ are linearly independent by the exact-order poles used above. The map from their span to evaluations on nonzero $k$-torsion is injective for large $k$, since the degree of the common pole bound $2\sum_{P\in S}(P)$ is fixed. Hence the residues at nonzero $k$-torsion kill every coefficient of the second family in a relation. Next the antiholomorphic derivative off the poles kills the meromorphic terms and leaves a nonzero constant times a linear combination of the $D_a$. This eliminates the first family too.

The independence holds on a single sufficiently large auxiliary grid. Take a basis of the constraint functions and adjoin (4); independence provides an invertible evaluation minor at finitely many points away from the poles. By continuity the same holds with points from the same $N$-grid for every sufficiently large $N$ prime to $kM$. Increase $N$ to meet the earlier degree condition as well. The linear equations on the residue space are consequently onto after the homogeneous restrictions. They are algebraic and Galois equivariant by the torsion formula and (2), so surjectivity over $\mathbf C$ gives surjectivity over $K$ on the descended spaces. This proves (1).

Finally, in the marked product factorization the first parenthesis for a jet with no linear term has valuation at least $2/(p-1)$. Its valuation if finite is congruent to $1/(p-1)$ modulo integers, since inertia acts by the character of a linear parameter. Equivalently take its ratio with the corresponding sum for a simple jet, an inertia invariant in the tame division field. The ratio has strictly positive integral valuation. The derivative parenthesis is the same for both and nonzero by the boundary argument in the first derivative reading. This proves the last assertion. It places no upper bound on the marked valuation for infinitely many primes.
