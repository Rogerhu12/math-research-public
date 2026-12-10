# Only the matching external inertia bounds a nonintegral original curve at large full additive primes

Let $E/\mathbb Q$ be non-CM with $j(E)\notin\mathbb Z$. Suppose $p>37$ has full residual nonsplit-normalizer image and additive potentially supersingular own type of semistability defect $e=3,4,6$ with full Cartan inertia. Put $t=3$ for $e=3,6$ and $t=2$ for $e=4$, and $D=|\operatorname{disc}K|$ for the actual quadratic quotient. For $C=\mathbb F_{p^2}^\times$, $T=C/\mathbb F_p^\times,\ n=p+1$, fix a faithful character $\xi$ of $T$. Let $c$ be the exact prime-to-$p$ ring conductor of

$$
 \xi^{\,6/t}\circ \rho_{E,p}|_{G_K}.

$$
It is supported exactly at primes with projective inertia over $K$ of order $t$, with the actual local conductor exponents; the places of projective inertia of the other order may have arbitrary support and conductor.

Put $M=Dc^2,\ h=h(\mathcal O_c),\ u_c=|\mathcal O_c^\times|/2,\ L_c=\prod_{q\mid c}(1-\chi_K(q)/q)^{-1},\ c_D=\prod_{q\mid D}q^{v_q(c)},\ c_0=c/c_D,\ T_0(M)=\max_{1\le m<M}\tau(m)$. Define the absolute integer

$$
 D_0=145^5\,259^3,\qquad P_*=(2000D_0+1)^4 .

$$
Then the actual prime satisfies

$$
 p\le\max\!\left(P_*,\
 \min\left\{M,\frac{u_c c_D^2\,4^{\omega(D)}16^{\omega(c_0)}T_0(M)^2 M}{hL_c^2}\right\}\right).      \tag{1}

$$
In particular for every $\epsilon>0$,

$$
 p\ll_{K,\epsilon} c^{1+\epsilon}\quad\text{effectively at fixed }K,
 \qquad
 p\ll_\epsilon (Dc^2)^{1/2+\epsilon}\quad\text{for moving }K.                       \tag{2}

$$
The moving-field constant in the second estimate need not be effective. Equivalently the corresponding matched Pi size window, at $p>P_*$, forces the original $j$ integral even when the opposite additive conductor is arbitrarily large. For $p=7\bmod12$ in defect four and $p=5\bmod12$ in the cubic types, the single matching conductor is already the one in the sharper finite square/hexagon arguments. The extra assertion in (1) is its sufficiency also at $p=11\bmod12$. The bound still depends on the original matching conductor and discriminant.

## 1. One external conductor for enough actual character rows

The only new congruence to check is $p=11\bmod12$, so $12\mid n$. Write $\phi_s=\xi^s,\ \theta_s=\phi_s^B$, where $B$ is the actual tame exponent and $B-1$ has order $t$ in $\mathbb Z/n$. In the quartic case use all $s=3\bmod6$; in the cubic case use all $s=4\bmod6$. These exponents retain exactly the order-$t$ inertia at each external place and kill the other order, hence all the resulting characters have the same conductor $c$. The character $\eta=\theta_s/\phi_s$ is fixed, of order $t$. In the cubic case $4=1\bmod3$; in the quartic case $B-1=n/2$ and $\eta$ is quadratic. Since $B$ is a unit, every retained $\phi_s$ has its order preserved by the own inertia.

