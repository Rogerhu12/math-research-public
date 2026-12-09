# Scope correction: the dyadic cube class and the actual level cost of the Mordell target

This note corrects the original-input scope of the recent toric-period, ring-class-packet and Gaussian examples. Their general identities and conditional estimates are not replaced. Two further checks are necessary before counting any of their specializations as a new exclusion of original exceptional curves.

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

The last conclusion does not exclude the original curve: it shows that the proposed spectral criterion is outside its range. If $b$ is a rational cube, then $j(E)$ is a rational cube. That remaining branch must be treated with its actual quotient field and the existing cube comparisons; it is not declared uniformly solved here.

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
Therefore $3\mid v_q(\Delta_E)$. This also holds for any rational model, whose discriminant valuation differs by a multiple of twelve. As $-1728=(-12)^3$, it follows that $3\mid v_q(b')$ at every such place. Applying this at 2 proves the first assertion before the isogeny descent. These are the original local pole and finite-inertia restrictions, not newly assumed conditions on auxiliary primes; compare [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) and [R2118](R2118-full-depth-inertia-and-principal-ideals.md).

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

For cube $b$, equivalently rational-cube $J=c_4^3/\Delta_E$, this mass argument supplies no contradiction. The existing [rational-cube gap and four fixed CM comparisons](R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md) must be used with its stated hypotheses; in particular its discriminant parameter can grow. No result restricted to $K=M$ is extended here to another rotation field. Any remaining cube-target packet application must separately satisfy the actual local toric conditions, its level cost, and the previous cube exclusions. These checks and the original general Serre uniformity problem remain open in the precise ranges recorded in open.md and GAPS.md.
