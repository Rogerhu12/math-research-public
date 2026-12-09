# A pointwise Heegner logarithm congruence at all original multiplicative poles

Let $E/\mathbf Q$ be non-CM, and let $P=p^a$, $p>37$, be an actually attained nonsplit Cartan-normalizer level. Let $K$ be its imaginary rotation field. Assume a rational quadratic twist $C$ has good supersingular reduction at $p$. This hypothesis includes the original own-unit rows, including valuation six of the original minimal discriminant; this theorem does not assert that every potentially supersingular curve can be made good by a quadratic twist.

Fix any such $C$, its normalized newform $f$, and its conductor $N_C$. Let $\mathcal S$ be all its multiplicative reduction primes, and write $s_q=a_q(C)\in\{1,-1\}$ for $q\in\mathcal S$. These are actual poles of the same $j$-invariant. Put $k=1$ for an arbitrary $K$; if $K$ has ordinary class number one, one may instead put $k=a$. All nine class-number-one fields are included in this second assertion.

Let $H$ be any imaginary quadratic field, different from $\mathbf Q(i),\mathbf Q(\sqrt{-3})$, in which every prime dividing $pN_C$ splits. Write $\mathcal H=\operatorname{Hilb}(H)$, $G=\operatorname{Gal}(\mathcal H/H)$. Choose compatible Heegner level ideals and let $P_C\in C(\mathcal H)$ be the image of the conductor-one CM point minus the cusp under any rational modular parametrization taking the cusp to zero.

There is a genuine CM companion $g$, good at $p$, of level

$$
                   N_g=N_C/\prod_{q\in\mathcal S}q.                    \tag{1}

$$
Use a residue ideal $I=\lambda$ for $k=1$, or $I=(p^a)$ for the class-number-one full-depth construction below. Extend this ideal without changing its valuation whenever extending coefficients. For $u=f,g$, let $\mathbf l_u$ be the array over the full group $G$ of logarithms of the individual conductor-one class points, against the differential normalized by the eigenform. The companion array is on its associated abelian variety of $\mathrm{GL}_2$-type; it need not be on a rational elliptic curve. Let $X_q$ be the permutation of the arrays given by the weight-zero degeneracy operator at the chosen prime of $H$ over $q$. All $X_q$ commute. Then both arrays $\mathbf l_u/p$ are integral, and

$$
 \boxed{\displaystyle
       \frac{\mathbf l_f}{p}\equiv
          \prod_{q\in\mathcal S}(1-s_qX_q)\,
                       \frac{\mathbf l_g}{p}\pmod I .}               \tag{2}

$$
This holds at every embedding over $p$, with the compatible companion coefficient embedding. It retains the full $p$-part of $G$. In particular it imposes no restriction $q\equiv-1\bmod p$.

Here are consequences involving only actual points on $C$.

* If $q\in\mathcal S$ is split multiplicative, let $\tau\in G$ be the chosen class over $q$, and $Z=\mathcal H^{\langle\tau\rangle}$. For every $w\mid p$ of $Z$, and every translate of the point,

$$
                  \operatorname{Tr}_{\mathcal H/Z}P_C
                                  \in p^k C(Z_w).                   \tag{3}

$$
Thus every basic Heegner trace to $H$ is locally $p^k$-divisible. If $\tau=1$, the individual class point has this property; no condition on $p\mid h_H$ is needed.
* If $q$ is nonsplit multiplicative and $\tau$ has even order $m$, put

$$
       Y=\sum_{j=0}^{m-1}(-1)^j\tau^jP_C,\qquad
       Z_2=\mathcal H^{\langle\tau^2\rangle}.

$$
Then $Y\in C(Z_2)$ and $Y\in p^k C((Z_2)_w)$ for all $w\mid p$, likewise for every translate.
* More generally, an integral group-ring combination annihilating
$\prod_{q\in\mathcal S}(1-s_qX_q)$ modulo the relevant precision yields the same local divisibility of that combination of the actual class points.

