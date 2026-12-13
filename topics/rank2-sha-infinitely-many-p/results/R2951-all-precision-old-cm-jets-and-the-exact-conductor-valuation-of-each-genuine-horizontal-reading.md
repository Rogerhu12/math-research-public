# R2951 — All-precision old CM jets and the exact conductor valuation of each genuine horizontal reading

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-precision-old-cm-jets-and-the-exact-conductor-valuation-of-each-genuine-horizontal-reading.md)。以下保留全部证明正文。

# All-precision old CM jets and the exact conductor valuation of each genuine horizontal reading

Let $q>3$ be good and split in $K=\mathbf Q(\sqrt{-3})$. Use the CM period test of [the rational line theorem](../notes/2026-12-13-a-rational-integer-line-for-the-true-cm-readings-with-one-uniform-denominator-at-all-old-primes.md) and its canonical horizontal orientation $\mathfrak q$. For each nontrivial angular character $\eta$ of order dividing the prime-to-six part of $q-1$, denote by $Z(\eta)$ the linear, fixed-period reading of $\theta(\Omega\eta)$ with the fixed toric character $\mu_B$, at the canonical prime-square subgroups. One may use the same nonzero old test for all these primitive characters. Unlike the signed differences in the rational line theorem, an individual $\theta(\Omega\eta)$ is defined regardless of whether $\Omega(\mathfrak q)$ is scalar. The old test, including its conjugation sign, used no division by an Artin root difference in its construction.

For the retained conductors of [the simultaneous two-curve conductor theorem](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md), the canonical valuation is
$$
        v_{\mathfrak q} Z(\eta)
              =\frac{h_A(\eta)+h_C(\eta^{-1})}{2}.                        \tag{1}
$$
The labeling uses the orientation in which the moving central factor on $A$ is $L_K(\psi_A\eta,1)$. The $h$ are the individual lengths of the actual ramified-conductor primary groups of the two augmentation varieties in the linked theorem. The opposite horizontal reading has valuation one less at this place. In particular more than one half of the individual canonical CM readings are units, with the quantitative excess below. At every prescribed conductor-adic precision these statements can be read using only ordinary CM derivatives on a fixed old modular curve.

## Linear and quadratic comparisons at the conductor

All Fourier coefficients of $\theta(\Omega\eta)$ are real under the chosen complex embedding, by pairing conjugate ideals. They are algebraic integers; at $q$ the character values belong to $\mathbf Q_q$ since $|\eta|\mid q-1$ and $q$ splits in $K$. The proof of the rational line theorem compares a CM reading with its conjugate by transport of the *old* test and the local Fricke involution. Its same computation applies to this individual form with its coefficients also conjugated: they are real, both ramified local characters are reciprocal, and the local Fricke sign is $+1$. For $(\pi)=\mathfrak q$ it gives
$$
              \overline{Z(\eta)}
                   =s u_q^{-1}(\bar\pi/\pi) Z(\eta),                    \tag{2}
$$
where $s$ is the old sign and $u_q$ is a finite old unit. This is an equality of algebraic values, after the fixed CM period normalization. It also follows from the quotient differential for $[\pi^2]$ and the old torus-unit change $\pi/\bar\pi$. Normalizing $v_{\mathfrak q}(q)=1$ therefore gives $v_{\mathfrak q}\overline{Z(\eta)}=v_{\mathfrak q}Z(\eta)-1$.

For completeness the absolute square of the scalar reading has a fixed normalization. The inducing character is $\Omega\eta$ and the toric character is $\mu_B$, so automorphic induction gives central factors $L_K(\psi_A\eta,1)$ and $L_K(\psi_C\eta^{-1},1)$. At the split primitive conductor the normalized weight-one newvector has diagonal Whittaker values one at valuation zero and zero at all other valuations. Its toric Mellin integral against the unramified diagonal character of $\mu_B$ is one. Both central factors have trivial local $L$-factor here. The Petersson–Waldspurger normalization cancellation in [the one-sided period identity](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md) leaves local factor one, since $L_q(1,\chi_K)=\zeta_q(1)$. The algebra and all old factors are the same fixed ones; at every bad old finite place the moving unramified anticyclotomic character is trivial. This gives
$$
           Z(\eta)\overline{Z(\eta)}
               =c\,\mathcal L_A(\eta)\mathcal L_C(\eta^{-1})                \tag{3}
