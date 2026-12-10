# Many positive-sign octahedral product zeros from the original three- or four-isogenies

**Proved.** Let $p>37$ be an actual exceptional prime of a non-CM rational $E$ and let $X=X_{\rm ns}^+(p)$. The following two choices are made separately, with no assumption about common support:

* $R_3$ is the three-dimensional augmentation representation of the four cyclic order-three subgroups of the original $E$; for this choice assume $j(E)$ is not a rational cube. Put $\chi=\chi_{-3}$.
* $R_4$ is the three-dimensional representation of differences in each of the three pairs of cyclic order-four subgroups above a common two-line; for this choice assume the mod-four image is full. Put $\chi=\chi_{-4}$.

Suppose $R$ is unramified at $p$, as holds in particular if the original curve has good reduction at $p$ up to quadratic twist. For all sufficiently large $p$ at least $\gg p/\log p$ distinct non-CM normalized weight-two newforms $f$ of trivial character and exact level $p^2$, with $W_{p^2}=+1$, satisfy
$$
 \operatorname{Hom}_{G_{\mathbf Q}}\big(R,A_f(\overline{\mathbf Q})\otimes\mathbf Q\big)\ne0,
 \qquad L(f\otimes\chi,1)L(f\otimes R,1)=0.                 \tag{1}
$$
Both factors have sign $+1$. Forms are counted with their distinct embeddings. This concerns every allowable original invariant, **including integral ones**. The rank and spectral-support assertion above does not need the unramified-at-$p$ assumption; we use it only for the product and signs.

In particular the four fixed CM comparisons of the [rational-cube reduction](R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md) satisfy the second assertion for all sufficiently large exceptional coefficients. Indeed [the fixed full-six field result](R2119-maximal-simultaneous-auxiliary-adic-images-over-a-fixed-full-six-field.md) gives full mod four. The reference $A$ has good reduction at $p$ for $p>d$, and the simultaneous twisting normalization does not change the projective image. In that normalization $E[6]\simeq A[6]$ is unramified at $p$, and $E$ is potentially good there by the original exceptional-prime criterion. Finite inertia on the 3-adic Tate module is trivial since it reduces to identity and the principal kernel modulo three is torsion-free (use the binomial leading-layer argument). Thus $E$ has good reduction there in that normalization. This supplies positive-sign product zeros using a different marking from the [all-negative six-marked calculation](R2119-the-actual-full-six-marking-preserves-negative-central-signs-for-four-fixed-cm-comparisons.md). For nonintegral invariants the earlier more specific type information of [R1933, §6](R1933-original-octahedral-rank-bridge-and-forced-zero.md) should still be used where applicable.

## The two representations

For $R_3$, write $E:y^2=x^3+a x+b$ and $\Delta=-16(4a^3+27b^2)$. The four abscissas are the roots of $X^4+2a X^2+4bX-a^2/3$. The three pair sums $u=x_1x_2+x_3x_4$ and its two analogues have equation
$$
                       (u-2a/3)^3=-\Delta/27
