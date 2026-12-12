# No geometric isogeny between the three conjugate two-root curves at any height

Keep a fixed $d\ge1$ and one good unmodified profile as in [the joint odd-level theorem](R2119-full-joint-odd-level-images-for-the-actual-two-root-elliptic-curves.md). For each of the three cyclic pairs put
$$
   A_i:\ y^2=u(u-z_i^d)(u-z_{i+1}^d),\qquad
        t_i=(z_i/z_{i+1})^d,\qquad J_i=j(A_i)=
              \frac{256(1-t_i+t_i^2)^3}{t_i^2(1-t_i)^2}.
$$

**Theorem (proved).** For all sufficiently large actual exceptional $p$ the three $J_i$ are distinct, each generating the cubic field of its omitted label. The $A_i$ are pairwise geometrically nonisogenous. In particular none can be geometrically isogenous to any elliptic curve over $\mathbf Q$, including the original one. This applies to integral as well as nonintegral input.

## 1. Distinctness and local sizes

The unordered pairs are permuted like the binary labels and a pair reversal or a negative Cartan sign only inverts its parameter, so the three invariants have the asserted permutation action. At a true pole all $t_i$ are close to one by §3 of [the companion formulas](R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks.md). For integral input they converge uniformly to one at the chosen archimedean embedding by §4 there and $H\gg p$. None is a root of unity by the pair height bound. The six anharmonic transformations describe every fibre of the displayed rational invariant; this follows by invariance and degree six, or the finite group quotient on a projective line. Of these transformations only the identity and inversion carry a point near one to a point near one. This also holds over the true poles by reduction, since the other four carry one to zero or infinity. Equality of any two $J_i$ would imply equality of all three by a cyclic rotation. The three $t_i$ would then be choices among $t,t^{-1}$ with product one, impossible. Thus the stabilizer of each invariant is exactly that of the omitted label.

Write $b=b_r\asymp\sqrt p$ and $g=g_r>0$ bounded as in the companion formulas. At a true pole, with $d_q=-v_q(j(E))/p$, the three positive numbers $-v_q(J_i)$ are, up to order,
$$
                   (2b+g)d_q,\quad 2bd_q,\quad 2bd_q .
$$
Indeed the $z$-differences have orders $(b+g/2)d_q,bd_q,bd_q$, and raising to the fixed power $d$ preserves these orders for large $p$ since $q\ge2p-1$. For integral input the corresponding $\log |J_i|$ are
$$
                   (2b+g)L_\infty+O_d(\log p),\quad
                      2bL_\infty+O_d(\log p),\quad
                      2bL_\infty+O_d(\log p)
$$
by §2 of [the twist rank theorem](R2119-mordell-rank-over-the-actual-cubic-radicals-and-a-twist-sensitive-residual-bound.md) and the same difference comparison near one, with $L_\infty=(H+O(1))/p\gg1$. In either case the three sizes have ratios tending uniformly to one.

## 2. The center of an isogeny triangle

Suppose two curves are isogenous over the algebraic closure. Then all three are, by cyclic rotation. They are non-CM by the joint odd-level theorem. We recall explicitly the lattice description in this case. With any one curve as origin, homothety classes of full lattices in its rational $l$-adic Tate spaces describe the isogeny class, taking the original lattice at all but finitely many primes. Indeed a rational isogeny identifies rational Tate spaces; any two such identifications differ by rational scalar by the non-CM hypothesis. Conversely enlarge the original lattices after homothety and quotient by the finite subgroup given by the successive lattice quotients in the rational spaces modulo the integral lattices. This determines the target up to isomorphism: local scalar ambiguities are powers of $l$ up to units and can all be absorbed by one rational scalar. The distance between two local vertices is the difference of the two elementary divisor exponents. The cyclic isogeny between two vertices has degree the product of the primes to these distances, by normalizing the smaller exponent to zero. It is unique up to sign by the rank-one homomorphism group. In particular Galois preserves each local distance.

