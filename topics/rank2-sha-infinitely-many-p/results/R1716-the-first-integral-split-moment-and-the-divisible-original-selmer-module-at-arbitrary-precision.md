# R1716 — The first integral split moment and the divisible original Selmer module at arbitrary precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-first-integral-split-moment-and-the-divisible-original-selmer-module-at-arbitrary-precision.md)。以下保留全部证明正文。

# The first integral split moment and the divisible original Selmer module at arbitrary precision

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$ and write
$$
 T=\Sha(E/\mathbf Q)[p^\infty],\qquad n=\dim T[p],\qquad
 \delta=\operatorname{corank} T,\qquad
 w=\tfrac12\operatorname{length}_{\mathbf Z_p}(T/T_{\rm div}) .
$$
Take sufficiently large $p$, put $S=\operatorname{Sel}_p(E/\mathbf Q)$ with $d=n+2$ even, let $\mathcal D$ be the maximal divisible subgroup of $\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$, and $S_\infty=\mathcal D[p]\subset S$. Put $r=d-1<p$ and $r_\infty=\delta+1$.

Take a pair of split characters of order $p^B$ with joint group $G=C_{p^B}^2$ over $F$, acyclic conductors, and field $D$. Make the following assumptions on the **residual** two-variable obstruction data.

* The entries of the [Pfaffian vector](../notes/2026-12-10-a-primitive-pfaffian-divides-the-first-actual-split-moment-and-bounds-the-original-residual-dimension.md) on this pencil form a basis of binary forms of degree $r$.
* On restricting the linear row and the alternating quadratic matrix to $S_\infty$, the entries of the resulting Pfaffian vector form a basis of the binary forms of degree $r_\infty$.

There is no rank assumption on the original divisible part beyond the indicated parity. These conditions refer to the actual first row and quadratic form on its kernel. For instance the adjacent rows $v e_i^\vee-u e_{i+1}^\vee$, paired consecutively in the quadratic block with the last row used as the first obstruction, give both conditions when $S_\infty$ is the suffix of an adapted basis of $S$. Indeed removing an even number of initial basis vectors discards complete pairs, including the pair whose first row restricts to zero. The remaining adjacent rows give the monomial vector.

Fix a precision $b\ge1$ and require
$$
               B\ \ge\ b+\lfloor\log_p(r+2b+2)\rfloor .             \tag{1}
$$
The [integral Pfaffian construction](../notes/2026-12-10-a-compact-pfaffian-class-with-the-full-residual-vector-on-every-split-abelian-p-extension.md) can be made with a compact class $U\in K_D=T_p\operatorname{Sel}_{p^\infty}(E/D)$ satisfying the following assertions. For the two group generators $\sigma,\tau$ let its moments in $K_D/p^b$ be
$$
                M_{ij}(U)=\sum_{\alpha,\beta=0}^{p^B-1}
                      {\alpha\choose i}{\beta\choose j}
                                    \sigma^\alpha\tau^\beta U .
$$
All moments of degree $i+j<r_\infty$ vanish. At degree $r_\infty$ the $r_\infty+1$ moments are exactly the restrictions of $p^w$ times a basis of $\mathcal D[p^b]$ in ordinary Selmer, where the assertion is understood as zero if $b\le w$. Thus when $b>w$ they generate the restriction of the entire $\mathcal D[p^{b-w}]$. The same assertions hold for **any** compact class whose leading residual moment of degree $r$ is a unit scalar times the Pfaffian vector and with lower residual moments zero.

In particular take $Y=A P$ in the [actual moment theorem](../notes/2026-12-10-the-first-nonzero-split-moment-as-a-single-polynomial-on-all-tame-directions.md) with $A$ a nonzero constant. Then $U$ in this statement can be the **actual Heegner trace** of the combined conductor to $D$. The number $r_\infty$ is the first nonzero degree at every precision $b>w$ for that trace, and degree $r_\infty$ gives actual points representing every original divisible Selmer class killed by $p^{b-w}$. This includes the two rational directions. It does not assume that the reduced original group vanishes.

