# R2068 — Positive primitive CM central values at a fixed absolute depth in every sufficiently large inert tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-positive-primitive-cm-central-values-at-a-fixed-absolute-depth-in-every-sufficiently-large-inert-tower.md)。以下保留全部证明正文。

# Positive primitive CM central values at a fixed absolute depth in every sufficiently large inert tower

Let $K=\mathbf Q(\sqrt{-3})$ and $D=E_{225},E_{25}$ or $E_{5625}$. Write $\psi_D$ for its arithmetic Hecke character. For every sufficiently large good inert study prime $p$, **all** the central values
$$
                       L_K(\psi_D\chi,1)>0
           \quad\bigl(\operatorname{ord}(\chi)=p^n,\quad
                           n\ge10001\ \text{odd}\bigr)                 \tag{1}
$$
are positive on the original anticyclotomic $\mathbf Z_p$-tower. Thus one odd layer independent of $p$, and every later odd layer, works for all three fixed curves. The true conductor is $p^{n+1}$ and all the old factors are retained in the primitive convention. Even the unweighted counting mean on each such orbit is $\ge \exp(-C\log p/\log\log p)$ with a fixed $C$. This concerns primitive central values. The finiteness test for the original usual primary group uses a derivative at the trivial character.

The small primes are first removed by a nonnegative test chosen separately for each actual $\psi_D$. The resulting sum has Fourier coefficients supported on integers free of *all* primes below $c(\log p)^2$. For these coefficients the loss from ordered products is small enough at fixed depth. We give the smoothing and truncation estimates because a large norm for the polynomial that removes the primes would otherwise vitiate the gain.

## Primitive projection and uniform coset estimates

Use the free abelian group $J$ on one chosen direction at each rational split prime $\ell\nmid30$. For $g=(e_\ell)$ its primitive ideal uses the chosen prime when $e_\ell>0$ and the conjugate prime when $e_\ell<0$. Let
$$
 H(g)=\prod_\ell\ell^{|e_\ell|/2},\qquad
 b(g)=\psi_D(\mathfrak g)/H(g)^2,\qquad |b(g)|=H(g)^{-1}.
$$
Thus $b(-g)=\overline{b(g)}$ in additive coordinates; below we use multiplicative notation $g^{-1}$. In either fixed orthant $H$ and $b$ are multiplicative. Set $k=n+1$. The kernels $K_j$ ($j=k,k-1$) impose that the quotient of a generator of the ideal and its conjugate belongs to the norm-one Teichmüller subgroup modulo $p^j$. That subgroup has order $p+1$. Write $\mathbf E_\chi$ for uniform average over the exact order $p^n$ characters. By [the actual folded primitive moment](../notes/2026-12-11-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md),
$$
 \mathbf E_\chi\chi(a)^{-1} L_K(\psi_D\chi,1)
      =2\,\frac{p M_k(a)-M_{k-1}(a)}{p-1},\qquad
 M_j(a)=\sum_{g\in aK_j} b(g)\,S_p(c_D H(g)^2/p^k).                 \tag{2}
$$
Here $c_D>0$ is fixed, $c_1\le S_p(0)\le c_2$, $S_p(t)=S_p(0)+O(t^{1/3})$ for $0<t<1$ and $S_p(t)\ll e^{-t}$ for $t\ge1$. The cited result obtains (2) by separating rational integer multiples from primitive directions; in particular the smoothing parameter is $p^k$ in *both* terms. It also gives uniform counting $O(p(1+T^2/p^j))$ for the number of primitive directions in any coset up to height $T$. The implied constants can be chosen for all three curves. Both nonnegativity and the invariance of vanishing on the full primitive Galois orbit are as in that result, using the layer sign and the exact sixth-power CM transformation.

Put $L=\log p$, $B=\log L$. Fix a sufficiently small absolute $c>0$ as specified below, and set $y=cL^2$. Call a vector rough if every prime in its support exceeds $y$. Uniformly for all cosets of either kernel, the following estimates hold with $t=\log T$ and $T\le p^{75}$:
$$
 \begin{array}{ll}
 \#\{g:H(g)\le T\}\le T^{.95},
     &t\ge L^{3/4},\\
 \#\{g\ {\rm rough}:H(g)\le T\}\le T^{.92},
     &t\ge L^{1/10}.
 \end{array}                                                       \tag{3}
$$
The sets in (3) are restricted to the indicated coset. In particular the sum of $1/H$ up to $p^{75}$ is at most $\exp(O(L^{3/4}))$, or $\exp(O(L^{1/10}))$ on the rough vectors. Here and below one can use $O(T^2)$ for *all* directions up to $T$, by the lattice count in $\mathcal O_K$. Dyadic summation gives the asserted weighted estimates.

