# A uniform physical rank bound at true poles for moving fields and every large principal order

**Theorem (proved).** Let a non-CM actual exceptional pair have nonintegral $J$, $p>37$ and imaginary Cartan field $K$ of absolute discriminant $D$, with two nonsplit and $D\ne3$. Take a rotation character $\psi$ of order at least $(p+1)/6$. Use one of the following markings.

* Binary sign $\theta=\delta|_{G_K}\psi$ and level $4p^2$. Require $\theta$ unramified at a ramified two, or nontrivial tame cubic on units at an inert two.
* Binary line $\theta=\beta\psi$ and level $2p^2$, with the binary $S_3$ field having quadratic subfield $K$, $\beta$ a cubic direction over $K$, two inert and $\theta$ unramified at two.

For $\ell=2$ use only the first marking with two ramified. For $\ell=3$ allow either. Require every unit character of $\theta$ away from $2p$ to have order dividing $\ell$. Write $c$ for the prime-to-$2p$ part of the order conductor. Choose any exact divisor $Q\mid c$ (so $(Q,c/Q)=1$) containing the entire $\ell$-part of $c$. Set
$$
           X=2DQ,\qquad Z=2^{\omega(p-1)+\omega(p+1)}\tau(p+1).
$$
There is an absolute $C$ such that for **each** principal character $\alpha$ at $p$ of order
$$
                                m>X^C Z                              \tag{1}
$$
and any joint reduction at $\ell$, at least $p/X^C$ of its complex lines at the specified marking fail the following test at one or more primes of $c/Q$:
$$
  \bar a_q\ne 0\quad(q\text{ inert}),\qquad
  \bar a_q\notin\{z+z^{-1}:z^{p+1}=1\}\quad(q\text{ split}).          \tag{2}
$$
There is no restriction on $p$ modulo four or three. In particular the result allows both $D$ and $Q$ to grow by fixed small powers of $p$ at any principal order $\ge p^\epsilon$, $\epsilon>0$ fixed. For $\ell=3$ all lines here have irreducible residual representation if $\bar\alpha(2)^2\ne1$. For $\ell=2$, $p\equiv3\bmod4$ and $m$ odd, at most one line is reducible under (1) of [the binary sum theorem](R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module.md).

## 1. A list of actual characters and the true-pole loss

Write $N=p+1$, $\theta=\chi\theta_\ell$ with $\chi$ prime to $\ell$. In both cases $\operatorname{ord}\chi=d\mid N$. This includes the binary line case at $p\equiv1\bmod3$, where the additional cubic character is entirely in $\theta_\ell$. Use
$$
        B=4\ (\ell=2),\qquad B=3\ (\ell=3),\qquad
        \nu=\theta_\ell^B,\quad H=\operatorname{ord}\nu,\quad
        d_1=\operatorname{ord}\chi^2 .
$$
The ring character $\Theta=\chi^2\nu$ has conductor dividing $p$. Indeed the phases at two are also killed, and an unramified value at a ramified two on the uniformizer has order at most two, hence disappears from $\Theta$. At $p$ the original projective inertia index is at most three and multiplication by the low marking loses a factor at most three. Thus the local angular kernel of $\Theta$ has bounded order, say $\le 1000$. These local and ring character assertions follow from [the binary dyadic comparison](R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field.md) and [the binary line comparison](R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md). Also $d_1H\le N$, since $\nu$ has order dividing the $\ell$-part of $N$ even for the additional cubic marking.

Use the list
$$
              \chi^{1+2u}\theta_\ell\nu^j,\qquad
               u\bmod d_1,\quad j\bmod H .                           \tag{3}
$$
They are actual powers by the Chinese remainder theorem: take exponents $1+2u\bmod d$ and $1+Bj$ on the $\ell$-part, odd and congruent to one modulo $\ell$ when needed. If the $\ell$-part is trivial impose that last congruence separately. This retains the binary factor, the low marking, and all primitive conductor exponents away from $p$. The rotation order $d'$ is at least $N/(6a)$ where $a=(1+2u,d)$, since away from $\ell$ the odd factor from the binary line is absent and any discrepancy from the binary sign is at two, where the exponent is odd. When $\ell=2$ the fixed odd exponent preserves the full two-part of the rotation.

