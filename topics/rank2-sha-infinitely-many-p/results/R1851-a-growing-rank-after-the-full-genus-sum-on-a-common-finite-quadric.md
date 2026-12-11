# R1851 — A growing rank after the full genus sum on a common finite quadric

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-growing-rank-after-the-full-genus-sum-on-a-common-finite-quadric.md)。以下保留全部证明正文。

# A growing rank after the full genus sum on a common finite quadric

Use [the fixed-direction calculation](../notes/2026-12-11-isolating-one-logarithm-after-the-entire-norm-and-prime-shell-sums-at-a-fixed-direction.md), with $C$ allowed to increase by a fixed factor. We put the finitely many representatives $M_i$ in **one** rational quadratic space $V$, by isometries chosen once and for all independently of $p,u,q$. At every sufficiently large $q$ their completions coincide, with quadric of directions $X$. Take the matrix
$$
      H(P,t)=\sum_i\frac{H(M_i,P,u,t)}{|\mathrm O(M_i)|},
         \qquad P\in X,\qquad t\in\mathbf F_q^\times/\{\pm1\}.       \tag{1}
$$
Every norm vector, old prime vector, marking and logarithm in the indicated direction and label is included. We prove that one can fix the representatives so that for every sufficiently large $p$, a prime $u$ in the stated progression in $(Cp,2Cp)$ and all sufficiently large admissible $q$ depending on $p,u$,
$$
             \boxed{\displaystyle
                   \operatorname{rank}_{\overline{\mathbf F}_p}H
                            \gg_{p,u,\epsilon} q^{1/2-\epsilon}.}                    \tag{2}
$$
This holds for every $\epsilon>0$. In particular it holds with $q$ restricted by any further conditions leaving it unbounded at that $p,u$.

The sum of **all** rows, multiplied by $16$, is the original coefficient at $qu$ decomposed by the old integer $n\bmod q$ up to sign. It is independent of the representatives and must vanish under $\dim\operatorname{Sel}_p(E/\mathbf Q)\ge3$. The rank depends on how the directions are identified before this last trace.

## 1. One prime vector exclusive to a class

Use $M_1=M_*$ from [the one-vector construction](../notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md). Identify the rational spaces by the local-global theorem. At one fixed odd good prime $s$ choose an isotropic residual line $U$ of $M_1$ and its $s$-neighbor. Arrange that **every** other representative has this neighbor as its $s$-completion. This is possible by rational orthogonal approximation at one place. Indeed the local isometry taking a given completion to the neighbor is a product of reflections in nonisotropic vectors, and approximating the reflecting vectors rationally suffices since the desired lattice condition is open. Fix these choices permanently. Away from finitely many primes the completions then agree. Fix an integer $D_0>0$ such that
$$
                      D_0 M_i\subset M_1\quad\text{for all }i .
$$

For all large $p$ there exists $e\in R_{M_1}(p)$ with $B(e,U)\ne0\bmod s$. In fact for the normalized prime lattice $M_1'$ with form $Q_M/a$ this can be prescribed at $s$ for each unit $p\bmod s$. In a hyperbolic plane through $U$ choose the opposite coordinate nonzero and solve for the first one to get the required norm. The prime coefficient in this coset is $\gg p$. For detail the unsliced normalized lattice already has a locally represented unit target $p$ and a linear main term by [the shell count](../notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md). Restriction to that single nonsingular class only changes the local factor at $s$ in the genus integral. The fraction is the reciprocal of the number of vectors of the prescribed norm modulo $s$, by smooth lifting. The theta difference from the corresponding genus average is cuspidal at fixed level and contributes $O_s(\sqrt p)$ by the same weight-two argument. This proves existence. This $e$ lies in none of the other $M_i$, as every common vector would be perpendicular to $U$ modulo $s$.

## 2. Simultaneous exclusions

Fix such a pair $\{\pm e\}$ in $M_1$. The local calculation of [the full span argument](../notes/2026-12-11-full-four-dimensional-span-at-one-arbitrarily-prescribed-large-prime-in-a-fixed-progression.md) gives nonconstant entries at its circle, for example by testing on a vector with nonzero diagonal residue. For any bounded list of extra plane sections, the separation calculation applied to this **one** circle gives $\gg_{p,u}q$ directions off the list at which $K_e(P)\ne0$. Here the bound on the list may depend on $p,u$. We specify the list before applying the calculation.

For a common direction $P$ write $T_i=(M_i)_P$ for the receiving lattices, with common reverse line $P^*$ at $q$. We have $D_0T_i\subset T_1$ since $q\nmid D_0$ and all the neighbor operations at $q$ are identical. Thus in any representative for $T_1$, all candidate vectors of norm $u$ across the $T_i$ belong to one finite set of rational vectors in $D_0^{-1}T_1$. The reduction $q b\bmod qM_{1,q}=c_b d$ for $d$ generating $P$ uses the **same** functional $c_b$ on the common local neighbor at $q$. Its kernel is $(P^*)^\perp$.

