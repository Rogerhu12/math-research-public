# Exact intersection of two actual degeneracy images

Fix $p>67$ and distinct primes $r,s\ne p$ satisfying
$$
          i\not\equiv\pm1\bmod p,\qquad
          q_p(i)=(i^{p-1}-1)/p\not\equiv0\bmod p,\quad i=r,s.
$$
Use the actual rank-two completed summands $T_i$ of [the residual theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md), with their perfect pairings, on
$J_i=\operatorname{Jac}(X_{\rm ns}^+(p)\times_{X(1)}X_0(i))$. In particular the hypotheses on the summands apply to two preselected levels from [the common quotient construction](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md) and also allow the binary level when its Fermat quotient is nonzero. Normalize all fiber products. Write $H_i=T_i\otimes_{\mathbf Z_p}\mathbf Q_p/\mathbf Z_p$ for the corresponding geometric torsion group and $M_i=H_i[p]$.

Let $J$ be the analogous Jacobian with $X_0(rs)$. Define $i_r:J_r\to J$ by the difference of pullbacks, quotient by the $s$-subgroup transporting all markings minus forget that subgroup. Define $i_s$ by interchanging $r,s$.

**Theorem.** Both restrictions to $H_i$ are injective, and inside the geometric points of $J$ one has
$$
                 i_r H_r\cap i_s H_s=i_r M_r=i_s M_s.           \tag{1}
$$
The isomorphism $\phi=i_s^{-1}i_r:M_r\to M_s$ carries the specified rational cusp $D_r$ to $D_s$. Its Weil multiplier in the canonical polarizations is
$$
                   c=\frac{(s-1)q_p(s)}{(r-1)q_p(r)}
                                               \in\mathbf F_p^\times .
                                                                    \tag{2}
$$

## 1. A common cusp and two toric lines

For $u_i=i^{12}\Delta(iz)/\Delta(z)$ put $D_i=\operatorname{div}(u_i)/p$. The two differences of pullbacks of the functions, taken multiplicatively, are both
$$
                         U=\frac{\Delta(z)\Delta(rsz)}
                                      {\Delta(rz)\Delta(sz)}.
$$
Thus $i_rD_r=i_sD_s=\operatorname{div}(U)/p$. This class is nonzero: on $X_0(rs)$ the order of $U$ at infinity is $(r-1)(s-1)$ prime to $p$, while the geometric normalizer cover cannot contain a cyclic degree-$p$ subcover since its geometric Galois closure has perfect group $\mathrm{PSL}_2(\mathbf F_p)$. This is the same argument as at one prime. Each $M_i$ is a nonsplit extension of $\mu_p$ by the specified rational line. Every nonzero Galois-stable subgroup of $H_i$ meets this line. This proves the two injections.

At $r$ both residual modules are unramified and have distinct Frobenius characters $1,r$. Indeed the twist $-1$ local extension group is zero as in [the companion-weight theorem](R2119-an-integral-multiplicity-bound-at-the-two-prime-companion-weight.md). Consider the two eigenlines of eigenvalue $r$. Their images reduce into the torus of the identity component at $r$.

For the native $r$-new summand, the torus of $J_r$ has the corresponding rank-one Tate submodule: the local representation is split Steinberg ($a_r=1$), and the abelian quotient of the special fiber comes from the two copies of the level without $r$. More explicitly the inertia invariants on the rational rank-two summand have dimension one, with Frobenius $r$. They cannot project to the good abelian quotient, whose eigenvalues have absolute value $\sqrt r$. The integral invariant Tate module is saturated, and identifies with the Tate module of the identity component by unramified specialization (the component group is finite). Its reduction supplies precisely the indicated line. A map of the Jacobians preserves this toric part.

For $J_s$ the reduction at $r$ is good. On the two ordinary components of the special fiber at level $rs$, the two maps to the lower curve restrict to identity and relative Frobenius in opposite orders. This follows directly from the connected and étale standard subgroups, with the composite of an isogeny and its dual acting by the scalar $r$ on projective markings. On Jacobians the induced pullbacks are $1,V$ in opposite orders, with $VF=r$ for arithmetic Frobenius $F$ on geometric points. The $r$-eigenline therefore maps to zero on both abelian components under the difference. The image lies in the identity component since the source has good reduction. This proves the assertion for the second line.

Both vectors are killed by $T_\ell-1-\ell$ for $\ell\nmid rsp$ and are anti-invariant under $w_s$. For $i_r$ the involution switches the two degeneracies. For $i_s$ it acts by $-1$ on $D_s$ and hence on $M_s$, whose Galois endomorphisms are scalars. Reduction is injective on unramified $p$-torsion of the Néron model since $r\ne p$.

