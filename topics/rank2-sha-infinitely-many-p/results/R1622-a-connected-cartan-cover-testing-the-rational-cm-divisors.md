# R1622 — A connected Cartan cover testing the rational CM divisors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-connected-cartan-cover-and-the-rational-cm-divisors-detecting-the-simultaneous-heegner-residues.md)。以下保留全部证明正文。

# A connected Cartan cover and the rational CM divisors detecting the simultaneous Heegner residues

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N=24300$, and fix $\phi:X_0(N)\to E$ over $\mathbf Q$ with $\phi(\infty)=0$. Let $\ell\nmid N$ be inert in $K$. Put $m=\ell+1$, and let $M$ be any squarefree divisor of $m$ with sufficiently large odd prime factors. Let $Y$ be the projective full-$\ell$ level cover of $X_0(N)$: a basis at $\ell$ is taken modulo simultaneous scalars. Its labeling group is $\operatorname{PGL}_2(\mathbf F_\ell)$, acting on the $\ell+1$ lines. Fix a nonsplit Cartan $T=\langle t\rangle$ of projective order $m$ and put $X=Y/T$. We work on the compactified modular curves. The standard full level with varying Weil pairing, followed by division by scalars, gives this model over $\mathbf Q$. The group $T$ interchanges the two geometric determinant components of $Y$, since the finite-field norm surjects onto the determinants modulo squares. The curve $X$ is geometrically connected.

There is a geometrically connected finite étale $E[M]$-torsor
$$
                               \mathcal Z\longrightarrow X             \tag{1}
$$
defined over $\mathbf Q$. At every imaginary quadratic $F$ in which $2,3,5$ split and $\ell$ is inert, take an optimal Heegner level marking and an aligned nonsplit Cartan marking. Let $x_F$ be the resulting conductor-one point of $X$ over the Hilbert class field $F[1]$. At the primes of $M$ allowed for $F$ in [the simultaneous rational Heegner residue](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md), one has
$$
 \operatorname{cor}_{F[1]/\mathbf Q} \mathcal Z(x_F)
                 = 2\,\delta_M\mathcal P_\ell(F)
                         \quad\hbox{in } H^1(\mathbf Q,E[M]).        \tag{2}
$$
Here and below one can restrict $M$ to those primes when evaluating at a particular $F$. The torsor and the geometric calculations themselves are independent of $F$. Formula (2) involves the entire Hilbert orbit. A component of $\mathcal P_\ell(F)$ nonzero modulo $p$ implies that the usual $\Sha(E/\mathbf Q)[p^\infty]$ vanishes.

## Integral descent and the full local rank

For every projective line $d$ let $\phi_d:Y\to E$ be $\phi$ applied after the corresponding cyclic $\ell$-isogeny. The original $N$-level is transported across the isogeny. One has an exact identity of maps to $E$,
$$
                               \sum_d\phi_d=0.                         \tag{3}
$$
Indeed the sum is the old Hecke action with eigenvalue $a_\ell=0$. Its possible additive constant is zero by evaluation at the old cusp at infinity, where all the quotient maps go to the same old cusp. On the Tate curve this follows from the quotients with parameters $q^\ell$ and $\zeta_\ell^j q^{1/\ell}$. The old multiplicative cyclic $N$-subgroup remains multiplicative for all of them.

Choose $d_0$ and write $\phi_j=\phi_{t^j d_0}$, with $\phi_j(t y)=\phi_{j+1}(y)$. Define
$$
                    A(y)=\sum_{j=0}^{m-1}j\phi_j(y).
$$
From (3) one obtains $A(ty)-A(y)=m\phi_0(y)$. On the pullback $[M]R=A(y)$ over $Y$ the map
$$
                   (y,R)\longmapsto(ty,R+[m/M]\phi_0(y))             \tag{4}
