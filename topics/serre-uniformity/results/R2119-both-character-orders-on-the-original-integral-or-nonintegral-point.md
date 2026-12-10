# Prescribing both character orders on the original integral or nonintegral point

**Proved.** Let $E/\mathbf Q$ be non-CM, $p$ a sufficiently large actual nonsplit-normalizer prime, $C=\mathbf F_{p^2}^\times$ its actual Cartan, $Z=\mathbf F_p^\times$ the scalar subgroup and $T=\ker N_{\mathbf F_{p^2}/\mathbf F_p}$. Write $m=p-1$, $n=p+1$. Fix **any** odd character $\phi$ of $C$, put $\alpha=\phi|_Z$, and write
$$
       h=\operatorname{ord}\alpha,\qquad
       d=\operatorname{ord}(\phi|_T),\qquad \eta=\chi_{-3}.
$$
For any fixed $\epsilon>0$ suppose $h>2$ and $hd>p^\epsilon$, with the threshold for $p$ allowed to depend on $\epsilon$. Then there is a weight-two newform $f$ of exact level $9p$ with character $\alpha\eta$ and an odd-central spin $W$ at three for which the **prescribed** block
$$
             R_\phi\otimes W,\qquad R_\phi=\operatorname{Ind}_{K}^{\mathbf Q}\phi
$$
has nonzero logarithmic detection on the actual marking of $E$. As usual $K$ is the actual rotation field and the characters are pulled back through the division representation. In particular for every auxiliary embedding the finite class space of
$$
                 V(f)\otimes R_\phi^\vee\otimes W^\vee
$$
has nonzero localization. There is no denominator, height, contact-orientation or good-twist condition. The form may depend on $\phi$.

In particular one may keep **any prescribed primitive** $\alpha$ modulo $p$ (order $p-1$) and specify **each extension** to $C$. One may instead fix any odd $\alpha$ of order greater than two and prescribe every extension with primitive restriction to $T$.

## 1. Two short integral operators

If $A=\langle a\rangle$ is cyclic of order $r$ and $j\mid r$, put
$$
             P_{A,j}=\left(\sum_{i=0}^{r/j-1}a^{ji}\right)
                           \prod_{\ell\mid j,\ \ell\ {\rm prime}}
                                            (1-a^{j/\ell}).
$$
A character survives exactly when it has order $j$: the first sum imposes order dividing $j$, and the factors exclude every proper divisor. The sum of absolute values of the coefficients is at most $(r/j)2^{\omega(j)}$.

Apply these operators to $Z,T$ with $j=h,d$ respectively, acting on the nonzero $p$-vectors in a fixed full frame. These are permutations of the original labels, not presumed to be automorphisms of the vector-level modular curve. Their product $P$ is nonzero on the permutation space because $C$ acts regularly there and $\phi$ survives. It lies in the odd part for $-1$ by the two orders: both $m/h$ and $n/d$ are odd, and $h,d$ are even. At three take $Q$ to be $48$ times the sum of the two central idempotents in the group algebra of $\mathrm{GL}_2(\mathbf F_3)$ for the odd-central cuspidals. These are the two spins described in [the level $9p$ theorem, §2](R2119-two-odd-central-types-and-a-positive-triple-product-zero-for-every-individual-form.md). The sum is rational since the set of these representations is invariant under coefficient conjugation; the character formula makes $Q$ integral. Its coefficients vanish on the nonspecial-linear coset, because the determinant twist interchanges the spins. It is odd for the central sign. Write $c$ for its absolute coefficient sum, an absolute constant.

On the curve $Y$ classifying a $p$-vector and a full three-basis take a single original label $x$ and put $B=PQ[x]$. This is an integral divisor on one geometric component. It is nonzero: before simultaneous sign the actions are the two regular actions on nonzero vectors and three-bases, and the simultaneous sign combines equal coefficients, not opposite ones. The only identifications are by that sign since $E$ is non-CM. The divisor has degree zero by oddness. Its positive degree is at most
$$
               c\frac{mn}{hd} 2^{\omega(h)+\omega(d)}
                               \le p^{2-\epsilon+o(1)}.
$$
Here $2^{\omega(j)}\ll_\delta j^\delta$ for every $\delta>0$, by separating primes below $2^{1/\delta}$. Hence [the small-divisor theorem at five](R2119-a-uniform-small-divisor-theorem-for-the-original-marking-by-hecke-at-five.md) gives $[B]$ of infinite order.

## 2. The precise form on the vector-level Jacobian

At any chosen finite embedding the abelian logarithm of $[B]$ is nonzero, since the kernel on points over a finite extension is torsion. On the target $Y$ the $Z$-action is the $p$-diamond action and the three-basis group acts by relabeling. Hence some differential of diamond order $h$ and three-type one of the spins detects this logarithm. We give the local and rational-map details to specify exactly the forms obtained.