At each $l$ these vertices form a tree under distance-one adjacency. Indeed relative to a root every other lattice can be normalized to a sublattice with cyclic quotient of order $l^a$, $a>0$, and has just one adjacent vertex closer to the root, given by the unique intermediate sublattice of cyclic index $l^{a-1}$. The other neighbors extend the path by one, by reduction of a basis modulo $l$.

The three local distances are equal by the cyclic symmetry. In a tree the three pairwise paths therefore have a unique common center at equal distances $a_l$ from the three vertices. This includes the case of three coincident local vertices with $a_l=0$. The collection of centers specifies one geometric isomorphism class, fixed by Galois by uniqueness since the set of three input vertices is preserved. Take a rational elliptic model $B$ of its rational invariant. The corresponding cyclic subgroups on $B$ leading to the three endpoints are permuted by Galois by uniqueness. For each $l$ with $a_l>0$ their $l$-parts have order $l^{a_l}$ and reduce to three distinct directions on $B[l]$ by the disjoint first edges at the center.

## 3. Only two small distances survive

The projective image on $B[l]$ for such an $l$ has order at most six since it preserves a set of three distinct lines and a projectivity fixing all three is trivial. For $l>37$ this is impossible by [the exact remaining image theorem](R1-exact-remaining-image.md): the full image and the full nonsplit normalizer both have larger projective order. For any odd $l\le37$, apply the joint odd-level theorem at the product of these finitely many primes. The cyclic isogeny from an endpoint back to the center has unique kernel, hence an invariant subgroup of order $l$ on the endpoint over $L$ (and after adjoining roots of unity). This contradicts the full special linear image.

It follows that the common branch degree is $2^a$, $a\ge1$. On $B[2^a]$ an automorphism fixing the three cyclic subgroups is scalar: two generators form a basis and the two coordinates of the third are units. Hence the projective image embeds into $S_3$. If $a\ge3$, determinant modulo squares surjects onto $(\mathbf Z/8)^\times$ by the Weil pairing on the rational model. This has order four and exponent two, impossible for a quotient of any subgroup of $S_3$. Thus $a=1$ or $2$ and all three pairwise cyclic degrees equal $D=4$ or $16$, respectively.

## 4. The three cusp parameters

Choose a true pole when available, otherwise the archimedean embedding of §1. At a true pole use local Tate parameters $Q_i$ over the algebraic closure. At infinity take the small nomes with invariant $J_i$; then $-\log|Q_i|=\log|J_i|+o(1)$. For a cyclic isogeny of degree $D$ the target parameter has the form
$$
              Q_j=\zeta_b^{\,c}\,Q_i^{a'/b},\qquad
                a'b=D,\qquad \gcd(a',b,c)=1 .
$$
This is the triangular lattice description of the degree-$D$ cyclic correspondence: in the complex case one uses period $(a'\tau_i+c)/b$ with cyclicity given by the first Smith divisor. For a Tate curve the kernel meets the roots of unity in order $a'$ and its quotient by this intersection has order $b$. Killing $\mu_{a'}$ by the power map leaves the added period $\zeta_b^c Q_i^{a'/b}$, with the same elementary-divisor criterion in the lattice of roots and fractional periods. The small parameter is uniquely determined by the invariant since $1/j(Q)=Q+O(Q^2)$ is invertible near zero. All parameters in this fixed finite correspondence are small, using large $p$ at infinity and positive valuation at a finite pole.

By §1 the ratios of the parameter log sizes or valuations tend to one. The finite list forces $a'=b=\sqrt D$ on each edge. At a true pole this already contradicts the two distinct depths. In all cases each pairwise ratio must be a primitive $\sqrt D$-th root of unity. For $\sqrt D=2$ or $4$ a product of three such roots cannot equal one, since the three exponents are odd. Taking the ratios cyclically gives the final contradiction.
