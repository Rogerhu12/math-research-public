# R4120 — Four unprojected Fourier coefficients at each precision give the original first derivatives for two fixed rank-two Fermat cubics

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-four-unprojected-fourier-coefficients-at-each-precision-give-the-original-first-derivatives-for-two-fixed-rank-two-fermat-cubics.md)。以下保留全部证明正文。

# Four unprojected Fourier coefficients at each precision give the original first derivatives for two fixed rank-two Fermat cubics

Let $K=\mathbf Q(\sqrt{-3})$ and $F_n:x^3+y^3=n$. The two curves $F_{19},F_{37}$ have rational rank two. They admit a common level-$27$ weight-two form and an exchange-invariant four-centre reference. At each finite angular depth one polynomial in $U_p$ removes both the ordinary and primitive projectors from their unmodified regulator first derivatives. This gives a four-coefficient congruence with the original tame test vectors and all local normalization factors specified.

## Fixed curves and a common reference

The rational $3$-isogeny partner of $F_n$ has equation $y^2=x^3+16n^2$, or $y^2+y=x^3+(n^2-1)/4$ for odd $n$. The models for the cubic twist and its inverse are as follows.

| $n$ | target coefficient, Cremona label and rank | coefficient, label and rank for $n^2$ |
|---|---|---|
| $19$ | $90$, $9747\mathrm f1$, $2$ | $32580$, $9747\mathrm g1$, $0$ |
| $37$ | $342$, $36963\mathrm f1$, $2$ | $468540$, $36963\mathrm i1$, $0$ |

