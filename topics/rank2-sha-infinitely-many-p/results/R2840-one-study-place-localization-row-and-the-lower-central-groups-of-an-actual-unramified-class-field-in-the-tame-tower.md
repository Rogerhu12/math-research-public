# R2840 — One study-place localization row and the lower central groups of an actual unramified class field in the tame tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-study-place-localization-row-and-the-lower-central-groups-of-an-actual-unramified-class-field-in-the-tame-tower.md)。以下保留全部证明正文。

# One study-place localization row and the lower central groups of an actual unramified class field in the tame tower

Let $A:y^2=x^3+225$, $K=\mathbf Q(J)$, $J=\sqrt{-3}$, and fix a sufficiently large ordinary or supersingular prime $p$. Use the notation of [the exact one-probe kernel theorem](../notes/2026-12-12-the-exact-smallest-one-prime-strict-kernel-and-the-cumulative-elementary-lengths-of-the-original-finite-primary.md). Thus $c=2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$, the finite reduced elementary exponents with each Cassels–Tate pair counted once are $\alpha_1\le\cdots\le\alpha_f$, $S_i=\sum_{h\le i}\alpha_h$, and $\ell_e=\#\{i:\alpha_i=e\}$. At any depth $a\ge1$ take a refined flag conductor $s$, with angle field $L/K$ of cyclic degree $n=p^a$, reflection field $k$, $H=\ker(N:\operatorname{Res}_{k/\mathbf Q}A\to A)$, and
$$
 B=\operatorname{Sel}_n(H/\mathbf Q)=\Sha(H/\mathbf Q)[p^\infty],
 \qquad C=B^\vee,\quad F=K(A[n]),\quad M=FL .
$$
In particular $(B,+)\simeq(\mathbf Z/n)^{c+2f}$, with a unique finite Kummer lift for every class. Let $B^{(p)}$ be its kernel of localization in $H^1(\mathbf Q_p,H[n])$.

**Theorem.** There is a single genuine functional $y_p\in C$ for which
$$
                 (B^{(p)})^\vee=C/\mathbf Z_p[z]y_p,\qquad
                   z=J(\sigma-1)/(\sigma+1).                             \tag{1}
$$
Here $\sigma$ generates the angular group. There exists a finite Galois extension $N/\mathbf Q$ with $M\subset N$ such that $N/M$ is everywhere unramified, every place above $p,s$ and the fixed bad primes splits completely, and
$$
              V=\operatorname{Gal}(N/M)
                =\operatorname{Hom}(B^{(p)},A[n])
                \simeq \big((B^{(p)})^\vee\big)^2 .                      \tag{2}
$$
In particular the class group of $M$, even after dividing out the classes of the primes above those places, has an abelian quotient of type
$$
  (\mathbf Z/p^a)^{2(c-1+f)}
       \ \oplus\ \bigoplus_{i=1}^f(\mathbf Z/p^{\min(a,S_i)})^2.           \tag{3}
$$
For $G=\operatorname{Gal}(N/F)$, use $\gamma_1G=G$, $\gamma_{j+1}G=[G,\gamma_jG]$. For every $j\ge1$ one has
$$
  \gamma_{j+1}G=z^j V,\qquad
  \gamma_{j+1}G\twoheadrightarrow
             \prod_{e:\ell_e>0}
                  (\mathbf Z/p^{\max(a-je,0)})^{2\ell_e}.                 \tag{4}
$$
The factor with exponent zero is trivial. In particular the quotient in (4) for $j=1$ persists as a quotient of $\operatorname{Gal}(NF^{\rm ab}/F^{\rm ab})$. If some $\alpha_i=e$, this construction at each $a>e$ yields a group of nilpotency class at least $\lceil a/e\rceil$. This uses the actual $p$-primary groups of the norm kernels rather than a freely specified ramified embedding problem.

## The marked local point at the study prime

Over $K$ the angle splits completely at the study places by the choice of $s$. In the ordinary split case $k\otimes\mathbf Q_p$ is a product of copies of $\mathbf Q_p$. In the inert case choose a place of $L$ at $p$ with decomposition group the fixed reflection; this is possible since all reflections of the odd dihedral group are conjugate. The étale algebra is then one copy of $\mathbf Q_p$ and $(n-1)/2$ copies of the unramified quadratic field $K_p$. Mark the reflection-fixed coordinate in this case and any rational coordinate in the ordinary case. Write $U=\mathbf Q_p$ in the split case and $U=K_p$ in the inert case. Over $U$ all angular coordinates are defined; the marked projection of a rational local point lies in $A(\mathbf Q_p)$.

