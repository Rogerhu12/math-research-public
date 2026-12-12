# One rational bitangent and the full bitangent field on every actual quartic

**Theorem (proved).** Take all the rational genus-three curves of the [exact spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) for one actual exceptional pair $(E,p)$, $p>37$. Let $L=\mathbf Q(E[2])$, let $K$ be the quadratic sign field of the nonsplit Cartan normalizer, and write $V=E[2]$. Then every curve is a smooth plane quartic over $\mathbf Q$ with exactly one rational bitangent. We include a contact of order four in the bitangent convention. There is a rational effective divisor of degree two, so a closed point of degree at most two.

The full Galois set of the 28 bitangents is the same for **every** polarization. It identifies with
$$
       \{(x,y,z)\in V^3:\ \#\{\text{nonzero entries}\}=0\text{ or }2\},        \tag{1}
$$
with simultaneous action on $V$ and the additional interchange of the last two slots by the nontrivial sign on $K$. In particular the bitangent field is exactly $LK$. For all sufficiently large actual $p$ the orbit sizes are
$$
\begin{array}{c|c}
 K\not\subset L&1,3,6,6,12\\
 K\subset L&1,3,3,3,6,6,6 .
\end{array}                                                        \tag{2}
$$
If the least geometric degree to an elliptic curve is $r$, there is a nonconstant map **over $\mathbf Q$** of degree $4r$ to an elliptic curve, a quadratic twist of $E$. For $r\ge5$ the quartic has trivial geometric automorphism group.

## 1. The symplectic representation including the graph at two

Use the notation $A,E',U,i$ of the exact spectrum. Dividing first by the graph on two-torsion gives
$$
 A_0=E\times\operatorname{Res}_{K/\mathbf Q}(E_K)
                   \longrightarrow A
$$
of odd degree $p^2$. Indeed on the last two elliptic factors the map $(P,Q)\mapsto(P+iQ,P-iQ)$ is rational into the restriction of scalars, and its kernel is exactly the graph of $i^{-1}$ on two-torsion. The remaining kernel has order $p^2$. Consequently $A_0[2]\to A[2]$ is an isomorphism. On $A_0[2]=V^3$ the action is the one specified in (1). Twisting by the Torelli character leaves this action unchanged.

Pull a principal polarization back to $A_0$. In the three geometric factors it is a symmetric integral matrix since $E$ has no CM. Reduction modulo two gives a nonsingular symmetric bilinear form $b$ on the three-dimensional multiplicity space $W=\mathbf F_2^3$, and the pairing on $V\otimes W$ is the elliptic Weil pairing tensored with $b$. Nonsingularity follows from the odd degree. The matrix $b$ is invariant under the nonidentity swap $S$ on $W$ by rationality of the polarization.

One can take $b$ to the identity **and** $S$ to the last-two swap. Indeed $b$ is nonalternating in odd dimension. Its characteristic vector $w$ satisfies $b(x,x)=b(w,x)$, and $w^\perp$ is alternating. If $w$ were isotropic, that two-dimensional alternating space would have radical of dimension one, impossible by even rank. Thus $w$ has norm one and its complement is a symplectic plane. This gives the isometry with the ordinary dot product, whose own characteristic vector is $(1,1,1)$. Its orthogonal group acts faithfully on the symplectic plane, so has at most six elements and consists of the six coordinate permutations. The nonidentity involution is conjugate to the indicated swap. This change of multiplicity basis intertwines the whole rational action.

## 2. The odd characteristics

We use the classical Riemann–Mumford correspondence between theta characteristics and quadratic refinements of the Weil pairing, with parity given by the Arf invariant, as in the [binary labeling of the graph surfaces](R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations.md). On $V$ the unique odd refinement is one on every nonzero vector and zero at the origin. It is invariant under every linear automorphism. Adding the pairing with a nonzero vector gives an even refinement. On the orthogonal sum of three copies, every refinement is a direct sum, and odd parity means an odd number of odd summands. This proves (1) for the odd characteristics.

There is a three-cycle on the nonzero elements of $V$, since a rational two-isogeny is excluded for this exceptional pair by [Lemos, Theorem 1.1](https://doi.org/10.1007/s00209-018-2189-8). Squaring a lift if necessary realizes a three-cycle with trivial sign on $K$. It fixes only the zero triple among **all** refinements, and this triple is odd. A hyperelliptic genus-three curve would have its unique hyperelliptic pencil as an invariant even theta characteristic: its square is canonical and it has two independent sections. Hence the curve is nonhyperelliptic. Its canonical embedding is a plane quartic over $\mathbf Q$. Each odd characteristic has a unique effective divisor by Clifford's theorem, and its double is cut by the corresponding bitangent. This identifies (1) with the lines themselves and the fixed odd class gives a rational effective divisor $D$ of degree two. An automorphism acting as $-1$ on the Jacobian would be projectively trivial on the canonical plane. Faithfulness of the canonical embedding and the automorphism calculation in the exact spectrum prove the assertion for $r\ge5$.

The action in (1) detects the interchange by looking at the position of the zero coordinate of a triple with two nonzero entries. In the absence of interchange it detects the entire action on $V$, e.g. from $(0,y,y)$. This proves faithfulness on $\operatorname{Gal}(LK/\mathbf Q)$. By [R2065 (12)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) the binary group is $S_3$ for sufficiently large exceptional primes. If the sign is independent, the nonzero triples split according as the zero is first or elsewhere, and the two nonzero entries equal or different. These give $3,6,6,12$. For the sign equal to the permutation sign, $(0,y,y)$ still has orbit size three. For $y\ne z$ the transposition exchanging $y,z$ stabilizes $(0,y,z)$ with the additional swap, giving two size-three orbits. With a nonzero first coordinate a stabilizer must be even and fix that coordinate, hence is trivial. This accounts for the remaining three size-six orbits.

## 3. A rational map without choosing a rational base point

The primitive shortest vector of the binary matrix gives an inclusion of $E$ defined over $\mathbf Q$ in the polarized threefold. Twisting both source and target by the descent character gives an inclusion of a rational twist $F$ of $E$ in $\operatorname{Jac} C$, of elliptic restriction degree $r$. Take its polarized adjoint $\phi:\operatorname{Jac} C\to F$. The map
$$
                         P\longmapsto\phi([2P-D])
$$
is rational over $\mathbf Q$. Geometrically it is twice the degree-$r$ map of the exact spectrum, up to translation, giving degree $4r$. This construction does not require the two contacts on the bitangent to be individually rational.
