# Rotation differences at every individual supercuspidal form, including the quartic type

**Proved.** Retain the actual nonintegral input, original projective field $L$, order-$n=p+1$ rotation group $T$, neighbour field $F$, and optional two-sign $\delta^e$ of [the principal and Steinberg difference theorem](R2119-a-full-rotation-difference-set-for-each-individual-principal-or-steinberg-form-at-one-original-pole.md). Let $f$ instead be **any specified** normalized trivial-nebentypus weight-two form in the indicated levels $4^e p^2$ with depth-zero supercuspidal label $\{\theta,\theta^{-1}\}$ at $p$, $\operatorname{ord}\theta>2$. Use one specified embedding and the same actual marked support $S=S_f\subset\widehat T$ on the twist. Let $\kappa$ be the unique quadratic character of $T$.

* If $\operatorname{ord}\theta=4$, then $SS^{-1}=\widehat T$.
* For other labels $SS^{-1}$ contains every character except possibly $\kappa$. If it misses $\kappa$, then $|S|=n/2$ and $S$ is a complete system of representatives modulo $\langle\kappa\rangle$.

Consequently in all supercuspidal types
$$
          |S|\ge b_n=\frac{\sqrt{8n+1}-1}{2}.                       \tag{1}
$$
On restricting to any proper subgroup the differences fill its character group. The rank and analytic conclusions of [the principal and Steinberg theorem, (3)](R2119-a-full-rotation-difference-set-for-each-individual-principal-or-steinberg-form-at-one-original-pole.md) thus hold also here, including for CM forms. In particular
$$
 \operatorname{rank}J_0(p^2)^{\rm new}(F),\quad
 \operatorname{ord}_{s=1}L(J_0(p^2)^{\rm new}/F,s)
 \ \ge\ \frac{b_n-2}{2}\,\dim J_0(p^2)^{\rm new}.                    \tag{2}
$$
The same is true of the product over the corresponding level-$4p^2$ newforms, twisted by $\delta$. Thus one obtains growth of order at least $p^{5/2}$ in (2) on this single field. Each weight can have a different coefficient of the original point.

## 1. A vector and its rank-one projector

Fix a true pole $q$. Work over an algebraic closure $k$ of the residue field of characteristic $q\ge2p-1$. Use the saturated leading functional of §§1–2 of the principal and Steinberg theorem. The only input to those sections from the local type is its irreducible realization and a normalized first coefficient at the cusp. They hold here verbatim: the map using the cyclic $p^2$ chain pulls back the normalized form with first coefficient one, and the type is the dual finite cuspidal $V$ of $G=\mathrm{PGL}_2(\mathbf F_p)$, by [the supercuspidal theorem, §§1 and 4](R2119-supercuspidal-types-and-primitive-ring-class-characters-over-the-original-projective-field.md). In particular every weight of the resulting $U$-eigenvector $w\in V$ occurs in $S$, with inversion allowed. Here $U$ is the upper unipotent group at the cusp. We use that $q\nmid |G|$, and identify group characters of order prime to $q$ with their reductions. Each nontrivial additive character of $U$ occurs once and the trivial one is absent, by the finite cuspidal character formula. Write $w$ in the line of character $\psi(a\,\cdot)$ for a fixed nontrivial $\psi$ of $\mathbf F_p$ and $a\ne0$.

Choose the coordinate in which the normalizer reflection fixing infinity acts by $x\mapsto -x$. The torus has representatives
$$
          t_\infty=1,\qquad
          t_u=\begin{pmatrix}u&D\\1&u\end{pmatrix}
                       \quad(u\in\mathbf F_p)
$$
for a nonsquare $D\in\mathbf F_p^\times$. Indeed its two fixed geometric lines then have coordinates $\pm\sqrt D$. The character $\kappa$ is determinant square class on this torus. Write $\lambda$ for the quadratic character of $\mathbf F_p^\times$, extended by zero, and $\kappa_G$ for determinant square class on $G$.

Let $P_b$ be the rank-one projector to the $U$-line indexed by $b\in\mathbf F_p^\times$, along all the other lines. The torus support of $P_a$ in $\operatorname{End}(V)$ under conjugation is contained in $SS^{-1}$. Indeed $V$ is self-dual by its character, and the projector is the tensor of $w$ with a dual vector of opposite additive character. In the self-dual identification the latter is proportional to the image of $w$ under the reflection just chosen, which inverts the torus. Thus it has inverse support. The actual $S$ is itself inversion-stable by arithmetic.

## 2. Detecting all differences except the quadratic character

Assume first $\operatorname{ord}\theta\ne4$. Form the linear functional
$$
             A(X)=\sum_{b\ne0}\lambda(b)\operatorname{tr}(P_bX).
$$
It transforms under the upper Borel by $\kappa_G$, by permutation of the nontrivial additive characters. Therefore
$$
        X\longmapsto\left(g\infty\mapsto
              \kappa_G(g) A(g^{-1}Xg)\right)
