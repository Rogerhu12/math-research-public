# R2400 — Minimum-discriminant CM fields attain the sharp universal splitting distance and the usual corank is its Hausdorff dimension doubled

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-minimum-discriminant-cm-fields-attain-the-sharp-universal-splitting-distance-and-the-usual-corank-is-its-hausdorff-dimension-doubled.md)。以下保留全部证明正文。

# Minimum-discriminant CM fields attain the sharp universal splitting distance and the usual corank is its Hausdorff dimension doubled

Use $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, a good split $p>37$, and the tree of [R2372](../notes/2026-12-12-the-minimum-discriminant-affine-cm-field-tree-has-exactly-p-to-the-usual-corank-infinitely-prolongable-children.md). Its depth-$m$ fields have degree $n=p^m$ over $K$, linear resolvent $F_m=K(E[\pi^m])$, prescribed scalar conjugation character, and the common minimal discriminant $\prod_{j=1}^m\mathfrak d(F_j/K)$. For two of these fields, let their splitting distance be the natural density of finite primes of $K$ where the multisets of residue degrees differ. The finitely many ramified places can be omitted.

Let $T,T'$ be distinct at depth $m$, and let $b$ be their last common depth, with $b=0$ allowed. Their exact splitting distance is
$$
            \delta_{b,m}=\frac{2p^{1-2b}}{p^3-1}
                                      \big(1-p^{-3(m-b)}\big).            \tag{1}
$$
In particular, two different fields over the same parent have distance exactly $2/n^2$. This is the smallest splitting distance possible for *any* two degree-$n$ number fields over a common number field whose permutation characters differ. Among the present fields equality characterizes having the same parent. On the infinitely prolongable paths, the natural density of primes that distinguish the two paths at some finite stage is an ultrametric. Its Hausdorff dimension is exactly
$$
                      \tfrac12\operatorname{corank}_{\mathbf Z_p}
                                      \Sha(E/\mathbf Q)[p^\infty].        \tag{2}
$$
Thus the whole usual primary group is finite precisely when the path space has dimension zero. A family of permanent children over one nontrivial parent has a stronger structure: its exact affine dependencies can be recovered from the densities of simultaneous complete splitting.

## The common translation group

Let $R=\mathbf Z/p^m$. By R2372 the two fields correspond to two surjective homomorphisms $\lambda_1,\lambda_2:C\to R$ from the same ordinary scalar class module, each taken up to scaling by a unit. The joint translation group over $F_m$ is the image $U$ of $(\lambda_1,\lambda_2)$ in $R^2$, by class field theory. Write $\lambda_2(\ker\lambda_1)=p^e R$. The image is the fiber product of its two projections over $R/p^eR$: modulo $p^e$ the second coordinate is a multiple of the first, by a unit if $e>0$, and every lift satisfying this congruence occurs. No larger $e$ can give such a congruence. Thus $e=b$ by the characterization of fields at common lower depths; after rescaling,
$$
                     U=\{(x,y)\in R^2:x\equiv y\bmod p^b\}.
$$

The image in the product affine representation is conjugate by translations to $U\rtimes R^\times$ with diagonally embedded scalars. Indeed choose a lift of the scalar $-1$ and translate the origins so that this lift has zero translation. Commuting it with any element of the image having translation vector $z$ gives translation $\pm2z\in U$. Hence $z\in U$, since $p$ is odd. The fibers of the projection onto the scalar group therefore have exactly all the translations in $U$. For the Chebotarev computation the pair acts on its two sets of $p^m$ points by
$$
                          z\longmapsto az+x,\qquad z\longmapsto az+y ,
$$
with $a$ uniform on $R^\times$ and $(x,y)$ independently uniform on $U$. Cycle types do not depend on the choices of origins or on the unit rescaling.

## Counting complete residue-degree multisets

Put $k=\min(m,v_p(a-1))$, interpreting $k=m$ for $a=1$. If $x$ is divisible by $p^k$, translation conjugates the first permutation to multiplication by $a$, a permutation with fixed points. If $v_p(x)=t<k$, the displacement from any $z$ has exact valuation $t$. Here $a\equiv1\bmod p$; after $j$ iterations the displacement is multiplied by $1+a+\cdots+a^{j-1}$ of valuation $v_p(j)$, with the same identity for $a=1$. Every cycle has length $p^{m-t}$. It follows that the cycle types differ exactly when $\min(k,v_p(x))\ne\min(k,v_p(y))$. This includes differences invisible to the number of fixed points alone.

For $k\le b$ the minima always coincide. For $k>b$ they may differ only if $p^b$ divides $x$, an event of probability $p^{-b}$. Conditional on it, $x/p^b$ and $y/p^b$ are independent modulo $p^{m-b}$. For $h=k-b$ the probabilities of the individual truncated valuations are $(1-p^{-1})p^{-u}$ for $0\le u<h$ and $p^{-h}$ at $u=h$. The probability that the two truncated valuations differ is
$$
                     \frac{2}{p+1}(1-p^{-2h}).
$$
The probability that the scalar is $1\bmod p^{b+1}$ is $1/\varphi(p^{b+1})$. Conditional on that event, with $L=m-b$, the distribution of $h$ has mass $(1-p^{-1})p^{1-i}$ at $i<L$, $1\le i$, and $p^{1-L}$ at $i=L$. Hence
$$
                  \mathbf E(p^{-2h})=\frac{1+(p+1)p^{1-3L}}{p^2+p+1}.
