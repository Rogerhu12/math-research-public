# R1796 — One de Rham line controls the entire ramified jet and all three mixed divisibilities

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)。以下保留全部证明正文。

# One de Rham line controls the entire ramified jet and all three mixed divisibilities

Take $p\equiv71\bmod120$, $F=\mathbf Q(\sqrt{-p})$, $O=\mathcal O_F$, $E=E_{225}$ and the notation of [the rational supersingular fiber](../notes/2026-12-10-a-rational-supersingular-fiber-and-the-exact-class-logarithm-of-every-descending-line-in-the-wild-test.md). Use sufficiently large $p$, the fixed differential $f=\phi^*\omega_E$ at level $N=24300$ and the squarefree auxiliary product $r$ allowed there, including $r=1$. Put $k=\overline{\mathbf F}_p$. We recover the **whole** local obstruction modulo two differences in the trace kernel from a finite diagram in characteristic $p$. Only the choice of one line complementary to the Hodge line is needed to match different old disks through degree $2p-1$. In particular this keeps the second coordinate in [the two local obstructions](../notes/2026-12-10-the-second-wild-local-obstruction-in-degree-p-plus-two-and-its-trace-formula.md).

## A torsor with the wild coordinate still present

Over each $(V,C)\in\mathcal S_r$ add a line
$$
    L\subset H^1_{\rm dR}(V/\mathbf F_p),\qquad
                           L\ne H^0(V,\Omega^1).
$$
There are $p$ choices. Transport the line by inverse pullback under the same isogenies as before. This enlarged set is a torsor for $\operatorname{Pic}(O_{pr})$. In fact $\pi=\sqrt{-p}$ acts on de Rham cohomology by a nonzero nilpotent of rank one with kernel and image the Hodge line. One can see the rank integrally from the action on crystalline cohomology: its square is $-p$ and its determinant has valuation one. Reduction gives the asserted nonzero nilpotent, and Frobenius kills the Hodge line. The units of $O/p$ modulo scalars are thus simply transitive on the complementary lines. They act independently of all tame choices by the order class sequence, which proves the torsor claim. We label the wild element $1+\pi$ by one, with the quotient-isogeny convention. Its powers give all the wild translations. In particular, if an old transport $\mathfrak a$ has $\mathfrak a^h=(a+b\pi)$ locally at $p$, its wild coordinate in the splitting through $\operatorname{Pic}(O_p)$ is
$$
                             b/(ha)\pmod p .
$$
Indeed its $h$-th power acts on that fiber by the principal unit class, and $h$ is prime to $p$. This formula is independent of the tame logarithms. The choice of origin on the enlarged set is made once.

## Why the line suffices even beyond degree p

Take on a rational old disk a smooth parameter $t$ over $\mathbf Z_p$ centered modulo $p$ at $x_V$. Write $J_V$ for the space
$$
             d\big(k[[t]]/(t^{2p})\big)
                      \ \subset\ \big(k[[t]]/(t^{2p-1})\big)dt,      \tag{1}
$$
where the differential is taken first on series and then truncated as indicated. A transported isogeny induces pullback on these spaces. We claim that any two prime-to-$pN$ ideal transports of the same old source to the same old target carrying the same prescribed complementary line to the same line induce **identical** maps of disks modulo $t^{2p}$. There is no condition on their degrees relative to $p$ beyond invertibility and the stated levels.

It is enough to compare a self quasi-isogeny. Since the old sources and transports are rational over $\mathbf F_p$, it lies in $F^\times$, is a unit at $p$ and acts by a scalar modulo $p$ in $O/p$, by the complementary line. Clear a scalar denominator prime to $p$ so it is an endomorphism $\alpha\in O$ of degree prime to $p$. This operation has no effect on the deformation map: a scalar isogeny prime to $p$ induces the identity on deformations. One can choose the clearing denominator prime to $N$ as well when comparing the indicated transports. Quotients and compositions of branches here use the rigidified special-fiber identification, and the sign is ineffective on the moduli disk.