$$
by elementary symmetric functions. Since $j=c_4^3/\Delta$ is a noncube, this irreducible pure cubic has splitting group $S_3$. The four-letter group has no fixed letter by the rational isogeny exclusion (P. Lemos, [*Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies* (2019)](https://arxiv.org/abs/1702.01985)). A nontransitive action without a fixed letter would embed in $S_2\times S_2$, impossible. The order is divisible by both four and six. An index-two subgroup of $S_4$ would be $A_4$ and not map onto $S_3$, so the image is $S_4$.

The standard three-dimensional representation is irreducible and orthogonal, has determinant the sign $\chi_{-3}$ of the resolvent, and complex conjugation acts by a transposition, since it fixes the two eigenlines with eigenvalues $1,-1$ on $E[3]$ and interchanges the others. Its twist by its determinant is the octahedral rotation representation. For $R_4$ these same facts with determinant $\chi_{-4}$ are exactly [R1933, §§1–3](R1933-original-octahedral-rank-bridge-and-forced-zero.md): the full projective group is the signed permutation group of order 48, acting irreducibly on the three pair differences. In both cases complex conjugation has eigenvalues $1,1,-1$ on $R$.

## A point in the required Galois module and its cyclic Hecke support

Let $a=3$ or $4$ according to the chosen source. Map a cyclic subgroup $C$ of order $a$ to the point of $X$ for $E/C$ with the original unoriented $p$-marking transported by the isogeny. The marking before transport is rational. Taking linear combinations of these points with the coefficients in $R$ gives a Galois-equivariant divisor map, with image of degree zero. Fix a basic difference $Z=[P_{C_1}]-[P_{C_2}]$ of distinct lines (above the same two-line in the four case). It is defined over a Galois field $H$ of degree at most 48, namely the splitting field of the lines. The points are distinct by non-CM primitivity.

Here is the needed extension of the [cyclic Hecke rank estimate](R2119-nearly-linear-hecke-rank-in-every-actual-quadratic-orientation-at-once.md) to $H$. Assume $p>53$. Use the fixed auxiliary prime $r=53$. Reduction on $J_X(H)$ is injective on torsion at a place above $r$ since $e\le48<r-1$ and the Jacobian has good reduction. For the residue degree $h\le48$ put
$$
 B_0=2,\quad B_1=X_0,\quad B_j=X_0B_{j-1}-r B_{j-2},\qquad
 F_h(X_0)=B_h(X_0)-(1+r^h).
$$
The prime-to-level Eichler–Shimura congruence used in that estimate gives $B_h(T_r)=\mathrm{Fr}^h+r^h\mathrm{Fr}^{-h}$ on reduced points. Thus $F_h(T_r)$ kills every torsion relation over $H$.

For $m\le Y=\lfloor cp\rfloor$ prime to $6rp$, take the cyclic $T_m$ as before. A nonzero sum with coefficients $0,\pm1$ of $T_m Z$ remains a nonzero divisor after $F_h(T_r)$. Indeed its leading $r$-distance terms are the cyclic degree-$amr^h$ targets of the original $E$ with their specified $a$-kernels; each arises with coefficient one before inserting the signs. All lower terms have smaller $r$-distance, and different coprime parts or different $a$-kernels cannot coincide since a primitive homomorphism from $E$ to a fixed isogenous target is unique up to sign. This is equally true for $a=4$, since the initial isogeny is cyclic of degree four. The total absolute multiplicity is at most
$$
  2Y^2 \max_{1\le h\le48}
       \sum_i |[X_0^i]F_h|\,(r+1)^i .
$$
For an absolute sufficiently small $c>0$ this is below the Abramovich bound $(7/800)p(p-1)/2$ on the gonality of $X$. A torsion relation would give a principal divisor below gonality. Therefore all the subset sums on $[Z]$ are distinct modulo torsion. The self-adjoint integral spectral packing in §3 of the cited estimate applies unchanged. It supplies $\gg p/\log p$ distinct active eigensystems, since $\#\{m\le Y:(m,6rp)=1\}\gg p$.

Each such eigensystem comes from a rational Hecke factor with nonzero projection of the map from $R$: otherwise all its Hecke translates of $[Z]$ would project to torsion as well. Via the prime-to-level Hecke decomposition of $J_{\rm ns}^+(p)$ these are newforms of weight two at $p^2$ with plus Atkin–Lehner sign and trivial character; see V. Dose, G. Lido, P. Mercuri and C. Stirpe, [*Modular curves with many points over finite fields* (2023), Theorem 3.8](https://arxiv.org/pdf/1603.07489), and the spectrum used in R1933. Composition with a nonzero coordinate of the isotypic projection gives the Hom assertion in (1).

Only $O(\sqrt p\log p)$ of these systems can have CM. In fact the weight-two CM conductor formula $|D_M|\operatorname{Norm}\mathfrak f=p^2$ forces $p\equiv3\bmod4$, $M=\mathbf Q(\sqrt{-p})$ and conductor the prime over $p$. The CM description and conductor formula are as used in [R1010, §3](R1010-original-CM-divisor-nontorsion-in-nonCM-part.md). Fix one infinity type, as conjugation exchanges the choices. The quotient of any two inducing characters of that type and the given central character is a finite ray character trivial on rational principal ideals prime to $p$. The residue group at that conductor is $\mathbf F_p^\times$, already filled by rational integers, so the quotient factors through the ordinary ideal class group. There are at most $h_M\ll \sqrt p\log p$ choices by the imaginary quadratic class number formula and the elementary bound $L(1,\chi_M)\ll\log p$ (sum to the conductor, then use periodicity and partial summation). Removing them leaves the claimed lower bound.

Finally apply [R1933, §§2,4, equation (2)](R1933-original-octahedral-rank-bridge-and-forced-zero.md) for each of the remaining $f$. The determinant $\chi$ is odd, $R(c)$ has spectrum $1,1,-1$, and $R\chi$ has noncyclic octahedral rotation image, unramified at $p$ under the additional assumption. The conclusion of that theorem, by contraposition from the nonzero Hom space, is exactly the product in (1) and the two positive signs. No nonvanishing theorem for either companion on an active system has been assumed. This does not imply that one prescribed factor rather than its companion vanishes on every such system, nor that the two choices of $R$ activate the same systems.
