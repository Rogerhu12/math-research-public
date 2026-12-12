# Maximal order at every residual cusp and a density-one nearly cubic conductor window

**Theorem (proved).** Let $n=p-1$ and $M_s=n$ for odd parity $s=-1$, $M_s=n/2$ for even parity $s=1$. Let $I$ be any set of primes dividing $M_s$ satisfying
$$
                        2^{|I|}\le \tfrac1{10}\log p .
$$
For all sufficiently large $p$, at every fixed frequency, nonsquare and coefficient field as in [the residual support theorem](R2119-a-power-lower-bound-for-the-surviving-principal-types-at-every-cusp-in-every-tame-characteristic.md), at least one of the surviving characters of parity $s$ has order divisible by
$$
                         L_I=\prod_{\ell\in I}\ell^{v_\ell(M_s)}.   \tag{1}
$$
In particular if $2^{\omega(p-1)}\le(\log p)/10$ then **the maximal allowed order itself occurs at every cusp**, in each of the two parities. Here $\omega$ in the exponent counts distinct prime factors.

On the two actual rows of [the angular second moment](R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator.md), use the parity of the required principal series and let $D$ be the stripped conductor. For nonintegral $j(E)$ one necessarily has, for every $\kappa>0$,
$$
                 \varphi(L_I)\ll_\kappa p^\kappa(1+D/p^2).           \tag{2}
$$
Consequently for a set of primes $p$ of relative density one, **simultaneously for every actual curve** on either applicable row, for every fixed $\epsilon>0$ and $p$ sufficiently large in terms of $\epsilon$ alone,
$$
                        D\le p^{3-\epsilon}\ \Longrightarrow\
                                     j(E)\in\mathbf Z.              \tag{3}
$$

## 1. Simultaneous order tests without varying the additive root

Use the function
$$
    H(t)=\sum_{x^2=d+t}\zeta^{bx},\qquad h(t)=H(t)+sH(-t)
$$
of the first linked theorem. The orders of the characters in its multiplicative support are precisely those of the corresponding surviving sums, since Fourier inversion only inverts indexing characters. For each odd $\ell\in I$ take $u_\ell$ of order $\ell$ in $\mathbf F_p^\times$. For $2\in I$ with even parity take $u_2$ of order four, available since then $4\mid n$. Ignore $2$ for odd parity, which already forces the full two-part. Let $I'$ denote the retained indices, and put $\tau_u h(t)=h(ut)$.

For an odd prime $\ell$, $1-\tau_{u_\ell}$ kills precisely those character lines whose orders omit the full $\ell$-part. For even parity an indexing exponent relative to a generator is even; the order-four shift kills it exactly when it is divisible by four. Hence
$$
                    \prod_{\ell\in I'}(1-\tau_{u_\ell})h              \tag{4}
$$
has support only in the required orders. We show this function is nonzero.

Let $\mathcal A$ be the subset products of the $u_\ell$, including $1$. They are pairwise distinct even modulo simultaneous sign: a quotient with a nontrivial odd component cannot be $\pm1$, and a single order-four component cannot be $\pm1$ either. Thus the $k=2|\mathcal A|$ forms $d+ut,d-ut$ have distinct roots. Impose positive quadratic sign on $d+t$ and negative sign on **every other** form, excluding zeros. The number of $t$ satisfying these prescriptions is
$$
                     p/2^k+O(k\sqrt p+k).
$$
Indeed expand the product of the quadratic indicator factors and use the ordinary Weil bound on each nonempty product, which is squarefree up to a nonzero scalar. Discarding roots costs at most $k$. Since $k\le(\log p)/5$, the main term dominates, uniformly. Such a $t$ is nonzero. At this argument only $H(t)$ survives the expansion of (4), and it is $\zeta^{bx}+\zeta^{-bx}$ for a nonzero $x$. This cannot vanish since the root has odd order and the coefficient characteristic is not two. This proves (1).

## 2. Size of the failing orbit

Suppose first $D\le p^3$ and $L_I>2$. At a pole of the original point the single-type implication of [R1923 §5](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md) forces all corresponding twisted central values to vanish for the surviving character of order $m$ supplied by §1. This entails vanishing for **all** $\varphi(m)$ characters of this order. Indeed an eigenform with nonzero twisted central value at any conjugate index would, by Shimura's critical-value algebraicity applied to the rational quadratic twist, give a nonzero value at the original index. The spaces and local types are carried into one another by coefficient conjugation. Equivalently one may conjugate the entire good Hecke packet before employing the single-type implication. No assertion about nonvanishing of individual Fourier sums at conjugate residual embeddings is needed.

By (2) of the angular second moment, $\varphi(L_I)\le\varphi(m)\ll_\kappa p^\kappa(1+D/p^2)$. The inequality is immediate for $L_I\le2$ or $D>p^3$ as well. This proves (2). For $I$ the full set of prime divisors of $M_s$ we have $\varphi(M_s)=p^{1-o(1)}$, yielding (3). Finally the normal-order theorem of Erdős for shifted primes gives $\omega(p-1)=(1+o(1))\log\log p$ in relative density, see [M. Ram Murty and N. Saradha, On the sieve of Eratosthenes, equation (3)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7B8DC8ADC7E8AED1A2485E0AFB30E692/S0008414X0000420Xa.pdf). In particular $\omega(p-1)\le1.2\log\log p$ on a set of relative density one, sufficient since $1.2\log 2<1$. This last step concerns the frequency of primes satisfying the explicit criterion only.
