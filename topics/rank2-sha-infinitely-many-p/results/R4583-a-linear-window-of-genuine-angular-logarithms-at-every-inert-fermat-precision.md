# R4583 — A linear window of genuine angular logarithms at every inert Fermat precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-linear-window-of-genuine-angular-logarithms-at-every-inert-fermat-precision.md)。以下保留全部证明正文。

# A linear window of genuine angular logarithms at every inert Fermat precision

Fix one of the old marks $q=19,37$. Let $p$ be a sufficiently large prime inert in $K=\mathbf Q(\sqrt{-3})$, and let $h\ge1$ be arbitrary, including $h\ge p$. Write $\delta=\sqrt{-3}$, and retain the sign and generator of the [original norm-one family](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md). Put
$$
                  C_{q,p}=-\frac{288\log_p\gamma}{p\delta}B'_q(0).
$$
This is the true signed derivative times a known unit at all sufficiently large $p$. In the [proper trace](../notes/2026-12-14-division-averages-of-the-original-inert-fermat-differential-interpolate-one-elliptic-function-on-a-fixed-global-point-lattice.md), $p\delta\lambda=(\deg\Phi/(qc_M))C_{q,p}$.

There are explicit rational coefficients in a linear combination of the logarithms of the actual angular factors $w/\bar w$, $w=b_0\bar a_0$, from the first $O_q(ph)$ Fourier indices of the holomorphic marked rows, such that the resulting value agrees with $C_{q,p}$ modulo $p^h$. Each coordinate norm $Na_0,Nb_0$ is $O_q(ph)$. The coefficients can be obtained by rational characteristic-zero operations on the fixed modular curve. Clearing them gives a positive integer $D$ and a norm-one $\Theta\in K^\times$ with
$$
 v_p(C_{q,p}-D^{-1}\log_p\Theta)\ge h,\qquad
 \begin{cases}
 \ell\mid D\text{ or }\ell\in\operatorname{supp}(\Theta)
                               \Longrightarrow \ell\le C_q ph,\\
 \log D\ll_q ph^2,\\
 \log(2+h_{\rm abs}(\Theta))\ll_q ph(h\log p+\log(ph+2)).
 \end{cases}                                                          \tag{1}
$$
The actual argument has support only above split primes. The height $h_{\rm abs}$ is logarithmic. The [Deuring pole calculation](../notes/2026-12-14-a-deuring-polynomial-clears-the-actual-inert-fermat-logarithms-with-a-uniform-bound-on-every-external-denominator.md) has a different uniform bound, with $O_q(p^2h)$ indices and logarithmic exponent budget $O_q(p^2h)$. Here the prime and index windows are linear in $p$ even at large precision. The exponent budget improves on that estimate when $h\log p=o(p)$. For the first residue digit alone an earlier [positive rational Fermat-quotient test](../notes/2026-12-14-a-short-integral-hecke-projection-and-a-positive-integer-supported-on-small-primes-for-each-original-fermat-first-digit.md) has a smaller height for its different, real argument.

## Calibrate the deep shell with all binomial carries

We use the genuine forms $V_l$ and two angular orientations of the [short holomorphic bracket construction](../notes/2026-12-14-the-entire-signed-inert-fermat-digit-to-linear-precision-in-the-prime-by-short-holomorphic-rankin-cohen-traces.md). Write
$$
 A=6+\lceil\log_p(64(p+1)(h+2))\rceil,\quad j=h+4A,\quad J=2j+4A,\quad
 b=\lceil J/(2p-2)\rceil,\quad L=b+J-1.
$$
All indices and precisions $j,J,L$ are $O(h)$ with absolute constants. For $b\le l\le L$ the input weights are $1+(p+1)l$, the bracket order is $r_l=(p-3)l$, its output weight is $w_l=2+4(p-1)l$, and $D_l=\binom{4(p-1)l}{r_l}$. The coefficients $c_l$ are those of
$$
  \sum_{l=b}^{L}c_lT^l
     =T^b\sum_{i=0}^{J-1}[u^i]\big((1+u)^{-b}\log(1+u)\big)(T-1)^i.
$$
Then
$$
 C_{q,p}\equiv\frac{1}{(-p)^j(p+1)}
     \sum_{l=b}^{L}\frac{(-1)^l c_l}{D_l}\ a_{p^{2j}}(V_l)
                                                   \pmod {p^h}.          \tag{2}
$$

Indeed in the true shell let $X=Na_0,Y=Nb_0$. At every retained pair, including the old index extractions, $X+Y=0\bmod p^{2j}$. On this locus the integral bracket polynomial agrees with $D_lY^{r_l}$ modulo $p^{2j}$ by Vandermonde. Set $\epsilon=(\frac{-1}{p})$ and $T_\pm=\epsilon w_\pm^{p+1}(XY)^{(p-3)/2}$, with $w_+=w,w_-=\bar w$. The unit pairs give $T_\pm=1\bmod p$, since $w^{p+1}=XY\bmod p$ and $XY=-Y^2\bmod p$. Nonunit pairs have $v_p(T_\pm)=(2p-2)v_p(w)\ge2p-2$. On unit pairs the two interpolated logarithms differ by $(p+1)\log_p(w/\bar w)$. On nonunit pairs the factor $T^b$ removes them to the required precision. The sign relating $T_\pm^l$ to $w_\pm^{(p+1)l}Y^{r_l}$ is $(-1)^l$, including the case $p=1\bmod4$.

