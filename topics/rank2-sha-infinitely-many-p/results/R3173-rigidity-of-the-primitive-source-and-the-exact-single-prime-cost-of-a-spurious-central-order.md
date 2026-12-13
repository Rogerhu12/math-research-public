# R3173 — Rigidity of the primitive source and the exact single-prime cost of a spurious central order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-rigidity-of-the-primitive-source-and-the-exact-single-prime-cost-of-a-spurious-central-order.md)。以下保留全部证明正文。

# Rigidity of the primitive source and the exact single-prime cost of a spurious central order

Put $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, $A:y^2=x^3+225$, $f=90$. Use the original $G$ with simple poles at $-\Omega d/f$ for units $d$ modulo $f$ and residues $t(d)/f$ in $dz=dx/(2y)$. Here $t$ is the primitive character of conductor $(f)$, $t(u)=u$ on $\mu_6$. Write $\rho_\alpha F=F\circ[\alpha]$. The question is how much freedom the [simultaneous center shifts](../notes/2026-12-13-arbitrary-center-shifts-preserving-old-principal-parts-positive-jets-first-derivative-nonvanishing-and-a-prescribed-initial-tame-table.md) actually have when one retains the prime-to-conductor distribution relations.

Let $S$ be a finite set of prime ideals containing the divisors of $(f)$. Fix generators $\delta_v$ of these primes. Consider any $F\in K(A)$ satisfying
$$
 \sum_{U\in A[\alpha]}F(Z+U)
             =\alpha t(\alpha)^{-1} F([\alpha]Z)
      \qquad(0\ne\alpha\in\mathcal O,\ (\alpha,S)=1).                 \tag{1}
$$
We impose no restriction on the poles or the behavior at $O$. Then there is a **unique** polynomial $P$ over $K$ in $|S|$ variables with
$$
                   F=P((\rho_{\delta_v})_{v\in S})G.                  \tag{2}
$$
More precisely, imposing the pole support $A[f\mathfrak b]$ for an ideal $\mathfrak b$ supported on $S$ gives exactly the polynomials with individual degrees at most $\operatorname{ord}_v\mathfrak b$. In particular the original support $A[f]$ yields only scalar multiples of $G$.

For $F\ne0$ and all sufficiently large ordinary marked primes, write $d_p(F)$ for the central order of its trivial tame series, in the [first derivative convention](../notes/2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md). The extra central order is finite, nonnegative and
$$
 d_p(F)-d_p(G)=\operatorname{ord}_{z=0}
       P\big((\exp(z\log_p\delta_v))_{v\in S}\big).                  \tag{3}
$$
If the leading homogeneous part of $P(1+Y)$ splits into linear forms over $\overline{\mathbf Q}$, (3) is precisely its total degree. This includes **all** polynomials involving at most two primes. Without any splitting hypothesis the excess is zero exactly when $P(1)\ne0$, and is one exactly when $P(1)=0$ and the gradient at one is nonzero. In particular divisibility by the square of the augmentation ideal is necessary and sufficient for an excess of at least two at even one such prime.

## Pole classification

Use any one nonunit $\alpha$ prime to $S$. Descend the trace on the left of (1) to the target of $[\alpha]$. Its poles are contained in the image of the pole set, which must therefore map onto itself. A finite surjection is bijective. Every pole is periodic, hence torsion since $\alpha^k-1\ne0$ for all $k>0$. Its annihilator ideal is supported on $S$: for a prime outside $S$ use a generator of that prime in (1), which cannot be invertible on an orbit containing a point with that prime in its annihilator.

For a pole of order $a$ at $P_0$ with leading coefficient $c(P_0)$ the coefficient at $[\alpha]P_0$ in the target trace is $\alpha^a c(P_0)$, with no other pole over it. The order is preserved along the permutation. Going around a cycle and comparing absolute values in (1) gives $|\alpha|^{(a-1)k}=1$, hence $a=1$. The residues obey
$$
                          r([\alpha]P_0)=t(\alpha)r(P_0).             \tag{4}
$$
For exact annihilator $\mathfrak d$ the unit residues modulo $\mathfrak d$ act transitively on its generators, since $A[\mathfrak d]$ is free of rank one over $\mathcal O/\mathfrak d$. Every such unit lifts to an $\alpha$ prime to $S$. By (4), $t$ is trivial on the stabilizer of the generator. Primitivity therefore forces $(f)\mid\mathfrak d$: otherwise in a common multiple of $f$ and $\mathfrak d$ the kernel of reduction to $\mathfrak d$ would act nontrivially through $t$. On each allowed exact annihilator the residue space has dimension at most one.