$$
preserves the equation and commutes with every $E[M]$ translation. Its $m$-th power is the identity by (3). The map $Y\to X$ is a $T$-torsor also on the compactification. There are no elliptic stabilizers at level $\Gamma_0(N)$ since $4\mid N$ and $9\mid N$. The remaining geometric inertia on the full level at a cusp has order $\ell$, prime to $m$. Finite étale descent along this $T$-torsor now gives (1). Over the cusps of $X$ above the old infinity, the lift $R=0$ is preserved by (4), giving a rational trivialization there.

We verify all the geometric nondivisibilities required in this descent calculation. At $p\mid M$, set $V_p=\mathbf F_p^{\mathbf P^1(\mathbf F_\ell)}$. On each geometric component of $Y$, the true differentials of the maps $\phi_d$ in good reduction give a map with kernel exactly the constant vector:
$$
 V_p/\mathbf F_p\mathbf 1\ \lhook\joinrel\longrightarrow\
                    H^0(Y_{\overline{\mathbf F}_p},\Omega^1) .       \tag{5}
$$
The right side may here be restricted to the component. Discard the fixed primes of the differential normalization of $\phi$. At the standard cusp take $Q=q^{1/\ell}$ and a primitive $\zeta_\ell$. Of the quotient terms, the infinite direction gives a series starting at $Q^{\ell^2}$ with terms in $Q^{\ell^2}$ only. The other terms give $f(\zeta_\ell^d Q)\,dQ/Q$, where $f=\sum a_jq^j$ is the normalized fixed newform, up to the same unit. Thus at any $s$ prime to $\ell$ the coefficient for weights $w_d$ is
$$
                         a_s\sum_{d\in\mathbf F_\ell}w_d\zeta_\ell^{ds}.
                                                                        \tag{6}
$$
On the given component the determinant-one diagonal relabelings multiply the frequency by any square modulo $\ell$. The frequency $s=1$ tests one square class. For the other choose a prime $s$ split completely in $\mathbf Q(E[M])$ and a quadratic nonresidue modulo $\ell$. Such primes exist because the quadratic subfield of $\mathbf Q(\zeta_\ell)$ ramifies at $\ell$, whereas the entire $M$-division field is unramified there. Then $a_s=2\bmod M$. These two tests cover every nonzero additive frequency on that one component, including when $p$ has small order modulo $\ell$. If (6) vanishes throughout, the weights on the $\ell$ finite directions are constant by Fourier inversion of order $\ell$. By (3) the remaining possible differential is just a multiple of the infinite neighbor. That differential is nonzero, as its first coefficient is a fixed unit times $\ell^2$. Thus the weights are all constant. This also proves (5) on either determinant component, over the algebraic residue field if the weights are extended. The arguments use the smooth integral modular model at $p\nmid N\ell$.

The vector $w_{t^j d_0}=j\bmod p$ belongs to
$$
      V_p^0/\mathbf F_p\mathbf1,\qquad
                  V_p^0=\{w:\sum_d w_d=0\},
$$
and is nonzero there. Its full projective linear orbit spans this $(\ell-1)$-dimensional space at every $p\mid M$. To see irreducibility upon extension of scalars, restrict first to the affine translation subgroup on the $\ell$ finite lines. Its nontrivial characters each occur once, and its fixed space in $V_p^0$ is precisely the constant line, since $\ell=-1\bmod p$. All nontrivial characters are permuted transitively by the affine dilations. Complete reducibility for translations holds since $\ell$ is a unit. This proves the assertion, and (5) realizes this rank in the true differentials of the old elliptic maps.

