# R2757 — The anomalous local determinant and the complete horizontal scalar at every sufficiently large prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-anomalous-local-determinant-and-the-complete-horizontal-scalar-at-every-sufficiently-large-prime.md)。以下保留全部证明正文。

# The anomalous local determinant and the complete horizontal scalar at every sufficiently large prime

Put $E=389\mathrm a1$. The symbols and integral geometric tensors are those of [R2741](../notes/2026-12-12-the-same-rank-two-scalar-at-every-good-prime-conductor-with-the-exact-reduction-index.md) and [R2749](../notes/2026-12-12-the-ternary-gram-matrix-of-all-mixed-symbols-without-a-local-reduction-condition.md). Then for **every sufficiently large prime** $p$ one has one $\gamma_p\in\mathbf Z_p$ with
$$
 \begin{split}
   v_p\gamma_p&=\log_p|\Sha(E/\mathbf Q)[p^\infty]|,\\
   T_q&=-2D_E\gamma_p R_q,\\
   L_{qr}&=D_E\gamma_p[H_q,H_r]
 \end{split}                                                        \tag{1}
$$
on the entire $p$-parts, for all good odd prime conductors (distinct in the last formula). The first line allows infinity. In particular a single fixed finite set of exceptions suffices for both directions of the order tests, with no condition imposed by the reduction type at the study prime. [R2753](../notes/2026-12-12-a-unit-cofactor-over-every-finite-abelian-p-extension-by-one-cyclotomic-descent.md) handles the global vector. We give the local calculation needed to include anomalous ordinary $p$, even if $E(\mathbf Q_p)[p]\ne0$.

## A perfect local condition retaining torsion

Use the real tame fields $F$ of [R2737](../notes/2026-12-12-a-unit-kato-cofactor-on-unsieved-tame-group-rings-and-the-integral-sum-over-all-imprimitive-faces.md), including their subfields, so $G=\operatorname{Gal}(F/\mathbf Q)$ is an abelian $p$-group and $p$ is unramified. Write $R=\mathbf Z_p[G]$, $O=\mathcal O_F\otimes\mathbf Z_p$, and $\sigma$ for arithmetic Frobenius at $p$ in $G$. Use natural action on semilocal objects and the inverse regular convention in Galois cochains. Let $L$ be the semilocal group of points completed at $p$, with formal subgroup $L_0$. There is an exact sequence
$$
                    0\longrightarrow pO\longrightarrow L
                       \longrightarrow A\longrightarrow 0             \tag{2}
$$
by the formal logarithm and smooth reduction. We identify $L_0=pO$. The module $O$ is free of rank one by unramified normal bases and induction. The module $A$ of residual $p$-primary points vanishes at nonanomalous places, because all residue degrees are powers of $p$. At an anomalous place $a_p=1$ for large $p$. Let $\alpha$ be the unit root of $X^2-a_p X+p$. Then
$$
                             A\simeq R/(\sigma-\alpha).
$$
Indeed on a single residue field of degree $d$ the étale $p$-divisible group has geometric points $\mathbf Q_p/\mathbf Z_p$ with arithmetic Frobenius acting by $\alpha$. Its fixed part under the $d$th power has order $p^{v_p(\alpha^d-1)}$, with the same action. The indicated presentation is exactly its induced module. Multiplication by $\sigma-\alpha$ is injective since $\alpha$ is not a root of unity. Thus $L$ is perfect of projective dimension at most one, with no need to split (2).

Let $C_p$ be the full semilocal compact cochain complex. Take the finite condition $L[-1]\to C_p$ by Kummer and write $S_p$ for its cofiber. There is a canonical map of the indicated type since $H^0(C_p)=0$ (the compatible rational torsion over a finite local field is zero). The finite condition and its quotient descend by derived coefficient change to each subfield. To check this for (2), the norm on the formal subgroup is trace, identifying coinvariants with the lower formal subgroup. On a single residue extension of degree $p^j$ over a residue field of degree $d'$ the norm on $A$ acts by
$$
                         \frac{\alpha^{d'p^j}-1}{\alpha^{d'}-1}
$$
on the fixed subgroups of $\mathbf Q_p/\mathbf Z_p$, hence induces an isomorphism on coinvariants. Induction handles split places. There is no higher Tor, since the displayed free resolution of $A$ stays injective after every such change. Now use (2) and norm compatibility of Kummer. The induced map from the lower points to the full complex is determined by its map on $H^1$, by the same vanishing of $H^0$.