For (3) put $h=\lfloor 2500L/t\rfloor$. Assign an orientation to each split prime independently with equal probabilities and retain the directions matching every sign on their support. For unrestricted directions the loss is at most $\exp(O(t/\log t))$ because a norm bounded by $T^2$ has $O(t/\log t)$ distinct prime factors. For rough directions it is at most $\exp(2t\log2/\log y)$. Some choice of signs attains these bounds for the loss. All ordered $h$-fold products in the retained set have height at most $T^h$, without cancellation. There are at most $p+1$ distinct product directions: their ratios $z/\bar z\bmod p^j$ lie in one translate of the Teichmüller group. Equality of two such ratios forces $p^j\mid z\bar z'-\bar z z'$. Since $2T^{2h}\le 2p^{5000}<p^j$, the difference is zero and the directions agree. Here a fixed generator is used for each factor in forming products. The aggregate class is unaffected by the original unit ambiguity.

As the prime orientations are fixed, the norm $v\le T^{2h}$ determines a product direction. Its ordered multiplicity is at most $\tau_h(v)$. With $\sigma=.46$, [the oriented product estimate](../notes/2026-12-11-oriented-products-and-primitive-cm-values-below-logarithmic-depth.md) gives
$$
 \log\tau_h(v)\le \sigma\log v+O(h^{1/\sigma}/\log h).
$$
One proves this by treating primes $\ell\ge h^{1/\sigma}$ using the bound $h^e$ for a prime-power divisor coefficient and using the Euler factors $(1-\ell^{-\sigma})^{-h}$ at smaller primes. On taking the $h$-th root the error is $o(t)$ when $t\ge L^{3/4}$. Also $\log(p+1)/h<.001t$ throughout our range. This proves the first estimate. For a rough norm the simpler inequality $\tau_h(v)\le v^{\log h/\log y}$ holds at every prime. After restoring orientations the logarithm of the count divided by $T$ is at most
$$
 \frac{\log(p+1)}h+\left(\frac{2\log h+2\log2}{\log y}-1\right)t .
$$
If $t\ge L^{1/10}$ we have $\log h\le .9 B+O(1)$ and $\log y=2B+O_c(1)$. This gives the second estimate. All constants use only the stated lower bound on $n$, with no upper restriction.

## Removing all the small primes from the folded sum

For each eligible $\ell$ put $\alpha_\ell=b(g_\ell)$ for the chosen positive generator. Multiply by the nonnegative Laurent polynomial
$$
 P(\chi)=\prod_{\ell\le y}(1-\alpha_\ell\chi(g_\ell))
                     (1-\bar\alpha_\ell\chi(g_\ell)^{-1})
               =\sum_v m(v)\chi(v).                                \tag{4}
$$
All prime products in the proof run over the eligible split primes. We have $\sum_v|m(v)|\le\exp(O(\sqrt y/\log y))$ and
$$
                   \sum_{H(v)>p^4}|m(v)|\le \exp(-3L/B)             \tag{5}
$$
for all large $p$ on choosing $c$ small enough. Indeed use $H(v)^{1/B}/p^{4/B}$ in the second bound. Its Euler product is at most $\prod_{\ell\le y}(1+\ell^{-1}+2\ell^{-1/2+1/(2B)})$. The logarithm is $\ll\log\log y + C\sqrt c\,L/B$, with an absolute $C$, by partial summation of the prime counting upper bound. Fix $c$ with $C\sqrt c<1/2$ after allowing for the bounded factor $y^{1/(2B)}$. This proves (5).

Write $M_j^P=\sum_v m(v)M_j(v^{-1})$. We claim that
$$
 M_j^P=S_p(0)\,\beta_y
        \sum_{\substack{u\in K_j,\ u\ {\rm rough}\\H(u)\le p^{15}}}b(u)
                       + O(\exp(-2L/B)),\qquad
        \beta_y=\prod_{\ell\le y}(1-\ell^{-1})\gg(\log y)^{-1}.     \tag{6}
$$
First restrict $H(v)\le p^4$. The smoothed $M_j(a)$ has absolute value at most $\exp(O(L^{3/4}))$ uniformly in its translate $a$: use (3) up to $p^{15}$, and above this height use partial summation of the coset lattice bound with the exponential smoothing. In general the latter tail above $T$ is $O_D(p/T+p^{1+k/2-j})$. Thus the truncation costs $O(\exp(-2L/B))$; in fact it is $\exp(-(3-o(1))L/B)$.

In each remaining translate replace the radial term by $S_p(0)$ and cut off at $H(vg)\le p^{15}$. All $g$ of height $\le p^{11}$ are included, and all included $g$ have height $\le p^{19}$. On the latter range the smoothed-to-constant error is $O(p^{(38-k)/3}\exp(O(L^{3/4})))$. The actual smoothed tail starting at $p^{11}$ is $O(p^{-10}+p^{1+k/2-j})$. The unweighted $1/H$ tail between $p^{11}$ and $p^{19}$ is $O(p^{-10}+p^{20-j})$ by the same lattice count. These errors still save a fixed power of $p$ after multiplication by $\sum |m(v)|=p^{o(1)}$.