Choose a descending CM lift $y$ in this old disk of conductor $p$. Its horizontal maximal-order neighbor is in the chosen orientation. The old prime above $p$ is principal and the orientation of the old level is preserved. The endomorphism $\alpha$ lifts at $y$, since the order there is $\mathbf Z+pO$ and $\alpha$ is scalar modulo $p$. Its reduction is the specified endomorphism, by the induced orientation on the descending neighbor (conjugation by the reduction of the descending isogeny commutes with $\pi$). Therefore the corresponding self-branch $b_\alpha$ of the deformation disk fixes $y$. The branch is defined over $\mathbf Z_p$, because both the special endomorphism and the old marked point are rational and its prime-to-$p$ kernel lifts uniquely. By the valuation calculation of [the horizontal trace](../notes/2026-12-10-the-three-horizontal-coefficients-of-the-ramified-heegner-trace-and-every-mixed-tame-slope.md) one has $v_p(t(y))=1/(2p)$, with $v_p(p)=1$. If any coefficient of $b_\alpha(t)-t$ in degrees less than $2p$ were a unit, the lowest unit coefficient would give the unique term of minimal valuation on substitution of $t(y)$. This contradicts the fixed point. Hence
$$
                         b_\alpha(t)=t\bmod(p,t^{2p}).              \tag{2}
$$
In fact a scalar class modulo $p$ also fixes the maximal-order lift, but the one descending lift already proves (2). This argument uses the ramification degree itself, so no truncation of a connection before its $p$-th coefficient is required.

## The six-dimensional quotient

Fix a base source and complementary line. Let $J$ be (1) there, and $\sigma$ the pullback of the self-branch for $1+\pi$, using scalar clearing or equivalent ideal representatives away from the old level as necessary. Such a representative is obtained by requiring the same local unit class at $p$ and a unit at all other specified primes by approximation. Equation (2) makes the action independent of that choice, and $\sigma^p=1$ on $J$. Write $z=\sigma-1$. Then
$$
            J\simeq k[z]/z^p\ \oplus\ k[z]/z^{p-2},
                 \qquad \dim_k J/z^3 J=6 .                         \tag{3}
$$

Here are details including the loss from differentiation. Use the local ramified degree-$p$ layer over $F_p$ of the original wild calculation, writing $F_p$ here for the completion of $F$ at its ramified prime. Call the top field $D$ and let $M=\mathfrak m_D/p\mathfrak m_D$, extending its residue scalars to $k$. The local freeness in [the wild degree-$p$ argument](../notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md) gives two free regular summands for $M$. The parameter $t(y)$ is a uniformizer, and the action on it is by the corresponding CM transport branch, up to inversion of the generator. Inversion preserves each $z$-power image, and we take matching actions. Equivalently the $p$ wild translates of a chosen descending line are obtained by multiplying it by the classes of $1+\pi$ in $(O/p)^\times/\mathbf F_p^\times$. This also identifies the action on the reduced disk to the precision of (2).

A residue basis of $M$ is $t(y)^i$ for $1\le i\le 2p$. Sending these elements to $d(t^i)$ in (1) is equivariant. Indeed a term divisible by $p$ and of positive degree vanishes in $M$, and a constant divisible by $p$ is a multiple of $t(y)^{2p}$ there. Hence substitution followed by differentiation agrees with reduced pullback. The kernel is exactly the two-dimensional span of $t(y)^p,t(y)^{2p}$. A two-dimensional module with unipotent action is killed by $z^2$ and is contained in $z^{p-2}M$ by freeness. Moreover this kernel is cyclic of length two. The lower break is one in the wild degree-$p$ layer, so $\sigma t(y)-t(y)$ has valuation two in uniformizer units. Raising to the $p$-th power gives a nonzero term in degree $2p$ modulo $\mathfrak m_D^{2p+1}$, the intervening binomial terms disappearing. Thus $z t(y)^p$ spans the last line. Dividing a free module of rank two by such a cyclic submodule gives (3), by moving a primitive multiple before $z^{p-2}$ to the first basis vector. In particular differentiation induces an **isomorphism**
$$
                             M/z^3M\xrightarrow{\;\sim\;}J/z^3J.    \tag{4}
