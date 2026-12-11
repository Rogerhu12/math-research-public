# R1921 — A common integral factor of the Robert and Brandt arrays and one complete cyclotomic trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-common-integral-factor-of-the-robert-and-brandt-arrays-and-one-complete-cyclotomic-trace.md)。以下保留全部证明正文。

# A common integral factor of the Robert and Brandt arrays and one complete cyclotomic trace

Use the inert study prime $p$, $q,r$, $h$, $G$, the centered rows and $X,Y$ of [the full-depth comparison](../notes/2026-12-11-one-sign-on-the-whole-inert-auxiliary-product-and-the-full-depth-diagonal-comparison.md). Assume that the reference mixed moment $M_R$ is a unit. This hypothesis is available at arbitrarily large depth for each sufficiently large inert $p$ by [the diagonal calibration](../notes/2026-12-08-the-two-diagonal-tables-and-the-mordell-weil-calibration-of-the-mixed-symbol-at-inert-primes.md). We retain the **complete** $p$-group coefficient arrays. Use integral Robert arrays $Z_E,Z_R$ with the fixed normalizations of [the crossed comparison](../notes/2026-12-08-two-inert-auxiliary-primes-and-one-mixed-residue-symbol-for-the-rank-two-curve-with-coefficient-225.md).

Let $\mathcal O$ contain the coefficients and fixed comparison units. At large $p$ it can be taken unramified, including the unramified study coefficients. Put
$$
         N_X=\frac{(1+X)^{p^{k_q}}-1}{X},\qquad
         N_Y=\frac{(1+Y)^{p^{k_r}}-1}{Y},\qquad
         B=\mathcal O[X,Y]/(N_X,N_Y).
$$
Use $[A]$ to mean division by $XY$ from the ideal of arrays with zero axes to $B$. Write $D=[\Theta_{ER}]$, $C=[\Theta_E]$, $Z=[Z_E]$. Then
$$
               \boxed{\quad (Z)=(D)^2,\qquad
                      (C)=(D)(D^\iota)\quad\text{in }B .\quad}     \tag{1}
$$
The equalities hold up to multiplication of generators by units, including when the generators are zero divisors. In particular we can make $Z$ an exact square after at most an unramified quadratic extension of coefficients. This comparison uses no denominator depending on $q+1$ or $r+1$.

## 1. Removing the trivial reference component integrally

The axes of $Z_E$ are zero integrally. At a singly ramified character this follows from the negative sign of the primitive twist, and at the trivial character from the rank-two central vanishing. The same calculation for $Z_R$ leaves exactly its trivial character value $z_0$. The deleted Euler factors give
$$
       z_0=(1+1/q)(1+1/r) Z_{R,\varnothing}
$$
up to a smoothing unit, so $v_p(z_0)\ge k_q+k_r$. Thus
$$
              Z_R^*=Z_R-\frac{z_0}{p^{k_q+k_r}} N_XN_Y
$$
has integral coefficients and zero axes. This subtraction before division matters even though products with $Z_E$ are unchanged. It does not affect the mixed coefficient modulo $p^h$, since the linear coefficient of each norm polynomial is divisible by the order of its group.

Write $R_*=[Z_R^*]$ and $B_R=[\Theta_R]$. The diagonal identity for $R$ at all doubly nontrivial characters gives
$$
                 B_R B_R^\iota=u_R R_* R_*^\iota
$$
with $u_R\in B^\times$. Indeed $Z_R^*$ has the original values at all these characters, the remaining characters are absent from $B$, and evaluation on the doubly nontrivial characters is injective on $B$ by freeness over $\mathcal O$ and Fourier inversion over the fraction field. The old constants and $qr$ are units, as are the Betti and smoothing multipliers. The ring $B$ is local with maximal ideal $(p,X,Y)$ because both norm polynomials reduce to pure powers. The image of $B_R$ at the closed point is precisely the reference mixed coefficient modulo $p$, so $B_R$ and then $R_*$ are units.

