# Nonvanishing at every coefficient embedding and transcendence of both cubic logarithm directions

Let $F$ be a non-Galois cubic number field, $L$ its $S_3$ closure, and $p>67$. Ramification of $p$ in $L$ is allowed. Let $f$ be a weight-two trivial-character newform of exact level $2p^2$, split Steinberg at two, with associated rational simple factor $A=A_f$ and coefficient field $M=K_f$. Use any rational isogenous representative with its $M$-action up to isogeny. Suppose $P\in A(F)$ is nontorsion and has trace zero to $\mathbf Q$. Write $P_1,P_2,P_3$ for its conjugates. Fix an embedding of $\overline{\mathbf Q}$ into $\mathbf C_2$.

**Theorem.** For each embedding $\eta:M\hookrightarrow\mathbf C_2$ and nonzero invariant differential $\omega_\eta$ defined over $\overline{\mathbf Q}$ with $M$-action by $\eta$, the two numbers
$$
                  \omega_\eta(\log_A P_1),\qquad
                  \omega_\eta(\log_A P_2)                           \tag{1}
$$
are linearly independent over $\overline{\mathbf Q}$. Any two different conjugates may be used. More generally, any tuple of $M$-independent algebraic points modulo torsion has linearly independent logarithm values over $\overline{\mathbf Q}$ in one common eigen-differential at any finite-place embedding.

If $F$ has a unique dyadic place, the trace-zero binary logarithm on the split torus is consequently nonzero at **every** dyadic coefficient embedding. In an algebraic basis of the local trace-zero plane, each of its two coordinates is nonzero and their quotient is transcendental over $\mathbf Q$. In particular the conclusion holds for every nontorsion comparison point supplied by [the cubic CM construction](R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md), and for any nontorsion original projection separately. It requires no primitivity or rank hypothesis. This removes the need to select a coefficient place detecting the comparison logarithm in [the inert direction test](R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md) or [the ramified test](R2119-ramified-binary-directions-on-the-canonical-order-three-annulus.md).

## 1. A centralizer valid even in the presence of inner twists

Let $N$ be any finite Galois extension of $\mathbf Q$. We claim that
$$
           \operatorname{Cent}_{\operatorname{End}_N^0(A)}(M)=M .    \tag{2}
$$
Indeed take a prime $r\nmid2p$. The ordinary characteristic-zero modular Tate-module decomposition of $V_r A$ over $\overline{\mathbf Q}_r$ has one absolutely irreducible two-dimensional representation for each embedding of $M$, with the corresponding good Hecke traces. Each has nontrivial unipotent inertia at two persisting under finite extension, by the Steinberg local parameter.

Each restriction to $G_N$ is absolutely irreducible. If there were a stable line, its $G_{\mathbf Q}$-conjugates would be $G_N$-stable by normality, with at least two distinct since the original representation is irreducible. Two such lines diagonalize $G_N$, contradicting the persistent nontrivial unipotent. An endomorphism commuting with $M$ preserves each embedding summand and therefore acts there by scalars by Schur's lemma. The Tate-module injection of endomorphisms now bounds the dimension of the centralizer by $[M:\mathbf Q]$. This proves (2), whether or not two different summands become isomorphic on restriction.

When $p$ is unramified in $N$, even $\operatorname{End}_N^0(A)=M$. To see this take $r$ also unramified in $N$. If two restrictions become isomorphic, their intertwiner space is one-dimensional and the action on it gives a character of $\operatorname{Gal}(N/\mathbf Q)$ relating the two original representations by a twist. The character is at most quadratic by equality of determinants. It cannot ramify at $p,r$ by assumption or at a prime outside $2pr$ by good reduction. At two a ramified quadratic twist would change semisimplified inertia, impossible for the two Steinberg systems. Thus the character is trivial. Good Hecke traces distinguish the original embeddings by newform multiplicity one, proving the assertion. We use only (2) below.

## 2. Algebraic hyperplanes in one coefficient embedding

Let $Q=(Q_1,\ldots,Q_s)$ be any tuple of algebraic points on $A$ independent over $M$ modulo torsion and take $N$ as above containing their fields. Write $H$ for the identity component of the Zariski closure of $\mathbf ZQ$ in $A^s$. This is an abelian subvariety defined over $N$ by Galois invariance.

