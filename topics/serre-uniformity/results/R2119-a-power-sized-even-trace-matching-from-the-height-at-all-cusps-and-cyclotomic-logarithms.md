# A power-sized even-trace matching from the height at all cusps and cyclotomic logarithms

**Proved.** Keep the actual point and notation of [the even-trace matching theorem](R2119-forcing-logarithmically-many-distinct-even-trace-decompositions-of-the-original-fourfolds.md). Fix $0<\kappa\le1$ and $\delta>\kappa/2$. For $p$ sufficiently large in terms of these constants, suppose that the absolute logarithmic height satisfies
$$
                              h(J)\ge p^{2+\delta}.
$$
Then the matching of rational primes, CM order discriminants and rational fourfold polarizations there has size $\gg_{\delta,\kappa}p^\kappa$. This works for **any** subfamily of $\asymp p^\kappa$ distinct fourfold classes, giving a positive proportion of its size (with constants also depending on the comparison constants). In particular if $\delta>1/2$ one obtains a linear-sized matching on the full family. The logarithm of the radical of the distinct potentially good primes obtained here is $\gg_{\delta,\kappa}p^\kappa\log p$. An integral $J$ is allowed.

The main estimate is that a multiplicative relation between the values of certain equal-weight sections, with integer vector $b\ne0$ of sum zero, forces
$$
                      h(J)\ll p^2\log(2p)\,\|b\|_2.                \tag{1}
$$
The two-norm in this estimate is important. We use only the characteristic-zero graph pullbacks and their integral cusp expansions for the height calculation.

## 1. The sections

For each fourfold class choose one of its two adjacent norm-minus-one surface slopes $\alpha$. These give distinct geometric surface classes, by binary gluing. On $B_\alpha$ use the binary marking coming from $E^2$ by the odd isogeny. There are four diagonal even theta characteristics, the quadratic refinements $(l,l)$ with $l$ any of the four refinements on the binary elliptic plane. Let
$$
                         F_\alpha=\prod_{l}\theta_{(l,l)}^8
$$
be pulled back to the elliptic moduli problem by the graph, using the isomorphism of differentials under the quotient isogeny. This is a section of elliptic weight $32$: the Siegel weight is $16$ and the determinant of the two elliptic differential lines gives the square of the elliptic line. In ratios the trivialization is immaterial. We use the classical theta transformation formula (e.g. J.-I. Igusa, *Theta Functions*, the transformation formula for theta constants). On taking eighth powers the roots of unity disappear and the remaining action is the permutation of characteristics and the determinant weight. The sections descend to the normalizer marking: a change of elliptic binary basis permutes the four diagonal labels, and conjugation of the slope identifies the quotient by the signed quarter turn, again preserving their set. For arithmetic descent, the even theta eighth powers are defined over $\mathbf Q$ on the level-two moduli problem by the transformation formula and Fourier expansion principle. In the expansions with half-characteristics, the possible phases from the second half-characteristic for an even theta null are signs and the indices have the level denominators after taking eighth powers. Equivalently one may descend the product by the explicit full-level cusp formulas in §2: their coefficient action is given by the change of Weil-pairing component. The graph construction and the differential identifications are algebraic over the marked base. Thus
$$
                     G_{\alpha,\alpha_0}=F_\alpha/F_{\alpha_0}
$$
is a rational function over $\mathbf Q$, and its value at the given rational point is in $\mathbf Q^\times$. Nonvanishing at that point follows from geometric indecomposability of the surface, as in [the theta section calculation](R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations.md).

On a characteristic-zero product surface the unique vanishing even theta null corresponds to the sum of the two odd refinements of its elliptic factors. The associated binary quadratic form has value one precisely on the six nonzero vectors in the two factor planes. The null is diagonal in the original marking if and only if this form is invariant under exchange of the original binary coordinates. Indeed a refinement on the orthogonal sum is the sum of its restrictions. Its invariance is equivalent to exchange preserving the unordered pair of factor planes, since the two planes are recovered from those six vectors (nonzero vectors from different planes sum to a vector outside the six). Exchange cannot preserve the two planes individually: on each it would satisfy $e_2(v,\varphi v)=1$ for all $v$, forcing identity on the symplectic plane, whereas exchange is not identity. Thus vanishing of $F_\alpha$ in the interior is exactly the exchanged-plane case of [the even-trace test, §2](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md). In particular every interior zero is CM with the indicated marking and even trace.

## 2. Uniform cusp expansions

Work on a full-level chart with $E(\mathbf C)=\mathbf C/(\mathbf Z+\tau\mathbf Z)$ and $\alpha=\left(\begin{smallmatrix}a&b'\\ c&d'\end{smallmatrix}\right)$ in the basis $1/p,\tau/p$. Use the graph period formula in the cited theta calculation:
$$
         \Omega=(\tau I+B)/p,\qquad
         B\equiv c^{-1}\begin{pmatrix}-d'&1\\1&a\end{pmatrix}\bmod p.
