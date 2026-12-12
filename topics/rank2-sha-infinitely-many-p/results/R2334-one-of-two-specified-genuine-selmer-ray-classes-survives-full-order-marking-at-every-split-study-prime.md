# R2334 — One of two specified genuine Selmer ray classes survives full-order marking at every split study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-of-two-specified-genuine-selmer-ray-classes-survives-full-order-marking-at-every-split-study-prime.md)。以下保留全部证明正文。

# One of two specified genuine Selmer ray classes survives full-order marking at every split study prime

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and let $p$ be a sufficiently large prime splitting completely in $K(E[20])$. Choose $\mathfrak p\mid p$, its CM line $T\simeq\mathbf Z_p(\psi)$, and the conjugate line $T'\simeq\mathbf Z_p(\psi')$. Write $L_\psi=\log_p\langle\psi\rangle/p$, $L_{\psi'}=\log_p\langle\psi'\rangle/p$, $q=p^m$,
$$
 F_m=K(E[\pi^m]),\qquad F'_m=K(E[\bar\pi^m]).
$$
We use the completed global unit and actual ray root construction of [R2326](../notes/2026-12-12-exact-ray-capitulation-of-the-reflected-selmer-classes-and-its-stabilization-through-the-wild-tower.md). The ray allowed over $F_m$ is the connected place $\mathfrak p$; over $F'_m$ it is $\bar{\mathfrak p}$.

Let $P=(-6,3)$ be the fixed rational point. In the rational Mordell–Weil lattice at $p$ take a primitive generator $R$ of the kernel of the local elliptic point row, as in [R2232](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md). Write $r\in H^1(K,T)$ for its first CM Kummer projection, which is integral and strict at both $p$-places and at the old bad places. Write $z\in H^1(K,T')$ for the opposite Kummer projection of $P$. It is strict at the étale place and has the usual finite condition at its connected place. Choose compatible division generators, and denote the resulting *true* radical of $z$ on $F_m$ by $u_m(z)$ and that of $r$ on $F'_m$ by $u'_m(r)$. These are locally $q$th powers at the allowed ray places, so they have the specified locally trivialized ray root ideals by R2326. Define two actual marked fields:
$$
 \begin{array}{ll}
 L_m/F_m &\text{the order-}q\text{ translation field marked by }r,\\
 L'_m/F'_m &\text{the order-}q\text{ translation field marked by }z .
 \end{array}
$$
The second tower uses the fixed point $P$ and allows its connected ramification. The residual characters have full translation image even after adjoining the corresponding infinite scalar tower: the nonzero first residual mark has nontrivial tame character whereas that scalar tower is abelian. A closed subgroup of $\mathbf Z_p$ with nonzero image mod $p$ is the whole group. For $P$ one omits the finite set needed for primitivity, as in R2241.

**Theorem.** There are two scalars $a_p,b_p\in\mathbf Z_p$ independent of $m$ and a finite $h_p=v_p(a_p-b_p)$ such that the orders of the two transferred ray classes satisfy
$$
 \begin{split}
 \operatorname{ord}\left(j_{L_m/F_m}\kappa_{\mathfrak p}(u_m(z))\right)
        &\ \ge p^{\max(m-v_p(a_p),0)},\\
 \operatorname{ord}\left(j_{L'_m/F'_m}\kappa_{\bar{\mathfrak p}}(u'_m(r))\right)
        &\ \ge p^{\max(m-v_p(b_p),0)}.                                 \tag{1}
 \end{split}
$$
Use $v_p(0)=+\infty$, so a zero scalar gives the lower bound one. At every study prime a single one of these two towers, chosen once for that prime, therefore contains these genuine transferred classes of order at least $p^{m-h_p}$ for all $m>h_p$. At least one of the two specified alternatives holds for infinitely many distinct primes. In particular simultaneous full marked-ray capitulation of these two rational-point sequences is excluded at every study prime. The Selmer inputs are the actual points and use their true CM characters. The conclusion does not require semisimplicity of the one-sided Iwasawa module at the original division character.

The nonzero anticyclotomic height and its exact ordinary class-group reading by $w_m(P)$ are already theorems of [R1484](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) and R2232. The ordinary Bockstein calculation with the evaluating character strict is [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). We use their height without a new height nonvanishing claim. Here the two separate terms are evaluated on the true radicals in opposite scalar fields; the second evaluation requires a ray ideal with its local roots. A divided integral translation character survives on the top marked fields and gives (1).

## A divided ray character on the marked field

The following computation applies in either orientation. Write $\theta$ for its division character, $w$ for its connected place, $x$ for either of the indicated primitive integral marks, $F_\theta$ for the scalar field of precision $q$ and $A/F_\theta$ for its marked extension of order $q$. Fixing a basis gives a cocycle $x(g)\in\mathbf Z_p$ with
$$
             x(gh)=x(g)+\theta(g)x(h).
$$
On $G_{F_\theta}$ its reduction $\chi_x=x\bmod q$ is an ordinary additive character. On $G_A$ its values are multiples of $q$ and
$$
                \chi^\sharp_x(h)=x(h)/q\bmod q
$$
is again an ordinary additive character. Both belong to the one-sided ray character groups. At good places away from $p$ the local point cocycle is unramified and the division character is unramified. At an old bad place the local class is zero; the old inertia on the CM line is finite of order prime to $p$, so it is already killed in the first scalar field. A local coboundary therefore also vanishes on inertia upstairs. At the other $p$-place the mark is local zero and the division character is unramified. This proves the stated ray property for the divided character even when the original mark is the non-strict point $z$.

In fact
$$
               \operatorname{cor}_{A/F_\theta}\chi^\sharp_x=\chi_x.
                                                                        \tag{2}
$$
Take $\tau$ in the kernel of the entire scalar character with $x(\tau)=1$. Such an element exists by full image on the infinite scalar field. For $g\in G_{F_\theta}$ put $b=x(g)\bmod q$. The $q$ coset representatives $\tau^i$, $0\le i<q$, give the transfer summands $h_i=\tau^{-[i+b]_q}g\tau^i$. Thus $x(h_i)=x(g)+\theta(g)i-[i+b]_q$. Summing and dividing by $q$ gives
$$
            x(g)+(\theta(g)-1)(q-1)/2\equiv x(g)\pmod q.
$$
This proves (2). It implies for every actual one-sided ray class $c$ that $\chi_x^\sharp(j_{A/F_\theta}c)=\chi_x(c)$. In particular an observable value on a ray root downstairs is retained after transfer to the full-order marked field.

## The two height entries and the ray root with a ramified evaluator

Let $r_c$ denote the integral compact lift of $r$ over $K$, using the old and $p$-places. Existence follows from strictness, and uniqueness from the vanishing of the corresponding local invariant groups of $T$. Use the Weil pairing with a fixed common order in the trace, and put
$$
 a_p=(p-1)\operatorname{tr}_{K,c}(r_c\cup L_\psi\cup z),\qquad
 b_p=(p-1)\operatorname{tr}_{K,c}(r_c\cup L_{\psi'}\cup z).             \tag{3}
$$
Changing simultaneous trace conventions or the choice of a generator of the coordinate line changes the sign or unit factors in the matching evaluations and does not affect (1). Formula (3) itself uses the same trace in both terms.

For the first entry the evaluating mark $r$ is everywhere unramified on $F_m$ and split at the specified exceptional places. It reads the ordinary root ideal even when the ideal is given its one-sided local trivialization. Formula (2) of R2152 therefore gives its evaluation as $a_p\bmod q$, with the common Artin sign. The coefficient Bockstein of $z$ vanishes since $z$ is integral.

For the second entry the character evaluating on $F'_m$ can be ramified at $\bar{\mathfrak p}$. This time use the compact radical of $r_c$, paired with a generator of the $\bar\pi^m$-division line. Let $U$ be the spectrum of the ring of integers of $F'_m$ with both $p$-places and old bad places inverted. The radical is a class $\alpha_c\in H_c^1(U,\mu_q)$, with trivialization at the removed places. The image under $\mu_q\hookrightarrow\mathbf G_m$ is the class in $H^1_c(U,\mathbf G_m)$ of the divided ideal equipped with the indicated local roots, up to the simultaneous line-bundle sign. This follows either by representing the compact Kummer class by a global element with local $q$th roots, or by the Kummer sequence with the compact local terms. The local exact sequence for $H_c^1(U,\mathbf G_m)$ identifies its idèle classes with these local factors and the ideals of $U$ modulo principal idèles. Its projection onto the one-sided pro-$p$ ray group is precisely $\kappa_{\bar{\mathfrak p}}(u'_m(r))$. At places omitted from this one-sided modulus a unit root has trivial pairing with the unramified evaluating character. More explicitly, representatives may be chosen to have valuation zero at all removed places by weak approximation. Local roots at the allowed places are unique in their completed units; choices at old places differ only by roots of unity, with unramified Artin value zero.

Let $\partial_{\mu,c}$ be the compact Bockstein for $\mu_{q^2}\to\mu_q$. For any $q$-torsion ray character $\chi$ unramified outside the allowed places, the idèle Artin pairing gives
$$
              \operatorname{tr}\big(\chi\cup\partial_{\mu,c}\alpha_c\big)
                         =\pm\chi(\kappa_S(\alpha_c)).                  \tag{4}
$$
Indeed the inclusion of the coefficient sequence in the Kummer sequence for $\mathbf G_m$ identifies this Bockstein with the compact Kummer boundary of the above idèle class. On the divisors of $U$, the trace is evaluation of $\chi$ at the closed point by the Gysin trace formula. On the local factors it is the local Tate/Kummer trace, hence evaluation by local reciprocity. These generate the idèle description, and global reciprocity identifies the principal subgroup. This proves (4), including the contribution of a ramified evaluator on its own local roots.

Apply this to $\chi=z|_{F'_m}/t'_m$, with $t'_m$ the chosen division generator. Computing the compact Bockstein after contraction gives a cup with $(\psi'-1)/q$ on $F'_m$, in addition to the restriction of the coefficient Bockstein of $r_c$. In detail one lifts the compact cocycle and its local trivializations to precision $q^2$, pairs with the lifted generator, and subtracts the contracted coefficient coboundary. The first group argument multiplies that generator by $\psi'(g)$, so division by $q$ leaves $(\psi'(g)-1)/q$ times the original cocycle. The identical coefficient calculation on each local cochain gives the compact cup. This is the same calculation as R2152 with the compact factor on the Kummer side. The coefficient term is zero because the compact class $r_c$ has an integral compact lift. On $F'_m$ one has $(\psi'-1)/q\equiv\log_p\psi'/q\bmod q$, whose corestriction to $K$ is $(p-1)L_{\psi'}\bmod q$ since $[F'_m:K]=(p-1)p^{m-1}$. By the projection formula, changing the cup order back to (3) only changes the evaluation sign. Thus (4) for this actual ray class equals $\pm b_p\bmod q$.

## Nonvanishing and exact scope of the exclusion

By R2232 the difference of the two integral traces in (3) is, up to a nonzero convention factor, the anticyclotomic height of the old strict point $R$ against $P$. On the old rational two-plane the opposite-slot anticyclotomic height is a nonzero multiple of the alternating determinant by R1484. The local elliptic logarithm kills $R$ and is nonzero on $P$, so the determinant is nonzero. Hence $a_p-b_p\ne0$. At least one of $a_p,b_p$ has valuation at most $h_p$ for each fixed prime. Evaluating after transfer using (2) proves (1). One of the two alternatives must occur for infinitely many study primes since their union contains every sufficiently large study prime.

The conclusion exhibits a genuine high-order point ray class after marking for every split study prime in this set. It rules out simultaneous capitulation of the two indicated old inputs. It does not bound the remaining ray quotient arising from possible additional Tate–Shafarevich directions or bound $h_p$ uniformly in $p$.