The analytic subgroup argument of [transporting logarithmic relations](R2119-transporting-the-actual-detected-logarithm-to-every-ordinary-place.md) gives the following implication. If an algebraic hyperplane contains $\log_{A^s}(Q)$ at any finite place, it contains $\operatorname{Lie}H$. Indeed [Fuchs–Pham, *The $p$-adic analytic subgroup theorem revisited*, Theorem 2.2](https://arxiv.org/pdf/1502.00768#page=2), applied to this one point, gives an algebraic subgroup containing the point with tangent space in the hyperplane. The hypotheses hold since the group is commutative algebraic, the points are defined over a finite local extension where compactness puts a multiple in an injective formal logarithm neighborhood, and the logarithm is nonzero by nontorsion. Passing to such a multiple first does not change $H$.

Suppose the hyperplane comes from a nonzero algebraic linear combination of the $s$ copies of one $\eta$-eigen-differential. Such differentials exist because $\operatorname{Lie} A$ over $\mathbf Q$ has dimension one over $M$. This hyperplane is stable under diagonal $M$, acting by $\eta$ on all the selected linear functionals. Hence it also contains the Lie algebra of
$$
                       H'=\sum_{b\in M} \operatorname{diag}(b)H .
$$
The sum is realized by an integral multiple of a finite $\mathbf Q$-basis of $M$ acting on $H$. The image is unchanged by nonzero integer multiples, and expressing any $b$ in this basis proves the equality after clearing denominators. Thus $H'$ is an $N$-defined abelian subvariety containing $H$, stable under diagonal $M$ up to isogeny. It is proper by the hyperplane.

Use the product polarization arising from a rational polarization of $A$. Its Rosati involution fixes $M$ pointwise since it restricts to a positive involution on the totally real field $\operatorname{End}_{\mathbf Q}^0(A)=M$. Therefore the orthogonal complement of $H'$ is also stable under diagonal $M$. Indeed if $i:H'\to A^s$ is the inclusion and $\lambda$ the polarization, the complement is the connected kernel of $i^\vee\lambda$. The identity $\lambda b=b^\vee\lambda$ and $b i=i b|_{H'}$ give the stability after clearing denominators. By polarized Poincaré reducibility the nonzero projector onto that complement along $H'$ is an $N$-endomorphism up to isogeny commuting with diagonal $M$.

Every entry of this projector belongs to $M$ by (2). Since a positive multiple of $Q$ belongs to $H$, a nonzero row of the projector gives a nontrivial $M$-linear dependence modulo torsion. This contradiction proves the asserted independence. The use of the common embedding in the hyperplane is essential to this argument.

For the cubic application the $M$-span of $P_1,P_2,P_3$ in $A(L)\otimes\mathbf Q$ is a quotient of the permutation representation modulo its constant line since the trace is zero. It is nonzero and the standard representation of $S_3$ is absolutely irreducible in characteristic zero. Thus $P_1,P_2$ are $M$-independent, proving (1).

## 3. Passing to the toric coordinates

Assume now that $F_2=F\otimes\mathbf Q_2$ is a field. Write $u:T^{\rm an}\to A^{\rm an}$ for split torus uniformization. The periods are constant. Choose a lift $V$ of $P$ over $F_2$, which exists because the first continuous cohomology of a constant free lattice vanishes. Let $V_i$ be its three conjugates in the local normal closure. The lifts
$$
                        W_i=V_i^3/(V_1V_2V_3)
$$
are units in every torus coordinate by equality of the conjugate valuations. They map to $3P_i$ since the trace is zero. Consequently
$$
                     d u(\log_T W_i)=3\log_A P_i .                  \tag{3}
$$
Indeed on units the torus logarithm and the abelian logarithm commute with the analytic group map by taking a high power into the formal neighborhoods. This proves the comparison without any arbitrary logarithm on the period lattice.

The derivative $d u$ is an isomorphism of local Lie algebras and is equivariant for $M$ through the induced action on the torus. Thus on the $\eta$-factor, $\omega_\eta\circ d u$ differs from the chosen torus coefficient coordinate by **one common nonzero scalar** independent of $i$, since the eigenspace is one-dimensional. The scalar itself need not be algebraic. Equation (3) therefore transfers the independence in (1) to the two conjugate torus logarithms in that coordinate. Dividing both by a common normalizing constant does not affect the conclusion.

Finally take a $\mathbf Q_2$-basis $b_1,b_2$ of $\ker\operatorname{Tr}_{F_2/\mathbf Q_2}$ consisting of numbers algebraic over $\mathbf Q$. In the ramified case use $\pi,\pi^2$ with $\pi^3=2$. In the unramified case one may lift the two independent residue vectors $\alpha,\alpha^2$ by their Teichmüller representatives and subtract one third of the trace of each. For the two chosen embeddings $\tau_1,\tau_2$ of $F_2$, the matrix $(\tau_i b_j)_{i,j=1,2}$ is algebraic and invertible: in the split trace-zero plane the first two slots determine the third. Applied to the two trace-zero coordinates at $\eta$, it gives precisely the two conjugate slot values used above. This proves their independence over $\overline{\mathbf Q}$ and the transcendence of the projective slope. When the logarithm is initially expressed in a local tensor product, this argument applies the two embeddings on the field-of-points side while retaining the same $\eta$ on the coefficient side.

The assertion is about a nonzero characteristic-zero direction. Reduction modulo two may still annihilate both coordinates on an integral lattice, and transcendence of two directions separately does not exclude their equality.