$$
maps equivariantly into the determinant-quadratic twist of the permutation module on the lines. The constant line in that twist cannot occur in the image, because it would require $V\simeq V\otimes\kappa_G$. On multiplying by the determinant character the cuspidal label changes from $\theta$ to $\theta\kappa$, and equality up to inversion requires exactly order four. Thus the image has coordinate sum zero.

The function obtained at $P_a$ has value $\lambda(a)$ at infinity and is constant on its complement by $U$-invariance. Its other value is $-\lambda(a)/p$, different from the first because $q\nmid p+1$. On the regular $T$-set the untwisted function has all nontrivial Fourier coefficients nonzero. After twist we get every character except $\kappa$, as claimed.

## 3. When the quadratic difference is absent

Write $H_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ and
$$
        h(y)=\operatorname{tr}(P_{ay} H_0 P_a H_0^{-1}),
                  \qquad y\in\mathbf F_p^\times .
$$
If $\nu$ is missing from the support of $P_a$, then $\sum_{t\in T}\nu(t)^{-1} tP_at^{-1}=0$. Taking its $ab$-diagonal entry in the additive basis gives
$$
 \mathbf1_{b=1}+\sum_{v\ne0} k_\nu(v)h(bv)=0,\qquad
           k_\nu(v)=\sum_{u^2-D=v}\nu(t_u)^{-1}.                     \tag{4}
$$
Indeed with $N(u)$ the upper translation and $D(v)=\operatorname{diag}(v,1)$ one has $t_u=N(u)D(u^2-D)H_0N(u)$. Conjugation by $D(v)$ sends the line of index $b'$ to that of index $b'/v$.

For $\nu=\kappa$, $k_\kappa(v)=\lambda(v)(1+\lambda(v+D))$. The unique possible solution of (4) is
$$
                      h(y)=\frac{1-\lambda(1+D/y)}p .                \tag{5}
$$
In fact the operator in (4) commutes with multiplicative translations and its image contains the delta function, hence it is invertible. The sum of $k_\kappa$ is $-1$, and
$$
 \sum_{v\ne0}k_\kappa(v)\lambda(1+D/(bv))
       =\sum_{v\ne0}(1+\lambda(v+D))\lambda(v+D/b)
       =p\mathbf1_{b=1}-1.
$$
For the last equality include zero, using the quadratic correlation $-1$ at nonzero shift and $p-1$ at zero shift. The removed term vanishes since $D$ is nonsquare. The correlation follows by dividing the two distinct linear factors to permute the projective line. This verifies (5).

Suppose $\kappa$ is missing from $SS^{-1}$ and define $B(t)=\operatorname{tr}(P_a t)$ on $T$. It is supported in Fourier space on the weights of $w$, up to inversion. From the rank-one projector,
$$
 B(t_u) B(t_u^{-1})=h(u^2-D).
$$
The two factors vanish together: $t_u^{-1}=t_{-u}$ projectively, and the displayed Bruhat factorization makes $B(t_{\pm u})$ the same diagonal entry of $D(u^2-D)H_0$ times $\psi(\pm 2au)$. On the subgroup $T^2$ the value of (5) at $u^2-D$ is zero for $u\ne0$. Thus $B|_{T^2}$ is supported at the identity with value one and at most the involution $t_0$ with value of square $1/p$. Every one of its Fourier coefficients is nonzero since $q\nmid p-1$. This forces $S$ to meet every coset modulo $\langle\kappa\rangle$. It cannot contain both members of any such pair, proving the assertion.

## 4. The quartic type

Here $p\equiv3\bmod4$. We first give an elementary model and the precise diagonal coefficient. Realize the odd functions on $\mathbf F_p$ over $k$ with the operations
$$
 \begin{split}
 N(b)f(x)&=\psi(bx^2)f(x),\\
 \operatorname{diag}(d,d^{-1})f(x)&=\lambda(d)f(dx),\\
 H_0 f(x)&=\mathcal G^{-1}\sum_y\psi(-2xy)f(y),
                   \qquad \mathcal G=\sum_x\psi(x^2).
 \end{split}                                                         \tag{6}
$$
These give a representation of $\mathrm{PSL}_2(\mathbf F_p)$. Indeed $\sum_x\psi(bx^2)=\lambda(b)\mathcal G$ for $b\ne0$, and $\mathcal G^2=\lambda(-1)p$ by the quadratic Gauss sum identity (expand the product with the sum for $-1$ and change variables to $x-y,x+y$). Thus $H_0^2$ acts by $\lambda(-1)f(-x)$, the identity on odd functions. The diagonal and upper triangular relations and inversion of the diagonal by $H_0$ follow immediately. Completing the square gives for $b\ne0$
$$
 H_0 N(b) H_0
    =N(-1/b)\operatorname{diag}(1/b,b)H_0N(-1/b).
$$
These suffice by Bruhat reduction: every word reduces to an upper triangular element or a product $N(x)\operatorname{diag}(d,d^{-1})H_0N(y)$ uniquely determined by the matrix, up to central sign in the projective quotient.

