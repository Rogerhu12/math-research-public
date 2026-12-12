# Linear irreducible singular support on a single odd principal type at a true pole

**Theorem (proved).** Use the actual hypotheses of [the characteristic-two conductor theorem](R2119-a-quadratic-conductor-obstruction-in-characteristic-two-at-every-inert-level-three-modulo-four.md), including a fixed imaginary Cartan field $K$ ramified at two, $p\equiv3\bmod4$ and $\theta=\delta|_{G_K}\psi$ unramified at two with quadratic or trivial unit characters away from $2p$. Assume $J$ is nonintegral. Fix $\epsilon>0$. For every sufficiently large $p$ and **each** odd-order principal character $\alpha$ modulo $p$ of order $m\ge p^\epsilon$, at any chosen joint reduction at two the conductor primes away from $2p$ must fail test (1) there on at least
$$
                                  c_K p
$$
different complex lines of that principal type. The constant can be taken independent of $\epsilon$ after increasing the threshold. If $\chi=\bar\alpha^2$ satisfies
$$
                 \chi(2)\ne1,\qquad b(\chi)b(\chi^{-1})\ne0
$$
in the notation of [the binary sum theorem](R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module.md), at least $c_Kp-1$ of these lines have **irreducible** residual representation. No congruence class of the conductor primes modulo $p$ is exempted. The test is at the indicated principal type itself, even when its index is large.

## 1. Retain almost all positions at a single radial index

Put $N=p+1$, $\theta=\theta_{\rm odd}\theta_2$ and
$$
                d=\operatorname{ord}\theta_{\rm odd},\qquad
                \nu=\theta_2^4,\qquad H=\operatorname{ord}\nu .
$$
These are global orders as in §1 of the conductor theorem. Use the entire collection
$$
          \theta_{\rm odd}^{\,u}\theta_2\nu^j,\qquad
                           u\bmod d,\quad j\bmod H .                \tag{1}
$$
First restrict to $(u,d)\le p^{\epsilon/2}$. Each product is an odd power of $\theta$ by the Chinese remainder theorem; if the two-part has order less than four take the exponent one modulo four. In particular it retains the binary sign, the same quadratic local phases away from $2p$ and a rotation of order $d'\ge N/(6(u,d))$. This uses the fact that the odd part of the rotation has exactly order $d$ and its two-primary order is unchanged by an odd power.

At such an angle there can be **no** genuine good system of the specified principal type. In fact the single-orbit argument of [the class-number test, §1](R2119-a-class-number-test-for-every-detectable-rotation-order.md) uses the primitive principal orbit of order $m$ equally well for the integrality step. A single good pair and its conjugates give the required simultaneous support in the orbit construction of [the rational shift proof, §§1–3](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md): the fields of $m$th and $d'$th roots are disjoint since $m$ is odd. For the finite-pole contradiction no norm bound at infinity is needed. At the one physical cusp the exact-order loss of [the primitive frequency lemma](R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction.md) is
$$
             2\frac{p-1}{m}\frac{p+1}{d'}\,
                       2^{\omega(m)+\omega(d')}
                     \ll p^{1-\epsilon/2+o(1)}<p .
$$
A true pole is away from $2p$, and its residual characteristic is prime to these orders for large $p$ by the actual Tate prime bound. Thus a surviving first coefficient at the pole contradicts the zero logarithm as in the cited proof. This also explains why the principal index need not be subpolynomial here.

Apply the pre-reduction Fourier inversion in $j$ and the conductor lowering of §2 of the characteristic-two conductor theorem. Primitivity of $u$ was not used there, only the fixed conductor, the family of lifts and the actual support statement, all valid at these retained positions. Indeed all these powers have large angular order at $p$ by the local index bound. On pairing the initial columns with the dual columns, for any fixed spherical insertion prime to $2p$, the reduced rank is at most the number of failing lines for $\alpha$. There is no common-system term. The number of omitted angular and indicator pairs on either side is at most
$$
      H\sum_{\substack{a\mid d\\a>p^{\epsilon/2}}}d/a
                       \le N\tau(d)p^{-\epsilon/2}=o(p).             \tag{2}
$$

## 2. The physical matrix including normalizers

Temporarily restore all omitted positions in the **initial** matrix by the formal maximal-order columns with the same odd powers and two-primary indicators. This requires no actual support claim for the restored positions. Invert the Fourier matrices of order $d$ on the angular coordinates in characteristic two; keep the $H$ indicator coordinates unchanged. Both sides are now indexed by full labels for
$$
                        \Theta=\theta_{\rm odd}\nu .
$$
The local angular kernel has bounded size, at most $144$. The integral constructions in §1 of [the characteristic-two graph lemma](R2119-the-two-ramified-ideal-contributions-in-characteristic-two.md) apply also with these indicator functions for the entire label. In particular the label of the prime above two is trivial. One can compute each entry by summing over the directions giving the specified two labels, with the single radial weight $\bar\alpha(r_g(x))$ or its inverse.

Choose the successful fixed index of that lemma with compression step one. Its shift proof compares **both angular labels alone**, before testing any radial value. It gives $\gg_K p$ inputs of the selected graph where every competitor is one of the exact identities. This is still true with the normalizers included: the finite list of normalizer graphs cannot give a projective identity with the selected off-normalizer after translations on either side. Each shift pair then costs at most two inputs, with boundedly many shifts because the local kernel is bounded. Outside these exceptions no normalizer term is present at the selected entries even before reduction. This avoids making any separate reduced formula with a unit denominator for a normalizer orbit in the Gaussian case.

All identity terms have the **same** normalized norm ratio, so the sum at such an entry is $-3$ times a nonzero radial weight, after the exact cancellation of the base unit orbits proved there. Forgetting the radial coordinate cannot cancel it. The number of inputs per left label is bounded, hence there are $\gg_K p$ nonzero rows. The number of possible left labels per right label is bounded by the number of graphs times the kernel size since each graph is bijective. A column basis covers all nonzero rows, proving rank $\gg_K p$. Removing the rows and columns of (2) after returning to Fourier coordinates preserves a linear lower bound.

This proves the first assertion by §1. Under the binary sum condition the entire reducible primary dimension is one by the binary sum theorem. Subtracting that dimension proves the irreducible assertion.