## The augmented matrix and its elementary divisors

Use the integral alternating presentation at any coefficient precision $s>b+2w+1$, with auxiliary places split in $D$ and the division field through $p^s$. The same proof applies to the present group. In the formal ring $\mathbf Z_p[[u,v]]$ choose $u=(\sigma-\sigma^{-1})/2$ and $v=(\tau-\tau^{-1})/2$ as parameters, that is, use the unique formal changes from $\sigma-1,\tau-1$ with linear term one. Lift the matrix preserving alternation, with even positive block and odd last column. These parameter conventions concern expansions at the augmentation. The maps to a finite group algebra are defined by its nilpotent maximal ideal at finite coefficient precision.

The specialization at zero has last row and column zero. Put the positive block into alternating elementary-divisor form by a constant congruence, lifting the basis change integrally. The positive kernel modulo $p^s$ is the actual $\operatorname{Sel}_{p^s}(E/\mathbf Q)$, with projections compatible at smaller precisions. Its elementary divisors consist of $2+\delta$ full factors and the positive elementary lengths of $T/T_{\rm div}$ once each. Thus we can arrange that the constant positive block of the formal lift is
$$
       \bigoplus_{i=1}^{(n-\delta)/2}
               p^{a_i}\begin{pmatrix}0&1\\-1&0\end{pmatrix}
                       \ \oplus\ 0_{2+\delta},\qquad
                       \sum_i a_i=w .                               \tag{2}
$$
Indeed a nonzero alternating pivot of least valuation splits off a pair by row and column operations. The kernel of the scalar $p^{a_i}$ modulo $p^s$ has length $a_i$. Unit pivots are excluded by residual dimension. A block vanishing modulo $p^s$ can be lifted with zero constant. The last $2+\delta$ positive coordinates identify the image of projection to precision $b$ and in particular reduce to $S_\infty$ modulo $p$. This is because the finite quotient is killed by $p^{s-b}$ and the divisible group projects onto $\mathcal D[p^b]$. In these statements the coordinates at every lower precision use the same auxiliary places and the reduced local basis.

Write $\mathcal A$ for this formal lift and $f$ for its signed Pfaffian vector. In a positive coordinate the only way to reach the least possible degree is to use one linear entry of the last column, as many constant pairs from (2) as possible, and quadratic entries on the rest. Thus $f$ has no terms of degree below $r_\infty$, and in degree $r_\infty$ it has the factor $p^w$ with remaining vector supported in the last $2+\delta$ positive coordinates. Its reduction **after removing that factor** is up to a common unit the Pfaffian vector on $S_\infty$. Indeed the last coordinate of $f$ uses only even entries, of total degree at least $\delta+2$. Omitting one of the first $n-\delta$ coordinates prevents using every constant pair. The remaining coordinates use exactly the restricted row and quadratic forms. This proves that the $r_\infty+1$ coefficient vectors after division are a basis on the indicated free block, integrally by invertibility modulo $p$.

## Approximate relations to actual finite precision

The step relating a compact point to the Pfaffian vector requires controlling the finite group-ring relations, since they have low-degree terms in characteristic zero. Put $\mathfrak m=(u,v)$ and $K=r+2b+2$. In the original parameters the coefficients of degrees $1\le j<K$ of $(1+X)^{p^B}-1$ are multiples of $p^b$ by
$$
               v_p {p^B\choose j}\ge B-v_p(j)
$$
and (1). The same holds after our integral changes of variables. Thus the finite group ring at precision $s$ projects to the formal quotient modulo $(p^b,\mathfrak m^K)$.

For any $x$ in the kernel modulo $(p^b,\mathfrak m^K)$ one has
$$
               x\equiv f C\pmod{(p^b,\mathfrak m^{K-2b})}           \tag{3}
