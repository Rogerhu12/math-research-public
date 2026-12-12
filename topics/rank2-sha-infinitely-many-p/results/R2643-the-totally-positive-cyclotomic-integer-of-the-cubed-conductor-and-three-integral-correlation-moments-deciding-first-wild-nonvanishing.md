# R2643 — The totally positive cyclotomic integer of the cubed conductor and three integral correlation moments deciding first wild nonvanishing

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-totally-positive-cyclotomic-integer-of-the-cubed-conductor-and-three-integral-correlation-moments-deciding-first-wild-nonvanishing.md)。以下保留全部证明正文。

# The totally positive cyclotomic integer of the cubed conductor and three integral correlation moments deciding first wild nonvanishing

Take the original $A:y^2=x^3+225$ at a sufficiently large split ordinary study prime $p$. In the [conductor-cubed central norm](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md) keep the individual Robert logarithmic derivatives $A_j$ on the cyclic wild quotient $C$ of order $p^2$, written additively after choosing a generator. Let $J$ be their fixed denominator and use the original $f_0=90$, $\sqrt{-3}\,\Omega>0$ period convention, with the pure imaginary period $\Omega$ on the positive sextic twist. Put $\zeta=\exp(2\pi i/p^2)$, $t=\zeta^p$, and
$$
 c_\eta=\sum_{j\in C}\eta(j)A_j,\qquad
 x=-J^2p^{-3}c_\eta c_{\eta^{-1}},\qquad\eta(1)=\zeta .
$$
This is a totally positive algebraic integer in $F=\mathbf Q(\zeta+\zeta^{-1})$. Its integer-valued valuation at the unique prime $\mathfrak P$ of $F$ above $p$ is exactly $2\lambda_p$, for the original ordinary residual Weierstrass degree $\lambda_p$. Consequently the first pure wild central orbit vanishes exactly when
$$
                        (2-t-t^{-1})^2\mid x\quad\text{in }\mathcal O_F .
                                                                    \tag{1}
$$
All the archimedean conjugates of $x$ come from nonzero central values on the second wild layer.

There is a rational integral form of the same criterion. With indices in $C$ set
$$
   z_j=-J^2\sum_{i\in C} A_i A_{i+j}\in\mathbf Z,\qquad
   B_{r,k}=\frac{z_{r+pk}-z_{r+p(p-1)}}{p^3}\in\mathbf Z,
      \quad 0\le r<p,\quad 0\le k<p-1.                              \tag{2}
$$
The first central orbit is nonzero if and only if for some $r$ and some $s\in\{0,1,2\}$ the following integer is nonzero modulo $p$:
$$
                         \sum_{k=0}^{p-2}{k\choose s} B_{r,k}.         \tag{3}
$$
When all three moments vanish on every row, the fourth moment, with $s=3$, vanishes automatically on every row. In this case $p^3\mid z_j$ for every $j$. In (2) the factor $p^3$ divides every indicated difference unconditionally, including on the nonvanishing side.

## The cyclotomic field, sign and prime