The curve has good reduction at $p$, and $A(\mathbf Q_p)$ has pro-$p$ completion free of rank one. Indeed $A$ has a rational point $(0,15)$ of order three, by its horizontal tangent. For good large $p$ the Hasse bound leaves $p$ as the only possible multiple of $p$ for the reduction order, which is divisible by three. Thus there is no residual $p$-torsion. The formal group logarithm gives the assertion, with a choice of generator. In the inert case the reduction order over $\mathbf F_{p^2}$ is $(p+1)^2$, since the inert CM trace is zero. Hence both local point lattices are torsion-free at $p$. Restriction of $A(\mathbf Q_p)/n$ into $A(U)/n$ is injective also by the trace since $[U:\mathbf Q_p]$ divides two.

The local finite class of $x\in B$ is given by a unique point modulo $nH(\mathbf Q_p)$. The map of this local point group into the product of the angular copies of $A(U)/n$ is injective. One can first use restriction and trace for $H$ at the extension of degree at most two. Over $U$ the kernel of summation on $A^n$ is a split direct factor, so injectivity follows after taking the quotient by $n$. Projection to the marked coordinate thus defines one functional
$$
         B\longrightarrow A(\mathbf Q_p)/n\simeq\mathbf Z/n,
$$
identified with $y_p\in C$ by $b\mapsto b/n\bmod\mathbf Z$. The CM action on the nonrational local coordinates is taken over $U$. On their geometric product, the order generated over the CM coefficients by $z$ contains $\sigma=(J+z)/(J-z)$, since $J$ and $2$ are units and the change of coordinate is invertible in the finite angular order. Thus the marked projection after applying real powers $z^i$ determines all angular projections, with integral CM coefficients over $U$. Conversely every real rotated evaluation is formed out of these projections. Testing $y_p(z^ix)=0$ for all $i$ therefore tests exactly the vanishing of the full local class. The marked projection of each $z^ix$ is rational at $p$, even in the inert case, since $z$ is a rational endomorphism with denominator prime to $p$. This proves (1).

## The class field of all marked evaluations

For $x\in B^{(p)}$ restrict its unique finite Kummer lift to $G_M$. It is a homomorphism with values in the constant module $H[n]$. Evaluate in the marked angular coordinate to obtain a map
$$
                 G_M\longrightarrow\operatorname{Hom}(B^{(p)},A[n]).
$$
It is onto. For the entire $B$ this is [the full-depth Kummer evaluation theorem](../notes/2026-12-12-one-rational-frobenius-realizes-both-full-depth-auxiliary-functionals-and-the-exact-slope-of-one-strict-localization-kernel.md); restriction of Hom from $B$ to its subgroup $B^{(p)}$ remains onto because the target is two copies of the $n$-torsion in the divisible group $\mathbf Q/\mathbf Z$. Extend each character to $B$ and use $nB=0$.

The field of the kernel is Galois over $\mathbf Q$. Indeed $B^{(p)}$ is stable under $z$. If all the marked evaluations vanish for a given element of $G_M$, all angular coordinates of the evaluations vanish, by the same rotation identity applied to $z^ix$. Thus this kernel is also the common kernel of the full $H[n]$-valued evaluations. For each global cocycle $x$ its restriction to $G_M$ is equivariant under conjugation on $G_M$ and the usual action on its target; the coboundary terms cancel since $G_M$ acts trivially on the coefficients. Hence the common kernel is normal. This proves the Galois and group assertions in (2).

At $p$ the Kummer classes are locally zero before restriction by construction. At $s$ the residual local complex vanishes: the new prime has good reduction and Frobenius $-1$ on $A[p]$, with $s\equiv1\bmod p$, so the invariants and the dual invariants vanish; the local Euler characteristic gives zero first group. For $H[n]$, the residual angular lattice has a filtration by trivial angular characters in characteristic $p$, with these same local $A[p]$ subquotients. Higher coefficient digits also have such a filtration. Devissage gives local vanishing for the full lifts. At each fixed bad place the angle splits over $K$. After the extension of degree at most two, the angular point coordinates lie in a fixed local field whose $A$-points have zero quotient by $p$ for all sufficiently large $p$ (finite component and reduction groups, and residue characteristic different from $p$). The split kernel of the sum and quadratic descent give the same vanishing for $H(\mathbf Q_v)/n$. At any remaining good prime away from $p,s$, the real restriction and its norm kernel have good reduction, since the permutation extension is étale there. Their finite Kummer points are unramified, by étale division on the smooth proper group scheme. These checks prove the unramifiedness and splitting statements for every place over the indicated primes. The base contains the imaginary field $K$.

