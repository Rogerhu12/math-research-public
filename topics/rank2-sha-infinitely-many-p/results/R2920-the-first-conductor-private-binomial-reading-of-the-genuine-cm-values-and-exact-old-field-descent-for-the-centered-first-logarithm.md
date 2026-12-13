# R2920 — The first conductor-private binomial reading of the genuine CM values and exact old-field descent for the centered first logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-first-conductor-private-binomial-reading-of-the-genuine-cm-values-and-exact-old-field-descent-for-the-centered-first-logarithm.md)。以下保留全部证明正文。

# The first conductor-private binomial reading of the genuine CM values and exact old-field descent for the centered first logarithm

Let $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, and use the fixed cubic-marked definite vector $f$ for $B:y^2=x^3+2025$. Fix the switched inert place $l$, the auxiliary other-CM field, the last inertia of prime order $w$, and the rational function $F$ on the fixed Shimura curve from R2864 and R2868. Let $p$ be sufficiently large and different from arbitrarily fixed old primes, and let $2k=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$. Choose any $n=p^a>k+2$. There exist arbitrarily many distinct regular split conductor primes $q$ with angular quotient $C_n$ having the following joint properties.

For each $q$ there is an orbit of actual products of CM evaluations $z_q,\sigma_qz_q,\ldots,\sigma_q^{n-1}z_q$ in $MF_q$, where $M$ is fixed before choosing $p,n,q$ and $F_q/K$ is the degree-$n$ ring class angle. They are units at each place over $q$. For
$$
 D_j=\sum_{u=0}^{n-1}\binom uj\sigma_q^u,\qquad 0\le j<n ,
$$
use multiplicative notation $D_j z_q=\prod_u(\sigma_q^u z_q)^{\binom uj}$. The vector of marked $l$-valuations of this product on the whole angular orbit, reduced modulo $p$, has cyclic span of dimension exactly
$$
                             \max(0,j-k+1).                         \tag{1}
$$
For $j=k$ it is a nonzero constant. For $j=k+1$ it is a nonconstant affine function of the angle reduced modulo $p$. Thus this latter order already gives one genuinely varying coordinate from each different $q$. More generally, for orders $j_i\ge k$ at distinct $q_i$ the exact dimension of the combined marked valuation images is
$$
                            1+\sum_i(j_i-k).                         \tag{2}
$$
Any set of actual products or translates with independent marked images supplies independent Kummer coordinates at **every** $p$-power depth, even after adjoining all finite Galois extensions of $\mathbf Q$ unramified at $w$. They give independently prescribable power-residue readings at one new regular split prime $r$, also after any compatible finite old Frobenius condition in that compositum. In particular arbitrarily many independent rows already occur with $j=k+1$, for the same $p$ and at one $r$.

There is an integral restriction on passing such variation to a mixed moment with an ordinary first logarithm at $q$. For every centered orbit ratio $x=\sigma_q z/z$ in $(MF_q)^\times$ one has, before any specialization,
$$
               D_1 x=\frac{z^n}{N_{MF_q/M}z},\qquad
               [D_1 x]=[(N_{MF_q/M}z)^{-1}]
                     \quad\text{in }(MF_q)^\times/((MF_q)^\times)^n. \tag{3}
$$
If $z$ is a unit over $q$, its norm radical in (3) is defined over $M(\mu_n)$ and unramified at $q$. This holds for the actual CM products just constructed. Hence centering by the angular coboundary and taking the first integral discrete logarithm removes all conductor-$q$ ramification from the resulting Kummer input. The arbitrary readings in (2) concern the stated CM evaluations. A seven-rowed minor for the original doubly centered Brandt moments in R2916 still requires control of the actual two-prime denominators.

## The orbit products over a fixed old field

