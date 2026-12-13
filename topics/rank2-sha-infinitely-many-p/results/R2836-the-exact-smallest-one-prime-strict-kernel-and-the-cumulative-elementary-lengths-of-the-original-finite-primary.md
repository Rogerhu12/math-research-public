# R2836 — The exact smallest one-prime strict kernel and the cumulative elementary lengths of the original finite primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-smallest-one-prime-strict-kernel-and-the-cumulative-elementary-lengths-of-the-original-finite-primary.md)。以下保留全部证明正文。

# The exact smallest one-prime strict kernel and the cumulative elementary lengths of the original finite primary

Let $A:y^2=x^3+225$, $K=\mathbf Q(J)$, $J=\sqrt{-3}$, and fix any sufficiently large prime $p$. Write $D=\Sha(A/\mathbf Q)[p^\infty]$ and set
$$
 c=2+\operatorname{corank}_{\mathbf Z_p}D,\qquad
 d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q).
$$
List the positive elementary exponents of the finite reduced Cassels–Tate group $D/D_{\rm div}$, **counting each symplectic pair once**, in increasing order with repetitions:
$$
 \alpha_1\le\cdots\le\alpha_f,\qquad S_i=\sum_{j=1}^i\alpha_j,\qquad d=c+2f .
$$
The list can be empty. Fix any depth $a\ge1$. Use a conductor $s$ realizing the [refined flag prescription](../notes/2026-12-12-two-actual-heegner-point-quotients-and-the-exact-asymptotic-index-of-their-equivariant-images-in-the-finite-auxiliary-group.md) at that depth. Let $L/K$ be its cyclic coordinate of degree $p^a$, $k$ a reflection field, $H=\ker(N:\operatorname{Res}_{k/\mathbf Q}A\to A)$, $B_a=\operatorname{Sel}_{p^a}(H/\mathbf Q)=\Sha(H/\mathbf Q)[p^\infty]$ and $C_a=B_a^\vee$. For good rational primes $r$ splitting in $M=K(A[p^a])L$ write
$$
 K(r)=\ker\bigl(B_a\longrightarrow H^1(\mathbf Q_r,H[p^a])\bigr),
$$
using the unique finite Kummer lift. All statements below concern one rational probe $r$ at a time.

**Theorem.** The minimum possible isomorphism type of $K(r)$ under abstract subgroup embedding is
$$
 T_a=(\mathbf Z/p^a)^{c-2}\ \oplus\
             \bigoplus_{i=1}^f(\mathbf Z/p^{\min(a,S_i)})^2.             \tag{1}
$$
Every $K(r)$ contains a subgroup isomorphic to (1). Equality in type holds on a positive conditional density of actual rational primes in the specified splitting set, at least
$$
        \big((1-p^{-1})(1-p^{-2})\big)^{1+f}.                           \tag{2}
$$
One can use the same $s$ and $r$ at any prescribed finite set of sufficiently large study primes and depths. In particular
$$
 \min_r\log_p\#K(r)=a(c-2)+2\sum_{i=1}^f\min(a,S_i).                   \tag{3}
$$
Once $a\ge S_f$ the constant term is $2\sum_{j=1}^f(f-j+1)\alpha_j$. There is no lower cutoff on $a$ in (1)–(3).

## The refined rotation over the rational coefficient ring

Put $O=\mathbf Z_p$. The [integral rotation calculation](../notes/2026-12-12-integral-slope-summands-for-the-true-rotation-on-full-tame-selmer-groups-and-finite-norm-kernel-groups.md) realizes the real order $\mathcal R=O[z]/(z\nu_a)$ for $z=J(\sigma-1)/(\sigma+1)$ and $\nu_a(0)=p^a$. It identifies $C_a$ with $W/p^aW$ for a free $O$-module $W$ of rank $d$ carrying an endomorphism $Z$ representing $z$. We record why one may take the *refined alternating* lift over $O$ itself. The point matters at inert $p$, as we will choose rational pairs of functionals.

