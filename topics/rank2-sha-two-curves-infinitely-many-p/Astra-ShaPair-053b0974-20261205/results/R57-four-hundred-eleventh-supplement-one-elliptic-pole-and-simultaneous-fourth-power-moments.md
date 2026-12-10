# R57.411. One old elliptic multiplier: global cancellation and integral fourth-power moments at once

For the fixed curve $E_1:y^2=x^3-x$ use $z$ for the logarithm of the parameter $t=-x/y$ at infinity, $dz=dx/(2y)$, $t=z+\cdots$. The following rational multiplier is independent of every study prime:
$$
 H_n=(n-1)![z^{n-1}]\frac1{t(z)},\qquad n=4,8,12,\ldots .
$$
Use the **signed** integers $Y_d(j)$ of R401. For $q\ge1$ put
$$
              D_{d,q}(j)=Y_d(j)H_{4j}^q\quad(j\ge1).
$$
The conclusions concern the same rational samples at all primes.

1. The odd part of the reduced denominator of $H_{4j}$ is exactly
$$
                 \prod_{p\equiv1\bmod4,\ p-1\mid4j} p^{1+v_p(j)}.       \tag{1}
$$
In particular no inert prime incurs any cost. Both sequences $D_{d,1}$ are integral at all odd primes outside a fixed finite set; at that set the denominator divides a constant times $j$. Under failure of G1 the same assertions hold for $D_{d,2}$, replacing $j$ by $j^2$. More precisely, at a sufficiently large split $p$ the denominator exponent of $D_{d,q}(j)$ is zero off $h=(p-1)/4\mid j$, and on this progression is
$$
               \max(0,q(1+v_p j)-v_pR_d(j)).                          \tag{2}
$$
Thus it is identically zero if $m_{d,p}\ge q$, and unbounded otherwise.

2. There is a stronger constraint than cancellation of individual denominators. At every such $p$ and **simultaneously for every $d,q$ with $m_{d,p}\ge q$** there is an integral measure $\sigma_{d,q,p}$ supported on fourth powers in $\mathbf Z_p$, with
$$
        \int y^{j-1}\,d\sigma_{d,q,p}(y)
                    =\lambda_{q,p}^{\,j} D_{d,q}(j)/d\qquad(j\ge1).   \tag{3}
$$
The unit $\lambda_{q,p}$ is common to the two rows. This is for the full rational samples including nonunits, without a deletion depending on $p$. In particular for $q=2$, failure of G1 imposes (3) at every sufficiently large split prime for both original rows. We give an integer determinant consequence below.

## 1. The old pole

For $p\equiv3\bmod4$ the formal-exponential estimate in R341, including $p=3$ by the same height-two proof, applies to $t(z)$: $v_p([z^i]t(z))\ge-(i-1)/(p^2-1)$. Indeed $E_1$ has good reduction, its trace is zero by $x\mapsto-x$, and the multiplication-by-$p$ series in the integral parameter starts modulo $p$ in degree $p^2$. Inverting the unit $t(z)/z$ gives a loss at most $\lfloor n/(p^2-1)\rfloor$ at degree $n$, paid by $v_p((n-1)!)$. This also proves rationality from the formal parameter over $\mathbf Q$.

At a split prime let $O$ be the completed unramified integers. Choose the ordinary formal multiplicative trivialization as in R402, so that
$$
                  e^{cz}-1=T,\qquad t(z)=F(T),
                  \quad F\in TO[[T]],\quad F'(0)=1/c,\quad c\in O^\times .
$$
Existence here uses just height one over $O$ with algebraically closed residue field. Then
$$
 \frac1{F(T)}=\frac cT+G(T),\qquad
 c^{-n}H_n=\frac{B_n}{n}+c^{-1}\int_{\mathbf Z_p} x^{n-1}\,d\gamma(x), \tag{4}
$$
where $G\in O[[T]]$ and $B_n$ are the ordinary Bernoulli numbers. Indeed to any series $G$ attach the bounded measure with binomial moments $\int\binom{x}{r}\,d\gamma=[T^r]G$ by Mahler expansion. Substitute $T=e^{cz}-1$. This also specifies the power-series/measure correspondence we use below.

Choose $u>1$ primitive modulo $p^2$. The series
$$
             \frac1T-\frac{u}{(1+T)^u-1}\in\mathbf Z_p[[T]]
