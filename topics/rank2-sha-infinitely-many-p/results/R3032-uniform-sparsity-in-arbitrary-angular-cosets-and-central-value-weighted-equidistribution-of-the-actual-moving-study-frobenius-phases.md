# R3032 — Uniform sparsity in arbitrary angular cosets and central-value weighted equidistribution of the actual moving study Frobenius phases

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-uniform-sparsity-in-arbitrary-angular-cosets-and-central-value-weighted-equidistribution-of-the-actual-moving-study-frobenius-phases.md)。以下保留全部证明正文。

# Uniform sparsity in arbitrary angular cosets and central-value weighted equidistribution of the actual moving study Frobenius phases

Keep $K=\mathbf Q(\sqrt{-3})$, the curves $A,C$ of coefficients $225,25$, and $q\asymp X$ split, $p=P^+(q-1)>X^\beta$, $2/3<\beta<1$. Put $m=(q-1)/p$, fix a place of $K$ over $q$, and write $c:\mathbf F_q^\times\to\mu_p$ for a character of exact order $p$. A primitive lattice vector $v\in\mathcal O_K$ has relatively prime integer coordinates. Take it prime to the old bad primes and modulo the six unit associates. Its angular coordinate is $c(v/\bar v)$, independent of the representative. Fix $k$ distinct old split rational primes $l_i\nmid30$ and generators $\alpha_i$ of one ideal above each, and put $z_{i,j}=c(\alpha_i/\bar\alpha_i)^j$.

For $W=A,C$ let $L_{W,j}=L_K(\psi_W\chi^j,1)$, $1\le j<p$, with $\chi$ the two-sided angular character in this orientation. On the retained positive-proportion family for $2/3<\beta<0.6759$ these positive values define probability weights proportional to $L_{W,j}$. The assertions below hold after a further removal of power-saving cardinality in $X$.

**Theorem.** For every fixed $\epsilon>0$ small and every angular coset $C_0$ in $\mathbf F_q^\times/\ker c$, including a coset chosen after $q$ and the two curves are known, the sum of the *absolute* primitive-direction weights in the central approximate functional equation over
$$
             |v|\ge X^\epsilon,\qquad c(v/\bar v)\in C_0
$$
is $O_{\beta,\epsilon}(X^{-\eta})$ for some $\eta>0$. Here the coset condition denotes the single prescribed value of $c$. This assertion holds individually at every sufficiently large indicated $q$. No averaging over $q$ or cancellation of the Hecke coefficients is used for the tail.

For ordinary study primes let $\pi_p,\bar\pi_p$ denote the CM roots. Put
$$
          U_j=c(\pi_p)^j,\quad V_j=c(\bar\pi_p)^j,\quad T_j=c(p)^j .
$$
The variable $T_j$ is defined at both splitting types. Choose positive $\delta,\epsilon$ with
$$
                      (k+3)\delta+2\epsilon<3\beta/2-1.
