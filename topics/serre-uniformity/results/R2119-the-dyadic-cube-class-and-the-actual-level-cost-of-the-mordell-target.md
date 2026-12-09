# Scope correction: the dyadic cube class and the actual level cost of the Mordell target

This note corrects the original-input scope of the recent toric-period, ring-class-packet and Gaussian examples. Their general identities and conditional estimates are not replaced. The checks below must be made before counting any of their specializations as a new exclusion of original exceptional curves.

Let $p>37$, $p\equiv1\pmod6$, be an actual nonsplit-Cartan-normalizer prime of a non-CM elliptic curve $E/\mathbf Q$. For a rational Weierstrass discriminant $\Delta_E$ put
$$
                 b=-1728\Delta_E,\qquad B:y^2=x^3+b.
$$
A change of the rational model changes $b$ by a rational twelfth power and has no effect on the statements below. Let $s\in\mathbf Q^\times$ and put $B^{(s)}=E_{b'}$, where $b'=bs^3$. This permits the coefficient-prime twist $s=p^*$ as well as other rational quadratic twists.

**Conclusions.**

1. One has $3\mid v_2(b')$. If $E_{b'}$ is isogenous over a quadratic field $K$ to $E_c:y^2=x^3+c$, with $c\in\mathbf Q^\times$, then $3\mid v_2(c)$. Thus none of the targets $A_{16m^3}$, for any nonzero rational $m$, can occur in the stated original-input isogeny, with or without the $p^*$-twist.
2. More generally, such a quadratic-field isogeny preserves every rational prime valuation of the Mordell coefficient modulo three. For a fixed noncube coefficient $c$, any prime $q$ with $3\nmid v_q(c)$ is an actual pole when $q\ne p$, and then $q\ge2p-1$. If the target is good at $p$, the case $q=p$ is impossible too. Thus the fixed-noncube-target range already has an effective bound from the original poles.
3. Let $A/\mathbf Q$ be any rational target, not necessarily presented with $j=0$, which is $K$-isogenous to $B^{(s)}$, and suppose $A$ is good at $p$. Give its definite quaternionic transfer an open compact level $U$ as in the packet theorem: $U$ contains the finite integral scalar units, has full unit reduced-norm image, is maximal at $p$, and has a nonzero transfer vector. If $b\notin\mathbf Q^{\times3}$, the inverse minimum probability mass satisfies
$$
                 b_X\ \ge\ \frac{q-1}{12}\ \ge\ \frac{p-1}{6}
                 \quad\hbox{for some actual pole }q.                 \tag{1}
$$
Consequently $p>4b_X^2$ cannot hold for any of these original inputs. Refining the level, including the ramified-class aggregation, only increases this obstruction. The same observation prevents the stronger pairwise-Gram size hypothesis from applying on this noncube branch.

4. If $b$ is a cube, $K\ne M$, and the integral conductor-one vertex of the packet theorem exists, its definite quaternion algebra must ramify at $2$ and infinity only, with $2$ ramified in $K$. The genus-aggregation requirement that the target be good at every ramified prime of $K$ is therefore incompatible with a cube target. For the class-number-one construction only $K=\mathbf Q(i),\mathbf Q(\sqrt{-2})$ remain. For $s=1$ or $p^*$, respectively put $\nu=0,1$. The previously proved original discriminant lower bound then gives $b_X\gg p^{12/5+\eta-\nu}$, with an absolute $\eta>0$ and a possibly ineffective constant. Consequently the size condition $p>4b_X^2$ has bounded $p$ in this entire cube range as well.
5. Without a class-group hypothesis, every fixed $K$ still has bounded $p$ in that small-mass range. On the branch $k_2=\mathbf Q(\sqrt{\Delta_E})\ne K$, the more precise necessary inequality is $b_X\operatorname{rad}(D_K)\gg p^{12/5+\eta-\nu}$. This allows $D_K$ to grow and supplies no absolute exclusion of varying fields.

These conclusions delimit this spectral method. They do not exclude an original curve which fails its size hypothesis, nor do they close the general rational-cube branch or Serre uniformity. The general integer-period and rank-zero consequences remain available under their own actual hypotheses.

## 1. The original dyadic inertia

Suppose first that $E$ were potentially multiplicative at a prime $q\ne p$. Its representation, after a scalar quadratic twist, is a Tate representation, with a preserved $\mathbf F_p$-line and Frobenius eigenvalue ratio $q\bmod p$. A nonsplit Cartan element preserving such a line is scalar. An element of the normalizer outside the Cartan has projective order two; if it preserves the line, its eigenvalue ratio is $-1$. Thus
$$
                              q\equiv1\ \hbox{or}\ -1\pmod p.         \tag{2}
$$
In particular $q=2,3$ cannot be poles for $p>37$. For any rational prime satisfying (2), primality and parity give $q\ge2p-1$.

At any $q\ne p$ where $E$ is potentially good, let $e$ be the size of its finite inertia image on $T_pE$. The reduction kernel $1+pM_2(\mathbf Z_p)$ is torsion free for odd $p$, so this finite image injects into the residual image. Its determinant is trivial, since the $p$-adic cyclotomic character is unramified at $q$. The determinant-one subgroup of the nonsplit normalizer has order $2(p+1)$: on the Cartan the determinant is the surjective norm from $\mathbf F_{p^2}^\times$. Since $p\equiv1\pmod3$, this order is prime to three. Hence $3\nmid e$.

Over the maximal unramified local base, the extension cutting out this inertia image has ramification index $e$ and gives good reduction by Néron–Ogg–Shafarevich. A change to a good model gives
$$
                               12\mid e\,v_q(\Delta_E).
$$
Therefore $3\mid v_q(\Delta_E)$. This also holds for any rational model, whose discriminant valuation differs by a multiple of twelve. As $-1728=(-12)^3$, it follows that $3\mid v_q(b')$ at every such place. Applying this at 2 proves the first assertion before the isogeny descent. These are the original local pole and finite-inertia restrictions, not newly assumed conditions on auxiliary primes; the dyadic divisibility was already proved in [R15, §5](R15-ramification-splitting-and-cube-numerator.md). Compare also [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) and [R2118](R2118-full-depth-inertia-and-principal-ideals.md). This local input is reused here, not counted as a new lemma.

## 2. A quadratic isogeny field preserves the cube class

Let $M=\mathbf Q(\sqrt{-3})$, $L=KM$, and suppose that $E_{b'}$ and $E_c$ are $K$-isogenous. Reverse an isogeny by its dual if necessary. Choose $u$ with $u^6=c/b'$ and let
$$
                    \iota_u(x,y)=(u^2x,u^3y):E_{b'}\longrightarrow E_c.
$$
For a nonzero $K$-isogeny $\phi$ write $\phi=\iota_u\circ\alpha$. Here
$\alpha\in\operatorname{End}_{\overline{\mathbf Q}}(E_{b'})=\mathbf Z[\zeta_3]$ is a nonzero endomorphism. All these endomorphisms are defined over $M$, since a generator acts by $(x,y)\mapsto(\zeta_3 x,y)$. Every $\sigma\in G_L$ fixes both $\phi$ and $\alpha$. The surjectivity of $\alpha$ then gives $\sigma\iota_u=\iota_u$. Equality of the multipliers $u^2,u^3$ implies $\sigma u=u$. Thus
$$
                                    c/b'\in L^{\times6}.              \tag{3}
$$
The field $L$ has degree at most four and all its ramification indices are powers of two. At a place over a rational prime $q$, (3) gives
$$
                    6\mid e_q\bigl(v_q(c)-v_q(b')\bigr).
$$
Since $3\nmid e_q$, these two valuations are congruent modulo three. At 2 one even has $e_q\le2$, because $M/\mathbf Q$ is unramified there, although this sharper fact is unnecessary.

In particular $v_2(16m^3)=4+3v_2(m)$ is impossible. This proves the exclusion for every rational $m$, for every quadratic $K$, and for every rational quadratic twist of the original $B$.

For a fixed noncube $c$, choose a prime $q$ with $3\nmid v_q(c)$. Equation (3) and §1 show that, if $q\ne p$, it is a pole of the original $E$, so $p\le(q+1)/2$. Without any good-reduction hypothesis this leaves only the extra single possibility $p=q$. The next section removes that possibility whenever the target is good at $p$, as required in the packet theorem.

## 3. The projective cubic inertia cannot be transferred to a small level

Assume $b'\notin\mathbf Q^{\times3}$ and choose $q$ with $3\nmid v_q(b')$. If $q=p$, then $q\ge5$. Over the maximal unramified extension of $\mathbf Q_q$, the units have sixth roots, and adjoining a sixth root of $b'$ identifies $E_{b'}$ with $E_1:y^2=x^3+1$, which has good reduction at $q$. Its tame inertia acts through the automorphism of order
$$
                             6/\gcd(6,v_q(b')).
$$
Modulo the scalar automorphisms $\{\pm1\}$ this action has order three. Equivalently a nontrivial cubic automorphism has conjugate eigenvalues $\zeta_3,\zeta_3^{-1}$ on any prime-to-$q$ Tate module. An inertia subgroup of index at most two still has this projective order-three image. Hence a $K$-isogeny transfers nontrivial projective inertia to $A$. This contradicts good reduction of $A$ at $p$ if $q=p$.

We therefore have $q\ne p$. Section 1 now shows that $q$ is a genuine pole, with $q\ge2p-1\ge79$. The same tame calculation shows that the projective inertia of $A$ at this $q$ contains an element of order three. This proof applies to an arbitrary rational $K$-isogenous target $A$; it does not assume $j(A)=0$.

Let $\mathcal B$ be the definite quaternion algebra of the transfer and let $D_{\mathcal B}$ be its reduced discriminant. Choose a product $U_{\max}$ of local maximal-order unit groups containing $U$. At a split place a compact group preserves a lattice: sum the finite orbit of any lattice. At a division place its valuation is zero and it lies in the units of the unique maximal order. The choices are the usual maximal units almost everywhere. The class set is
$$
                       X=\mathcal B^\times(\mathbf Q)\backslash
                             \mathcal B^\times(\mathbf A_f)/U.
$$
Quotienting by the center gives the same class set, because
$\mathbf A_f^\times=\mathbf Q^\times\widehat{\mathbf Z}^{\,\times}$
and $\widehat{\mathbf Z}^{\,\times}\subset U$. Put
$$
 w_x=\#\bigl(\mathcal B^\times(\mathbf Q)\cap xUx^{-1}\bigr)/2,
 \qquad {\mathfrak M}(U)=\sum_{x\in X}\frac1{w_x}.
$$
The finite stabilizers contain $\{\pm1\}$, so $w_x\ge1$ is an integer. The probability measure used in the packet theorem is
$\mu(x)=1/(w_x{\mathfrak M}(U))$. The maximal-order Eichler mass formula and orbit–stabilizer on the finite fibers of the level map give
$$
 {\mathfrak M}(U)
   =[U_{\max}:U]\frac1{12}\prod_{v\mid D_{\mathcal B}}(v-1),
 \qquad b_X=\frac1{\min_x\mu(x)}
            =(\max_xw_x){\mathfrak M}(U)\ge{\mathfrak M}(U).            \tag{4}
$$
The maximal-order normalization is exactly [Voight, *Quaternion Algebras* (2021), Theorem 25.1.1](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_25), with units modulo $\{\pm1\}$, not units themselves. The fiber argument in (4) does not require $U$ to be a product of local subgroups.

If $q\mid D_{\mathcal B}$, formula (4) immediately gives $b_X\ge(q-1)/12$. Suppose instead that $\mathcal B$ is split at $q$, and identify $U_{\max,q}$ with $G=\mathrm{GL}_2(\mathbf Z_q)$. Put $H=U\cap G$, using the copy of $G$ whose other components are the identity. Then
$$
                          [G:H]\le[U_{\max}:U].
$$
A nonzero global $U$-fixed transfer vector gives a nonzero $H$-fixed vector in the local representation $\pi_q$: averaging over $H$ acts only on that local factor.

If $j=[G:H]<q$, the action of either elementary upper or lower unipotent group $(\mathbf Z_q,+)$ on the $j$ cosets is trivial. Indeed its image is a finite $q$-group in a symmetric group of order $j!$, which is prime to $q$. These elementary groups generate $\mathrm{SL}_2(\mathbf Z_q)$ by row operations. Consequently
$$
                              \pi_q^{\mathrm{SL}_2(\mathbf Z_q)}
                                      \ne0.
$$
The finite-dimensional $G$-span of a smooth vector in this subspace decomposes into characters of
$G/\mathrm{SL}_2(\mathbf Z_q)=\mathbf Z_q^\times$.
Since the central character of $\pi_q$ is trivial, an occurring determinant character $\xi$ satisfies $\xi(z)^2=1$ on $\mathbf Z_q^\times$. Extend it to a quadratic character of $\mathbf Q_q^\times$ by assigning the uniformizer the value 1. Twisting through its determinant gives a spherical representation. This is the local component of a quadratic twist of $A$; a rational quadratic twist can realize the specified local squareclass. Equality of the modular level and the elliptic conductor would make that twist good at $q$. But a quadratic twist does not change projective inertia, which contains the element of order three just proved. This is a contradiction. Thus $[G:H]\ge q$, and (4) gives $b_X\ge q/12$ in the split case.

Combining the two cases proves (1). Since $(p-1)^2/9>p$ for $p>37$, it follows that $4b_X^2>p$. No choice of test vector or further level refinement reverses this inequality.

## 4. Corrections to the recorded applications and the exact remaining range

The general integer toric-period divisibility formula and the translation of characters by the actual coefficient-prime quadratic twist remain valid. An independently proved rank-zero target still gives a missing original quadratic component. The Gaussian finite-flat comparison, its sharp contact precision, and its conditional second-layer theorem also remain valid.

The independent level-27 calculation for $A_{16}$, its quadratic-twist transfer vectors, and the positive-rank construction for some $A_{16m^3}$ are statements about those CM curves and their automorphic forms. They do not provide original exceptional inputs. The claimed specializations in the following three pages are corrected together with this note:

- [Integer toric periods and the coefficient-prime twist](R2119-a-missing-quadratic-rotation-and-an-integer-toric-period-divisor-at-the-coefficient-prime-twist.md), especially its former explicit $A_{16}$ application.
- [Nonconstant ring-class packets](R2119-a-nonconstant-ring-class-packet-and-an-exclusion-at-bounded-prime-index.md), including the explicit level bounds and their genus-kernel variants.
- [Sharp Gaussian contacts](R2119-sharp-gaussian-contacts-and-the-missing-quadratic-depth-two-obstruction.md), where the $A_{16}$ example does not instantiate the general rank-zero hypothesis.

For a noncube original $b$, (1) also makes the one-step positivity condition empty even for genuinely moving targets. Thus neither its fixed-target upper bound nor its moving-level version adds an original exclusion in that range. The conditional packet and linear-algebra results retain their mathematical content, but their applicability must not be counted without this check.

For cube $b$, equivalently rational-cube $J=c_4^3/\Delta_E$, this mass argument supplies no contradiction. The existing [rational-cube gap and four fixed CM comparisons](R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md) must be used with its stated hypotheses; in particular its discriminant parameter can grow. No result restricted to $K=M$ is extended here to another rotation field. Any remaining cube-target packet application must separately satisfy the actual local toric conditions, its level cost, and the previous cube exclusions. Sections 5–6 finish these checks for the stated conductor-one constructions and twists. The original general Serre uniformity problem remains open in the precise ranges recorded in open.md and GAPS.md.

## 5. Cube targets: the toric places and the small-mass test

Retain the original hypotheses of this note. Set $k_2=\mathbf Q(\sqrt{\Delta_E})=\mathbf Q(\sqrt{J-1728})$, with $D_2=|\operatorname{disc}k_2|$. Suppose now that $b=r^3$ is a rational cube and $K\ne M=\mathbf Q(\sqrt{-3})$. Here $J$ is a rational cube as well, since $J=c_4^3/\Delta_E$ and $-1728=(-12)^3$. We consider precisely the conductor-one base vertex and the full-packet or ramified-class aggregation hypotheses of the [one-step theorem](R2119-a-nonconstant-ring-class-packet-and-an-exclusion-at-bounded-prime-index.md). For clarity the class-number-one alternative below only uses that $h_K=1$ and that an integral conductor-one base vertex exists. In the aggregation alternative we use the stated condition that $A$ has good reduction at every ramified prime of $K$. A vertex at a chosen order of higher conductor need not give these local unit stabilizers.

* For any such integral base vertex supporting the transfer, a finite ramification place of its definite quaternion algebra must ramify in $K$ and must divide $6$. In the present original congruence class 3 is unramified in $K$. Thus the algebra must ramify at 2 and at infinity only, and $2$ must ramify in $K$. The aggregation alternative with $A$ good at the ramified primes is impossible for cube targets.
* In the class-number-one alternative there remain only $K=\mathbf Q(i),\mathbf Q(\sqrt{-2})$. For $s=1$ or $s=p^*=(-1)^{(p-1)/2}p$, let $\nu=0$ or $1$, respectively. Every admissible integral level in these two fields satisfies, for absolute constants and the $\eta>0$ of R1325,

$$
                    D_2\ll p^\nu b_X,\qquad
                    b_X\gg p^{12/5+\eta-\nu}.                       \tag{6}

$$
The constant in the second bound can be ineffective. These bounds apply to all denominators and every level satisfying the stated conditions, including nonproduct levels. Thus the hypothesis $p>4b_X^2$ of the one-step size estimate, as well as the stronger pairwise-translate size hypothesis, leaves at most a bounded set of coefficient primes in this cube alternative. This does not give a numerical cutoff for that last set.

**The rational isogeny class.** Write $A_1:y^2=x^3+1$. Then $B=A_1^{(r)}$. Since $K\ne M$, $\operatorname{End}_K(B^{(s)})=\mathbf Z$. Composition with the dual of a chosen $K$-isogeny embeds $\operatorname{Hom}_K(B^{(s)},A)$ as a nonzero subgroup of this ring. Its integral generator transforms under $G_{\mathbf Q}$ through a sign trivial on $G_K$. Twisting the source by that sign gives a rational isogeny. Thus $A$ is $\mathbf Q$-isogenous to $A_1^{(w)}$, where

$$
       [w]=[rs]\quad\hbox{or}\quad [rs\,\operatorname{disc}K]
                        \quad\text{in }\mathbf Q^\times/\mathbf Q^{\times2}.     \tag{7}

$$
One may take any squarefree integer representative for $w$. This is valid also when the rational model of $A$ has a nonmaximal CM order.

**The conductor parity.** Every quadratic twist of $A_1$ has even conductor exponent at every rational prime. Away from 2 and 3 the original curve has good reduction. An unramified twist stays good, and a ramified quadratic twist at such a prime has conductor exponent two. At 3 take $t^4=3$, $x=-1+t^2X,\ y=t^3Y$. The integral good model is

$$
                  Y^2=X^3-t^2X^2+X.

$$
Over the maximal unramified base the generator $t\mapsto it$ acts with order four on the special fiber, and its square acts by $[-1]$. Thus the inertia eigenvalues on a prime-to-3 Tate module are the two primitive fourth roots. Every quadratic twist at 3 is tame on inertia and retains these two eigenvalues as a multiset. The conductor exponent is two. At 2 take $t^3=2,\ x=t^2X,\ y=1+2Y$. The integral good model $Y^2+Y=X^3$ has tame inertia of order three, acting without invariants. On the wild group a quadratic twist now acts as two copies of its scalar character $\xi$. The conductor exponent is $2+2\operatorname{Sw}(\xi)$, also even: the odd-order part of tame inertia still acts without invariants. Good reduction and the conductor exponents are preserved by rational isogenies.

**Which quaternion algebra can supply the vector?** Conjugate the local embeddings to the chosen base vertex. Its level contains the individually embedded unit group $\mathcal O_{K,q}^\times$ at every $q$, with identity in all other slots. Consequently a nonzero globally fixed transfer vector gives a nonzero local unit-invariant vector. If $q$ splits in $K$, the product algebra $K_q$ cannot embed in a division quaternion algebra. If $q$ is inert, a rational uniformizer generates $K_q^\times/\mathcal O_{K,q}^\times$. Since the central character is trivial, unit invariance now gives invariance under all of $K_q^\times$.

For this last case the local toric dichotomy for the trivial torus character selects the split algebra. Indeed let $\eta_q$ be the unramified quadratic character of $\mathbf Q_q^\times$, and use an additive character of conductor zero. The normalized local root number of the induced pair for base change is

$$
       W(\pi_q)W(\pi_q\otimes\eta_q)=(-1)^{a(\pi_q)}=1 .

$$
Here the unramified quadratic twist multiplies the epsilon factor by $\eta_q(q)^{a(\pi_q)}$, and $W(\pi_q)^2=1$. In the toric dichotomy the remaining factor is $\eta_q(-1)=1$. Thus, if a division transfer exists, its restriction to $K_q^\times$ does not contain the trivial representation. The fixed-vector statement follows by duality or by averaging over the torus modulo center. This includes $q=2$ with unramified $K_q$. [H. Saito, *On Tunnell's formula for characters of* $\mathrm{GL}(2)$, Compositio Math. 85 (1993), 99–108](https://www.numdam.org/item/CM_1993__85_1_99_0/).

At $q\ge5$ the representation of $A$ is a character twist of the spherical representation of the good curve $A_1$. Such a twist has zero monodromy and reducible Weil parameter; it is a principal series and has no Jacquet–Langlands transfer to division. The same observation applies at any prime where $A$ itself is good. These facts leave only primes dividing $6$ and ramified in $K$ as possible finite division places. The [original ramification theorem, (1.1)](R15-ramification-splitting-and-cube-numerator.md) excludes ramification at 3 when $p\equiv1\bmod3$. Since the quaternion algebra ramifies at infinity, it has at least one finite ramification place. The first assertion follows, including the obstruction if $A$ is good at all primes ramified in $K$. Among the nine imaginary quadratic fields of class number one, only $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-2})$ ramify at 2.

**The simultaneous level indices.** Thus take either of these two fields. Put $R=\prod_{q\ge5,\ q\mid w}q$ for the squarefree representative in (7). For every $q\mid R$ the quaternion algebra is split, $K_q$ is split or unramified quadratic, and $A$ has genuinely bad reduction there. With an actual compact level $U$ contained in maximal units $U_{\max}$, let $G_q=\mathrm{GL}_2(\mathbf Z_q)$ denote the factor at $q$. Let $P_q$ be the projection of $U$ to $G_q$ and $H_q=U\cap G_q$, where the latter group is embedded in the adelic product with all other coordinates equal to one. The conductor-one unit condition gives $\mathcal O_{K,q}^\times\subset H_q$; its determinant is all of $\mathbf Z_q^\times$. We prove that already $[G_q:P_q]\ge q$.

If $[G_q:P_q]<q$, the permutation action on its cosets kills each unipotent upper and lower root group, since those are pro-$q$. They generate $\mathrm{SL}_2(\mathbf Z_q)$ by elementary elimination. Full determinant then gives $P_q=G_q$, so $H_q$ is normal in $G_q$. In the split case a basis of the maximal lattice adapted to the unit torus exhibits $\operatorname{diag}(a,a^{-1})$ in $H_q$ for all $a\in\mathbf Z_q^\times$. In the field case choose a nonsquare unit $d$ with $K_q=\mathbf Q_q(\sqrt d)$. A lattice stable under $\mathcal O_{K,q}^\times$ is stable under $\mathcal O_{K,q}$ (a nonunit is a difference of two units), hence is a fractional ideal in this unramified field. In the natural basis for this fractional ideal multiplication by $\sqrt d$ has matrix $\left(\begin{smallmatrix}0&d\\1&0\end{smallmatrix}\right)$. Its commutator with $\operatorname{diag}(a,1)$, in the appropriate order, yields $\operatorname{diag}(a,a^{-1})$ in the normal subgroup $H_q$. For the split case the stable lattice splits into its two lines because the torus contains a matrix whose two eigenvalues differ by a unit.

Choose $a$ with $a^2-1$ a unit, possible for $q\ge5$. Commuting the diagonal with all upper and lower elementary unipotents puts the two full root groups in $H_q$. Therefore $H_q=G_q$, by its full determinant. This would make the local representation of $A$ spherical at $q$, contradicting its conductor exponent two. Thus $[G_q:P_q]\ge q$, as asserted. The projection of $U$ lies in the product of these $P_q$. From the maximal-order mass formula and level index of the preceding sections it now follows that

$$
                   12b_X\ \ge [U_{\max}:U]\ \ge
                         \prod_{q\mid R}[G_q:P_q]\ \ge R .           \tag{8}

$$
The indices that multiply in (8) are the indices of **projections**. Bounds for a collection of single-slot intersection indices alone would not give (8).

**The original two-division sign.** From $b=r^3=-1728\Delta_E$ one has $[\Delta_E]=[-3r]$ modulo squares. In the two fields now at issue $\operatorname{disc}K$ has no odd prime factors. By (7), for $s=1$ or $p^*$, every odd prime other than 3 in $\operatorname{disc} k_2$ must divide $R$, with the sole possible extra prime $p$ when $s=p^*$. A fundamental quadratic discriminant has $2$-part at most eight. Consequently $D_2\le24p^\nu R$. Equivalently we may use $k_2=\mathbf Q(\sqrt{J-1728})$, since $J-1728=c_6^2/\Delta_E$ and $J\ne1728$.

For non-CM rational-cube $J$, [R1325, §6](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) excludes $k_2=\mathbf Q$ and $\mathbf Q(i)$. [R1327, §2](R1327-original-fixed-two-division-sign-and-cube-class-genus-two.md) excludes $k_2=\mathbf Q(\sqrt{-2})$, treating both integral and nonintegral $J$. Thus $k_2\ne K$ for both possible $K$. The first assertion of R1325 applies to all $J$ at $p\equiv1\bmod3$, and gives $D_2\gg p^{12/5+\eta}$ for an absolute $\eta>0$. Its implicit constant can be ineffective. Combining this old discriminant bound with (8) proves (6). The exponents $12/5+\eta$ and $7/5+\eta$ both exceed $1/2$, so neither permits an unbounded sequence satisfying the packet mass threshold.

Together with the noncube calculation, this accounts for the indicated original small-mass ranges of the class-number-one and genus-aggregation packet constructions, for the two twists specified in (6). The finite Hecke and toric inequalities can still be used as statements about independently provided automorphic data. The [general rational-cube result](R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md) retains its discriminant parameter and its four exceptional comparisons. This scope check imposes no small-mass assumption on the full original uniformity problem.

## 6. Fixed rotation fields without class-group hypotheses

The same local argument gives a scope check before attempting to identify an orbit of an arbitrary class group with an original rotation quotient. Suppose only that $p>37,\ p\equiv1\bmod3$, $J$ is a rational cube and the $K$-isogenous target of $B^{(s)}$ has such a definite conductor-one vector. Here $K\ne M$ and $s=1$ or $p^*$, with $\nu=0,1$ as above. Write $D_K=|\operatorname{disc}K|$ and

$$
 R'=\prod_{\substack{q\ge5,\ q\mid w\\q\nmid D_K}}q.

$$
Every prime in this product satisfies exactly the unramified-torus and bad-quadratic-twist hypotheses used in the proof of (8). Hence $R'\le12b_X$ even for nonproduct levels. Equations (7) and $[\Delta_E]=[-3r]$ give

$$
 D_2\le24p^\nu R'\operatorname{rad}(D_K).

$$
Indeed an odd prime other than $3,p$ dividing $D_2$ either divides $D_K$ or divides $w$; if $s=1$ there is no separate factor at $p$. Consequently when $k_2\ne K$, the first bound of R1325 gives

$$
 b_X\operatorname{rad}(D_K)\gg p^{12/5+\eta-\nu}.

$$
In particular $p>4b_X^2$ on this unequal-field branch would require $\operatorname{rad}(D_K)\gg p^{19/10+\eta-\nu}$. If $k_2=K$, the [rational-cube gap](R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md) bounds the full product of attained levels by a polynomial in $2+D_2$, except for its four alternatives with two-division sign $\mathbf Q(\sqrt{-d})$, $d=19,43,67,163$. Those four fields are unramified at 2, whereas the definite conductor-one vector forces $2$ to ramify in $K$. Thus $k_2=K$ gives a bound depending only on $K$. For each fixed rotation field the original small-mass range therefore has bounded $p$, irrespective of the class number. This argument neither constructs a toric vector nor proves a bound independent of the varying field on either branch.