$$
has moments $(1-u^n)B_n/n$ in degree $n-1$. Restricting its measure to units gives moments
$$
                    (1-p^{n-1})(1-u^n)B_n/n.                           \tag{5}
$$
In fact the restriction to $p\mathbf Z_p$ amounts to averaging the transform at $\zeta(1+T)-1$ over the $p$-th roots of unity; this follows from the indicator identity and continuity. The rational expression then becomes the same function at $(1+T)^p-1$, by partial fractions and $p\nmid u$. This proves (5).

For $p-1\nmid n$, these formulas prove integrality of $B_n/n$. For $p-1\mid n$, (5) is a unit: modulo $p$ the moments on the units agree with the one at $n=p-1$. At that index $p B_{p-1}\equiv-1\bmod p$ by the Bernoulli power-sum identity for $\sum_{a=0}^{p-1}a^{p-1}$ (all earlier Bernoulli numbers are $p$-integral by their recurrence), and $1-u^{p-1}$ has valuation one. Consequently $v_p(B_n/n)=-1-v_p(n)$ on this branch. Equation (4) proves (1). On the matching branch $Y_b(j)$ is a unit by R402 and $v_pY_d(j)=v_pR_d(j)$ by R401. This gives (2) and its assertions by R398, including unbounded growth along $j=hp^t$ if $q>m_{d,p}$.

## 2. A single integral measure after all Euler corrections

Write $j=r+hW$, $0\le r<h$, and use $T=(1+p)^W-1$ now as **weight** variable, $Z=p^{4j}$ as a separate variable. Keep coefficient rings over $O$. From (4), (5) we have, on the positive samples,
$$
                c^{-4j}H_{4j}=\sum_{l\ge0} Z^l C_{r,l}(T),\qquad
          p^l T^{[r=0]} C_{r,l}(T)\in O[[T]].                          \tag{6}
$$
For the Bernoulli term use the unit measure of (5) with $x^{4r-1}(x^{p-1})^W$, and divide its integral transform by $1-u^{4r}(u^{p-1})^W$. The latter is a unit off $r=0$, and $T$ times a unit on $r=0$ since $\log(u^{p-1})/\log(1+p)$ is a unit. Expand $(1-Z/p)^{-1}$ geometrically. For $\gamma$, restrict to $v_p(x)=l$; extracting $(Z/p)^l$ leaves the same integral transform in the unit $x/p^l$, up to $c^{-1}$. A possible atom at zero contributes nothing. Here every unit transform is integral by expanding $(1+T)^{\log(x^{p-1})/\log(1+p)}$ for a unit $x$.

Likewise write
$$
               \lambda_p^j Y_d(j)/d=\sum_{l\ge0}Z^l A_{r,l}(T)
$$
from R402 (1) on the strata $v_p y=4l$; all $A_{r,l}$ belong to $O[[T]]$. We need
$$
                     T^{m_{d,p}}\mid A_{0,l}(T)\quad(l\ge0),           \tag{7}
$$
even on the strata of positive valuation. Indeed the **unsquared**, two-independent-variable identity of R402 §3 is
$$
 (1-z_d Z)B_d\,P_{b,0}=(1-z_b Z)B_b\,P_{d,0}.
$$
Here $B_d=\sum_l A_{0,l} Z^l$; $P_{b,0}$ is invertible and $P_{d,0}$ has order $m_{d,p}$. The multipliers $z_a$ there are integral series in $T$ by the same binomial argument. Invert $1-z_d Z$ in the double formal ring. This proves (7).

Take $\lambda_{q,p}=\lambda_p c^{-4q}$ and form the product
$$
 \sum_{l\ge0} Z^l E_{r,l}(T)=
   \left(\sum_l Z^l A_{r,l}(T)\right)
   \left(\sum_l Z^l C_{r,l}(T)\right)^q .
$$
By (6), (7), $p^l E_{r,l}\in O[[T]]$ if $m_{d,p}\ge q$. The fourth-power units form $\mu_h\times(1+p\mathbf Z_p)$. For each $l$ there is one integral measure $\rho_l$ on this group whose $j$-th moments are $p^lE_{r,l}(T)$ on all the branches. Explicitly, use $y=\xi(1+p)^{x/h}$. On branch $r$ take the measure on $x\in\mathbf Z_p$ with binomial transform $p^lE_{r,l}$, multiply by $(1+p)^{-rx/h}$, tensor with the weights $\xi^{-r}/h$ on $\mu_h$, and sum over $r$. This gives the assertion by finite Fourier inversion.

