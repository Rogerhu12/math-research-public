# R3212 — The entire endomorphism algebra over the true anticyclotomic point field and the exact degree needed to transport a marked coefficient slot

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-entire-endomorphism-algebra-over-the-true-anticyclotomic-point-field-and-the-exact-degree-needed-to-transport-a-marked-coefficient-slot.md)。以下保留全部证明正文。

# The entire endomorphism algebra over the true anticyclotomic point field and the exact degree needed to transport a marked coefficient slot

Let $A$ be either genuine primitive ordinary modular quotient for the Artin or reference row, with $K=\mathbf Q(\sqrt{-3})$, $n=p-1$, $D=\mathbf Q(\mu_n)$, and $g=\varphi(n)$. Let $H_0$ kill the fixed old characters, let $H/H_0$ be the full tame $p$-ray field, and let $F_b/H_0$ be the ratio ray field of exact degree $(p-1)p^{b-1}$. As in the [minimal elliptic quotient fields](../notes/2026-12-13-the-two-minimal-elliptic-quotient-fields-of-the-original-ordinary-newforms-and-the-integral-cm-lattice-at-every-prime.md), $\operatorname{Gal}(H/H_0)=(\mathbf F_p^\times)^2$ with tame coordinate characters $x,y$. In the [geometric point descent](../notes/2026-12-13-each-actual-ordinary-modular-image-descends-after-cm-splitting-to-the-ring-class-conductor-of-its-single-horizontal-translation.md) the individual split images belong to the fixed elliptic power over $F_b$.

For any finite extension $Y/F_b$ in the chosen algebraic closure, put
$$
        h=[HF_b:HF_b\cap Y],\qquad k=\frac{\varphi(n)}{\varphi(h)},
             \qquad \mathbf Q(\mu_1)=\mathbf Q .
$$
The full rational endomorphism algebra of the **original quotient over $Y$** is
$$
     \operatorname{End}_Y^0(A)
             \simeq M_k\big(K\otimes_{\mathbf Q}\mathbf Q(\mu_h)\big).
                                                                         \tag{1}
$$
Its geometric simple factors up to $Y$-isogeny have dimension
$\varphi(h)/[K\cap\mathbf Q(\mu_h):\mathbf Q]$ in the following precise sense: put $e=[K\cap\mathbf Q(\mu_h):\mathbf Q]$. The $Y$-isogeny category gives $e$ distinct simple $Y$-factors, each of dimension $\varphi(h)/e$, each occurring $k$ times. Over an algebraic closure all factors split into powers of $E_1$. On the marked holomorphic geometric homomorphism lines, the target indices to which one line can have a nonzero matrix entry are exactly the $k$ units modulo $n$ congruent to its label modulo $h$. These entries are simultaneously available after scalar extension; the rational maps realize any one specified nonzero entry by descent of the linear space of intertwining maps. In particular
$$
                 k\le n/h=[HF_b\cap Y:F_b]\le[Y:F_b].                 \tag{2}
$$
Over the point field $F_b$ itself the answer is the commutative algebra $D\oplus D$ at every depth. An extension realizing transport between two specified labels $a,a'$ must have degree at least $n/\gcd(n,a-a')$, and the intermediate scalar extension of that degree inside $HF_b/F_b$ realizes it.

## The scalar centralizer

The intersection $H\cap F_b$ is $F_1$ because the higher ratio degree is a power of $p$, while $[H:H_0]$ is prime to $p$. Thus $\operatorname{Gal}(HF_b/F_b)=\{x=y\}$ has order $n$. Its subgroup remaining over $Y$ has order $h$; this assertion also holds for nonnormal $Y$ since $HF_b/F_b$ is Galois. Over $H$ all geometric homomorphisms $A\to E_1$ are defined, and form a $K$-space $W$ of dimension $g$. In a fixed complex embedding of the target $K$, its lines are indexed by $a\in(\mathbf Z/n)^\times$. Their characters are $x^a$ or $y^a$ according as $a$ fixes the CM type or reverses it, up to simultaneously inverting the homomorphism convention. This is the inducing-character calculation in the minimal fields result. They all restrict on the diagonal subgroup to $t^a$. On its subgroup of order $h$ they remain primitive characters of that order, and each of the $\varphi(h)$ possible characters occurs exactly $k$ times. Here reduction $(\mathbf Z/n)^\times\to(\mathbf Z/h)^\times$ is surjective.

A generator of the remaining scalar subgroup acts semisimply on $W$ with minimal polynomial over $K$ the product of all irreducible factors of $\Phi_h$, and the same multiplicity $k$ for every root. The $K$-algebra it generates is $K[T]/(\Phi_h)=K\otimes\mathbf Q(\mu_h)$. This is a product of $e$ copies of $K(\mu_h)$, each acting on a free module of rank $k$. The commutant on $W$ is therefore the right side of (1). The geometric endomorphism algebra acts on $W$ by precomposition and is the opposite of its full $K$-linear matrix algebra. Taking Galois invariants amounts to taking precisely this commutant; passing to the opposite matrix algebra preserves (1). The primitive matrix idempotents have geometric elliptic rank $\varphi(h)/e$, which proves the simple-factor assertion. The off-diagonal entry criterion follows by diagonalizing the scalar generator. The ratio $k$ is at most $n/h$ by the Euler product for $\varphi$. This proves (2). The degree claim for a specified pair follows by taking the largest surviving subgroup whose order divides $a-a'$.

## Integral implication over the original point field

In the case $h=n$, the coefficient diamonds and the geometric scalar $K$ give the whole algebra $D\otimes K=D\oplus D$. The [bounded-exponent splitting](../notes/2026-12-13-a-fixed-degree-three-depletion-splits-both-genuine-ordinary-modular-quotients-into-cm-elliptic-powers-with-uniformly-bounded-isogeny-exponent.md) gives the full scalar CM order on the integral $p$-adic lattice for all sufficiently large retained $p$. Since $p$ is split in $K$ and in $D$, each component of $(\mathcal O_D\otimes\mathcal O_K)\otimes\mathbf Z_p$ acts on a free rank-one $\mathbf Z_p$-summand of the Tate lattice. This also follows from the two inducing characters at every coefficient prime.

If a nonzero endomorphism $f$ over $F_b$ sends the marked ideal $\lambda T_pA$ into $pT_pA$, then each nonzero coordinate of $f$ in $D\oplus D$ is an algebraic integer divisible at every prime of $D$ over $p$ other than $\lambda$. Integrality follows from the characteristic polynomial on integral homology, and the divisibilities follow by taking the above local summands. Hence its maximal complex absolute value over all coordinates and embeddings is at least $p^{1-1/g}$. The same argument with $d$ prescribed slots gives $p^{1-d/g}$. All complex embeddings of each coordinate appear on the first homology. In particular allowing an arbitrary actual $F_b$-endomorphism leaves the universal cost from the [small diamond computation](../notes/2026-12-13-small-genuine-diamond-operators-cut-out-the-entire-marked-prime-isogeny-and-the-cost-of-converting-one-marked-divisibility-to-scalar-divisibility.md) in force.

There is a distinction for pointwise height arguments. A geometric map to $E_1^g$ may be defined only over $HF_b$ and yet carry the particular CM images into $E_1^g(F_b)$ by the geometric point descent. Coordinate projections applied **after** this special descent, and a fixed old elliptic correspondence applied directly to the source CM point, are outside the endomorphism conclusion. The calculations above identify the exact extension needed for a homomorphism on the entire original quotient.