$$
for a scalar power series $C$. To see this first work modulo $p$ using the [two-variable factorization](../notes/2026-12-10-the-full-field-selmer-group-of-a-split-veronese-pencil-and-its-two-reduced-sign-dimensions.md) **over the power series ring**, before passing to a truncated group ring. After invertible changes of coordinates the matrix is $J^{\rm t} H J$, where $J$ has the adjacent linear rows and the last coordinate, $H$ is invertible, and $f$ is up to a unit the monomial column extended by zero. The transpose of the linear part on the adjacent rows is injective over the polynomial ring, and the last row has separate support. Hence $J^{\rm t}y\in\mathfrak m^K$ implies $y\in\mathfrak m^{K-1}$. We obtain $Jx\in\mathfrak m^{K-1}$ in the changed coordinates. In each degree $j<K-2$ the last coordinate vanishes and the equations $v x_i=u x_{i+1}$ hold on the degree-$j$ vector. Coprimality gives the monomial column times a form of degree $j-r$, interpreted as zero in negative degree. Reversing the changes proves (3) at precision one.

Lift that scalar to the integral power series ring. Upon subtraction the remaining vector is $p x'+h$ with $h\in\mathfrak m^{K-2}$. Since $\mathcal A f=0$ identically, $\mathcal A x'$ is zero modulo $(p^{b-1},\mathfrak m^{K-2})$, by coefficient comparison. The same argument repeated $b-1$ times gives (3). Its precision is greater than $r$. If $x$ has the asserted residual first term then $C(0)$ is a unit. For a class defined with different auxiliary places this condition can still be read in the present coordinates. Indeed its leading term is an intrinsic class in $W\otimes I^r/I^{r+1}$, where $W=S\oplus kT_-$ is the residual group over $F$ with negative line $kT_-$. Finite localization on $W$ followed by the chosen graph projection identifies that term with its coordinate vector, and the Pfaffian expression changes by a common scalar under the induced choice of basis and pairing.

## Reading the moments in usual Selmer

Project the induced class to precision $b$ and augmentation degree at most $r_\infty$. In the graph the other localization coordinates depend linearly on the chosen vector. Consequently the auxiliary localization below degree $r_\infty$ vanishes. This implies global vanishing there. In fact the strict vanishing argument of the integral presentation applies to the projected coefficient module by its filtration with residual factors. A strict class zero in a quotient lifts through the submodule in global cohomology, with strict localization still zero by splitting at the auxiliary places. The other finite conditions pull back by unramified descent and finite flatness at $p$, and by unramifiedness or acyclicity elsewhere. At $p$ the flat groups for the successive modules and maps may be formed after a finite unramified extension trivializing the multiplicity action, using products of the finite flat $E[p^j]$ and then descent. The absence of global invariants in the successive quotients gives uniqueness of the lift.

Thus the component of degree $r_\infty$ is an ordinary Selmer element with multiplicities in the free degree-$r_\infty$ layer by (1). In this layer the graph is its augmentation specialization. By (2), (3) the coordinates are $C(0)p^w$ times a basis on the free positive block, which means precisely $p^w$ times a basis of $\mathcal D[p^b]$ by the identification following (2). Restriction to $D$ of the induced cohomology element has coefficients the translates of the given class by Shapiro. In the variables $\sigma-1,\tau-1$ its coefficients are the displayed binomial sums, possibly with the two group elements inverted depending on the induction convention. Inversion changes the first nonzero vector by a common sign, and the other parameter changes have identity linear term. The reductions of $K_D$ inject into ordinary finite Selmer since $K_D/p^b$ is identified with the $p^b$-torsion of the divisible subgroup. This proves the assertions about moments.

The compact Pfaffian construction supplies a class with the required intrinsic first residual term, and when $A$ is constant the normalized actual trace has this term by the split moment theorem. The normalizing Euler factors at omitted acyclic primes are units. To read the multivariable term there, project to every cyclic quotient modulo $p$. A polynomial of degree at most $r<p$ zero at every rational pair is zero, so the single-direction statements identify all lower coefficients and the degree-$r$ vector. The binomial sums for the actual trace are Kummer images of points, which proves the last claim.
