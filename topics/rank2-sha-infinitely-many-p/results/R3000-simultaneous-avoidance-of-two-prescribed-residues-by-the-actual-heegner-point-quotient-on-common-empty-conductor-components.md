# R3000 — Simultaneous avoidance of two prescribed residues by the actual Heegner point quotient on common empty conductor components

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-simultaneous-avoidance-of-two-prescribed-residues-by-the-actual-heegner-point-quotient-on-common-empty-conductor-components.md)。以下保留全部证明正文。

# Simultaneous avoidance of two prescribed residues by the actual Heegner point quotient on common empty conductor components

Use the positive-proportion short split conductors $q$, the prime angular order $p=P^+(q-1)>X^\beta$ with $2/3<\beta<0.6759$, and the normalized real Heegner point quotient $Z\in H=K(\mu_p)^+$ of [the all-place point comparison](../notes/2026-12-13-one-real-heegner-point-quotient-generates-the-square-root-of-the-relative-usual-tate-shafarevich-order-ideal-at-all-large-coefficient-places.md). Put $n=p-1$. Write $A,C$ for the coefficient-$225,25$ curves, and $x_{W,j}=L_K(\psi_W\chi^j,1)/\Omega_W$ in fixed positive real CM periods as in [the absolute radicand formula](../notes/2026-12-13-a-totally-positive-central-value-radicand-for-the-absolute-auxiliary-sha-ideal-and-vanishing-of-its-tautological-class-group-component.md). Let $h_{W,j}$ be the length of the corresponding true usual augmentation-variety primary at the individual conductor place on $H$. A common empty component is an index $j$ with $h_{A,j}=h_{C,j}=0$. The two Heegner sources generate the same integral line there, and the image of $Z_j$ in $\mathbf F_q^\times$ is defined. The fixed old scaling and angular translation defining $Z$ are retained throughout.

**Theorem.** For every $0<\eta<1$ and every nonzero $P\in\mathbf Z[T]$ of degree at most two and coefficient height $H_P=\max|\operatorname{coeff}(P)|<\sqrt{p/5}$, put
$$
 \delta_q(P)=
     \frac{(1-\eta)\log\log q-\log H_P-O_{\beta,\eta}(1)}{\log q}.
$$
For all sufficiently large retained $q$, at least $n\delta_q(P)$ indices $j$ satisfy
$$
            h_{A,j}=h_{C,j}=0,\qquad P(Z_j)\ne0\pmod q.                \tag{1}
$$
The coefficient bound allows the polynomial and its roots to be chosen after $q$ is known. In particular any two prescribed fixed rational residues are simultaneously avoided on $\gg_\beta n\log\log q/\log q$ common empty components. The same holds uniformly for polynomials of height at most $(\log q)^{1-\kappa}$, with the implied lower bound depending also on fixed $\kappa>0$. For a single fixed rational residue $c$, the number of common empty components at which $Z_j\ne c\bmod q$ is at least
$$
       n\left(\frac14+
               \frac{(3/4-\eta)\log\log q-O_{\beta,\eta,c}(1)}
                    {\log q}\right).                                   \tag{2}
$$
These are residue inequalities for the actual quotient on the equal Mordell–Weil lattices. Unit status alone permits equality with any prescribed nonzero residue.

## Three period products with bounded integral denominators

Write $j$ for the nonzero exponents modulo $p$ in one fixed orientation. The squared, real point-quotient identity gives
$$
                  Z_j^2=k\,x_{A,j}/x_{C,j},\qquad k\in\mathbf Q_{>0},
                                                                          \tag{3}
$$
with $k$ fixed. Indeed the actual Gross–Zagier point ratio and its reflection identify $Z_j^2$ with a fixed positive scalar times the ratio of the two normalized central values. The radicands $x_{A,j},x_{C,j}$ belong to the same angular eigenline in $FM$, where $F/K$ is the degree-$p$ angular extension. Their ratio belongs to $M$ and is real, hence belongs to $H$. For two different large $p$ the real fields $H$ intersect trivially over $\mathbf Q$: the two cyclotomic composites with $K$ intersect in $K$, which has no nonrational real element. This proves the rationality of the fixed scalar. The compatible real embedding values are obtained by letting $j$ run through all $n$ labels.

