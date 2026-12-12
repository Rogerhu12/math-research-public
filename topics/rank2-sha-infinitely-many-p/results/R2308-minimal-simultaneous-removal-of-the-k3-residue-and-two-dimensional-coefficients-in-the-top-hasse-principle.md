# R2308 — Minimal simultaneous removal of the K3 residue and two-dimensional coefficients in the top Hasse principle

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-minimal-simultaneous-removal-of-the-k3-residue-and-two-dimensional-coefficients-in-the-top-hasse-principle.md)。以下保留全部证明正文。

# Minimal simultaneous removal of the K3 residue and two-dimensional coefficients in the top Hasse principle

Use the [fixed K3 double plane and its single boundary divisor](../notes/2026-12-12-every-usual-primary-class-is-the-sole-residue-of-a-degree-three-class-on-one-explicit-k3-double-plane.md). Write $X$ for the smooth resolution, $D$ for the irreducible divisor over the line at infinity, and $E=389\mathrm a1$ for its normalization. For every admissible $p$, $n=p^e$ and $\xi\in\Sha(E/\mathbf Q)[n]$, there is a class $z\in H^3(\mathbf Q(X),\mu_n^{\otimes2})$ unramified at every prime divisor other than $D$, with residue $\beta\in\operatorname{Br}(E)[n]$ corresponding to $\xi$ and normalized at $O$. This note determines the least degree of a finite cover rendering these classes everywhere unramified. It also gives an optimal constant extension with prescribed completions and examines multiplication by classes of degree one as a possible way to detect the original residue by the top Hasse principle. We retain the distinction between an unramified pullback and a pullback that is still nonzero.

## All closed point henselizations see zero

For any such $z$ and every closed point $x\in X$,
$$
      z|_{\operatorname{Frac}(\mathcal O^h_{X,x})}=0.                 \tag{1}
$$
Here the residue field is the original number field $\kappa(x)$; no strict henselization is required. All divisors other than the branches above $D$ have zero residue after henselization. At a branch above $D$, the residue comes from the Brauer group of the normalization $E$, and its specialization at every point of $E$ over $x$ is zero. In fact over each completion of $\mathbf Q$ the class $\beta$ is constant by local solubility of $\xi$, and that constant is zero by evaluation at $O$. The Brauer local–global theorem over the number field of the point implies its value is zero. The normalizations of the local branches at the ordinary node are treated individually. The henselian local ring on each smooth normalization branch has Brauer group on prime-to-characteristic torsion identified with that of its residue field. Thus the residue is zero on the corresponding henselian branch function field.

