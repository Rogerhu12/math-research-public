# R2632 — Two real involutions and one fixed Frobenius at eleven read the fine line at all large primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-real-involutions-and-one-fixed-frobenius-at-eleven-read-the-fine-line-at-all-large-primes.md)。以下保留全部证明正文。

# Two real involutions and one fixed Frobenius at eleven read the fine line at all large primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and retain the independent $P,Q\in E(\mathbf Q)$ of [R2628](../notes/2026-12-12-one-fixed-galois-evaluation-for-the-fine-diagonal-class-and-the-trace-free-cm-adjoint.md). We give a one-prime realization of the Galois evaluation in that note. The prime used at every level and every study prime is the fixed rational prime $11$. The two measurements use two fixed actual complex conjugations; the second can be chosen using just a Frobenius above $7$.

Write $z_P=\log_p(P)$, $z_Q=\log_p(Q)$ for any fixed invariant differential, and let
$$
(\alpha_p,\beta_p)=p^{-\min(v_p(z_Q),v_p(z_P))}(z_Q,-z_P),\qquad
x_p^*=\alpha_p k_p(P)+\beta_p k_p(Q).
$$
The coefficients are integral and at least one is a unit. These are actual point Kummer classes with $\mathbf Z_p$ coefficients, so $x_p^*\in H^1(\mathbf Q,T_pE)$. We work outside a fixed finite set of primes, in particular excluding $2,3,5,7,11$ and the finite exceptional set in joint Kummer theory. Write $H=G_{K^{\rm ab}}$, with normalized Haar probability. Fix one arithmetic Frobenius lift $A_0\in G_{\mathbf Q}$ at $11$. Give the conjugates $A=jA_0j^{-1}$, $j\in H$, the pushforward Haar probability. This is a distribution on choices of prolongation and Frobenius lift over the same fixed base place.

There exist two fixed actual complex conjugations $c_1,c_2$ such that the two integral evaluations
$$
x_p^*([c_1,A^2]),\qquad x_p^*([c_2,A^2])
\tag{1}
$$
are jointly Haar-uniform in the direct sum of their two respective rank-one negative eigenspaces, independently over all sufficiently large $p$. Consequently the chance that both evaluations at $p$ are divisible by $p^a$ is exactly $p^{-2a}$. With probability one, (1) is primitive in at least one coordinate for all but finitely many $p$. With strictly positive probability it is primitive somewhere for **every** prime outside the fixed finite set. With just one of the involutions the corresponding chance of divisibility mod $p$ is $1/p$; almost surely this occurs at infinitely many primes even when restricted to the positive-density Chebotarev set in R2628.

## The two complex conjugations

Fix any complex conjugation $c_1$. Fix one place of $K$ above the split good rational prime $7$, and let $B\in G_K$ be an arithmetic Frobenius lift there. Put $c_2=B c_1 B^{-1}$. Over $K$, CM identifies the action of $B$ on all $T_pE$ for $p\ne7$ with multiplication by the CM Frobenius $\pi\in\mathcal O_K$ of norm $7$. This element is nonreal: a real algebraic integer in $K$ is an integer and $7$ is not a square. The CM semilinearity of $c_1$ gives the operator identity $c_2=(\pi/\bar\pi)c_1$. If $v$ is fixed by both involutions, then $(\pi-\bar\pi)v=0$. Hence in characteristic zero their positive lines are distinct. For $p$ outside the prime divisors of $2\cdot7\cdot N(\pi-\bar\pi)$ the same proof works modulo $p$. The positive and negative summands of either involution are integral lines for odd $p$ (complex conjugation has eigenvalues $1,-1$). It follows, by reduction mod $p$ and Nakayama, that the map
$$
T_pE\longrightarrow (T_pE)^{c_1=-1}\oplus(T_pE)^{c_2=-1},
\qquad v\longmapsto((c_1-1)v,(c_2-1)v)
\tag{2}
$$
is an integral isomorphism there. This argument also covers ordinary split $p$ when $\mathcal O_K\otimes\mathbf Z_p$ is a product.

## The fixed-prime calculation with representatives

