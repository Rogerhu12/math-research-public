# R2597 — The divided central value identity for the two inert companion points in the entire norm quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-divided-central-value-identity-for-the-two-inert-companion-points-in-the-entire-norm-quotient.md)。以下保留全部证明正文。

# The divided central value identity for the two inert companion points in the entire norm quotient

Keep the assumptions, fields, actual points $U,U'$ and coefficient rings of [the free two-inert companion module](../notes/2026-12-12-a-free-two-inert-companion-module-and-the-specialization-of-its-actual-quotient-on-one-primitive-axis.md). Thus $U=\Theta U'$ with $\Theta\in R$, and
$$
  R=\mathcal O[G_q\times G_\ell]/(N_q,N_\ell),\quad
           X=\sigma-1,\quad Y=\tau-1,\quad
           |G_q|=p,\quad |G_\ell|=p^b .
$$
Let $\dagger$ conjugate the CM coefficients and invert both labels. Use one CM slot of the alternating compact complex with both primes transverse, and let $D_A$ be its determinant for $A:y^2=x^3+225$. In a slot of $R$ we use the corresponding projection for the determinant, or its inverse-label version if changing the common Artin convention.

**Theorem.** In the entire integral norm quotient, componentwise,
$$
                        (\Theta\Theta^\dagger)=(D_A).             \tag{1}
$$
The identity specializes in particular to $Y=0$ over $\mathcal O[\zeta_p]/p^b$. It is important here that at the inert places the central value arrays themselves have nonunit local factors. A quotient by the raw reference array in the integral ring would not be justified by its augmentation.

## The exchanged transverse determinant

For the reference $C:y^2=x^3+25$ the initial Selmer space is zero at these primes, by Section 1 of [the exchanged construction](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md). Its first transverse change at $q$ has residual dimension one in each slot. In fact the upper bound is the one added singular dimension, and the parity changes. The compact single kernel is consequently free of rank one over the primitive cyclotomic ring, by the alternating presentation. The trace $T_C$ is a generator. To see this, its derivative modulo $p$ has nonzero singular value at $q$ by the choice of $Q$, so $X^{p-2}T_C$ is nonzero modulo $p$ in the full point lattice by the norm-zero derivative calculation. Completed points are saturated in compact usual Selmer, and the single kernel embeds into it as in the free module proof.

Reduction modulo $X$ of this compact class gives the line of $x_q$. Indeed the coefficient embedding into the permutation module is multiplication by $X$, and applying the derivative modulo $p$ to the embedded class amounts to multiplication by $-N_q$ on a lift. This is restriction of the augmentation up to sign. The transverse local line specializes to the inertia line, and residual restriction is injective by absence of torsion. At $\ell$ this line has nonzero localization by hypothesis. Changing the second condition therefore kills it and introduces no new singular class, by the duality argument at a nonzero finite row. The residual transverse dimensions at $q,\ell$ together are zero. Thus $D_C$ is a unit in each slot and the double norm kernel of $C$ has no rational points of infinite order. This last assertion concerns only the component with both norms zero.

## Two fully ramified character factors

The scalar in $U=\Theta U'$ belongs already to the rational norm quotient over $K$. Indeed on the simultaneous kernel the map given by $U'$ from this quotient is an isomorphism after extending scalars to the completions at $p$, by the free module theorem, so it is one over $K$. Base change to $\mathbf C$ with one fixed CM embedding now shows that every full-support projection of $U'$ in that embedding is nonzero.

We apply the [split point ratio proof](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md), Sections 2–4, recording the changes for two inert places. For each character $\chi$ of $G_q\times G_\ell$ nontrivial on both factors, it gives
$$
      |\Theta(\chi)|^2
         =D_0\frac{L(\psi_A\chi,1)}{L(\psi_C\chi,1)}               \tag{2}
$$
in arithmetic notation with the same fixed positive constant $D_0$ as there.

Here are the support and normalization checks. In the two old sums the weights on the source are the two cubic characters $w_C,w_A$ of that proof. The identity of the CM projections with the weighted source points is unchanged: the full auxiliary groups and the old group have the same sixfold overlap, and we took sums over the kernels. The opposite CM projection on the original source goes to $A$ and vanishes by the even parity identity of [the self-CM orbit](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md). On the exchanged source it goes to $C$ and vanishes in the full-support component by the preceding paragraph. Thus the projected Hermitian heights are the full weighted source heights, with the fixed exchanged-map scale.