The old $G$ satisfies (1) by the completed zeta distribution and reindexing the old marks. For $\delta=\prod\delta_v^{j_v}$, $\rho_\delta G$ satisfies it too because $[\delta]$ permutes $A[\alpha]$. This function has poles of exact annihilator $(f\delta)$, for instance at $-\Omega/(f\delta)$, and its remaining poles have annihilator dividing $(f\delta)$. Within the finite support bound these rows are triangular with nonzero top residue. They span by successively removing maximal annihilators, and are independent by the same argument. A remaining constant must be zero by (1) since $N\alpha\ne\alpha/t(\alpha)$ for a nonunit. The argument over $\mathbf C$ descends to $K$ since the independent rows lie in $K(A)$. Every finite pole set is contained in some such bound, proving (2).

## The augmentation at an ordinary prime

Each $[\delta_v]$ acts as multiplication by its marked $p$-adic unit on the formal torus. Pushing the measure forward and projecting to the trivial tame part gives the exact multiplier $\langle\delta_v\rangle^z$ at $X=(1+p)^z-1$. The original series is nonzero by the first derivative theorem. Distinct monomials give distinct exponents $\sum j_v\log_p\delta_v$, since an integral relation would produce a product equal to a root of unity, contrary to unique factorization of ideals. Distinct formal exponentials are independent by the Vandermonde determinant. This proves (3) and its finiteness.

By A. Brumer, [*On the units of algebraic number fields*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784), Mathematika 14 (1967), the rationally independent logarithms here are linearly independent over the algebraic numbers. One may first raise each number to the $(p-1)$st power to use logarithms near one. Thus a split nonzero homogeneous form evaluates nontrivially on this logarithm vector. The degree-zero and degree-one tests follow, as does the claim for two variables by factorization of binary forms.

## Sharp conductor bound at one added prime

Fix integers $d,h\ge1$. Take a multiple $M$ of $f$ so large that for each $1\le j\le d$ at least one regular $M$-torsion point has $\partial^j G\ne0$. This is possible by finiteness of the zero and pole sets of those nonconstant functions. Choose a prime generator $\delta\equiv1\bmod M$ of absolute value greater than six; there are infinitely many by the ray class theorem. Take $S$ to consist of the old primes and this one new prime. Among solutions to (1) supported on $A[f\delta^b]$ require the following:

* At every old $M$-torsion point the principal part and the positive coefficients through degree $d$ are the same as for $G$.
* The extra central order is at least $h$ at one sufficiently large split study prime away from the support.

The **least possible $b$ is $h+d$**. At equality the solution is unique and its excess is exactly $h$ at all sufficiently large split primes.

In fact (2) makes the problem univariate, and at each prescribed center the local displacement is multiplied by $\delta$. Thus the interpolation conditions on $P$ are
$$
 P(\delta^j)=1\quad(j=-1,1,\ldots,d),\qquad (X-1)^h\mid P(X).     \tag{5}
$$
The second follows from (3) and $\log_p\delta\ne0$. The unique solution of degree at most $h+d$ has $P=(X-1)^h Q$, where $Q$ interpolates $(X-1)^{-h}$ at these $d+1$ nodes. Its top coefficient is
$$
                   (-1)^d\left(\prod_j y_j\right)
                       h_{h-1}((y_j)_j),\qquad y_j=(\delta^j-1)^{-1},
$$
where $h_m$ denotes the complete homogeneous symmetric polynomial. Indeed take the coefficient of $u^{h-1}$ in the order-$d$ divided difference of $1/(X-1-u)$, which equals $(-1)^d\prod_j(\delta^j-1-u)^{-1}$. Here $|y_{-1}|\ge|\delta|/(|\delta|+1)$ and $\sum_{j\ge1}|y_j|\le|\delta|/(|\delta|-1)^2$. The latter is less than half the former. In $h_{h-1}$ the term $y_{-1}^{h-1}$ therefore dominates all remaining terms by a geometric series. This proves exact degree $h+d$. Applying the same lower bound with $h+1$ rules out a higher excess at equality.

This rigidity removes any putative extraneous order at the original pole support relative to the original $G$. It does not bound the intrinsic order $d_p(G)$, which is what the usual primary problem requires.