For $W,W'\in\{A,C\}$, the expressions
$$
                       q\, x_{W,-j}x_{W',j}
$$
are the conjugates of elements of $H$ with a common fixed integer denominator. Cancellation of the two opposite angular characters gives membership in $M$, and reality gives membership in $H$. For equal curves the integral denominator assertion is the true spherical Waldspurger formula. For opposite curves it is the cubic Brandt table formula, with $j$ or $-j$ as appropriate. Both formulas give an integral toric product times a fixed algebraic scalar, so a single positive rational integer clears all their denominators. See [the two-source conductor calculation](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md).

For each $W$ there is therefore a fixed integer $N>0$, enlarged uniformly if necessary, such that all the conjugates
$$
                  N q\,x_{W,-j}x_{C,j} P(Z_j)                            \tag{4}
$$
are algebraic integers. The constant term uses the preceding product with $W'=C$, and the quadratic term uses (3) and $W'=A$. For the linear term its square is
$$
          k\,(q x_{W,-j}x_{C,j})(q x_{W,-j}x_{A,j}).
$$
A fixed multiplier makes the square integral and hence the linear term integral after a fixed multiplier. This proves the assertion with no new dependence on $P,p,q$.

## Nonvanishing before taking the norm

For all sufficiently large retained $q$, the ratio $x_{A,j}/x_{C,j}$ is not constant across $j$. Otherwise the unnormalized vectors $L_K(\psi_A\chi^j,1)$ and $L_K(\psi_C\chi^j,1)$ would be proportional. Their unweighted averages both approach the same strictly positive number by [the short angular Fourier estimate](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md) and its verified application to both curves in the two-source conductor calculation. Thus the proportionality constants would tend to one along any infinite sequence of such conductors. Choose a fixed split prime ideal $(u)$ of prime norm away from 30 where $\psi_A((u))\ne\psi_C((u))$. Such a prime exists by Chebotarev for the nontrivial fixed cubic quotient, and $u$ is primitive. The Fourier means tested against $\overline{\chi^j((u))}$ tend to the same nonzero scalar times $\psi_W((u))/|u|^2$. These two limits differ, a contradiction. In particular $Z\notin\mathbf Q$ for all large retained $q$.

A root of $P$ of degree two in $H$ generates a real quadratic field ramified at $p$. Indeed the inertia group at $p$ in $H/\mathbf Q$ is all of $G=\operatorname{Gal}(H/\mathbf Q)$: inertia in $M$ fixes $K$ and acts as the full cyclotomic group, mapping isomorphically to $G$. A nonzero quadratic polynomial of height $H_P$ has discriminant of absolute value at most $5H_P^2$. A quadratic field generated by a root can ramify only at a divisor of the discriminant, as is seen by the quadratic formula. The stated height range rules this out. Linear and rational roots were ruled out by nonconstancy, and a constant nonzero polynomial has no roots. Hence (4) is nonzero in every embedding.

## Two integer norm bounds

Put
$$
             m_j=v_q\big(x_{C,j}P(Z_j)\big)+d_j/p,
$$
where $d_j/p$ is the common Lie jump for the two curves. This is an integer since $v_q x_{C,j}=h_{C,j}-d_j/p$ and $Z_j\in\mathbf Q_q$ in the marked local embedding. From (3) one obtains
$$
          m_j\ge \min(h_{A,j},h_{C,j})
$$
at all sufficiently large $q$, since the three monomials before addition have corrected valuations at least $h_{C,j}$, $(h_{A,j}+h_{C,j})/2$, and $h_{A,j}$, respectively. At a common empty component $m_j=v_qP(Z_j)$. At the $j$th coefficient prime of $H$ the valuation of (4) is exactly $h_{W,-j}+m_j$, because $d_j+d_{-j}=p$. All $n$ coefficient primes occur; the use of a real coefficient field here is important.

We claim
$$
        \sum_j m_j+\max\left(\sum_j h_{A,j},\sum_j h_{C,j}\right)
                           \le n(1-\delta_q(P)).                        \tag{5}
$$
For each $W$, bound the $q$-part of the nonzero integer norm of (4) by its absolute norm. The geometric mean of $x_{W,-j}$ is $\ll_\beta(\log q)^{-1/2}$ by the [joint fractional moment and geometric mean estimate](../notes/2026-12-12-joint-fractional-moments-of-opposite-tame-central-values-and-logarithmic-decay-of-the-true-toric-mean.md), which applies to both curves on this same family. Since $Z_j$ is real, (3) gives
$$
               |x_{C,j}P(Z_j)|\ll H_P(x_{A,j}+x_{C,j}).
$$
For $0<r<1$ the arithmetic mean of $(x_{A,j}+x_{C,j})^r$ is at most the sum of the two separate $r$th moments. Each is $\ll_{\beta,r}(\log q)^{-(r-r^2)/2}$ by the one-sign specialization of the cited fractional moment estimate. Consequently the geometric mean of the sum of the two values is $\ll_{\beta,r}(\log q)^{-(1-r)/2}$. Taking $r$ small enough in terms of $\eta$ gives (5) after taking logarithms in both norm inequalities. Clearing the fixed denominators affects only the constant in $\delta_q(P)$.

## Counting distinct residual values on the common empty components

Let $a,c_1$ be the numbers of labels on which $h_A,h_C$ respectively are positive, let $z$ count those positive for both, and let $D$ count (1). The common empty count is $n-a-c_1+z$. On common empty indices failing (1), one has $m_j\ge1$. On the doubly positive set $m_j\ge2$ since both group lengths are even. Thus
$$
            \sum m_j\ge n-a-c_1+3z-D,\qquad
            \max(\sum h_A,\sum h_C)\ge2\max(a,c_1).
$$
Equation (5) implies $D\ge n\delta_q(P)+|a-c_1|+3z$, giving (1).

For a fixed rational residue, write $c=b/a_0$ in lowest terms and use $P(T)=(a_0T-b)^2$. A failure of (1) on a common empty component now costs at least two. The same count gives
$$
          D\ge \tfrac12 n(1+\delta_q(P))-\min(a,c_1)+2z.
$$
The individual component bound for each curve gives $a,c_1\le n(1-\epsilon_q)/4$ with $\epsilon_q=(\log\log q-O_\beta(1))/\log q$. This proves (2), allowing the initial $\eta$ to be chosen smaller if needed. For two given rational residues use the product of their integral linear equations. This proves the stated simultaneous avoidance. The estimate concerns residues at the ramified conductor $q$. It does not assert the survival of the point quotient's first angular coefficient at the different prime $p$.