$$

## The actual mixed tests

Choose a base object including the line, and let $\chi_0$ be the wild homomorphism through $\operatorname{Pic}(O_p)$ normalized above. For each $B=(V,C)\in\mathcal S_r$ take the unique line above it with $\chi_0$-coordinate zero. Transport from the base old disk to $V$ by any ideal sending the base object to this lifted object, then quotient by the transported lines $C$. Let $D_B\in J$ be the pullback of the actual $f$ through these two maps and truncation. This is well defined by (2). It is exact at the indicated precision because $E$ is supersingular, so the Cartier operator kills $\omega_E$ and its pullbacks. The same identification works if the base disk is chosen before the initial $r$-quotient: the quotient is étale, and the squares of the ideal transports with these quotients commute.

For an additive tame slope $s$ from the logarithms of the rational fiber, the local vector for the wild trace of direction $\chi_0+s$, after differentiation, is
$$
                           \sum_B \sigma^{-s(B)} D_B .              \tag{5}
$$
Indeed use as representatives of the trace precisely the objects in the kernel of $\chi_0+s$, which translate the preceding lifts by $-s(B)$. The horizontal prime shift has order dividing two. A shift of initial point is a common unit action and does not change divisibility. To compare with the formal logarithm in (4), the reductions of the individual projected points are killed by $p+1$, since the quotients and old markings are over $\mathbf F_{p^2}$ and Frobenius squared on $E$ is $[-p]$. The parameter of each quotient may be evaluated after unramified extension. The differential of the logarithm of the point multiplied by $p+1$ is $(p+1)f$, reducing to $f$. For precision, the height-two formal logarithm is integral below degree $p^2$: in its derivative the coefficient at every index $j-1$ with $p\mid j$ vanishes modulo $p$ by Cartier, enough for $j<p^2$. Higher degrees have denominator valuation at most $v_p(j)$ and $j-2p\,v_p(j)>2p$ for $j\ge p^2$ at the retained primes. Constant shifts divisible by $p$ at the disk origin make no contribution to the differentiated reduction. These facts justify (5) without an integral logarithm assumption in arbitrarily high degrees.

The compact local trace kernel for the formal group is the first difference of the whole lattice by local freeness. Thus the obstruction modulo its second differences is tested by membership in $z^3M$ after reduction: the quotient of the trace kernel by its second differences is killed by $p$ **on the trace kernel** for odd $p$, from $1+\cdots+\sigma^{p-1}=0$ there. More explicitly, if a trace-zero vector is $z^3 w+p v$ then $v$ has trace zero in the torsion-free lattice and hence belongs to its first differences. This proves the claimed equivalence. The actual trace is in the kernel by the norm relation of the wild test. It follows by (4) that the entire local condition for all slopes is equivalent to
$$
 \boxed{\quad
        \sum_B D_B\in z^3J,\qquad
        \sum_B u_q(B)D_B\in z^2J,\qquad
        \sum_B u_q(B)u_{q'}(B)D_B\in zJ
                               \quad(q,q'\mid r).
       \quad}                                                       \tag{6}
$$
For this, expand $(1+z)^{-s}=1-sz+(s^2+s)z^2/2$ modulo $z^3$ and vary the coefficients of $s$ in $\mathbf F_p$. Degree two is less than $p$. The constant, quadratic and then linear coefficients give exactly (6), since both blocks in (3) have length at least three. The conditions are unchanged by translation of origins as a system. The rational-fiber term using just the tangent is one coordinate of the last test. Every sum here uses the same actual differential.

By the cited wild descent, residual Selmer dimension at least three forces (6). Thus failure of any one inclusion suffices for the vanishing of the entire original usual primary. The proof does not furnish such a failure for infinitely many primes. It reduces the full local test for wild differences to one exact differential on each old disk, transported using only a line on the special fiber and the actual tame labels.
