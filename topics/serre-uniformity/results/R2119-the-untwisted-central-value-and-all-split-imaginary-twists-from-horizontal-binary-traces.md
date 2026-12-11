# The untwisted central value and all split imaginary twists from horizontal binary traces

Let $p>67$ and use the binary curve $Y$ and unit $t=\lambda(1-\lambda)$ of [the binary detection theorem](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md). Let $K$ be imaginary quadratic, unramified at $p$, with $2\mathcal O_K=\mathfrak l\bar{\mathfrak l}$ split. Write
$$
       h=h_K,\quad d=\operatorname{ord}_{\operatorname{Cl}(K)}
                          [\mathfrak l],\qquad
       h_S=|\operatorname{Cl}(\mathcal O_K[1/2])|=h/d .
$$

**Theorem.** An explicit integral anti-invariant CM divisor $V_K$ over $K$ has nonzero cuspidal Kummer value if and only if $p\nmid h_S$. In particular $p$ may divide $h$. Under this condition there is a fundamental split Eisenstein factor $A_f$ of exact level $2p^2$ with a nonzero free projection of $V_K$. For any given original nonzero standard binary detection we can choose $f$ also detecting that component. For every embedding $\sigma$ of $M=K_f$,
$$
               L(f^\sigma,1)\ne0,\qquad
               \operatorname{ord}_{s=1}L(f^\sigma\otimes\chi_K,s)=1 .   \tag{1}
$$
The ranks over $M$ of $A_f$ and $A_f^{\chi_K}$ over $\mathbf Q$ are zero and one, respectively. Their full Tate–Shafarevich groups are finite. The $\mathfrak p$-primary group over $K$ vanishes on the oriented representative of [the split Steinberg bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md).

In particular **every original nonzero standard binary detection meets an orbit with nonzero untwisted central value and finite rational Tate–Shafarevich group**, for every $p>67$, by taking $K=\mathbf Q(\sqrt{-7})$. The class number is one by the quadratic Minkowski bound. If $p^2\nmid2^{p-1}-1$, a single orbit works simultaneously for all such split $K$, for all the one-place pairs of [the paired construction](R2119-paired-twists-for-arbitrary-real-and-imaginary-quadratic-fields-with-one-dyadic-place.md) and for all these original detections.

## 1. The trace and its exact divisor of values

Take a CM elliptic curve with multiplication by $\mathcal O_K$, binary line killed by $\mathfrak l$, and any nonsplit normalizer marking at $p$. Denote this point by $x$, put $H=K(x)$ and $G=\operatorname{Gal}(H/K)$, and form
$$
        U=\sum_{s\in G}x^s,\qquad V_K=U-\iota U
$$
where $\iota$ is complex conjugation. The horizontal line is carried by CM transport to the same labeled prime. As in [the real unit construction](R2119-a-shared-fundamental-eisenstein-factor-for-the-original-binary-detection-and-every-real-quadratic-unit.md), the source lattices run through the $h$ ideal classes, each with the same multiplicity $e$ prime to $p$. There are $eh$ summands. The conjugate orbit uses the opposite label. This gives the asserted integral divisor and its anti-invariance.

At a fixed embedding at two all these curves have good reduction after finite extension. The two idempotents of $\mathcal O_K\otimes\mathbf Z_2$ decompose the two-divisible group into height-one groups, one connected and one étale. Indeed each has generic Tate rank one, and their dimensions sum to one. The action on the tangent space selects the connected factor. It is the same for every member of $U$ by the common CM type over $K$, and the opposite for the conjugate label after identifying the endomorphisms by their action on differentials. Equivalently one may keep the label fixed and conjugate the CM type.

Write $u_2=2^{12}\Delta(2\tau)/\Delta(\tau)$ on the binary modular curve. The identity of §5 of [the cubic unit computation](R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md) gives $t=-16/u_2$. For a binary isogeny $\phi$ at good reduction let $\phi^*\eta'=a\eta$ on minimal differentials. The discriminant ratio with pullback-normalized differentials has $v_2(u_2)=12v_2(a)$, normalizing $v_2(2)=1$. Indeed the target differential is divided by $a$, and both minimal discriminants are units. The étale isogeny has unit derivative, and its dual has derivative of valuation one. Thus $v_2(t)$ takes the two values $4,-8$ on the two labels, with a constant choice on each orbit. Away from two the same differential comparison gives valuation zero. Consequently
$$
             \operatorname{div}_K(t(V_K))
                  =\pm12eh\,(\mathfrak l-\bar{\mathfrak l}).           \tag{2}
$$

The class of $\mathfrak l-\bar{\mathfrak l}$ has order $d/\gcd(2,d)$. If $p\nmid h$, (2) already detects the value. If $p\mid h$, the divisor divided by $p$ is principal exactly when $d/\gcd(2,d)$ divides $12eh/p$, equivalently when $p\mid h_S$. In that case a generator raised to $p$ differs from the value by an ordinary unit, which is itself a $p$-th power since $K$ is imaginary quadratic. This proves the exact criterion. It uses both the valuation and the ideal class of its putative root.

## 2. The simple quotient and the trivial CM character

The nontrivial quadratic type has no Eisenstein-primary torsion on any Hecke quotient by §3 of the real unit construction. The argument there needs only unramifiedness at $p$ for the disjointness used in the Frobenius test. Apply [the two-detection theorem](R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md) to obtain $f$, using the same detection twice if no original point is prescribed. In the non-Wieferich case uniqueness follows from [the fundamental system theorem](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md) with $r=2$. The nonzero quadratic point attains the bound one over $K$ of the split Steinberg theorem since $p\nmid h_S$. Its §5 gives the stated primary vanishing.

For the full arithmetic and analytic assertions use §§2–3 of [the CM character argument](R2119-exact-analytic-and-arithmetic-ranks-on-both-sides-of-a-binary-genus-character.md), with the **trivial** character of $G$. We detail the change regarding the degree. Let $\xi$ be the rational normalized Hodge divisor class of degree one and $u:J_Y\to A_f$ the chosen Hecke projection. In rational Mordell–Weil space put
$$
                  Z=u(U-|G|\xi)\in A_f(K)\otimes\mathbf Q .
$$
Then $(1-\iota)Z=u(V_K)\ne0$. In particular the normalized toric average $Z/|G|$ is nonzero. For Nekovář's normalization any rational fixed degree correction still gives the very same conjugation difference after multiplying by the degree used. Thus the character sum in his theorem is also nontorsion. The trivial character is permitted in [Nekovář, (3.1.6) and Theorem 3.2](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf#page=19). The no-CM condition and the local vector arguments are unchanged. One gets rank one over $M$ in the $G$-invariants and finiteness of the invariant Tate–Shafarevich subgroup over $H$. The anti-invariant point accounts for this rank. Restriction from both rational twists and finite descent give the two finiteness assertions.

The same nonzero normalized average, paired with its polarized dual, now gives a simple zero of $L(f^\sigma_K,s)$ for every $\sigma$ by the general Gross–Zagier formula as in that argument. The factorization is
$$
             L(f^\sigma_K,s)=L(f^\sigma,s)L(f^\sigma\otimes\chi_K,s).
$$
The sign of the first factor is $+1$ by §4 there, so its order is even. The sum of the orders is one, proving (1).
