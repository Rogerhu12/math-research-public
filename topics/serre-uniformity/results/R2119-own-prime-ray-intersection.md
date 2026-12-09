# Allowing the coefficient prime gives exactly the original doubled character

状态：已证明。会话 Astra-serre-272e3495-20261206。下面的 $h$ 是原表示的实际最高正规化子层；此结论确定交域，不给绝对异常素界。

Let $E/\mathbf Q$ be non-CM, let $p>37$ be an actual nonsplit-normalizer prime, and put $T=\mathbf Q(E_{\rm tors})$. Write $K$ for its imaginary quadratic rotation field, $h\ge1$ for the largest exponent such that the actual $p^h$-image normalizes a nonsplit Cartan, and $s_q=v_p(-v_qj(E))\ge h$ at every true pole $q$. The maximum $h$ is finite by the open image theorem.

The [doubled-character theorem](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md) and [R1906, §§1–2](R1906-original-full-type-anticyclotomic-character-and-denominator-support-test.md) construct a specific anticyclotomic field $H_\eta/K$ inside $\mathbf Q(E[p^{2h}])$. Its character is the principal-unit part of the ratio of the two actual diagonal coefficients at modulus $p^{2h}$. Its order, already attained on wild inertia at $p$, is $p^{2h-1}$. Write $H_i$ for its unique subfield of degree $p^i$ over $K$, $0\le i\le2h-1$, with $H_0=K$.

Let $B\subset T$ be finite abelian over $\mathbf Q$ with degree prime to $p$, and let $S$ be any subset of the rational true poles. Denote by $F_{p,S}(B)/B$ the maximal abelian pro-$p$ extension unramified outside the places over $p$ and $S$. Put

$$
 k(S)=\min\left(2h-1,\ \min_{q\text{ a pole},\ q\notin S}(s_q-1)\right),

$$
where the minimum of an empty set is infinity. Let $\mathbf Q_\infty^{(p)}$ be the cyclotomic $\mathbf Z_p$-extension of $\mathbf Q$, and let $C_{q,p}\subset\mathbf Q(\mu_q)$ have degree $p^{v_p(q-1)}$. Then

$$
 F_{p,S}(B)\cap T
 =B\,\mathbf Q_\infty^{(p)}\prod_{q\in S}C_{q,p}
 \begin{cases}H_{k(S)},&K\subset B,\\
 \mathbf Q,&K\not\subset B.
 \end{cases}                                                     \tag{1}

$$
The equality includes every finite abelian $p$-power exponent, not just the elementary layer.

## 1. Eliminating the other coefficient coordinates

The ramification prescription is stable under $\mathbf Q$-conjugation. Its finite normal subextensions form a cofinal family. For any such intersection let $A$ be its abelian $p$-group over $B$, with conjugation action of $G_0=\operatorname{Gal}(B/\mathbf Q)$. The [true-pole ray intersection](R2119-true-pole-ray-intersection.md) proves the following finite-coordinate elimination, with the full original adelic entanglements retained.

For clarity, filter a finite division layer by the kernels of its coefficient-prime coordinates. A last nonzero restriction of an equivariant additive character on $G_B$ gives a nonzero equivariant character on a normal subgroup of one full original coefficient image. Coordinates $\ell\le37$ have no factor $p>37$. For $\ell\ne p$, the congruence kernel is pro-$\ell$ and is killed. In the full residual general linear case a normal subgroup is scalar or contains the perfect special linear group; its abelian quotient therefore has trivial rational conjugation. This covers each true pole at its own coefficient, where the original residual image is full by [the original true-pole comparison, §1](R2119-actual-ordinary-class-quotients-throughout-the-original-division-tower.md).

For a different large exceptional coefficient $\ell\ne p$, the curve has potentially good reduction at $\ell$, so $\ell\notin S$. Its pro-$p$ inertia fixes every other coordinate and fixes $B$, while its residue fills the entire residual $p$-Sylow by the actual Cartan inertia index at most three in [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). Unramifiedness at $\ell$ kills that Sylow, excluding a nonzero restriction. At the coordinate $p$, the leading congruence module has just three types: the scalar line, the quadratic trace-zero multiplication line $\chi_K$, and the absolutely irreducible off-diagonal plane $V$. Because $G_0$ is abelian and prime to $p$, its one-dimensional constituents can consequently be only $1$ and $\chi_K$; the latter is possible only if $K\subset B$. Unlike the true-pole theorem, we do not kill that last line by unramifiedness at $p$.

The same assertion holds for the entire finite $A$. Apply the prime-to-$p$ idempotents over $\mathbf Z/p^a$, where $p^a$ kills $A$. Every other block has zero reduction modulo $p$, hence is zero by Nakayama. On the two remaining blocks the action is exactly trivial or sign. A trivial block descends by Schur–Zassenhaus to an abelian $p$-extension of $\mathbf Q$. Ramification outside $pS$ cannot disappear after the prime-to-$p$ base change to $B$, so Kronecker–Weber identifies all such factors with the cyclotomic terms in (1).

For a sign block $Y/B$, a complement to its abelian $p$-kernel has quotient $G_0$. Its subgroup mapping to $\operatorname{Gal}(B/K)$ centralizes that kernel and is normal in the whole group. Its fixed field gives $Y=B Y_-$, with $Y_-/K$ anticyclotomic and abelian of $p$-power degree, inside $T$, unramified outside $pS$.

