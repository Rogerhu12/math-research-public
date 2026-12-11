# A length-three bound for the integral lattice of all marking maps

Fix the fundamental $\mathbf Z_p$-summand of $J_r$ in [the rank-two model theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md), for a sufficiently large $p$ and an admissible $r>p$. Let $f$ be its characteristic-zero system. We recall three important features: the Tate space has dimension two over $\mathbf Q_p$, the local type at $p$ is depth-zero supercuspidal, and at $r$ it is special (an unramified twist of Steinberg). See also [uniqueness and the definite quaternionic realization](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md). Use $G=\mathrm{PGL}_2(\mathbf Q_p)$.

We use the integral lattice on the **maps**, before evaluating at an exceptional pair. At full projective $p^h$-level take the modular curve $X_h$ also carrying an $r$-line, including both geometric determinant components, and let $J_h$ be its degree-zero Picard variety (on each geometric component). Write $e$ for the fundamental projector on the target, and $e_r$ on the source for subtraction of the average over the $r$-lines. This is an integral projector over $\mathbf Z_p$ since $r+1$ is a unit. Use
$$
       T_h=e\big(\operatorname{Hom}_{\mathbf Q}(J_h,J_r)
                         \otimes\mathbf Z_p\big)e_r \qquad(h\ge1)
$$
with transition by precomposing with pushforward on Jacobians. Here $J_r$ in the target always denotes the original nonsplit-normalizer Jacobian. Put $T_\infty=\varinjlim_h T_h$.

Let $V$ be the $\mathbf Q_p$-span inside $T_\infty[1/p]$ of the marking maps at all vertices in the $p$-tree, starting with the forgetful map to the nonsplit marking, projected and centered as above. A vertex at distance $i$ and all its $p$-markings require only level $i+1$. Write
$$
                    S=V\cap T_\infty .
$$

**Theorem.** The reduction $S/pS$ as a smooth $G$-module has length at most three. The assertion holds after any finite extension of the residue field. Moreover if $V_{\le i}$ is the rational span of the maps through distance $i$, then
$$
                         S\cap V_{\le i}=T_{i+1}\cap V_{\le i}.                 \tag{1}
$$
In particular an integral division in that rational span can be evaluated on the indicated finite-level sibling divisors. This is a bound on the length in the category of smooth representations, not on vector-space dimension.

## 1. Integral transition and the group action

Forgetful transition is injective rationally by trace. Modulo $p$, the lattice of homomorphisms embeds in the maps on $p$-torsion: a morphism killing that torsion factors through $[p]$ over the original field by uniqueness. This criterion also holds after tensoring and applying the projectors, which select direct summands. Over the geometric base one may equivalently test on degree-one cohomology with constant $\mathbf F_p$ coefficients by duality.

Pullback on this cohomology is injective on the $r$-contrast. Indeed delete cusps and elliptic fibers and use a connected determinant component. The kernel of restriction to higher level is inflated from the congruence deck group, and the same cover exists before the $r$-line is specified, with the same group by coprimality. Thus the kernel is killed by $e_r$. Restriction of compact classes to the open is injective. This proves saturation at each transition and (1).

The tower carries the usual $G$ action by change of frame and $p$-power isogenies. Concretely an integral matrix primitive up to scalar specifies a cyclic quotient and a transported frame at the new vertex, defined on a sufficiently high source level. Pullback of a map means precomposition by this morphism's pushforward on Jacobians. Composition agrees after further refinement, since a scalar $p$-power step quotients by the full corresponding torsion and identifies the quotient by multiplication. A unit scalar is already invisible. Both a matrix and its inverse therefore act integrally on the limit. The action preserves $V$ and $S$.

The starting vector is nonzero since pullback from the marking quotient splits up to its degree and $f$ is new at $r$. Its good Hecke eigenvalues are $a_\ell(f)$, preserved by the whole action since the good-prime isogeny squares commute. The argument below compares the topology defined by $S$ to one on a space of continuous definite quaternionic functions.

## 2. A comparison of norms uniform in the level

