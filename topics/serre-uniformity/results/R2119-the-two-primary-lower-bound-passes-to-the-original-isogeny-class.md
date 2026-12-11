# The two-primary lower bound passes to the original isogeny class

Use the hypotheses of [the quadratic-form construction](R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists.md) on the fundamental split Eisenstein system $f$, and write $F=K_f$, $d=[F:\mathbf Q]$. Now let $A/\mathbf Q$ be **any** member of the rational isogeny class of the single factor $A_f$, with no integral coefficient-ring assumption. In particular one can take the actual quotient. Put
$$
                           X(A)=\mathrm{Sha}(A/\mathbf Q)[2^\infty].
$$
Compare sizes with infinity allowed.

**Theorem.** If $p$ splits in $\mathbf Q(\sqrt{-2})$, then $\log_2 |X(A)|\ge d/4$. If $\log p>10^7$ then $\log_2 |X(A)|\ge0.0015\,d$ in all cases. The more precise trace bound (2) of the quadratic-form construction also transfers in the inert case. Thus in the latter large range
$$
                        \log_2 |X(A)|\ge0.00075\,\varphi(p+1)
$$
by the field-of-rationality bound in [the fundamental quotient theorem](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md), §5. On an arbitrary member of the isogeny class the statement is for the whole two-primary group. We do not transfer the number of classes killed by two.

## 1. An index comparison for every coefficient line

Write $L=T_2 A$, $\mathcal O=\mathcal O_F\otimes\mathbf Z_2$, $S=\mathcal O L$ in the rational Tate space. There is a rational isogeny $\phi:A\to B$ of two-power degree with $T_2 B=S$, by the Galois stability of this overlattice. At odd primes one may subsequently enlarge the other lattices to obtain a model with integral $\mathcal O_F$ action by an odd-degree isogeny. This does not change the two-primary Tate–Shafarevich group, since the inverse up to an odd integer gives an inverse on that group.

We claim that $[S:L]=2^{2m}$ for an integer $m$, and for every free rank-one $F\otimes\mathbf Q_2$ submodule $W$ of the rank-two rational Tate space,
$$
                        [S\cap W:L\cap W]\ge 2^m .                           \tag{1}
$$
Extend scalars from $\mathbf Z_2$ to the integers of a sufficiently large finite unramified extension. Lengths measured over these new base integers are unchanged. Split into eigenspaces for the odd-order part of tame inertia at $p$. The eigenvalues are nontrivial of order the odd part of $p+1$, divisible by three. The projectors onto them are integral over the extended base since the order is odd. A Frobenius element at $p$ exchanges each eigenvalue with its inverse and commutes with the rational coefficient action.

Group the eigenvalues into inverse pairs. Each pair corresponds to a product of local coefficient factors after the unramified extension: in each field factor the two eigenvalues are distinct and inverse. On such a pair choose bases of the two rank-one summands of $S$ over the product of extended local integer rings $O$, using Frobenius to carry the first basis to the second. The extension of integer rings is a product of discrete valuation rings since the base change is unramified. In these coordinates the lattices on the pair are
$$
                            S=O\oplus O,\qquad L=I\oplus I
$$
for a full lattice $I\subset O$ over the extended base integers. This proves the even-length assertion.

The intersection of $W$ with $S$ on the pair is a primitive line over each factor of $O$. The projection $(u,v)\mapsto u+\alpha v$ carries this intersection isomorphically onto $O$ for a suitable $\alpha$ in the unramified base integers. Indeed at each factor avoid at most one residue causing the projection of a primitive generator to be a nonunit. One can enlarge the unramified field first so that its residue cardinality exceeds the total number of field factors, bounded by $d$. This projection takes $L\cap W$ into $I$ on that pair. The resulting length is at least the length of $O/I$. Summing proves (1), since intersections with rational subspaces commute with flat scalar extension.

## 2. The local factors

