# Exact fixed-field variation of a common actual Selmer subspace

Fix a sufficiently large maximal exceptional pair $(E,p)$ as in [the maximal-prime reduction](R2119-one-preselected-quotient-for-all-maximal-exceptional-pairs-without-integrality.md). Take $s,r$ as in the last paragraph of [the mixed-square theorem](R2119-simultaneous-local-detection-and-saturation-on-actual-mixed-isogeny-squares.md), both greater than $p$. Keep the fixed field and module
$$
 H=\mathbf Q(\mathbf P E[r],\mathbf P E[s]),\qquad
 G=\operatorname{Gal}(H/\mathbf Q),\qquad
 W=\mathrm{St}_r(\mathbf F_p)\otimes\mathrm{St}_s(\mathbf F_p)
$$
where $\mathrm{St}$ denotes line augmentation. Then $G$ is the product of the two full projective groups, of order prime to $p$. The two nonisomorphic simple derived groups rule out a common nonabelian quotient, and the only two quadratic quotients are distinct by the cyclotomic determinants. Similarly $H$ is disjoint from $\mathbf Q(\zeta_p)$. The $G$-module $W$ is absolutely irreducible, nontrivial and of dimension $rs$.

For each prime $t\ne p,r,s$ with
$$
          t\not\equiv\pm1\bmod p,\qquad
                    v_p(t^{p-1}-1)=1                              \tag{1}
$$
use the fundamental component of $J_t$ and its residual module $M_t$. These are available independently of the original mod-$t$ image by [the unique system theorem](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md) and Sections 5–6 of [the type exclusion](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md), whose representation-theoretic arguments use only the auxiliary congruences. Use the cusp-preserving identification of [the intersection theorem](R2119-exact-intersection-of-two-actual-degeneracy-images.md) to identify $M_t$ with the common module $M=M_r$.

The mixed-square theorem gives a single explicit equivariant injection
$$
                \xi:W\hookrightarrow H^1(H,M)                    \tag{2}
$$
from actual differences on $J_r$. It remains injective after projection to $\mu_p$, is unramified outside $p$ and is locally Kummer for the native $r$ component. Denote by $\mathcal S_t$ the $[p]$-Selmer group over $H$ on the $M_t$ summand, using the actual direct Hecke projection.

**Theorem.** Fix a conjugacy class represented by $g\in G$ and $d\in\mathbf F_p^\times\setminus\{1,-1\}$. Among primes (1) unramified in $H$ with $\mathrm{Frob}_H(t)$ conjugate to $g$ and $t=d\bmod p$, the relative natural density for
$$
                             \xi(W)\subset\mathcal S_t
$$
is exactly
$$
                                  p^{-\dim W^g}.                 \tag{3}
$$
Outside a fixed finite set either this inclusion holds or the intersection is zero. When inclusion holds the copy lies in the projected Mordell–Weil quotient modulo $p$ or injects into the projected Tate–Shafarevich group killed by $p$. In the second case its image in cohomology under the actual degeneracy difference to $J_{rt}$ is zero.

In particular, for $g$ a full $(r+1)$-cycle on the first lines and the identity on the second, every such prime outside the finite set works. At primes splitting completely in $H$ the proportion is $p^{-rs}$. The receiving modular factor varies without changing the field, the original class or the two auxiliary primes used to construct it.

## 1. The local test

At places over $p$ the two Kummer conditions agree. Use the supporting abelian subvarieties in the lower Jacobians as in [the residual integral theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md). They give the entire localized Tate modules and localized points modulo $p$, since the complementary quotient has zero localized Tate module and hence zero localized Kummer image and torsion. Over $\mathbf Q_p(p^{1/(p+1)})$ both have good reduction and the specified residual models are isomorphic by the integral theorem. Base change to the compositum with $H_v$. For an abelian scheme over this local integer ring its local Kummer image is exactly the flat cohomology of the kernel, by properness and vanishing of first flat cohomology of the abelian scheme (Lang over the residue field and smooth lifting). This commutes with the direct Hecke idempotents. Descent of this equality uses restriction and corestriction, since the splitting field of $X^{p+1}-p$ has degree dividing $2(p+1)$ and norms of points are points.

Away from $p,t$ the receiving Jacobian has good reduction and its condition is the whole unramified subgroup. At $t$ its localized image is exactly the cyclotomic summand in cohomology, using the splitting over $\mathbf Q_t$ with the specified rational line $C$ and the torus line $\mu_p$. Indeed the native factor is split toric with constant period lattice. Every point lifts to the torus by vanishing of first cohomology of that lattice. Conversely Kummer classes of split torus points exhaust the cohomology of its $p$-torsion by Hilbert 90. The localized cocharacter lattice has rank one, so its image is precisely $H^1(H_w,\mu_p)$, even if $H_w$ contains $\mu_p$. See also [the split torus calculation](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md), §2.