The Gross–Zagier comparison on the two fixed maps in the split point ratio proof now applies with the same old local projections, since the added odd-order angular characters are trivial at $2,3,5$. At either new $v=q,\ell$, the spherical translates by the $v+1$ neighbors have diagonal inner product one and off-diagonal inner product $-1/v$: their sum is zero by the vanishing inert Hecke coefficient and distinct neighbors have distance two. The compact torus modulo the rational center distributes them uniformly. Thus the nontrivial character integral is $(1+1/v)/(v+1)=1/v$ with probability measure, the same for the two sources. This holds even for characters of order strictly below the chosen power, since they are still ramified of conductor exponent one. The normalization factors agree as well: the new twisted factors are one and the unramified central characters and traces of both sources agree at $v$. Consequently all new factors cancel in the ratio. The untwisted signs of $A,C,B$ are $+,+,-$. Each inert ramified angular place flips each of these signs, by the local unramified CM scalar of unitary value $-1$ and the angular Gauss sign (the trace-zero residue class has order at most two modulo the rational units, so has character value one). More explicitly the Gauss sum on the quadratic residue field with additive character through trace is $v$ for such a character, by summing on the rational scalar lines, and the unramified twist contributes $-1$. There are two flips. The two Rankin derivatives therefore have the common factor $L'(\bar\psi_B\chi,1)$ and remaining factors $L(\psi_A\chi,1)$ and $L(\psi_C\chi,1)$, respectively, as in the character table of Section 4 there. Nonvanishing of the exchanged projection makes both denominator factors nonzero. All old and archimedean constants are the same as in that proof, which also proves algebraicity of the ratio constant after the fixed CM periods are used. This proves (2).

## Cancellation in the integral ring

Use the actual marked Robert arrays $Z_A,Z_C$ deleting the two new places, in the common convention of [the integral Robert comparison](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md), Section 2. Its Fourier comparison uses Kato's explicit reciprocity at the study places, with all the new Euler factors omitted. Here every characteristic-zero component of $R$ is ramified at both places. The same local study multipliers apply: at inert $p$ the study prime splits in these ring class fields and the normalization cancels $1+1/p$; at split $p$ the multiplier has unit augmentation $\#D(\mathbf F_p)$ for $D=A,C$ after using the integral study row. The two rational three-torsion points and the Hasse bound exclude anomalous large split $p$. The Betti translates, smoothing factors and fixed algebraic period correction are units, allowing a common unramified extension. In particular there is a single group-ring unit $u$ with
$$
                        Z_A=u\,\Theta\Theta^\dagger Z_C           \tag{3}
$$
on this ring. Indeed (2) gives this equality at every full-support character, with only those explicit group-ring multipliers, and the norm quotient is torsion free with these characteristic-zero components. Complex conjugation on the rational group-ring quotient is exactly $\dagger$ in the product evaluated in (2).

For $D=A,C$ the [integral division calculation](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md) gives
$$
                         Z_D=u_D XY D_D,\qquad u_D\in R^\times      \tag{4}
$$
in the corresponding coefficient extension. We specify the input for $C$, since the new Euler factors at the trivial character are not units. The [full cofactor proof](../notes/2026-12-12-unit-global-cofactors-on-the-entire-tame-ray-algebra-and-the-cm-tower-including-the-unramified-faces.md) applies to the CM twist for $C$ as follows. The smoothing, global lift and norm relations are those of the integral Robert comparison for this very curve. At both new places the scalar is $-v$ and the local singular triangles are identical. The residual unrestricted old complex has terminal dimension zero, by the usual residual vanishing and the triangle removing the study condition. Thus the old maximal minor is one. For the single strict versions the [rectangular tangent argument](../notes/2026-12-12-full-rectangular-tame-tangents-for-the-global-cm-complex-and-the-strict-fiber-at-an-anomalous-place.md) uses distinct CM line and dual characters, the scalar $-1$ in the residual image with deep cyclotomic character one, and independent radicals of the two inert generators. These hold by the principal-ideal CM formula for $C$ (choose generator $-1$ modulo $p^k$ and one at the old conductor by CRT), and valuations at $q,\ell$. In particular the strict square on the global image has size zero or one. The moving-prime divisibility proof on the norm quotient gives the integral multiplier. For its unit test the old marked value is a unit by $L(C,1)\ne0$ outside fixed exceptions. Retain moving one-sided directions giving independent Frobenius linear terms at $q,\ell$, and project off the two inert factors. The two deleted Euler factors then have total order two modulo $p$, with nonzero product of the linear terms, on choosing the moving depths larger than this degree. The determinant has order at least two by the same singular triangles. Thus the multiplier has nonzero constant reduction, exactly the final unit test of the full cofactor proof with original residual size zero. This verifies (4) for $C$ as well.

Both $X,Y$ are nonzero divisors by the full-support description. Cancel $XY$ in (3) using (4) and use the proved invertibility of $D_C$. Faithfully flat descent of ideal equality removes the unramified extension, proving (1). No assertion about the vanishing of the original primary is needed.
