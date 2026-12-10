# A quadratic rank in a single original neighbour field from simultaneous principal and rotation labels

**Proved.** Suppose a non-CM $E/\mathbf Q$ has an exceptional prime $p>37$ with projective field $L$, actual nonsplit Cartan $T$, rotation field $K=L^T$, and two-division sign $\delta$. Put $n=p+1$, $M=p-1$. The group of $L/\mathbf Q$ is dihedral of order $2n$ by [R1](../results.md). Take a real-embedded degree-$n$ neighbour field $F=\mathbf Q(j(E/C))$ with $C$ fixed by complex conjugation. No pole, height, discriminant, class number or restriction on coincidences of the two quadratic characters is needed.

Take $e=0,1$ separately. Let $B_e$ be the product, once per rational orbit, of the newform factors of trivial nebentypus, weight two and exact conductor $4^e p^2$ of **regular principal** type $\{\alpha,\alpha^{-1}\}$ at $p$, for $\alpha$ of order $>2$ on $\mathbf F_p^\times$, and for $e=1$ of the sign type at $2$ (the finite cuspidal of $\mathrm{GL}_2(\mathbf F_2)$). Write $D_e=B_e^{\delta^e}$ for its quadratic twist, taking the identity for the trivial character.

For **each specified** $\alpha$ of order $d>2$ on $\mathbf F_p^\times$ and **each specified** $\nu$ of order $h>2$ on $T$, assume
$$
                  \frac{dh}{2^{\omega(d)+\omega(h)}}>\frac{19200}{7}.       \tag{1}
$$
There is a normalized constituent $f$ of $B_e$ of the specified inertial type with
$$
 \left(A_f^{\delta^e}(L)\otimes_{\mathcal O_f,\iota}\mathbf C\right)^\nu
       \ne 0,\qquad
           L(f_K,\nu\,(\delta^e|_{G_K}),1)=0.                            \tag{2}
$$
Here the tensor denotes the summand at the embedding giving $f$, in the isogeny category. The character $\nu$ is inflated from $T$ without any enlargement of $L$. The same $f$ gives both assertions. The constituent can vary with the two labels.

Consequently for **each** $e$,
$$
 \operatorname{rank}D_e(F),\quad
 \operatorname{ord}_{s=1}L(D_e/F,s)
                \ \ge\ \frac{(p-3)(p-1)}4-O(1).                       \tag{3}
$$
More precisely these lower bounds already hold on the sum of the rotation orders $h>2$. For all sufficiently large $p$ the rank modulo the sum of the groups over proper subfields of $F$, and the order of the primitive rotation product over $F$, are both at least
$$
                          \frac{(p-3)\varphi(p+1)}4.                   \tag{4}
$$
In particular all but an absolutely bounded number of unordered pairs of unordered regular labels occur, counting complex embeddings. This does not assert that every newform at a fixed label occurs.

## 1. Two free cyclic actions

Use the projective basis curve of [the supercuspidal and primitive-rotation theorem, §§2–4](R2119-supercuspidal-types-and-primitive-ring-class-characters-over-the-original-projective-field.md), with the alternating two-marking added if $e=1$. The deck group is $G\times B$, where $G=\mathrm{PGL}_2(\mathbf F_p)$ and $B$ is trivial or the order-two orientation switch. There are still two geometric components. The determinant modulo squares at $p$ labels them, and the map from $\mathrm{SL}_2(\mathbf Z)$ onto the product of the special linear groups modulo $2$ and $p$ is surjective. Thus each component has congruence index $2^e |G|/2$ in the effective modular group. At the non-CM invariant the geometric fibre is a regular $G\times B$-set. Having fixed a point above $E$, arithmetic acts on this fibre from the opposite side by the projective representation and by the two-sign. This description of the regular set does not require the image to be all of $G\times B$.

Let $U$ be the translations in the affine Borel of $G$, and $t$ the dilation by a primitive element. Let $r$ generate $T$ in the opposite action. Use the oriented difference on the two-mark if present and the point itself otherwise. Sum its left translates over $U$, giving $v$. Then
$$
             t^i r^j v\quad(0\le i<M,\ 0\le j<n)