The matched Pi nonvanishing and the original rank-zero quotient give the zero-row requirement at a hypothetical pole as soon as $p\ge M$ or $p$ exceeds the second entry in the minimum in (1). The regular characters of order $>2t$, with order $>4$, occur in the finite type and the rank-zero proof applies separately to each. At smaller retained orders the wanted projector is identically zero in the finite representation: quartic order four gives $\theta_s=\phi_s^{-1}$, while cubic orders three and six occur only when $3\Vert n$ and then $B=-1\bmod6$. Thus the exact norm-shell row equations hold for every selected $s$, without an additional CM or Steinberg central value. See [the full-inertia toric theorem](R2119-a-rank-zero-quotient-on-the-full-cartan-inertia-twist-using-only-the-matching-additive-primes.md) for the stable formula, [R213](R213-actual-depth-zero-uniform-central-nonvanishing.md) for the positive singular term with the regular error, and [R172](R172-cuspidal-central-values-and-actual-rank-zero-quotients.md) for the actual finite rational quotient.

Fix one true pole, one cusp and one residue embedding. Its residue characteristic $q>p+1$ meets all the integrality requirements of [R169](R169-cuspidal-whittaker-lattices-and-the-specified-cusp-row.md) and [R181](R181-all-cuspidal-orders-integral-rows-and-the-order-four-cm-boundary.md). On $H=\ker N_{\mathbb F_{p^2}/\mathbb F_p}$, restriction of the $T$-index $Bs$ is the index $-2Bs\bmod n$. For $s=s_0\bmod6$, these indices run through every residue class congruent to $-2Bs_0\bmod12$: the step is $-12B$ and $(B,n)=1$. In both cases this is a nontrivial fixed character on $\mu_{12}\subset H$. In the cubic case the index is nonzero modulo three, and in the quartic case it equals six modulo twelve.

Consequently the integral rows [R174 (174.9–12)](R174-cuspidal-norm-kernel-and-cubic-fourier-functions.md), using their true ratio $\eta$, give precisely the Fourier vanishing on each nonzero norm shell at all the characters having this fixed restriction to $\mu_{12}$. Inverting on the shell gives, in the [R177](R177-weil-parity-obstruction-and-complete-cuspidal-row-ideals.md) Weyl basis, a relation

$$
       r\sum_{h\in\mu_{12}}\gamma(h)D_{hv}=0                                              \tag{3}

$$
for a nonzero $v$, a character $\gamma$ of $\mu_{12}$ and a nonzero full torus eigenrow $r$. More explicitly the nonzero rank-one projector is $n^{-1}\sum_{u\in T}\eta(u)K_u$, with R177's regular-minus-trivial normalization; any nonzero row may be used. Its product by $D_v$ has norm-shell coefficients given by the first column-vector term minus the weighted norm sum in the R174 formula. Conjugation by $K_u$ rotates the Weyl index via $\bar u/u\in H$. Thus the shell projector gives (3), with all twelve coefficients nonzero. At Weyl index zero that projector is zero automatically by its nontrivial character. This is the same row computation as in the matched square and hexagon proofs; here restriction to a single class of $s\bmod6$ enlarges the displacement set to order twelve. There is no averaging between residue embeddings.

## 2. An explicit bound for the already established fixed-displacement lemma

The finite displacement independence in [R2092, complete proof B, first section](R2092-simultaneous-physical-characters-and-the-original-eisenstein-conductor-directions.md) applies over the characteristic of the original pole. Its former arithmetic application involved a marked comparison over $\mathbb Q(\sqrt{-3})$. Here the eigenrow in (3) comes from the actual full-inertia twist for arbitrary $K$. We give constants for the full twelve-point support used here.

Let $F=\mathbb Q(i,\sqrt3)=\mathbb Q(\zeta_{12})$ and use the two complex embeddings fixing $i$ and sending $\sqrt3$ to its two signs. Norms in $\mathbb C^2$ are ordinary Euclidean norms. At a prime above $p=11\bmod12$, conjugation is the residue Frobenius $z\mapsto z^p$; choose the prime and residue identification to give the required $\mu_{12}$. For every unit direction $w\in\mathbb C^2$ there is a norm-one $\sigma\in D_0^{-1}\mathcal O_F$ whose two phases are within $1/5$ radian of the phases of the two components of $w$; a zero component can be assigned any phase. Indeed decompose the two target angles as $A+B,A-B$. Powers of $i$ and of an Eisenstein sixth root, respectively, absorb multiples of $\pi/2$ from $A$ and of $\pi/3$ from $B$. The remaining magnitudes are at most $\pi/4,\pi/6$. Use the two further rotations