In particular $A$ on a geometric component of $Y$ cannot be a multiple of $p$ as a map to $E$, even after addition of a constant. Such a divisibility in characteristic zero would, by the Néron mapping property over a sufficiently large finite extension at $p$, force its reduced differential to vanish. Thus the geometric monodromy of $[p]^{-1}A$ is a nonzero subspace of $E[p]$. The component, the labels and the map can be taken over $\mathbf Q(\zeta_\ell)$. The residual representation remains irreducible over this field: the $p$-division field is unramified at $\ell$, while every nontrivial subfield of the prime cyclotomic field ramifies there. The geometric image, stable under this Galois action, is consequently all of $E[p]$. The prime factors of $M$ are distinct, so for $[M]^{-1}A$ the geometric translation image is all of $E[M]$ on that component. It is then also all of $E[M]$ for (1) downstairs.

## The CM specialization and the Jacobian row

The projective $\ell$-frame at an $F$-CM elliptic curve is defined over $F[\ell]$ above $F[1]$. Indeed CM reciprocity on the projective frame gives the quotient $(\mathcal O_F/\ell)^\times/\mathbf F_\ell^\times$, and the kernel is the ring class subgroup of conductor $\ell$. The extra units $\pm1$ are scalars. The aligned $T$-orbit of frames is defined over $F[1]$. Choose the generator $\sigma$ of the relative ring class group corresponding to the labeling in (4). The list $\phi_j(y)$ of points at one such frame is exactly $\sigma^jP[\ell]$ for the original marked $\ell$-neighbor, with the permitted choice of generator. Evaluation of (1) after extension to $F[\ell]$ is therefore the Kummer class of $D P[\ell]$. After corestriction from $F[1]$ to $F$, restriction back to $F[\ell]$ gives the Kummer class of the full Hilbert sum $DY$, by commutation with the sum over the cosets. The restriction map on $H^1(F,E[M])$ is injective as in the cited rational-residue theorem. Thus the corestriction to $F$ is precisely the descended Kolyvagin class. Its further corestriction to $\mathbf Q$ doubles the rational class because this class is positive under conjugation. This proves (2).

One can equivalently work with a fixed homomorphism of finite Galois modules and ordinary rational divisor classes. Let $J=\operatorname{Jac}(X)$, let $D_0$ be the reduced sum of the cusps over the old cusp at infinity, and put $b=\deg D_0=\ell-1$. Indeed on a geometric component the map $X\to X_0(N)$ has degree $|\mathrm{PSL}_2(\mathbf F_\ell)|/((\ell+1)/2)=\ell(\ell-1)$. All its cusp widths above infinity are $\ell$ since unipotent inertia acts freely on the Cartan cosets. In particular $b$ is a unit modulo $M$. The geometrically connected torsor (1) gives a surjective Galois map
$$
                                U:J[M]\longrightarrow E[M].          \tag{7}
$$
Here the finite abelian quotient of the geometric fundamental group of exponent $M$ is $J[M]$, via the Jacobian Kummer cover and an Abel–Jacobi basepoint. This identification on geometric classes is independent of that basepoint and is Galois-equivariant.

Put $j_b(x)=[b x-D_0]\in J$. As classes of torsors on $X$,
$$
                 \mathcal Z=b^{-1}j_b^*\!\left(U_*[M]_J\right)       \tag{8}
$$
with scalar in $\mathbf Z/M$. Indeed both sides induce the same geometric homomorphism by the action of $j_b$ on the Jacobian. Their difference comes from the ground field by the low-degree Hochschild–Serre sequence. Evaluating at the rational zero-cycle $D_0$ kills it: the left has the specified zero section above the cusps and the right evaluates to the Kummer class of $b D_0-b D_0=0$. A constant difference evaluates to $b$ times its class, hence is zero. Specializing (8) gives the single rational Jacobian divisor formula
$$
  2b\,\delta_M\mathcal P_\ell(F)
    = U_*\,\delta_M\!\left[
         b\,\operatorname{Tr}_{F[1]/\mathbf Q}x_F
                    -2 h_F D_0\right].                               \tag{9}
$$
This is a common finite Galois-module row for all the permitted fields $F$, with no new denominator at any $p\mid M$.