## The single-functional invariant factors

Use the real refined lattice from the exact probe theorem, with $O=\mathbf Z_p$ and
$$
  C=W/p^aW,\qquad W=O^c\oplus\mathcal D^2,\qquad
  \mathcal D=\prod_e\mathcal D_e,\qquad Z=0\oplus u,\quad
  u=(p^eY_e)_e .
$$
Here $\mathcal D_e$ is finite unramified étale of degree $\ell_e$ and $Y_e$ a unit. Take a standard single vector $v$ with zero-block component the first basis vector and finite component $(1,0)$ in $\mathcal D^2$. Every element of $C$, in particular $y_p$, is its image under a commuting endomorphism modulo $p^a$. Use an arbitrary integral matrix on the zero part and a $\mathcal D$-linear matrix of prescribed first column on the finite part. Thus the generated cyclic rotation submodule for $y_p$ is an abelian-group quotient of the one for $v$. In a homocyclic ambient group this means the elementary exponents of the quotient by $y_p$ are componentwise at least those for $v$, by the subgroup and quotient Smith argument of the exact probe theorem.

Eliminating the first free generator gives the standard quotient before truncation as
$$
 O^{c-1}\oplus(\mathcal D/uO[u])\oplus\mathcal D .
$$
The integral interpolation computation of the exact probe theorem gives exponents $S_1,\dots,S_f$ on the middle term and the last term has $O$-rank $f$. Reducing by $p^a$ and taking two copies now proves (3) as an abelian quotient of (2). This conclusion does not require that the actual $p$-adic logarithm functional be primitive.

## The angular commutator on the actual class field

The only common subextension of $L/K$ and $F/K$ is $K$, since $s$ is totally ramified in the angle and unramified in the division field. Hence $\operatorname{Gal}(M/F)$ is cyclic generated by $\sigma$, acting trivially on $A[n]$. For a lift $\tau\in G$ of $\sigma$, the action by conjugation on $V$ is induced by the cyclic permutation of the angular coordinates. Write $\mathcal J$ for postcomposition on the Hom group by $J$ and $z$ for precomposition by real rotation on $B^{(p)}$. With a consistent orientation this gives
$$
 (\mathcal J-z)\tau=\mathcal J+z\quad\text{on }V .
$$
Indeed the relation follows by evaluating $z=J(\sigma-1)/(\sigma+1)$ in the marked coordinate of the full equivariant cocycle. Reversing the permutation orientation replaces $\tau$ by its inverse and preserves all the subgroups below. The commuting $\mathcal J-z$ is invertible as $z$ is nilpotent modulo $p^a$ and $\mathcal J$ is a unit. Consequently $(\tau-1)^jV=z^j V$. The commutator subgroup of an extension of a cyclic group by an abelian normal subgroup is exactly $(\tau-1)V$, regardless of the power $\tau^n$ of a chosen lift. Iteration proves the equality in (4).

The group $(B^{(p)})^\vee$ admits a rotation-linear quotient onto $\mathcal D/p^a\mathcal D$. Choose an integral lift of $y_p$. On every unramified DVR factor the two finite coordinates of this lift are annihilated by a primitive row of length two: divide by their common uniformizer power and take the perpendicular row, or take any primitive row if both coordinates vanish. These rows combine to a surjection $\mathcal D^2\to\mathcal D$ killing the lifted vector. Set the entire free component to zero. The resulting map commutes with $Z$, so kills its full rotation span and descends to the asserted quotient. Taking two copies, multiplication by $z^j$ on this quotient has elementary length $\max(a-je,0)$ on each of the $2\ell_e$ coordinates. This proves (4). Lastly $N\cap F^{\rm ab}=N^{[G,G]}$, since $N/F$ is finite Galois; the entire first commutator survives in the stated base change. Higher commutators in (4) measure the finite original symplectic pairs. The free original directions enter (3), where an upper bound for the same actual class-field quotients uniform across infinitely many study primes would still be needed to control the original divisible corank.
