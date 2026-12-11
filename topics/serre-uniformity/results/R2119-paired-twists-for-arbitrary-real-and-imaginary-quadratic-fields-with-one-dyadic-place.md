# Paired twists for arbitrary real and imaginary quadratic fields with one dyadic place

Let $p>67$. Take **any** real quadratic field $F$ and imaginary quadratic field $D$, both unramified at $p$ and each with one dyadic place. Write $h_F,h_D$ for the ordinary class numbers, $\epsilon_F>1$ for a fundamental unit and $w_D=|\mathcal O_D^\times|$. In particular both fields may ramify at two, and their discriminants may have common odd factors.

Use $Y,t$ of [the real unit construction](R2119-a-shared-fundamental-eisenstein-factor-for-the-original-binary-detection-and-every-real-quadratic-unit.md). Write $K$ for the third quadratic field of $FD$, $\psi$ for the nontrivial character of $FD/K$ and $c$ for its minimal ring class conductor. Put $w_c=|(\mathbf Z+c\mathcal O_K)^\times|$ and set $b=1$ if both fields ramify at two, $b=2$ otherwise.

**Theorem.** An explicit integral CM divisor $Z_{F,D}$ on $Y$, of degree zero and transforming under $\chi_F$, has
$$
                 t(Z_{F,D})=\pm\epsilon_F^{\pm 24 b e w_c h_F h_D/w_D},
                        \qquad p\nmid e.                               \tag{1}
$$
If $p\nmid h_Fh_D$, some fundamental split Eisenstein factor $A_f$ of exact level $2p^2$ has nonzero free projection of this divisor. It may simultaneously be required to detect a given original nonzero binary standard component as in the real unit construction. For all embeddings of $M=K_f$ the central orders of the twists by $\chi_F,\chi_D$ are respectively one and zero. These are also the arithmetic ranks over $M$ and the two full Tate–Shafarevich groups over $\mathbf Q$ are finite.

If $p^2\nmid 2^{p-1}-1$, the same $f$ works simultaneously for **all** such pairs and original detections. In particular one fixed $f$ then has the stated nonvanishing for every imaginary quadratic field unramified at $p$ with one dyadic place and $p\nmid h_D$, by taking $F=\mathbf Q(\sqrt5)$.

## 1. The binary line at a conductor prime

The norm descriptions from either quadratic character show that $\psi$ kills rational ideles and factors through a ring class group of conductor dividing both absolute discriminants. Indeed at a prime dividing a character conductor to exponent $r$, the norm of $1+\ell^r\mathcal O_{K,\ell}$ is one modulo $\ell^r$ for $r>0$, and an unramified character kills all local units. In particular $p\nmid c D_K$ where $D_K$ is the discriminant of $K$.

If either field is inert at two, use that character for the norm pullback. Then $2\nmid c$, two splits or ramifies in $K$, and a prime of norm two has $\psi$-value $-1$. Use the horizontal isogeny from an invertible class lattice $\Lambda_A$ of $R_c=\mathbf Z+c\mathcal O_K$ to $\mathfrak l^{-1}\Lambda_A$ as in the real unit construction.

If both fields ramify at two, $\psi$ is ramified above two. Indeed on dyadic inertia the restrictions of both rational characters are nontrivial. If the first were trivial on the kernel of their product on inertia, it would either be trivial or agree with their product, making one of the two trivial. This argument also covers two split in $K$. Thus $2\mid c$. Use the ascending isogeny from $\Lambda_A$ to $R_{c/2}\Lambda_A$. This inclusion has index two by local principality, and it commutes with ideal transport. The target class is the image of $A$ in $\operatorname{Pic}(R_{c/2})$. On each fiber the sum of $\psi(A)$ vanishes by minimality of $c$. In particular we do not need any assumption about the change of the unit group at conductor $c/2$.

In either case the unmarked orbit over $K$ is exactly the set of these binary isogenies indexed by $\operatorname{Pic}(R_c)$. The source already distinguishes all classes and the isogenies are equivariant under CM reciprocity. Lift one full orbit with the extra nonsplit normalizer marking at $p$. Its fiber size $e$ is prime to $p$, by the projective torus argument of the real unit construction. Write $Z$ for the sum over the lifted orbit with weights $\psi(A)$, and take $Z_{F,D}=(1+\iota)Z$ for complex conjugation $\iota$. The descent and character follow by the same biquadratic action as there.

## 2. The exponent and the shared factor

Using the primitive zeta identity (7)–(8) in [the cubic construction](R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md), we have
$$
 \sum_A\psi(A)G(\Lambda_A)
   =-6w_c L'_K(0,\psi)
   =-12w_c(h_D/w_D)h_F\log\epsilon_F .
$$
Here $L_K(s,\psi)=L(s,\chi_F)L(s,\chi_D)$ by induction, $L(0,\chi_D)=2h_D/w_D$ and $L'(0,\chi_F)=h_F\log\epsilon_F$. The conductor cancellation proof there uses only primitivity, including at two. The corresponding sum on targets is the negative of this expression in the horizontal case, and zero in the ascending case by §1. In the logarithm of the modular unit the difference of the two sums thus supplies the factor $b$, the lifted orbit contributes $e$, and adjoining the conjugate contributes two. The character kills the constant in the modular unit formula. This proves (1) in a real embedding, which determines the value up to sign.

All factors of the exponent other than the two class numbers are $p$-units. The torsion exclusion and common-factor proof in §3 of the real unit construction now apply to this very orbit. They give the indicated simultaneous projection, including uniqueness of the supporting completed system under the non-Wieferich hypothesis.

## 3. Central orders in the doubly ramified case

If either field is inert, apply [the genus character theorem](R2119-exact-analytic-and-arithmetic-ranks-on-both-sides-of-a-binary-genus-character.md) directly. In the remaining case §§1–3 of its proof apply unchanged. Indeed the inertness hypothesis was used only to separate the two analytic orders after proving their sum is one. In particular the arithmetic assertions already follow.

For the separation, write either quadratic character as $\chi=\chi_0\chi_1$ with $\chi_0$ primitive of conductor $4$ or $8$ and $\chi_1$ of odd conductor prime to $p$, possibly trivial. Twisting first by $\chi_0$ changes the global sign of $f^\sigma$ by $-\chi_0(-1)$. At two the split Steinberg sign $-1$ becomes $\chi_0(-1)$, the square of the normalized quadratic Gauss sum. At $p$ the unramified twist contributes $\chi_0(p)^2=1$ to the ratio, and the discrete series at infinity is unchanged. See [Pacetti, *On the change of root numbers under twisting and applications*, Theorem 4.2 (1),(5)](https://www.ams.org/proc/2013-141-08/S0002-9939-2013-11532-7/S0002-9939-2013-11532-7.pdf#page=11).

The new level is $p^2\operatorname{cond}(\chi_0)^2$, a square. Indeed the two ramified characters of the twisted special parameter each have the same conductor exponent at two and there are no inertial invariants for a monodromy correction. The second twist is coprime to this level, so the Fricke identity in §4 of the genus character theorem multiplies the sign by $\chi_1(-1)$. The initial sign is $+1$, giving final sign $-\chi(-1)$. This is negative for $F$ and positive for $D$. The two nonnegative orders sum to one, giving exactly the asserted orders.