The denominator of every $c_l$ divides $\operatorname{lcm}(1,\ldots,J-1)$. The Taylor remainder at a unit pair has valuation at least $J-\lfloor\log_p J\rfloor$ by the monotonicity of $n-\lfloor\log_p n\rfloor$; the nonunit bound after the coefficient denominators is at least as large. The base-$p$ carry formula gives $v_p(D_l)\le\lfloor\log_p(4(p-1)L)\rfloor$. Both logarithmic costs are at most $A$ by the chosen bounds, for all sufficiently large $p$. Before division by $(-p)^j$ the calibration error therefore has valuation at least $2j-2A$. Since the reading is at the first Fourier coefficient, no Hasse factor is present and $a_1(T_{p^{2j}}V_l)=a_{p^{2j}}(V_l)$ exactly. The [two-branch slope estimate](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md) at that coefficient has error divisible by $p^{2j}$ and main term $(-p)^j C_{q,p}$. This proves (2) retaining the two $3$-patches, the inverse cubic color and all old deletions. No assumption limiting the number of carries to one has been made.

## Recover the Hecke coefficient from short indices over the rationals

On this fixed tame level all the forms in (2) have trivial nebentype. The following elementary coefficient bound is useful. For every occurring even weight $w$ the functional $a_n$ on the cusp space is a rational combination of $a_i$, $i\le c_q(w+1)$, with joint denominator $C_q^{O_q(w+1)}$ and logarithmic coefficient house
$$
                      O_q((w+1)(\log(w+2)+\log(n+1))).                 \tag{3}
$$
In particular there is no external discriminant of a varying Hecke algebra in this step.

Here is a construction. By taking a fixed power of the discriminant form $\Delta$ and multiplying by a fixed modular unit, construct a holomorphic form $S$ of fixed positive weight whose whole zero divisor is a positive multiple of the cusp at infinity. Indeed $\operatorname{div}\Delta$ is supported at cusps and all degree-zero cuspidal divisors have torsion class by Manin–Drinfeld. The divisor and the distinguished cusp are rational, so one can normalize rationally. Fix a rational function $v$ with a unique pole at infinity of fixed order $d$, with leading coefficient one. For each of the finitely many residues of $w$ modulo the weight of $S$, use meromorphic modular sections of the residual weight, cuspidal away from infinity, with poles allowed only there. Choose one of maximal order of vanishing in each congruence class of orders modulo $d$. Riemann–Roch gives these finitely many generators; multiplying by powers of $v$ gives the entire space of such sections by leading-term elimination. Multiplying next by $S^e$ and retaining the terms vanishing at infinity gives a basis for the weight-$w$ cusp forms. Every basis term uses $O_q(w+1)$ powers of fixed generators. One may work in a fixed torsion-free underlying modular curve at this level; equivalently use the corresponding fixed line bundles in each residue of the weight. The bases are defined over $\mathbf Q$.

The expansion of a cusp form in this basis uses at most $c_q(w+1)$ initial coefficients. Divide the input by $S^e$ at the Tate cusp, remove its known pole, and use $u=v^{-1/d}$ as local coordinate. Grouping exponents modulo $d$ makes the generator expansions a fixed invertible Laurent series matrix in $u^d$. Its inverse, the fixed coordinate substitutions, and the inverse of the leading unit of $S$ have convergent local expansions over the archimedean and each of the finitely many exceptional completions. Thus their truncated coefficient matrix has house and joint denominator $\exp(O_q(w+1))$, with denominator a power of a fixed integer. At every sufficiently large prime the operations are integral (including inversion of the leading determinant). For the *forward* Fourier expansion of each selected basis term the same fixed-power denominator holds at **all** indices: each of the finitely many weakly holomorphic generator forms has bounded Fourier denominators. To check this, multiply it by a fixed power of $\Delta$ to obtain a holomorphic congruence modular form, use its integral Fourier lattice, and divide back by the integral unit part of $\Delta$ at infinity. Products use only $O_q(w+1)$ factors.

On a fixed compact part of the complex upper half plane the Petersson norm of a basis term is $\exp(O_q(w+1))$. Near any cusp factor out the vanishing power of the local Fourier parameter from its expansion. The leading-unit estimate for the remaining fixed functions is again $\exp(O_q(w+1))$; at least one vanishing power remains. The supremum after multiplying by $y^{w/2}$ is at most $\exp(O_q((w+1)\log(w+2)))$, including all cusps. Cauchy's Fourier coefficient bound at $y=1/n$ now gives an additional factor $O(n^{w/2})$. This proves (3). We use it with $n=p^{2j}$ and $w=w_l=O(ph)$. Its rational coefficients and their conjugate bounds have been retained, not replaced by a choice of residues at $p$.