$$
Choose the symmetric integral lift $B$ entrywise even. The real periods are the original real periods and the old imaginary periods are $p\Omega-B$. Thus the binary coordinates are unchanged modulo two and the pullback differential frame is the product frame. In particular there is no slope-dependent real scaling. Write $t=\exp(2\pi i\tau/p)$, $\zeta=\exp(2\pi i/p)$, and $s_\alpha=B_{12}/2\bmod p$.

Two of the four characteristics have first half-characteristic zero and start with $1$. The other two have both first entries $1/2$. Their terms of least norm come from $(\pm1/2,\pm1/2)$, each of order $t^{1/4}$. With $u=\exp(\pi i B_{12}/(2p))$, their leading coefficients up to the common phase $\exp(\pi i\operatorname{tr} B/(4p))$ are $2(u+u^{-1})$ and $-2(u-u^{-1})$. Hence
$$
   F_\alpha=4^8 \xi\,(\zeta^{s_\alpha}-\zeta^{-s_\alpha})^8 t^4
                        (1+O(p^2 |t|^{1/2})).                    \tag{2}
$$
Here $\xi$ is a root of unity common to the slopes at the chosen cusp: $\operatorname{tr}B=(a-d')/c\bmod p$ is constant on the nonscalar elements of the same Cartan algebra. The bound for $|t|\le 1/4$ in the range $p^2|t|^{1/2}\le1$ follows by summing the Gaussian series after the least terms and using $|\zeta^{s}-\zeta^{-s}|\gg p^{-1}$. For finite places outside $2p$ the normalized series has integral coefficients and constant term one, allowing half-powers of $t$. Indeed the unnormalized sums have cyclotomic integer coefficients and the leading factors are units there. The same expansions apply at every cusp by taking the adapted elliptic basis there.

Fix one trace-zero nonsquare generator $\eta$ for the abstract Cartan algebra, $\eta^2=d$. Write $\alpha=u_\alpha+v_\alpha\eta$. Then $s_\alpha=(2v_\alpha\eta_{21})^{-1}$. All $s_\alpha$ at different cusps differ from the fixed list $v_\alpha^{-1}$ by one common multiplier modulo $p$. The entries in that list are distinct up to sign: $v_\alpha$ up to sign determines $u_\alpha$ up to sign by the norm equation, giving exactly the geometric signed-permutation orbit. In particular all ratios have order zero at all cusps and the leading ratios have no primes outside $2p$.

There are no vertical orders of these ratios on the regular full-level model away from $2p$: on each geometric component take the expansion at a cusp and its unit leading term, using the Tate trivialization. The normalized series is a unit in the completed ring there. This is also the usual integral expansion argument directly on the Tate chart, since the rational function has that formal series with integral inverse over the local cyclotomic ring. No other horizontal interior support is possible by §1. At a true pole $q\nmid2p$ put $M_q=-v_q(J)/p$. The Tate parameter has valuation $pM_q$ and $v_q(t)=M_q$ on that chart.

## 3. The height of a short relation

Let $\prod_\alpha F_\alpha(E)^{b_\alpha}=1$ with integer exponents of sum zero, in a common frame. Define the algebraic unit
$$
 U=\prod_\alpha(\zeta^{v_\alpha^{-1}}-\zeta^{-v_\alpha^{-1}})^{8b_\alpha}
                         \in\mathbf Q(\zeta)^\times .
$$
The primes over $p$ cancel by the zero sum. At each cusp the leading product in (2) is a conjugate of $U$. For nonzero $b$,
$$
                  U\ne1,\qquad h(U)\ll \log(2p)\,\|b\|_2.         \tag{3}
$$
Here are details. Extend the vector by zero on all other indices in $H=\mathbf F_p^\times/\{\pm1\}$. The logarithms of the absolute values of the conjugates are eight times the multiplicative convolution, up to inversion and a permutation, with $l(x)=\log|1-\zeta^x|$ on $H$. For a nontrivial character of $H$ its unnormalized Fourier coefficient is a Gauss sum times $-L(1,\bar\chi)/2$ with the choice of conjugation set by convention. This follows by expanding $\log|1-r\zeta^x|$ for $r<1$, summing against the even character and taking $r\uparrow1$. It is nonzero by Dirichlet nonvanishing, and $O(\sqrt p\log(2p))$ by the Gauss sum and grouping the Dirichlet series into periods of length $p$ (or partial summation after the first period). The constant Fourier coordinate of $b$ is zero. Parseval proves injectivity on that subspace and bounds the Euclidean norm of the logarithm vector by $O(\sqrt p\log(2p)\|b\|_2)$. Its mean absolute value gives (3).

For each denominator prime we obtain $v_{\mathfrak q}(1-U)\ge M_q/2$ at some prime over $q$, normalized by $v_{\mathfrak q}(q)=1$. Indeed apply the normalized series to the equality and transport the conjugate in (2) to $U$. Integers of either sign as exponents preserve the congruence. The prime $p$ and two are not denominator primes by the original Tate restrictions. Consequently the nonzero integer norm satisfies
$$
       \frac{\log\operatorname{den}(J)}{2p}
                \le\log|N_{\mathbf Q(\zeta)/\mathbf Q}(1-U)|
                \le(p-1)(h(U)+\log2).                             \tag{4}
$$
This accumulates one prime above each rational pole, allowing completely different local Cartan positions.

Use an elliptic fundamental-domain parameter at infinity. If $p^2(1+\|b\|_1)|t|^{1/2}$ exceeds a sufficiently small absolute constant then $\operatorname{Im}\tau\ll p\log(2p(1+\|b\|_1))$. Otherwise (2) and the equality give $|1-\sigma U|\ll p^2\|b\|_1 |t|^{1/2}$ for one embedding. The product formula bounds $-\log|1-\sigma U|$ from above by $(p-1)(h(U)+\log2)$ when positive. Thus in both cases
$$
             \log^+|J|\ll 1+\operatorname{Im}\tau
                 \ll p^2\log(2p)\|b\|_2
$$
using $\|b\|_1\le\sqrt p\|b\|_2$. Together with (3) and (4) this proves (1).

## 4. An elementary polynomial upper bound for individual values

We need only
$$
                  h(G_{\alpha,\alpha_0}(E))
                          \ll p^{O(1)}(1+h(J)).                   \tag{5}
$$
Here is a coarse direct justification avoiding any choice of comparison between theta and Faltings normalizations. On the elliptic component multiply $F_\alpha-Y F_{\alpha_0}$ over the cosets of the principal congruence group in $\mathrm{SL}_2(\mathbf Z)$, using the weight-$32$ slash. Take the twelfth power of the product. The result is level one, of weight $12D$ with $D\ll p^3$, and polynomial in $Y$. Every factor at any slash has the adapted description of §2, since a change of elliptic basis only transports the marking. All Fourier coefficients through elliptic order $D$ in the product have absolute values $\exp(O(p^{O(1)}))$ under every embedding and are cyclotomic integers: each theta sum uses vectors of polynomially bounded length at such truncation, all phases are roots of unity, and the number of factors is polynomial. All fractions of Fourier exponents disappear in the level-one product. The fixed full level can equally be taken $8p$ throughout.

Divide by the modular discriminant to the power $D$. Each coefficient is now a polynomial in $j$ of degree at most $D$. The coefficients of these polynomials are still algebraic integers with logarithmic sizes polynomial in $p$, by successive subtraction of monic powers of the $j$ expansion. Explicitly the first $O(D)$ coefficients of the discriminant unit series to power $-D$ and of $q^i j^i$ for $i\le D$ are bounded by $\exp(O(D))$ using any fixed sufficiently small Fourier circle; the $O(D)$ successive subtractions cost $\exp(O(D^2))$. At the actual point all denominator sections in all the conjugate markings are nonzero by non-CM, so the leading coefficient in $Y$ does not vanish. Evaluation at $J$ and the elementary projective height bound for a polynomial root give (5).

## 5. Pigeonhole and matching

For any retained $n\asymp p^\kappa$ of the chosen labels, the multiplicative rank of their rational ratios to one retained base is $\gg_{\kappa,\delta}n$. Indeed write $H_0=h(J)$, choose
$$
          0<\lambda<1-\frac{2+\kappa/2}{2+\delta},
                  \qquad B_0=\lfloor H_0^\lambda\rfloor .
$$
Take exponents in $[0,B_0]$ with the same sum. Some sum has at least $(B_0+1)^n/(nB_0+1)$ vectors. Products of the corresponding ratios are determined up to sign by their valuations at $r$ suitable rational primes if the rank is $r$, by taking independent rows of the valuation matrix. Each output coordinate is an integer of size $\ll n B_0 p^{O(1)}(1+H_0)$ by (5). Therefore if $r$ is less than a sufficiently small fixed multiple of $n$, two vectors give the same product, since $\log p\ll\log H_0$. Their difference has sum zero, is nonzero and has norm at most $\sqrt n B_0$. This contradicts (1), since
$$
           H_0^{1-\lambda}\le O(p^{2+\kappa/2}\log p),
            \qquad (2+\delta)(1-\lambda)>2+\kappa/2 .
$$

Make incidences by horizontal interior divisors of the individual sections as in [the even-trace matching, §4](R2119-forcing-logarithmically-many-distinct-even-trace-decompositions-of-the-original-fourfolds.md). All have even trace by §1, hence give the indicated fourfold decompositions. If $a_0$ primes and $b_0$ discriminants cover the incidences of the retained labels, the rank of the rational ratios is at most $2+a_0+b_0$. Indeed there are at most two exceptional rows at $2,p$, no cusp rows by (2), and at most one order vector per CM order since no binary marking is required and its Cartan is the reduction of that order. Integer local intersection multiplicities combine these vectors, exactly as for the original cross-ratio calculation. Remove the fourfold labels of a maximal matching. If at least half remain, their rank lower bound forces the matching size to be $\gg_{\delta,\kappa} n$; otherwise the size assertion already holds. This completes the proof.
