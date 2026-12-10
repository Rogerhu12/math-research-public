# R1778 — The one-sided functional equation and a rational polynomial for the whole marked primary orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-one-sided-functional-equation-and-a-rational-polynomial-for-the-whole-marked-primary-orbit.md)。以下保留全部证明正文。

# The one-sided functional equation and a rational polynomial for the whole marked primary orbit

Let $C=225$, $E:y^2=x^3+C$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $q=\mathfrak q\bar{\mathfrak q}$ a split prime away from $30$. Put $G=\operatorname{Gal}(K(\mathfrak q)/K)$, $m=(q-1)/6$. Use the convention $\psi((c))=\epsilon(c)c$ and the geometrically marked series $d$ which interpolates $L(\bar\psi\theta,1)/\Omega$, with only the Euler at $\mathfrak q$ additionally omitted. The primitive old conductor of $E$ is supported on all of $2,3,5$. Let $b$ also omit the opposite Euler, and let $k=\sum k_h[h]\in K[G]$ be the fixed-field convolution from [the simultaneous trace-one test](../notes/2026-12-10-a-trace-one-test-over-the-fixed-cm-field-for-every-one-sided-marked-orbit.md).

A single rational polynomial constructed below recovers the entire marked ideal in every admissible cyclic $p$-quotient. Its coefficient of degree two has the exact truncated valuation of the original quadratic moment. In particular both coefficient embeddings of a split study prime can be read over $\mathbf Q$. At a first visible odd degree the rational coefficient uses the anti-invariant trace of the CM moment.

## Primitive Gauss factor and the opposite Euler

Write $x=\bar\psi(\mathfrak q)/q$, so $x\bar x=1/q$. Work in the compositum of the coefficient fields, their complex conjugates and $\mathbf Q(\zeta_q)$. For a group-ring element write $v^\dagger=\sum_h\bar v_h[h^{-1}]$. Then $\theta(v^\dagger)=\overline{\theta(v)}$. For one fixed group element $h_0$ and an integral Gauss element $\mathcal G$ of augmentation $-1$, the exact equation is
$$
                         d=x\,(\bar\Omega/\Omega)[h_0]\,
                                       \mathcal G\,d^\dagger .         \tag{1}
$$

For detail take the unitary Hecke character $\nu=\bar\psi/(N\cdot)^{1/2}$ with arithmetic-ideal Euler factor $1-\nu(\mathfrak q)q^{-s}$. Evaluate the central functional equation of $\nu\theta$ at each nontrivial character of $G$. Such a $\theta$ is ramified at $\mathfrak q$ with conductor exponent one, unramified at every old prime, and trivial at infinity. At $\mathfrak q$ use the conductor-zero additive character and choose a uniformizer $\varpi$. The local root factor on twisting the unramified $\nu_{\mathfrak q}$ by $\theta_{\mathfrak q}$ is
$$
 \nu(\mathfrak q)\,\theta_{\mathfrak q}(\varpi)\,q^{-1/2}
      \sum_{u\in\mathbf F_q^\times}\theta_{\mathfrak q}(u)^{-1}e_q(u).
