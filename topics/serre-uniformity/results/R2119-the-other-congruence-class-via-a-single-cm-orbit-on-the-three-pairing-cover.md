# The other congruence class via a single CM orbit on the three-pairing cover

**Proved.** Let $E/\mathbf Q$ be non-CM with invariant $J$ and actual exceptional prime $p>37$, $p\equiv1\bmod4$. Put
$$
 k=\mathbf Q(\sqrt{-3p}),\quad h=h(k),\quad
 L=\mathbf Q(\mathbf P E[p]),\quad T=\operatorname{Gal}(L/K),\quad
 n=p+1,\qquad F_3=\mathbf Q(\zeta_3,\sqrt[3]J).
$$
Here $K$ is the actual quadratic quotient. There is a **single** rational modular abelian variety $A$ up to isogeny, of dimension $h$ and exact level $9p^2$, defined from $p$ alone below. Write $L'=LF_3$, and
$$
           T'=\operatorname{Gal}(L'/KF_3)\subset T,\qquad n'=|T'|\ge n/6.
$$
Use the genuine point with the projective marking at $p$ and the three pairings at three. At each embedding of the Hecke field define its marked rotation support by projecting this centered point in the full Hecke space under the **deck** action of $T$ in the $p$-factor. The set is a common union of exact-order sets, independent of the embedding.

If **any** rotation is missing, then
$$
                         \log\operatorname{den}(J)\ll_\epsilon p^{1+\epsilon}. \tag{1}
