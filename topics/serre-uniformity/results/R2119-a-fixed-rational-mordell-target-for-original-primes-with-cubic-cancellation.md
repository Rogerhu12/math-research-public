# A fixed rational Mordell target for the original coefficient primes with cubic cancellation

**Status.** Proved under the stated hypotheses. Session Astra-serre-272e3495-20261206; 2026-12-10 UTC. The curve in the conclusion depends only on the original elliptic curve, even when several of its exceptional primes enter the test.

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and $v_2J=v_3J=0$. Put $K=\mathbf Q(\sqrt{J-1728})$, $M=\mathbf Q(\sqrt{-3})$, and consider actual nonsplit-normalizer primes $p>37$ of $E$ whose Cartan field is this $K$, for which $3\parallel p+1$. We assume there is at least one prime under consideration. Let $L=\mathbf Q(\sqrt d)$, $\chi_d=\chi_K\chi_M$. Here $K$ is imaginary and split at two and three, so $L$ is real quadratic and both $\chi_K,\chi_d$ are nontrivial. For $D_*=2J$ put
$$
 C:y^2=x^3+(D_*/2)^2,\qquad C':y^2=x^3-27(D_*/2)^2.
$$
Write $A=C^{(d)}$, $A'=(C')^{(d)}$, and $\phi:A'\to A$ for the twist of the dual of the quotient by $(0,D_*/2)$. Define
$$
 S=\operatorname{Sel}_\phi(A'/\mathbf Q),\qquad s=\dim_{\mathbf F_3} S,\qquad
 \Sigma=\{q\ge5:v_qJ>0,\ 3\nmid v_qJ\}.
$$
Allow arbitrary true poles. For each $p$ use $e_p=\pm1$ given by $e_p(p+1)/3\equiv1\bmod3$. Call a considered prime cancelling when $p\in\Sigma$ and $e_p+v_pJ\equiv0\bmod3$.

**Single-prime theorem.** For every considered $p\in\Sigma$, the cubic class $z_2$ of the original $E[2]$ is the descent of a non-torsion point in $A(\mathbf Q)$. Suppose
1. $2T^3-6T+3$ has a root modulo $p$;
2. $p^{e_p}/2$ is a cube in $\mathbf Q_q^\times$ for every $q\in\Sigma$ with $q\equiv1\bmod3$.

Then the cubic class $z_p$ of the original $p$-rotation also belongs to $S$. At a cancelling $p$ these two classes are independent unconditionally. At any other considered $p\in\Sigma$ satisfying 1–2 they are independent whenever their actual $S_3$ fields are distinct; the [actual-field equality theorem, §5](../notes/2026-12-07-an-absolute-bound-for-every-original-two-division-field-equal-to-the-rotation-cubic-quotient.md) gives $p<8\,000\,000$ on equality. In the independent case
$$
 \operatorname{rank}A(\mathbf Q)\ge2
 \quad\text{or}\quad
 0\ne\Sha(A'/\mathbf Q)[\phi].
 \tag{1}
$$
In particular at rank one the second class maps to a nonzero element of this specified isogeny kernel in the Tate–Shafarevich group. Finiteness of that group is not required.

**Simultaneous theorem.** Choose any $n\ge1$ distinct cancelling primes of this same $E$ with the indicated $K$. If all satisfy 1–2 then
$$
 n\le {s(s+1)\over2}.                                       \tag{2}
$$
There is also a version with no tests. Let $b$ be the number of $q\in\Sigma$ with $q\equiv1\bmod3$ where at least one of the selected primes fails test 2, plus one if at least one selected prime fails test 1. Then always
$$
 n\le {(s+b)(s+b+1)\over2}.                                 \tag{3}
$$
For instance, if every member of $\Sigma$ is two modulo three, the sole possible loss in the Selmer dimension in (3) is one, regardless of the number of original prime divisors or denominators. Since $s\le\operatorname{rank} A(\mathbf Q)+\dim\Sha(A'/\mathbf Q)[\phi]$, (2)–(3) also give a lower bound on the sum of these two arithmetic quantities.

## Relation to earlier results

The non-torsion discriminant point itself is already recorded in [the cubic-residue pencil, first section](../notes/2026-12-09-the-cubic-residue-pencil-and-its-empty-original-exclusion-range.md) and is not counted anew. The new assertions transfer the actual $p$-rotation for $p=2\bmod3$ to this one fixed target, use the cancelling coefficient-prime valuation to obtain independence, and use simultaneous squared local evaluations for all selected actual primes. Unlike [the preceding two-class theorem](R2119-a-second-original-cubic-class-on-the-specified-three-isogeny-selmer-target.md), the target here does not change with $p$ and permits precisely the active cancelling cases omitted there. The descent convention is that of Bhargava–Elkies–Shnidman, *The average size of the 3-isogeny Selmer groups of elliptic curves $y^2=x^3+k$* (2016), [Proposition 18 and Remark 19](https://arxiv.org/pdf/1610.05759#page=9).

## 1. Rational point and original characters

Over $L$ the kernel of the untwisted isogeny is $\mu_3$. Over $\mathbf Q$ its twist has character $\chi_M\chi_d=\chi_K$. Both original $S_3$ fields therefore give classes in the same $H^1(\mathbf Q,\mathbf F_3(\chi_K))$, defined up to overall sign. For the two-division class take the permutation character of the three nonzero points restricted to $G_K$, extended by the split $S_3=C_3\rtimes C_2$ description. An inertia element of order three at any $q\in\Sigma$ acts nontrivially on $E[2]$: the finite geometric inertia order at $q\ge5$ is $12/\gcd(12,v_q\Delta_{\min})$, $v_q\Delta_{\min}\equiv-v_qJ\bmod3$, and the kernel of reduction on $T_2E$ is pro-two. The rotation class is nonzero by the original full image. Restriction to $K$ is injective by restriction and corestriction. Proportional nonzero classes there are precisely characters with the same cyclic cubic fixed field over $K$. This proves the field criterion.

Choose $v\in L$ with $v^2=1-J/1728$, and put $a=1-v,\ b_0=1+v$ (here $b_0$ is unrelated to the count $b$). We have $J=12^3 ab_0$. Under rational cubic rescaling the coefficient $D_*$ becomes $2ab_0$. On $y^2=x^3+(ab_0)^2$ the point
$$
 Q=(-ab_0,ab_0v)
$$
is taken exactly to $-Q$ by the nonidentity element of $\mathrm{Gal}(L/\mathbf Q)$, so comes from $A(\mathbf Q)$ after this rescaling. Its descent $y-ab_0=-a^2b_0$ is the inverse class of $\gamma=a/b_0$. To identify the original two-division class, let $k=J/(J-1728)=-ab_0/v^2$. Its cubic can be taken as $x^3-3kx-2k$ by quadratic twisting. Cardano over $LM$ gives the radical $k(1+\sqrt{1-k})=-ab_0^2/v^3$, which is $\gamma$ modulo cubes. Indeed the two cubic radicals multiply to $k^3$ and their cube roots can be chosen to multiply to $k$, yielding all three roots in the presence of $\mu_3$. Restriction from $L$ to $LM$ is injective on cubic classes. Thus $Q$ gives the line of $z_2$. There is no rational three-torsion on $A$, since the characters of its isogeny kernel and quotient on three-torsion are $\chi_d$ and $\chi_K$, both nontrivial. Any rational torsion of order prime to three is three-divisible and has zero descent. Consequently $Q$ gives non-torsion on $A(\mathbf Q)$ whenever $\Sigma\ne\varnothing$.

## 2. Transfer of the actual rotation to the fixed target

We use the local character calculations for the [original rotation on its prime-dependent target, §§1–3](../notes/2026-12-07-the-original-cubic-rotation-as-a-rational-three-isogeny-selmer-class-for-every-cartan-field.md). For clarity denote its radical over $L$ by $\Gamma_p$. We check it against the new coefficient $2J$. At a completion of $L$ the isogeny descent for $C'\to C$ uses $y-D_*/2$ and contains the torsion line $\langle D_*\rangle$. Local membership may be verified after passing from $\mathbf Q$ to $L$: on the twisted curves restriction and the norm on points commute with the connecting maps, and the degree of each completion is one or two, invertible modulo three.

For $q\in\Sigma$ the field $L$ splits locally since $1-J/1728$ has a square root congruent to one. At $q\ne p$ the cited original calculation gives $[\Gamma_p]=[p^{e_p}J]^{\pm1}$ at each of its two places. If $q\equiv2\bmod3$, every rational $q$-adic unit is a cube, so this is already in $\langle 2J\rangle$. At $q\equiv1\bmod3$, test 2 gives the same conclusion. At $p$ itself, which is two modulo three, $p\in\Sigma$ ensures that $2J$ generates the whole one-dimensional local cubic class group on either split factor. Thus transfer holds even for cancelling $p$, where $\Gamma_p$ has local valuation zero and is trivial. Here we used the exact original local formula
$$
 v_p(\Gamma_p)\equiv\pm(e_p+v_pJ)\pmod3 .
$$
In contrast $z_2$ is ramified at $p\in\Sigma$ by §1, proving independence there on cancellation. The unrestricted true poles have trivial rotation class by the original Tate calculation. At other $q\ge5$ the class is unramified and the fixed coefficient has valuation divisible by three, hence can be rescaled to a unit. Good reduction with isogeny degree prime to $q$ gives the full unramified group in the Kummer image.

At three, $K$ splits, $L_w=\mathbf Q_3(\mu_3)$, the original rotation is unramified, and $2J$ is a unit. The unramified cubic line belongs to the local image by the proof of §3 of the cited theorem, valid for every unit coefficient: the CM isogeny is $1-\zeta_3$ up to an isomorphism and a unit, so its image is self-orthogonal for the cubic Hilbert pairing. Descent classes are units since the two integral factors $y\pm D_*/2$ differ by a unit and multiply to a cube, while negative valuations of $y$ are multiples of three. Self-orthogonality therefore puts the orthogonal complement of all units, the unramified line, in the image. There is no archimedean cubic obstruction.

At two the original curve has a good ordinary quadratic twist with Frobenius polynomial $X^2+X+2$ by [the original small-prime calculation, §3](R2119-the-original-two-division-cubic-character-and-the-full-ring-class-retraction-at-one-inertia-prime.md). A twist has no projective effect. The two roots $\alpha,\bar\alpha$ are distinct modulo $p>37$; the Frobenius is nonscalar in the nonsplit Cartan, since $K$ splits at two. Thus they are conjugate in $\mathbf F_{p^2}\setminus\mathbf F_p$. The norm-one element $w=\alpha/\bar\alpha$ satisfies $w+w^{-1}=-3/2$, and $w\ne\pm1$. The cubic quotient of the original rotation at Frobenius is trivial exactly when $w$ is a cube in the norm-one group: the map $x\mapsto x/\bar x$ identifies the projective Cartan with this group. If $w=u^3$ there, $t=u+u^{-1}\in\mathbf F_p$ gives $2t^3-6t+3=0$. Conversely given such a $t$, a root $u$ of $X^2-tX+1$ satisfies $u^3=w^{\pm1}$. It cannot be rational because $w$ is nonrational. Thus its conjugate is $u^{-1}$ and $w$ is a cube in the norm-one group. This proves test 1 characterizes triviality of the entire local $z_p$ at two, since it is unramified. Under that test it belongs to the local image on the new coefficient regardless of its bad reduction.

This proves the asserted fixed-target Selmer membership. The exact isogeny sequence gives
$$
 0\longrightarrow A(\mathbf Q)/\phi A'(\mathbf Q)
 \longrightarrow S\longrightarrow\Sha(A'/\mathbf Q)[\phi]\longrightarrow0 .
$$
The first group has dimension at most $\operatorname{rank}A(\mathbf Q)$, since $[3]A(\mathbf Q)\subset\phi A'(\mathbf Q)$ and there is no rational three-torsion. At rank one the class of $Q$ spans the first group. This proves (1).

## 3. Simultaneous local evaluation

Fix the $n$ cancelling primes $p_i$. Let $S^{\rm rel}$ denote the same global cohomology with the local Selmer condition omitted just at the $b$ rational places counted in (3). Then
$$
 \dim S^{\rm rel}\le s+b.
$$
Indeed the quotient by $S$ injects into the direct sum of the local cohomology modulo local image at those places. At two the kernel character is trivial and $H^1(\mathbf Q_2,\mathbf F_3)$ has dimension one by local class field theory ($\mathbf Z_2^\times$ has no cubic quotient). At a counted odd $q\equiv1\bmod3$ both $L$ and $M$ split and $\mathbf Q_q^\times/\mathbf Q_q^{\times3}$ has dimension two; the torsion line of $2J$ in the image is nonzero by its valuation. Each local quotient therefore has dimension at most one. All $z_{p_i}$ lie in $S^{\rm rel}$ by the calculations above, and $z_2\in S$ always.

Choose one of the two places of $L$ at each $p_i$. Taking the local valuation of the restricted Kummer class modulo three gives a linear functional $\ell_i$ on $S^{\rm rel}$. For $i=j$ one has $\ell_i(z_{p_j})=0$ by cancellation. For $i\ne j$ the formula away from the coefficient prime gives
$$
 \ell_i(z_{p_j})=\pm v_{p_i}(p_j^{e_{p_j}}J)\ne0.
$$
Also $\ell_i(z_2)\ne0$ by the Cardano radical: one of $a,b_0$ is a unit, the other has valuation $v_{p_i}J$. Squaring in $\mathbf F_3$ makes every nonzero entry one. Accordingly the map
$$
 \operatorname{Sym}^2 S^{\rm rel}\longrightarrow\mathbf F_3^n,
 \qquad xy\longmapsto\big(\ell_i(x)\ell_i(y)\big)_{1\le i\le n}
$$
sends $z_2^2-z_{p_j}^2$ to the $j$-th unit vector. It is surjective, proving (3), and for $b=0$ this proves (2). These bounds leave open unbounded rank or Tate–Shafarevich dimension on the fixed target when the original curve varies.