# R3084 — One global inverse of an explicit geometric average tests the original characteristic-zero order at every prime in a fixed positive-density class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-global-inverse-of-an-explicit-geometric-average-tests-the-original-characteristic-zero-order-at-every-prime-in-a-fixed-positive-density-class.md)。以下保留全部证明正文。

# One global inverse of an explicit geometric average tests the original characteristic-zero order at every prime in a fixed positive-density class

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $G$ be the fixed original one-sided elliptic function, with $G(O)=0$. Write $t=-x/y$ and $z=\log_E(t)$ in the fixed Néron normalization. Let $r$ be an indeterminate. Define
$$
 A(s)=(s^2+1)(s^2-3),\qquad
 \tau_j(r)=(1-r)\sum_{n\ge0}r^n\big(A(n)^j-1\big)^4
                         \quad(j\ge1).
$$
Every $\tau_j$ is a nonzero rational function over $\mathbf Q$. Its denominator divides $(1-r)^{16j}$ by summation of polynomial moments. Positivity at a real $0<r<1$ gives nonvanishing. Form the single fixed formal series
$$
 H(r,t)=
   \left.\sum_{j\ge1}\frac{[z^j]G}{\tau_j(r)}z^j\right|_{z=\log_E(t)}
                   \quad\in K(r)[[t]].                                  \tag{1}
$$
At a finite place above a rational prime $p$ use the Gauss valuation on $K(r)$, normalized by $v(p)=1$ at unramified primes. Integrality of $H$ means that every coefficient in the Néron parameter is Gauss-integral.

For all sufficiently large $p$, the following hold.

* At $p\equiv7\bmod12$, either ordinary place may be marked. Then $H$ is integral at that place **if and only if** $X^4\mid C_p(X)$ for the original ordinary one-sided measure at its characteristic-zero central point. This holds throughout a rational prime class of density $1/4$.
* At every $p\not\equiv7\bmod12$, $H$ is automatically integral at every place over $p$.
* Consequently, infinitely many vertical residue characteristics in the denominators of the coefficients of the single series (1) would imply the original infinitude of ordinary primes with finite entire usual primary for $E$. Conversely, failure of the original infinitude implies that $H$ is integral at all places over all but finitely many rational primes.

Here a vertical denominator is a strictly negative Gauss valuation of a coefficient. Rational functions of $r$ can have poles on horizontal divisors, including after specialization to an algebraic value of $r$. The displayed conditional implication does not count those poles. The [earlier fixed difference inverse, equation (7)](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md) used a finite list of scalars and required both joint residue generation and a principal-unit hypothesis. The [two-variable geometric average](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md) subsequently removed those hypotheses at every ordinary prime and bounded the denominators at inert primes. Formula (1) uses one parameter and selects a fixed progression so that every sufficiently large residue characteristic outside that progression is automatically integral in the same Néron coordinate. A different [elliptic Bernoulli–Hurwitz series](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md) already gives an all-split test with rational coefficients and inert integrality in an auxiliary Hecke logarithmic coordinate.

## The same operator over every local field

Over the completed Gauss valuation ring, or after extending its constants to the completed unramified integer ring for the ordinary formal basis, the residue of $r$ remains transcendental. The compatible masses
$$
             \nu_r(n\bmod p^b)=\frac{(1-r)r^n}{1-r^{p^b}},
                \qquad 0\le n<p^b,
$$
give a bounded measure on $\mathbf Z_p$. Its additive Amice transform is $(1-r)/(1-r(1+u))$. Indeed the finite geometric sum has this factor times $(1-r^{p^b}(1+u)^{p^b})/(1-r^{p^b})$, which tends coefficientwise to one. By applying powers of the invariant derivative at zero, every polynomial moment is given by the same geometric sum over nonnegative integers in the formal variable $r$.

Let $\rho_b$ denote pullback by $[b]$ in the formal group, for $b\in\mathbf Z_p$. Its coefficients on a fixed finite jet are continuous in $b$ and integral at every good prime. For continuity, in logarithmic coordinates they are polynomials in $b$ with coefficients in the local fraction field. The integer endomorphisms are integral in Néron coordinates and the integers are dense. Therefore
$$
                   L_r=\int_{\mathbf Z_p}(\rho_{A(n)}-1)^4\,d\nu_r(n)
$$
acts integrally and continuously on every finite Néron jet. In the logarithmic coordinate its $j$th eigenvalue is $\tau_j(r)$. Thus $L_rH=G$ and $H$ is the unique solution with constant zero over $K(r)$.

The Gauss order of $\tau_j$ is exactly the minimum of $v_p((A(n)^j-1)^4)$ over ordinary integers $n\ge0$. Multiplying or dividing by $1-r$ preserves coefficientwise divisibility of a formal series in $r$. The same is true for any of its powers, the only denominators used in summing these moments. This proves the content assertion. If $p\not\equiv7\bmod12$, one of $-1,3$ is a square modulo $p$. A root of $A$ then contributes a unit for every $j\ge1$. The integral triangular matrix of $L_r$ on each positive-degree jet has unit diagonal, proving automatic integrality there.

