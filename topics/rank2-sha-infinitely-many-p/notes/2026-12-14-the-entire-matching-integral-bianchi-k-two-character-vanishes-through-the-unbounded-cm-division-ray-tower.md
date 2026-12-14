# The entire matching integral Bianchi K-two character vanishes through the unbounded CM division ray tower

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$. Write $k$ for a finite field of characteristic $p$ containing the two residual CM characters of $E[p]|_{G_K}$. In this note denote those characters by $\alpha,\beta$, so $\alpha\beta=\omega$ is the mod-$p$ cyclotomic character. For the [matching Bianchi Satake envelope](2026-12-14-the-two-actual-kummer-symbols-in-the-matching-bianchi-satake-character-and-a-conjugate-commutator-for-the-squared-weil-regulator.md) put
$$
 \lambda=\beta^2,\qquad \chi=\lambda/\omega=\beta/\alpha .
$$
All conclusions also hold after interchanging $\alpha,\beta$. Let $p$ be sufficiently large, split or inert.

Fix a finite abelian extension $F/K$ containing $K(E[p])$, write its Galois group as $\Delta\times H$ with $H$ its $p$-Sylow subgroup, and let $F_0=F^H$. Impose the following condition on the ramification: at every $v\nmid p$ where $F/F_0$ is ramified, $\chi$ is nontrivial on the decomposition group $\Delta_v$ in $F_0/K$. There is no restriction on the degree or depth at $p$. Then
$$
 \begin{split}
  \bigl(\operatorname{Pic}(\mathcal O_F[1/p])/p\otimes k\bigr)^\chi&=0,\\
  \bigl(K_2(\mathcal O_F)\otimes W(k)\bigr)^{[\lambda]}&=0 .
 \end{split}                                                           \tag{1}
$$
Superscripts are character spaces for the prime-to-$p$ group $\Delta$, and $[\lambda]$ is its Teichmüller lift. In particular the $p$-group can act nonsemisimply and the entire indicated module for it vanishes. The result includes every finite layer of the full CM division tower with any fixed old ray conductor, uniformly in the two study-place depths. In the application to a ray field not containing all of $E[p]$, first adjoin $K(E[p])$, a prime-to-$p$ extension over $K$. Transfer composed with restriction is then invertible on the relevant primary group. The character in the smaller field is understood when it factors through that field.

## The class group proof and auxiliary places

Let $Y$ denote the dual of the first group in (1), described equivariantly as homomorphisms $G_F\to k(\chi)$ unramified at all finite places and zero at places over $p$, fixed by $\Delta$. The target is trivial over $F$. This is the ideal class description of the ring with the primes above $p$ inverted. If $Y\ne0$, its $H$-invariants are nonzero by the elementary fixed-vector lemma for finite $p$-groups. We show that each $H$-invariant such homomorphism descends uniquely to a class in $H^1(K,k(\chi))$. In inflation–restriction for $F/F_0$, the kernel and obstruction are $H^1(H,k(\chi))$ and $H^2(H,k(\chi))$. The group $\Delta$ acts trivially on $H$ by abelianity and through $\chi$ on the coefficient, which kills the invariants of both cohomology groups. Taking $\Delta$-invariants is exact. Further descent from $F_0$ to $K$ is ordinary prime-to-$p$ restriction. This proves the claim without dividing by $|H|$.

At each $v\mid p$, the descended class restricts to zero over $F_w$. Local inflation–restriction gives possible error only in $H^1(\Delta_v\times H_v,k(\chi))$. It vanishes since $\chi$ is nontrivial on $\Delta_v$, already on inertia in the full mod-$p$ CM division field. At $v\nmid p$ the restriction upstairs is unramified. If the $p$-part of the local inertia of $F/K$ is zero, the descended restriction to inertia is zero by prime-to-$p$ descent. In the remaining case choose any lift of a member of $\Delta_v$ on which $\chi\ne1$. The inertia restriction, after passage to $F_0$, is a homomorphism on the finite $p$-inertia quotient of $F/F_0$. Conjugation on this quotient is trivial, whereas its coefficient is multiplied by $\chi$. Hence this restriction is zero as well. For clarity, this last argument takes place over $F_0$ where the coefficient is trivial: conjugating the inertia cocycle there gives the ordinary induced action on homomorphisms since coboundaries restrict to zero. One then descends the unramified condition through the prime-to-$p$ inertia in $F_0/K$.

