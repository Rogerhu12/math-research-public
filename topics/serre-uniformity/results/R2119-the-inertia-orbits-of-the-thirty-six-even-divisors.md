# Decomposition groups and the free orbit among the thirty-six even divisors

Use the [individual theta-null masses](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md) for integral $J$. Write
$$
  F=K\,\mathbf Q(E[2]),\qquad V=E[2],\qquad
               G=\mathrm{GL}(V)\times\langle S\rangle ,
$$
where $S$ swaps the last two slots in $V^3$. The actual Galois group of $F$ embeds in $G$ and need not be all of it. Use the multiplicity basis of [the rational bitangent theorem, §§1–2](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md). In this basis the 36 even characteristics are the triples in $V^3$ having one or three nonzero entries. Indeed the base odd characteristic is the sum of the three odd elliptic refinements. Translation changes the parity by the parity of the number of nonzero entries.

**Theorem (proved).** For every retained polarization as in the individual mass theorem, a set of twelve characteristics has total positive finite mass
$$
                          24H+O(H/r+\log p)                         \tag{1}
$$
supported only over the following rational primes.

* The primes $2,p$.
* Primes of geometrically decomposable potentially good reduction of the polarized threefold.
* Primes split completely in $F$ with smooth hyperelliptic geometric reduction.

Moreover a set of 24 characteristics, including these twelve, has total positive finite mass $48H+O(H/r+\log p)$ with **no** contribution over any prime $q>3$ ramified in $K$ at which the polarization stays geometrically indecomposable. In particular the contribution over the ramified primes $q>3$ to this second mass can only come from $q\le2p$, $q\equiv3\bmod4$.

## The six stabilizers

Use distinct nonzero vectors $a,b,c$ as needed, and let $T_a$ be the nonidentity element fixing $a$. The types, cardinalities and stabilizers of the indicated representatives in the **ambient** group are
$$
\begin{array}{c|c|c}
 (a,0,0)&3& \langle(T_a,1),(1,S)\rangle\\
 (0,a,0)&6& \langle(T_a,1)\rangle\\
 (a,a,a)&3& \langle(T_a,1),(1,S)\rangle\\
 (a,b,b)&6& \langle(1,S)\rangle\\
 (a,a,b)&12& 1\\
 (a,b,c)&6& \langle(T_a,S)\rangle .
\end{array}                                                        \tag{2}
$$
Indeed the first coordinate is acted on only by the linear map. Fixing two distinct nonzero vectors forces that map to be the identity. Swapping the last two unequal entries can be compensated exactly in the last row, where the transposition on the other two vectors fixes the first. These observations give the table, whose sizes sum to 36. In the fifth row the ambient action is free, even when restriction to the actual Galois group splits the row into smaller orbits.

At a fixed place of $F$ above an odd $q\ne p$, positivity at an indecomposable fibre singles out one even characteristic. Its entire decomposition group fixes that characteristic. One can see this without any assumption of good reduction over $\mathbf Q_q$ itself. Galois equivariance gives $W_{\lambda,\sigma m}=\sigma W_{\lambda,m}$ and the place is unchanged by the decomposition group. Hence all characteristics in its orbit have positive valuation there and there is only one. This proves containment in the appropriate stabilizer in (2). For the fifth row the decomposition group in $F/\mathbf Q$ is trivial, which proves the support assertion for (1).

Suppose $q>3$ ramifies in $K$. Then $q\ne p$, since $p$ is inert. By the [order-four inertia calculation](R2119-hyperelliptic-reduction-of-the-original-quartics-at-ramified-cartan-primes.md), an inertia element acts on the potentially good elliptic fibre by an automorphism of order four at $j=1728$. On the three nonzero two-torsion points this is a transposition, as seen on $y^2=x^3-x$ by interchanging the two roots $1,-1$. The Cartan sign is negative for this element. Thus its action has type $(T_a,S)$ for some $a$. It cannot belong to any conjugate of the stabilizers in rows two, four or five. These rows account for $6+6+12=24$ characteristics. At the ramified primes in the last assertion use also the exclusion of decomposition for $q>2p$ or $q\equiv1\bmod4$ in the order-four calculation.

Finally sum the individual mass estimates separately on the designated rows. The masses are defined using local degree weights over $F$ even if the number for a given mark belongs to a smaller field. No claim that the different marks use distinct rational primes is implicit. In particular high multiplicity at the small exceptional primes or at product reduction is still allowed.