Exclude all prime-vector circles in the original lattices. Exclude also the sections perpendicular to all nonzero vectors of $M_1$ of norm at most $4u$, so the $c_b$ on the norm-$u$ vectors of $T_1$ are nonzero and distinct up to sign except for opposite vectors. For any other prime pair $e'$ in any $M_i$ impose the degree-six exclusions from Section 2 of the fixed-direction calculation. In these exclusions the three independent $b_j$ are in the representative for $T_1$, while the witnesses $b'_j$ can now come from the whole finite rational set just described. Clearing denominators poses no problem since $q$ can be taken sufficiently large after $u$. The leading Gram determinant is positive as before. The normals $e-\lambda e'$ give proper sections since $e'$ is not proportional to $e$. Indeed equal norms would force equality up to sign and this has been excluded in Section 1.

Consequently for every other pair $e'$ at most twelve norm-$u$ vectors $b\in T_1$ have any collision of labels with this pair, including collisions across different lattice classes. To see this directly, three independent such vectors would have witnesses satisfying
$$
    c_{b_j'}=\lambda c_{b_j},\qquad
    \lambda=B(e,d)/B(e',d)
$$
after changing signs. The three differences $b'_j-\lambda b_j$ would then lie in the three-space of polar rank two at $P^*$, forcing the excluded determinant zero. Thus the exceptional vectors lie in a rational plane, and the prime representation bound gives twelve. The total loss is $O_{\mathcal G}(p)$ because the class list is fixed.

Now choose the $\gg_{p,u}q$ directions where $K_e(P)\ne0$ off these exclusions. Exactly as in the fixed-direction calculation there are $\gg u$ surviving norm-$u$ vectors $b\in T_1$ with a prescribed unit marking on $qb$ and with $K_e(P)(b)\ne0$. We have increased $C$ to absorb the collision loss for all classes. Each such sign pair has a distinct nonzero entry of (1), with the original mass. The other classes have no terms in that entry.

## 3. Three labels bound the number of directions

Let $S$ be the set of columns containing a nonzero entry of (1). For each of the successful directions choose three surviving vectors $b_j$ linearly independent over $\mathbf Q$. They exist since the surviving set has more than twelve vectors. Identify $T_1$ with a representative in the fixed genus. There are boundedly many choices of this representative and of the ordered triple, depending only on $u$. For $q$ large all these triples remain independent modulo $q$.

The corresponding three labels $t_j\in S$ determine the projective triple
$$
            [c_{b_1}:c_{b_2}:c_{b_3}]
                         =[\,\pm t_1:\pm t_2:\pm t_3\,]
$$
up to finitely many signs, since all three have the same multiplier $B(e,d)/(2a)$. The three polar evaluations on the reverse line $P^*$ are proportional to these coordinates. Their prescribed ratios cut out a projective line, by independence of the three vectors. A nonsplit quadric in four dimensions contains no rational projective line, so there are at most two possible reverse directions. A representative with reverse direction recovers the first lattice as its neighbor. Identifying that lattice with $M_1$ has at most $|\mathrm O(M_1)|$ choices and recovers $P$. Thus
$$
                          q\ll_{p,u} |S|^3 .
$$

## 4. Two labels and the integral reverse vector

In fact two labels suffice with a divisor bound. Retain two of the independent surviving vectors. For each successful direction let $h=q e$ in $T_1$. This is integral there since it belongs to $qM_1$, and its nonzero reduction spans the reverse line because $e$ is not perpendicular to $P$ modulo $q$. After identifying the receiving lattice with a representative $T$, our constraints are
$
     Q_T(h)=apq^2,\qquad
           B_T(h,b_j)=2a n_j,\qquad n_j\equiv\pm t_j\bmod q
                             \quad(j=1,2).
$
The integers $n_j$ here are the actual old labels $B(e,qb_j)/(2a)$. Cauchy–Schwarz gives $|n_j|\le q\sqrt{pu/a}$. Thus the two residue labels have $O_{p,u}(1)$ possible lifts as a pair, uniformly in $q$.

For a fixed ordered pair of receiving vectors and given lifts the two independent linear equations leave a translate of a fixed rank-two lattice, if solvable. The component orthogonal to this rank-two space is determined by the two equations with denominators dividing the fixed Gram determinant of the pair. Subtracting this component and clearing the determinant gives an injection into vectors in the fixed rank-two lattice of an integral norm $O_{p,u}(q^2)$. Positivity and the binary divisor bound of Section 3 of the fixed-direction calculation give $O_{p,u,\epsilon}(q^{2\epsilon})$ possibilities, including zero. Each $h$ recovers $P^*$, hence only boundedly many choices of $P$ as above. This proves
$
                       q\ll_{p,u,\epsilon} |S|^2 q^{2\epsilon}.
$

Each row has support bounded independently of $q$, since there are finitely many original prime vectors at fixed $p$ and finitely many norm-$u$ vectors in every receiving representative. A row basis must cover $S$. This proves (2), and the argument persists after deleting any $o_{p,u}(q)$ directions. Even this rank bound does not decide whether the particular vector of all ones is in the left kernel.
