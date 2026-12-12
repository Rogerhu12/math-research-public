# R2519 — One regular auxiliary prime realizes every compatible split CM Bockstein matrix simultaneously

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-regular-auxiliary-prime-realizes-every-compatible-split-cm-bockstein-matrix-simultaneously.md)。以下保留全部证明正文。

# One regular auxiliary prime realizes every compatible split CM Bockstein matrix simultaneously

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $r$ be a sufficiently large split study prime. Fix one residual CM line $V$ over $k=\mathbf F_r$ and put $V'=V^*(1)$. Work over $K$ with the one-sided ray characters of the [rectangular tangent calculation](../notes/2026-12-12-full-rectangular-tame-tangents-for-the-global-cm-complex-and-the-strict-fiber-at-an-anomalous-place.md). Fix a finite set $S$ of anomalous good places prime to $r$ where both residual characters are trivial; it may contain both places of any number of split rational primes. For each member $I$ of a finite family of subsets of $S$, impose the strict condition at $I$, the unramified condition at $S\setminus I$, and retain the original global complex with no local condition at the study places. The empty subset gives the global complex. Use its actual remaining bad-place conditions throughout.

Write $W_I$ for the image of the residual first cohomology in global $H^1(K,V)$, and $U_I$ for the image of the dual second cohomology under compact duality in $H^1(K,V')$. Put
$$
 X=\sum_I W_I,\qquad Y=\sum_I U_I,\qquad
             D=\sum_I W_I\otimes_k U_I\ \subset X\otimes_k Y.             \tag{1}
$$
The maps $H^2(\bar C_I)^*\to H^1(K,V')$ are injective. Indeed the only strict conditions on that dual side already come from the original unrestricted study places, with zero local invariants; imposing primal strictness gives a relaxed dual condition. Equivalently apply the localization triangle of the rectangular calculation at each of the finitely many places. The kernel of the primal map to $W_I$ consists of the boundary columns from the local $H^0$'s at $I$.

For every $\lambda\in D^*$, every prescribed cyclic depth $b\ge1$, and every finite set of exclusions there are infinitely many individual regular prime ideals $\mathfrak l$ of degree one, above split rational primes $\ell\equiv1\bmod r^b$, with the following property. A single one-sided auxiliary character at $\mathfrak l$, with its order-$r$ direction trivial at every prescribed old place, has first-order Bockstein on every $\bar C_I$ simultaneously equal to
$$
     (x,z)\longmapsto\lambda(x\otimes z)
                      \qquad (x\in W_I,\ z\in U_I).                      \tag{2}
$$
It kills all boundary columns. A single choice of residue logarithm and orientation at the prime applies to the whole tuple. Hence tuples of matrices occur precisely when their linear functionals respect every relation among the summands in (1). This includes relations involving three or more summands. The prime, the residue logarithm, and its depth are allowed to depend on $r$.

## Common cochains on the tensor sum

Choose $k$-linear cocycle sections on $X$ and $Y$. The cup of every element of $D$ is locally trivial in degree two. At a strict place the corresponding first argument is locally zero, at a study place the dual argument is locally zero, and at unramified places the unramified degree-two group is zero. The finite old exceptions are treated as in the rectangular calculation. The assertion holds on sums by linearity, including when individual tensors in a basis of $X\otimes Y$ outside $D$ have nonzero global cup. By the Brauer local-global injection, choose a $k$-linear map $f:D\to C^1(K,k(1))$ such that
$$
                          d f(t)=\operatorname{cup}(t).                 \tag{3}
$$
The cochains for a basis factor through finite quotients. Enlarge the old set $\Sigma$ by their ramification and that of the cocycles. Also include the prescribed old places and $S$.

Set $B_0=K(E[r],\mu_{r^b})$ and adjoin the $r$th roots of generators of the prime ideals in $\Sigma$, with their conjugates, to obtain $B$. Take a lift $\gamma$ acting as $-1$ on both $V,V'$, trivially on $\mu_{r^b}$ and fixing the chosen radicals. Such a lift exists by the scalar and radical argument of the rectangular calculation. Linearly change the two cocycle sections by coboundaries so all evaluations at $\gamma$ vanish. Make the corresponding linear correction to (3) by the cup coboundary identity. The correction introduces no new ramification.

For a Frobenius with these normalized evaluations and the prescribed radical actions, the matrix on each strict fiber is evaluation of the same $f$ on that Frobenius and on its subspace $W_I\otimes U_I$. We recall why the identification is simultaneous. The global differential of the auxiliary character cupped with (3) is, up to the one cone sign, the obstruction paired with the dual cocycle. All old local contributions vanish because the character there is zero, even for a ramified dual class at a strict place. At the regular prime all normalized cocycles vanish on the local group: they are unramified and vanish on its Frobenius. There the compact correction is the tame--unramified local pairing with the value of $f(t)$ on this Frobenius. The scalar of that pairing is fixed by identifying the residue logarithm with one fixed nonzero tame generator in the coefficient coordinates. Changing the generator changes that scalar by an element of $k^\times$ for every entry together. Fix it to absorb the cone sign. The boundary columns have zero Bockstein by naturality with the constant local deformation. For any other individual regular auxiliary with old local character zero, normalize the cocycles on its own Frobenius by the same linear procedure. Thus its tuple also factors through (1).

## Prescribing one Frobenius

On $G_B$ the classes in $X,Y$ are homomorphisms into the two trivialized lines. Their joint evaluation is onto the underlying additive group
$$
                                X^*\oplus Y^*.                           \tag{4}
$$
In fact restriction to $G_{B_0}$ is injective on either space by the central scalar $-1$. A restricted class which vanishes further over $B$ would factor through the radical kernel. The chosen scalar acts trivially there by Kummer theory and by $-1$ on either coefficient, so such a class is zero. The characters on $V$ and $V'$ are distinct, and the two restricted spaces of functions on the normal subgroup have zero intersection. Hence no nonzero $k$-linear form on the target of (4) annihilates the image. This image is an additive subgroup; the splitting of the study prime gives $k=\mathbf F_r$, so it is already a $k$-vector subspace. This proves surjectivity as groups. The same argument does not supply this conclusion solely from linear spanning over a quadratic residue field.

Take any simple tensor $\alpha\otimes\beta\in X^*\otimes Y^*$. Using (4) choose $h_1,h_2\in G_B$ with respective evaluations $(\alpha,0)$ and $(0,\beta)$. Their commutator $h$ fixes all the old data and has zero evaluation in both cocycle spaces. On $G_B$ the coefficients $k(1)$ are trivial. Applying (3) on the commutator gives, up to the fixed convention for its order,
$$
                      f(\,\cdot\,)(h)=(\alpha\otimes\beta)|_D .
$$
Reversing the commutator provides the opposite sign. Values of $f$ add on products of these commutators, since the cup correction in (3) vanishes there. Left multiplication of $\gamma$ by such a product changes no normalized evaluation and translates the entire matrix tuple by the sum of the restrictions. Every functional on $D$ extends to $X\otimes Y$, and every such extension is a sum of simple tensors in $X^*\otimes Y^*$. Apply the translation to the difference between the desired $\lambda$ and the initial evaluation at $\gamma$. This gives one Frobenius element realizing (2). Chebotarev in a finite quotient for the cocycles, primitives and radicals supplies infinitely many oriented primes with that element, avoiding the exclusions. Taking a normal closure over $\mathbf Q$ and the element fixing $K$ gives the stated splitting of the rational prime. The tame circle at $\mathfrak l$ has the requested $r^b$ quotient.

For example a single regular auxiliary reproduces any prescribed linear combination of already constructed regular tangent tuples on the global complex and all its chosen strict fibers. This replacement retains the first-order data with their scalar and all mutual restrictions. It leaves open whether the unmodified ordinary center is simple for infinitely many different study primes.