At $r$ the full-frame curves have the usual Deligne–Rapoport semistable model. On a determinant component the two components correspond to the two $r$-line types and meet in the supersingular points with the prime-to-$r$ projective frame. Orient edges from one type to the other. The toric character lattice is the integral cycle lattice of the dual graph, hence the degree-zero edge functions on each pair of components. For the character description see for instance K. Ribet, [Report on mod $\ell$ representations of the Galois group](https://math.berkeley.edu/~ribet/Articles/motives.pdf), p. 28, for the pointed prime-to-$r$ level. The same description here follows directly from the normalization sequence for the two components: the gluing scalars at the nodes are taken modulo the scalar changes on the components. There are no noncentral elliptic stabilizers on these full projective levels, since an automorphism acting by a scalar modulo $p>3$ is central. Prime-to-$r$ level changes are étale on the supersingular charts. In particular a map between these frame levels from forgetting or taking a specified $p$-quotient is locally an isomorphism on the deformation discs with $r$-structure after strict localization: the prime-to-$r$ kernel lifts uniquely and the dual isogeny reverses the deformation. On toric characters for the Jacobian **pushforward** this gives pullback of the edge functions, without degree factors. Equivalently the norm multiplies the gluing scalars over the preimage nodes.

For the target use its pullback into $J_1$ by the normalizer quotient, split by normalized trace since the normalizer order is prime to $p$. This resolves any coarse stabilizers. Its $e$-part has a toric character line over $\mathbf Z_p$ since $f$ is Steinberg at $r$ and its Tate space has rank two. Fix a generator on that direct summand. For a map $u\in S$ pull back this character and let $F_u$ be the resulting edge function. These functions are compatible with transition and with $G$, and the integral norm on maps bounds their supremum norm.

We prove the reverse bound up to a constant independent of $h$. Work on the Tate modules at $p$ at this prime $r\ne p$. Write $T_f$ for the fixed target summand. The semistable monodromy filtration (Grothendieck, SGA 7 I, Exposé IX, the orthogonality theorem) gives
$$
                  (\iota-1)T_p J_h\subset T_p(\text{torus of }J_h)
$$
for inertia $\iota$ at $r$, where the toric Tate module is saturated and dual up to twist to the character lattice. Choose $\iota$ for which $N_f=\iota-1$ on $T_f$ is nonzero, possible by Steinberg monodromy. If $F_u$ has all coefficients divisible by $p^k$, then $u$ on the toric Tate submodule has image in $p^k T_f$. Indeed divisibility of a cycle as an edge function is divisibility as a cycle. Consequently
$$
                       N_f u(T_p J_h)\subset p^k T_f.
$$
All maps are defined over $\mathbf Q$, so the same assertion holds for each Galois conjugate of $N_f$ on the fixed target. Their common kernel over $\mathbf Q_p$ is zero by irreducibility. Finitely many of the conjugates already suffice, and elementary divisors of this fixed system give
$$
                       u(T_p J_h)\subset p^{k-a}T_f
$$
for one $a$ independent of the level. The $p$-torsion divisibility criterion of §1 iterated now implies $u\in p^{k-a} S$ if $k\ge a$. For the integral monodromy filtration used here see also T. and V. Dokchitser, [Regulator constants and the parity conjecture](https://arxiv.org/pdf/0709.2852), §3.v.1. This proves the norm comparison and injectivity. In particular $S$ is separated for its $p$-adic filtration.

## 3. The completed eigenspace

Let $D/\mathbf Q$ be the definite quaternion algebra ramified at $r,\infty$, split at $p$. The supersingular edge functions of §2 are functions at level $p^h$ on the definite double quotient, of trivial central character and maximal level away from $p$. In fact a supersingular source with a projective frame on its prime-to-$r$ Tate module at $p$ is just the marked version of the ideal-class description of supersingular curves. Trivializing the module of a reference curve identifies change of the framing with the local split matrix action. All determinant components are used. Equivalently this is the projective Brandt construction in the uniqueness theorem, with the basis taken modulo $p^h$. Edge orientations are preserved by all the indicated prime-to-$r$ maps. At $\ell\nmid pr$ the maps on supersingular edges take the same sum over $\ell$-lines as the Brandt operator. Thus all $F_u$ lie in the smooth eigenspace of $f$ at those primes. This argument uses functions on edges as in §2, with no need to identify an integral new quotient by a rational Jacquet–Langlands isomorphism.

Let $\mathcal C$ denote the Banach space of continuous $\mathbf Q_p$-valued functions at the indicated tame level with trivial central character, in the notation of L. Pan, [The Fontaine–Mazur conjecture in the residually reducible case](https://arxiv.org/pdf/1901.07166), §§3.1–3.3. We use the following precise consequence of §3.5: the characteristic-zero simultaneous Hecke eigenspace of $f$ in $\mathcal C$ is a finite sum of copies of one absolutely irreducible admissible unitary Banach representation of $\mathrm{GL}_2(\mathbf Q_p)$, after extending coefficients as needed. Here are the hypotheses and the point in that proof being used.

* The totally real field is $\mathbf Q$, the quaternion algebra is definite and split over $p$, and $p>3$. Theorem 3.5.5 applies also to the residual cyclotomic pair here. The extra block exclusion for $p=3$ is irrelevant. The central character is trivial. Equivalently one can first shrink the tame level to a sufficiently small normal subgroup of the specified tame group and take finite group invariants in characteristic zero afterwards.
* Use the characteristic-zero Hecke ideal of $f$, localized at its residual maximal ideal. The associated semisimple Galois representation has absolutely irreducible de Rham restriction at $p$ with distinct weights. Indeed weight two gives the two distinct weights and local-global compatibility gives the irreducible supercuspidal Weil–Deligne parameter. A one-dimensional subrepresentation would give a stable line in that parameter by exactness of potentially semistable comparison. Passing to dual conventions does not affect these properties.
* The assertion about the Banach eigenspace is the isomorphism in the **proof** of Corollary 3.5.12 immediately after Lemma 3.5.13, pp. 32–33 of the cited version, for one place over $p$. If one first shrinks the tame level, retaining Hecke operators away from the finitely many additional places, the finite quotient invariants give a direct summand of this finite isotypic sum. The classical eigensystem away from that finite set still determines $f$.

At maximal tame level the multiplicity is exactly one. Indeed the smooth subspace of these continuous functions consists of classical definite functions at finite levels since an open stabilizer makes a function factor through the corresponding finite double quotient. By strong multiplicity one and Jacquet–Langlands the smooth $f$-eigenspace is one irreducible copy of the local smooth representation. The invariant dimensions at all tame places are one, including at $r$ where the transfer of the special representation is an unramified character of the reduced norm. Norm characters cannot have the same away eigenvalues as this cuspidal system. The smooth eigenspace is nonzero already by §2. If the Banach multiplicity were greater than one, a nonzero smooth vector in one projection would yield nonzero smooth subspaces in every identical summand, contradicting smooth irreducibility. This also works after extension of scalars.

The completion of $V$ for the norm of $S$ is therefore absolutely irreducible and admissible. Indeed by §2 it is identified with the closure of a nonzero stable subspace in this irreducible Banach eigenspace. With this identification the completion of $S$ is an open bounded stable lattice. Its reduction is canonically $S/pS$ by the inverse-limit description of completion.

Finally apply P. Colmez, G. Dospinescu and V. Paškūnas, [The $p$-adic local Langlands correspondence for $\mathrm{GL}_2(\mathbf Q_p)$](https://arxiv.org/pdf/1310.2235), Theorem 1.4 and Lemma 2.14. After coefficient extension the semisimplified reduction is supersingular irreducible or contained in a sum of two semisimplified principal series of the specified paired characters. For $p>3$ the length is at most three. The bound applies to the stable lattice just constructed, also after scalar extension (tensor the lattice with the enlarged valuation ring before reduction). This proves the theorem.

Only the topology comparison used a constant depending on $f$. The length bound and the finite-level saturation statement involve no loss in the power of $p$.
