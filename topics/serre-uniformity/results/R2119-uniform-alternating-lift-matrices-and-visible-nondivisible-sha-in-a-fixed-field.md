# Uniform alternating lift matrices and visible nondivisible Sha in a fixed field

Assume the hypotheses and notation of [the second-lift comparison](R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field.md). Fix a conjugacy class $g$ in $G$ and a cyclotomic residue $d\ne0,\pm1$ satisfying
$$
                  1,d,d^{-1}\notin\operatorname{Spec}(g|W).
$$
Consider the primes $t$ unramified in $H$ with this Frobenius class, $t\equiv d\bmod p$ and $q_p(t)\ne0$. Put $D=\dim X$.

**Theorem.** On this set of primes the actual second-lift pairing $B_t$ on the fixed space $X$ is uniformly distributed among all alternating forms. Each matrix in any fixed basis occurs with relative natural density
$$
                               p^{-D(D-1)/2}.                    \tag{1}
$$
The same holds on further fixing a compatible Frobenius class in the compositum $H K_p$, with $K_p$ as in [the local second-layer theorem](R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level.md).

For every sufficiently large maximal exceptional pair take the two primes of [the parity theorem](R2119-parity-and-a-second-independent-copy-in-the-common-actual-selmer-space.md), with $s\equiv3\bmod4$ and $r\equiv1\bmod\operatorname{lcm}(4,p-1,s+1)$. Put $H=\mathbf Q(\mathbf P E[r],\mathbf P E[s])$, $W=\mathrm{St}_r\otimes\mathrm{St}_s$ and let $g$ act by a full $(r+1)$-cycle on the first lines and trivially on the second. Then $D$ is positive even. For the relative proportion
$$
                         \prod_{j=1}^{D/2}(1-p^{1-2j})            \tag{2}
$$
of these receiving primes, the localized Mordell–Weil group on $J_t$ has zero $W$ multiplicity over $H$, and the full $W$-isotypic Selmer group $W\otimes X$ maps injectively into
$$
       \Sha(J_t/H)[p]\big/\big(p\,\Sha(J_t/H)[p^2]\big)
$$
on the indicated Hecke component. The original mixed-square copy in this group becomes zero under the actual difference of pullbacks to $J_{rt}$. In particular over this one fixed field there are infinitely many distinct receiving levels with an actual nonzero visible $W$ of classes of order $p$ outside $p\Sha$. No finiteness of the whole group is assumed.

## 1. Translations for a whole basis

Take a basis $a_1,\ldots,a_D$ of $X$, read as cocycles on $\Gamma$ with values in $V=M\otimes W$. Choose it so that the first $a$ classes have independent projections in $H^1(H,\mu_p)\otimes W$ and the remaining $b=D-a$ have zero projection. Choose the last $b$ cocycles with values in $C\otimes W$, possible by inflation-restriction in prime-to-$p$ degree and exactness of the coefficient sequence. Fix a generator $e_0$ of the rational line $C$.

On the absolute Galois group over $K_0=H\,\mathbf Q(M)$ these cocycles give homomorphisms. The simultaneous image contains the entire subgroup
$$
                          (C\otimes W)^D.                        \tag{3}
$$
Indeed $H$ and $\mathbf Q(M)$ are disjoint as in §2 of [the fixed-field theorem](R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md). The restriction kernel from $H$ to $K_0$ on classes with coefficients $M$ or $\mu_p$ is inflated from $\operatorname{Gal}(K_0/H)$ and has trivial $G$ action. Thus restriction is injective on the $W$ multiplicities. The projected first $a$ translations fill $(\mu_p\otimes W)^a$ since a proper $G$-submodule would give a nontrivial scalar relation by absolute simplicity. Likewise the last $b$ translations fill $(C\otimes W)^b$. The joint image is stable under the product group acting on these coefficients. Applying a nonidentity unipotent of $\operatorname{Gal}(\mathbf Q(M)/\mathbf Q)$ minus one gives arbitrary $C\otimes W$ entries in the first $a$ coordinates with the remaining entries zero. Subtraction proves (3).

## 2. Independent changes of the correcting cochains

For each $i<j$ take $h_{ij}$ on $\Gamma$ with $dh_{ij}=a_i\cup_\star a_j$ as in the comparison theorem. All these cochains, the cocycles $a_i$, the actions on $W,M$ and the finite data of $K_p$ factor through one finite Galois quotient $\Delta$ by continuity. One may take an open normal subgroup refining all their finite clopen partitions.

Fix $i<j$. Choose elements $\alpha,\beta$ acting trivially on $K_0$ whose simultaneous translations have just $e_0\otimes w$ in coordinate $i$ and $e_0\otimes w'$ in coordinate $j$, respectively, with $(w,w')=1$ for the symmetric pairing. This is possible by (3). Let $\kappa_{ij}$ be their commutator. It is trivial on $H K_p$: besides the actions already fixed, the defining data of $K_p$ are cyclotomic and a cocycle $Z$ which is additive on this subgroup. All $a_k$ vanish on the commutator. On this subgroup the identity
$$
        h_{kl}(xy)=h_{kl}(x)+h_{kl}(y)-a_k(x)\star a_l(y)