## 2. The relevant part of the full torus

Pull back to full projective $p$-frames, keeping all determinant components. Write
$$
 G=\mathrm{PGL}_2(\mathbf F_p),\qquad N=N_{\rm ns}\subset G.
$$
Pullback is injective on the indicated torsion since its composite with trace is multiplication by $|N|=2(p+1)$. We now work geometrically in characteristic $r$, dropping the Tate twist on toric $p$-torsion and extending coefficient scalars to $k=\overline{\mathbf F}_p$.

The toric space is the space of functions on the supersingular nodes with projective frame and $s$-subgroup, modulo functions constant on each determinant component. Indeed each determinant component has two vertices joined by its supersingular edges, with possible subdivision on resolution. Its homology is the degree-zero edge lattice oriented from the connected to the étale component. The character group of the torus is this homology, so the dual description gives the assertion. All the operations here preserve the orientation. On node functions the good operators sum over cyclic isogenies transporting the frame and subgroup. This also follows by applying pullback and trace on the edge groups, since the auxiliary prime-to-$r$ correspondence is étale on the marked supersingular stack. Automorphism weights in the divisor convention are units at $p$ and give the equivalent dual description. The two constants have characters trivial and determinant square class for $G$; the former has $w_s=+1$ and the latter has good eigenvalues $(\frac{\ell}p)(1+\ell)$. These latter eigenvalues differ from $1+\ell$ at some good primes by Dirichlet. Thus after good Eisenstein localization and taking $w_s=-1$, the function space itself gives the toric space.

Let $V$ be the $G$-span of the two vectors in this simultaneous eigenspace. Its only possible simple factors are
$$
                       1,\quad S=\det\otimes\operatorname{Sym}^{p-3}.
$$
Here it is essential to take the span of the two actual images. On the characteristic-zero Tate module of the full marked curve both come from the fundamental finite cuspidal type $\tau$, by the one-prime hypothesis. At principal congruence level the invariants of the depth-zero supercuspidal are exactly that type: in compact induction from center times the maximal compact, the nontrivial Cartan double cosets represented by $\operatorname{diag}(p^n,1)$, $n>0$, would require invariants of the finite cuspidal under a full upper or lower unipotent group, by conjugating the principal congruence subgroup. Degeneracy maps away from $p$ commute with $G$. Intersect the characteristic-zero isotypic space with the full Tate lattice, a saturated lattice containing the images of the two integral lattices. Reduction and specialization then give the assertion by the decomposition $\bar\tau^{\rm ss}=1+S$ in [the one-prime Brandt calculation](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md). For specialization one may take all the $G$-translates of the unramified vectors since the geometric deck transformations extend over the unramified base.

## 3. An integral bound for the toric eigenspace

We claim
$$
        \operatorname{Hom}_G(1,V)=0,\qquad
                     \dim_k\operatorname{Hom}_G(S,V)\le1.        \tag{3}
$$
For the first, $G$-invariant node functions are scalar Brandt functions at discriminant $r$ and Eichler level $s$. The characteristic-zero scalar constants have positive $w_s$ sign, and no cusp system of weight two at level dividing $rs$ has these good residual eigenvalues by the companion-weight theorem. The integral scalar function lattice reduces onto all invariant functions (they are simply functions on the orbits). The good localized negative eigenspace therefore vanishes.

For the second use the projective integral coefficient representation
$$
          \operatorname{Sym}^{p-3}\mathbf Z_p^2\otimes
                  \det^{-(p-3)/2}\otimes
                   \left(\frac{\det\bmod p}{p}\right)
$$
on integral frames at $p$, where the last character is the quadratic character of the reduced determinant. It is self-dual via the determinant pairing, perfect since $(p-3)!$ is a unit, and reduces to $S$. The $\operatorname{Hom}$ into node functions is the corresponding weighted Brandt space over $k$: take one frame over each supersingular pair and take its stabilizer invariants in the dual coefficient module. These lift integrally, since the stabilizers have orders with prime factors at most three. The Hecke edge operators lift by transporting the integral $p$-adic frames along the isogenies.

For clarity about normalization, the finite determinant sign can be removed in characteristic zero by twisting by the global quadratic character of conductor $p$ with local unit character the Legendre symbol. Equivalently change vertex bases by the Legendre symbol of the prime-to-$p$ ideal norm. Edge norms are $\ell$ times the ratio of vertex norms, as in Section 2 of the one-prime calculation. The integral symmetric power determinant normalization similarly removes the ratios and leaves a factor $\ell^{-(p-3)/2}$. Thus by the definite quaternionic correspondence, the good eigenvalues in this lattice are
$$
             \left(\frac\ell p\right)\ell^{-(p-3)/2}a_\ell(f)
                          \equiv\ell a_\ell(f)\pmod{\mathfrak p},
