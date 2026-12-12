# R2445 — A strict and a relaxed place give an integral Pfaffian modulo the full tame norm even at anomalous conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-strict-and-a-relaxed-place-give-an-integral-pfaffian-modulo-the-full-tame-norm-even-at-anomalous-conductors.md)。以下保留全部证明正文。

# A strict and a relaxed place give an integral Pfaffian modulo the full tame norm even at anomalous conductors

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $r$ be a sufficiently large **split** study prime. Choose one completed CM line $T$ over $O=\mathbf Z_r$. Let $q=\mathfrak q\bar{\mathfrak q}$ be a good split auxiliary distinct from $r$ with $r^a\mid q-1$, $a\ge1$. We allow $r\mid\#E(\mathbf F_q)$. Take the angular quotient $G_q$ of order $r^a$ and optionally a product $G'$ of angular cyclic quotients at other regular primes. Write
$$
       R=O[G_q\times G'],\qquad \nu=\sum_{g\in G_q}g.
$$
Use the actual imprimitive marked CM element $Z$ omitting the pairs of Euler factors at the indicated auxiliary primes, as in [the integral comparison](../notes/2026-12-12-two-integral-euler-corrections-and-the-quaternionic-quadratic-moment-at-every-regular-conductor.md). For a marking allow a finite unramified coefficient extension.

**Theorem.** For the tautological twist of $T$ over $R$ impose the zero local complex at $\mathfrak q$, the unrestricted one at $\bar{\mathfrak q}$, and the usual conditions elsewhere. Its Selmer complex has a minimal model
$$
           [R^m\xrightarrow{N}R^m],\qquad N^t=-N ,
$$
in degrees one and two. The augmented kernel has rank $c=\operatorname{corank}_{\mathbf Z_r}\operatorname{Sel}_{r^\infty}(E/\mathbf Q)$, and $m\ge s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$. In the integral quotient by $\nu$,
$$
                     Z=u\operatorname{Pf}(N)^2,\qquad u\text{ a unit}.   \tag{1}
$$
The zero condition is a derived fiber of the map to the full local cochain complex. In particular local invariants can contribute in degree one.

## The unrestricted global determinant

For the moment impose no conditions at either prime of $q$. Take the initial set containing the bad primes, the study places and all indicated conductor primes. We first justify the integral determinant comparison here. The local hypothesis 3.12 in [Kataoka–Sano](https://arxiv.org/pdf/2203.08342) need not hold at the two extra places. Instead use [Johnson-Leung–Kings, Theorems 5.6 and 5.7, and §7](https://arxiv.org/pdf/0804.2828), for the full ray Iwasawa algebra of modulus $\mathfrak f r^\infty$, with $\mathfrak f$ containing the prime-to-$r$ CM conductor and the auxiliary primes on both sides. Choose $\mathfrak f$ with precisely these prime divisors and sufficient exponents. Their equivariant theorem is integral at the height-one primes over $r$ by their split-prime theorem, including when the finite group has $r$-torsion.

Here is the specialization in determinant terms. Use their inverse tautological action on the Tate twist, sending it to the character of $T$ times the angular twist. This is possible since the character after untwisting by the cyclotomic character is abelian of the indicated ramification. Work on the local factor through which this map passes. The smoothing ideal $J_\Omega$ is the unit ideal there: the fixed smoothing Frobenius at $(11)$ gives the unit with augmentation $132$ up to a unit in the [cofactor calculation](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md). Here we may exclude $q=11$ since it is inert. Equivalently the residual character is away from the cyclotomic component by old inertia. The elliptic unit in the equivariant theorem therefore generates the inverse determinant lattice in the generic cohomology line. This assertion uses their natural determinant identification through the inclusion of the smoothed units.

The global complex on this local factor has a two-term free model $[\Omega^{h+1}\xrightarrow{\partial}\Omega^h]$, writing $\Omega$ for the factor. Indeed the residual degree-zero invariants vanish by old inertia, the global cohomological dimension is two, and the Euler characteristic is minus one. Perfectness and derived coefficient change here are those of the equivariant theorem. Generically the signed maximal minors generate the inverse determinant in the kernel line. The equality with the elliptic unit times a unit holds in the integral free source since it holds over the total quotient ring and degree-one cohomology embeds in that source. It therefore specializes as a cochain identity even at characters where the rank jumps. The norm-compatible elliptic unit specializes to the smoothed twisted class, retaining the omitted factors at the primes of $\mathfrak f$.

Append the rank-one singular row at $r$. The [unramified local row calculation](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md) uses only the unramified extension at $r$, nonanomalous reduction there, and the reciprocity formula with the conductor primes omitted. In particular there is no division by a $q$-Euler factor. Thus the determinant of the square complex $C_{\rm rel}$ with both $q$-places unrestricted generates $(Z)$, with compatible bases up to a group-ring unit. All other auxiliary places are regular and their local complexes vanish. The unramified splitting of the local marking is an invertible change of row.

## The strict mapping cone

Write $\mathcal T$ for the twisted line. Pass to
$$
     C=\operatorname{fib}\big(C_{\rm rel}\longrightarrow
                              R\Gamma(K_{\mathfrak q},\mathcal T)\big).
$$
The local complex is the Frobenius cone on the two-term tame inertia complex $[R\xrightarrow{\sigma-1}R]$, with $\sigma$ a generator of $G_q$ (choose an inertia generator accordingly). This follows by first taking wild and prime-to-$r$ inertia invariants, then using the procyclic resolution and the unramified quotient. Frobenius acts on this complex with the usual conjugation correction in degree one. We need no inverse of its Euler factors.

Use the two copies of the same inertia bases in the cone. Over a characteristic-zero character nontrivial on $G_q$ the inertia complex is acyclic. The based torsion of its Frobenius cone is one up to the fixed determinant sign: the two copies have opposite shifts and their torsions cancel, independently of the off-diagonal map. This can also be checked by eliminating the two $\sigma-1$ pivots. Hence over every such character the determinant comparison from the triangle identifies the two square determinants up to the **same** integral basis unit, including when the determinants vanish. To see the integrality of the basis comparison, form the based cone before specialization and use the determinant of its underlying graded free modules. Cancellation of contractible free pairs and changes to minimal bases multiply that determinant by units of $R$. Only the acyclic local trivialization is computed characterwise, and it is the constant sign in the chosen bases.

The quotient $R/(\nu)$ is free over $O$: its polynomial in $\sigma$ is the monic $1+\cdots+\sigma^{r^a-1}$, and the other factors are unchanged. Its characteristic-zero characters are precisely those just tested. This proves $Z=u\det C$ in that quotient, where $\det C$ denotes the differential determinant in two-term bases. No division by $|G_q|$ has been made.

## Alternation with complementary local conditions

Conjugate coefficient duality, as in [the regular presentation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md), is linear over $R$. It exchanges the zero condition with the full one at the conjugate place. At the split study places the ordinary CM line has the full condition at one and the zero condition at the other, by local invariant vanishing, nonanomalous reduction and the formal logarithm. This holds as complexes by reduction, local duality and the free unramified row calculation. At fixed bad and regular auxiliary places the complexes vanish. Thus there are just complementary sets of strict and unrestricted places in the compact-support duality pairing. Global residual invariants and their duals vanish. Perfection, this duality and the vanishing in degree zero give a minimal two-term square model $[R^m\xrightarrow{M}R^m]$.

We give the sign check since a fresh direction need not have invertible tangent on this enlarged residual space. The pairing defining the self-duality is the cup product of one input with the conjugate pullback of the other, followed by compact trace in degree three. On chosen line generators the coefficient pairing is multiplication into $R(1)$: the product of the characters after conjugating the second is cyclotomic. Under interchange and conjugation this multiplication acquires a minus sign **relative to the natural action on the target**, since complex conjugation acts by $-1$ on the Tate generator. The compact trace is invariant for that natural action. Graded interchange in degrees one and two has sign $+1$. Thus the residual pairings in orders $(1,2)$ and $(2,1)$ are opposite transposes.

More explicitly, the partial compact supports used here are fibers of localization at complementary sets of places. Their relative cup product takes values in the fiber for the union, i.e. compact support. Swapping the factors gives the graded sign by cup commutativity with these supports: in the cone formula at each place just one input has a specified null homotopy, which is cupped with the restriction of the other input. The ordinary cup interchange homotopy applies also to this null homotopy by naturality. Equivalently use the product on extension by zero at the two complementary sets, whose tensor product is supported away from their union. There is no choice of a common local isotropic splitting at an anomalous place. This pairing is perfect by compact Poitou–Tate duality, or by the full compact-support pairing and local duality in the two localization triangles. These descriptions commute with reduction; the scalar trace on the group algebra is perfect by the coefficient-of-identity map.

Write the resulting degree-one and degree-two pairing matrices so that the chain relation is $F_2M=M^tF_1$. Indeed the cocycle relation on two degree-one inputs is $B(dx,y)=B(x,dy)$, with $B(x,dy)=x^t F_2 M y$ and $B(dx,y)=x^t M^t F_1 y$. Modulo the maximal ideal we have $\bar F_1=-\bar F_2^t$ by the sign just proved, and both are invertible by perfectness. Thus
$$
           N=F_2 M-M^t F_2^t=(F_2-F_1^t)M
$$
is alternating and an invertible row change since $r$ is odd. This proves (1).

At the augmentation over the fraction field both $q$-local complexes vanish by the good Weil eigenvalues. Hence the kernel rank is $c$ by the original CM comparison. Residually the original Selmer space of dimension $s$ maps into the relaxed degree-one group. Imposing strictness on its classes costs at most the dimension of local unramified $H^1$ at $\mathfrak q$, equal to the dimension of local $H^0$. The latter injects into the new degree-one group by the cone sequence since global invariants vanish. Thus $m\ge s$, as asserted. This argument proves (1) only for split study primes; it does not assume the singular height-one vanishing conjecture for inert primes.
