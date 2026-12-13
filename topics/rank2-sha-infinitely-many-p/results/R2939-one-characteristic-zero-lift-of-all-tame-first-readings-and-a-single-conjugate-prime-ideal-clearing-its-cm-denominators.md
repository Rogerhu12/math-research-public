# R2939 — One characteristic-zero lift of all tame first readings and a single conjugate prime ideal clearing its CM denominators

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-characteristic-zero-lift-of-all-tame-first-readings-and-a-single-conjugate-prime-ideal-clearing-its-cm-denominators.md)。以下保留全部证明正文。

# One characteristic-zero lift of all tame first readings and a single conjugate prime ideal clearing its CM denominators

Retain the old data, the split prime $q$ with nonscalar Artin Frobenius, and the orientation of [the scalar weight-one reading](../notes/2026-12-13-a-primitive-weight-one-form-with-trivial-diamonds-gives-the-native-cm-derivative-on-canonical-horizontal-subgroups.md). Let $M$ be the largest divisor of $q-1$ prime to $6$, and choose a generator in its cyclic quotient of $\mathbf F_q^\times$. Make compatible choices on all quotient orders. A single characteristic-zero cusp form with integer Fourier coefficients then gives the scalar readings $j_q$ for every $p^b\mid M$. In exact level $q^2$ at $q$ it has local Fricke eigenvalue $+1$. Its values on the fixed old CM test curves, with their canonical horizontal prime-square subgroups, belong to the fixed old field. Outside fixed old places, their only possible poles are bounded by the inverse of **one** prime ideal above $q$.

In particular the corresponding fixed old CM sum, multiplied by a generator of that one ideal, is an $S$-integer in the same fixed number field for all $q$, where $S$ lies over a fixed finite set of rational primes. The clearing element has complex absolute value $\sqrt q$. This concerns actual characteristic-zero values and allows their reductions at the distinct study primes dividing the same $M$.

## Construction and Atkin–Lehner action

Write $t(\mathfrak a)=d(\mathfrak a)/d(\bar{\mathfrak a})$ for the full angular class in the quotient of order $M$. For $\epsilon$ as in the scalar reading and any odd integer-valued function $w$ on the quotient, set
$$
                 f_w=\sum_{(\mathfrak a,q)=1}
                      \epsilon(\mathfrak a) w(t(\mathfrak a)) Q^{N\mathfrak a}.
                                                                            \tag{1}
$$
Omit ideals meeting the old conductor. For the simultaneous lift use the representative of the logarithm in $[-(M-1)/2,(M-1)/2]$. Its reduction modulo $p^b$ is precisely the log used at that depth. The Fourier formula for the scalar reading proves the asserted simultaneous congruences; the expansion principle gives equality of the good-reduction sections as well.

Indeed expand $w(t)=\sum_\eta c_\eta\eta(t)$ by finite Fourier inversion in characteristic zero. Its constant term in this character expansion is zero, and $c_{\eta^{-1}}=-c_\eta=\bar c_\eta$. The two summands in the definition of $\epsilon$ give $\theta(\Omega\eta)$ and $\theta(\Omega^{-1}\eta)=\theta(\Omega\eta^{-1})$, respectively, by conjugation of ideals. Thus
$$
                     f_w=\frac{2}{\beta-\alpha}
                              \sum_{\eta\ne1} c_\eta\,\theta(\Omega\eta).  \tag{2}
$$
Every coefficient multiplying a theta newform in (2) is real. Each nontrivial $\eta$ is ramified on both split unit factors at $q$ and has conductor exponent one on each. Hence these are genuine local newvectors of conductor exponent two, with the omitted Euler coefficients already zero. Their central character is the fixed $\chi_K$, unramified and trivial locally at split $q$. Formula (1) gives integrality of the Fourier coefficients directly, irrespective of the denominators in the finite Fourier inversion.