Every cyclic $p$-power character of $Y_-/K$ actually factors through the original $p$-adic coordinate. In a finite division layer put the $p$-coordinate first. If the character is nonzero on its kernel, a later coefficient supplies a last nonzero restriction to a normal subgroup. Multiply this restriction by a suitable power of $p$ to get a nonzero elementary sign character. The preceding argument at $\ell\ne p$ excludes it. This proves factorization at the full character order, without declaring different original torsion coordinates independent.

## 2. The commutator at twice the highest Cartan depth

Put $G=\rho_{p^\infty}(G_{\mathbf Q})$, $G^+=\rho_{p^\infty}(G_K)$, and $G'_+=\overline{[G^+,G^+]}$. The residual quotient is prime to $p$ and its kernel is pro-$p$. Profinite Schur–Zassenhaus gives a finite complement; alternatively choose compatible complements at successive finite congruence levels using their conjugacy and compactness. Its rotation subgroup is cyclic. Choose a generator $t$ whose projective rotation order is greater than two. Its integral centralizer is the unramified quadratic order $O\simeq\mathbf Z_{p^2}$: its residual characteristic polynomial is irreducible and separable, and the basis $1,t$ identifies the centralizer. A reflection of the complement normalizes $O$ and acts by its involution $\sigma$.

This is the actual Cartan axis modulo $p^h$. Indeed the reduction of $t$ is an inner element at that level and its centralizer there is exactly $O/p^h$. Write integral endomorphisms as $O\oplus O\sigma$. Every $g\in G^+$ has the form $a+b\sigma$, with $a\in O^\times$ and $p^h\mid b$. There is such a $g$ with $v_p(b)=h$. Otherwise $G^+$, together with the exact semilinear reflection of the complement, would normalize this same Cartan modulo $p^{h+1}$, contrary to maximality.

The commutator $[t,g]$ is congruent to one modulo $p^h$, with nonzero off-diagonal leading part. Conjugation by $t$ multiplies its coefficient by $t/\bar t$; this rotation has no rational eigenline in that plane. Conjugates therefore span the full $V=\mathbf F_{p^2}\sigma$ at grade $h$, in $G'_+$. Commuting two such elements at grade $h$ gives at grade $2h$ the multiplication coefficient

$$
 [b\sigma,c\sigma]=b\bar c-c\bar b.

$$
Suitable $b,c$ give a nonzero element of the trace-zero line. Raising the grade-$h$ off-diagonal elements to $p^h$-th powers gives the full off-diagonal plane at grade $2h$. Together these determinant-one elements span $\mathfrak{sl}_2(\mathbf F_p)$. Successive $p$-powers preserve their leading coefficients at every later grade; matching coefficients successively and using closedness gives

$$
 \mathrm{SL}_2(\mathbf Z_p)\cap(1+p^{2h}M_2(\mathbf Z_p))
                       \ \subseteq\ G'_+.                         \tag{2}

$$

Let $\vartheta$ be an anticyclotomic $p$-power character of $G^+$. For $g\in G^+\cap(1+p^{2h}M_2)$, its commutator with the outside lift lies in the left side of (2), since its determinant is one. The character kills $G'_+$, whereas inversion by the outside lift makes the value of that commutator equal to twice $\vartheta(g)$, up to sign. Since $p$ is odd, $\vartheta(g)=0$. Thus $\vartheta$ factors modulo $p^{2h}$. The residual quotient has order prime to $p$ and the principal kernel at this finite level has exponent dividing $p^{2h-1}$; consequently every such character has order at most $p^{2h-1}$.

## 3. The local rank-one condition and omitted poles

First allow all true poles. Restriction to inertia at the unique prime of $K$ above $p$ is injective on the group of the anticyclotomic characters under consideration. Its kernel would be unramified at $p$, and the [true-pole intersection](R2119-true-pole-ray-intersection.md), at $B=K$, allows only rational cyclotomic $p$-characters under that prescription. They have trivial rather than sign conjugation, so the kernel is zero.

Here $K_p=\mathbf Q_{p^2}$. Local reciprocity and the $p$-adic logarithm identify the principal units with $pO$, a free $\mathbf Z_p$-module with a plus and a minus line under the unramified quadratic involution. The signed local characters of order dividing $p^{2h-1}$ form a cyclic group of that exact order. Section 2 puts all the global signed characters injectively in this group. The original $\eta$ attains this full order on wild inertia by the doubled local comparison. Its powers exhaust all the global characters, proving maximality of $H_\eta$.

At a true pole $q$, the inertia order in $H_\eta/K$ is

$$
                  p^{\max(0,\,2h-s_q)}.

$$
At every other prime away from $p$ it is unramified. These are the exact tame conductor assertions of the doubled-character theorem and R1906. The ratio defining $\eta$ does not reduce that inertia order: tame $p$-inertia has determinant one, so the ratio squares its principal diagonal component, and two is a $p$-unit. Its image in $H_i/K$ is trivial exactly when $i\le s_q-1$, subject to $i\le2h-1$. Requiring unramifiedness at all omitted poles therefore gives $k(S)$.

All the displayed cyclotomic fields lie in $T$ by the Weil pairing and have the indicated ramification. The field $H_{k(S)}$, when $K\subset B$, also belongs to the prescribed abelian ray extension over $B$. Conversely the preceding decomposition and maximality exhaust every finite subextension of the intersection. Taking their union proves (1).

This is a maximality statement for the actual doubled character inside the entire original torsion field. It does not prove a nonzero projective unit row or an absolute upper bound on $p$.