Enlarge the fixed finite Galois field $M$ to include the old marked points, the components, the defining fields of the functions, and one reference $Q_h$ on the component of each old label $h$. Use references of original $K$-CM type, prime-to-$w$ conductor, avoiding the divisors. The order-$w$ automorphism $\delta$ from inertia over $w$ fixes the original points and the old references, acts on the auxiliary last layer, and gives
$$
 N_{\langle\delta\rangle}\big(F(P)/F(Q_h)\big)=1,\qquad
             v_l\big(F(P)/F(Q_h)\big)=h_0(f(v_P)-f(v_{Q_h}))
                                                                    \tag{4}
$$
at the fixed marking for original packet points on the positive vertices. Here $h_0$ is fixed and nonzero. These are precisely the coboundary and marked valuation properties in R2864. The compact-curve CM divisor construction also gives units at every good rational prime split in $K$, including conductors of the original $K$-CM points. The two horizontal CM types cannot meet at such an ordinary place. Original split downward packets stay on the chosen old geometric component for each label, after the fixed old splitting restrictions; equivalently take each component separately and its corresponding reference. The reference vertex then depends only on old data.

By R2912 choose $q$ with the actual cubic table of exact residual order $k$ in the cyclic group algebra of $C_n$. Indeed the one-coordinate initial polynomial is a unit times the Pfaffian of the chosen nonsingular alternating form, and $k<n$. One may split all the fixed old fields and take the baseline $-I$ at the study torsion, as in R2908. These choices are possible at arbitrarily many different $q$. Use the integral linear map $\lambda:\mathbf Z[\omega]\longrightarrow\mathbf Z$ given by $\lambda(1)=1,\lambda(\omega)=0$ for $\omega$ a primitive cubic root. Its reduction preserves a nonzero scalar on both conjugation eigenlines, since $\lambda(1+2\omega)=1$. At the first nonzero cyclic degree, the reversal relation for the cubic table places its coefficient on one of these lines: inversion supplies $(-1)^k$ and the reversing angular translate has augmentation one. This argument works also over the split coefficient algebra by relating its two slots.

Write $\mathcal C_q$ for the full ring class packet with old conductor as in R2684, and $u(x)$ for the angle in $\mathbf Z/n$. Put
$$
 z_{q,v}=\prod_{\substack{x\in\mathcal C_q\\u(x)=v}}
        \left(\frac{F(P_x)}{F(Q_{h(x)})}\right)^{\lambda(\Omega(x))}.
                                                                    \tag{5}
$$
Use one consistent correspondence between the switched curve and the original marked table, including any fixed fiber trace and multiplicity. Such a fixed factor is a $p$-unit after excluding its prime divisors. In particular this is a product over the **entire** angle fiber even when the full $p$-part of $q-1$ exceeds $n$. The subgroup fixing $MF_q$ permutes its factors, fixes the references and fixes $\Omega$. The $n$ products therefore lie in $MF_q$. Since $q$ is unramified in $M$ and the $q$-angle is totally ramified there, the $n$ elements are the $\sigma_q$ translates of $z_q=z_{q,0}$, with an inverse labeling if needed. The cyclic order and all ranks below are invariant under reversing that labeling. All products satisfy the norm-one condition in (4).

The reference contribution to the marked valuation of (5) is the same at every $v$. Indeed each angular fiber with a fixed old class has the same size, by the old-unit exact sequence and the fact that the old group has order prime to $p$. In $\mathbf F_p[C_n]=\mathbf F_p[X]/X^n$, $X=\sigma_q-1$, the constant function on angle labels is the **group norm** $X^{n-1}$. Thus (4) gives an array of valuations of exact augmentation order $k$: its leading term is the nonzero projection of the genuine Brandt table multiplied by $h_0$, and subtraction of the reference contribution occurs only at $n-1$. Integral-normalized valuations can be used throughout since $e_l(M)$ is fixed, the angle fields and the $p$-power roots of unity are unramified at $l$, and $p$ avoids this fixed index.

## Ranks and simultaneous residues