The Galois group of the wild field over $K=\mathbf Q(\sqrt{-3})$ translates the $A_j$, so $c_\eta$ and $c_{\eta^{-1}}$ have opposite angular eigencharacters and their product lies in $K(\zeta)$. It is fixed by $\zeta\mapsto\zeta^{-1}$ over $K$. At the marked complex embedding the [Kronecker–Eisenstein formula](../notes/2026-12-12-an-exterior-independent-robert-derivative-and-a-polynomial-threshold-for-deciding-the-original-first-wild-orbit.md) gives $c_\eta=\kappa p^3 L_K(\bar\psi\eta,1)$. The scalar $\kappa$ is pure imaginary here: the factors $6,12,90,121+11$ and the rescalings from the invariant differential are real in the formula with the complex lattice $\Omega\mathcal O_K$, and the period occurs to the inverse first power. The primitive central values are positive by nonvanishing and [Lapid–Rallis, Theorem 1](https://annals.math.princeton.edu/2003/157-3/p05). Thus $x$ is positive real in this embedding, lies in the real subfield of $K\mathbf Q(\zeta+\zeta^{-1})$, namely $F$, and is positive at every other embedding by the same formula with $\eta$ replaced by $\eta^a$ for $p\nmid a$.

At finite places away from $p$ integrality follows from $J$. By the exact study valuation on the nonzero second layer, normalized by $v_p(p)=1$,
$$
                  v_p(x)=4\lambda_p/\varphi(p^2).
$$
The real cyclotomic field has ramification degree $\varphi(p^2)/2$, proving the integral valuation $2\lambda_p$. In $\mathbf Q(t+t^{-1})$ the element $2-t-t^{-1}$ generates the unique prime above $p$ and has no other finite prime factor. Its valuation in $F$ is $p$. The genuine first-layer gap gives $\lambda_p\ge p$ on the vanishing side and $\lambda_p\le(5/8+o(1))(p-1)$ on the nonvanishing side. This proves (1).

## Integral correlation coordinates

The $z_j$ are invariant under all wild translations, hence lie in $K$, and $z_j=z_{-j}$. Conjugation gives $\overline{A_i}=-A_{-i}$. For example in the explicit Robert sum, conjugation sends the primitive mark represented by $\Omega/(90p^3)$ to its negative, interchanges the split components of its label, and conjugates its old finite character. The function $G=d\log\Theta_{(11)}/\omega$ is odd because $\Theta_{(11)}$ is even, and the model and differential are rational. This gives the stated sign by relabeling. It follows that $z_j$ is a rational algebraic integer. Expanding the product of the two Fourier coefficients gives exactly
$$
                       x=p^{-3}\sum_{j=0}^{p^2-1}z_j\zeta^j .
$$
Use $1+t+\cdots+t^{p-1}=0$ within each fixed class $j=r\bmod p$. One obtains the unique expansion of $x$ on the ordinary power basis $1,\zeta,\ldots,\zeta^{p(p-1)-1}$. The coefficient of $\zeta^{r+pk}$ is exactly $B_{r,k}$. This power basis is an integral basis for the full cyclotomic field, so the $B_{r,k}$ are integers.

As a module over $\mathbf Z[t]$, the ring $\mathbf Z[\zeta]$ is free on $1,\zeta,\ldots,\zeta^{p-1}$. Put $B_r(Y)=\sum_k B_{r,k}Y^k$. Since $2-t-t^{-1}$ differs from $(1-t)^2$ by a unit, (1) is equivalent to $(1-t)^4\mid B_r(t)$ for every $r$. Real and full field divisibility agree for (1) since the quotient of its two real entries is real. For $1\le a\le4$ and $p>5$,
$$
       \mathbf Z[t]/(1-t)^a\simeq\mathbf F_p[Y]/Y^a,\qquad t\mapsto1+Y.
$$
Indeed $p$ is a unit times $(1-t)^{p-1}$ and these quotients have order $p^a$. The coefficients modulo $p$ of $B_r(1+Y)$ are exactly the binomial moments in (3). Thus using the first four moments would test (1) directly.

Already the first three suffice. Their simultaneous vanishing is equivalent to $(1-t)^3\mid x$ in the full field, of normalized integer valuation $3p$. In this field the integer valuation of $x$ is $4\lambda_p$. On the nonvanishing first layer it is at most $(5/2+o(1))(p-1)<3p$. On the vanishing side it is at least $4p$. This also proves the forced fourth congruence.

Finally on the vanishing side the sum of the $A_j$ over each fixed coset of the order-$p$ subgroup is zero in characteristic zero. Its Fourier coefficients are precisely the $c_\chi$ at the lower angular characters. For nontrivial lower characters the same residue-class Eisenstein expansion uses their primitive $p^2$ central values, with the factor $p^3$ from the current mark. The trivial character uses the original zero central value with the two study Euler factors omitted. Thus all the lower coefficients vanish. It follows from (2) that $\sum_{k=0}^{p-1} z_{r+pk}=0$. Now the zeroth moment equals $-z_{r+p(p-1)}/p^2$. Since that moment vanishes modulo $p$, the last entry in each row is divisible by $p^3$, hence so is the whole row by the unconditional difference divisibility.

These equivalences use a nonzero analytic source at the cubed conductor for every sufficiently large ordinary prime. Showing that one of the three rational moments survives at infinitely many study primes remains open.