Use the arithmetic full-level realization of weight-two differentials on all Weil-pairing components, with the right action on markings and pullback on forms, as in the level $9p$ theorem. At $p$ the stabilizer of a vector is $K_1(p)$ in the appropriate basis, including the arbitrary second diagonal entry. Its invariants have conductor exponent at most one, and the nontrivial central character makes the exponent exactly one. At three let $K(3)$ be the principal congruence, and take its inverse-image extension by the subgroup $\operatorname{diag}(a,1)$ of $\mathrm{GL}_2(\mathbf F_3)$. Each spin contains a line fixed by this order-two subgroup: its nonidentity element has eigenvalues $1,-1$. The inverse image consists of matrices with diagonal $(a,1)$ modulo three and both off-diagonal entries divisible by three. Conjugating by $\operatorname{diag}(1,3)$ gives a group containing $K_1(9)$ (the bottom right entry need only be one modulo three). Thus any such representation has exponent at most two. Exponent at most one would give an upper-unipotent invariant and a principal type at 3 (the center here is ramified). Its $K(3)$-fixed type is the finite induction from the two distinct diagonal characters, irreducible of dimension four, not a spin. Indeed this finite induction is obtained just by restricting the principal series to the integral maximal compact and reducing modulo three. Therefore the exponent is two, and the odd character and conductor calculation of §1 there force supercuspidality.

At all other primes the system is unramified. Its newform $f$ therefore has level $9p$ and character $\alpha'\eta$ with $\alpha'$ of order $h$, and is non-CM by §1 of the level $9p$ theorem. To see the detecting maps directly, take invariants of the indicated order-two group at three and all its conjugate labels. On each spin its translates span, by irreducibility. The conjugation to level nine just used on differentials is the quotient by the selected order-three line with a lift of the transverse three-generator under the dual. The three lifts give the same differential up to the common multiplicity three since the character factors modulo three there. At $p$ use the image of the given vector under this degree-three quotient. These are rational maps or sums of maps to $X_1(9p)$, followed by projection to the newform quotient. The new line at level $9p$ on each such system has dimension one by newform theory. Consequently their $f$-differential pullbacks for the various systems and labels span the needed part on $Y$, and at least one pairing on $[B]$ is nonzero.

## 3. From orders to the prescribed full character

Use a full arithmetic $3p$-marking $P_0$ of $E$ and vary the vector in it to obtain the above maps from full level. Use the canonical degree adjustment $[P_0]-K_{\rm can}/(2g-2)$ on its component as in §4 of the level $9p$ theorem. The sum with the coefficients of $B$ gives exactly the same evaluation: each relabeling used in $P,Q$ preserves that component (for a scalar on the $p$-vector extend it to a determinant-one diagonal change on the frame). The canonical class on it is invariant, and the total coefficient is zero. Equivalently every vector-forgetting projection on a fixed component is obtained from one by such changes. Hence a nonzero logarithmic pairing was detected on the **original** marking.

The maps indexed by the vector and the three-basis carry the label action of the product of the $p$-normalizer and $\mathrm{GL}_2(\mathbf F_3)$. The action of $Z$ on maps in this coordinate is the diamond character $\alpha'$. The norm-one operator restricts their $C$-weights to order $d$ on $T$, by §1. If the map-space convention dualizes the permutation action, the same support condition follows by inversion. One may work in the differential image using an equivariant section: a map with zero differential in this coordinate gives zero logarithmic pairing. The standard paired-block decomposition therefore gives some $\phi'$ with the stated two orders, and a spin with nonzero pairing. There is no fixed weight under Frobenius since the center is odd. On restriction to the actual joint Galois image all assertions still follow from the equivariant evaluation on the rational label maps. In particular this argument does not require $T$ acting independently inside the actual joint division group.

All the odd $\phi'$ with these two orders form a single coefficient Galois orbit. Indeed for an exponent $a$ on a generator of $C$ the two data specify
$$
            (a,m)=m/h,\qquad (a,n)=n/d.
$$
Since $a$ is odd and $(m,n)=2$, this fixes $(a,mn)$, hence the exact order of the character of $C$. Apply a coefficient automorphism sending $\phi'$ to $\phi$ to all the maps, projectors and the newform coefficients. The nonzero pairing persists at the embedding composed with the inverse automorphism: the underlying tuple of actual points is unchanged, and the transformed coefficient combinations have the identical values there. This uses algebraic coefficients on the maps, not a field automorphism applied to a transcendental logarithm. It gives the stated center $\alpha$ and the requested pair $\{\phi,\phi^p\}$. Now [transport of the actual logarithm](R2119-transporting-the-actual-detected-logarithm-to-every-ordinary-place.md) proves the localization assertion.

## 4. In particular, the former common-wild-kernel obstruction

For a noncube $J$, let $\alpha$ be any fixed primitive character modulo $p$. Suppose inertia on $E[p]$ at three has order divisible by three. Its wild subgroup is the order-three subgroup of $T$. If the spins are wild, take **each** extension of $\alpha$ trivial on that subgroup; if the spins are tame, take each extension nontrivial there. The two sets have sizes $(p+1)/3$ and $2(p+1)/3$ respectively since $\widehat{C/Z}$ restricts onto its character group. For each indicated extension the theorem gives an $f$ and a spin satisfying
$$
         \operatorname{ord}_{s=1}
            L(f\otimes R_\phi^\vee\otimes W^\vee,s)\ge 2
$$
with irreducible Artin tensor and positive sign by [the local sign theorem](R2119-the-unique-local-sign-obstruction-on-original-octahedral-three-types.md). The proof there applies to these maps as it uses only the localized class on the block, not the specific choice of modular parametrization. This applies **also to integral $J$**, including identical nontrivial wild kernels before taking the indicated projections. There is no assertion that one $f$ works for all the directions here.
