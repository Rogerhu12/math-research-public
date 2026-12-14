# R3868 — Full integral rank of the genuine rank-zero deck matrices and the exact location of every antidiagonal commutator

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-full-integral-rank-of-the-genuine-rank-zero-deck-matrices-and-the-exact-location-of-every-antidiagonal-commutator.md)。以下保留全部证明正文。

# Full integral rank of the genuine rank-zero deck matrices and the exact location of every antidiagonal commutator

Use the full étale deck and the [actual integral two-source projection](../notes/2026-12-14-an-integral-polar-projection-on-the-full-ordinary-deck-and-unit-rank-zero-kummer-factors-on-both-original-point-fibers.md). Thus $p=\pi\bar\pi$ is sufficiently large, $\alpha=\pi^a$, $\beta=\bar\pi^a$, $n=p^a$, $H=E[\beta]$, $N=90q$, $n\mid q-1$, and the study place is $\pi$. Let $K(D)$ denote the actual old Jacobi function of the [moving addition formula](../notes/2026-12-14-a-moving-addition-formula-for-the-two-rank-zero-cm-sources-and-the-complete-differential-product-module-of-the-original-rank-two-function.md), so $K(0)=C\ne0$. We establish full integral matrix rank for the true rank-zero factor on both original point classes and determine what its removal does to the four commutators.

## The same residual matrix on the original point classes

Let $e_p=\#E(\mathbf F_p)$. For large $p$, $p\nmid e_p$. Indeed $E:y^2=x^3+225$ has rational three-torsion $(0,15)$, so $3\mid e_p$ at good $p>3$. A positive multiple of $p$ in the Hasse interval for large $p$ could only be $p$ itself. Choose one integer $m$ with $m\equiv0\bmod e_p$, $m\equiv1\bmod n$. Put $Q_i=[m]P_i$. Both points are formal at the study place, and their global point and Kummer classes modulo $n$ equal the original ones. For $[\alpha]v_i=Q_i$ all choices reduce to zero since $[\alpha]$ on the ordinary special fiber at $\pi$ is purely inseparable. Denote by $D_j$ the unique *formal* preimage of $Q_j$ under $[\beta]$, which exists by the unit formal derivative. It is algebraic and likewise reduces to zero. It represents the opposite division of the same global point class.

In the notation of the integral projection let $\mathcal H(z,v)=\sum_y C_y k_{-T_y}(z,v)$. Only $f=90$-torsion shifts occur in this sum. Therefore the entire $z$-section is given by the fixed $[f]$-frame family at second parameter $[q\alpha]v$: the isogeny $\varphi=[fq\beta]$ factors through $[f]$, and the rigidified biextension identifications compose. The fixed family extends regularly across second parameter zero away from the old horizontal poles. In detail the translated sections there have the same simple vertical polar part and $\sum_y C_y=0$, by their old convolution and $\sum_t\eta_1(t)=0$. The remaining expression is integral at all good primes outside a fixed set. Its central section is exactly $K(z)$. At the old zero mark $C_0=0$, so the pole support is disjoint from the entire special-fiber subgroup $H$.

The value $\mathcal K_h(v_i)$ is $\mathcal H(h,v_i)$ transported to the rigidified origin along the horizontal $h$-deck. On the special fiber of the parameter $v_i=0$ this transport is the identity in the canonical central frame of the Poincaré bundle. Since the horizontal translations are by étale points and use morphisms of integral line bundles, reduction gives
$$
                    \overline{\mathcal K_h(v_i)}=\overline{K(h)}
                                      \qquad(h\in H).                 \tag{1}
$$
The equality is modulo the maximal ideal of a local field of definition, which may be ramified. This suffices for its unit assertions. It holds both for $i=1,2$ and every allowed $q$. The same reasoning at $z=D_j$ gives the same reduction for $\mathcal H(D_j+h,v_i)$ in mutually compatible local frames: transport by $h$ to the common line at $D_j$, then take any integral frame there which reduces to the rigidified origin frame.

