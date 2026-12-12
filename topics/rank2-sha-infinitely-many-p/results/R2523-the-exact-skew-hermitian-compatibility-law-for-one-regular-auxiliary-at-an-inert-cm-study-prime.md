# R2523 — The exact skew-Hermitian compatibility law for one regular auxiliary at an inert CM study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-skew-hermitian-compatibility-law-for-one-regular-auxiliary-at-an-inert-cm-study-prime.md)。以下保留全部证明正文。

# The exact skew-Hermitian compatibility law for one regular auxiliary at an inert CM study prime

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $r$ be a sufficiently large inert study prime, $k=\mathbf F_{r^2}$ and $\sigma(a)=a^r$. Retain the global and strict CM complexes, one-sided auxiliary characters, and finite family of strict subsets of [the simultaneous split calculation](../notes/2026-12-12-one-regular-auxiliary-prime-realizes-every-compatible-split-cm-bockstein-matrix-simultaneously.md). Its global spaces on the two sides are $W_I\subset H^1(K,V)$ and $U_I\subset H^1(K,V')$ for a residual CM line $V$ and its $k$-linear Tate dual $V'=V^*(1)$. Here the norm of the CM character is cyclotomic. Fix a basis on the CM line and a primitive $r$th root for the Tate coordinate. The dual basis identifies $V'$ with the $\sigma$-twist of $V$, since its character is the $\sigma$-conjugate of the character on $V$. In these coordinates the evaluated pairing of $x$ and $\bar y$ has coefficient $x\,\sigma(y)$ in $k(1)$. The bar in tensor arguments denotes passage to the conjugate space, and $\sigma$ fixes the chosen $\mathbf F_r(1)$ coordinate.

Put $X=\sum_I W_I$, $Y=\sum_I U_I$, $M=X+\bar Y\subset H^1(K,V)$ and
$$
       D=\sum_I W_I\otimes_k U_I\subset M\otimes_k\bar M,\qquad
       \tau(x\otimes\bar y)=y\otimes\bar x.
$$
The map $\tau$ is semilinear with $\tau^2=1$. Normalize the residue logarithms and common singular-first local sign as in the split calculation, using the specified Tate coordinate. There is a fixed finite set of old places, which may be enlarged at will, with the following result. Among all regular one-sided prime ideals with order-$r$ auxiliary character locally zero on that set, the simultaneous first-order matrices on the stated complexes are exactly the restrictions of skew-Hermitian forms on $M$. Equivalently a tuple must factor linearly through $D$ and its functional $\lambda:D\to k$ must satisfy
$$
               \lambda(t)=-\sigma\big(\lambda(\tau t)\big)
                              \qquad(t\in D\cap\tau D).                 \tag{1}
$$
Every allowed tuple occurs at infinitely many individual oriented degree-one primes whose tame circle has order divisible by any prescribed $r^b$. All strict boundary columns vanish. In particular if $D\cap\tau D=0$ there is no additional condition; on a full square stable under transposition the restriction is genuinely skew-Hermitian over $\mathbf F_r$. This determines the attainable matrices before taking their $k$-linear span.

## The even part of the primitive is a global Kummer character

Choose a $k$-linear cocycle section on all of $M$ and its conjugate on $\bar M$. As in the split calculation, the cup product of each tensor in $D$ is locally trivial, and the Brauer local-global injection gives a $k$-linear assignment $t\mapsto f(t)$ of finite continuous primitives in $k(1)$ with $df(t)=\operatorname{cup}(t)$. Include their ramified places, those of the coefficient characters and cocycles, the study places and the prescribed places in a finite set $\Sigma$. At the oriented regular prime, normalize the cocycle section linearly to vanish on its Frobenius $\gamma$; the auxiliary prime has action $-1$ on $V,V'$ and trivial action on $\mu_{r^b}$. Correct the primitives by the cup coboundary formula. No new places of ramification enter, since all the coefficient and cocycle transformations already factor through the old finite quotient. The compact cup calculation gives the simultaneous functional by $t\mapsto f(t)(\gamma)$ after the common orientation choice. In particular necessity of linear factorization through $D$ uses the same primitive on every fiber.

For a pure tensor $t=x\otimes\bar y$ of the whole ambient tensor product define the one-cochain
$$
                              g(t)(h)=x(h)\sigma(y(h)).
$$
The product of the two coefficient characters is cyclotomic, so the cocycle law for $x,y$ gives
$$
               d g(t)=-\operatorname{cup}(t)
                                -\sigma(\operatorname{cup}(\tau t)).
$$
Both sides are $k$-linear in $t$. Thus for $t\in D\cap\tau D$ the cochain
$$
                        f(t)+\sigma(f(\tau t))+g(t)                     \tag{2}
$$
is a global degree-one cocycle in $k(1)$, unramified off $\Sigma$. By Kummer theory it is a $k$-linear combination of the classes of generators of the prime ideals of $\Sigma$. Indeed away from $\Sigma$ all valuations of a representative are multiples of $r$, and $K$ has class number one and unit group of order six. Local triviality of the auxiliary character at the old places says that the residue logarithm of each such generator at the auxiliary prime is zero: the class-number-one ray character is the tame character of its principal generator there, up to the common reciprocity sign. Thus after adjoining the $r$th roots of the generators the oriented Frobenius fixes those roots. It also fixes $\mu_r$. Consequently (2) evaluates to zero on $\gamma$, including the possible coboundary of a Kummer representative. The normalized cocycles give $g(t)(\gamma)=0$. This proves (1) for the actual matrix.

A functional satisfying (1) extends to a skew-Hermitian form on $M$. On $D+\tau D$ set its value on $\tau t$ to $-\sigma(\lambda(t))$ for $t\in D$; (1) gives agreement on the intersection. Extend $k$-linearly from this sum to the entire tensor product and replace the extension $a$ by $(a-\sigma a\tau)/2$. Its restriction is unchanged. This also proves the equivalence of the two forms of the criterion.

## A single Frobenius with the prescribed skew-Hermitian restriction

Put $B_0=K(E[r],\mu_{r^b})$, and form $B$ by adjoining the indicated $r$th roots, including conjugates if necessary. As in the [original rectangular proof](../notes/2026-12-12-full-rectangular-tame-tangents-for-the-global-cm-complex-and-the-strict-fiber-at-an-anomalous-place.md), the scalar acting by $-1$ on the CM line and trivially on the cyclotomic and radical data gives injective restriction of $M$ to $G_B$. Choose a lift $\gamma$ of that action and use the preceding normalizations there. Its initial functional satisfies (1) by the same Kummer argument.

Evaluation on $G_B$ is onto the *additive group* of $M^*$. Indeed the functions from a basis of $M$ are linearly independent over $k$, so the $k$-span of the image is full. The image is already stable under scalar multiplication by the residual CM character: conjugation by an element of $G_K$ scales every evaluation by that character, since $G_B$ is normal and the coefficient there is trivial. For all sufficiently large inert $r$ the CM image contains an element in $k\setminus\mathbf F_r$, by the large CM Cartan image. Such a scalar generates $k$ as an $\mathbf F_r$-algebra. The additive image is therefore a $k$-subspace and equals $M^*$. This argument applies to the merged space $M$, including overlaps between primal and conjugate dual classes.

For $\alpha,\beta\in M^*$ choose elements $h_1,h_2\in G_B$ with these evaluations. The commutator has zero evaluation in $M^*$, and (up to its order) changes the Frobenius primitive by the restriction of
$$
      (x,\bar y)\longmapsto
                \alpha(x)\sigma(\beta(y))-\beta(x)\sigma(\alpha(y)).
                                                                         \tag{3}
$$
Values add on products of these commutators by the cochain identity. In any basis of $M^*$ the forms (3) generate the full additive group of skew-Hermitian matrices. Two distinct basis functionals with an arbitrary scalar on the second furnish every allowed off-diagonal pair. Using one basis functional twice, the second time scaled by $a$, furnishes the diagonal entries $\sigma(a)-a$, which run over the trace-zero line. No scalar extension of the resulting matrix tuple is used.

Extend the difference between the desired and initial functionals to a skew-Hermitian form, write it as a sum of (3), and multiply $\gamma$ on the left by the product of the corresponding commutators. All the normalized evaluations and old radical actions are preserved. Chebotarev in a finite quotient then gives the asserted primes and simultaneous matrices, with the same orientation for every strict fiber. This finite-characteristic prescription controls auxiliary directions for each study prime; establishing nonvanishing at the original center for infinitely many different study primes is still open.