Push $p^{3l}y\,d\rho_l(y)$ forward by $y\mapsto p^{4l}y$ and sum over $l\ge0$. The norms tend to zero, and the $(j-1)$-st moment is the sum of $p^{4lj}E_{r,l}(T)$. This proves (3); shifting once is what pays for **all** the factors $p^{-l}$.

## 3. An excess bound for the original sequence and the additional tests

For each split $p$ as in (3) set
$$
 b_p(H)=\min_{0\le k\le H}
       \left\{4\binom{k}{2}+
           \sum_{i=0}^{H-k-1}\lfloor i/h\rfloor\right\}.
$$
For any $H$ distinct nonnegative $i_a$ and distinct nonnegative $s_b$, the rational determinant
$$
                \det\big(D_{d,q}(1+i_a+s_b)\big)_{a,b\le H}
$$
has valuation at least $2 b_p(H)$ whenever $q\le m_{d,p}$. This includes $q=0$, writing $D_{d,0}=Y_d$ and using R402 with the measure multiplied by $y$. The bound also holds for the greatest common divisor of **all** such minors after clearing denominators in any finite window.

To prove it, scale by the row and column units of (3). Approximate the integral by sums of point masses with integral coefficients on the fourth powers (partition into residue classes and take representatives). In Cauchy–Binet every term contains two alternants, each divisible by the Vandermonde on $H$ chosen points. If $k$ points are nonunits their pairwise differences have valuation at least four. The other points occupy at most $h$ residue classes modulo $p$; the minimum number of equal-residue pairs is obtained by balancing those classes, giving the sum of floors. Pass to the limit. In particular $b_p(H)\ge H^2/(2(h+1/4))-2H$ by minimizing the quadratic lower bound $2k^2+(H-k)^2/(2h)-2H$. For any fixed threshold $p_0$ this gives
$$
 \sum_{p_0<p\le H,\ p\equiv1\bmod4}2 b_p(H)\log p
                          \ge 2H^2\log H-O_{p_0}(H^2)                 \tag{8}
$$
by the Mertens estimate of R341 and Chebyshev. Thus the doubled-valuation condition for **each** minor of the new $q=2$ sequence under failure is additional to its entrywise integrality away from fixed places.

For each fixed $q\ge0$ the consecutive principal determinants $i_a=s_a=a-1$ are nonzero for arbitrarily large $H$. Indeed R391 (1) and the positive first moment R408 give
$\log|Y_d(j)|\ge 2j\log j-O_d(j)$ on an unbounded sequence. By (1), $H_{4j}\ne0$ since $p=5$ always occurs. Its odd denominator has logarithm $O(j)$ by Chebyshev and the factor $j$. The dyadic denominator has the same upper bound: the multiplication-by-two recursion of R341 in the integral parameter works with degree threshold two since the Weierstrass formal group is integral even at bad reduction. Thus $v_2([z^i]t(z))\ge-(i-1)$; inversion loses at most $4j$. Therefore none of the sequences has an eventual constant-coefficient recurrence. Apply the monic orthogonal polynomial argument in R341 to $D_{d,q}(j+1)$.

In particular at $q=0$ the actual leading determinant $\Delta_H$ is integral and for **every** $H$ with $\Delta_H\ne0$,
$$
    \log|\Delta_H|=2H^2\log H+O_d(H^2),\qquad
    \sum_p (v_p\Delta_H-e_p(H))\log p=O_d(H^2),                         \tag{9}
$$
where $e_p=2b_p(H)$ on the range in (8) and zero elsewhere, with $p_0$ sufficiently large. All summands are nonnegative. For the upper bound use R395's pointwise estimate in R391 (1): $\log |Y_d(j)|\le 2j\log(2H)+O_d(j)$ for $1\le j<2H$. Each determinant term has sum of indices $H^2$. Combine with (8). This saturates the leading height for the actual signed roots, a different family from the off-center torsion samples of R341. It does **not** give the same upper bound after inserting the extra old pole twice: its coefficients carry their own factorials. Proving that the weighted integral constraints fail for infinitely many different primes remains open.