$$
where $f$ has weight $p-1$, trivial character, is new at $r$ and has level dividing $rs$. Here Eichler level at $s$ amounts to an Iwahori invariant, so the only old possibility is level $r$. Positive symmetric degree excludes the scalar norm characters. This is the arithmetic Brandt normalization and Jacquet–Langlands correspondence used in the one-prime calculation with an extra cyclic $s$-subgroup. All good operators are unchanged on adjoining that subgroup except for its transport in each edge.

The companion-weight theorem removes all old systems after localization and gives a discrete valuation ring for the remaining good Hecke image if nonzero. Multiplying the good generators by the indicated rational $p$-units does not change their algebra. Newvector multiplicity one at $s$ and multiplicity one at the other places give generic rank one. Thus the integral socle bound of that theorem applies directly to this lattice. Taking the negative eigenspace can only decrease the bound. This proves (3) without an integral Jacquet–Langlands comparison.

Now $S^N=0$, since the exponents on the nonsplit torus are $(p-1)(j+2)$ for $0\le j\le p-3$, none divisible by $p^2-1$. Let $P_1$ be the projective cover of the trivial $k[G]$-module. It has top and socle $1$ and middle $S$. Indeed the only ordinary irreducibles containing $1$ on reduction are $1$ and the fundamental $\tau$, each once, by the finite group decomposition formulas of Conrad–Diamond–Taylor, Lemma 3.1.1. In the principal series the two symmetric degrees are positive, and in the regular cuspidal series a degree-zero factor with trivial determinant gives the stated pair of conjugate fundamental characters. Brauer reciprocity gives the constituents $1,1,S$ of $P_1$, and symmetry of the group algebra gives the socle. The module $k[G/N]$ is projective since $p\nmid |N|$, and among its projective summands only $P_1$ can map nontrivially into $V$, with multiplicity one by Frobenius reciprocity. Every map $P_1\to V$ kills its socle by (3). Restriction to the middle factor is injective on these maps since the kernel would factor through the top. Thus
$$
               \dim V^N=\dim\operatorname{Hom}_G(P_1,V)
                              \le\dim\operatorname{Hom}_G(S,V)\le1.
$$
The two nonzero toric vectors are $N$-invariant. They span the same line, hence so do their preimages before specialization and pullback. This line generates each whole residual module under Galois, by nonsplitting and its distinct Frobenius eigenvalue from the rational line. This proves the residual equality in (1).

## 4. Excluding even a single extra layer

Write $I=i_r H_r\cap i_s H_s$, and use the common $M$ and common line $C_0=\mathbf F_p D$. If there is any shared point of order $p^2$, then $p I[p^2]$ is a nonzero stable subspace of $M$, so contains $C_0$. Consequently the entire inverse image of $C_0$ under $p$ on each $H_i[p^2]$ is shared: the kernel is the same $M$ and a lift of a generator is shared. Dividing this inverse image by $C_0$ in the kernel gives identical extensions of $C_0$ by $M/C_0$. But [the second-layer calculation](R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels.md) gives nonzero classes on the two distinct Kummer lines $[r]$ and $[s]$. They are independent by valuations. This proves (1).

Finally take the generating vector of $C_0$ to be $D_i$ and use pairing against $D_i$ as quotient coordinate. In these bases the lower extension classes have coefficients $12(i-1)(p-1)/2$ on $[i]$ by the cusp self-evaluation in the second-layer calculation, with a common sign convention. In common coordinates using the $r$-pairing, the coefficient at $s$ must be divided by the multiplier $c$ of $\phi$. The second-layer theorem says the two local classes at $p$ coincide in common coordinates. Applying the Fermat quotient to them gives (2).

## Geometric and representation-theoretic sources

* P. Deligne and M. Rapoport, [Les schémas de modules de courbes elliptiques](https://www.math.uni-bonn.de/people/rapoport/myalggeom/preprints/Lesschemas.pdf#page=144), VI §6, Theorem 6.9 and its proof, pp. 286–287, for the components, gluing and maps.
* K. Ribet, [Report on mod $\ell$ representations of $\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q)$](https://math.berkeley.edu/~ribet/Articles/motives.pdf#page=28), §7, for the specialization and degree-zero supersingular character description. The edge argument above retains both determinant components.
* B. Conrad, F. Diamond and R. Taylor, [Modularity of certain potentially Barsotti–Tate Galois representations](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf), Lemma 3.1.1. For the weighted Brandt matrices and finite-type conventions see the sources of the one-prime calculation.

The equality is an intersection statement in the mixed Jacobian. It does not identify the $p^2$-representations of the two factors.