Now $K(z)$ is the fixed nonzero multiple of $4\rho(2)U(z)-2U(2z)$, where $U=G_{810000}^{[45]}$ and $\rho=\bar\epsilon_{810000}$. The two terms have the same distribution under $[\beta]$, since $2$ permutes $H$. The exact characteristic-zero sum is
$$
                    \sum_{h\in H}K(h)=\beta\,\rho(\beta)^{-1}C.       \tag{2}
$$
Indeed the distribution of $Z$ contributes $\beta$, and reindexing the old pole $T_t\mapsto T_{\beta t}$ contributes $\rho(\beta)^{-1}$. All factors on the right are $\pi$-units outside a fixed set. Thus for both original point fibers the square circulating matrix
$$
                    \big(\mathcal K_{h-h'}(v_i)\big)_{h,h'\in H}     \tag{3}
$$
is invertible over the full local integers. It is the matrix of group-ring multiplication in the regular representation. The residue group ring of the cyclic $p$-group is local, and (1)–(2) make its augmentation a unit. Reduction and lifting the determinant prove the assertion in every finite coefficient extension. The same applies to the matrix from a simultaneous formal $D_j$ above. The statement includes $n$ arbitrarily large. The coefficient at $h=0$ is already a unit. The earlier bounded-zero count also follows since $K$ is a fixed nonzero elliptic function with at most $90^2$ poles.

## The genuine antidiagonal quotient

The nontrivial meromorphic sections in the two-source formula satisfy
$$
  \Pi(A_{h_1}(z,v_1)B_{h_2}(z,v_2))
       =\mathcal K_{h_1-h_2}(v_1)\,G_{h_2}(z,v_1+v_2).               \tag{4}
$$
Taking $v_1=v_i$, $v_2=-v_i$ gives both actual rank-zero sources on mutually dual point bundles and the genuine original central section on the right. In particular any common linear angular reading of the $G_{h_2}$ applied using the same translated $q$ marks on the inputs gives a matrix of the form (3) times the diagonal matrix of the corresponding true shifted readings. Left multiplication by (3) preserves the complete Smith invariants over a local discrete valuation ring. This result concerns those individual shifted values. The original symbol is their specific sum over the deck, as in the unit trace formula.

Here is the behavior on the theta group, also for independently displaced source rows. Denote the two horizontal displacements by $t_1,t_2$ and their vertical displacements by $u,-u$ on the antidiagonal. For a second such operation use $t'_1,t'_2,u',-u'$. The commutator of the true lifted displacements on the two input Poincaré lines is
$$
       \langle t_1-t_2,[N]u'\rangle_\beta\,
                         \langle t'_1-t'_2,[N]u\rangle_\beta^{-1}.    \tag{5}
$$
This follows by multiplying the two biextension commutators, with the sign convention of the [four true central commutators](../notes/2026-12-14-four-central-commutators-on-the-true-two-point-division-fibers-and-the-exact-quadratic-regulator-in-the-angular-group-ring.md). The displacement pair on the first factor on the right of (4) is exactly $(t_1-t_2,u)$ and that on the second is $(t_2,0)$. Thus (5) is entirely the commutator of $\mathcal K$. All commutators on the quotient in (4) are one, since horizontal translations alone commute on the canonical horizontal frame. Multiplying the horizontals by the Dirichlet label before taking the commutator does not change this assertion. In particular the four commutators used for the squared native Weil determinant disappear simultaneously on this antidiagonal quotient, even where division is by a unit or where (3) is inverted integrally.

This separates the exact matrix-rank result from the remaining cross-prime nonvanishing issue. Retaining a point action on the original factor in (4) requires a nonzero residual parameter $v_1+v_2$, or a secondary comparison relative to that parameter. At its zero fiber one must still prove nonvanishing of the distinguished angular trace; full rank of the reference matrix does not determine that sum.
