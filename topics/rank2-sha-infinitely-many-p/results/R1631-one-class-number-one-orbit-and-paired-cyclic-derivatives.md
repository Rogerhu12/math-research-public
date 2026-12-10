# R1631 — A single class-number-one Heegner orbit and its paired cyclic derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md)。以下保留全部证明正文。

# A single class-number-one Heegner orbit and its first two cyclic derivatives on the coefficient-225 curve

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $F=\mathbf Q(\sqrt{-11})$. Write $N=24300=4N'$ with $N'=6075$. We give a fixed CM point of class number one, a rational map to this particular $E$, and a comparison of two divided differences in a prime-degree field. Throughout we omit a fixed finite set of study primes, independent of the auxiliary conductor.

## The point and the map

The prime 2 is inert in $F$. At 2 use the nonsplit Cartan of level two, and at the odd primes use $\Gamma_0(N')$. Denote the resulting modular curve by $X$. Its old level is fixed. On the full-level-two cover the local component of the modular differential of $E$ is the sign representation of $\mathrm {GL}_2(\mathbf F_2)=S_3$. Indeed at 2 the CM representation comes from the unramified quadratic extension and the nontrivial order-three character of $\mathbf F_4^\times$. Its depth-zero cuspidal type has dimension $2-1$, and is the nontrivial character of $S_3$ (the trivial character is spherical). The nonsplit Cartan is the subgroup of order three. The two eigenvalues on its line for the identity and the nontrivial class of its normalizer are $1$ and $-1$.

For clarity, the old elliptic quotient on $X$ is rational. The full-level-two curve with the odd cyclic marking identifies over $\mathbf Q$ with $X_0(4N')$: choosing two distinct ordered lines in $E'[2]$ gives a chain of two distinct successive 2-isogenies with middle curve $E'$, and the reciprocal construction recovers the two lines from a cyclic 4-isogeny. The odd marking transports across these isogenies. Reversal of the chain is $W_4$ and acts by the indicated transposition. Start from the rational modular parametrization to $E$ on this cover. Each element of the subgroup of order three fixes the differential and changes the map by a constant translation of order dividing three. Composing with $[3]$ therefore gives a nonconstant rational map $f:X\longrightarrow E$. The involution at 2 together with $W_{N'}$ has eigenvalue $-1$ on the differential: it lifts to $W_N$ up to the Cartan and $E$ has global sign $+1$. Choose a cusp normalization, or take a further fixed multiple to clear the images of cusp differences. These are torsion by Manin–Drinfeld. The cusp over the odd infinity cusp is rational: the two cosets of the nonsplit Cartan are interchanged by cusp inertia at 2, giving one geometric cusp there.

Put $\omega=(1+\sqrt{-11})/2$. Since $N(\omega)=3$ and $N(1+\omega)=5$, choose the cyclic odd marking from the ideal $(\omega^5(1+\omega)^2)$. At 2 use the Cartan marking from $\mathcal O_F/2=\mathbf F_4$. Minkowski's bound and the inertness of 2 give $h_F=1$. The marked conductor-one point $x\in X(F)$ has elliptic $j$-invariant $-32768$. These markings are the split ideal markings at the odd primes and the nonsplit Cartan marking in the [Cartan Heegner construction](https://arxiv.org/abs/1403.7801). The conductor-one value $f(x)$ is torsion: its Gross–Zagier height is zero since $L(E,s)$ has order two and $L(E/F,s)=L(E,s)L(E^{(-11)},s)$. Multiply the map once by this fixed torsion order. At any good prime $\ell$ inert in both $K$ and $F$, the $\ell+1$ cyclic neighbors are the conjugates of one point $x_\ell$ under $\mathrm{Gal}(F[\ell]/F)$, where $F[\ell]$ is the ring class field. There is no stabilizer beyond the scalar units $\{\pm1\}$. Set $P_\ell=f(x_\ell)$. The Hecke relation and $a_\ell(E)=0$ give $\mathrm{Tr} P_\ell=0$. Conjugation sends $P_\ell$ to the negative of a conjugate: it reverses the split cyclic markings and acts as the nontrivial normalizer at 2. The remaining change of the ideal class is a ring class Galois action.

In fact $P_\ell$ is nontorsion for all sufficiently large such $\ell$. The group $E(F^{\rm ab})_{\rm tors}$ is finite. For large $q$, $E[q]$ is absolutely irreducible over $F$: over $FK$ the open CM image contains the Cartan squares for all large $q$, with distinct characters, and an element of $G_F$ over the nontrivial automorphism of $K$ exchanges them. A nonzero subspace fixed over $F^{\rm ab}$ would give an absolutely irreducible two-dimensional representation of an abelian group. For each remaining fixed $q$, choose an element of $G_{FK}$ of CM value $v$ with $v/\bar v-1$ invertible on $V_q E$, possible by openness in the local Cartan. Its commutator with an element exchanging the two CM actions bounds the exponent of the $q$-torsion over $F^{\rm ab}$. The inverse image of this finite torsion group under $f$ is finite, whereas the orbit of $x_\ell$ has $\ell+1$ distinct points. This argument concerns the individual neighbor before the partial trace below.

## The fixed negative eigenspace

The fixed twist $E^-=E^{(-11)}$ has conductor $2940300$ and sign $-1$. The conductor follows from coprime quadratic twisting, and the change of sign is $\chi_{-11}(-N)=-1$. Its analytic rank is exactly one. With $c=2\pi/\sqrt{2940300}=\pi/(495\sqrt3)$ its derivative is
$$
 L'(E^-,1)=2\sum_{n\ge1}\frac{\chi_{-11}(n)a_n(E)}n E_1(cn),\qquad
 E_1(x)=\int_x^\infty e^{-t}\frac{dt}{t}.
$$
This is the odd functional equation split at its midpoint. The [rational interval certificate](../scripts/certify_original_225_minus_eleven_derivative.py) gives $18.12<L'(E^-,1)<18.15$. It computes the first 6000 terms with lower and upper bounds and bounds the remaining tail by $4 e^{-6001c}/(6001c(1-e^{-c}))<1.41\cdot10^{-8}$. The numerical bounds are the outputs of the [derivative calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48586308386). The analytic-rank-one Gross–Zagier–Kolyvagin theorem gives a fixed primitive generator $T$ modulo torsion of $E^-(\mathbf Q)$, and finite $\Sha(E^-/\mathbf Q)$. Thus its $p$-part vanishes for all sufficiently large $p$.

Take a large prime $p\mid \ell+1$ such that $T$ is nonzero modulo $p$ in $E^-(\mathbf F_\ell)$. Let $D/F$ be the degree-$p$ subextension of $F[\ell]/F$. It is totally ramified at the unique place $v\mid\ell$, unramified elsewhere, and dihedral over $\mathbf Q$. Write $\sigma$ for a generator of $G=\mathrm{Gal}(D/F)$ and $c_F$ for a lift of complex conjugation of order two. Define
$$
 R=\mathrm {Tr}_{F[\ell]/D} P_\ell,\quad
 M=E(D)\otimes\mathbf Z_p,\quad A=\ker(N_G:M\to M^G),\quad
 \lambda_-=\sigma-\sigma^{-1}.
$$
Translate $R$ by a power of $\sigma$ so that $c_F R=-R$: if $c_FR=-\sigma^eR$ translate by $e/2\bmod p$. The same notation denotes the centered element. There is no $p$-torsion in $E(F[\ell])$. The lattice $A$ is free over $\mathcal O=\mathbf Z_p[\zeta_p]$, since $N_G=0$ there, it is torsion free over $\mathbf Z_p$ and $\mathcal O$ is a DVR. Both $\lambda=\sigma-1$ and $\lambda_-$ generate its maximal ideal. The latter satisfies $c_F\lambda_-c_F=-\lambda_-$. We claim
$$
                         (A/\lambda A)^+=0.                            \tag{1}
$$

Use the sequence
$$
 0\longrightarrow N_GM/pM^G \longrightarrow A/\lambda A
       \longrightarrow A/(\sigma-1)M\longrightarrow0 .
$$
The first arrow sends $N_GZ$ to $(\sigma-1)Z$. For its kernel, $(\sigma-1)(Z-U)=0$ for some $U\in A$ precisely when $N_GZ\in p M^G$. The last quotient identifies with $H^1(G,M)$ by evaluating a cocycle at $\sigma$. Both outside terms acquire the opposite $c_F$-action relative to the middle: on the left $c_F(\sigma-1)c_F=-\sigma^{-1}(\sigma-1)$, and on the right evaluation at $\sigma^{-1}$ introduces $-\sigma^{-1}$. Thus it suffices to kill the negative parts of the outside terms for their usual arithmetic actions.

At $v$ the norm on the residue points is multiplication by $p$, and the formal kernel is pro-$\ell$. The negative line of $M^G/p$ has basis $T$ and injects into the negative part of $E(\mathbf F_{\ell^2})/p$ by the reduction hypothesis. This proves $(N_GM/pM^G)^-=0$. For the other term $H^1(G,M)$ is the $p$-primary relative Weil–Châtelet kernel by inflation, finite group cohomology and flatness over $\mathbf Z$. At good unramified places its localization vanishes: the norm is onto on the connected reduction by Lang's theorem and on the formal kernel by the unramified trace on successive quotients. At fixed bad places the possible component-group factors have order prime to $p$. At $v$, local Tate duality identifies the relative kernel with the dual of $E(F_v)/N_GE(D_w)$. The $p$-primary part of this quotient is $E(\mathbf F_{\ell^2})/p$: the norm is onto on the formal kernel and reduces to $[p]$. Its negative part is one-dimensional, since the rational Frobenius acts on $E[p]$ with distinct eigenvalues $+1,-1$ and its square is the identity. Reduction gives the same dimension via the prime-to-$\ell$ Kummer sequence (equivalently the rational and twisted residue eigenspaces each have cyclic $p$-part). A global negative relative class pairs to zero with $T$ at $v$ by reciprocity, since its other localizations vanish. Nonzero reduction of $T$ therefore kills the whole possible negative localization. The class then belongs to $\Sha(E/F)[p]^-\cong\Sha(E^-/\mathbf Q)[p]=0$. This proves (1).

## The two derivatives and the deeper parity

For $1\le j<p$ write
$$
 D_j=\sum_{i=0}^{p-1}\binom ij\sigma^i .
$$
For a nonzero $R$ write $b=\max\{s:R\in\lambda_-^s A\}$ and allow $b=\infty$ when $R=0$. Then $b$ is even whenever finite: the $s$th graded quotient has conjugation sign $(-1)^{s+1}$ by (1), whereas $R$ has sign $-1$. Furthermore
$$
                  D_j R=0\ \text{in }E(D)/p
                           \quad\Longleftrightarrow\quad b\ge j.        \tag{2}
$$
Indeed $A\cap pM=pA$, and on $A$ one has $(\sigma-1)D_j=-\sigma D_{j-1}+\binom pj$. Iterating and using $D_0=N_G=0$ gives $\lambda^jD_j/p\equiv(-\sigma)^{j-1}\bmod\lambda$ in $\mathcal O$. This proves (2), including the case $R=0$. In particular the two original tests are equivalent:
$$
              D_1R\ne0\bmod p \quad\Longleftrightarrow\quad
              D_2R\ne0\bmod p
              \quad\Longrightarrow\quad
              \Sha(E/\mathbf Q)[p^\infty]=0 .                         \tag{3}
$$
More generally every pair of tests $(D_{2k-1},D_{2k})$ within the range of (2) has the same vanishing locus.

For the last implication, the first derivative in $D$ is exactly the first derivative on the full ring class orbit modulo $p$: the coefficient of a group element in the latter is its exponent modulo $p$, constant on the trace cosets. Translating $R$ preserves the vanishing test. Restriction to $F[\ell]$ is injective on the Kummer classes because $E(F[\ell])[p]=0$. Apply the [one-prime finite and transverse argument](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md). Here the two geometric inputs in that argument hold on $X$ verbatim: at each admissible prime the cyclic isogenies are the full marked Hecke correspondence, and reduction of the conductor-neighbor is the Frobenius of the lower-conductor point with its transported prime-to-$\ell$ level. At the fixed old level the extensions are unramified, and the fixed component groups are prime to $p$. The CM field is still $K$ and the auxiliary field $F\ne K$, so the same Cartan-squares and exchange argument gives the two simultaneous residual evaluations for the finite-to-transverse comparison. The conductor-one point has been killed and conjugation reverses the cyclic derivative and the parametrization sign, giving the positive original rational class. A nonzero first derivative therefore forces the ordinary residual Selmer group to be exhausted by the two rational generators. This gives (3) for the usual group.

Finally the condition on the reduction of $T$ holds on the [large-prime shifted pairs in a fixed progression](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md), apart from $O(X^{0.99})$ auxiliary primes $\ell\le X$. Choose the fixed progression $\ell\equiv-1\bmod 3960$ so $\ell$ is inert in $F,K$, and take $p>X^{0.67}$, $p\mid\ell+1$. Set $g=(\ell+1)/p\le2X^{0.33}$. The $p$-part of $E^-(\mathbf F_\ell)$ is cyclic: its order is $\ell+1$ and the Frobenius on $E^-[p]$ has a simple eigenvalue 1. If $T$ is $p$-divisible locally, then $[g]T$ reduces to zero. Thus $\ell$ divides the denominator of its $x$-coordinate on a fixed integral model. The sum of the logarithmic denominators over these $g$ is $O(\sum_{g\le 2X^{0.33}}g^2)=O(X^{0.99})$ by the canonical height of the fixed $T$. This preserves $\gg X/\log X$ pairs and the power-size multiplicity conclusion after discarding sparse fibers, as in the linked estimate. The proof gives the full parity of the trace valuation and nonvanishing of individual neighbors. A lower bound on the number of distinct $p$ with $b=0$ is still needed for infinitude in (3).