On these models Cremona's Mordell--Weil generator files give $(6,17),(-15/4,45/8)$ for $9747\mathrm f1$ and $(12,45),(1110,36981)$ for $36963\mathrm f1$. In each entry they are the two free generators; the generator of $3$-torsion is recorded separately. The algebraic ranks and independence come from descent. See the [first generator file](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allgens/allgens.00000-09999), the [second generator file](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allgens/allgens.30000-39999) and [the rank and generator verification statement](https://www.lmfdb.org/knowledge/show/rcs.rigor.ec.q). The rank-zero companions in both rows have Tamagawa product $3$, torsion order $3$, regulator $1$ and exact analytic order $9$. Their central period ratios are therefore both $3$. In rank zero these are rational modular-symbol calculations, independent of BSD. See the [first data file](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allbsd/allbsd.00000-09999), [second data file](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allbsd/allbsd.30000-39999) and [Cremona's database methods](https://johncremona.github.io/ecdata/).

Write $D$ for the CM character of $F_1$ and $f$ for its modular form. The genus formula gives $\dim S_2(\Gamma_0(27))=1$: the index is $36$, there are six cusps and no elliptic points. The generator is $f=\eta(3z)^2\eta(9z)^2$, by the eta-product criterion and its leading term. The $d=16$ entry of the [fixed cubic-twist table](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md) also gives its nonzero centre. Let $\nu_n$ be the cubic Kummer character chosen so $A_n=D\nu_n$ is the target and $C_n=D\nu_n^2$ its companion. Both $\nu_n$ are anticyclotomic, and are locally trivial at $3$ since $19,37\in1+9\mathbf Z_3=(1+3\mathbf Z_3)^3$. Choose a fixed, nontrivial, odd prime-power-order anticyclotomic character $\theta$ in an exterior split tower so that $X=D\theta^2,Y=D\theta^{-2}$ have nonzero central values. The split-conductor Greenberg--Rohrlich nonvanishing used in [Castella, Proposition 6.1.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) applies to both after fixing sufficiently high order. The split reciprocal local twists preserve the positive sign.

Take $(g,h)=(\theta,\theta)$ for row zero and $(\nu_n\theta,\nu_n^{-1}\theta)$ for row $n$. The four global constituents are $(X,Y,D,D)$ and $(X,Y,C_n,A_n)$, respectively. The modular nebentypes have product one. At the only prime of the weight-two level, $3$, the two Artin levels have exponent one. Choose large ordinary study primes splitting in the old cubic data with $\theta(\mathfrak p)\ne1$. The exterior cyclic tower is disjoint from the old splitting fields by its inertia at its new prime and the class number one of $K$. These primes have positive density, and the weight-one roots are distinct modulo $p$. We can discard $a_p(f)\equiv\pm1\bmod p$: the Hasse bound then forces either fixed trace for large $p$, and for a split CM curve the corresponding norm equations admit $O(\sqrt X)$ primes up to $X$.

Set $u=1+p$, $1+S_1=u(1+T)$ and $1+S_2=u(1+T)^{-1}$, so $W_1=0,W_2=T$. The interpolation-normalized scalar regulators $L_i(T)$ have $L_0(0)\ne0,L'_0(0)=0$ by [exchange invariance](../notes/2026-12-14-an-exchange-invariant-diagonal-reference-with-exactly-zero-first-derivative-for-two-fixed-rational-rank-two-curves.md), and $L_n(0)=0$. Indeed $L_n^2$ is a nonzero constant times $K_{C_n}((1+T)^{-1}-1)K_{A_n}(T)$ by Castella, Proposition 3.3.1, with $K_{C_n}(0)\ne0$. A nonzero $L_n'(0)$ therefore makes the order of the last Katz function exactly two. The ordinary CM main conjecture and ground-field control bound the full rational usual Selmer dimension by that order, as in [the crossed comparison](../notes/2026-12-14-the-entire-original-cm-point-quotient-is-the-explicit-regulator-of-a-fixed-rank-zero-kato-line-in-a-crossed-diagonal-family.md). The two independent rational directions then exhaust it. Cofiniteness gives finiteness of the entire usual primary group.

## The primitive tests and the finite projector

At each split tame prime $v$ where the Artin inputs ramify, their two pairs of inertia characters are the same unordered pair $\{\tau_v,\tau_v^{-1}\}$. Only the exterior character ramifies at its new prime and only $\nu_n$ at $n$. Choose a Dirichlet character $\delta_i$ supported at the indicated primes with local restrictions $\tau_v$, by the Chinese remainder theorem. Twist the first theta family by $\delta_i$ and the second by $\delta_i^{-1}$, taking the associated primitive families. At each such prime each resulting principal series has an unramified inducing character and is twist minimal. At $3$ the smallest and third representations in [Hsieh, Hypothesis 6.1](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf) can be the two minimal weight-one principal series of exponent one; the weight-two representation is in the middle. Elsewhere the condition is immediate. The first, weight-two, family stays unchanged. The full global tensor, its ordinary $f$ filtration and its four constituents are unchanged. Taking primitive twists matters at primes where an inducing conductor drops.

Let $J_i(T)$ be the full unprojected tame trace of the primitive auxiliary test on the crossed slice. Use Hsieh's Definition 3.3 for $g_i^\star,h_i^\star$, multiply the first by $h_i^\star[\![\Theta]\!]$ with all $p$-multiple indices deleted, then apply his finite combination of tame operators (3.8) and take the usual tame trace to $27$. The trace is a finite prime-to-$p$ correspondence on the unprojected $p$-adic forms and commutes with $U_p$. The series has integral coefficients outside fixed tame normalization denominators, by the integral input and Hsieh's Lemma 3.4. Let $\eta_{f,p}$ be the fixed-weight nonzero congruence generator. Write $v_i(T)$ for the unit in Hsieh's Proposition 6.12 and proof of Theorem A, §7.1, that converts the Definition 3.5 raw value of this minimal triple to the interpolation-normalized value. It includes the prescribed inverse square root of the product of the tame local factors. The first-family period comparison is constant since $f$ was not twisted. Set $\widetilde L_i=L_i/(\eta_{f,p}v_i(T))$. For the two target rows $\widetilde L_i'(0)=L_i'(0)/(\eta_{f,p}v_i(0))$ since both central values are zero.

Order the roots of $x^2-a_p(f)x+p$ by $v_p(\alpha)=0,v_p(\beta)=1$. Fix $b\ge1$, $R=b+4$. Every specialization $J_i(\zeta-1)$, $\zeta^{p^b}=1$, is a classical weight-two cusp form of trivial nebentype and level dividing $27p^R$. Both CM inputs are then classical weight one with extra finite character supported on one prime above $p$ of exponent at most $b+1$. Ordinary stabilization, if needed, adds at most one. In Hsieh's second-input twist the inverse square root of the product of the two finite wild characters is constant on the crossed slice; the remaining twist on unit indices is at most a fixed Teichmüller character modulo $p$. A nontrivial twist by such a character has a translation formula at $j/p$ which adds at most two to the $p$-exponent. Trivial twisting with $p$-deletion is $1-V_p U_p$ at level divisible by $p$, adding at most one. This proves the common bound including $\zeta=1$.

On this classical space projection to $f_\alpha=f-\beta f(pz)$ is
$$
 P_R(U)=\frac{U^R(U^2-1)(U-\beta)}{d_R},
 \qquad d_R=\alpha^R(\alpha^2-1)(\alpha-\beta).                           \tag{1}
$$
The denominator is a unit. In trivial character the weight-two primitive $U_p$ eigenvalue at exponent one is $\pm1$, and at exponent at least two it is zero. On their higher-level degeneracies $U_p h(p^j z)=h(p^{j-1}z)$ for $j\ge1$. Hence $U_p^R$ removes any nilpotent part or reaches the new eigenline, and $U_p^2-1$ kills the Steinberg lines. At exponent zero the entire tame space is spanned by $f$. After $U_p^R$ its old space reaches its two-dimensional plane with eigenvalues $\alpha,\beta$. The last linear factor kills the nonunit root and (1) is the identity on $f_\alpha$. The classical newform decomposition proves (1) without an infinite ordinary limit.

Write $j_{i,m}(T)=a_m(J_i(T))$ and
$$
 B_{i,R}=j_{i,p^{R+3}}-\beta j_{i,p^{R+2}}-j_{i,p^{R+1}}+\beta j_{i,p^R}.
$$
Definition 3.5 now gives the exact finite group-ring identity
$$
    d_R\widetilde L_i(T)\equiv B_{i,R}(T)\pmod{(1+T)^{p^b}-1}.
                                                                            \tag{2}
$$
Indeed at each finite character the first coefficient of $U_p^j J_i$ is $a_{p^j}(J_i)$ and (1) equals the two projections in Definition 3.5. All $p^b$ distinct roots therefore kill the Weierstrass remainder. If one starts with bounded denominators for $\widetilde L_i$ after removing $\eta_{f,p}$, (2) at every finite level has integral right side and unit $d_R$. The inverse limit of the integral group rings gives integrality of the bounded measure, and the divisibility in (2) is integral. Taking the derivative at zero yields
$$
 d_R\widetilde L_i'(0)\equiv B_{i,R}'(0)\pmod{p^b},\qquad
 d_5\widetilde L_i'(0)\equiv j'_{i,p^8}(0)-j'_{i,p^6}(0)\pmod p.            \tag{3}
$$
For the four-centre reference the unit $v_0(T)$ can contribute a raw first derivative through its nonzero centre. For either target (3) reads the unmodified derivative up to the fixed nonzero central factors already specified. An actual nonzero reading at some depth for one of the two rows on infinitely many study primes would give the finite-family existence statement.