For $p\equiv7\bmod12$ the polynomial $A$ never vanishes on $\mathbf F_p$. Its values generate $\mathbf F_p^\times$. In fact if they lay in a proper subgroup, a nontrivial complex multiplicative character trivial on that subgroup would have sum $p$ on $A(\mathbf F_p)$. The usual multiplicative-character Weil bound gives absolute value at most $3\sqrt p$, since $A$ has four distinct simple roots over the algebraic closure and cannot be a power of the character order. Moreover at any $n_0$ with $A'(n_0)\ne0\bmod p$ the values $A(n_0+pk)$ run through all lifts of $A(n_0)\bmod p$ modulo $p^2$. There is such an $n_0$ for large $p$. The content formula consequently gives
$$
 v_{\rm Gauss}(\tau_j)
 =\begin{cases}
 4(1+v_p(j))&p\equiv7\bmod12,\ p-1\mid j,\\
 0&\text{otherwise}.
 \end{cases}                                                            \tag{2}
$$
In the first case use an $A(n)$ whose $(p-1)$st power has distance exactly $p^{-1}$ from one and apply the binomial lifting formula.

## Original and complementary tame characters

Fix $p\equiv7\bmod12$, which splits in $K$. In the ordinary multiplicative formal coordinate, $G$ is an additive Amice transform. On restriction of its measure to $\mathbf Z_p^\times$, the trivial tame component is the original $C_p(X)$ for $[1+p]=1+X$. Every multiplier $A(n)$ is a unit, so restriction to units commutes with $L_r$. After projecting to the tame character $\chi$ its multiplier is
$$
  V_\chi(X)=
  \int_{\mathbf Z_p}
    \big(\chi(A(n))(1+X)^{\ell(A(n))}-1\big)^4\,d\nu_r(n),\qquad
   \ell(b)=\log_p\langle b\rangle/\log_p(1+p).
$$
Using the reciprocal character under the alternative projector convention permutes the complementary characters and gives the same conclusions.

If $\chi\ne1$, the reduction of $V_\chi(0)$ has numerator, up to a unit rational factor, $\sum_{n=0}^{p-1}r^n(\bar\chi(A(n))-1)^4$. It is nonzero because the residues $A(n)$ generate the group and the powers of the indeterminate are distinct. Thus $V_\chi$ is invertible integrally. For $\chi=1$, the multiplier is $X^4 U(X)$ and the reduction of $U(0)$ is, up to a unit factor, $\sum_{n=0}^{p^2-1} r^n\bar\ell(A(n))^4$. The complete lifts above a noncritical point include a nonzero wild digit, proving $U(0)$ is a unit. No choice of a single non-Wieferich algebraic number is required.

An integral $H$ gives a bounded additive measure after the integral ordinary change of coordinate. Restricting and projecting shows $X^4\mid C_p$. Conversely if $X^4\mid C_p$, divide the true unit-supported measure in every tame component by $V_\chi$, obtaining a bounded solution on the units and an integral additive Amice transform $H^\circ$ solving $L_rH^\circ=G^\circ$. Here
$$
                  G^\circ=G-(\pi/p)\rho_\pi G,\qquad \pi=\psi(\mathfrak p)
$$
is the original depleted transform. Subtract the constant of $H^\circ$, which is killed by $L_r$. On the zero-constant integral jet $1-(\pi/p)\rho_\pi$ is invertible at every truncation: the diagonal entries of $\rho_\pi$ are $\pi^j$, $j>0$, so its reduction modulo $p$ is nilpotent on each finite jet. The inverse commutes with $L_r$ and all truncations. It gives an integral solution to $L_rH=G$, which by uniqueness agrees with (1). The unramified Gauss extension used for the formal basis detects the original Gauss valuation on $K(r)$. The ordinary central divisibility and even corank bound in the earlier comparison give the stated implication for the whole usual $\Sha[p^\infty]$.

## An elementary two-branch choice

The same conclusions, including (2), hold without any character-sum estimate if $\tau_j$ is instead defined by
$$
 (1-r)\sum_{n\ge0}r^{2n}\left(
        ((n^2+1)^j-1)^4+r((n^2-3)^j-1)^4\right).
$$
Use the sum of the two geometric measures with ratio $r^2$ and weights $1/(1+r),r/(1+r)$. The exponents $2n$ and $2n+1$ are distinct in every finite quotient sum. At $p\equiv7\bmod12$ both polynomials are unit-valued, and $n^2+1$ alone takes $(p+1)/2$ distinct values, more than the cardinality of any proper subgroup. The same branch has a noncritical residue. In each other prime class one of the branches has a root. All arguments above apply. The highest polynomial moment in this version has degree $8j$ instead of $16j$.