The Gersten exact sequence for étale cohomology of the henselian regular local ring now puts the unramified class in the image of $H^3(\mathcal O^h_{X,x},\mu_n^{\otimes2})$. This last group equals $H^3(\kappa(x),\mu_n^{\otimes2})=0$ by henselian invariance and odd-primary cohomological dimension. One can obtain the henselian Gersten assertion by taking the direct limit over étale neighborhoods in the equicharacteristic smooth-scheme theorem. A height-one point over the original divisor corresponds to a punctured local branch; equivalently one can use the finite normalization of the henselian curve germ, a product of henselian discrete valuation rings. This proves (1). See [J.-L. Colliot-Thélène, R. Hoobler and B. Kahn, *The Bloch–Ogus–Gabber theorem*, Sections 1 and 4](https://webusers.imj-prg.fr/~bruno.kahn/preprints/bo.pdf).

In particular after any finite extension of the function field, a divisorial valuation centered at a closed point of $X$ sees zero in its henselian fraction field. The local map from $\mathcal O_{X,x}$ to the henselian valuation ring extends through $\mathcal O_{X,x}^h$, and is generically injective: its kernel lies over the zero ideal, and the generic fiber of henselization is ind-étale of dimension zero, with the henselian local ring a domain. Thus there are no new residues from exceptional curves over closed centers. This is stronger than vanishing of the evaluations at rational points.

## The exact least degree, independently of the number of directions

Consider any finite list of the classes $z_j$, possibly at different study primes and depths. Write $m_j$ for the exact order of $\partial_D z_j$ and put $m=\operatorname{lcm}_j m_j$; the order of the zero residue is $1$. Let $F/\mathbf Q(X)$ be a finite extension such that the restrictions of all $z_j$ are unramified on a smooth proper model of $F$ relative to its number field of constants. Then
$$
                              m\mid [F:\mathbf Q(X)].                \tag{2}
$$
Indeed for each extension of the valuation at $D$, with ramification index $e_w$ and residue degree $f_w$, residue compatibility gives $e_w\operatorname{res}(\partial_D z_j)=0$. This applies also if the given model does not exhibit this valuation as a prime divisor: an unramified class on a smooth proper model is unramified for every divisorial valuation, by Gersten locally at its center. Corestriction gives $m_j\mid e_w f_w$ for every $j,w$. The divisorial discrete valuation rings here have characteristic-zero residue and are excellent, so $\sum_{w\mid D}e_w f_w=[F:\mathbf Q(X)]$. This proves (2), including the assertion for every individual branch degree.

For the converse choose once for all a rational function $u$ on $X$ with valuation one at $D$, for example the pullback of the ratio of the line at infinity to any distinct rational line on the plane, which is generically unramified over that line at infinity. The polynomial $T^m-u$ is Eisenstein at $D$. The extension
$$
                   F_m=\mathbf Q(X)(u^{1/m})
$$
has degree exactly $m$, with a single place of ramification index $m$ and unchanged residue field over $D$. Consequently each residue there is killed. All valuations with divisorial center away from $D$ remain unramified; valuations with closed centers are covered by (1). Hence each restriction is unramified on every smooth proper model. This proves sharpness of (2). The same function works for any finite list, at arbitrary powers and numbers of primes. For a given $p$ the fields $F_{p^e}$ may be taken nested, so the compatible Tate vectors of the K3 construction give compatible everywhere-unramified pullbacks to these covers. Removal of the residue by this procedure has a cost depending only on the maximum orders, even if many independent primary directions are present.

## Minimal covers that keep the geometric K3 fixed

For a single $\xi$ of exact order $m>1$ one can achieve the same degree by a number-field extension, with no ramification index at the horizontal divisor. There exist infinitely many degree-$m$ number fields $L$ such that:

- the torsor representing $\xi$ has an $L$-point, so that $z$ on $X_L$ is everywhere unramified;
- the normal closure $\widetilde L/\mathbf Q$ has group $S_m$;
- any prescribed finite set of finite places splits completely in $L$; and
- $\widetilde L$ can be made linearly disjoint from any one prescribed finite Galois extension, and from any previously chosen finite set of normal closures.

The disjointness statement in the last item concerns a finite field prescribed before choosing $L$. To prove these assertions, let $T$ be the genus-one torsor of class $\xi$. Since its period is $m$, $\operatorname{Pic}^m_T$ has a rational point. The obstruction for this rational Picard class to come from a line bundle lies in $\operatorname{Br}(\mathbf Q)$ and restricts to zero at every completion, because $T$ has local points. Thus take an actual rational line bundle $\mathcal L$ of degree $m$. Riemann–Roch gives $|\mathcal L|=\mathbf P^{m-1}_{\mathbf Q}$. Over the algebraic closure, the ordered distinct zeros of its members form the complement of the diagonals in the fiber of the sum $T^m\to\operatorname{Pic}^m_T$ above $\mathcal L$. That fiber is geometrically integral, isomorphic after choosing an origin to $E^{m-1}$. Its generically free $S_m$ permutation action makes the ordered-root cover a regular Galois $S_m$-cover of the open linear system. Enlarge the constants by the prescribed finite Galois field: regularity gives the product of the two Galois groups before specializing. Hilbert irreducibility with weak approximation gives a rational specialization with full product, so the divisor is one closed point of degree $m$ and its closure is as asserted. At each prescribed finite completion choose a divisor consisting of distinct local points. This is possible since $T(\mathbf Q_v)$ is nonempty: select $m-1$ general local points and take the final one forced by the linear equivalence class. Distinctness remains an open condition and such local divisors give a nonempty open set of completely split specializations. This proves the simultaneous local prescriptions. The case $m=1$ uses $L=\mathbf Q$.

As the normalized Brauer class over $L$ corresponds to the now trivial torsor, $\beta_L=0$. The same argument at closed centers or (1) gives unramifiedness everywhere. Ramification index one, residue degree $m$ and the lower bound (2) show that this realizes the other extreme of equality in the same degree bound.

There is a uniform disjointness fact for the actual point fields. Let $\mathcal K$ contain precisely the field generated by all torsion of $E$ and all division points of the two fixed independent rational points. For all sufficiently large $m$, the degree-$m$ field $L$ above is linearly disjoint from $\mathcal K$, even if one considers all division levels at once. To see this, over the torsion field the translation Galois group is abelian. In the torsion field the adelic open-image theorem leaves only a fixed finite list of nonabelian composition factors and groups $\operatorname{PSL}_2(\mathbf F_\ell)$: away from finitely many primes the full $\operatorname{GL}_2(\mathbf Z_\ell)$ factors occur independently, and fixed-prime congruence kernels are pro-$\ell$. No $\operatorname{PSL}_2(\mathbf F_\ell)$ for odd prime $\ell$ is $A_m$ for $m\geq8$, for instance by the elementary abelian 2-rank (at most two for $\operatorname{PSL}_2(\mathbf F_\ell)$ and at least three for $A_m$). The small remaining groups can be excluded by increasing the fixed lower threshold. Thus $A_m$ cannot occur in any finite quotient of $\operatorname{Gal}(\mathcal K/\mathbf Q)$. For $m\geq5$ the only proper nontrivial normal subgroup of $S_m$ is $A_m$. Accordingly $\widetilde L\cap\mathcal K$ is at most the sign quadratic field. It actually contains that quadratic field because the torsion field contains all roots of unity by the Weil pairing. The degree-$m$ point field itself does not contain the sign field since its point stabilizer $S_{m-1}$ contains odd permutations. Hence $L\cap\mathcal K=\mathbf Q$, which gives linear disjointness since $\mathcal K/\mathbf Q$ is Galois. This distinguishes the point field from its Galois closure.

In particular the full residual linear representation at the study prime can be preserved over the optimal point field. The geometric Néron–Severi action on $X$ factors through a fixed finite group, so its degree-one Galois cohomology contributes no large $p$-part over any $L$. As in the fixed-surface construction the residual geometric Brauer group is $\operatorname{ad}^0 E[p]$ for all sufficiently large $p$. Hence $(\operatorname{Br}(X_L)/\operatorname{Br}(L))[p^\infty]=0$ on these optimal extensions for such $p$. For a fixed smaller $m$ the same preservation of the residual image follows by including the finite $p$-division field in the Hilbert disjointness condition. These facts concern the ordinary Brauer group, while the unramified pullback of $z$ is in degree three.

## Natural cup products at the actual divisor

Write $K=\mathbf Q(E)$ for the boundary function field. For every finite extension $K'/K$ and every $s\in(K')^\times$ there is an exact vanishing
$$
             \operatorname{res}_{K'/K}(\beta)\cup(s)
                      =0\quad\text{in }H^3(K',\mu_n^{\otimes2}).    \tag{3}
$$
Indeed $K'$ is the function field of a smooth geometrically integral curve over its number field of constants. The restricted $\beta$ vanishes over its base changes to all completions of that constant field, as it comes from the normalized everywhere locally zero Brauer class on $E$. Apply the top-degree cohomological Hasse principle for a curve over a number field to the cup product. This holds for finite coefficients at every $n$ here. See [U. Jannsen, *Hasse principles for higher-dimensional fields*, Ann. of Math. 183 (2016), Theorem 0.1, including Kato's curve case](https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n1-p01-p.pdf).

For example, multiplying $z$ by a rational function that is a unit at $D$ produces in the top degree on the surface a residue at $D$ equal, up to sign, to the left side of (3) with that unit's residue. It always vanishes. This applies to every choice after finite base change. More generally the same vanishing holds with a class in $H^1(K,L(1))$ when $L$ is a direct summand of a finite sum of permutation $R$-modules: Shapiro's lemma identifies the cups in each induced summand with (3) over the corresponding field. The permutation indices may be divisible by arbitrarily large powers of $p$.

There is a residual strengthening even for the two-dimensional torsion representation itself. We give the top-degree statement since it identifies exactly where a surviving twisted obstruction could occur. Let $k$ be a number field, $F$ a geometrically integral function field in $d$ variables over $k$, $p$ odd and $V_0$ any two-dimensional $\mathbf F_p$-representation of $G_F$. Then
$$
 H^{d+2}(F,V_0(d+1))\longrightarrow
       \prod_v H^{d+2}(F_v,V_0(d+1))                               \tag{4}
$$
is injective, where $F_v$ is the function field after extending constants to $k_v$. The same argument applies to one-dimensional residual coefficients.

Pass to the field fixed by a $p$-Sylow of the residual finite image, and adjoin $\mu_p$. The total degree is prime to $p$ and restriction is injective by corestriction, so it suffices to prove the conclusion there, using its own number field of constants. Local triviality is preserved under all these changes: a model base-changed to a completion of the enlarged constant field maps to the corresponding base-changed original function field. The residual image becomes trivial or cyclic of order $p$ since a $p$-Sylow of $\operatorname{GL}_2(\mathbf F_p)$ has order $p$. In the trivial case Jannsen's Theorem 0.1 applies coordinatewise. Otherwise, after fixing the Tate trivialization and a basis we have
$$
             0\longrightarrow\mathbf F_p\longrightarrow J_2
                           \longrightarrow\mathbf F_p\longrightarrow0,
$$
where the extension is classified by $\eta\in H^1(F,\mathbf F_p)$ cutting out a cyclic degree-$p$ extension $F'/F$. To simplify notation we now denote the changed field by $F$. The quotient of a locally zero class in $H^{d+2}(F,J_2(d+1))$ is globally zero by the constant-coefficient Hasse theorem. Lift it to $a\in H^{d+2}(F,\mathbf F_p(d+1))$ from the submodule. On $F'$ the sequence splits and the restriction of the original class is globally zero by the same constant-coefficient theorem there. The inclusion of the first summand after restriction is split, so $a|_{F'}=0$.

For an extension of prime degree with $\mu_p\subset F$, the cyclic norm–cup–restriction exact sequence supplied by the norm-residue theorem gives
$$
 \ker\big[H^{d+2}(F,\mathbf F_p(d+1))\longrightarrow
                    H^{d+2}(F',\mathbf F_p(d+1))\big]
     =\eta\cup H^{d+1}(F,\mathbf F_p(d+1)).
$$
All twists here are consistently trivialized by the primitive root of unity; the Kummer generator corresponds to $\eta$ up to a nonzero scalar. The right side is exactly the connecting image for $J_2(d+1)$. Thus $a$ maps to zero in the middle coefficient group and (4) follows. For the cyclic exact sequence see [N. Lemire, J. Mináč and J. Swallow, *Galois module structure of Galois cohomology*, Section 1, Theorem 5, valid in characteristic zero](https://library.slmath.org/preprints/files/2005/2005-002/2005-002.pdf).

In particular at $e=1$ the cup of $\beta$ with **any** class from $H^1(K,V_0(1))$ vanishes globally in $H^3(K,V_0(2))$, including $V_0=E[p]$ or its restriction after any finite extension. This assertion uses no presumed simplicity of $E[p]$ after that restriction. At higher $e$, (3) and the permutation-summand statement still hold as written. The reduction to a single cyclic Jordan extension in the proof of (4) works over $\mathbf F_p$ and does not establish its analogue for arbitrary rank-two $\mathbf Z/p^e$ local systems.

The degree lower bound (2) and both optimal constructions hold even when a hypothetical divisible primary subgroup supplies several directions at every depth. Norm and restriction alone therefore give no extra degree per direction. The completely split constants and all closed-point local rings cannot test the generic residue, and the direct top-degree cup tests just described vanish. An upper bound from principalization would have to control the image or kernel of restriction on the **degree-three field classes themselves**, or use other geometric information to bound the sole generic residue before principalization. None of the constructions above asserts that an unramified pullback supplies a nonzero class in the proper surface's unramified group.