Complete the now unsmoothed convolution in $v$ before applying any positivity argument. On $p^4<H(v)\le p^{60}$ the new inner sum involves $g\in v^{-1}K_j$ with $H(g)\le p^{75}$, and (3) pays the cost of restoring this tail in (5). For $H(v)>p^{60}$, there are $O(p^{30})$ possible $u=vg$ of height $\le p^{15}$, each with $|b(v^{-1}u)|\le p^{15}/H(v)$. Thus the total remaining error is $O(p^{-15+o(1)})$. Finally $\sum_v m(v)b(v^{-1}u)$ vanishes when $u$ has a nonzero coordinate at some $\ell\le y$ and equals $\beta_y b(u)$ otherwise. Indeed
$$
 (1-\alpha z)(1-\bar\alpha z^{-1})
 \left(1+\sum_{a\ge1}(\alpha^a z^a+\bar\alpha^a z^{-a})\right)
                            =1-|\alpha|^2
$$
at each such prime. This proves (6), including its two true primitive-projector terms.

## Positivity of the rough model

Set $X=\exp(L^{1/3})$, $Z=p^{15}$, and let $I$ consist of the eligible primes in $(y,X^2]$. Use positive directions $d\ge0$ supported on $I$ and define Laurent polynomials on the $I$-torus by
$$
 F(z)=\sum_{\substack{d\ge0\\H(d)\le Z}}b(d)z^d,\qquad
 R(z)=\sum_{\substack{d\ge0\\H(d)\le Z}}\mu(H(d)^2)b(d)z^d .
$$
The argument of the Möbius function is the positive rational-integer norm of $d$. For each $j$, let $E_j$ denote probability Haar measure on the annihilator of $K_j\cap\mathbf Z^I$ in this torus. A character averages to $1$ precisely on that sublattice, including when the annihilator is disconnected.

The constant coefficient of $FR$ is $1$, and every other nonzero coefficient has $Z<H(d)\le Z^2$, where its modulus is at most $\tau_2(H(d)^2)/H(d)$. On rough directions $\tau_2(H(d)^2)\le H(d)^{2\log2/\log y}$. The rough bound (3) and dyadic summation therefore give $E_j(FR)=1+O(p^{-.5})$, for large $p$.

At a group vector $u=u^+/u^-$ with disjoint positive parts the Fourier coefficient of $|F|^2$ is
$$
 b(u)\sum_{\substack{d\ge0\text{ on }I\\
          H(d)\le Z/\max(H(u^+),H(u^-))}}\frac1{H(d)^2};
$$
the coefficient of $|R|^2$ is bounded absolutely by the corresponding absolute sum. Every coefficient has support $H(u)\le Z^2$. The full untruncated harmonic sum is $P_I=\prod_{\ell\in I}(1-1/\ell)^{-1}\ll\log X$. By (3) it follows that $E_j|R|^2\le\exp(O(L^{1/10}))$. Cauchy–Schwarz applied to $FR$ yields
$$
                          E_j|F|^2\ge \exp(-C L^{1/10}).            \tag{7}
$$

For $H(u)\le X$ the displayed harmonic sum differs from $P_I$ by at most $\exp(-c_3 L^{2/3}B)$. To check it use Markov's inequality with $H(d)^\sigma$, $\sigma=B/(10\log X)$. The bound is $(X/Z)^\sigma\prod_{\ell\in I}(1-\ell^{-1+\sigma/2})^{-1}$. The log Euler product is $O((X^2)^{\sigma/2}\log\log X)=O(L^{1/10}\log L)$, whereas $\sigma\log(Z/X)\gg L^{2/3}B$. All rough directions $H(u)\le X$ are supported on $I$. The error from them in the Haar mean is therefore at most the preceding tail times $\exp(O(L^{1/10}))$. The terms with $X<H(u)\le Z^2$ contribute $O(\exp(-.07 L^{1/3}))$ in absolute value, by (3) and $P_I\ll\log X$. The same bound applies to the unweighted rough $b$-sum on $X<H(u)\le p^{15}$. Consequently
$$
 E_j|F|^2=P_I\sum_{\substack{u\in K_j,\ u\ {\rm rough}\\H(u)\le p^{15}}}b(u)
                         +O(\exp(-.06L^{1/3})).                      \tag{8}
$$
The sum is real by inversion. Equations (7) and (8) bound it below by $\exp(-C' L^{1/10})$ and (3) bounds it above absolutely by $\exp(C' L^{1/10})$.

By (2), (4) and (6), $\mathbf E_\chi P(\chi)L_K(\psi_D\chi,1)=2(pM_k^P-M_{k-1}^P)/(p-1)$ is at least $\exp(-C'' L^{1/10})$. Here the lower-projector term costs the factor $1/(p-1)$ even if its small-prime phases are as large as allowed, and $\beta_y S_p(0)$ is positive. Since $P(\chi)\ge0$ and $\max_\chi P(\chi)\le\exp(O(L/B))$, nonnegativity of the primitive central values yields the stated lower bound for their unweighted mean. Nonvanishing at one primitive character then gives (1) for every member of the orbit by the Galois property in (2). All arguments retain a fixed positive odd lower bound on $n$; they do not give the corresponding assertion at $n=1$.