Let $[\,\mathcal R^d\xrightarrow{M}\mathcal R^d\,]$ be the minimal real compact complex. The product polarization of the restriction gives a perfect alternating scalar Tate pairing. Its adjoint on the coefficient ring fixes $z$: the adjoint of $\sigma$ is $\sigma^{-1}$ and the adjoint of $J$ is $-J$. Thus the pairing is balanced over $\mathcal R$. This ring is finite free Frobenius over $O$: scale its defining polynomial to be monic and take the coefficient of the term of degree $p^a-1$ in the standard representative. Multiplication followed by this functional identifies the ring with its $O$-dual (the pairing matrix in opposite power bases has unit diagonal and is triangular). By adjunction the scalar Tate pairing is a perfect $\mathcal R(1)$-valued alternating pairing. The Tate lattice is free of rank two over $\mathcal R$, as is seen after the faithfully flat unramified CM coefficient extension from the two regular lines. The alternating assertion follows by pairing against every scalar of $\mathcal R$ and using balance and $2\in O^\times$.

The usual compact Poitou–Tate equivalence with the shifted $\mathcal R$-dual follows as in [the alternating presentation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md). In detail, apply scalar duality using the Frobenius functional above; a finite local condition and its orthogonal are $\mathcal R$-stable, so their scalar annihilator is also their coefficient-valued annihilator. Reduction of the coefficient pairing gives a perfect residual pairing. The real residual Tate lattice is $A[p]$, with alternating pairing proportional to its Weil pairing since its dimension is two. The induced paired first connecting map is therefore the actual rational paired tangent up to a nonzero scalar: the finite local conditions and the connecting maps are the rational ones under real coefficient projection, or one may check their comparison after CM scalar extension as in the cited presentation. In particular it is alternating and invertible by the prescription at $s$.

Write the two components of the duality equivalence as $F_2M=M^tF_1$, absorbing the differential sign into one component. They are invertible by minimality. For $M_1$ the first residual $z$-coefficient, $\bar F_2M_1$ is the paired tangent. Transposing the displayed equation to first order gives
$$
                 (\bar F_2-\bar F_1^t)M_1=2\bar F_2M_1 .
$$
Thus $F_2-F_1^t$ is invertible over $\mathcal R$ and
$$
       (F_2-F_1^t)M=F_2M-M^tF_2^t
$$
is an alternating real presentation. Lift its upper entries to $O[[z]]$ with their exact augmentation, set the diagonal to zero and complete by skew symmetry. This is a formal lift of the presentation. Its cokernel is $W$ as in the integral rotation calculation.

Here is the resulting real form of the refined decomposition. Write $\ell_e=\#\{i:\alpha_i=e\}$. There are finite unramified étale algebras $\mathcal D_e$ over $O$, of total degrees $\ell_e$, and units $Y_e$ with separable residue and $\mathcal D_e=O[Y_e]$, such that
$$
 W=O^c\oplus\mathcal D^2,\qquad
 \mathcal D=\prod_{\ell_e>0}\mathcal D_e,\qquad
 Z|_{O^c}=0,\qquad Z|_{\mathcal D^2}=u=(p^eY_e)_e .                   \tag{4}
$$
For clarity, the determinant of the lifted alternating matrix is its squared Pfaffian, and the Pfaffian kills $W$ by the Pfaffian adjugate. The integral slope theorem splits off the zero summand and summands $W_e$ of rank $2\ell_e$ with $Z/p^e$ invertible. At slope $e$ divide the Pfaffian initial polynomial by the shorter constant planes and the longer tangent planes. On the remaining exact-length grade its polynomial, up to a unit and a nonzero scaling of its variable, is $\det(D_e+TI)$, where $D_e$ is the prescribed invertible companion matrix on the half-grade. This follows by taking the Pfaffian of the two off-diagonal blocks of the prescribed symplectic form and tangent, as in the refined flag proof; terms above the first order in $z=p^eT$ have greater valuation. Its nonzero roots are distinct. The monic slope factor of the Weierstrass Pfaffian after dividing the roots by $p^e$ consequently defines $\mathcal D_e$. On $W_e$ this factor annihilates $Z/p^e$, since all the other factors are rationally invertible there. The squared characteristic polynomial gives rank two on each unramified factor and torsion-freeness gives integral freeness over each such DVR. This proves (4). A change of formal lift or of the conductor can change the units $Y_e$. The only information about them needed in (1) is their separation at their respective slopes.

## A universal pair in the finite group

