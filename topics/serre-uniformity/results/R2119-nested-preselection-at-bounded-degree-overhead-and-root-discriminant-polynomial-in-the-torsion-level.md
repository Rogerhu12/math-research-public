# Nested preselection at bounded degree overhead and root discriminant polynomial in the torsion level

Use $r=17$ or $19$, $A=X_0(r)$, $a_p(A)\ne\pm1$ and the all-types notation of [the local-degree construction](R2119-one-preselected-tower-at-the-exact-local-degree-with-every-original-direction-retained.md), including
$$
      h=\mathbf1_{p\equiv3\bmod4}+2\mathbf1_{p\equiv2\bmod3},
      \qquad N_n=p^{2n+2h(n-1)}.
$$
Choose either the full target torsion field $T_n=\mathbf Q(A[p^n])$ or the field $T_n=R_n$ of [one invariant row](R2119-a-single-invariant-row-saves-two-powers-per-depth-and-is-optimal-among-mixed-intermediate-fields.md), of degree $(p^2-1)p^{2n-2}$. Fix the choice throughout the tower.

**Theorem.** There is a solvable Galois field $F'/\mathbf Q$ of absolutely bounded degree, and there are nested fields $M_n$, all chosen before the original curve, such that
$$
 [M_n:F'T_n]=N_n,\qquad
 \log\operatorname{rd}(\widetilde M_n)\ll n\log p .                 \tag{1}
$$
Here $\widetilde M_n$ is the normal closure over $\mathbf Q$ and $\operatorname{rd}$ the absolute root discriminant. For all $u,n,a\ge1$ one has over $W=M_n L_u(E[a])$
$$
 \mathrm{Cl}(W)/\langle[\mathfrak q]:\mathfrak q\mid
                          p\operatorname{den}j(E)\rangle
       \twoheadrightarrow
      \bigoplus_{j=1}^u(\Gamma_j^\vee/p^{(n-t_j)^+}\Gamma_j^\vee)^d,
 \qquad
 d=\begin{cases}2&\text{full torsion},\\1&\text{one row}.\end{cases} \tag{2}
$$
The maps are compatible with ideal norms, with torsion coordinates chosen compatibly in the first case. In particular the one-row preselection at $n=1$ has degree $O(p^4)$ and its normal closure has root discriminant $p^{O(1)}$.

## 1. A bounded field and explicit local bases

Let $b$ be the least common multiple of $1$ and the allowed nontrivial indices $e=2,3$ at $p$, and $I$ the union of $\{1/2\}$ if $2\mid b$ and $\{1/3,2/3\}$ if $3\mid b$. Choose $\theta$ as follows. At $b=1$ use the square root of a positive quadratic nonresidue below $p$. At $b=2$ use $\sqrt{-1}$, and at $b=3,6$ use a primitive cube root of unity. In all cases the residue of $\theta$ generates $\mathbf F_{p^2}$ over $\mathbf F_p$. Then $F_*=\mathbf Q(\theta,p^{1/b})$ is Galois of degree $2b$ with unique completion $F=K_0(p^{1/b})$ over $p$, where $K_0=\mathbf Q_{p^2}$. Indeed $\mu_b\subset\mathbf Q(\theta)$ and the radical is Eisenstein over the inert quadratic completion.

Fix an integral short model $y^2=x^3+c x+d_0$ of $A$ with good reduction at all sufficiently large $p$. Take the pairs of parameters
$$
       t_{\alpha,0}=p^\alpha,\qquad t_{\alpha,1}=\theta p^\alpha,
                   \qquad \alpha\in\{1\}\cup I .
$$
For each $t$ put
$$
             P_t=(t^{-2},t^{-3}\sqrt{1+ct^4+d_0t^6}).
$$
Take $F'$ to be $F_*$ with all the indicated square roots and their conjugates adjoined. It is solvable Galois of absolutely bounded degree. At every place over $p$ the completion remains $F$ by Hensel lifting the square roots near one. Moreover
$$
                    \sum_{\ell\text{ ramified in }F'}\log\ell
                                \ll \log p .                      \tag{3}
$$
For the quadratic and radical steps use their polynomial discriminants. The remaining ramification away from two is supported on the norms of the radicands. Each is an algebraic integer of bounded degree with all archimedean absolute values bounded by a fixed power of $p$, and their number is bounded.

Write $O=\mathcal O_{K_0}$. At every such place the formal logarithms of all $P_t$ are a $\mathbf Z_p$-basis of the direct summand
$$
                M^*=pO\oplus\bigoplus_{\alpha\in I}p^\alpha O
                        \ \subseteq\ \mathfrak m_F.                \tag{4}
$$
Indeed for $\alpha$ of denominator $e$ the point is locally defined over $K_0(p^{1/e})$, putting its logarithm in (4), also for $e=1$. The leading term is $\pm t$ with error of strictly higher valuation. This follows from the parameter $-x/y$ and integration of an integral invariant differential with leading coefficient one, since $v_p(t)\ge1/3$ and $p$ is large. In the filtration by ascending exponents $\alpha$, including $1$ last, the two leading residues at each exponent are independent over $\mathbf F_p$. An embedding multiplies both leading terms by the same root of unity up to independent signs and may conjugate $\theta$, preserving independence. Reduction modulo $pM^*$ and triangularity now give (4). The pair at $\alpha=1$ already spans $pO$. Consequently the same points, multiplied by $p$ for $\alpha\ne1$ only, give a basis of
$$
                      N=pO\oplus\bigoplus_{\alpha\in I}p^{1+\alpha}O.
                                                                    \tag{5}
$$
For $O$-bases of (4) and (5) it suffices to take just the first point of every pair with the same multipliers. By [the exact local span](R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue.md) the formal components of every $B_H$ belong to (5).

## 2. Global translations before choosing the subfields

Since (4) is a direct summand and the residue order is prime to $p$, the points $P_t$ are independent modulo $p$ in $A(F')$ by restriction to one completion. They stay independent over $F'L_u$ by trace. There the primitive marking modules from all levels up to $u$ are independent of them by [the infinite auxiliary tower, §3](R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md). Specifically the projective special linear group acts on the labels over the solvable $F'$ and each primitive module has no invariants under that group. The whole selected point span over $\mathbf F_p$ is fixed by it. Galois stability of the selected basis under the absolute group of $\mathbf Q$ is unnecessary for the Kummer argument over $F'L_u$, where every point is rational.

The same §3 applies since $[F'L_u:\mathbf Q]$ is prime to $p$. It gives the product of all Tate-module translations for these points and the primitive markings, even over $F'L_u(A[p^\infty],E_{\rm tors})$. Thus a quotient using only the selected point translations has its full degree, and adjoining their divisions preserves all primitive marking translations. This statement will be applied also over the smaller base $F'T_n$ by restriction from the larger one.

Set $k_\alpha=n$ for $\alpha=1$ and $k_\alpha=n-1$ otherwise. Depth zero means that no extension is made. The following choices specify $M_n$ over $F'T_n$ by the common kernel of homomorphisms. Use compatible target torsion coordinates throughout.

## 3. The three choices of homomorphisms

**One row, either reduction type.** For every $P_t$ take the invariant row applied to its Kummer cocycle at depth $k_\alpha$. These are homomorphisms on the absolute Galois group over $F'R_n$ by row invariance. Their joint degree is
$$
                           \prod_{\alpha}p^{2k_\alpha}=N_n
$$
by §2 and primitivity of the row. At a place over $p$ the row evaluations at depth $n$ vanish over $M_n$ on all the selected points with the multipliers in (5). Indeed multiplication of the input by $p$ replaces depth $n$ by depth $n-1$ under the natural torsion inclusion. The evaluations are additive and factor through the inputs modulo $p^n$, so vanish also on their $\mathbf Z_p$-span in the completion. They therefore vanish on every original $B_H$. This uses the row induced at the given place, whatever its position on the formal torsion.

**Full torsion, supersingular target.** Take the complete Kummer translations at depth $k_\alpha$ for $P_{t_{\alpha,0}}$ alone in each pair. The degree is again $N_n$. At $p$ the formal multiplication by $O$ acts on the divisions over $K_0$ by [the supersingular computation, §1](R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target.md). The $O$-basis of (5) thus suffices for the full translations to vanish on the markings over the enlarged local field.

**Full torsion, ordinary target.** Fix $C\in M_2(\mathbf Z_p)$ with irreducible characteristic polynomial modulo $p$. At each pair write the two target coordinates of the two Kummer translations at depth $k_\alpha$ as columns $x,y\in(\mathbf Z/p^{k_\alpha})^2$, indexed by the two points. Take just the column
$$
                                x+Cy.
$$
This projection is surjective on the global translation group of the pair. The degree is again $N_n$. At a place over $p$ both translations take values in the same primitive formal torsion line since the points are formal and can be divided formally, as in [the ordinary computation, §1](R2119-exact-inertia-over-the-entire-torsion-tower-at-a-nonanomalous-ordinary-target.md). If a generator of this line in the chosen target coordinates is $(a,b')$, then $x=az$, $y=b'z$ for one column $z$. The matrix $aI_2+b'C$ is invertible at every positive depth by irreducibility modulo $p$. Vanishing of the projected column therefore implies vanishing of both full translations locally. The $\mathbf Z_p$-basis of (5) gives the required conclusion.

All three choices define nested fields by compatibility of the coordinates and the fixed projections. At other finite primes the unramifiedness and splitting statements for the markings are made over their original line fields before any enlargement. At true poles each $B_H$ is locally divisible by all powers of $p$, and at other primes away from $p$ it is so over the maximal unramified extension. In the one-row case the evaluation is unchanged by the choice of division. Combining §2, the shift by $t_j$ on passing from primitive to actual markings and ordinary reciprocity proves (2) with norm compatibility.

## 4. Root discriminant

The normal closure $\widetilde M_n$ lies in the field generated by $F'$, $A[p^n]$ and depth-$n$ divisions of all the selected points and their conjugates. This last field is Galois of degree $D\le p^{O(n)}$ by the bounded number of points. It is unramified away from the support of (3) and $p,r$, since away from $p,r$ the target has good reduction and the multiplication map is finite étale on the abelian scheme. For a local ramification index $e_\ell$ the different exponent in the top field is at most $e_\ell-1+e_\ell v_\ell(e_\ell)$, by the derivative of an Eisenstein polynomial over the maximal unramified subextension. Thus the log root discriminant of the containing field is at most
$$
               \sum_{\ell\text{ ramified}}\log\ell
                               +\sum_{\ell\mid D}v_\ell(D)\log\ell
                    \ll \log p+\log D\ll n\log p .
$$
The same bound holds for all subfields, proving (1).