The centered crossed identity gives $\Theta_{ER}^2$ equal to a group ring unit times $Z_E (Z_R^*)^\iota$, because the simultaneous coefficient conjugation and inversion fix $\Theta_{ER}$. Dividing on the doubly nontrivial characters gives $D^2=u_1 Z R_*^\iota$ in $B$. The inversion of $XY$ differs from $XY$ by a unit. The unsquared identity of the full-depth comparison gives $D D^\iota=u_2 C B_R$. This proves (1) with actual units. Any unit of $B$ has a square root after the indicated extension by the residue-field criterion and Hensel lifting in the complete local ring.

## 2. A single primitive evaluation and the first homogeneous form

For a pair of nontrivial characters let $\alpha,\beta$ be the respective generator values, of any $p$-power orders. Write $\pi$ for a primitive root of the larger order minus one. With $\nu(\pi)=1$ one has
$$
 \nu\!\left(\frac{Z_E(\alpha,\beta)}{(\alpha-1)(\beta-1)}\right)
  =\nu\!\left(\frac{\Theta_E(\alpha,\beta)}{(\alpha-1)(\beta-1)}\right)
  =2\nu(D(\alpha-1,\beta-1)).                                      \tag{2}
$$
The two undivided arrays here use character arguments and the divided polynomial uses augmentation arguments. Indeed simultaneous inversion of the two roots is an automorphism over the unramified coefficients. Thus $D$ and $D^\iota$ have the same valuation at that pair. The equality includes infinite valuations.

At any **single** such pair, either normalized valuation less than two implies that $M_E$ is a unit and the entire usual $p$-primary group is zero. In fact every specialization has the same reduction at the closed point. A nonunit $D$ forces both normalized valuations to be at least two everywhere. In the other direction, $M_E$ a unit makes both valuations zero everywhere.

More precisely reduce $D$ modulo $p$, and let $d$ be its lowest total degree with homogeneous form $P_d$. If
$$
                     2d<\min(p^{k_q}-1,p^{k_r}-1),
$$
then the leading forms of both $Z$ and $C$ have degree $2d$ and are nonzero scalar multiples of $P_d^2$. This uses the two pure-power relations and the leading substitution $(-X,-Y)$ for inversion. At characters $(\zeta^a,\zeta^b)$ of common exact order $p^j$, $1\le j\le h$, $p\nmid ab$, $d<\varphi(p^j)$, both normalized valuations are $2d$ except possibly on the at most $d$ projective slopes where $P_d(a,b)=0\bmod p$. Indeed lower-degree coefficients vanish modulo $p$, of valuation $\varphi(p^j)$ here, and substitution into the leading term gives $(\zeta-1)^d P_d(a,b)$ to leading order. The exception set is the same at every permitted depth. This description does not deduce degree zero from a nonzero leading form.

## 3. One integral trace over a complete direction

There is also a test retaining **all** $h$ digits, even when the valuations in (2) are positive. Fix any $a,b$ prime to $p$ and put
$$
        \mathcal T_{a,b}=\sum_{j=1}^{h}
          \operatorname{Tr}_{\mathbf Q_p(\zeta_{p^j})/\mathbf Q_p}
          \left(\frac{\Theta_E(\zeta_{p^j}^a,\zeta_{p^j}^b)}
                   {(\zeta_{p^j}^a-1)(\zeta_{p^j}^b-1)}\right).
$$
Here the cleared diagonal row is rational integral. Then
$$
                       \mathcal T_{a,b}\equiv-M_E\bmod p^h .        \tag{3}
$$
To see this, map $B$ to $\mathcal O[x]/(1+x+\cdots+x^{p^h-1})$ by $1+X=x^a$, $1+Y=x^b$. Both norm relations map to zero since the exponents are units and each order is a multiple of $p^h$. Evaluate the resulting integral polynomial for $C$ at all nontrivial roots of order dividing $p^h$. The sum on a monomial $x^k$ is $p^h1_{p^h\mid k}-1$. Evaluation at one modulo $p^h$ is well defined in the quotient and gives $M_E$. This proves (3), independently of the chosen direction. The trace includes all lower conductors, so changing the direction cannot create a different test modulo $p^h$.

In particular failure of divisibility by $p^h$ of this one trace proves finiteness at the study prime. It suffices to use $a=b=1$. The remaining global question for this method is to prove failure at infinitely many distinct $p$ on the primitive reference pairs.