$$
In contrast to the quartic cuspidal case there is no excluded order. If all rotations occur, then
$$
  \operatorname{rank} A(L')\ge h n',\qquad
  \operatorname{rank} A((L')^{\langle c\rangle})\ge h(n'-2)/2,          \tag{2}
$$
where $c$ is complex conjugation. Indeed every character of $T'$ occurs for each coefficient embedding over $L'$. We make no linear disjointness assumption on the two markings.

Combining (1) with [the missing Gross rotation bound](R2119-a-missing-gross-rotation-bounds-the-whole-denominator-almost-linearly-in-the-level.md), we obtain a consequence for **both** congruence classes. Let $N_*$ be the product of any selected actual prime-power nonsplit-normalizer depths at distinct primes above 37, including the level at $p$. If $J$ is nonintegral and any allowed rotation is missing at $p$ on its indicated CM system, then
$$
                         N_*/p\ll_\epsilon p^\epsilon.                 \tag{3}
$$
For $p\equiv3\bmod4$ the allowed orders are all except four, for each available system separately. In particular a second depth at $p$, any one pole of width divisible by $p^2$, or even a collection of other depths of product at least $p^\alpha$ for any fixed $\alpha>0$ forces **all** allowed rotations for sufficiently large $p$.

## 1. The CM orbit

The discriminant of $k$ is $-3p$. Write $\mathfrak l,\mathfrak p$ for the ramified primes over $3,p$. Define on principal ideals prime to $3p$
$$
       \rho((x))=x\left(\frac{x\bmod\mathfrak l}{3}\right)
                           \left(\frac{x\bmod\mathfrak p}{p}\right).
$$
The signs on $-1$ are opposite, so this is well defined. Extend to ideals prime to $3p$ by taking roots on class group generators. The extensions are exactly the twists by all $h$ ordinary class characters, and have exact conductor $\mathfrak l\mathfrak p$. The standard CM theta construction (Hecke–Shimura, as stated in M. Schütt, [*CM newforms with rational coefficients*, 2005 preprint, Theorem 1.4](https://arxiv.org/pdf/math/0511228)) gives normalized weight-two newforms $f_\rho$ at $9p^2$ with trivial character, since the product of the residue signs on rational scalars is $\chi_k$. Their distinctness follows also from uniqueness of the pair of inducing characters, as only one has the chosen infinity type. The values satisfy $\bar\rho(\mathfrak a)=\rho(\bar{\mathfrak a})$ by the principal rule on positive ideal norms and the infinity type, since $\chi_k(N\mathfrak a)=1$ away from $3p$.

Let $W$ be the field of values of $\rho$. It contains $k$, and $[W:k]\le h$ by spanning over ordinary ideal classes. We claim
$$
       [W:k]=h,\qquad W\cap\mathbf Q^{\rm ab}=k(\sqrt{-3}).          \tag{4}
$$
Here the two-primary part matters. Choose a fractional ideal $\mathfrak a=(x)\mathfrak l$ in the class of $\mathfrak l$ prime to $3p$. Its square has generator $3x^2$. The sign of this generator at $p$ is $(3/p)$, and at three it is $(-p/3)$, by writing $3x^2=-(x\sqrt{-3p})^2/p$. Their product is $-1$ by quadratic reciprocity. Thus $\rho(\mathfrak a)^2=-3x^2$, proving that $k(\sqrt{-3})\subset W$.

Let $b$ be the exponent of the ordinary class group. One has $b\le h<p$ by the Minkowski bound $X=2\sqrt{3p}/\pi$ and the ideal count $X(1+\log X)$. Take any cyclotomic field $Z$ containing $k(\sqrt{-3})$ and $\mu_b$. If $v=\rho(\mathfrak b)\in Z$, then $v^b\in k$. There is an element of $\operatorname{Gal}(Z/k)$ acting by inversion on $\mu_b$, since $k$ has conductor divisible by $p$ and $p\nmid b$. Commuting it with all other elements in the cocycle $\sigma(v)/v$ gives $v^2\in k^\times\mu_b$, exactly as in [the odd class calculation](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md), now retaining the factor two. Taking ideals shows $\mathfrak b^2$ principal in $k$, since $(v)=\mathfrak b\mathcal O_Z$. Genus theory gives exactly two classes killed by two for this discriminant. Both are accounted for by the identity and $\mathfrak l$ (the latter is nonprincipal since norm three is impossible). The kernel of the map of ordinary classes $\mathfrak b\mapsto [\rho(\mathfrak b)^b]\in Z^\times/Z^{\times b}$ is precisely those two classes. Kummer theory gives $[WZ:Z]=h/2$. Together with $[W:k]\le h$ and the exhibited quadratic subextension this proves (4), letting $Z$ grow.

The coefficients are real and in $W$. The $h$ embeddings of $W$ fixing $k$ give all $h$ distinct theta systems, so their common orbit has coefficient field $W^+$ of degree $h$ for the original embedding. By (4) its maximal abelian subfield is $\mathbf Q(\sqrt p)$. In particular it is linearly disjoint from $\mathbf Q(\zeta_n)$ as the latter is Galois and $p\nmid n$. Write $A=A_{f_\rho}$ for the corresponding rational newform factor, with the usual coefficient action up to isogeny.

## 2. The two finite types and the field of the point

Use the full projective basis at $p$ and the three pairings of the four projective three-lines. At three this is the quotient of $\mathrm{PGL}_2(\mathbf F_3)=S_4$ by the Klein four-group, giving an $S_3$ marking, i.e. an **ordering** of the three pairings. The field of the latter ordering is $F_3$ by the cubic resolvent. For clarity, for $y^2=x^3+ax+b$ the monic three-division quartic is
$$
         x^4+2ax^2+4bx-a^2/3.
$$
The three sums of pairwise products for the pairings have resolvent $z^3-2az^2+(4a^2/3)z-8a^3/3-16b^2$. Translating $z$ by $2a/3$ gives the equation $(z-2a/3)^3=16(4a^3+27b^2)/27$. Since $J=1728\cdot4a^3/(4a^3+27b^2)$, the right hand side times $J$ is $(16a)^3$. This verifies the claimed field directly.

The finite type on the marked curve is $V_p\otimes V_3$. At $p$ the local inducing character from the ramified quadratic has tame quadratic unit part, and is conjugation invariant: a uniformizer $\sqrt{-3p}$ changes by $-1$ whose unit sign is $+1$. Its two extensions differ by the ramified quadratic character. Restricted to rational units their squares are the residue quadratic character by the local norm, hence the inducing pair has inverse quartic unit characters. This gives the regular principal series $V_p$. At three the sign at $-1$ is negative, so the local parameter is irreducible of tame conductor two. Its finite cuspidal label has order four, the only regular possibility with trivial center. This $V_3$ is the standard two-dimensional representation of the pairing $S_3$: the inflated representation is irreducible with no unipotent invariants (a translation acts by a three-cycle), hence cuspidal. In particular passing to the ordered-pairing cover retains the full type.

To spell out the geometric realization, take the modular curve of projective bases at $3p$ and divide at three by the indicated Klein group. All deck changes of marking are rational, with geometric component group indexed by the two determinant square classes at each prime. The projective-level pullback from $X_0(9p^2)$ using first the vertical cyclic quotient and then the horizontal direction as in [the cusp argument, §1](R2119-a-full-rotation-difference-set-for-each-individual-principal-or-steinberg-form-at-one-original-pole.md) has the normalized series $\sum_{j\ge1}a_j(f)z^{j-1}dz$ in the width-$3p$ Tate parameter. Its diagonal fixed line at each prime follows from the two directions in the construction. By the local types just computed the $f$-part descends through the Klein quotient. Both the width and the normalized expansion are unchanged, as the three-translation injects into $S_3$. At a pole of $J$ the integral assertions of that cusp argument apply identically, since $q\ge2p-1$ is prime to $6|\mathrm{PGL}_2(\mathbf F_p)|$.

The full Hecke isotypic quotient on this marked curve is a power of $A$ over $\mathbf Q$, up to isogeny. Indeed diagonal translation of the newvector gives the split diagonal fixed vector, and its deck translates span the full local tensor by irreducibility. Multiplicity one leaves no further copy on differentials beyond that tensor per coefficient embedding. Thus the conjugate pullbacks from the cyclic-level factor span this subvariety, and their dual maps back to $A$ separate its points up to torsion. One may take the Klein average of those correspondences to descend them. This also proves this assertion without identifying the full Jacobian of the cover.

Subtract from the actual marked point the component-preserving fibre average to give a degree-zero class over $L'$ with rational coefficients. Its support on each specified system is computed in the Mordell–Weil tensor with the chosen coefficient embedding and with the Fourier projectors of the deck group $T$. Since both the centered class and the coefficient action up to isogeny are rational in this tensor construction, (4) and the disjointness just proved allow independent conjugation of coefficient embeddings and of roots of unity of order $n$. Hence the supports are the same union of order sets. For $T'$ there is a further arithmetic interpretation. On this single marked point the arithmetic action of each of its elements agrees, up to convention of inversion, with the $p$-deck translation, because the three-marking is fixed. The deck operations commute with arithmetic. Thus a nonzero Fourier component for $T$ is an arithmetic eigenvector for $T'$ with the corresponding restricted or inverse character. The subgroup index is at most $[F_3:\mathbf Q]\le6$. All characters of $T'$ extend to $T$, so full support gives each of them in every coefficient embedding of $A(L')$ by the separating maps. Complex conjugation interchanges inverse eigenspaces since its restriction to $L$ inverts $T$. Each distinct inverse pair supplies at least one fixed dimension per embedding; taking invariants up to isogeny gives (2).

## 3. The denominator

For a missing order $m$ let $A_m$ denote its rational order projector on $T$, acting only at $p$. Define $Z_i=pn\,\mathrm{tr}_{V_p}(E_i A_m)$ as in (2) of the missing Gross rotation bound. The character is again rational, by the inverse quartic values in the principal-series character formula. The restriction of $V_p$ to $T$ is regular by the free transitive action on the projective line. The nontrivial $U_p$-indices $i$ have multiplicity one. Although the trivial index is now present, some $Z_i$ with $i\ne0$ is nonzero: otherwise the image of $A_m$ would consist of $U_p$-fixed vectors, by orthogonal projection in a unitary model. The $T$-stability of the image would make it fixed by every $T$-conjugate of $U_p$, and these include opposite unipotents, generating the projective special linear group. The irreducible representation of dimension $p+1$ has no such invariants. Thus the Galois and norm argument there applies unchanged.

Use the distinct norms $a$ of primitive integral ideals of $k$, prime to $6p$, in $[\sqrt p/10,\sqrt p/5]$. Nonreal generators have absolute value at least $\sqrt{3p}/2$. Thus the ordinary class Fourier inversion of §2 of the missing Gross rotation bound again isolates $a$, with the next possible term at least $4a$ and with a unit at the chosen pole. In the logarithm use the differential
$$
                    (A_m E_{p,a}\otimes E_{3,a})v
$$
on the diagonal fixed vector $v$ of the two local factors. For $j$ prime to $3p$ the $j$-coefficient row is the scalar $a_j(f)$ times the common normalized row on the rank-one $(j,j)$ unipotent index, as the diagonal torus moves the index $(1,1)$ to all of these. This identification is unique: at three the two nonconstant indices are transitive, and at $p$ the two constant-index lines have nontrivial diagonal characters, so no diagonal invariant occurs there. For $3\mid j$ all rows vanish by the local cuspidal type. The remaining indices divisible by $p$ can be left unaltered, because $4a<p$ and their coefficients after the operator are integral by the good model. The trace at $a$ equals $\mathrm{tr}(E_{p,a} A_m)$, since the three-factor projector has rank one. As before the logarithm is zero by missing support, the cusp subtraction and the absence of invariants under the component-preserving deck group. In §3 of that bound the only change in the valuation estimate is $u_q=-v_q(J)/(3p)\ge1/3$, which still gives $j/(q-1)\le(j-3a)u_q$ for $j\ge4a$. Therefore
$$
                2\Big(\sum_a a\Big)\log\operatorname{den}(J)
                              \le 3p(p-1)\log(p(p+1)).
$$

The count of primitive norms in §4 of the same proof applies with $\chi_{-3p}$ and deletion of two and three. In the rational short-sum estimate the additional character modulo three is simply included in the periodic multiplier, using shifts divisible by six. The conductor-$p$ part is the nontrivial residue quadratic character; the same proof and exponents apply. Counting the other convolution variable prime to six introduces density $1/3$ with bounded rounding error. The partial main character value is $L(1,\chi_{-3p})$ with the Euler factors at six removed, and Möbius inversion restricts to square roots prime to six. Thus the sum of the distinct norms is $\gg_\epsilon p^{1-\epsilon}$ again. The principal class with $a=1$ suffices to include any small primes below the asymptotic threshold. This proves (1).

Finally at every pole $q$ one has $N_*\mid-v_q(J)$ by the Tate unipotent test at each selected depth: inertia on the Tate extension would give a nontrivial unipotent of prime-power order if the divisibility failed, while at the coefficient itself potential supersingularity excludes a pole. For the depth test the elements congruent to one in a Cartan have leading term in the unramified quadratic algebra, which contains no nonzero nilpotent; the normalizer quotient has order two. Thus no such unipotent occurs even at higher depth. Now $N_*\log(2p-1)\le\log\operatorname{den}(J)$ for a nonintegral invariant. The same argument with a single width divisible by $p^2$ gives the corresponding assertion. This proves (3); a lone first layer with all poles shallow remains possible in this estimate.