Induce (6) from the index-two subgroup to $G$. The two summands on restriction give respectively the square and nonsquare additive characters, each with multiplicity one, since the second summand is obtained by a nonsquare dilation. Thus the induced module is irreducible even under the affine Borel: translations give all its eigenlines and dilations permute them transitively. It is cuspidal since it has no $U$-invariants, and is fixed by twisting with $\kappa_G$. This identifies it with the unique quartic cuspidal type, by the label calculation in §2. One can replace $\psi$ in (6) by $\psi(a\,\cdot)$, so the line of $w$ is represented in the first summand by the odd function supported at $\{\pm1\}$ taking value 1 at 1.

As $H_0$ preserves this summand, $h(y)=0$ for nonsquares $y$. On square indices the matrix of $H_0$ on odd functions is symmetric and involutive. Formula (6) gives
$$
          p h(x^2)=2-\psi(4ax)-\psi(-4ax),\qquad x\ne0.             \tag{7}
$$
Indeed the entry between the lines $1$ and $x^2$ is $(\psi(-2ax)-\psi(2ax))/\mathcal G_a$, where $\mathcal G_a^2=-p$.

Suppose (4) holds. Restrict first to square $b$. Only square $v$ contribute, and the operator on functions of the square subgroup
$$
                           C\longmapsto\sum_{v\ {\rm square}} C(v)h(bv)
$$
is invertible, since its image contains a delta and is translation-invariant. Taking nonsquare $b$ next gives the same operator after reindexing $v,b$ by reciprocal nonsquare factors. Its right hand side is zero, so $k_\nu(v)=0$ on all nonsquares. Taking a generator $t_u$ of $T$, whose determinant is nonsquare and which differs from its inverse, proves $\nu(t_u)+\nu(t_u)^{-1}=0$. Thus the only candidates are the order-four characters.

In fact (7) contradicts (4) on the squares alone. Put $m(x)=k_\nu(x^2)$ for $x\ne0$ and $m(0)=0$, and write $\widehat m(t)=\sum_x m(x)\psi(tx)$. Taking $b=z^2$ in (4), using evenness and dividing the sum over $x$ by two for the two square roots, gives
$$
          \widehat m(4az)=\widehat m(0)+p\mathbf1_{z=\pm1}
                         \qquad(z\in\mathbf F_p).
$$
The equality at zero is automatic. Fourier inversion gives $m(x)=\psi(4ax)+\psi(-4ax)$ for every $x\ne0$. This cannot vanish since $\psi(4ax)$ has odd order and $q$ is odd. But there exists $x\ne0$ for which $x^2+D$ is nonsquare: the sum of $\lambda(x^2+D)$ over $x$ is $-1$ by counting $(y-x)(y+x)=D$, and the term at zero is $-1$. There are at most two zeros. Such an $x$ gives $k_\nu(x^2)=0$ by definition. This proves full coverage for the quartic type.

## 5. Consequences

For a proper subgroup of $T$ each character has at least two extensions, so missing at most $\kappa$ still gives every restricted difference. For the full group use the unordered-product count of the principal theorem in the full-coverage case, and $n/2\ge b_n$ otherwise. This proves (1). For every embedding, each non-self-inverse pair gives a rank and order contribution over $F$ by [the individual theorem, §§3 and 5](R2119-every-individual-form-over-the-original-projective-field-with-inertia-forcing-and-no-auxiliary-attachment.md). Its CM argument covers the quartic CM eigenforms as well.

The possible $p$-types at conductor exponent two are exhausted by the two papers. Indeed the principal congruence invariants are nonzero by diagonal translation of the newvector. Among finite group representations the cuspidal types are precisely those of this paper. The cases with a unipotent invariant are found by Borel induction, giving the regular principal series, twists of Steinberg or characters. The local representations are generic, so in the degenerate Borel case the classification with Iwahori invariants after the inverse determinant twist gives an unramified principal series or Steinberg twist. If a principal series of conductor two has both unit characters equal to the same ramified quadratic character, twisting by the rational quadratic character of conductor $p$ makes it unramified there. This would give a weight-two form of level 1 or 4, impossible since both modular curves have genus zero. Thus only the listed cases occur. At two the trivial-nebentypus new type of exponent two is sign: there is no conductor-one character of $\mathbf Q_2^\times$, while the only finite cuspidal of $\mathrm{GL}_2(\mathbf F_2)$ is sign. The same diagonal translation and Iwahori argument applies there.

Summing the bounds over the rational factors with multiplicity one gives (2) and the level-$4p^2$ statement. The classical genus formula gives $g(X_0(p^2))=p^2/12+O(p)$ and $g(X_0(p))=O(p)$, so removing the two prime-level old copies leaves dimension $p^2/12+O(p)$. This proves the growth claim. The result is a lower bound forced by the original point and supplies no corresponding upper bound.