$$
are nonzero divisors of pairwise disjoint support. Indeed $T$ acts simply transitively on the lines, so the affine Borel meets $T$ in the identity. Thus the multiplication map from the Borel times $T$ to $G$ is bijective. Each divisor has absolute mass $2^e p$. On the span of these divisors the action of $G_K$ is the actual rotation action multiplied by $\delta^e$, since a switch in the second marking acts on the oriented difference by $-1$. Left operators commute with arithmetic. Although $r$ by itself need not be realized with trivial two-sign, it is a well-defined permutation on this geometric fibre. On the signed span it agrees, up to a known sign, with a Galois lift. In particular its projections pass to divisor classes equivariantly for $G_K$.

For an operator $s$ of order $a$ and $b\mid a$ use the polynomial in the integral group ring
$$
      Q_{a,b}(s)=\prod_{\ell\mid b,\ \ell\ {\rm prime}}(1-s^{b/\ell})
                         \sum_{i=0}^{a/b-1}s^{bi}.
$$
On characters it is nonzero exactly at order $b$. Apply it on both sides to form
$$
                 Z=Q_{M,d}(t)Q_{n,h}(r)v.
$$
The free action just proved implies $Z\ne0$. Its component degrees vanish since $t$ acts on the degree vector with order dividing two. The mass bound is
$$
          \|Z\|_1\le 2^e |G|\frac{2^{\omega(d)+\omega(h)}}{dh}.       \tag{5}
$$

## 2. Nonvanishing and the two labels

The field $L\mathbf Q(\sqrt{\operatorname{disc}E})$ of definition has ramification index at most six at 11. In the projective field the bound is three by the cyclic special-fibre automorphism or Tate argument of the [projective detection lemma, §3](R2119-supercuspidal-types-and-primitive-ring-class-characters-over-the-original-projective-field.md), and the two-sign costs at most two. At this prime of good reduction for the modular Jacobian, torsion therefore injects under reduction since $6<11-1$. For any arithmetic Frobenius lift $\sigma$, Eichler–Shimura gives that $T_{11}-\sigma-11\sigma^{-1}$ kills torsion on this field. The scalar diamond is trivial on both markings.

Applied to $Z$ the operator gives a nonzero formal divisor. On the original fibre only $-\sigma-11\sigma^{-1}$ contributes, since $E$ has no degree-11 self-isogeny, and this operator is invertible on the finite permutation space. Its positive degree after the full operation is at most $12\|Z\|_1$, strictly less than $7\cdot 2^e |G|/1600$ by (1) and (5). This is below the gonality of either component by D. Abramovich, [*A linear lower bound on the gonality of modular curves* (1996), Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012). The divisor cannot be principal. Hence $[Z]$ has infinite order.

Decompose its nonzero image over $\mathbf C$ by the dilation acting on $U$-invariants and by $G_K$ after twisting by $\delta^e$. There is a nonzero simultaneous summand for some characters of orders $d,h$. The action of $\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q)$ on the **coefficient scalars** can carry these characters to any prescribed $\alpha,\nu$ of those orders simultaneously. Indeed $\gcd(M,n)=2$. Power exponents that are units modulo $d$ and $h$ therefore agree modulo the gcd and lift to a single unit modulo their lcm. This is precisely the extra freedom gained by using the opposite cyclic groups of different orders.