$$
Multiplying the preceding probabilities gives (1). For $L=1$ the result is $2/p^{2m}$, and for $L>1$ it is strictly larger, as is also immediate by moving the common ancestor back one level in (1).

For the universal lower bound take a common finite Galois closure of two degree-$n$ fields and let $\chi,\chi'$ be their permutation characters. If $\chi\ne\chi'$, the nonzero virtual character $\chi-\chi'$ has squared norm at least $2$. Otherwise it would be plus or minus a single irreducible character with multiplicity one, impossible since its degree is zero. On every group element the two fixed-point counts both lie in $[0,n]$. Therefore the proportion of elements where they differ is at least $2/n^2$. Distinct counts imply distinct cycle types. Chebotarev proves the assertion for prime splitting. Arithmetically equivalent fields are outside this lower bound. Our same-parent fields realize equality for the full cycle type, even though their discriminants agree.

## Simultaneous complete splitting recovers the affine geometry

Fix a parent at depth $m-1\ge1$ which lies on an infinite path, and put $s=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. There are exactly $p^s$ infinitely prolongable children at depth $m$. Normalize a primitive integral character $\lambda_0:C\to\mathbf Z_p$ along the path and complete it to a basis $\lambda_0,\phi_1,\ldots,\phi_s$ of the integral dual of $C$. By R2372 the children are parameterized by $a\in\mathbf F_p^s$ with characters
$$
                   \lambda_0+p^{m-1}\sum_i a_i\phi_i\bmod p^m.
$$
Over $F_m$ the evaluations of $\lambda_0\bmod p^m$ and of the $\phi_i\bmod p$ are uniform and independent in $R\times\mathbf F_p^s$, since these form part of free coordinates on $C$. As in the common translation argument they can be taken independent of the scalar in the joint Galois group after choices of origins.

Write $x_0$ for the first translation and $u$ for the remaining vector. For a place to distinguish any of the children its scalar must be $1\bmod p^m$ and $x_0$ must be in $p^{m-1}R$. Outside this event all children have identical cycle type by the valuation test. Within it, put $z=x_0/p^{m-1}\bmod p$. The tuple $(z,u)$ is uniform on $\mathbf F_p^{1+s}$. A child splits completely exactly when
$$
                               z+u\cdot a=0 .
$$
At the other children the prime has $p^{m-1}$ factors of residue degree $p$. If $u=0$ then either all children split completely or none does. If $u\ne0$ the split children are a single affine hyperplane. Every prescribed hyperplane occurs as exactly the subset of split children on a set of absolute density
$$
                                 p^{-(2m+s-1)}.                          \tag{3}
$$
Indeed the ambient event has density $p^{-(m-1)}/\varphi(p^m)$, and exactly $p-1$ of the $p^{1+s}$ pairs determine that hyperplane. Thus the union of places distinguishing some pair of permanent children has density $(1-p^{-s})/[p^{2m-2}(p-1)]$, while every individual pair differs at exactly $2/p^{2m}$ of the primes.

More generally, for a nonempty set of these children whose parameters span an affine space of dimension $h$, the density of simultaneous complete splitting is
$$
                               \frac{1}{p^{2m-2}(p-1)p^{h+1}}.          \tag{4}
$$
The affine conditions on $(z,u)$ then have rank $h+1$. Complete splitting of even one child already forces the ambient scalar and divisibility event. This proves (4) and the recovery of affine dimensions without choosing a basis in the observed splitting data. When $s=0$ there is a single child, and (4) has the expected value $1/[p^m\varphi(p^m)]$.

## Infinite paths and the density metric

Two distinct infinite paths have a last common depth $b$. The set of places distinguishing their degree-$p^m$ layers increases with $m$: equality of the upper cycle types implies equality of the lower types by the same truncated-valuation test (or directly by reduction of these affine permutations). Once $a\not\equiv1\bmod p^m$, further lifting cannot distinguish two paths whose types agree at depth $m$, since $v_p(a-1)<m$ already fixes the valuation cutoff. The upper density of the possible untested tail is therefore at most $1/\varphi(p^m)$ by the bare linear division field. This proves existence of the natural density in the infinite comparison and gives its value
$$
                              \delta_{b,\infty}
                                  =\frac{2p}{p^3-1}\,p^{-2b}.            \tag{5}
$$
Equal paths have distance zero. The common-prefix rule proves the ultrametric inequality.

The path space is the primitive integral dual of the free quotient $\mathbf Z_p^{1+s}$ of $C$, modulo multiplication by $\mathbf Z_p^\times$. Finite torsion gives no infinite paths. For $s>0$ it has finitely many balls at level one and each such ball has exactly $p^s$ child balls at every later level. A ball at depth $b$ has diameter equal to the positive constant in (5) times $p^{-2b}$. Covering by all level-$b$ balls gives upper Hausdorff dimension $s/2$. For the reverse inequality distribute probability equally among the first-level balls and then equally among the $p^s$ children at each step. A ball of that diameter has mass bounded by a constant times its diameter to the power $s/2$. The same bound for intermediate radii follows by the fixed ratio of scales; the mass distribution bound gives lower dimension $s/2$. For $s=0$ the space is a singleton. This proves (2). The goal would follow from a bound below one on this dimension for infinitely many study primes, since $s$ is even. The common discriminant and the sharp pairwise distance by themselves do not bound the number of independent paths.
