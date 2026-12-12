# A simultaneous Kummer test at both pole signs and at arbitrary cyclotomic depth

Fix $p>73$ with $p\equiv1\bmod8$ and write $J=J_{\rm ns}^+(p)$, $\mathcal T$ for its local dyadic Eisenstein order, $D=\operatorname{rank}_{\mathbf Z_2}\mathcal T$ and $e$ for the number of quadratic twists of prime-level forms in this localization as in [the full support theorem](R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source.md). Let
$$
       W=(T_2J)_{\mathfrak m},\qquad \rho:G_{\mathbf Q}\to\operatorname{Aut}(W)
$$
using $T_2J$ for the 2-adic Tate module. Fix an inertia element $\gamma$ at $p$ lifting a tame generator and put $g_+=1$, $g_-=\gamma^{(p-1)/2}$. The $p$-adic cyclotomic character of $\gamma$ can and will be taken to be the Teichmüller lift of its residue by adjusting by wild inertia. This does not change its action on $W$. Fix a finite Galois extension $F/\mathbf Q$ unramified at $p$.

**Theorem (proved).** For either sign, $n\ge1$ and $k\ge1$, take the Chebotarev set of primes $r\nmid 2p$ specified by
$$
 \begin{gathered}
    r\equiv\pm1\bmod p^n,\qquad r\text{ split completely in }F,\\
    \rho(\operatorname{Frob}_r)\bmod 2^k
        \ \text{conjugate to }\rho(g_\pm)\bmod2^k
          \text{ in the Galois image}.
 \end{gathered}                                                     \tag{1}
$$
The set has positive density. Inside it there is a finite Galois test, independent of the hypothetical non-CM point, that every actual pole must pass. Its passing set has relative density at most
$$
          2^{-d_\pm\max(0,k-B)},\qquad d_+=2D,\quad d_-=2D-e,       \tag{2}
$$
with $B$ independent of $n,k$ and of the sign. In particular each of the two pole classes modulo $p^n$ contains a positive-density set of impossible primes, even under the auxiliary splitting condition. The constant can depend on $p,F$ and the fixed CM source. The estimate concerns relative density in (1), whose own density can decrease with $k$.

## The fixed translation module

Fix an odd-class-number inert maximal CM trace $Z$ and set $Y=(T_\ell-1-\ell)Z\in J(\mathbf Q)$, with $\ell$ as in [the torsion theorem](R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part.md). We mean the class of the displayed degree-zero divisor. Let $b:G_{\mathbf Q}\to W$ be the projection of a compatible 2-division cocycle of $Y$. Let $2^h$ be the exponent of the dyadic localized geometric cusp subgroup. By [the pole reduction theorem](R2119-the-exact-reduction-image-of-the-rational-module-at-each-pole.md), for every true pole $r$ the $\mathfrak m$-part of the 2-primary reduction of $Y$ is killed by $2^h$. In particular for $\sigma$ an arithmetic Frobenius there the following test must hold:
$$
               2^h b(\sigma)\in(\rho(\sigma)-1)W+2^k W.            \tag{3}
$$
Indeed the finite Kummer class reduces compatibly at $r\ne2,p$ by good reduction and étaleness of the division problem. A class with zero dyadic component is divisible by $2^k$ in the corresponding finite group after projection. This gives (3) by the finite-field Kummer map. The test is invariant under change of cocycle and conjugation, and uses only the finite affine action modulo $2^k$.

Let $H$ be the kernel on $T_2J$ over $F(\zeta_p)$. We claim $b(H)$ contains $2^a W$ for some $a\ge0$. It is a closed additive subgroup and is stable under $G_{\mathbf Q}$ by the cocycle identity and normality. The rational Kummer map
$$
     J(\mathbf Q)\otimes\mathbf Q_2\longrightarrow
                          H^1(G_{\mathbf Q},T_2J\otimes\mathbf Q_2)
$$
is injective by the finite Kummer sequences and finite generation. It commutes with the rational good Hecke action. After extending scalars to a finite splitting field of the Hecke algebra the projection to each geometric system of $\mathcal T$ is nonzero on $Y$ by the full support theorem. These projections on cohomology remain nonzero on restriction to $G_{F(\zeta_p)}$ by restriction and corestriction over characteristic zero.

They stay nonzero on $H$. Otherwise by inflation-restriction a projected class over $F(\zeta_p)$ would come from the 2-adic image on $T_2J$. That image contains a nonidentity scalar by F. A. Bogomolov, *Sur l'algébricité des représentations $\ell$-adiques* (1980), or the Bogomolov–Serre theorem as stated in G. Baldi, R. Richard and E. Ullmo, [*Manin–Mumford in arithmetic pencils*, Theorem 2.2.1](https://www.ihes.fr/~/ullmo/publications/maninmumford-2024.pdf). A central scalar $\lambda\ne1$ kills rational first cohomology in the sense that $\lambda-1$ annihilates it and is invertible, by comparing a cocycle on the two orders of a product with that scalar.

Finally $W[1/2]$ over the splitting field is a sum of pairwise inequivalent absolutely irreducible two-dimensional Galois systems, each once, by the newform decomposition, multiplicity one and irreducibility of the weight-two newform representations. The systems are distinguished by good traces. The stable span of $b(H)$ therefore contains all of them, proving the claim. For $H_n=H\cap G_{\mathbf Q(\zeta_{p^n})}$ one has $b(H_n)=b(H)$: the quotient of the two images is both a finite $p$-group and a pro-2 group. This gives the required uniformity in $n$.

## Counting

Condition (1) contains the conjugacy class of the actual element $g_\pm$ on the finite data because $F$ is unramified at $p$. Set
$$
       L_\pm=W/\operatorname{sat}\big((\rho(g_\pm)-1)W\big),
$$
where saturation is inside $W$. These free modules have ranks $d_\pm$. For the minus sign every dyadic principal type has order dividing $(p-1)/2$ and has finite inertia, so $g_-$ acts trivially. On each quadratic twist of a Steinberg system the same power removes the character and preserves nonzero rank-one monodromy. This proves the rank formula by [the dyadic type decomposition](R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer.md).

Condition on one fixed element of the finite linear and field data in (1), conjugating to use $\rho(g_\pm)$ modulo $2^k$. In the finite extension also recording the affine action, the translation coordinates above this element are uniform on a coset containing the directions $2^a W/2^kW$ for $k\ge a$, by the claim for $H_n$. Projecting (3) to $L_\pm/2^k L_\pm$ requires that the translated vector be killed by $2^h$. In each coset of these directions the passing fraction is at most $2^{-d_\pm\max(0,k-a-h)}$. Conjugation preserves this bound. Chebotarev on the joint finite extension proves (2) with $B=a+h$. This argument also works with a finite prescribed splitting extension $F$ of arbitrarily large degree, with no linear disjointness from the torsion fields assumed.