$$
with a fixed nonzero scalar. Its algebraicity follows from any nonzero retained primitive specialization and the algebraic CM normalization of all three values. In particular it is a unit away from fixed places. Combining (2), (3), and the exact valuation $h_A(\eta)+h_C(\eta^{-1})-1$ in the simultaneous conductor theorem proves (1). The opposite marking is related to the conjugate by the fixed old sign.

More precisely fix $2/3<\beta<0.6759$. For $\gg_\beta X/\log X$ retained $q\asymp_\beta X$ let $p=P^+(q-1)>X^\beta$ and restrict to the $p-1$ primitive characters of this order. At least a proportion
$$
                  \frac12+\frac{\log\log q-O_\beta(1)}{2\log q}
$$
have canonical unit value. At least a proportion $(\log\log q-O_\beta(1))/\log q$ have unit value at both $\eta$ and $\eta^{-1}$. This is the simultaneous empty-component count of the linked two-curve theorem. Two such units can still agree modulo $q$, leaving their odd difference zero.

## The same fixed old curve at every prescribed precision

Use the exponent $r$, $s=\min(r,q-1-r)$ and $l=q-1-2s$ of [the old Hasse-pole formula](../notes/2026-12-13-exact-hasse-poles-of-the-genuine-angular-weight-one-forms-on-one-fixed-old-modular-curve.md). Work on the $q$-adic ordinary formal modular curve of fixed old level, inserting the canonical subgroup of order $q^2$ when evaluating the scalar form. Let $\partial$ be the integral ordinary unit-root derivative of weight increment two. Its Tate expansion is $Q\,d/dQ$. Let $E_{q-1}$ be the normalized Eisenstein lift of the Hasse invariant; it has expansion $1$ modulo $q$ and is a unit on the ordinary formal locus. For every $a\ge1$ put $v=q^{a-1}$, $s_a=vs$ and $l_a=vl$. Then the canonical form satisfies
$$
    \theta(\Omega\eta)^{\rm can}\equiv
     E_{q-1}^{-v}
        \begin{cases}
          \partial^{s_a}G_{l_a}^{-},&r=s,\\
          \partial^{s_a}G_{l_a}^{+},&r=q-1-s
        \end{cases}
                         \pmod {q^a}.                                      \tag{4}
$$
Both sides have weight one: before division the total old weight is $1+v(q-1)$. The $G^\pm$ are the old holomorphic CM series in the Hasse-pole formula. Katz's unit-root splitting and Kodaira–Spencer construction gives the integral ordinary derivative; one can equivalently use the Igusa trivialization, where the derivative has the indicated Tate expansion. See Katz, [*p-adic interpolation of real analytic Eisenstein series*](https://web.math.princeton.edu/~nmk/old/padicinterp.pdf), for the ordinary differential operator and comparison at ordinary CM points.

To verify (4) on an ideal with generator $x$ prime to $q$, write each of the Lie-embedded units $x,\bar x$ as its Teichmüller part times its principal unit. Raising each principal unit to $q^{a-1}$ kills it modulo $q^a$, and this power preserves the Teichmüller part. Thus $x^{rv}\bar x^{(q-1-r)v}$ is congruent to the value of the angular character. For an ideal meeting a prime over $q$ this product is zero modulo $q^a$, since both positive exponents are at least $v\ge a$. Rewriting it using $N(x)^{s_a}$ gives exactly the numerator in (4) on Tate expansions. The expansion of $E_{q-1}^{v}$ is one modulo $q^a$. Integral ordinary expansion on the connected old component gives the congruence of sections: reduction modulo $q$ detects a zero section there, and dividing successively by $q$ proves the assertion at each depth. The old-field coefficients and differentials may be localized away from their fixed denominators.

At each fixed old CM curve in the test the unit-root splitting is the splitting by the two CM actions, since the ordinary CM type chooses its two distinct integral eigenspaces. Thus (4) is an algebraic CM derivative formula on these same old curves at every precision. Taking their actual fixed toric sum computes $Z(\eta)$ modulo $q^a$. On the retained conductors the truncated valuation of that sum is exactly $\min(a,(h_A(\eta)+h_C(\eta^{-1}))/2)$ by (1). This uses single character readings on the true fixed CM packet. Passing from those readings to the odd combination specifying the original study-prime first derivative still requires control of cancellation.