Thus the descended global class has zero localization at $p$ and is unramified elsewhere. It belongs to the Bloch–Kato finite Selmer group of the off-diagonal adjoint character. At good nonstudy places this is the usual propagated unramified condition. At the fixed bad places inertia acts through a group of bounded order prime to the retained $p$; taking invariants is exact there and the unramified class maps to the corresponding divisible-coefficient finite group. That Selmer group is zero by the [fixed-level integral adjoint theorem](2026-12-14-integral-adjoint-localization-and-unique-local-normalizations-for-the-two-true-point-cup-primitives.md). The finite class maps injectively to the divisible-coefficient global cohomology because the latter coefficient has no invariants. It follows that $Y^H=0$, proving the class group assertion.

Without the additional ramification condition, let $D$ be the set of $v\nmid p$ for which $F/F_0$ has nontrivial inertia and $\chi|_{\Delta_v}=1$. The same descent injects $Y^H$ into the sum of the homomorphism groups from the $p$-parts of inertia at these $v$ to $k$. Indeed the kernel has the finite conditions just proved. Each such inertia quotient is cyclic by abelian tame ramification. Consequently
$$
 \dim_k Y^H\le |D|.                                                     \tag{2}
$$
Equivalently this bounds the minimal number of generators of the dual character block as a $k[H]$-module; it does not bound its total dimension by $|D|$.

## From the class group to the actual integral target

Put $U=\operatorname{Spec}\mathcal O_F[1/p]$. The Weil pairing gives $\mu_p\subset F$. Kummer on $U$, followed by tensoring with $\mu_p$, gives the equivariant exact sequence
$$
 0\to (\operatorname{Pic}(U)/p)\otimes\mu_p
 \to H^2_{\rm et}(U,\mu_p^{\otimes2})
 \to \operatorname{Br}(U)[p]\otimes\mu_p\to0.                           \tag{3}
$$
Extend coefficients to $k$. The Brauer term injects by global class field theory into the sum of the local invariant groups over places above $p$, tensored with $\mu_p$. Indeed the scheme class is unramified elsewhere, local integer rings of finite residue field have zero Brauer group, and all archimedean places are complex. The Galois stabilizer of one local invariant acts trivially on the invariant itself and by $\omega$ on the tensor factor. A $\lambda$-eigenvector for $\Delta$ must therefore vanish at that place if $\chi$ is nontrivial on its decomposition stabilizer in $\Delta$. This stabilizer equals $\Delta_v$: in the abelian product $\Delta\times H$ each local subgroup is the product of its prime-to-$p$ and $p$ parts. The nontriviality was checked at both types of study prime. Thus the $\lambda$ part of (3) comes entirely from the $\chi$ class group.

For odd $p$, Tate's comparison for $K_2$ of the $p$-inverted integers identifies its reduction mod $p$ with $H^2_{\rm et}(U,\mu_p^{\otimes2})$, compatibly with automorphisms. Equivalently one may use degree two of the integral Quillen–Lichtenbaum theorem and cohomological dimension two. The localization sequence from $\mathcal O_F$ to $\mathcal O_F[1/p]$ has no $p$-primary error since the multiplicative groups of the removed residue fields have order prime to $p$ and their second $K$-groups vanish. See the [number-ring comparison, Theorem 2.2](https://www.unibw.de/timor/mitarbeiter/mitarbeiter/univ-prof-dr-andreas-nickel/nickel/wild-kernels.pdf).

Consequently (3) identifies, over $k[H]$, the entire matching block of $K_2(\mathcal O_F)/p$ with the indicated class group tensored with the cyclotomic line. Finite generation, the integral $\Delta$-idempotent and Nakayama now give the second equality of (1). With auxiliary ramification, (2) gives the same bound on the minimal number of generators of the integral matching block over the local ring $W(k)[H]$.

For a fixed auxiliary-to-$p$ modulus, all its nonstudy inertia has order prime to the retained $p$. The same holds at a fixed finite set of nonstudy places even for arbitrary depths there once $p$ avoids their residue characteristics and the multiplicative orders $Nv-1$. Thus (1) applies to all study-power levels simultaneously. In the setting of the [Bianchi specialization, Section 5.1](https://arxiv.org/pdf/2504.19125), any integral image in this entire Teichmüller component is zero on those towers. This conclusion is independent of the construction of a Bianchi map. At a moving place with $Nv\equiv1\bmod p$ and $\chi(\operatorname{Frob}_v)=1$, new ramification is permitted by (2); an upper bound there requires the actual adjoint localization. These estimates concern a weight-zero adjoint class group component. They leave the primary Selmer group of the original weight-one CM character undetermined.