If $f=0$, use just the zero block in (4), with $\mathcal D^2$ omitted. In general set $\mathcal A=O[u]\subset\mathcal D$. Take two vectors $v_1,v_2\in W$ whose projections to $O^c$ are respectively the first two standard vectors and whose projections to $\mathcal D^2$ are its two standard columns. Any ordered pair in $W/p^aW$ is the image of this pair modulo $p^a$ under an integral endomorphism of $W$ commuting with $Z$. Indeed choose arbitrary lifts. On the zero block send the first two basis vectors to the lifted projections, and on each finite factor use the $\mathcal D_e$-linear matrix with the prescribed columns. Their direct sum works. For a uniform pair, if the two free projections are independent modulo $p$ and the two columns form a basis modulo each maximal ideal of $\mathcal D$, the endomorphism can be chosen invertible: extend the free plane to a basis and use Nakayama on the finite factors.

By [full-depth joint Frobenius realization](../notes/2026-12-12-one-rational-frobenius-realizes-both-full-depth-auxiliary-functionals-and-the-exact-slope-of-one-strict-localization-kernel.md) the two marked functionals at $r$ run uniformly over $C_a^2$. Their $O[z]$-span has annihilator exactly $K(r)$, hence its quotient in $C_a$ is $K(r)^\vee$. The successful free-projection event has probability $(1-p^{-c})(1-p^{1-c})$. For each unramified factor of residue degree $h$ the basis condition has probability $(1-p^{-h})(1-p^{-2h})$. These probabilities multiply, there are at most $f$ factors, and $c\ge2$. This proves (2) once the quotient for the standard pair is computed. The exact-type condition is independent of the marking and therefore descends to rational primes. Independence across a prescribed finite list of study characteristics follows from the same joint realization theorem.

The span associated to any pair is an abelian-group quotient of the standard span modulo $p^a$, by the commuting endomorphism above. If its elementary lengths in descending order, padded with zeroes to $d$, are $b_1,\ldots,b_d$, each $b_i$ is bounded above by the corresponding standard length. Indeed a surjection induces surjections on the successive $p^{j-1}/p^j$ quotients. In a homocyclic ambient group $(O/p^a)^d$ the quotient by such a subgroup has lengths $a-b_i$, by Smith reduction of its inverse-image lattice in $O^d$. These inequalities prove the componentwise embedding assertion for the strict kernels, once the standard quotient is known. No choices of Kummer representatives or subgroup embeddings have been made canonical.

## Integral interpolation and all the elementary lengths

In $W$ first eliminate the constant multiples of the standard pair by subtracting the coefficients of its first two free basis vectors. After that elimination the positive powers of $Z$ have free projection zero and on the two remaining finite columns generate exactly $(u\mathcal A)^2$. Thus as a module with rotation the standard quotient is
$$
       O^{c-2}\oplus(\mathcal D/u\mathcal A)^2 .
$$
Quotienting by $p^a$ gives the true quotient at depth $a$, by right exactness. On the free term the rotation is zero; on the finite terms it is multiplication by $u$.

Pass to a finite unramified extension $O'$ splitting all the finite algebras, and write the conjugate values of $u$ as $\beta_1,\ldots,\beta_f$ in the order $v_p(\beta_i)=\alpha_i$. Distinct normalized residues at fixed slope and unequal valuations at different slopes give
$$
                  v_p(\beta_i-\beta_j)=\min(\alpha_i,\alpha_j)
                         \qquad(i\ne j).
$$
The values are distinct and nonzero; thus the minimal polynomial of $u$ has degree $f$ and $u\mathcal A$ over $O'$ is spanned freely by $T,T^2,\ldots,T^f$ evaluated at these values. Make the unitriangular change of monic basis to
$$
                         T\prod_{h<j}(T-\beta_h),\qquad 1\le j\le f .
$$
Its evaluation matrix is lower triangular. In column $j$ every nonzero entry in row $i\ge j$ has valuation $\alpha_i+\sum_{h<j}\alpha_h\ge S_j$, with equality on the diagonal. Dividing that column by $p^{S_j}$ therefore leaves an integral matrix with unit determinant. The Smith exponents of $u\mathcal A\subset\mathcal D$ are exactly $S_1,\ldots,S_f$. They descend from $O'$ since unramified scalar extension preserves the valuations of determinantal ideals. This gives (1) and (3).

In particular if $F(a)$ denotes the minimum (3), with $F(0)=0$, then
$$
           F(a)-F(a-1)=c-2+2\,\#\{i:S_i\ge a\}\qquad(a\ge1).
$$
The entire sequence of one-probe minima recovers the divisible corank, each cumulative exponent and hence each original exponent by successive differences. The calculation determines the possible minima for refined conductors at every $p$; controlling their growth from above independently of the original primary for infinitely many different $p$ remains an arithmetic requirement.
