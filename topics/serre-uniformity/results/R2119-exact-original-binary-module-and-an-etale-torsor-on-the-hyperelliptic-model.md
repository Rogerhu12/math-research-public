# The actual binary module on the hyperelliptic model

Keep the weighted intersection $X$ and hyperelliptic curve $C=C_d$ of [the exact isogeny construction](R2119-a-rational-hyperelliptic-jacobian-in-the-exact-cubic-isogeny-class.md). Write $V=E[2]$, $l=\sqrt k$, and let $\Omega=\{l,-l\}$ with its natural Galois action. All group schemes here are over $\mathbf Q$.

**Theorem (proved).** The Weierstrass points of $C$ form the Galois set $\Omega\times V$. In particular
$$
 \mathbf Q(\operatorname{Jac}(C)[2])=K\mathbf Q(E[2]),\qquad
 \operatorname{Jac}(C)[2]\simeq
 \mathbf F_2^2\ \perp\ (\mathbf F_2[\Omega]\otimes V).
$$
This is a symplectic decomposition with a trivial hyperbolic plane and two orthogonal copies of the original Weil module exchanged according to the Cartan character. In particular the rational two-torsion has order four. Moreover $X$ is an étale torsor under the original $E[2]$ over a rationally defined genus-two curve, and the Prym of this degree-four cover is rationally isogenous to $\operatorname{Jac}(C)$.

## 1. The eight points

The hyperelliptic quotient of $C$ is the quotient of $X$ by the individual flips at the two old points $0,\infty$. It is the conic given by the three remaining projective coordinates, since their squares divided by $w_i=U_i$ belong to the span of the vectors $1$ and $\lambda$. Indeed the two forgotten square roots give exactly the two flips. Denote this conic by $Z$. The Weierstrass points of $C$ lie over the four points of $Z$ above each of $v=l$ and $v=-l$. These are precisely the fibers where a forgotten coordinate vanishes and the corresponding single flip fixes the point. They already account for all eight branch points.

Put $t_i=(X_{ij}X_{ik})^{4d}$, so $t_i^2=s_i$ in the notation of the construction. Then
$$
       U_i(l-\lambda_i)=2l/s_i,\qquad
       U_i(-l-\lambda_i)=-2l s_i .
$$
Consequently the two fibers on $Z$ have respective projective coordinates
$$
          [\pm t_1^{-1}:\pm t_2^{-1}:\pm t_3^{-1}],
              \qquad [\pm t_1:\pm t_2:\pm t_3].
$$
By [the actual transformation law](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md), the $t_i$ are permuted with simultaneous inversion exactly when $l$ changes sign. The all-positive points go to the corresponding all-positive points. Modulo simultaneous negation the four sign choices identify canonically with $V$, the identity choice mapping to zero and each individual flip to the nonzero binary label of the flipped coordinate. The sum of two distinct nonzero labels is the third, so this is also a group identification. A branch point has a unique geometric point above it. This proves the claimed Galois action on the eight points.

## 2. The Weil module

Use the hyperelliptic description by even subsets of the eight points modulo complementation, with pairing the parity of the intersection. For clarity, an even subset gives the divisor sum of its points minus half its size times the hyperelliptic pencil. Twice a branch point is a fiber and the full ramification divisor is four fibers in the divisor class group. There are no further relations, since after complementing we need only consider size two or four and sections of at most twice the pencil all come from the line (over the algebraic closure the pushforward of the structure sheaf is $\mathcal O\oplus\mathcal O(-4)$). For two disjoint pairs the pairing is trivial by evaluating the functions $(x-a)/(x-b)$ of the respective branch coordinates in the Weil pairing formula, where $x$ is a coordinate on the geometric line. For a fixed pair all pairs meeting it in one point have the same pairing by bilinearity, using disjoint pairs and the fixed pair itself for the differences. It must be nontrivial by nondegeneracy since pairs generate. This gives the intersection formula.

On each four-point block all binary functions are a direct sum of the constants, the linear forms on $V$, and the span of the indicator of $0$. Only the last generator has odd sum. Thus the two indicator coefficients agree and the two constants are taken modulo the common constant. The indicator sum and the single-block constant give the claimed fixed hyperbolic plane. The linear forms are orthogonal to this plane and on each block two distinct nonzero linear forms have supports meeting in one point. The original Weil pairing identifies $V^\vee$ with $V$. There are no invariant vectors in the two linear blocks since a binary three-cycle fixing $K$ acts without fixed vectors in each. The action on the direct sum detects both the exchange of the blocks and the action on $V$, giving the stated field equality even when $K$ is already in the binary field.

## 3. The second quotient of the genus-five curve

The three double flips supported on the three binary labels, together with the identity, form a subgroup scheme canonically isomorphic to $V$ by labeling a nonidentity element with the omitted label. This acts freely on $X$ since the only nontrivial stabilizers consist of a single coordinate flip and the identity. Thus $X\to X/V$ is an étale $V$-torsor. Riemann–Hurwitz gives genus two downstairs. Exactly the two differential spaces omitting $0$ or $\infty$ are invariant under this group. The three others are those pulled back from $C$ and are killed by the sum over $V$. The norm therefore kills the connected image of $\operatorname{Jac}(C)$ in $\operatorname{Jac}(X)$, by vanishing of the differential in characteristic zero. That image has dimension three and hence is the connected norm kernel, as claimed.