For each such $p$ the row $U\bmod p$ does not come from reduction of a rational homomorphism $J\to E$. We spell out the old multiplicity in this statement. By weight-two multiplicity one and the newvector theorem at the exact old level $N$, the rational $E$-quotient occurs with multiplicity one on $X$: away from $\ell$ the old invariant line is the newvector line, while the unramified local representation at $\ell$ on full projective level has compact type the functions on $\mathbf P^1(\mathbf F_\ell)$. This last description is just the compact realization of the unramified principal series. The nonsplit $T$ acts transitively there, so its characteristic-zero invariant subspace is one-dimensional, generated by the ordinary spherical vector. Equivalently the remaining $\ell$-new constituents on the Cartan quotient cannot be the fixed characteristic-zero newform of conductor $N$. As $\operatorname{End}_{\mathbf Q}E=\mathbf Z$, $\operatorname{Hom}_{\mathbf Q}(J,E)\otimes\mathbf Q$ is generated by the pullback of $\phi$. That map is $p$-primitive on the full level since its differential at the old cusp starts with a unit times $\ell Q^\ell dQ/Q$. If its reduction on $J[p]$ were a scalar multiple of the row (7) with a nonzero scalar, then on the component of $Y$ the Kummer class of $A$ would agree geometrically with a scalar multiple of the Kummer class of the old base map. Subtracting the two maps would give a geometrically $p$-divisible map up to translation, and hence a zero reduced differential. Yet all the prime-to-$\ell$ coefficients of the base pullback vanish at the cusp, while (6) for $w$ has a nonzero such coefficient. This contradiction proves the claim.

Changing the projective labels by a general group element changes the torus used in (4) as well. The rank $\ell-1$ in (5) gives geometric independence of the resulting maps; it does not assert independence of their Hilbert traces at one fixed CM point. Formula (9) isolates the additional arithmetic requirement: the Kummer class of at least one of those rational CM divisor classes must have nonzero image in the specific finite row $U\bmod p$. Geometric surjectivity in (7) alone cannot supply that marked value.


## 补证：The actual Cartan row through every order-p CM new quotient

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-cartan-residue-factors-through-the-primitive-cm-quotients-of-auxiliary-conductor.md)。以下保留全部证明正文。

# The Cartan residue factors through the primitive CM quotients of auxiliary conductor

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N=24300$, an auxiliary prime $\ell$ inert in $K$, the projective full-level curve $Y$, its nonsplit Cartan quotient $X$, and $J=\operatorname{Jac}(X)$ from [the connected Cartan cover](../notes/2026-12-10-a-connected-cartan-cover-and-the-rational-cm-divisors-detecting-the-simultaneous-heegner-residues.md). Fix a sufficiently large odd $p\mid \ell+1$. Write $\psi$ for the original CM Hecke character. For each ring class character $\chi$ of exact order $p$ and conductor $\ell$ over $K$, let $f_\chi$ be the normalized newform of $\psi\chi$ and $A_\chi$ the **optimal isotypic quotient** of $J$ for its rational Hecke orbit. The image of the true Cartan row $U_p:J[p]\twoheadrightarrow E[p]$ is as in (7) of the connected-cover theorem. We prove an actual factorization of Galois modules
$$
              J[p]\ \longrightarrow A_\chi[p]
                         \ \xrightarrow{\,u_\chi\,}\ E[p],           \tag{1}
$$
whose composite is $U_p$. The last map is onto. Put
$$
   B_\chi=A_\chi/\ker u_\chi,\qquad
   \varphi_\chi:B_\chi\longrightarrow A_\chi,\qquad
   \varphi_\chi\circ(A_\chi\longrightarrow B_\chi)=[p].
$$
This is an isogeny over $\mathbf Q$ of degree $p^2$, with its actual kernel identified with $E[p]$ by $u_\chi$.