Thus the sole test is that the $C$ coordinate of the unramified classes at all $w\mid t$ vanish. Here $C$ is the eigenline of eigenvalue one of rational Frobenius and the other eigenvalue is $d\ne1$. It suffices to test the entire $W$ at one $w$ by equivariance. The globally passing subspace is $G$-stable, hence zero or all of $W$.

## 2. The actual Kummer field

Put $D=\operatorname{Hom}_{\mathbf F_p}(W,M)$. Since $|G|$ is a unit, inflation-restriction identifies (2) with a cohomology class over $\mathbf Q$ in $D$. Choose a cocycle $z$ representing it. Let $K_0=H\,\mathbf Q(M)$ and let $K_1$ be the field cut out by the affine representation
$$
               \gamma\longmapsto (z(\gamma),\gamma|_{K_0})
                   \quad\text{in }D\rtimes\operatorname{Gal}(K_0/\mathbf Q).
$$
The fields $\mathbf Q(M)$ and $H$ are disjoint. Indeed the former has Galois group a nontrivial unipotent line acted on by the full cyclotomic character through its inverse, by the residual theorem, so its prime-to-$p$ quotients all come from $\mathbf Q(\zeta_p)$.

The translation subgroup $\operatorname{Gal}(K_1/K_0)$ is all of $D$. First its projection to $\operatorname{Hom}(W,\mu_p)$ is nonzero. Otherwise the $\mu_p$-projection of (2) would inflate from $H^1(\operatorname{Gal}(K_0/H),\mu_p)$ on which $G$ acts trivially by the direct product just proved. This contradicts its injectivity on the nontrivial simple module. The projection is therefore surjective by simplicity. Applying a nonidentity unipotent in $\operatorname{Gal}(\mathbf Q(M)/\mathbf Q)$ minus one to the translation subgroup produces all of $\operatorname{Hom}(W,C)$ as well. This proves the assertion.

The cyclotomic layer of degree $p$ over $\mathbf Q$ in $\mathbf Q(\zeta_{p^2})$ is independent of $K_1$. Indeed a homomorphism of $\operatorname{Gal}(K_1/\mathbf Q)$ to $\mathbf F_p$ must vanish on translations because $D$ has no trivial $G$ quotient. It then vanishes on the direct product quotient since $G$ has order prime to $p$ and the unipotent line is a commutator. Consequently requiring a nonzero Fermat quotient in (1) does not bias the translation count at fixed $g,d$.

## 3. Counting the passing lifts

Take a Frobenius lift $\sigma$ above $g$ and a fixed matrix $A$ on $M$ with cyclotomic character $d$. Put $f=\operatorname{ord}(g)$ and let $\pi_C$ be projection to the $1$-eigenspace along the $d$-eigenspace of $A$. Frobenius over the chosen place of $H$ is $\sigma^f$. The test of Section 1 is
$$
    0=\pi_C z(\sigma^f)
     =\pi_C z(\sigma)\sum_{j=0}^{f-1} g^{-j}
                       \quad\text{in }\operatorname{Hom}(W,C).     \tag{4}
$$
This uses $\pi_C A^j=\pi_C$. Changing the cocycle representative contributes zero since $g^f=1$ and $\pi_C(A^f-1)=0$. The sum is $f$ times projection to $W^g$, with $p\nmid f$. As the Frobenius lift runs over the full fiber above $(g,A)$, $z(\sigma)$ runs once over $D$. Thus (4) has exactly the proportion (3), the same for each allowed $A$. The condition is invariant under conjugacy as it tests the whole space at all places. Chebotarev and independence of the degree-$p$ layer prove (3). The full-cycle case follows since an invariant vector on the first permutation set is constant and $p\nmid r+1$.

Finally the Selmer exact sequence and simplicity of $W$ give the claimed alternative. In the second case compose $M_t\to J_t[p]$ with the difference of pullbacks to $J_{rt}$. By the intersection theorem this agrees, under the chosen identification, with the map through $M_r$. The latter sends (2) to an actual Kummer class on $J_{rt}$ and hence to zero in $H^1(H,J_{rt})$. This proves visibility in the stated sense. No finiteness of the entire Tate–Shafarevich group is required.

The density does not on its own limit the number of receiving quotients with a point or a visible class.