## Linearize each actual short angular difference without changing its divisor

Write $w=p^a w_0$ with $w_0$ a local unit at the inert study prime. Since $p$ itself is a uniformizer of $K$ this is a global factorization with $w_0\in\mathcal O_K$, and the angle is exactly $w_0/\bar w_0$. Terms with $w=0$ have zero harmonic powers in both orientations and are omitted. Define
$$
       z=w_0^{p+1},\quad S_0=Nw_0,\quad
       u=z/S_0-1,\quad v=\bar z/S_0-1 .
$$
Both variables belong to $p\mathcal O_{K_p}$. Define the symmetric polynomial
$$
       M_t(u,v)=\sum_{i+k<t}u^iv^k\int_0^1
                         \binom{x}{i}\binom{1-x}{k}\,dx,\qquad t=4j+8A .
$$
The integrals here are rational integrals of polynomials. All denominators divide $t!\operatorname{lcm}(1,\ldots,t+1)$, since $i!k!\mid(i+k)!$. Formally the infinite series is the logarithmic mean
$$
 \int_0^1 (1+u)^x(1+v)^{1-x}dx
           =\frac{u-v}{\log(1+u)-\log(1+v)} .
$$
This is an identity of rational formal series, obtained by first writing the integral of the exponential in its power series. The right side extends regularly across $u=v$. At the present $p$-small arguments the tail of total degree at least $t$ has valuation at least $2j+3A$: each coefficient of total degree $d$ loses at most $d/(p-1)+\lfloor\log_p(d+1)\rfloor$, and the lower bound then follows from $t=4j+8A$ for all sufficiently large $p$.

Consequently each $w^{(p+1)l}-\bar w^{(p+1)l}$ at a short input is congruent, modulo $p^{2j+3A}$, to $\log_p(w/\bar w)$ times the following explicit rational number:
$$
  p^{a(p+1)l}(p+1)S_0
  \left(\sum_{i=0}^{l-1} z^{l-1-i}\bar z^i\right) M_t(u,v).              \tag{4}
$$
Indeed the power sum factors $z^l-\bar z^l$ by $z-\bar z$, and $\log_p(1+u)-\log_p(1+v)=(p+1)\log_p(w/\bar w)$. Conjugation interchanges $u,v$, fixes the power sum, and fixes (4). All the other factors in the Fourier coefficient of $V_l$ are integral at $p$ outside the fixed old constants. Specifically the old cubic difference divided by $\delta$ is rational, the binomial bracket polynomial uses the true norm indices $X,Y$, and the fixed old operations are independent of this linearization. Equations (2) and (3) therefore give (1) after the loss of the displayed $p^j$ and the two logarithmic costs at most $A$. This identifies the logarithms at short indices individually, including pairs with a positive power of $p$ in $w$. Only the intrinsic homogeneous power has been removed from their angles; it still appears with its full multiplicity in (4).

For the global budget put $M=c_q ph$ with a sufficiently large fixed constant. Each $Na_0,Nb_0$ at the short Hecke indices is at most $M$, also in the old index-extraction patches. Thus $S_0$ divides a product of two positive integers at most $M$ and prime to $p$ (remove the full rational $p$-power from each norm). For (4) a common denominator is therefore
$$
    t!\operatorname{lcm}(1,\ldots,t+1)
       \operatorname{lcm}(n:1\le n\le M,\ p\nmid n)^{\,2t}.
$$
This estimate uses the single norm $S_0$ before taking the $l$th harmonic power. Taking inverses of each $w^{(p+1)l}$ separately would give much larger external exponents. In addition to this denominator one may use
$$
       C_q^{O_q(M)}p^j(p+1)\operatorname{lcm}(1,\ldots,J)
                         \operatorname{lcm}(1,\ldots,4(p-1)L)
$$
for (2), (3), and the finitely many old scalars. Every $D_l$ divides the last least common multiple by the carry bound at each prime. These formulas prove $\log D\ll_q ph^2$ and the support bound in (1).

In any complex embedding the bracket coefficients have logarithmic size $O_q(M\log(M+2))$ after evaluation at the true indices. The powers, the complete power sum, and the truncated logarithmic mean in (4) have the same bound: each integral coefficient of $M_t$ has absolute value at most one, $|w_0|\le M$ and the largest resulting positive angular degree is $O(p(l+t))=O(ph)$. The removed $p$-power times the remaining powers respects the same bound since $|w|\le M$. The number of marked lattice pairs per coefficient is polynomial in $M$. Combine this with (3) at $p^{2j}$ and the bound on $D$ to get the stated bound on the integer exponents and on $\log(2+h_{\rm abs}(\Theta))$. All factors of the argument are from the genuine short pairs, so only split primes of $K$ up to $M$ occur.

The small-coordinate alphabet is shared across study primes by using the same global marked lattice. The rational rows (2)–(4) still depend on the study prime. Even if $C_{q,p}$ were zero, the resulting divisibility at that prime is compatible with (1); the estimates do not prove nonvanishing for infinitely many primes.
