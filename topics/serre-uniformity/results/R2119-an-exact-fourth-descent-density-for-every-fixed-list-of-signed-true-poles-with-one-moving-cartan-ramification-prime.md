# An exact fourth-descent density for every fixed list of signed true poles with one moving Cartan ramification prime

**Proved.** Fix $p>37,\ p\equiv5\bmod8$, and an arbitrary odd number $m$ of distinct odd primes $q_j\equiv3\bmod4,\ q_j\equiv\sigma_j\bmod p$, where each $\sigma_j$ is $+1$ or $-1$. Put $Q=\prod_jq_j$. Consider **all** primes $r\ge5$ subject to
$$
          r\equiv3\bmod4,\qquad (r/p)=-1,\qquad (q_j/r)=\sigma_j
                    \quad (1\le j\le m),                           \tag{A}
$$
omitting the given primes and $p$. On an original input with these poles, single odd shifted prime $r$, and positive odd binary discriminant $d=Qr$, its true Cartan field is $K=\mathbf Q(\sqrt{-r})$. Condition (A) is exactly the shifted-prime sign and the original Cartan sign at every pole: $(-r/q_j)=(q_j/r)$. Both quadratic discriminants are unramified at two. The binary root number is positive, and its original signed projection requires positive rank because it has a true pole.

Compute the alternating $m$-square pole block $C$ of [the absolute isogeny matrix](R2119-an-absolute-two-selmer-matrix-in-the-real-two-division-field-for-any-number-of-pole-primes.md) for **one** prime in (A), and set $z=\dim\ker C$. The matrix is the same throughout (A). Its separate $p$-row vanishes. Write $2h=z+1$; this is even and at least two. For the signed modular twist $A=g\otimes\chi_{pQr}$ the full two-Selmer dimension is $1+2h$. Modulo its rational kernel class, the multiplication-by-four Cassels pairing is **equidistributed among all alternating $2h$-square binary matrices** in one fixed basis as $r$ runs through (A). Equidistribution here is natural density in those rational primes, for each fixed $p$ and fixed list $q_j$. No uniform error term in those parameters is required.

In particular, the exact relative proportion for which the fourth-descent matrix is nonsingular and excludes an original point is
$$
                              \prod_{j=1}^h(1-2^{\,1-2j}).           \tag{2}