Write $\pi_\chi:J\to A_\chi$ and $b=\ell-1$. For each permitted auxiliary imaginary quadratic field $F$ of the connected-cover theorem, define its rational CM divisor class
$$
   Z_F=\left[b\operatorname{Tr}_{F[1]/\mathbf Q}(x_F)-2h_F D_0\right]
                       \in J(\mathbf Q).
$$
Then
$$
       \delta_{\varphi_\chi}(\pi_\chi Z_F)
                      =2b\,\delta_p\mathcal P_\ell(F).               \tag{2}
$$
In particular a failure of divisibility by this **single isogeny** of the image of the rational CM divisor proves $\Sha(E/\mathbf Q)[p^\infty]=0$. This is a statement on the original ordinary or supersingular study prime $p$, which is different from the auxiliary prime $\ell$.

## The finite torus and its normalized line

The character $\chi$ exists because $\operatorname{Pic}(\mathcal O_\ell)$ here is the nonsplit projective Cartan $T$ modulo the image of $\mu_6$, and $p>3$. It is primitive, is trivial on $\mathbf A_\mathbf Q^\times$, and is unramified away from $\ell$. The conductor of $f_\chi$ is $N\ell^2$. At the old places the primitive local types are unchanged up to unramified twist. At $\ell$ the parameter is induced from the unramified quadratic extension, with regular residue character $\chi$ or its inverse. It is regular since $\chi^\ell=\chi^{-1}\ne\chi$. This is the depth-zero cuspidal case. The local vectors at the principal congruence subgroup at $\ell$ carry the cuspidal representation $V_\chi$ of $\mathrm{GL}_2(\mathbf F_\ell)$, of dimension $\ell-1$, with trivial scalar character. One way to see that there are no additional principal-level vectors is compact induction of the inflated finite cuspidal type: every positive Cartan-distance coset intersects the conjugated principal subgroup in a full unipotent subgroup of the finite type, where a cuspidal representation has no fixed vector. The standard formulas used below are the finite cuspidal character formulas for $\mathrm{GL}_2$ [Deligne and Lusztig, Representations of reductive groups over finite fields](https://publications.ias.edu/sites/default/files/Number27.pdf).

For $t_0\in T$ the character is $\ell-1$ at the identity and $-\chi(t_0)-\chi(t_0)^{-1}$ elsewhere. Its sum over $T$ is $\ell+1$, giving $\dim V_\chi^T=1$. Let $w$ be the element of the projective normalizer represented on $\mathbf F_{\ell^2}$ by $z\mapsto z^\ell$. In the coset $wT$, $\ell+1$ elements occur, half split regular and half nonsplit regular: $z\mapsto a z^\ell$ has trace zero and square $N(a)$, which distinguishes the two types by its square class. The split regular character value is zero. For the nonsplit elements the projective class in a nonsplit torus is the involution; every odd-order $\chi$ is trivial on it, so the value is $-2$. Thus the average on the coset is $-1$: the actual $T$-line has $w$-sign minus. These divisions by $|T|$ are only for computing characteristic-zero multiplicities and signs.

At infinity and away from $\ell$ keep the holomorphic weight-two vector and the exact old newvector. Let $\mathcal O$ be a sufficiently large coefficient valuation ring at $p$, with uniformizer $\lambda$. On $Y$ use the split pair of lines $(0,\infty)$ at the Tate cusp. The source quotient and the other neighbor supply the chain of two $\ell$-isogenies with cyclic composite, i.e. the standard map of the split-Cartan quotient to $X_0(N\ell^2)$. The primitive newform pulled back there has expansion $f_\chi(Q)dQ/Q$ with $Q=q^{1/\ell}$, using the neighbor with that Tate parameter as its source. The possible common scaling by $\ell$ in a slash convention is a unit. This is a genuine integral section, by the integral $q$-expansion principle or the good-model degeneracy map.

At every integer $n$ prime to $\ell$, the finite-ideal expansion gives $a_n(f_\chi)=a_n(f_E)\bmod\lambda$, including the original primitive old factors. At multiples of $\ell$ the newform coefficients vanish. Since $a_\ell(f_E)=0$, the complete expansion becomes
$$
       f_\chi(Q)\equiv f_E(Q)+\ell f_E(Q^{\ell^2})\pmod\lambda .     \tag{3}
$$
Indeed the good recurrence cancels all coefficients at positive even $\ell$-adic orders, and the odd ones are already zero. In the elliptic maps of the full-level construction the infinite neighbor has differential $\ell^2 f_E(Q^{\ell^2})dQ/Q$ and the zero neighbor has differential $f_E(Q)dQ/Q$, up to the fixed Manin normalization. The latter is a unit away from a fixed set. Thus (3) is the difference of the two genuine neighbor differentials modulo $\lambda$, since $\ell^{-1}=-1\bmod p$. The same expansion applies on the other determinant component, with the alternate primitive pairing root; the two specified source parameters in (3) are unchanged. The $q$-expansion principle gives the equality on the full curve.

Let $V^0$ be the weight vectors of sum zero on $\mathbf P^1(\mathbf F_\ell)$ over the residue field. In the true elliptic differentials the projective linear orbit of (3) spans precisely
$$
                          W=V^0/\mathbf1,\qquad \dim W=\ell-1.       \tag{4}
$$
In fact differences of pairs span the augmentation space, and the kernel in all the differentials is precisely the constant line, by the two square-class Fourier calculation (5)–(6) in the connected-cover theorem. In characteristic zero the corresponding orbit has dimension $\ell-1$ by the local cuspidal type. Consequently some $\ell-1$ translates have independent integral reductions. Their span over $\mathcal O$ is the full saturated lattice of integral sections in this one characteristic-zero representation. To check saturation directly, a linear combination with a nonintegral coefficient, after multiplication by the least requisite uniformizer power, would give a nontrivial dependence among those reductions. The argument treats one eigenform at a time; it makes no assertion that distinct conjugate eigenforms give a direct sum of saturated integral lattices.

Intersect this lattice with the actual characteristic-zero line $V_\chi^T$ and choose a primitive generator. Its reduction is nonzero in $W$. The $T$-invariant subspace of $W$ is exactly one-dimensional. Indeed the original permutation module is the regular $T$-module. Write $m=m_0p^e$ with $p\nmid m_0$. In the trivial $C_{m_0}$-part, the regular module is $k[z]/(z^{p^e})$ with $z$ a generator minus one; its augmentation ideal is $(z)$ and the constant line is $(z^{p^e-1})$. The quotient has one-dimensional invariants. The other tame components have none. Explicitly the original weights $w_j=j\bmod p$ have sum zero, are nonconstant, and their difference under $t$ is constant, so they give its generator. This proves that the primitive newform $T$-line on $X$ reduces, up to a unit, to the actual differential of the Kolyvagin weight pulled back on $Y$. No averaging by $m$ on the integral lattice occurs. Descent of the integral vector itself uses that the projective level cover of the Cartan curve is finite étale at the good prime $p$: all the level data are prime to $p$, and $T$ acts freely on the fine locus and at the cusps. Faithfully flat descent applies also when $p$ divides the order of the constant group $T$.

## Detection of the finite Galois map by its Hodge line

We record why the agreement of differentials here proves (1), rather than just a congruence of modular forms. Let $H$ be any abelian variety over $\mathbf Q$ with good reduction at $p>2$. For the present absolutely irreducible $E[p]$, a Galois map $v:H[p]\to E[p]$ with zero pullback of the invariant differential on the special fiber must be zero. A nonzero $v$ would be surjective generically. It extends over the good $\mathbf Z_p$ models by the full faithfulness theorem in absolute ramification index $1<p-1$ [Raynaud, Schémas en groupes de type $(p,\ldots,p)$, Corollaire 3.3.6](https://www.numdam.org/item/10.24033/bsmf.1779/). Taking the finite flat closure of its kernel and then the finite flat quotient, uniqueness of the model identifies the latter with $E[p]$; thus the extended map is also surjective on finite flat special fibers. On contravariant Dieudonné modules it is injective, and it remains injective on the Hodge subspaces of the two truncated $p$-divisible groups. In the Dieudonné description these subspaces are the Verschiebung images, up to the customary Frobenius twist. This proves the assertion, at both reduction types. Absolute irreducibility is a condition over $\mathbf Q$, not a local ordinarity hypothesis. The finite flat argument is made over $\mathbf Z_p$ before extending residue scalars for comparing the eigenvector.

Under the Jacobian identification, the pullback to $Y$ of $U_p^*\omega_E$ on $X$ is the reduction of the differential of $A=\sum j\phi_j$ of the connected-cover theorem. This follows from the geometric Kummer class of $[p]^{-1}A$: on the Jacobian of a component, the two homomorphisms on $p$-torsion agree in characteristic zero, so their finite flat extensions and Hodge maps agree at $p$. One may work over $\mathbf Q_p(\zeta_\ell)$ here, which is unramified at $p$. Pullback on differentials under the étale marking cover is injective. Therefore on $X$ the actual $U_p^*\omega_E$ agrees up to a nonzero scalar with the reduction of the preceding primitive $T$-invariant eigenvector.

Let $B=\ker(J\to A_\chi)$, an abelian subvariety since the quotient is optimal. Both have good reduction at $p$ by the good reduction of $J$. In characteristic zero the primitive eigenvector belongs to the cotangent space of the $A_\chi$ quotient after coefficient extension; hence its pullback to $B$ is zero. It is integral as a differential on $J$, so the same pullback after reduction is zero. In particular $U_p|_{B[p]}$ has zero Hodge pullback. The preceding finite flat argument gives $U_p|_{B[p]}=0$ as a Galois map. On geometric torsion the connected-kernel quotient gives $J[p]/B[p]=A_\chi[p]$. This proves (1) including the surjectivity of $u_\chi$. This proof does not use a Manin constant for the new quotient, or a choice of maximal order at a ramified coefficient prime. Factoring $[p]$ through its actual kernel now gives the declared degree-$p^2$ isogeny. Naturality of the Kummer sequence and the rational Cartan divisor formula give (2).

For completeness the **geometric** cover, its full monodromy and its divisor formula extend from a squarefree $M$ to every divisor $M$ of $m$ supported on the allowed primes. Formula (4) of the connected-cover theorem still gives its descent action. The reduction of its geometric monodromy modulo each $p\mid M$ surjects onto $E[p]$, just proved for the original elliptic maps. Nakayama's lemma then gives $E[p^a]$ at every exact prime power and the coprime factors give $E[M]$. The cusp degree $b=\ell-1$ is still a unit. The same evaluation yields the full $M$-Kummer class of the actual Hilbert derivative after restriction to its ring class field. The characteristic-zero quotient factorization (1) has here been proved at the residual precision $p$.

## When the quotient has analytic rank one

Fix $b_0<1/3$. When $6\mid g=(\ell+1)/p\le\ell^{b_0}$ and $\ell$ is sufficiently large, the shifted-prime theorem in [the fixed-curve tame averages](R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md) supplies a character of this exact order with $L'(1,\psi\chi)\ne0$. In fact its sign is negative: the trace-zero unit Gauss factor at $\ell$ is one for the odd-order character, while the unramified unitary value of $\psi$ at the inert uniformizer is $-1$. The original old contribution is retained. This is the actual newform in (1), whose classical $L$-function is the Hecke $L$-function of $\psi\chi$. Thus the residual row comes from a quotient having an analytic-rank-one embedding in that range. Its nonzero characteristic-zero derivative does not give the $\varphi_\chi$-index of $\pi_\chi Z_F$ at the prime of congruence. That index is exactly the divisibility appearing in (2).