For $a<m/(24\cdot2^{\omega(p-1)+\omega(N)})$ every genuine toric column of (3) is zero in the principal space. Indeed any nonzero system gives joint vanishing by the [Hurwitz comparison](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md) or its binary line version above. A single such joint pair would contradict the actual pole by the argument of [the single-label theorem, §1](R2119-linear-irreducible-singular-support-on-a-single-odd-principal-type-at-a-true-pole.md): the exact-order first coefficient loss is at most $12(p-1)a\,2^{\omega(p-1)+\omega(N)}/m<p$. Even $m$ is permitted since $(m,d')\le2$ gives cyclotomic disjointness. For the binary line, one need not prescribe the binary orientation when conjugating to the detected pair: either nontrivial weight is a unit at the pole, as in §§2–3 of the binary line comparison. More explicitly one may take the rational sum of the joint spectral projectors of the successful pair and all its conjugates, using the cyclic marking coordinates there or those of [the sign shift proof](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md). Clearing denominators suffices for the torsion and finite-place logarithm identity. No size bound on this projector is required here. Condition (1) ensures the retained angular orders are large and $D<p^2$.

Over $u\bmod d_1$, the number of times a divisor $a\mid d$ divides $1+2u$ is zero for even $a$ and $d_1/a$ for odd $a$. Thus the cost of all omitted left positions, including the indicator multiplicity $H$, is
$$
                                O(pZ/m).                             \tag{4}
$$

## 2. Integral reduction and the retained order

Use the two dual image lattices of full unit sums in the Hurwitz order. For $\ell=2$ divide the invariant dot product by four, for $\ell=3$ divide it by three. The argument of [the image-lattice proof, §1](R2119-quadratic-conductor-multiplicity-without-a-congruence-condition-on-the-inert-prime.md) applies to both, with coefficient $12/4$ or $12/3$ respectively. At three it works also for the trivial dyadic residue character at the binary line. The only possible extra base unit divisor is two in the Gaussian case. At $\ell=3$ this is invertible. At $\ell=2$ with $p\equiv3\bmod4$ use instead the full integral invariant lattice and the orbit construction of [the quadratic conductor proof, §2](R2119-a-quadratic-conductor-obstruction-in-characteristic-two-at-every-inert-level-three-modulo-four.md); when $p\equiv1\bmod4$ the Gaussian field cannot occur. In particular fixed directions cause no problem even when $\ell\mid p-1$.

Invert the $H$ lifts in (3) before reduction. Each summand is multiplied by a zero-one indicator on the full $\nu$ label. The remaining $\ell$-power phases disappear after reduction. For the inert two and the sign marking at $\ell=3$, compute the matched dyadic unit fibre first, discarding the common nonzero characteristic-zero scalar, as in [the full class proof, §2](R2119-the-irreducible-singular-support-alternative-over-every-fixed-nonsplit-dyadic-cartan-field.md); the type projector itself stays fixed on every column. In the image lattice one changes phases **before** applying this fixed full unit sum. If the removed character was nontrivial on units at two, the unramified auxiliary angular calculation for the order recursion is made with the same dyadic residue factors on the representatives. They reduce to one, so representative changes by quadratic units at two disappear. Equivalently one may keep the full marked recursion at two with the original matched phases and change only the individual reduced terms. The dyadic place is disjoint from all the odd Hecke steps.

At a prime of $c/Q$ the order exponent is one. Indeed $q\ne\ell$ and a character of order $\ell$ on units is trivial on principal units; at a ramified prime the residue units are rational, excluding that case. Thus on the primary components passing (2) one inverts exactly the factors of [the angular fibre proof, §2](R2119-retaining-three-power-angular-fibres-at-the-entire-actual-conductor.md). The split translations are by the values of the full $\nu$ label with scalar powers of $\bar\chi^{1+2u}$, the shifts are unipotent, and at inert primes one inverts $T_q$. Hence the reduced columns at base conductor $Q$ are zero on those components for all retained positions. Pair with unrestricted formal dual columns at the maximal base order with any spherical insertion. The rank is at most the number of failing lines plus (4) on restoring the omitted positions. This uses lifting of simultaneous Hecke idempotents as in the quadratic conductor proof; it charges the entire failing dimension just once.

## 3. The physical lower bound

Fourier inversion on $u\bmod d_1$ now leaves the full labels for $\Theta=\chi^2\nu$, with a start phase given by $\chi$ and its inverse on the two sides. The character $\chi$ itself is unramified away from $p$. At every $q^a\Vert Q$, the base conductor step is a monic polynomial of degree $a$ in $T_q$, with lower coefficients given by sums of translations in these full labels with start phases. This follows at depth one by subtracting the horizontal actions and thereafter by subtracting the upward sum, of multiplicity the original downward degree at the first return and $q$ subsequently. It is the marked recurrence of §2 of the full class proof, valid also at a ramified odd prime. The units of the orders including $p$ are only signs. After expanding products with the Hecke relation $T_qT_{q^j}=T_{q^{j+1}}+qT_{q^{j-1}}$ there is a single leading list and at most $Q^3$ lower lists: at each prime one may bound the count through depth $a$ by $5^a$ by the recurrence, grouping repeated scalar multiples. All shifts are translations after the odd-to-$\ell$ Fourier inversion.

Use $T_n$ supplied by [the uniform separation theorem](R2119-one-forbidden-split-prime-per-ideal-class-uniform-separation-for-moving-cartan-fields.md). The leading norm is $nQ$, with exactly the class transports, radial weight and opposite start phases of that theorem. The lower lists have norms $nQ'$ with $Q'\mid Q$, $Q'<Q$. Consequently the rank is at least $p/X^{C_1}$ with absolute $C_1$. On taking $C$ sufficiently large, (4) costs less than half this and the remaining rank is at least $p/X^C$. This proves (1)–(2).

For the reducibility statements at two use the cited binary sum result. At three the argument of [the inversion theorem, §1](R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md) applies to the reduced principal characters even if their order drops. A reducible semisimplification has characters $\bar\alpha^{\pm1}$ times powers of the mod-three cyclotomic character, since dyadic inertia has trivial eigencharacters after reduction. The trace of a Frobenius lift at two is zero modulo three in the Steinberg and the tame cubic cases. Thus reducibility forces $\bar\alpha(2)^2=1$, proving the last assertion.