A single nonzero corresponding local digit excludes the proposed original level. Existence of such a digit for every curve is not asserted. A nonintegral original can always be twisted to make any one chosen pole split multiplicative while retaining the assumed good reduction at $p$: prescribe the local squareclasses at these two primes and use rational weak approximation. There is no requirement on the signs at the other poles. Twisting preserves the attained normalizer level because it multiplies matrices by central signs.

## 1. The companion and its exact conductor

At every true pole the already proved Tate condition gives $P\mid-v_qj(E)$ and $q\ge 2p-1$. At a multiplicative pole its representation modulo $P$ is unramified, with Frobenius roots $s_q,s_qq$. At an additive pole its residual inertia is the nontrivial scalar quadratic character. At all other primes away from $p$, the curve has potentially good reduction, whose finite geometric inertia has order prime to $p>37$. These are statements about the actual curve and the attained level, not about a hypothetical lift of its residual representation.

For an arbitrary $K$, apply Billerey–Nuccio, Corollary 1.3, to the rational curve $C$, which is good at $p$. It provides a weight-two CM newform of trivial nebentypus and level exactly the prime-to-$p$ residual Artin conductor, with representation congruent to $C[p]$. The nonsplit-normalizer containment is the hypothesis; equality with the full normalizer is unnecessary. See [the published paper](https://www.numdam.org/item/10.5802/jtnb.1043.pdf), Corollary 1.3 and Remark 1.2(2).

At a potentially good prime, reduction of a finite prime-to-$p$ inertia representation preserves invariants for each ramification group, so it preserves the conductor exponent. At an additive pole, the odd prime $q\ge2p-1$ has tame exponent two both before and after reduction. At a multiplicative pole the exponent drops from one to zero. This proves (1). Every common bad prime consequently has exponent at least two, so $a_q(f)=a_q(g)=0$.

For the full-depth assertion when $h_K=1$, choose a rational curve $A_K$ with CM by $\mathcal O_K$ and with bad reduction supported at $2,3,\operatorname{disc}(K)$. The original $p$ is inert and unramified in $K$, so this reference is good at $p$. The [whole-depth character comparison](R2118-one-ray-ideal-for-all-depths-in-each-class-number-one-field.md), §1, gives, in one fixed inert orientation,

$$
          \lambda_{C,P}=(\psi_{A_K,p}\bmod P)\nu,\qquad
          \nu^{12}=1,\quad \nu^c=\nu^{-1},\quad
          \nu(\sigma^2)=1\quad(\sigma\notin G_K).                    \tag{4}

$$
The finite character has its unique Teichmüller lift. Take the algebraic Hecke character of $A_K$, of infinity type $(1,0)$ in matching conventions, multiplied by this lift, and form its theta series $g$. It is cuspidal since the two infinity types of the character and its conjugate differ. The determinant is exactly cyclotomic: on $G_K$ the finite factors cancel, and on the exterior coset the last identity in (4) removes the determinant discrepancy. Thus $g$ has trivial nebentypus. Integral induction, after the unramified extension splitting the Cartan, gives a genuine isomorphism of its representation modulo $P$ with $C[P]$.

The coefficient field embeds in $K(\mu_{12})$, since the reference Hecke character takes values in $K$; its completion at the selected prime is unramified at $p$. Good supersingular inertia of the two curves has the conjugate level-two fundamental characters. Reversing the orientation costs order $p+1>12$, whereas (4) has order at most twelve. Therefore in the chosen orientation $\nu$ is unramified at $p$. The theta series is good at $p$. Away from $p$, its finite geometric inertia has prime-to-$p$ order, so reduction preserves its conductor as well. Its conductor is thus the same residual conductor (1).

In both constructions $a_p(g)=0$. Indeed good supersingular inertia of $C[p]$ gives projective rotations of order $p+1$, and the local Frobenius conjugates them by inversion. The rotation field is unramified and inert at $p$. The good CM induction at this inert prime has trace zero. Also $a_p(f)=0$.

## 2. A one-sided coefficient identity at every multiplicative pole

Write $Q$ for the Fourier variable, to distinguish it from a prime. Let

$$
             U_u=\theta^{-1}(u^{(p)}),\qquad
             U_u(Q)=\sum_{p\nmid n}\frac{a_n(u)}nQ^n
             \quad(u=f,g),                                        \tag{5}

$$
with zero constant term. These are integral weight-zero functions on the ordinary locus at a sufficiently divisible common level. The ordinary locus here concerns the auxiliary CM elliptic curves with CM by $H$; the two target forms are supersingular at $p$.

Fix $q\in\mathcal S$ and write $s=s_q$. The companion is good there and its Frobenius roots modulo $I$ are $s,sq$. Its prime-power coefficients are the complete homogeneous symmetric polynomials in these roots. Consequently, for $j\ge1$,

$$
              a_{q^j}(g)-sq\,a_{q^{j-1}}(g)
                              \equiv s^j=a_{q^j}(f)\pmod I .        \tag{6}

$$
This is a polynomial identity even when the two roots coincide. For instance their generating series satisfies

$$
 \frac{1-sqT}{(1-sT)(1-sqT)}=\frac1{1-sT}.

$$
In the integrated series, division by $q^j$ turns the coefficient $sq$ in (6) into $s$ multiplying $U_g(Q^q)$. At the remaining good primes the characteristic polynomials agree; at all common bad primes the positive prime-power coefficients are zero. Multiplicativity therefore gives the full Fourier congruence

$$
                    U_f\equiv
                \prod_{q\in\mathcal S}(1-s_qV_q)U_g\pmod I,
           \qquad V_qU(Q)=U(Q^q).                                  \tag{7}

$$
There is no division by $q-1$, and no need to cancel a nonunit operator.

For the analytic interpretation use Kriz–Li, *Goldfeld's conjecture and congruences between Heegner points*, Forum Math. Sigma 7 (2019), e15, [published text](https://doi.org/10.1017/fms.2019.9), §§3.3–3.6, Lemma 3.4, Theorem 3.8 and the argument preceding (14),(15). Their construction identifies (5) with the $p$-depletion of the Coleman primitive normalized at the cusp, applies the integral Fourier-expansion principle on the ordinary locus, and identifies $V_q$ there with the chosen ideal-class shift. These statements are pointwise, before a class-character sum. Applied to (7), they give

$$
                    \mathbf U_f\equiv
                \prod_{q\in\mathcal S}(1-s_qX_q)\mathbf U_g\pmod I.  \tag{8}

$$
Level ideals are compatible under the degeneracy projections. Principal ideals act trivially at weight zero, so the values in (8) are arrays on the full finite group $G$, even if $p\mid |G|$.

## 3. Recovering the individual logarithms integrally

Let $F_u$ be the Coleman primitive associated with the normalized differential of $u$, vanishing at the cusp. Its value at each CM point is the logarithm of that point minus the cusp. The weight-zero good-prime depletion is

$$
           U_u=F_u-\frac{a_p(u)}pV_pF_u+\frac1pV_p^2F_u
                    =F_u+\frac1pV_p^2F_u .

$$
Use the same chosen prime of $H$ over $p$ at both levels. Evaluation yields

$$
                      \mathbf U_u=(p+X_p^2)\mathbf l_u/p.           \tag{9}

$$
The operator $p+X_p^2$ is invertible on integral arrays:

$$
            (p+X_p^2)^{-1}
              =X_p^{-2}\sum_{j\ge0}(-pX_p^{-2})^j .

$$
The series converges $p$-adically and uses only permutations and integral scalars. Hence each array $\mathbf l_u/p$ is integral separately. This does not presume integrality after division by some additional pole Euler factor. Apply this same inverse to (8); it commutes with every $X_q$, proving (2). No Fourier inversion over $G$, and thus no division by its order, has occurred.

For a split multiplicative pole, the sum $T=1+\tau+\cdots+\tau^{m-1}$, $m=\operatorname{ord}(\tau)$, satisfies $T(1-X_q)=0$; using the inverse shift instead of $\tau$ gives the identical conclusion. Applying $T$ to (2) therefore makes the normalized logarithm of the actual trace, divided by $p$, zero modulo $I$. The alternating sum in the statement similarly annihilates $1+X_q$ when $m$ is even. Its invariance under $\tau^2$ also proves the asserted field of definition. The same computation applies to any integral annihilator of the product.

Let $\omega_C$ be a Néron differential. The chosen parametrization satisfies $\omega_C=c_\varphi\omega_f$ for an integer $c_\varphi$; only its integrality is required. See Česnavičius–Neururer–Saha, [*The Manin constant and the modular degree*](https://ems.press/content/serial-article-files/42577?nt=1), JEMS 26 (2024), §1, p. 574 and its footnote 1. Thus every indicated trace $Y$ has Néron logarithm in $p^{k+1}\mathcal O_F$ in its local field $F$ at $p$. In the arbitrary-$K$ first-layer case, the initial congruence gives a positive valuation of $\log_{\omega_C}(Y)/p$; since this element belongs to the unramified field $F$, that valuation is at least one, even if the companion coefficient field is ramified.

The local fields in question are unramified over $\mathbf Q_p$, since $p$ splits in $H$ and its Hilbert field is unramified over $H$. Good supersingular reduction has no geometric points of order $p$, so its residue group has order prime to $p$. The formal logarithm is an isomorphism on the depth-one formal group onto $p\mathcal O_F$. Consequently it identifies the $p$-adic completion of $C(F)$ with $p\mathcal O_F$, and

$$
       Y\in p^k C(F)\quad\Longleftrightarrow\quad
                      \log_{\omega_C}(Y)\in p^{k+1}\mathcal O_F .

$$
This proves all the local divisibility assertions. One can choose either of the two primes over $p$ in the auxiliary ordinary construction, because $p$ divides neither level. At other embeddings use the conjugate companion coefficient embedding as necessary. The congruence with the rational $f$, and the chosen level ideals away from $p$, are preserved. Thus the conclusions hold at every $w\mid p$, for every class translate.

## 4. Consequences for the original marked comparison and a finite group test

Suppose $K\in\{\mathbf Q(\sqrt{-3}),\mathbf Q(i)\}$ and one of the specifically matched rational curves in the [original marked Heegner comparison](R2119-an-original-heegner-trace-at-every-strict-place-of-its-marked-selmer-class.md), §§2–3, has good supersingular reduction at $p$ and any split multiplicative pole. No further twisting of that matched curve is made. For each non-torsion basic Heegner trace $y_H$, let $m_H$ be its actual free index valuation, $t$ the clipped $p$-content of the original CM mark $R$, and $o_p(R)$ the exponent of its order modulo $P$ locally at $p$. The prior theorem gives

$$
  \max(0,o_p(R)-m_H)=\max(0,o_p(y_H)-t).

$$
Here (3) gives $o_p(y_H)=0$. Therefore

$$
                              m_H\ge o_p(R).                       \tag{10}

$$
This is a simultaneous global index condition at that same original mark, including when the matched curve has positive rational rank. If the mark is locally $p$-primitive, the right side is $a$. For other twists in the theorem no identification with this fixed rational mark is made.

There is also a finite first-digit test using the whole class group. Suppose $G$ is a $p$-group with cyclic invariant factors $p^{b_1},\ldots,p^{b_t}$. Its augmentation ideal over $\mathbf F_p$ has nilpotence index

$$
                               1+\sum_i(p^{b_i}-1);

$$
this follows directly from the presentation by the variables $g_i-1$ with $(g_i-1)^{p^{b_i}}=0$. If the number of split multiplicative poles exceeds $\sum_i(p^{b_i}-1)$, the product in (2) vanishes modulo the residue ideal. Hence every individual $G$-class point is locally $p$-divisible at every place over $p$. Nonsplit factors do not interfere. This test requires no assertion that the auxiliary class group is always a $p$-group.

The conclusion is an integral pointwise comparison and necessary local tests. It gives neither a universally nonzero conflicting digit nor a global primitive Heegner point. In particular basic trace vanishing at a split pole is consistent with its Tamagawa contribution; one cannot divide the corresponding $1-X_q$ or infer vanishing of a companion basic trace. The residual first-layer construction allows arbitrary varying rotation fields and class numbers; the full $P$ construction proved here uses $h_K=1$. The original potentially supersingular rows not quadratically good at $p$, the remaining actual nonzero-digit question and the full Serre-uniformity quantifiers are still to be resolved.