$$
Here $e_q$ is the resulting nontrivial additive character of the residue field. This is the conductor-one local Tate sum; equivalently the integral defining the epsilon factor is supported on elements $u/\varpi$, and the inverse multiplicative character contributes the two displayed uniformizer values. At the other finite places an unramified twist multiplies the old local factor by $\theta_v(\varpi_v)^{a(\nu_v)+n_v}$, with $n_v$ the additive different exponent in this convention. These factors together with $\theta_{\mathfrak q}(\varpi)$ are the evaluation of one $[h_0]$, independent of $\theta$. The infinity factor is unchanged. The untwisted global sign is $+1$. Thus the residual finite sum is the evaluation of $\mathcal G=\sum_{u\ne0}e_q(u)[\operatorname{rec}_{\mathfrak q}(u)^{-1}]$, with augmentation $-1$, and $\nu(\mathfrak q)q^{-1/2}=x$. The gamma and conductor factors of a character and its complex conjugate agree at the center. Division by the chosen period contributes $\bar\Omega/\Omega$. This proves (1) at every nontrivial character; at the trivial character both sides are zero by the original central zero. Fourier inversion in characteristic zero gives (1). The local conventions here can also be obtained from the root-number formulas in [Watkins, §5.3.1](https://magma.maths.usyd.edu.au/~watkins/papers/hecke.pdf). Changing the additive identification multiplies $\mathcal G$ by a group element.

Put $t=\operatorname{Art}(\bar{\mathfrak q})$ in $G$. Precisely $b=(1-\bar x[t])d$. In a quotient of order $p^j$ with $p^j\mid m$, $p\nmid\#E(\mathbf F_q)$, both $1-\bar x[t]$ and $1-x[t^{-1}]$ are integral units, as their augmentations are units modulo $p$. Write $k=A^\iota b$ with $A^\iota=\sum A_g[g^{-1}]$ of augmentation one as in the trace-one construction. Its conjugate inverse is likewise a unit. Choose $a\in K^\times$ with $a/\bar a=\Omega/\bar\Omega$. Such $a$ exists by Hilbert 90, since conjugation preserves the lattice $\Omega\mathcal O_K$ and $\Omega/\bar\Omega\in\mu_6$. This single choice is used for every $q$. Put $k_0=ak$. It satisfies $k_0=U k_0^\dagger$ on the integral $p$-quotient, with
$$
 U=\frac{A^\iota}{(A^\iota)^\dagger}\,[h_0]\mathcal G\,
          x\,\frac{1-\bar x[t]}{1-x[t^{-1}]}.
$$
At every prime of the compositum above $p$, its augmentation is
$$
            -x\frac{1-\bar x}{1-x}\equiv1\pmod{p^j},                 \tag{2}
$$
using $q\equiv1\bmod p^j$ and $x\bar x=1/q$. This calculation uses the actually omitted opposite Euler. In particular $U$ and $(1+U^{-1})/2$ are units. Thus the fixed Hermitian array
$$
                    H=(k_0+k_0^\dagger)/2\in K[G]                   \tag{3}
$$
generates exactly the marked ideal on the $p$-quotient. The multiplier from $k_0$ to $H$ has augmentation one modulo $p^j$. None of the characterwise Gauss sums has been individually divided out in an integral interpolation.

Before symmetrizing, if all lower coefficients vanish modulo $p^e$ for $e\le j-\lfloor\log_p i\rfloor$, comparison of degree $i$ in $k_0=U k_0^\dagger$ gives
$$
       [Z^i]k_0(1+Z)\equiv(-1)^i\,\overline{[Z^i]k_0(1+Z)}
                                                        \pmod{p^e}.   \tag{4}
$$
It applies in the compositum and hence to the coefficients in $K$ at both places if $p$ splits. The translation, trace-one factor and Gauss terms of positive degree multiply vanished lower coefficients. Thus one can take half the field trace at even degree, or the half difference divided by $\delta$ at odd degree, preserving the respective first residue up to the indicated unit. In degree two this holds modulo $p^j$ at all admissible primes, by the vanishing of degrees zero and one.

## A polynomial with rational coefficients before the study prime is chosen

Project (3) to the maximal odd quotient of $G$, of order $m_0$. Choose a generator $X$ and write $H=\sum_{l=-d_0}^{d_0}H_l X^l$, $d_0=(m_0-1)/2$. Then $H_{-l}=\bar H_l$. Define
$$
       \mathscr P_q(T)=\sum_{l=-d_0}^{d_0}
             H_l(1+\delta T)^{d_0+l}(1-\delta T)^{d_0-l}
                          \in\mathbf Q[T].                           \tag{5}
$$
The rationality follows by conjugating and replacing $l$ by $-l$. Every admissible $p$ outside the fixed old exceptions is integral for every coefficient, since both $K$-coefficient places of the trace-one array are integral there. For $n=p^j\mid m_0$ set
$$
          R_n(T)=\frac{(1+\delta T)^n-(1-\delta T)^n}{2\delta}
                 =\sum_{s\ {\rm odd}}\binom ns(-3)^{(s-1)/2}T^s
                      \in\mathbf Z[T].
$$
On the $p$-adic group algebra $X+1$ is a unit. Over the CM coefficient integers one has the isomorphism
$$
      O[T]/(R_n(T))\longrightarrow O[C_n],\qquad
                T\longmapsto\frac{X-1}{\delta(X+1)}.
$$
Indeed the inverse sends $X$ to $(1+\delta T)/(1-\delta T)$, with denominator a unit since $R_n$ is a unit multiple of $T^n$ modulo $p$. The two algebras are finite free of rank $n$. Under this change of variables $\mathscr P_q$ corresponds to $(1+3T^2)^{d_0}H$, differing by a unit of augmentation one. This proves that (5), after scalar extension to the marked completion, generates the same ideal as the original one-sided orbit after passing to every admissible $p$-quotient. Changing the embedding at a split $p$ changes the sign of $\delta$ in the coordinate only.

Since $X-1=2\delta T+O(T^2)$, the quadratic coefficient of (5) differs from the original normalized quadratic residue by $(2\delta)^2 a$, a fixed unit outside finitely many primes. Lower coefficients vanish modulo $p^j$. In particular at a selected full pencil it has truncated valuation $\min(j,\log_p|\Sha(E/\mathbf Q)[p^\infty]|)$ with the infinite convention. In real argument the fixed-field bounds on the orbit give $|\mathscr P_q(t)|\ll_E q(1+3t^2)^{d_0}$ for real $t$, since the ratio $(1+\delta t)/(1-\delta t)$ has absolute value one. This polynomial realizes both the signed field symmetry and the complete integral ideal. Its quadratic coefficient can still vanish modulo every power specified by the original cofinite-bad hypothesis.

## A common integral lattice, including both conductor-prime places

One can replace (3) by a Hermitian array whose denominator is a fixed integer, for every auxiliary $q$. Write $\mathfrak q=(\lambda)$ and $u=\lambda x=\bar\epsilon(\lambda)\in\mu_6$. For each reference or original $R$, and the common old integer $f$ used in the trace-one construction, there is a fixed positive integer $C_0$ such that
$$
                 C_0\lambda d_{R,g}\in\mathcal O_D,\qquad
                 C_0\lambda d_{C,g}\in\mathfrak P
                                       \quad(\mathfrak P\mid\mathfrak q).
                                                                    \tag{6}
$$
Here $d_{R,g}$ is the one-sided array. In the second assertion any finitely many $q$ dividing $C_0$ may be discarded.

To prove it, split the primitive $(f\lambda)$-torsion argument by CRT as $A_a+Z$, with $A_a=[a\lambda^{-1}]\Omega_R/f$, and $Z$ of exact order $\lambda$. As $g$ is held fixed, the possible $Z$ form a unit orbit, and $a$ runs through all old unit residues independently for each $Z$. Its weight is $\bar\epsilon_R(a)$. The zeta addition formula gives
$$
 G_{R,\lambda}(Z)=
  \sum_{a\bmod f}^{\times}\bar\epsilon_R(a)
       \left(E_1^*(A_a)+\frac{y(A_a)-y(Z)}{x(A_a)-x(Z)}\right).
$$
The $E_1^*(Z)$ term cancels since $\sum_a\bar\epsilon_R(a)=0$; this finite character is nontrivial already on $\mu_6$. The quotient of differences is the chord slope for $y^2=x^3+R$. At $Z=0$ its only possible pole has the same leading term for every $a$ and its constant Laurent coefficient in the additive coordinate is zero. Hence $G_{R,\lambda}$ is a rational function regular at zero, with poles supported on the fixed old torsion set. As $\lambda$ varies only its residue modulo $f$ enters its definition. The quantity $\lambda d_{R,g}$ is $1/(6f)$ times the sum of this function on the indicated unit orbit.

Pass to a fixed number field containing the old coefficients and points, and providing good reduction models at the finitely many originally bad places (all curves have potentially good reduction). Choose one integer to clear the vertical poles of the finitely many functions on these models and the factor $6f$. A nonzero $\lambda$-point cannot meet an old pole in reduction: at a place of characteristic different from $q$ it keeps exact order $q$ while the old order divides the fixed old exponent prime to $q$. At characteristic $q$ the old marks retain their nonzero prime-to-$q$ order and the new point keeps $q$-power order or becomes zero. Thus the one choice clears denominators at all places for all remaining $q$. The value of $G_{C,\lambda}$ at zero is zero: changing $a$ by the old unit $\lambda$ in its constant sum gives a root of unity times the old untwisted central value for $E_C$, which vanishes. At $\mathfrak q=(\lambda)$ the isogeny $[\lambda]$ of degree $q$ has zero differential in the residue field and hence is purely inseparable. Every point of this kernel reduces to zero. This proves (6), by descending integrality from the good extension.

Set $A_0=(\lambda-u)A$. Its denominator is fixed by (6): $(\lambda-u)/(1-x)=\lambda$ and all $c_R$ are fixed. Its trace is $\lambda-u$, a local unit at every admissible $p$. Consequently the tuple
$$
                        k^0_h=\operatorname{Tr}_{D/K}(A_0d_{C,h})
$$
has a fixed global denominator. Away from $\mathfrak q$ this follows directly from (6). At $\mathfrak q$, after a fixed denominator is cleared, $\lambda A_0d_{C,h}$ belongs to every prime of $D$ above $\mathfrak q$. Its trace thus belongs to $\mathfrak q$ in $K$, so the single denominator $\lambda$ cancels too.

For this tuple the primitive functional equation gives a unit comparison with its conjugate inverse on the $p$-quotient. After multiplying by the same $a$ as above its multiplier has augmentation
$$
                  -x\,\frac{\lambda-u}{\bar\lambda-\bar u}
                                   \equiv u^2\pmod{p^j}.
$$
Indeed $\lambda\bar\lambda=q\equiv1$, $\bar u=u^{-1}$, and $\lambda-u$ is a unit there. Thus with $k_1=(a/u)k^0$ the comparison has augmentation one modulo $p^j$. The row $H^\mathrm{int}=C_1(k_1+k_1^\dagger)/2$ is Hermitian over $\mathcal O_K$ for one fixed positive integer $C_1$. At all sufficiently large admissible primes it generates the original ideal, since $\sum_g \sigma_g(A_0)[g^{-1}]$ and the opposite Euler are both units on the chosen quotient. In comparison of leading residues the changed factor $(\lambda-u)/(1-\bar x)$ is retained; it is a unit there. Its arithmetical dependence on $q$ does not change either the truncated valuation or the ideal.

Use $H^\mathrm{int}$ in the Cayley polynomial (5), now keeping the entire row over $G$ before projecting to an odd-primary quotient. When $m$ is even, put $d_0=m/2$ and give the equal endpoint indices $\pm d_0$ half of their common real coefficient each. This still represents the group element and preserves the conjugation symmetry; one further fixed factor of two clears these halves. Formula (5) then belongs to $\mathbf Z[T]$ for every remaining $q$: each coefficient is both rational and an algebraic integer. Its norm on each admissible quotient differs only by the units specified above.

## Mean square of the global integral coefficients

For the unprojected row one has
$$
                 \sum_{h\in G}|H^\mathrm{int}_h|^2
                       \ll_E q\log^4(2q),\qquad
                 \sum_{h\in G}|H^\mathrm{int}_h|
                       \ll_E q\log^2(2q).                            \tag{7}
$$
In the even-order endpoint convention these estimates hold for the full Laurent list as well. Here is a proof of the fourth-moment estimate which gives (7). For any of the four fixed CM characters, use its unitary version $\nu_R$. Nontrivial $\theta\in\widehat G$ has exact conductor $\mathfrak q$, so the squared Hecke $L$-function has analytic conductor comparable to $q^2$ and fixed archimedean parameters. The central approximate functional equation for its square has two sums of length scale $q$, with summands
$$
       d_K(\mathfrak a)\nu_R(\mathfrak a)\theta(\mathfrak a)
                         (N\mathfrak a)^{-1/2}\,V(N\mathfrak a/q)
$$
and the conjugate variant multiplied by a root number of absolute value one. Here $d_K$ counts integral ideal divisors. The smooth kernels are bounded up to argument one and decay faster than any power afterwards; they follow by the ordinary shifted Mellin integral with an even rapidly decreasing test and the Hecke functional equation. Any extra omitted fixed good factors are uniformly bounded on this finite order family. The trivial character is treated separately at fixed conductor, including its bounded omitted Euler.

An ideal with given class in $G$ and norm $\le X$ is generated by an element in one of at most six residue classes modulo $\mathfrak q$, each in a planar lattice of mesh comparable to $\sqrt q$. There are $O(1+X/q)$ such ideals per class. On any block $N\mathfrak a\le X$ the character orthogonality bound for the mean square of a sum with coefficients $v_{\mathfrak a}$ is therefore $O((1+X/q)\sum |v_{\mathfrak a}|^2)$. We have
$$
          \sum_{N\mathfrak a\le X}\frac{d_K(\mathfrak a)^2}{N\mathfrak a}
                               \ll_K\log^4(2X),
$$
by bounding $d_K^2$ by the fourfold divisor function and summing four copies of $\sum_{N\mathfrak b\le X}1/N\mathfrak b\ll_K\log(2X)$. Apply the mean square bound first on $N\mathfrak a\le q$ and then in dyadic blocks above $q$, using the rapid decay and the triangle inequality in the character $L^2$ norm. This proves $|G|^{-1}\sum_\theta |L(\nu_R\theta,1/2)|^4\ll_E\log^4(2q)$. Dropping the trivial character causes no difficulty in the orthogonality estimates, since those bound nonnegative sums by the unrestricted sum for each of the two fixed kernels.

The transform of $k^0$ is $\lambda$ times a fixed bounded combination of products of two such central values, allowing inverse characters and the three fixed period factors. Parseval, Cauchy–Schwarz on the character side and $|\lambda|^2=q$ give (7). Conjugating and averaging preserves the bound, as does the one fixed denominator-clearing integer. This yields an actual global integral row of root-mean-square size $O_E(\log^2(2q))$ even on the one-sided ray. The bound concerns its entries; the quadratic moment weights still depend on multiplicative indices modulo $m$. It does not prove nondivisibility of the quadratic coefficient for infinitely many study primes.
