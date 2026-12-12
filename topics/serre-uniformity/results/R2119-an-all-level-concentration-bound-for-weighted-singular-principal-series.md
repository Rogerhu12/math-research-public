# An all-level concentration bound for weighted singular principal series

**Theorem (proved).** Use the five families in [the simultaneous inversion theorem](R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md), with **every** sufficiently large $p\equiv2\bmod3$. Work at one joint place over three with all conjugate systems. For each primitive $\alpha$ distribute nonnegative weights of total at most one over its irreducible residual systems. We allow repetitions and completely unrelated weights for different $\alpha$. For a prime $q\nmid6p$ let $D(q)$ be the sum over all $\alpha$ of the weights of systems failing (2) of that theorem. For
$$
                         (\log p)^2\le y\le p
$$
the relative density of $D(q)\ge y$ in **any** nonempty Chebotarev condition from a finite solvable Galois extension is at most
$$
                   \exp(-c y\log y/\log p)                            \tag{1}
$$
for an absolute $c>0$. One may include reducible systems too if conditioning on $q\not\equiv\pm1\bmod p$ in addition, whenever the combined condition is nonempty. They never occur in the four families with dyadic ramification.

## 1. A single projective field

Put $m=(p-1)/2$, $n=m+1$, and let $h$ be the least positive exponent with $3^h\equiv\pm1\bmod m$. By §1 of the cited theorem each irreducible system has projective image $\mathrm{PSL}_2$ or $\mathrm{PGL}_2$ over $\mathbf F_Q$, $Q=3^j$, $h\mid j$. Enlarge the bad event to the projective trace invariant lying in
$$
              \{0\}\ \cup\ \{\pm(z+z^{-1})^2:z^{2n}=1\}.
$$
If a value in the second set belongs to $\mathbf F_Q$, then $z^2+z^{-2}\in\mathbf F_Q$. Hence the order of $z^2$ divides $\gcd(n,Q+1)$ or $\gcd(n,Q-1)$. Write $Q=km+\epsilon$, $\epsilon=\pm1$, $k\ge1$. For $\delta=\pm1$,
$$
              \gcd(n,Q+\delta)\mid k-\epsilon-\delta.
$$
The right side could vanish only for $k=2,\epsilon=\delta=1$, giving $Q=p$, impossible. Thus the number of possible invariant values in $\mathbf F_Q$ is $O(\min(p,Q/p))$. By the projective matrix count of the cited theorem, even on a fixed coset of the simple subgroup the bad proportion is
$$
                         O(\min(1/p,p/3^h)).                         \tag{2}
$$

## 2. Independence across orbits

Partition the labels $\alpha$ according to the orbit of $\alpha^2$ under cubing and inversion. Each class contains at most $4h$ labels. We prove that the enlarged events belonging to different classes are independent after suitable conditioning, without any assertion of independence inside a class.

Take the given solvable extension and adjoin all quadratic quotient fields of the projective images. Call the resulting finite solvable extension $L$. In the product of the projective groups the image of $G_L$ projects onto the simple derived group in every factor and is contained in their product. Surjectivity holds because every quotient lost is solvable. A subgroup of a finite product of nonabelian simple groups surjecting to each is a product of diagonal simple factors up to isomorphisms. Indeed induct on the number of coordinates: the kernel over the preceding coordinates projects to a normal subgroup of the last group; if trivial, a surjection from the preceding product to the last group uses exactly one factor, since the factor images are commuting normal subgroups.

Suppose two coordinates are joined diagonally. Their field sizes agree by the group orders. The isomorphism between their simple groups is projective conjugation followed by a field automorphism. Here is a direct justification. The Sylow three-subgroups correspond to points of the projective line by their unique fixed points, so an automorphism is realized by a permutation of the line normalizing the simple group in its faithful action. After a projectivity make the permutation fix $\infty,0,1$. Normalizing translations makes it additive on the affine line. Normalizing the two-point stabilizer makes it satisfy $f(ax)=f(a)f(x)$ for squares $a$. Every field element is a sum of two squares by the cardinality of the set of squares including zero. Thus $f$ is a field automorphism. Also the centralizer of the simple group in the projective group is trivial: a commuting permutation fixes the unique common fixed point of each point stabilizer.

Since $G_L$ is normal, conjugation by every element of $G_{\mathbf Q}$ respects the diagonal relation on these two coordinates. The trivial centralizer therefore identifies the two full projective representations up to the same projectivity and field automorphism. On tame inertia at $p$ their eigenvalue ratios must agree up to a power of three and inversion. These ratios are exactly $\alpha^2$ up to inversion, with a common choice of reciprocity. Consequently no diagonal joins different classes. In each fibre over a fixed element of $\operatorname{Gal}(L/\mathbf Q)$ the projective coordinates are uniform on a translate of this product of diagonal groups. The required independence across classes follows. The counts in individual fibres are only used after summing over conjugacy-invariant conditions.

## 3. The tail bound

Let $Y_i$ be the enlarged bad weight for class $i$ of size $s_i$. Conditionally as above, $0\le Y_i\le s_i\le4h$ and
$$
                     \mathbf E Y_i\ll s_i\min(p^{-1},p3^{-h}).
$$
For $\lambda=(\log y)/(64\log p)$, the inequality $e^{\lambda z}-1\le\lambda z e^{4h\lambda}$ on this interval gives
$$
 \log\mathbf E\exp(\lambda\textstyle\sum_i Y_i)
      \ll \lambda\,\min(1,p^2 3^{-h})e^{4h\lambda}
      \ll \lambda y^{1/4}.
$$
For the last bound, the right side before estimation increases up to $h=2\log_3 p$ and decreases thereafter, since $4\lambda<\log3$. Exponential Markov gives (1), since $\sum_i Y_i\ge D(q)$. All estimates hold in every fibre. Averaging and Chebotarev prove the density statement. For reducible systems use §1 of the cited theorem, with the cyclotomic field of order $p$ included in the solvable extension.

In particular any polynomial number of weight assignments, fixed before taking Frobenius, admit a common set with exceptional density smaller than every negative power of $p$ at $y=(\log p)^2$. This bounds the **weight** of failing systems there and need not give simultaneous inversion on every system.