Let $2^a$ be the index in (1) for the split toric line at two, and $2^c$ for the minus eigenspace of complex conjugation. Both are coefficient lines: at two the reduction is totally split toric with toric and period spaces each of coefficient rank one, and complex conjugation has eigenvalues $1,-1$ on every factor. Thus $a,c\ge m$.

Use $c_v(\phi)=|\operatorname{coker}\phi_v|/|\ker\phi_v|$ on local points. At two,
$$
                            c_2(\phi)=2^{3a-2m}.
$$
Indeed the cocharacter index of the map of split tori is $2^a$ in its two-part, by the saturated toric Tate submodules. The ratio for the torus on $\mathbf Q_2$-points is $2^{2a}$: one factor from valuations and one from principal units by the logarithm on deep units, with finite unit torsion contributing ratio one. Equivalently use Smith normal form on the cocharacter lattices. The period index is $2^{2m-a}$ by the quotient of the two Tate lattices by the toric submodules. All periods are rational locally by split toric uniformization and the rational polarization, and the exact sequence on local points has no obstruction from $H^1$ of the constant free period lattice. Dividing by the period index gives the formula.

At infinity,
$$
                            c_\infty(\phi)=2^{c-2m}.
$$
For details identify the two-adic lattices with completed integral homology at a complex embedding. If $2^b$ is the index on the plus spaces, the connected real tori contribute the ratio $2^{-b}$. The component groups are $H^1(\langle\sigma\rangle,L)$ and $H^1(\langle\sigma\rangle,S)$ with $\sigma$ complex conjugation, by complex uniformization. Their order ratio is $2^{c-(2m-b)}$ since the minus-lattice index is $2^c$ and $[(1-\sigma)S:(1-\sigma)L]=2^{2m-b}$. Multiplying gives the assertion. All finite indices for this isogeny have only two-parts.

At good odd places the local ratio is one by good reduction and prime-to-residue-characteristic degree. At $p$ it is also one. Indeed neither variety has rational local two-torsion, by the odd-order inertia splitting of §1, which has no trivial eigenvalue even after reduction. On a compact group with open pro-$p$ subgroup this implies that multiplication by two is bijective, so the two-power isogeny induces an isomorphism on points.

## 3. The global comparison

All the varieties here and their duals have rational rank zero by the [split Steinberg rank theorem](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md). They have no rational two-primary torsion by the same inertia argument. If one of the two-primary Tate–Shafarevich groups is infinite, both are, by the isogeny and finiteness of the subgroup killed by any fixed integer. Otherwise we have
$$
         \frac{|X(A)|}{|X(B)|}=\prod_v c_v(\phi)=2^{3a+c-4m}\ge1 .           \tag{2}
$$
For clarity, only two-primary finiteness is needed here. Apply the Greenberg–Wiles formula for the finite kernel of $\phi$ and its Cartier dual, with the local isogeny conditions, which are exact annihilators by local Tate duality. In the ratio of the $\phi$ and $\phi^\vee$ Selmer groups the global kernel factors are one and the local factors are the above cokernel-to-kernel ratios. This is the usual isogeny formula, as in [Shnidman–Weiss, §2](https://arxiv.org/pdf/2106.14096) for the Selmer ratio method and [Keil–Kloosterman, §2](https://mathweb.ucsd.edu/~kedlaya/ants10/keil/paper.pdf) for the local ratios. The general finite-module formula applies to the two-power kernel directly. Since the rational Mordell–Weil terms contribute nothing, the Selmer groups are the kernels on the corresponding two-primary Tate–Shafarevich groups. By functoriality of the Cassels–Tate pairing, perfect on the finite two-primary groups, the dual kernel has order equal to that of the cokernel of $X(A)\to X(B)$. This proves the first equality. The last inequality follows from (1).

Now apply the quadratic-form construction to the integral model obtained from $B$ by the odd-degree isogeny of §1. Its subgroup killed by two gives the claimed bound for $X(B)$ and hence for $X(A)$ by (2). This uses the split local structure of the original isogeny class. The local comparison at two is not asserted for ramified quadratic twists of arbitrary lattices.