$$
       \frac{12+i}{12-i},\qquad \frac{16+i\sqrt3}{16-i\sqrt3}.

$$
Their positive angles $2\arctan(1/12),\,2\arctan(\sqrt3/16)$ rotate respectively with equal and opposite signs in the two embeddings. Taking nearest integer multiples uses exponents of magnitude at most five and three, by $\arctan(x)\ge x/(1+x^2)$. The total angle error in either component is at most $1/12+\sqrt3/16<1/5$. The denominators of all these choices divide $D_0$; the same holds for negative powers by conjugation. For $p>P_*$ they are integral and invertible at the chosen prime.

For $s\in\mu_{12}\setminus\{1\}$, in each embedding the angular distance from one is at least $\pi/6$. The ordinary real inner product therefore gives the uniform separation

$$
 \langle w,\sigma-\sigma s\rangle
 \ \ge (|w_1|+|w_2|)\,2\sin(\pi/12)\sin(\pi/12-1/5)>1/120 .

$$
The last bound follows from $\sin x\ge2x/\pi$ on $[0,\pi/2]$, $3<\pi<4$ and $|w_1|+|w_2|\ge1$. The squared distance between any two steps $\sigma s,\sigma s'$ is at most eight.

For $x\in D_0^{-1}\mathcal O_F$ consider the row $rD_{[x]v}$, where $[x]$ is reduction in $\mathbb F_{p^2}$. Transport (3) by the full torus eigenrow property to the rotation $[\sigma]$ chosen with $w=x/\|x\|$. Right multiplication by the Weyl displacement indexed by $[x-\sigma]v$ expresses this row in terms of the rows at $x+\sigma s-\sigma$ for $s\ne1$, with unit Weyl phases. For $\|x\|>500$ every such lattice index is strictly shorter, since its squared norm is at most $\|x\|^2-2\|x\|/120+8$. The whole row span is thus generated by lattice points of norm at most 500. Now $\mathcal O_F=\mathbb Z[\zeta_{12}]\subset \tfrac12\mathbb Z\{1,i,\sqrt3,i\sqrt3\}$; each real coefficient in those four directions has absolute value at most 500 in that ball, by adding or subtracting the two embedding coordinates. There are at most $(2000D_0+1)^4=P_*$ points. On the other hand $1,\zeta_{12}$ already span the full residue plane over $\mathbb F_p$, so the span is the whole $p$-dimensional irreducible Weyl module. This contradicts $p>P_*$. It proves (1) at $p=11\bmod12$. At $p=7\bmod12$ and $5\bmod12$ the matched square and hexagon theorems already apply beyond this absolute bound; the same R2092 argument applies respectively to four and six displacements.

For (2), $c_D\le9$ at cubic and $c_D\le4$ at quartic type by the ramified local-unit calculation. The divisor and Euler factors in (1) are $O_\epsilon(M^\epsilon)$, with arbitrarily small fixed $\epsilon>0$. At fixed $K$ use $h=h_K c\,u_c/(u_K L_c)$, with its exact unit index. This gives the effective estimate after reducing the auxiliary exponent. Uniformly in $K$, the ordinary Siegel lower bound and the same class formula give $h\gg_\epsilon M^{1/2-\epsilon}$, and hence the second estimate. No absolute bound independent of $D,c$ is claimed.


The sharper single-conductor cases used above are [the full quartic family](R2119-the-full-odd-cartan-character-family-forces-an-integral-j-at-a-quartic-own-prime.md) and [all full cubic own primes](R2119-two-rotated-six-term-operators-force-an-integral-j-at-large-full-cubic-own-primes.md). This argument adds the matching-only family at $p\equiv11\pmod{12}$; it does not assume a bound for the opposite conductor.
