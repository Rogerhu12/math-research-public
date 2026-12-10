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


## 补证：The exact order-p orbit is nontorsion

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-order-p-heegner-trace-of-a-fixed-class-number-one-cm-point-on-the-shifted-prime-pairs.md)。以下保留全部证明正文。

# The exact order-$p$ Heegner trace of a fixed class-number-one CM point is nontorsion on the shifted-prime pairs

Use the rational modular map $f:X\to E$, the field $F=\mathbf Q(\sqrt{-11})$, and the marked class-number-one point $x$ of [the single-orbit construction](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Thus $E:y^2=x^3+225$, the level on $X$ is nonsplit Cartan at $2$ and cyclic of order $6075$ away from $2$, and $f(x)=0$. Put $K=\mathbf Q(\sqrt{-3})$. Take rational primes $\ell$ inert in $F$ and $K$ with
$$
       \ell\le X_0,\qquad p>X_0^{0.67},\qquad \ell+1=pg .
$$
Here $X_0$ is the real upper bound for $\ell$, and $p$ is prime. The field $D/F$ of degree $p$ in the $\ell$th ring class field is unique. Write $P_\ell=f(x_\ell)$ for one first neighbor and $R_{\ell,p}=\mathrm{Tr}_{F[\ell]/D}P_\ell$.

Except for $O(X_0^{0.66}\log(2X_0))$ such $\ell$ the point $R_{\ell,p}$ is nontorsion. More precisely an actual order-$p$ character of the ring class group has nonzero elliptic logarithmic Fourier coefficient at the place above $\ell$. Its first nonzero digit after normalization is a unit. All nontrivial characters of $\mathrm{Gal}(D/F)$ occur in the rational representation generated by this trace. Together with [the fixed-progression shifted-prime bound](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md) this applies to $\gg X_0/\log X_0$ pairs on the progression $\ell\equiv-1\bmod3960$ and preserves power-size multiplicity for the same $p$ on the stated large fibers. In particular the even $\lambda$-adic order in the single-orbit theorem is finite for these pairs after also discarding its $O(X_0^{0.99})$ local-reduction exceptions.

## A fixed algebraic sequence at the CM center

Over a fixed number field choose a basis of the two CM lines in $H^1_{\rm dR}$ at $x$ and a nonzero algebraic tangent. Transport the basis horizontally for Gauss–Manin. The projective coordinate $z$ of the Hodge line, with the CM center at zero and complementary CM line at infinity, is normalized to have derivative one on the chosen tangent. Kodaira–Spencer gives a nonzero derivative. An auxiliary neat prime-to-the-old-level cover can be used for the universal elliptic curve and its rank-two crystal, descending the local calculation to the old smooth disk. The point has only scalar elliptic automorphisms. In characteristic zero define
$$
                    dG=f^*\omega_E,\qquad G(0)=0,\qquad
                      G(z)=\sum_{m\ge1}H_m z^m.                     \tag{1}
$$
All the $H_m$ belong to one number field and have absolute logarithmic height $O(m\log(2m))$. Here is a direct denominator justification. On the frame bundle for the algebraic de Rham connection the horizontal derivative with respect to an étale algebraic parameter is an algebraic vector field. Express the Hodge coordinate in the horizontal frame by a quotient of regular functions; adjoining inverses at the initial frame and dividing the vector field by the nonvanishing derivative of that quotient gives a derivation $\mathcal D$ with $\mathcal Dz=1$. The value of $dG/dz$ is a regular algebraic function $A$ after the same localization. Then $m!H_m=(\mathcal D^{m-1}A)(x,\text{frame})$. In finitely many affine generators for this localized algebra lift $\mathcal D$ of each generator to a fixed polynomial. Iterating on polynomial representatives increases the degree by a fixed additive constant per step. The archimedean coefficient $\ell^1$-norm increases by at most $C(1+\deg)$ per step, and a common denominator increases by at most a fixed factor per step. Evaluation at a fixed algebraic frame and division by $m!$ give the asserted height. This includes all finite places.

We next show that there is a fixed positive integer $c_0$ such that
$$
                         H_{c_0 g}\ne0 \qquad(g\ge1).               \tag{2}
$$
Two facts are needed: one nonzero progression of complex angular coefficients, and one fixed ordinary interpolation. The order of their use matters.

First take any fixed even $M$, and uniformize $X(\mathbf C)$ by its arithmetic lattice $\Gamma$ in $\mathrm{PSL}_2(\mathbf R)$. The complex disk centered at $x$ differs from $z$ only by a nonzero scalar, because both are projective coordinates with the same two CM eigenlines. Let $S$ rotate this disk by $2\pi/M$. Among its powers the only possible nonidentity commensurating rotation is the half turn $S^{M/2}$. Indeed the commensurator of the modular lattice is $\mathrm{PGL}_2^+(\mathbf Q)$, and any such rotation has representative in the rational stabilizer torus $F^\times$. Its eigenvalue quotient must lie in $\mu(F)=\{\pm1\}$. The half turn has representative $\sqrt{-11}$. On a common finite-index modular cover the differential
$$
                   \alpha_+=f^*\omega_E+(S^{M/2})^*f^*\omega_E
$$
is nonzero. Indeed if the half turn sent the differential to its negative, the group generated by $\Gamma$ and this rational half turn would preserve the two-element set of signed differentials. Its real closure would be discrete: its identity component has Lie algebra invariant under the Zariski-dense lattice $\Gamma$, hence zero or all of $\mathfrak{sl}_2$. The latter would fix the differential, contradicting the action of the circle on a nonzero tangent differential. A discrete overgroup of the lattice $\Gamma$ has finite index over it, so its rational matrices have relatively compact projective image at $11$. However it contains both $\Gamma$ and the conjugate of $\Gamma$ by $\sqrt{-11}$. The closure of $\Gamma$ at this good prime contains $\mathrm{SL}_2(\mathbf Z_{11})$; for example $\Gamma$ contains a principal congruence subgroup of level prime to $11$, and reduction and the Chinese remainder theorem suffice. The integral matrix of $\sqrt{-11}$ on the CM lattice has determinant $11$ and a unit invariant factor. The two resulting determinant-one vertex stabilizers are adjacent and generate the noncompact group $\mathrm{SL}_2(\mathbf Q_{11})$ by its tree action with edge fundamental domain. This contradicts relative compactness.

Use the common lattice for $\alpha_+$. The rotated differentials $(S^j)^*\alpha_+$ for $0\le j<M/2$ are linearly independent. For detail, the diagonal $\mathrm{PSL}_2(\mathbf R)$ orbit through these $M/2$ rotated lattice points is dense in the product of the lattice quotients. Apply [Shah's orbit closure theorem, Theorem 1.3](https://arxiv.org/abs/math/0002183); a connected subdirect Lie subgroup containing the diagonal in a product of the simple Lie group is a product of diagonals on blocks, and any nonsingleton block of finite covolume would make two conjugate lattices commensurable. The chosen range excludes this. A linear differential relation evaluated on a transported tangent would then give a relation among functions of independent coordinates, each nonconstant since the lifted nonzero differential has nontrivial tangent weight. This proves independence as in [the progression argument for an angular differential](../notes/2026-12-10-the-nonzero-angular-differentials-in-every-progression-and-fixed-clean-conjugates-of-the-inert-companion.md). Therefore the complete order-$M$ invariant average of the primitive $G$ is nonconstant, and at least one $H_m$ with $M\mid m$, $m>0$, is nonzero. This also explains the need to check the half turn at 11 for this new field and new point.

Now fix once and for all a sufficiently large rational prime $v$ split in both $F$ and $K$, away from the fixed tangent and level denominators. Such primes exist by Dirichlet. Take $M=v-1$ in the preceding argument. On the ordinary Serre–Tate disk at the same CM point write
$$
                           dG=B(q)\,d\log q .
$$
The bounded integral series $B(1+T)$ is the transform of a measure $\mu$ on $\mathbf Z_v$ after a fixed integral scaling if necessary. The two horizontal CM $v$-isogenies return to the same marked point: choose a generator $\pi_F$ of the split ideal of $F$ with valuation one at the marked place, possible since $h_F=1$. Its action and that of $\bar\pi_F$ preserve both the $\mathcal O_F/2$ Cartan marking and the odd ideal marking. Put $a=\pi_F/\bar\pi_F$. The two Hecke roots $\alpha,\beta$ used below are those of the **target** modular form $E$; $\alpha\beta=v$. They need not equal these generators of $F$.

In the fixed Serre–Tate frame the connected branch is $q\mapsto q^a$ and the other $v$ branches are $\zeta q^{a^{-1}}$ for $\zeta^v=1$, by the Serre–Tate isogeny equation. The spherical Hecke identity on the pullback differential thus gives
$$
 (\alpha+\beta)B(q)=aB(q^a)+a^{-1}\sum_{\zeta^v=1}B(\zeta q^{a^{-1}}).
$$
After substituting $q^a$, finite additive orthogonality shows that restriction of $\mu$ to the units acts on $B$ by $(1-\mathscr M/\alpha)(1-\mathscr M/\beta)$, where $\mathscr MB(q)=a B(q^a)$. This is the elementary Hecke calculation of [the ordinary deformation-disk depletion](../notes/2026-12-10-the-serre-tate-hecke-depletion-and-the-integral-mellin-square-of-the-original-ordinary-katz-branch.md), with source generator and target roots distinguished. Since the horizontal coordinate is multiplied by $a$ on the connected return, $z=c\log q$ as a formal germ for $c\ne0$: writing one in the other leaves only the linear term. For every integer $m\ge1$ it follows that
$$
 \int_{\mathbf Z_v^\times}x^{m-1}\,d\mu(x)
          =(1-a^m/\alpha)(1-a^m/\beta)\,m!c^mH_m .                  \tag{3}
$$
Both Euler factors are nonzero: in a complex embedding $|a|=1$ and $|\alpha|=|\beta|=\sqrt v$. The function $\int[x]^{-1}\langle x\rangle^{s-1}\,d\mu(x)$ is analytic for $s\in\mathbf Z_v$, where $[x]$ is the Teichmüller unit. At all positive multiples $m$ of $v-1$ its value is the left side of (3). The complex argument shows that this analytic function is not identically zero. Its zeros are isolated on the disk, so one may choose a fixed $t$ with no nonzero zero in $v^t\mathbf Z_v$. Taking $c_0=(v-1)v^t$ proves (2). This step uses no assertion about a varying Fourier branch.

## The genuinely projected neighbor

Fix one of the remaining $\ell$ and work over the completed unramified integer ring $W$ at its chosen embedding. The first neighbors of $x$ reduce to the Frobenius transform of $x$, with its transported old marking. Their canonical-lift center is the corresponding conjugate $x^\varphi$. The local input is the framed height-two deformation of this actual elliptic object with its unramified quadratic $\mathcal O_{F,\ell}$ action, as in [the integral orbit and horizontal-coordinate comparison](../notes/2026-12-10-a-fixed-horizontal-primitive-and-the-divided-heegner-coefficient-at-the-original-rank-two-curve.md). The comparison is recalled to specify its use for $F$ and $g$.

The $\ell+1=e$ projective Teichmüller units act transitively on the first neighbors via their source $\ell$-lines. On the framed target the action is conjugated by relative Frobenius, which raises the source unit to its $\ell$th power. Let $\rho$ be its actual faithful tangent character there. Averaging an integral uniformizer at the canonical lift against $\rho^{-1}$ gives an integral tangent parameter $u$ with exact action $u\mapsto\rho(t)u$. A first quasi-canonical lift has a uniformizer $u_0$ of valuation $1/e$, and all the coordinates are $\rho(t)u_0$, with $u_0^e=\ell\eta$, $\eta\in W^\times$. This is the first-level uniformizer property of the unramified quadratic quasi-canonical lifts; cf. [Gross, *On canonical and quasi-canonical liftings*](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf). On the two horizontal CM eigenlines the same torus acts diagonally. Equivariance of the crystalline projective period coordinate ([Gross–Hopkins, Theorem 1](https://arxiv.org/abs/math/9401220)) yields
$$
                 z^\varphi=c_\ell u+u^{e+1}B_\ell(u^e),
                             \qquad c_\ell\in W^\times .
$$
Only its characteristic-zero Taylor coefficients at degrees strictly below $e$ are used here.

Write the primitive at this center as $G^\varphi(u)=\sum d_i u^i$. Its differential is integral, so $i d_i\in W$. For $1\le m<e/2$ one has $d_m=c_\ell^m\varphi(H_m)$. Since $f(x^\varphi)=0$, the formal elliptic logarithm on the neighbor disk is this very primitive, convergent at every $\rho(t)u_0$. The Fourier coefficient in the actual ring class orbit is
$$
  \frac{1}{e u_0^m}\sum_t \rho(t)^{-m}\log_E(f(t x_\ell))
           =\sum_{j\ge0}d_{m+je}(\ell\eta)^j
           \equiv c_\ell^m\varphi(H_m)\pmod\ell .                   \tag{4}
$$
For $j=1$, $m+e\not\equiv0\bmod\ell$. For $j\ge2$, $m+je<\ell^j$ for all large $\ell$, giving valuation at most $j-1$ for this integer. Hence every omitted term in (4) is integral and zero in the residue field. No value of the horizontal parameter on a boundary torsion disk enters the proof.

For $\ell$ in the range of the theorem, $g\le2X_0^{0.33}$ and $\ell\ge p-1>X_0^{0.67}-1$. Thus $m=c_0g<e/2$ for all large $X_0$. The nonzero numbers $H_{c_0g}$ have heights $O(g\log(2g))$ in the same fixed field. All rational primes at which any specified $H_{c_0g}$ is a nonunit in some finite embedding divide an integral numerator or denominator of norm with logarithm $O(g\log(2g))$. Summing over the possible $g$ excludes at most the number of primes asserted in the theorem. On every other $\ell$ the right side of (4) is a unit in the marked residue field. Since $\ell+1=gp$ and $0<c_0<p$, the selected character $\rho^m$ has exact order $p$ and is constant on the kernel of the partial trace. Up to its nonzero normalization the Fourier coefficient is a component of $\log_E R_{\ell,p}$. Thus $R_{\ell,p}$ is nontorsion. Its rational $G$-span has nonzero primitive cyclotomic summand, and $\Phi_p$ is irreducible over $\mathbf Q$, giving every conjugate character. The $p$-adic lattice divisibility of this point is still needed to obtain the original residue modulo $p$: at the place above $\ell$, a nontrivial $p$th root of unity differs from one by an $\ell$-adic unit. This local test proves finite $\lambda$-adic order, without determining whether that even order is zero.


## 补证：A nonzero middle derivative and the joint lattice

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-nonzero-middle-cyclic-derivative-and-the-simultaneous-lattice-of-the-prime-order-heegner-traces.md)。以下保留全部证明正文。

# A nonzero middle cyclic derivative and a simultaneous lattice bound for the exact prime-order Heegner traces

Keep $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, the fixed map $f:X\to E$ and the pairs $\ell+1=pg$, $\ell\le X_0$, $p>X_0^{0.67}$ of [the exact order-$p$ nonvanishing theorem](../notes/2026-12-10-the-exact-order-p-heegner-trace-of-a-fixed-class-number-one-cm-point-on-the-shifted-prime-pairs.md). Let $D_\ell/F$ be the cyclic degree-$p$ ring class subextension, let $R_\ell$ be the trace to $D_\ell$ of $P_\ell=f(x_\ell)$, and write $A_\ell$ for the kernel of its norm on the $p$-adic Mordell–Weil lattice. On the pairs of that theorem $R_\ell$ is nontorsion, and after the fixed negative-twist reduction exclusions its $\lambda=\sigma-1$ order $b_\ell$ in $A_\ell$ is even. We prove for every sufficiently large retained pair
$$
                           0\le b_\ell<\frac{p-1}{2}.                 \tag{1}
$$
Consequently the actual cyclic derivative $D_{(p-1)/2}R_\ell$ in $E(D_\ell)/p$ is nonzero. An entire collection of these traces for one $p$ also remains independent to an explicit common precision inside the same compositum.

## Canonical height and the quadratic Gauss sum

The fixed map $j:X\to\mathbf P^1$ which forgets the old markings is finite. There is a constant $C$ depending only on the fixed maps and heights such that
$$
          \widehat h_E(f(y))\le C(1+h(j(y)))\qquad(y\in X(\overline{\mathbf Q})).
$$
Indeed a sufficiently large multiple of the positive-degree $j$-line minus the pullback of a symmetric ample line on $E$ is ample, and an ample height on a projective curve is bounded below. The elliptic object at $x_\ell$ is $\ell$-isogenous to the one fixed object at $x$. By [Pazuki, *Modular invariants and isogenies*, Theorem 1.1](https://arxiv.org/abs/1611.01094), its $j$-height is at most $h(j(x))+9.204+12\log\ell$. The triangle inequality for the square root of the canonical height therefore gives the unconditional upper bound
$$
                         \widehat h_E(R_\ell)\le C' g^2\log(2\ell).  \tag{2}
$$

The integral group operator to use on this norm-zero lattice is
$$
                   \mathcal G=\sum_{a\in\mathbf F_p^\times}
                                \left(\frac ap\right)\sigma^a .
$$
The adjoint for the Néron–Tate pairing sends $\sigma$ to $\sigma^{-1}$, by Galois invariance. The elementary quadratic Gauss identity is $\mathcal G^\dagger\mathcal G=p$ on the norm-zero space: at every nontrivial character this is the absolute square of its quadratic Gauss sum. Equivalently it follows from $\sum_a(\frac {a(a+t)}p)=-1$ for $t\ne0$ and the zero norm. On the cyclotomic ring $\mathbf Z_p[\zeta_p]$ the adjoint preserves valuation, $v_\lambda(p)=p-1$, and hence
$$
                           v_\lambda(\mathcal G)=(p-1)/2 .
$$
If $b_\ell\ge(p-1)/2$ then the point
$$
                         Q=\mathcal G^\dagger R_\ell/p
$$
is integral at $p$ in the Mordell–Weil lattice since there it equals $\mathcal G^{-1}R_\ell$. At every other rational prime it is integral by the displayed denominator. Thus it is represented by an actual point of $E(D_\ell)$ modulo torsion: apply the integral basis criterion in the fixed finitely generated group modulo torsion. It is nontorsion and its height is exactly $\widehat h_E(R_\ell)/p$. However $D_\ell\subset F^{\rm ab}$, and [Baker's lower bound for CM elliptic curves over abelian extensions](https://arxiv.org/abs/math/0212132) gives a fixed positive lower bound for $\widehat h_E(Q)$ on this nontorsion set. By (2) one has instead
$$
        \widehat h_E(Q)\ll X_0^{\,0.66-0.67}\log(2X_0)\longrightarrow0.
$$
This proves (1). The derivative assertion follows from $D_jR_\ell=0\bmod p$ if and only if $b_\ell\ge j$, proved for the actual cyclic operators in [the single-orbit calculation](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Since $b_\ell$ is even, when $(p-1)/2$ is even the preceding odd derivative also survives. More generally, the same argument applies to any sequence of retained nonzero traces with $g^2\log(2\ell)=o(p)$.

## All conductors over the same study prime

For a fixed large $p$ use any finite collection of the retained conductors $\ell_i$, put $L=\prod_i D_{\ell_i}$ for their compositum over $F$, and let $\sigma_i$ act through a generator in the $i$th factor and trivially in the others. The factors are linearly disjoint as a family: each is ramified at its own $\ell_i$ where the full compositum of the others is unramified, and it has prime degree. Write $\sigma=\prod_i\sigma_i$ and
$$
 A_L=\ker(1+\sigma+\cdots+\sigma^{p-1}
                            :E(L)\otimes\mathbf Z_p\longrightarrow E(L)\otimes\mathbf Z_p).
$$
The diagonal action gives $A_L$ the structure of a torsion-free $\mathcal O=\mathbf Z_p[\zeta_p]$-module, even though the compositum has a larger Galois group. In particular $\lambda=\sigma-1$ is injective. On $A_{\ell_i}$ it agrees with $\sigma_i-1$. Suppose
$$
                      \sum_i a_iR_{\ell_i}\in\lambda^s A_L,\qquad a_i\in\mathcal O .
$$
For $a_i\ne0$ there is the individual estimate
$$
                            v_\lambda(a_i)+b_{\ell_i}\ge s-1.        \tag{3}
$$
Indeed apply $\sigma_i-1$ to isolate exactly $(\sigma-1)a_iR_{\ell_i}$. Dividing by $\lambda^s$ places this element in $A_L$, and the quotient is fixed by all the other factors because multiplication by $\lambda^s$ is injective there. Hence it belongs to $A_{\ell_i}$: taking fixed points in these finitely generated Mordell–Weil groups commutes with tensoring by the flat $\mathbf Z_p$. Dividing by $\lambda$ in the resulting relation gives (3).

At $s=(p-1)/2+1$, (1) and (3) force every $a_i$ to be in $\lambda\mathcal O$. Equivalently the images of the $R_{\ell_i}$ have independent generators modulo $\lambda$ in the submodule that they generate inside $A_L/\lambda^s A_L$. No bound on the number of fields or on their joint degree occurs here. If individually primitive elements $Q_i=R_{\ell_i}/\lambda^{b_{\ell_i}}$ are used, then (3) with $b_{\ell_i}$ replaced by zero gives the stronger $s=2$ for this independence. This last normalization is inside the $p$-adic lattices and changes the original points when $b_{\ell_i}>0$. Neither joint independence nor the strict bound (1) identifies a conductor with $b_\ell=0$, the condition that would give the usual primary vanishing by the original first derivative.