In characteristic $p$ one has $\sum_{u=0}^{n-1}T^u=(T-1)^{n-1}$. Applying its $j$th Hasse derivative and multiplying by $T^j$ gives
$$
              \sum_{u=0}^{n-1}\binom uj T^u
                        =(-1)^j T^j(T-1)^{n-1-j}\quad\bmod p .
$$
Here $\binom{n-1}{j}=(-1)^j\bmod p$ for the full range $0\le j<n$. Passing from a group-ring element to the question's translate on marked valuations can invert $T$; its augmentation order is unchanged. The valuation array for $D_j z_q$ generates the ideal $(X^{n-1-j+k})$, interpreted as zero if the exponent is at least $n$. This proves (1). The image for $j=k+1$ spans $(X^{n-2})$, the two-dimensional space killed by the second difference. The first difference of its generator is a nonzero constant, so it is an affine function with nonzero slope on the residue of $u$ modulo $p$.

The fields $F_{q_i}$ have product Galois group $\prod_i C_n$ over $M$: inertia at $q_i$ is onto its own coordinate and trivial on all the others and on $M$. Also $l$ splits completely in every $F_{q_i}/K$ since $(l)$ is a principal rational ideal prime to their conductors. Translating the marked $l$-place of the compositum therefore gives the full grid of places. Each of the images in (1) is a function of its own coordinate. Every nonzero image contains the constants; the sum of functions of separate coordinates can vanish only if each is constant, by varying one coordinate at a time. This proves (2). At $j_i=k+1$ one may take the single nonconstant affine generator from each prime, giving one independent element per prime without using the additional constant.

For the Kummer assertion, start over $H=M\prod_iF_{q_i}(\mu_{p^\infty})$, where the marked valuation proof still gives independence modulo $p$ for any chosen independent sublist. Take the module generated by all the needed $\delta$-rotations of the products. The norm of $\delta$ kills it by (4). Its full Kummer extension over $H$ is stable under the order-$w$ action on $H$ given by the chosen inertia element (trivial on the angle and roots-of-unity fields). In every finite Kummer layer the dual of the radical module has zero $\delta$-invariant quotient: the norm kills that module, $\delta$ fixes the roots of unity, and $w$ is prime to $p$. This remains true for the pro-$p$ limit. On the other hand, if $\mathcal U_w$ is the compositum of all finite Galois number fields unramified at $w$, then $\delta$ lifts on $H\mathcal U_w$ by acting trivially on $\mathcal U_w$. It centralizes $\operatorname{Gal}(H\mathcal U_w/H)$, by restriction to $H$ and to $\mathcal U_w$. The intersection of the Kummer extension with $H\mathcal U_w$ over $H$ is therefore trivial. For a chosen independent sublist ordinary Kummer theory gives the full product of $\mathbf Z_p(1)$ over $H$: residual surjectivity follows from independence modulo $p$, and the closed image with full reduction in the free $\mathbf Z_p$-module is the whole module. The same conclusion holds over $H\mathcal U_w$ by the intersection assertion.

At any specified finite reading depth take a Frobenius splitting $M$, all the angle fields, and the needed roots of unity. One may impose a compatible old Frobenius on any fixed finite subextension of $\mathcal U_w$, for instance the regular $-I$ torsion baseline for $A$ with the old comparison fields split. The Kummer kernels just proved let one then specify all power residues independently. Chebotarev on a finite normal closure gives positive density of degree-one primes of $K$, hence split rational primes with a chosen place. Residue readings are understood in a fixed orientation of the roots of unity at that place.

Finally $(\sigma_q-1)\sum_{u=0}^{n-1}u\sigma_q^u=n-\sum_{u=0}^{n-1}\sigma_q^u$ over the integers. Applying this to $z$ proves (3) with the stated sign. If $z$ is a unit over $q$, so is its norm. At residue characteristic $q\nmid n$, an $n$th root of a unit generates an unramified extension after adjoining $\mu_n$, by lifting the separable roots in an unramified residue extension. This proves exact descent for every depth $n$ and does not require any claim about finiteness of the original Tate–Shafarevich group.