At $q$ the principal-series characters are $\xi,\xi^{-1}$ since the central character is locally trivial. Their tame unit parts have odd order, so $\xi(-1)=1$. For an additive character of conductor zero the local epsilon factor at $1/2$ equals $\varepsilon(\xi)\varepsilon(\xi^{-1})=\xi(-1)=1$. This follows also by multiplying the two primitive Gauss sums, with the unramified uniformizer phases cancelling. The normalized local Fricke operator on the new line is this epsilon factor. Thus its eigenvalue on every term of (2) and on $f_w$ is $+1$. This uses the local operator, acting as the identity at the old places; in a classical presentation the corresponding old level transport is included. See Ralf Schmidt, *Some remarks on local newforms for GL(2)*, Section 3. [Local newforms and epsilon factors](https://math.ou.edu/~rschmidt/papers/gl2.pdf)

## A bound at the two primes over the new conductor

Fix the old CM field containing $K$, the curves with their old markings and differentials, and all the old test data. Discard finitely many old primes so that all the differentials are integral generators, the curves have good reduction, and the local CM order at $q$ is maximal. The subgroup of order $q^2$ on either chosen eigenline is stable over this fixed field. The Fourier coefficients of $f_w$ are rational, there is no diamond at $q$, and any field needed for the old marking and its cusp convention is fixed. Thus the algebraic evaluations lie in the old field. At all places away from $q$ and the fixed old primes, integral Fourier expansion at the good level gives integral evaluation.

Work at an old-field place over $q$. The reductions are ordinary since $q$ splits in $K$. The horizontal subgroup is either connected or étale according to the embedding of $K$ at that place. At a place where it is connected it is the canonical subgroup of order $q^2$. On the ordinary formal modular curve of fixed prime-to-$q$ level the canonical multiplicative subgroup of order $q^2$ gives a section of the square-level curve. At the Tate cusp this is the subgroup $\mu_{q^2}$, so the expansion of $f_w$ there is the integral expansion (1). It follows that the pullback is integral at ordinary points. One way to check the integrality implication is to clear a power of $q$ first and restrict to a connected fine old component. Its ordinary special fiber is geometrically integral after fixing the determinant. The reduction of a minimal denominator cannot vanish on the whole component. An identically zero cusp expansion forces its vanishing there by injectivity into the completed local ring at the cusp. This proves the implication. On other determinant components of the auxiliary fine level the old diamond factors for the original newform are units; alternatively keep the geometrically connected old $\Gamma_1$ curve. Fixed prime-to-$q$ old isogenies preserve ordinary reduction and the property of being a generator of the differential line.

Suppose instead the horizontal subgroup $C$ is étale. The quotient map $\phi:E\longrightarrow E/C$ carries prime-to-$q$ old levels to prime-to-$q$ old levels, and its dual subgroup $C^\vee=\ker\hat\phi$ is connected on the target. Let $\phi^*\omega'=\omega$. The étale differential is an isomorphism of integral lines, so $\omega'$ is again a generator. In weight one the normalized Fricke operation at $q^2$ evaluates the quotient with this differential and multiplies by $q^{-1}$. This is the determinant normalization $(q^2)^{-1/2}$; on composing the two quotient operations multiplication by $q^2$ on the differential cancels its two factors. Any change of representative for the old marking in the local Fricke convention is an invertible prime-to-$q$ old level change. The $+1$ eigenvalue and the connected case therefore give
$$
                    q f_w(E,C,\omega)\quad\text{integral at this place}.  \tag{3}
$$

All the packet curves have the same oriented CM type. For the subgroup $E[\mathfrak q^2]$ the connected places are those above $\mathfrak q$ in the Lie embedding, and the étale places lie over $\bar{\mathfrak q}$. Indeed a local generator of $\mathfrak q$ has positive Lie valuation at the first place and is a unit at the other. This description works for nonmaximal old CM orders by localizing at $q$. Reverse both ideals in the dual-level convention. The class number of $K$ is one. Choose $\delta_q$ generating the prime ideal under the étale places. It has exactly the valuation of $q$ at those places and is a unit at the connected places. Consequently, for each fixed old test curve and for the old CM sum $Z_q(w)=\mathcal P_0(f_w)$,
$$
                  \delta_q f_w(E,C,\omega)\in\mathcal O_{H,S},\qquad
                  \delta_q Z_q(w)\in\mathcal O_{H,S},\qquad
                  |\delta_q|_{\mathbf C}=\sqrt q.                          \tag{4}
$$
Here $H$ is a fixed common old field and the fixed old coefficients were allowed in $S$. No assertion of a pole of exact order one is needed.

Combining (4) with the scalar reading, the one $S$-integer $\delta_q Z_q(w)$ for the centered representative satisfies
$$
      (\beta-\alpha)\delta_q Z_q(w)\equiv \delta_q e_C(q)h_{q,p^b}
                         \pmod {p^b}
                \qquad (p^b\mid M,\ p\text{ away from old exceptions}).    \tag{5}
$$
The chosen generators are compatible. The factor $e_C(q)$ is the oriented Euler half factor of the scalar reading. The choice of lift can change the actual $S$-integer, while (5) fixes its residue. The possible class-size consequences still depend on the size and nonvanishing of these characteristic-zero integers.
