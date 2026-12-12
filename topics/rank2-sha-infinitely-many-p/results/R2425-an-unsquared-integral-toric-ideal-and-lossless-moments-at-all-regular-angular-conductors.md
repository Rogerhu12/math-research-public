# R2425 — An unsquared integral toric ideal and lossless moments at all regular angular conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-unsquared-integral-toric-ideal-and-lossless-moments-at-all-regular-angular-conductors.md)。以下保留全部证明正文。

# An unsquared integral toric ideal and lossless moments at all regular angular conductors

Write $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $r$ sufficiently large and $O$ a completed CM coefficient ring above $r$. Let $G$ be any finite angular $r$-group quotient at squarefree conductor supported on regular primes (good split $v$ with $6r\mid v-1$ and $r\nmid\#E(\mathbf F_v)$). Write $R=O[G]$ and $\iota$ for inversion of group elements fixing coefficients. Use $A_G$ for the actual unaveraged integer quaternionic period projected from the conductor to $G$. In particular it still includes all imprimitive character values. Let
$$
                  C_G=[R^s\xrightarrow{N}R^s],\qquad N^t=-N
$$
be a minimal alternating presentation of the usual single CM component as in [integral alternation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md). Here $s$ is the original residual dimension over $\mathbf Q$.

**Theorem.** In the full integral group algebra,
$$
              (A_G)=\big(\operatorname{Pf}(N)\,
                                      \operatorname{Pf}(N)^\iota\big).
                                                                    \tag{1}
$$
This holds for any minimal alternating presentation. In particular there is no saturation by a power of $r$ in (1). Characterwise equalities of valuations would not suffice because the different character factors of this algebra meet modulo $r$.

For a single regular $q$ let $B_i(q)=\sum_{j=0}^{(q-1)/3-1}\binom ji a_j$ be the full **rational integer** moments of [the common integer moment theorem](../notes/2026-12-12-one-rational-integer-moment-at-a-split-prime-for-the-entire-usual-primary-at-arbitrary-depth.md). Put $a=v_r(q-1)$, $c=\operatorname{corank}\operatorname{Sel}_{r^\infty}(E/\mathbf Q)$ and $t$ equal to the length of the original finite quotient. Then
$$
 \begin{aligned}
   v_r(B_i(q))&\ge a-\lfloor\log_r i\rfloor &&(1\le i<c),\\
   v_r(B_c(q))&\ge\min(t,a-\lfloor\log_r c\rfloor).
 \end{aligned}                                                     \tag{2}
$$
For $c=2$ and $a>t$, equality $v_r(B_2(q))=t$ holds precisely when the residual first obstruction is nondegenerate on the rational point plane. In particular for every sufficiently large $r$ one has the equivalence
$$
  \#\Sha(E/\mathbf Q)[r^\infty]<\infty
     \quad\Longleftrightarrow\quad
  \exists\,q\ \text{regular with}\ v_r(B_2(q))<v_r(q-1).           \tag{3}
$$
In the infinite case there is full divisibility at every depth, also when the original finite quotient is large.

## The square identity on a product

First use a product $G$ of the local cyclic quotients. Put $P=\operatorname{Pf}(N)$. By [the two integral Euler corrections](../notes/2026-12-12-two-integral-euler-corrections-and-the-quaternionic-quadratic-moment-at-every-regular-conductor.md) and the marked formula in integral alternation one has
$$
                   A_G^2=U(PP^\iota)^2,                             \tag{4}
$$
with $U$ a unit after a finite unramified coefficient extension, allowing a fixed finite set of excluded $r$. Here is the check for many primes. In the comparison of the norm products take the factor $C\prod v$ and at each $v$ multiply by
$$
       1+e_v\left(\frac{(a_v-x_v-x_v^{-1})^2}
                                   {v Q_v Q_v^\iota}-1\right),
   \quad Q_v=(1-\alpha_v x_v/v)(1-\bar\alpha_v x_v^{-1}/v),
$$
where $e_v$ is the rational averaging idempotent on that local cyclic quotient and $x_v$ is the Frobenius ideal in all other factors. The numerator minus the denominator inside the ratio is divisible by $v-1$, so the correction is an integral unit. At any character, factors at primes with trivial local character correct precisely the conductor projections to the actual nonempty support, by successive trace and Euler removal. The completely trivial character has zero on both sides. Inversion of the toric sum is a translate by the rational normalizer, as in the common integer moment calculation. This proves (4). Fixed algebraic normalizations can be taken unramified at all sufficiently large $r$, and the varying markings at $r$ are unramified by the conductor condition. The comparison descends under any quotient of the old product by functoriality of the complexes and the period. For the proof of (1) it will suffice to work with a product and project.

## Independence of the Pfaffian ideal

Over a complete local group ring at odd $r$ let $M,N$ be two alternating matrices giving minimal complexes for the same object. Then $N=U_1 M U_2$ with both matrices invertible by minimality. A congruence reduces the comparison to $N'=D M$ with $D$ invertible. Since $N'$ is alternating, $D M=M D^t$. After a finite unramified extension there is a square root $H$ of $D$ in the commutative algebra generated by $D$ over the extended ring. Indeed this algebra is finite over the complete local base; split the residue fields of its finitely many local factors and take square roots of the nonzero residual values, then apply Hensel lifting with $2$ invertible. Equivalently one may first take a polynomial square root modulo the base maximal ideal on the generalized eigenspaces and lift in the finite complete algebra. Then $H M=M H^t$ and $D M=H M H^t$. The Pfaffian congruence rule proves equality of the two principal ideals after extension, hence before extension by faithful flatness. The argument works also in the Artinian quotients. In particular projecting a presentation to an old support yields the same Pfaffian ideal as the original presentation there, since the projection is still minimal.

## Removing the square with one auxiliary variable

Fix **any** required precision $r^n$. Let $J$ be the maximal ideal of $(O/r^n)[G]$ and choose $h$ with $J^h=0$. This also holds after any unramified coefficient extension with the same exponent, by reduction to the augmentation ideal over a residue field. Choose $L>(h+2)s$ and then $b$ so large that
$$
             b\ge n+\lfloor\log_r L\rfloor,\qquad r^b>L .
$$
Append one fresh regular prime $\ell$ with a cyclic coordinate of order $r^b$ and invertible residual first obstruction. Such primes are supplied by [the all-depth prescription](../notes/2026-12-12-all-tame-depths-on-one-optimal-prime-and-a-canonical-free-summand-measuring-the-original-selmer-corank.md). Use its alternating presentation upstairs and (4) there. The new generator may be sent to $1+Y$ in
$$
                       B[Y]/Y^{L+1},\qquad B=(O'/r^n)[G],
$$
by the binomial valuations. Enlarge the unramified integers $O'$ if necessary so the unit in (4) has a square root, by Hensel's lemma in this local Artinian ring. Denote the resulting equality by $F^2=W^2$, where $F$ is the true larger period and $W$ is the unit square root times the two larger Pfaffians.

Modulo $J$ the initial degree of $F$ in $Y$ is exactly $s$. In fact forgetting all old coordinates gives the single fresh period times units of nonzero augmentation. Its valuation at $\zeta_{r^b}-1$ is $s$ by the all-depth theorem; $b$ can and will be chosen with $\varphi(r^b)>s$. Thus $W$ also has order $s$ modulo $J$, since $2s<L$. Choose its sign so that $F+W$ has order $s$ modulo $J$. We have $(F+W)(F-W)=0$.

We spell out cancellation in this truncated ring. If $f$ has order $s$ modulo $J$ and $fz=0$ through degree $L$, the coefficients of $z$ through $L-s$ belong to $J$. Inductively if those through $L-is$ belong to $J^i$, the product equation through $L-is$ gives the product of $\bar f$ with this coefficient list in $J^i/J^{i+1}$. Multiplication by its first nonzero field coefficient is invertible there, so the coefficients through $L-(i+1)s$ belong to $J^{i+1}$. At $i=h$ the constant coefficient has vanished. Apply this to $f=F+W$, $z=F-W$. It follows that **at $Y=0$ the actual unsquared elements agree modulo $r^n$** up to the chosen sign and the unit square root.

At $Y=0$ the fresh prime contributes the Hecke trace factor $a_\ell-[\mathfrak l]-[\mathfrak l]^{-1}$, a unit on the old algebra. Here the trace factor means exactly this Hecke difference; there is no degree denominator. For empty old support the projected toric value is zero and the augmented Pfaffian vanishes by positive rank. On the nonempty support the independence argument identifies the specialized Pfaffian ideal. Thus (1) holds modulo $r^n$ after an unramified extension and hence over the original ring by faithful flatness. As $n$ is arbitrary, closedness of ideals in the finite free $O$-algebra proves (1). Projecting from a product to a further angular quotient preserves the equality and the minimal complex. This proof does not infer cancellation of a zero divisor in $O[G]$ from equality of its squares.

## Consequences for the full integer sums

For a single prime use the degree-$r^a$ quotient and truncate after $i$ in $X=[1]-1$ modulo $r^{a-\lfloor\log_r i\rfloor}$ whenever the exponent is positive. The full $B_j(q)$ are the coefficients through $i$ by the binomial congruence for labels differing by a multiple of $r^a$. Put the augmented alternating matrix into constant block form by congruence. Since the zero summand has dimension $c$, every term of its Pfaffian needs at least $c/2$ positive-degree entries. At exact degree $c/2$ it needs all the nonzero constant blocks and a perfect matching in the zero summand using just linear entries. Thus the degree-$c/2$ coefficient is the product of the upper constant entries times the Pfaffian of the linear block on the compact free kernel. The former product has valuation $t/2$. The involution contributes the same leading term up to $(-1)^{c/2}$. Equation (1) gives (2) since equal principal ideals are unit associates in a local ring.

For $c=2$ the linear free block modulo $r$ is precisely the lifting form on the point plane, up to invertible basis identifications, by the usual compact connecting calculation in integral alternation. The rank of this restriction is intrinsic: the free cokernel is dual to the free kernel by conjugate Poitou–Tate, and the alternating presentation identifies the same block up to invertible changes of source and target. More explicitly the row change from the duality map $F_2$ to $F_2-F_1^t$ reduces to $2\bar F_2$ since a temporary invertible tangent was used upstairs. This remains true on projection. Hence the nonzero test is exactly the asserted one. Such an invertible restriction can be prescribed simultaneously with full nonsingularity at arbitrarily large depth, by the adapted-basis choice in the common integer moment theorem. This proves the reverse direction of (3); the forward test follows from (2) with $i=2<c$ whenever the original primary is infinite.
