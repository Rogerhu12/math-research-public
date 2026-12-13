# R3232 — On every prescribed inert Hecke ball the entire supersingular kernel of the variable correspondence is the same six permutations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-on-every-prescribed-inert-hecke-ball-the-entire-supersingular-kernel-of-the-variable-correspondence-is-the-same-six-permutations.md)。以下保留全部证明正文。

# On every prescribed inert Hecke ball the entire supersingular kernel of the variable correspondence is the same six permutations

Keep the fixed full old level $M$, the good inert auxiliary prime $q$, the maximal-order CM center $x$, and the reduced norm $m=1+10M^2q$ in the [six-return theorem](../notes/2026-12-13-six-actual-supersingular-returns-on-the-fixed-quaternionic-curve-give-a-nonzero-original-angular-digit-at-every-depth.md). Choose a fixed good prime $\ell$ inert in $K=\mathbf Q(\sqrt{-3})$ with $\ell\equiv-1\bmod M$, and fix **in advance** an arbitrary integer $R\ge0$. Use $\ell>3$ outside the fixed exclusions. The full projection to the supersingular graph of the rooted $\ell$-isogeny ball of radius $R$ at $x$ is injective for $q$ sufficiently large. A change of the auxiliary progression, depending only on $M,\ell,R$, makes the following hold:
$$
    (T_m)_{B_R\times B_R}=
                    \sum_{\zeta\in\mu_6} [\,1+M\zeta j\,]\big|_{B_R}.
                                                                         \tag{1}
$$
Here $j^2=-10q$. This states the actual kernel on ordered pairs of old-marked centers **together with the transport of every projective study flag**. Each of the six integral self-isogenies from the root acts bijectively on every sphere of the ball via its $\ell$-adic matrix. In particular there is no variable-norm arrow between different radii. All $T_m$ arrows from the ball not accounted for in (1) have their other endpoint outside the ball.

For every sufficiently large study prime different from the fixed sieve primes, one can also impose $q\equiv-1\bmod p^b$ for any $b$. A prior fixed Frobenius condition compatible with inertness can be retained whenever the additional sieve primes are chosen outside its ramification, with any already imposed compatible local conditions kept. Under the study congruence the simultaneous action on the study flags is the same six Möbius transformations as in the six-return theorem. Formula (1) controls the restriction of the entire correspondence to any preassigned finite region, without controlling its action through the complement of that region.

## The inert ball and its marked paths

The center of the nonsplit local torus at $\ell$ is the root. For two cyclic paths $f_v,f_w$ of lengths $r,s\le R$ from $x$ ending at isomorphic marked objects, the composite $f_w^\vee i f_v$ has norm $\ell^{r+s}$. For $\ell^{2R}<10q/3$, the six-return centralizer estimate puts it in $\mathcal O_K$. Since $\ell$ is inert, $r+s$ is even and it is a unit times $\ell^{(r+s)/2}$. The old marking forces the unit to be a sign: the composites act as powers of $\ell\equiv-1\bmod M$ on the marking, and no other CM unit reduces to a sign at the fixed fine level. The associated projective local action is the identity. Thus $v=w$ in the original tree, as in the [split-cone injectivity proof](../notes/2026-12-13-every-nonzero-fixed-curve-hecke-reading-propagates-with-its-specified-flag-test-to-at-least-a-fourth-root-of-the-supersingular-centers.md). Reversing an edge in the fine marked graph is permitted: the resulting scalar $-1$ on the full torsion frame is identified by the actual isomorphism $[-1]$. On projective flags any nonzero scalar acts trivially. The six-return count at the root used fixed identifications of target frames, and counted the unique representative acting as the identity on them.

## Simultaneous removal of the lower norm terms

Choose the progression also to have $\ell\nmid m$, possible since $\ell>3$. Suppose a cyclic $m$-arrow $h$ runs from $v$ to $w$ in the ball. It gives an integral root endomorphism
$$
                      \alpha=f_w^\vee h f_v,\qquad
                     \mathrm{nrd}(\alpha)=d m,\quad d=\ell^{r+s}.
$$
Use the exact order from the six-return theorem with $\delta=\sqrt{-3}$, writing $\alpha=(u+vj)/\delta$, now with $u,v\in\mathcal O_K$ denoting the two coefficients. Then
$$
                    N(u)=3d+10q(3dM^2-N(v)).
$$
For each $d=\ell^k$, $0\le k\le2R$, exclude all of the finitely many possibilities $0\le N(v)<3dM^2$, exactly as at the root: choose a new inert prime coprime to $30dM(3dM^2-N(v))$ and prescribe $q$ modulo its square so the right hand side has valuation one. Make separate choices for all pairs of parameters. The progressions have nonzero residues at their distinct primes. For $q$ sufficiently large $N(v)>3dM^2$ is already impossible. This leaves exactly $N(u)=3d$, $N(v)=3M^2d$. In particular odd $r+s$ is impossible at the inert $\ell$.

For $r+s=2k$, both $u$ and $v$ are divisible in $\mathcal O_K$ by $\ell^k$. Dividing $\alpha$ by $\ell^k$ gives an actual integral endomorphism $\beta$ of reduced norm $m$: the remaining gluing congruence modulo $\delta$ survives division by $\ell^k$. At $\ell$ it is a unit. The projective $\ell$-adic action of $\beta$ carries $v$ to $w$, because the rational identification $f_w^{-1}h f_v$ differs from $\beta$ only by a scalar. As $\beta$ fixes the root, the two vertices have equal distance $r=s$. It follows that $\beta=f_w^{-1}h f_v$ is the genuine root endomorphism transporting the path and that it preserves the full old mark. The root classification now gives one of the six arrows, with no extra scalar. Conversely, since the root arrows have degree prime to $\ell$, each transports any chosen cyclic $\ell^r$ subgroup to another cyclic subgroup of the same order. Quotienting by the transported subgroups gives just the asserted $m$-arrow on marked targets. The six remain distinct as marked arrows whenever counted with multiplicity in this kernel. This proves (1).

The extra finite congruences are compatible with Dirichlet and with Frobenius selection in a fixed field unramified at their new primes. Indeed the product of the new cyclotomic fields is ramified only at those primes, and the inertia groups there generate its Galois group. Its intersection with the old field is consequently trivial. The choices at $\ell$ and at the old primes have to be made compatibly in advance.

## Forcing true auxiliary conductor

One can demand an additional useful property of the characteristic-zero targets. For any preassigned finite set of new inert primes $r_i>3$ outside the old level, different from $\ell,p$ and compatible with the Frobenius selection, require $v_{r_i}(m)=1$. These are nonzero residue conditions on $q\bmod r_i^2$ and can replace or supplement the exclusions just used. They can include primes $r_i\equiv-1\bmod p^a$ for a prescribed $a$. Every cyclic $m$-isogeny from the characteristic-zero maximal-order CM source has descending $r_i$-step at each of them: the nonsplit torus has no stable line on the two-dimensional residue representation. Hence the CM conductor of **every** characteristic-zero target is divisible by $\prod r_i$. The same holds in particular for the targets specializing to the six root returns. Their specialization can coincide with the original center despite these arbitrarily prescribed extra conductor primes. The complete $T_m$ eigenvalue on the original CM elliptic curve is zero whenever $m$ has one such inert prime to odd valuation. Equation (1) identifies the finite-region part of this vanishing full Hecke sum; no cancellation of its exterior part is implicit.