$$
At all but $O(X^{1-\eta'})$ conductors, uniformly for $|a|,|b|,|e_i|\le X^\delta$ with $(a,b)\ne(0,0)$ and ordinary $p$,
$$
 \left|\frac1{p-1}\sum_{j=1}^{p-1} L_{W,j}
               \overline{U_j^a V_j^b\prod_i z_{i,j}^{e_i}}\right|
                         \ll X^{-\eta''} .                              \tag{1}
$$
Uniformly for nonzero $|a|\le X^\delta$ and the same old ranges,
$$
 \left|\frac1{p-1}\sum_{j=1}^{p-1} L_{W,j}
               \overline{T_j^a\prod_i z_{i,j}^{e_i}}\right|
                         \ll X^{-\eta''}                                \tag{2}
$$
at all but power-saving many conductors, for **both** splitting types of $p$. The positive exponents and constants may depend on the fixed data.

In the probability measures weighted by either actual central value, the moving pair $(U_j,V_j)$ at ordinary study primes thus tends to independent Haar circles, jointly independent of the old coordinates with their usual $W$-Poisson densities. The same conclusion for the one moving coordinate $T_j$ holds on the whole retained family. In particular the actual anticyclotomic study Frobenius phase $U_j/V_j$ also has the weighted Haar law. The result for the ordinary part is uniform on its surviving pairs; a density lower bound for ordinary members inside the large-factor family is unnecessary for (1).

## Taking products in one selected coset

Write $G=(q-1)/p\ll X^{1-\beta}$. Consider $R$ primitive directions of length between $Y$ and $2Y$ in the selected coset, $Y\ge X^\epsilon$. Fix a positive integer $h$. Independently select one of the two ideals above each split rational prime occurring in the vectors, with equal probabilities. Keep a vector if all the prime ideal divisors of its principal ideal are on the selected sides. A primitive vector has no inert rational prime factor, has no ramified prime factor by the old exclusions, and uses at most one of the two sides at any split prime. Its number of different rational prime divisors is $O(\log(2Y)/\log\log(3Y))$, by the elementary bound obtained from the product of the first distinct positive integers. Thus a selection retains $R_* \ge RY^{-o(1)}$ directions. Every product of $h$ retained ideals has a primitive generator; this is the reason for making the selection first.

The $h$-fold products give at least $R_*^hY^{-o_h(1)}$ distinct ideals: for a fixed resulting ideal the number of ordered factorizations is bounded by the fixed-order divisor function of its norm, to a fixed power if necessary, hence $Y^{o_h(1)}$. For clarity the elementary divisor estimate follows by splitting primes at a fixed large cutoff, absorbing their powers' polynomial factors into an arbitrarily small power of the norm for large primes, and treating the finitely many small primes separately. The product directions have length $O_h(Y^h)$ and lie in the $h$th power of the same coset. There are at most $G$ projective lines modulo $q$ with that angular label. On each corresponding index-$q$ lattice the number of primitive vectors of length at most $B$ is $O(1+B^2/q)$, uniformly in the line. Below the second lattice minimum all such vectors are collinear so at most two are primitive, and above it the two lattice minima bound the point count by $O(B^2/q)$. Products remain units modulo the two primes over $q$. It follows that
$$
       \frac RY\ll_h Y^{o_h(1)}
             \left(\frac{G^{1/h}}Y+\frac{Y}{p^{1/h}}\right).           \tag{3}
$$
This bound is uniform even for a coset determined by a large and varying parameter.

Choose $2/3<\beta_0<\beta$. For $\log_XY$ in the interval $((1-\beta_0)/h,\beta_0/h)$, (3) saves a power on compact subintervals. Consecutive intervals for $h,h+1$ overlap because $\beta_0>(h+1)/(2h+1)$, whose largest required value is $2/3$. Finitely many such intervals cover the compact range $[\epsilon,1/2+\nu]$ for sufficiently small fixed $\nu>0$, with a positive uniform margin by compactness. The sum of absolute weights over the rational multiples of any primitive $v$ in the central series is $O(\log(2X)e^{-c'|v|^2/X}/|v|)$, by [the true central-value Fourier calculation](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md). Apply (3) on dyadic annuli in this range. At $Y>X^{1/2+\nu}$ the Gaussian alone beats all powers. This proves the uniform tail estimate for either curve.

## Exclusion of every short direction for a moving study frequency

Consider first ordinary $p$. For the fixed Fourier vector in (1) a short direction would imply
$$
       c(\pi_p^a\bar\pi_p^b\gamma)=1,\qquad
             \gamma=\frac{\bar v}{v}
                         \prod_i(\alpha_i/\bar\alpha_i)^{e_i},
                 \qquad |v|<X^\epsilon.                                \tag{4}
$$
This $\gamma\in K^\times$ has complex absolute value one. The [moving Frobenius resultant](../notes/2026-12-13-no-short-relation-among-the-two-moving-study-prime-frobenius-labels-and-fixed-split-labels-at-large-angular-conductors.md) applies with the same nonvanishing argument. Specifically at $t=a_p(E)\ne0$ the lift of the characteristic polynomial at $q$ is $mY^2-mtY-1$. Its two real roots $y,y'$ have opposite signs and unequal magnitudes. If $\gamma$ is not a root of unity, then $\gamma y^a(y')^b$ cannot be a root of unity, since multiplication by a real number changes the phase of $\gamma$ only by a sign. If $\gamma$ is a root of unity, the same issue reduces to $|y^a(y')^b|=1$, excluded for $(a,b)\ne(0,0)$ by the irreducible and rational-root cases of the cited proof. Thus the resultant used for (4) is a nonzero algebraic integer after denominators are cleared. The extra numerator and denominator from $v$ each have logarithmic size $O(\log X)$, uniformly within this range. The logarithm of the norm remains $O((1+X^\delta)m\log X)$.

There are $O(X^{2\epsilon})$ short directions, $O((1+X^\delta)^{k+2})$ coefficient vectors and $\sum_{m,t}m\ll X^{2-3\beta/2}$ as before. Hence at most
$$
          O\bigl(X^{\,2-3\beta/2+(k+3)\delta+2\epsilon}\bigr)
$$
conductors have a short direction for any of the mixed tests. This is a power-saving removal by assumption. For (2) use $p=-1/m\bmod q$ in (4) with the moving term $p^a$. The archimedean absolute value of $(-1/m)^a\gamma$ differs from one. The nonzero norm after raising to $m$ and subtracting one has log $O((1+X^\delta)m\log X)$ and no sum over the trace $t$ is needed. The exception bound is now $O(X^{2-2\beta+(k+2)\delta+2\epsilon})$, also admissible.

## Passage to the weighted distribution

Averaging over the $p-1$ nontrivial characters tests the selected angular frequency by the multiplier $1$ in its single coset and $-1/(p-1)$ elsewhere. The total absolute contribution of the latter multiplier is $O(\sqrt X/p)$ up to a fixed logarithm, by the central Gaussian series. For (1) and (2) no surviving short direction lies in the selected coset. The uniform tail estimate completes the bounds. For Fourier monomials involving only fixed old exponents and no moving coordinate, the old Fourier calculation cited above gives the moments of independent circle Poisson densities with parameters $\psi_W(\mathfrak l_i)/l_i$, in the same orientation. Its unweighted central mean has a fixed positive limit. Dividing by that mean and approximating continuous tests on the compact product torus by trigonometric polynomials proves the stated joint laws.

One application keeps the actual point quotient rather than just the weighted mass. For fixed positive-volume moving phase boxes with boundary of Haar measure zero, the $A$-weighted mass in the box on which $|Z_j|>(\log q)^{1/2-\kappa}$ tends to the Haar volume, and the $C$-weighted mass in the box on which $|Z_j|<(\log q)^{-1/2+\kappa}$ has the same limit, for fixed $0<\kappa<1/2$. Indeed the complement of the corresponding inequality has vanishing total weighted mass by [the Archimedean separation of the actual point traces](../notes/2026-12-13-archimedean-separation-of-the-two-true-heegner-sources-and-residue-avoidance-for-arbitrary-small-integral-angular-functions.md), while the box itself has the indicated limit by (1) or (2). These are properties of the actual varying study phases and of the characteristic-zero central values. They leave open the nonvanishing of the original center derivative at infinitely many study primes.