Local Tate duality gives
$$
                    S_p\simeq R\operatorname{Hom}_{\mathbf Z_p}
                                     (L,\mathbf Z_p)[-1]             \tag{3}
$$
with contragredient action, equivalently the $R$-dual with inversion. Indeed compose the full local duality map with restriction against $L$. Its restriction to $L[-1]$ is null: the pairing into $\mathbf Z_p[-2]$ on the derived tensor is determined by the degree-two pairing, zero by the Kummer annihilator theorem. The same argument works equivariantly using coefficient of identity and all translates, or by adjunction since $R$ is the induced dualizing lattice. On the quotient the induced map on $H^1$ is the usual perfect pairing of the singular lattice with $L$ modulo torsion. On $H^2$ it is the duality of $H^2(C_p)$ with the finite subgroup of local $p$-power torsion, since $\operatorname{Ext}^1_{\mathbf Z_p}(L,\mathbf Z_p)$ is its Pontryagin dual. More explicitly this last comparison follows by dualizing the Kummer inclusion and tensoring the inclusion with $\mathbf Q_p/\mathbf Z_p$ in the derived sense: its degree zero identifies $L_{\rm tors}$ with $H^0(F\otimes\mathbf Q_p,E[p^\infty])$ by the connecting homomorphism. This verifies (3) also at primes with local torsion.

## The singular determinant in the Néron coordinate

Represent $S_p$ by free modules in degrees one and two of ranks $d+1,d$. The contraction of the inverse determinant line by its differential gives a cofactor in $H^1(S_p)$. After rationalization $H^2$ is zero. In the dual exponential coordinate the image of this line generates the fractional $R$-lattice
$$
                       \frac{p-a_p\sigma^{-1}+\sigma^{-2}}p\,O .      \tag{4}
$$
This is a statement about the determinant lattice, which may be smaller than the entire singular lattice.

To see it, apply (3) first to $L_0$ in place of $L$. The Néron logarithm identifies it with $pO$, so the dual lattice is $p^{-1}O$ by the unramified trace pairing. In the rational comparison this is precisely the dual exponential by its adjointness to the exponential. For the passage to $L$, dualize (2). The contribution from $A$ to the complex in (3) has a free differential $\sigma^{-1}-\alpha$ in degrees one and two, by transposition with group inversion. Its determinant **multiplies** the previous cofactor lattice. Explicitly in the triangle from (2), the complex for $A$ is the subcomplex, the one for $L_0$ is the quotient, and projection of the maximal minors onto the quotient inserts the determinant of the first block. For ordinary $p$ use
$$
            p-a_p\sigma^{-1}+\sigma^{-2}
                       =(p-\alpha\sigma^{-1})(1-\alpha^{-1}\sigma^{-1}).
$$
The first factor is a unit, and the second is an associate of $\sigma^{-1}-\alpha$. At nonanomalous primes the numerator in (4) is already a unit by augmentation. This proves (4) uniformly. In particular replacing the point group by its logarithm without the torsion term would not justify (4).

## The augmented determinant and point entries

Let $D$ be the global matrix with full conditions at $p$ and the ramified tame primes, and let $D_p$ be the differential for $S_p$. Represent singular localization by a chain map between the two free complexes. Its shifted fiber has, in degrees one to three, the form
$$
    P^1\longrightarrow P^2\oplus S_p^1\longrightarrow S_p^2 .
$$
The second map is surjective: it is so modulo the maximal ideal by derived base change to the rational field and residual duality. In detail, the dual condition at $p$ is again finite by (3) and the Kummer annihilator. The residual cofiber dual triangle identifies the dual complex with finite condition there and strict at the ramified tame primes, with duality shifted by three. Its $H^0$ is zero since global invariants vanish and the local conditions map injectively on $H^0$. For the latter assertion at $p$ use the degree-zero Kummer identification in the proof of (3) at level $p$. The fixed bad complex is acyclic at the retained primes. Thus there is a square two-term free model, with determinant denoted by $\Delta_f$, well defined up to unit.

The relation between this determinant and the rational singular coordinate can be seen without choosing a splitting of $L$. Use any free bases for the complexes. Since the last map is onto, split it by a section and calculate the determinant in its kernel. Over the rational group ring this is, up to an integral basis unit and sign, the scalar of the localized global cofactor in the basis of the local cofactor. Indeed in each field factor the local differential is onto, so choose a basis consisting of its cofactor and preimages of the target basis. This has determinant $\pm1$ in the original local source basis by the definition of signed minors. Use the preimages to split the last map and eliminate the other components of localization. The remaining determinant is just the global differential with the one singular-coordinate row appended. Two splittings differ by a triangular matrix of determinant one. This proof allows the global determinant to be zero in any of the factors.