$$
For a single fixed pole $q\equiv3\bmod4,\ q\equiv\pm1\bmod p$, it is exactly one half, with just one moving prime $r$ in the binary discriminant $qr$. For each matrix $B$ the dimension of the four-Selmer image is $1+\dim\ker B$. A nonsingular matrix gives coefficient rank zero and the exact distinguished primary groups
$$
          \Sha(A)[2^\infty]_\lambda=(\mathbf Z/2)^{2h},\qquad
          \Sha(A')[2^\infty]_\lambda
                 =(\mathbf Z/4)^{2h}\oplus(\mathbf Z/2)^{m+1-2h}
$$
on the adjacent two-isogenous factors. Formula (2) counts exclusions detected by this pairing. Other tests may exclude further parameters. The modular construction does not assert existence of original exceptional points on the remaining parameters.

## The fixed classes on the whole prime family

The conditions (A) form a nonempty union of coprime residue classes, of prime density $2^{-m-2}$, by quadratic reciprocity and the Chinese remainder theorem. Pick an initial prime $r_*$ in this union. The absolute two-isogeny theorem gives
$$
     S_\phi=\langle p\rangle,\qquad S_\psi=\langle-1,p,-q_1,\ldots,-q_m\rangle .
$$
We may take $u_j=\sigma_jq_j$ in place of $-q_j$, since the change is by the rational radical class $-1$. At $q_j$ the first row sign in that theorem is $-\sigma_j(-1)^{[(-p q_j/r)=1]}$, where the indicator is one precisely when $\sigma_j=+1$. Hence the entire first row vanishes. The entries of the pole block do not vary with $r$: the factors $r$ in its generators are raised to $[q_i/r]$, which is fixed, their residues at every $q_j$ are fixed by (A), and the remaining occurrences of $r$ in local units are likewise through these same residue symbols. This is also immediate by writing out (1)–(2) in the absolute isogeny matrix. Thus each basis vector $c=(c_j)$ of $\ker C$ has a unique full lift $\beta_c$ with isogeny norm $n_c=\prod_j u_j^{c_j}$. Uniqueness holds because the opposite isogeny Selmer group is exhausted by its rational connecting class.

Use $F=\mathbf Q(\sqrt p)$ and the squareclass coordinates of [the full descent](R2119-an-absolute-full-two-descent-for-every-odd-binary-twist-inert-at-the-exceptional-prime.md). The baseline full class $\epsilon\sqrt p\,r_*$ of norm $p$ is justified by local conditions independently of original-point existence. At the dyadic prime, $r_*\equiv3\bmod4$ cancels the unit restriction of the quartic character of $\epsilon\sqrt p$, giving the required unramified class. At $p$, $\epsilon r_*$ is square modulo the ramified prime. At $r_*$ the class has the correct odd valuation and nonsquare norm. At each $q_j$ its residue is one: the quartic symbol of $\epsilon\sqrt p$ there is $(-1/q_j)(q_j/p)_4=-\sigma_j$, and $(r_*/q_j)=-\sigma_j$. At infinity it is totally positive, elsewhere unramified. These are the local calculations of [the explicit class](R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants.md). Add to it the rational kernel class $\epsilon pQr_*$. The resulting squareclass is
$$
                          a=Q\sqrt p,\qquad \mathrm N a=-pQ^2.
$$
Take $a_0=a$, and take as the remaining $a_i$ the $z$ classes $\beta_c$ from a fixed basis of $\ker C$.

These very same classes belong to the full two-Selmer group for **every** admissible shifted prime. At $r_*$ their local norms are square: $(-p/r_*)=1$ and each $(u_j/r_*)=1$ by (A). The nonzero local Kummer class at this inert place has nonsquare norm, so they all vanish and remain allowed when the place becomes good. At the new $r$ they have even valuation and square residue norm, hence are local squares in the unramified quadratic completion $F_r$. At $p$ the local twisting multiplier $r/r_*$ is a square since both primes are inert in $F$; at each $q_j$ it is a square since their residue symbols agree. At two the odd multipliers $r/r_*\equiv1\bmod4$ have squareclass $1$ or $5$. Both are squares in $F_2=\mathbf Q_2(\sqrt p)$; thus the local full plane $\langle\epsilon pQr,u_{\rm nr}\rangle$ is identical. The real twist is unchanged and the remaining good conditions are unramified. Finally the norms $-p,n_c$, together with the rational class of norm $-1$, are independent. Their number gives the full dimension by the preceding isogeny calculation, proving the fixed-basis assertion.

## Comparing two full Cassels pairings

Write $M=A[2]_\lambda=\mathrm{Ind}_F^{\mathbf Q}\mathbf F_2$, with its alternating Weil form. Represent each fixed class by an $M$-cocycle, denoted by the same letter. For each pair $i<j$ pick an $\mathbf F_2$-valued continuous one-cochain $\gamma_{ij}$ with
$$
                          d\gamma_{ij}=a_i\cup a_j,
$$
using the Weil pairing in the cup. This exists because the local Kummer subspaces of the baseline are self-orthogonal, and the rational Brauer group injects into its local groups. Take a fixed finite set of places containing $2,p,Q,\infty$ and all ramification of these chosen cocycles and cochains. In any subfamily where needed add the reference shifted prime. Cochains here may be taken through a finite Galois extension. Choose four-cohomology lifts $Z_i$ of the baseline $a_i$; these exist globally by Shapiro and Brauer injectivity for $M$, and no unramifiedness assumption on these lifts is needed.

Partition the admissible primes by their invertible residue classes modulo a fixed integer containing sufficient powers of those fixed finite places. Omit the finitely many primes in the modulus. Pick a reference prime $r_*$ in each nonempty progression; the fixed basis is already known to be valid there. For a new prime in the progression, $t=r_*r$ is square at all those fixed places. Further partition the new primes by their nonzero classes modulo $r_*$. This makes the local character $\chi_t$ fixed at the reference shifted prime; the reference is used for comparison even though it is not itself in the refined progression. The real character is trivial since $t>0$. At the new prime outside the fixed set, both selected inputs are zero in local cohomology and the cochains are unramified.

For clarity, the difference of the full pairing is governed by the new Frobenius, up to a fixed contribution at $r_*$. Write $x=a_i,y=a_j,\gamma=\gamma_{ij}$. The mod-four action on the target differs from that on the baseline by the scalar $(-1)^{\chi_t}$. After identifying the underlying additive lattices at level four, a global target lift has the form $Z_i+2u$ with
$$
                          du=\chi_t\cup x .
$$
Such a lift exists because $x$ is in the target full two-Selmer group and $H^2(\mathbf Q,M)$ has the Hasse principle. The two-cochain
$$
                   \Omega=u\cup y+\chi_t\cup\gamma
$$
is consequently a cocycle. At a place where $t$ is square, the two local Kummer structures agree through the given identification, so the difference of the local pairing invariants is $\mathrm{inv}(\Omega)$. At an odd good place outside the fixed set and the two shifted primes, the same equality holds: choose unramified local four-Kummer lifts on each side; their difference divided by two, together with $\chi_t\cup\gamma$ in the comparison, contributes only an unramified two-cocycle, of invariant zero. More explicitly, the two local unramified lifts reduce to the given unramified representative $x$, after an unramified local coboundary adjustment; writing their difference $2u_{\mathrm{nr}}$ gives $du_{\mathrm{nr}}=\chi_t\cup x$, and $u_{\mathrm{nr}}\cup y+\chi_t\cup\gamma$ is the stated unramified cocycle. Thus additional ramification of a global lift has no effect on the formula.

At either exceptional place $v=r_*,r$, the second input $y$ is a coboundary; both local pairing terms themselves are zero. Write $y|_{G_v}=d b_v$ for $b_v\in M$. The local cochain $\gamma+x\cup b_v$ is a one-cocycle and the invariant of $\Omega$ is the Hilbert pairing of $\chi_t$ with it, by the coboundary formula applied to $u\cup b_v$. The local squareclass of this one-cocycle does not depend on the choice of $b_v$: a change by an invariant vector pairs with a local coboundary $x$. At $r_*$ it is fixed along with $\chi_t$. At $r$ it is unramified and is evaluated by the valuation-one ramified twist character. Global reciprocity for $\Omega$ now makes the difference of the global full Cassels invariants equal to a fixed bit plus
$$
               \gamma(\mathrm{Fr}_r)
                 +\langle x(\mathrm{Fr}_r),\mathrm{Fr}_r b_r\rangle,
        \qquad (\mathrm{Fr}_r-I)b_r=y(\mathrm{Fr}_r).               \tag{B}
$$
Use arithmetic Frobenius throughout. This expression is an invariant of the unramified local conjugacy class. It compares the actual multiplication-by-four Kummer pairings, and requires no mod-eight traces of the modular system.

## Independent central choices and their densities

On $G_F$ the $4h$ scalar coordinates of the $2h$ fixed cocycles $a_i$ are independent. Equivalently their squareclasses span the $4h$ independent elements
$$
                    a,\ -1,\quad \beta_c,\ n_c\quad(c\text{ in the basis}),
$$
since $\tau a/a=-1$, $\beta_c\tau\beta_c=n_c$ in squareclasses, and $p$ is square in $F$. To verify independence, take valuation parity differences at the two $F$-primes above each $q_j$. On the $\beta_c$ these give the independent columns $c$, and on all remaining elements they vanish. Now $a$ has odd valuation above $p$, the $n_c$ have independent rational prime exponent columns at the $q_j$, and $-1$ is nonsquare in $F$. This proves surjectivity of the simultaneous coordinate map over $G_F$.

Record in one finite group the action on $M$, the vectors $a_i(g)$, and the bits $\gamma_{ij}(g)$. The multiplication rule on the bits is addition plus the corresponding Weil cup evaluated on $g,h$; the earlier coordinates have their usual cocycle law. The kernel over the first two records is elementary abelian and central. For any $i<j$ choose $g,h\in G_F$ whose only nonzero vectors are respectively $a_i(g)=e,\ a_j(h)=f$, using the permutation basis with $\langle e,f\rangle=1$. Their commutator changes exactly the $ij$-coordinate above the first two records. The same commutator in a simultaneous compositum with any rational abelian extension fixes that abelian extension. Hence all $h(2h-1)$ central flips exist independently without changing any of the congruences.

Within each fixed refined progression of the comparison argument, these central translations preserve the Frobenius restriction to its cyclotomic field and all the earlier cocycle vectors. In (B) of the comparison argument they change just the selected $\gamma_{ij}$, with the $b_r$ terms unchanged. They act freely on elements of the finite Galois group and take fibers of the resulting matrix to fibers of each other matrix of the same cardinality. The condition on the matrix is conjugacy invariant because it computes the local pairing variation at an unramified place; equivalently (B) evaluates the unramified local character after trivialization of $y$. Chebotarev thus gives natural relative density $2^{-h(2h-1)}$ for every alternating matrix in that progression. Summing over the finite partitions gives the same density in all of (A). The nonsingular fraction is (2), by the count $|\mathrm{GL}_{2h}(\mathbf F_2)|/|\mathrm{Sp}_{2h}(\mathbf F_2)|$ of nonsingular alternating forms.


The same relative density holds after prescribing any compatible Frobenius conjugacy condition on $r$ in a fixed finite Galois extension $T/\mathbf Q$ unramified at the $q_j$. More generally it suffices that the coordinate functionals $c\mapsto c_j$ for the $q_j$ at which $T$ is unramified span the dual of $\ker C$. In particular one may fix an arbitrary finite level of the Frobenius of the underlying level-$4p$ lattice, since that lattice is unramified at the odd $q_j\ne p$. One may simultaneously impose arbitrary additional fixed abelian data, including fixed quadratic twists of that lattice.

Indeed, at such a $q_j$, take a lift in the inertia of one of its split primes of $F$ which detects quadratic ramification, and a conjugate lift at the opposite prime. Both fix $T$. On the two coordinates of $a=Q\sqrt p$ each has the same valuation-parity pair, so their product has zero $a$-record. On $\beta_c$ the two parity pairs are transposes, so their product records $c_j(e+f)$, by the rational norm valuation. These elements lie in $G_F$, where the record map is additive. The spanning condition therefore gives, for each nonzero-index basis vector $\beta_c$, an element fixing $T$ with its record equal to $e+f$ and all other records zero. For every desired central pair one of its indices is such a nonzero index. Commute this element with an unrestricted element of $G_F$ whose sole nonzero record is $e$ at the other index. The Weil product is one; since the first element fixes $T$, the commutator fixes $T$ as well as all abelian extensions. This produces all independent flips in the compositum with $T$ and the congruence fields. Applying the same counting argument in each nonempty Frobenius slice proves the assertion.

The radical of the full pairing is the image of four-Selmer, with the rational kernel class in the radical. For a nonsingular prescribed matrix that image is exactly the rational line. The rank is zero and the source primary Tate–Shafarevich group consists of its $2h$ independent two-torsion dimensions, none divisible by two. The first isogeny injects on this group because $S_\phi$ is exhausted by the opposite rational connecting class. The dual isogeny surjects on the finite adjacent groups by perfect Cassels–Tate duality. Thus the twice subgroup on $A'$ is isomorphic to $(\mathbf Z/2)^{2h}$. Its two-torsion has dimension $m+1$ from the full two-Selmer dimension $m+2$ on the adjacent lattice: its isogeny kernel correction has dimension $m+1$, and the other isogeny group is generated by the rational class $p$. This gives the stated decomposition.

Arbitrarily large prescribed $2h=m+1$ occur already under these local requirements. To force this maximal case, choose all $q_i\equiv-1\bmod8p r_*$ by the narrow ray class residue construction in [the independent pole sign theorem](R2119-an-independent-fourth-descent-sign-with-any-odd-number-of-pole-primes-and-a-prescribed-nonsingular-complementary-matrix.md), setting all the independent pole-block entries to zero. The density statement itself imposed no auxiliary mutual-residue conditions on the original list.