At the automorphic place $p$ a $U$-fixed vector of dilation character $\alpha$ in this scalar quotient generates only the principal type with pair $\{\alpha,\alpha^{-1}\}$. In fact Frobenius reciprocity gives a map from the Borel induction with diagonal character $\alpha(a/d')$ on $\operatorname{diag}(a,d')$. This induction is irreducible since $\alpha^2\ne1$. At two the orientation difference selects the sign representation of $\mathrm{GL}_2(\mathbf F_2)$, whose unipotent invariants vanish. Thus it selects the depth-zero cuspidal type of conductor exponent two. For $e=0$ the form is spherical at two. Scalar invariance gives trivial nebentypus, so the finite types give exactly the spectra defining $B_e$. See [the principal type calculation](R2119-every-large-order-principal-type-on-the-original-marking.md), [R1917, §§3–5](R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md) and J. Weinstein, [*Hilbert modular forms with prescribed ramification* (2009), §2](https://arxiv.org/abs/0801.4416).

The adelic modular Jacobian decomposition, as in [the projective theorem, §4](R2119-supercuspidal-types-and-primitive-ring-class-characters-over-the-original-projective-field.md), now gives a nonzero point component on some $A_f$, transforming under $G_K$ by $\nu\,(\delta^e|_{G_K})$. After twist it is fixed by $G_L$, proving the point assertion by descent up to isogeny. This argument is valid also when the sign character already factors through $L$.

Every such $f$ is non-CM. A quadratic inducing field would be imaginary, unramified outside $2,p$. It cannot ramify at two. For $e=0$ inertia is trivial on the parameter and for $e=1$ its projective image has order three, whereas ramification in an inducing field would give a quotient of order two. At $p$ the local parameter is a sum of two characters of ratio having inertial order $d/\gcd(d,2)$. A local induction from a quadratic field would be invariant under that quadratic twist, so the ratio would be quadratic, requiring $d=4$. But then $p\equiv1\bmod4$, and there is no imaginary quadratic field ramified only at $p$. These observations exclude all possibilities.

The character $\nu\,(\delta^e|_{G_K})$ is anticyclotomic and trivial on rational ideles. For $\nu$ use transfer to the rotation subgroup, and for $\delta$ use that the rational norm on diagonal rational ideles is squaring. Its square is $\nu^2\ne1$. The nonvanishing-implies-finiteness theorem of J. Nekovář, [*Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, (2012), Theorem A′ and §§0.10–0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf), applies exactly as in §4 cited above. In particular this is a ring-class character and common conductor primes are allowed. It gives the central zero in (2).

## 3. Counting over one and the same field

Write $c$ for complex conjugation. As proved in [the projective theorem, §6](R2119-supercuspidal-types-and-primitive-ring-class-characters-over-the-original-projective-field.md), $F=L^{\langle c\rangle}$, and the primitive rotation part of $D_e(L)$ is killed by projection onto the points of every proper subfield of $F$. Equivalently the primitive projector annihilates the span from those subfields. For every $h>2$ and every inverse pair $\{\nu,\nu^{-1}\}$ of order $h$, conjugation exchanges the two point spaces in (2) and acts trivially on the coefficient scalars. Their sum thus contributes at least one dimension to the $c$-invariants for the indicated complex newform. Different inertia inverse pairs have distinct complex newforms. Different rotation inverse pairs for the same form occupy disjoint simultaneous summands. This counts independent dimensions of $D_e(F)\otimes\mathbf C$ without any assertion about independence among points in a single simultaneous summand.

By Frobenius reciprocity $\mathrm{Ind}_{\langle c\rangle}^{\mathrm{Gal}(L/\mathbf Q)}1$ contains each two-dimensional dihedral representation induced from a rotation inverse pair exactly once. Artin formalism gives one factor in (2) per such pair and per coefficient embedding. The remaining one-dimensional summands give ordinary modular twists. Every factor is holomorphic at the center by automorphic induction and Rankin–Selberg theory (or cuspidal base change of the non-CM form, followed by a Hecke character twist). Thus these dimensions are also lower bounds for the corresponding analytic orders.

There are $(p-3)/2$ regular principal inverse pairs and $(p-1)/2$ rotation inverse pairs of order greater than two. Condition (1) excludes only an absolutely bounded number of pairs, since $b/2^{\omega(b)}\to\infty$ and each bounded order accounts for a bounded number of characters. For $h=p+1$ it excludes none once $p$ is sufficiently large, and there are $\varphi(p+1)/2$ primitive inverse pairs. This proves (3) and (4). In particular the conclusion is quadratic in $p$ before discarding imprimitive rotation orders, for either choice of orientation. No rank upper bound of smaller magnitude for these actual fields is used or obtained.