Write $e_f=\operatorname{Tr}_{\mathbf Q(\mu_f)/F}\zeta_f$ for squarefree tame $f$ with every factor present, and take the real Kato class with the bad Euler factor restored. Then $e_f$ generates $O$ over $R$ by R2721. By R2753 and (4),
$$
        Z_f=\frac{f p\exp^*(\operatorname{loc}_p y_F^{\rm Kato})}
                         {(p-a_p\sigma^{-1}+\sigma^{-2})e_f}
                  =u\Delta_f,\qquad u\in R^\times.                 \tag{5}
$$
Here division by $e_f$ means extracting the normal basis coordinate, and the unit $f$ is prime to $p$. The expression on the left is initially rational; the denominator is nonzero at all characters by Frobenius weights. Thus (5) proves the required integral divisibility even at anomaly. The primitive character calculation, the missing-factor projection law and both sums of R2737 (2) are identities over the rational group algebra and hence continue to hold integrally by (5).

At augmentation, the usual compact kernel and dual strict kernel in the comparison with one or two tame primes are consequently exactly those in R2741 and R2749. With only silent primes the augmentation cokernel is the dual of the entire rational discrete Selmer group by (3) and Poitou–Tate. In particular the torsion length when the primary is finite is unchanged, including at $p$ with local torsion. For the local entries of the Bockstein there is one further compatibility to check. After reduction modulo $m=p^a$, the finite condition (2) in degree one is precisely the image of points modulo $m$, and the degree-zero map identifies the local $m$-torsion. Equivalently the finite condition is represented by flat cohomology of the good $m$-torsion: this follows by the Kummer sequence, Lang's theorem and Hensel lifting, with the comparison to the compact condition given by compatible Kummer maps. For an unramified regular twist the same Kummer description follows by Shapiro over the finite unramified base. For the first-order lift of an actual point, take a norm preimage in the unramified extension and apply the group-ring map to the dual numbers. Such a preimage exists by (2) and its norm calculation. It gives the required lift in the derived finite condition whose actual cocycle is flat. This last construction suffices for all the point entries used here. The same trace argument works for a split semilocal algebra.

There is an important change to the fiber product argument of R2694 just after its equation (8). In its notation put $V=E[m]$. The image of the actual local fiber product cocycle in the two factors comes from flat classes as just checked. The two bottom classes agree over $\mathbf Z_p$ by injectivity into the generic fiber for finite flat torsors. Hence a flat fiber product preimage exists. Its generic fiber need **not** be the unique preimage: the difference from the prescribed cocycle class is in the image of the connecting map from $H^0(\mathbf Q_p,V)$. But $H^0(\mathbf Z_p,V)=H^0(\mathbf Q_p,V)$ by properness of the finite group scheme. By functoriality this entire image also comes from flat cohomology. Thus the prescribed class itself is flat and its obstruction lies in the image of $H^2_{\rm fl}(\mathbf Z_p,\mu_m)=0$. Equally, when subtracting a finite lift, changing a trivialization by a local invariant changes the lower class by the boundary of a flat section. It pairs trivially with the finite test point. These arguments replace the use of uniqueness at a nonanomalous place.

It follows that the local invariant at $p$ vanishes by the flat two-step calculation of [R2694](../notes/2026-12-12-one-integral-poincare-point-reads-the-entire-prime-power-tame-point-pairing-and-its-regulator.md), even if there are local invariants. The global degree-two localization kernel used there vanishes by the same full division image argument. For existence of the testing silent directions, the geometric uniformity proof of R2694 only uses the two global point classes, the full joint translations and the biextension commutators, none of which use nonanomaly. Symmetry at the silent places follows there by the interchange law. We can therefore first take one common scalar as in R2725 using (5), and then use the extra-precision comparison of R2741 and R2749 verbatim on the tame variables. This proves (1).

In particular, with $h_p=v_p\gamma_p$, one has for **every** sufficiently large $p$
$$
         v_p\operatorname{ord}T_q
                =\max(0,v_p\operatorname{ord}R_q-h_p).
$$
A finite list of arbitrary sufficiently large primes at prescribed depths now admits a common split calibration by R2745, even if the list includes both anomalous and supersingular primes. The infinite support question for $T_q$ on this fixed curve is equivalent to infinitude of finite usual primary groups: in the reverse direction calibrate at depth $h_p+1$ for each finite $h_p$. The geometric calibration does not establish that there are infinitely many such $p$.