The prime $11$ is inert in $K$ and good for $E$. Its CM trace is zero, so for every $p\ne11$ and every arithmetic Frobenius lift $A$ there we have
$$
A^2=-11\,I\quad\text{on }T_pE.
$$
Here the equality concerns the representation; in the absolute Galois group $A^2$ is a genuine Frobenius lift over the unique place of $K$ above $11$. In particular $[c_i,A^2]$ acts trivially on $T_pE$. Evaluation on it is independent of a coboundary. Moreover the element is the quotient of two actual Frobenius lifts over that same place, namely $c_iA^2c_i^{-1}$ and $A^2$.

For any integral cocycle $y$ and $S=A^2$, the cocycle formula for a commutator with commuting linear actions gives
$$
y([c_i,S])=(c_i-1)y(S)+12 y(c_i).
\tag{3}
$$
Both terms are $c_i$-negative, since $(1+c_i)y(c_i)=0$. For $S_0=A_0^2$ and $j\in H$ the linear action of $j$ is trivial, and
$$
y(jS_0j^{-1})=y(S_0)+12y(j).
$$
Thus the variation in (3) as $j$ varies is exactly $12(c_i-1)y(j)$, with the same input vector for both $i$. This works for any representative and avoids a simultaneous normalization at the two real places.

The joint Kummer map on $H$ from R2628 is onto $\prod_p(T_pE)^2$ outside the fixed exceptional set. Haar probability pushes forward to product Haar measure. The primitive $\mathbf Z_p$-linear functional with coefficients $\alpha_p,\beta_p$ sends each pair onto $T_pE$, so the vectors $x_p^*(j)$ are independent and uniform there. Since $12$ is a unit and (2) is an integral isomorphism, adding the fixed terms of (3) proves exactly the joint distribution asserted in (1). This gives the density statements by the two Borel--Cantelli lemmas and by the positive convergent product $\prod_p(1-p^{-2})$. For one involution the divergent sum is $\sum 1/p$ on all large primes and on any positive-density Chebotarev subset, by partial summation; independence across $p$ is already proved.

## Application to the actual fine diagonal classes

For the fixed classical triple and positive-density ordinary study set of R2628, that note proves unconditionally
$$
\kappa_p=b_p x_p^*,\qquad b_p\ne0
\quad\Longleftrightarrow\quad
\#\Sha(E/\mathbf Q)[p^\infty]<\infty .
$$
The normalization of $b_p$ uses the fixed bases and the chosen normalization of the diagonal class; under a change of the latter, both sides of the evaluation identity scale. Choose once an $A$ in the positive-probability event for **all** large $p$. Then the valuations of the two vectors $\kappa_p([c_i,A^2])$ (with respect to the original integral lattices and the valuation of the coefficient field extending $v_p$) have minimum exactly $v_p(b_p)$, including $+\infty$ for zero. Thus one fixed $11$-Frobenius and the same two real involutions read the full specialization factor without extra integral loss simultaneously. The statement for Haar-almost every $A$ gives the same conclusion with finitely many additional exceptions depending on $A$.

There is also an exact obstruction to treating (1) as a function of just the prime $11$ or its unbased Artin conjugacy class. For any prescribed pair of integral output values in the two negative lines at each of the large $p$, the surjectivity and the affine isomorphisms in (2)–(3) give a single $j$ realizing the entire array. In particular one can make all the normalized evaluations zero, or primitive everywhere, by varying the prolongation while keeping the underlying prime, its linear Euler factor and the real involutions fixed. A comparison with the nonzero R2624 trace would have to retain this global path information or introduce an independent normalization for the diagonal class. The calculation does not give nonvanishing of $b_p$.

## Arithmetic inputs

The large-prime Kummer assertion, the positive-density choice of the classical triple, Castella's fine-line theorem and its hypotheses are recorded with primary references in [R2628](../notes/2026-12-12-one-fixed-galois-evaluation-for-the-fine-diagonal-class-and-the-trace-free-cm-adjoint.md). The Frobenius identities used here are the ordinary and inert CM descriptions in the given rational CM curve. The probability concerns conjugated Frobenius lifts and counts no new rational primes.