$$
shows that $h_{kl}(\kappa_{ij})=0$ for $(k,l)\ne(i,j)$, while $h_{ij}(\kappa_{ij})$ is up to sign the nonzero functional
$$
                         y\longmapsto\langle y e_0,e_0\rangle .
$$
It spans $C^2\subset\operatorname{Sym}^2 M$, paired with the lower-left entry of $A$. This calculation uses the symmetric dot product on $W$, including when $w,w'$ are distinct. The commutators thus change these entries independently.

## 3. From changes of Frobenius to the actual matrices

Take any allowed element $\sigma$ of $\Delta$. Since $\sigma-1$ is invertible on $V$ by the spectral hypothesis, choose $v_k$ so that replacing $a_k$ by $a_k+dv_k$ makes it zero at $\sigma$. The same choice works at every left translate by products of the above commutators. The correcting cochain can be changed by
$$
                v_i\cup_\star a_j-a_i\cup_\star v_j+
                                             v_i\cup_\star dv_j.
$$
Its differential is exactly the required change. The values of these corrections are identical at the translates, since the actions and the original cocycle values are identical. All these cochains still factor through $\Delta$.

At a prime realizing such an element as Frobenius, all adjusted $a_k$ vanish on the whole local group: inertia is trivial on the data and the Frobenius value is zero. Each adjusted $h_{ij}$ is consequently an unramified local cocycle. For two distinct primes realizing the very same element, the comparison formula gives identical $B$ matrices. Indeed the two local terms use only the projection of $h_{ij}(\sigma)$ to the $1$-eigenline $C^2$ along the two other eigenvalues $d,d^2$, and the lower coefficients have opposite valuations $\Lambda_p/q_p(t)$ and $-\Lambda_p/q_p(u)$. These cancel since $q_p(t)=q_p(u)$ by the cyclotomic data modulo $p^2$. Thus the matrix is a function of an allowed element of $\Delta$, invariant under conjugacy since one may choose either Frobenius representative at the same prime.

Now compare distinct allowed elements related by a commutator translation, using primes realizing them by Chebotarev. They agree on $H K_p$; their projected $h$ values differ by the specified $C^2$ entry. The two local terms of the comparison therefore change the single upper triangular matrix entry by a nonzero scalar, common on the orbit, times the chosen increment. Here local reciprocity pairs an unramified character with a Kummer class by its Frobenius value times the valuation. The scalar is nonzero by $\Lambda_p\ne0$ and $q_p(t)\ne0$. All other upper entries stay fixed.

For precision about counting, the subgroup generated by the commutators maps onto the additive space $(C^2)^{D(D-1)/2}$ by their $h$ values, with fibers of equal size. Its left translations keep the allowed set and the prescribed projection to $H K_p$ fixed. Within each such orbit all upper triangles occur equally often. Alternation determines the rest of the matrix. Counting group elements by Chebotarev gives (1). This argument avoids any assumption of independence of separately selected local symbols.

## 4. Rank and visibility

In the application, $\gcd(r+1,p-1)=2$. On the first augmentation a full cycle has all the nonidentity $(r+1)$-st roots as eigenvalues. This proves the spectral hypothesis for every $d\ne0,\pm1$. The prescribed sets have positive density by disjointness from the cyclotomic field of conductor $p^2$, since $H$ has prime-to-$p$ degree and is disjoint from $\mathbf Q(\zeta_p)$. The parity theorem gives $D\ge2$ even. Counting nonsingular alternating forms by $\mathrm{GL}_D/\mathrm{Sp}_D$ yields (2).

For a nonsingular form the lifting kernel is zero. All actual point classes lift by Kummer at height two, and the same holds on taking $W$ multiplicities by averaging with the free lift $W_2$. Thus the localized $W$ part of the Mordell–Weil quotient modulo $p$ is zero. Its free lattice has no such constituent either, by reduction for prime-to-$p$ groups. The Selmer exact sequence now places the whole $W$ part in $\Sha[p]$.

If a class there belongs to $p\Sha[p^2]$, lift a preimage in $\Sha[p^2]$ to the height-two Selmer group. The difference from the given class after reduction is an actual Kummer class, which also lifts. Hence any such class has a Selmer lift. This argument passes to multiplicities: a map from $W_2$ to the image modulo $p$ lifts equivariantly by first lifting on a free basis and averaging since $p\nmid |G|$. Therefore the indicated injection into the quotient holds. Finally [the fixed-field visibility argument](R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md), §3, kills the original copy in $H^1(H,J_{rt})$.

The result gives a rank exclusion for these specific receivers and identifies what carries the surviving actual classes there. The two native lower levels producing the original point do not fall under this rank exclusion.
