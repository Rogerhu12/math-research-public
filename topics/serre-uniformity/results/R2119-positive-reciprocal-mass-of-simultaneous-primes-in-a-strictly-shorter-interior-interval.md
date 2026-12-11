# Positive reciprocal mass of simultaneous primes in a strictly shorter interior interval

Keep the Eisenstein field $M$, the nonprincipal rational cubic Kummer character $\omega$ and the nonprincipal norm pullback $\lambda$ of a rational quadratic character in [the strict simultaneous prime theorem](R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors.md). Let $R,T$ be their rational conductors away from six. **Allow common divisors**. For real $H\ge20+RT$ let $\mathcal P$ consist of the rational primes $q\nmid6RT$ split in $M$ for which $\omega(\mathfrak q)\ne1$ and $\lambda(\mathfrak q)=-1$ at either component.

**Theorem.** For some absolute $0<\eta<1/4$ and all sufficiently large $H$,
$$
                 \sum_{\substack{q\in\mathcal P\\
                            H^\eta<q<H^{1/2-\eta}}}\frac1q\ge\eta .       \tag{1}
$$
In particular one may omit **any** integer support of product at most $\exp(H^\eta)$ and retain reciprocal mass at least $\eta/2$ in the same interval, for large $H$. No effectivity for $\eta$ is asserted here.

The lower cutoff in (1) is important. A bound on the first such prime alone would allow the entire signal below the upper cutoff to arise from a bounded set. We use positivity of the logarithm of a ratio to avoid requiring exact equality of coefficients even at small primes.

## 1. Vanishing of an interior logarithmic measure

If the assertion fails, use $\eta_i\downarrow0$ to choose $H_i\to\infty$ with the sum in (1) tending to zero. Use the notation $l=1/2$, $a,b$, $Z,A,B,C,D$ and the convergences of §§1–3 of the strict simultaneous prime theorem, passing to a subsequence. Now
$$
             a+b\le l,\qquad
             a=\lim\frac{\log R}{2\log H},\qquad
             b=\lim\frac{\log T}{2\log H} .
$$
Here and below $H$ runs over this sequence. The normalization uses $\sigma=1+1/\log H$.

The rational conductor away from six of $\nu=\omega\lambda$ is $\operatorname{lcm}(R,T)$. Indeed at a common prime the two nontrivial residue characters of coprime orders have nontrivial product, still primitive at each component. The proof of the short-sum estimate in [the two moving supports comparison](R2119-a-fourth-power-bound-for-two-moving-supports-at-the-same-eisenstein-companion.md), §2, is unchanged. At an overlap the order in the residue-field moment bound is six, and a singleton zero or pole is not of multiplicity divisible by six. All three moduli are at most $H$, and there are $H^{o(1)}$ divisors in the deletion. The argument there first uses disk completion for a modulus smaller than $H^{d/10}$ for fixed small $d>0$, so no comparability with $H$ is required. Thus the limits of the individual character distributions have support in $[0,a],[0,b],[0,l]$ respectively. In particular $\mu_B$ has support in $[0,a+b]$, and $\mu_A,\mu_C$ have densities $c_A e^{-t},c_C e^{-t}$ to the right of $l,b$ respectively.

The prime-power logarithmic coefficients of $A/B$ are nonnegative. After removing the factor $1/j$, the coefficient at a split prime power is
$$
       2(1-\Re\omega(\mathfrak q)^j)(1-\lambda(\mathfrak q)^j).
$$
It is either zero or six, and at an inert prime it is zero. For $j=1$ the nonzero case is precisely $\mathcal P$. Thus the limiting logarithmic measure
$$
                  \Delta=\Lambda_A-\Lambda_B
                         =\Lambda_A+\Lambda_D-\Lambda_C
$$
is supported on $[l,\infty)$, since the terms $j\ge2$ vanish on every compact subinterval of $(0,\infty)$ and the first powers there below $l$ have vanishing reciprocal mass by hypothesis. There is no drift at zero by the uniform first-moment estimate in §2 of the strict theorem. Also
$$
                 \Lambda_D\le3\Lambda_A,\qquad
                 \Lambda_C\le4\Lambda_A\quad(0<t<l) .                   \tag{2}
$$
Indeed the coefficientwise inequalities there can fail only at the same detecting primes. The limiting measures are absolutely continuous on the open positive half-line, with densities bounded by a constant times $e^{-t}/t$.

## 2. Passing through the endpoint

In particular $\Delta$ is a finite positive measure. By (3) of the strict theorem and the normalized Fourier transforms, the distribution $\mu_B$ is the finite signed measure
$$
            \mu_B=e^{\|\Delta\|}\,
                    \mu_A*\sum_{j\ge0}(-1)^j\Delta^{*j}/j! .
$$
This gives $\mu_B=e^{\|\Delta\|}\mu_A$ on $t<l$. On $l<t<2l$, since $\mu_B$ vanishes and $\Delta^{*2}$ has no support there,
$$
                          \mu_A=\mu_A*\Delta .
$$
The density of the right hand side on $(l,l+h)$ is at most a constant times $\mu_A([0,h])$ for $0<h<l/2$. If $\mu_A$ has no atom at zero then $c_A=0$. But $\mu_A$ would then be a compactly supported probability with positive logarithmic measure, necessarily the unit atom as proved in §4 of the strict theorem. This is impossible.

Thus $\mu_A$ has an atom at zero and its logarithmic measure is finite. Inequalities (2) imply the same finiteness for $\Lambda_C,\Lambda_D$. The inverse convolution measure $Q$ from §5 there is supported on $[0,a]$, has total mass one, an atom at zero, no other atom, and satisfies
$$
                  \int e^u\,dQ(u)=0,\qquad \mu_B=\mu_C*Q .
$$
This forces $a>0$ and hence $b<l$.

If $a<l$, then $c_C>0$. Indeed otherwise $\Lambda_C=0$ by compactness, and $\Lambda_D=0$ below $l$ by $\Delta=0$ there. The inverse $Q$ would have only its nonzero atom on $[0,a]$, impossible. Now for $t$ approaching $l$ from below, $t-u$ is bounded away from zero for $u\in[0,a]$ and is eventually greater than $b$ for every $u<a$. The density of $\mu_C$ is locally bounded away from the origin. The absence of an atom at $a$ and dominated convergence give left limit zero for the density of $\mu_C*Q$ by the displayed vanishing integral. On the other hand $\mu_C$ has density bounded below near $l$ on the left. The finite-convolution comparison at the end of §5 there applies verbatim by (2). In detail the $j$-th power of $\Lambda_C$ has density at most $j\|t\Lambda_C\|_\infty\|\Lambda_C\|^{j-1}/t$, where the infinity norm refers to the density. Thus finitely many terms of its convolution exponential give a uniform positive lower bound, and their counterparts for $\Lambda_A$ give a positive lower bound by (2). This contradicts proportionality to $\mu_B$ below $l$.

If $a=l$ then $b=0$. Section 6 there applies since it uses only the atom, the inverse $Q$, the support bounds and the logarithmic identities below $l$. In particular the primitive of $e^u Q(du)$ must vanish at $a$, while the kernel in its integral equation is at least $1/4$ almost everywhere through $a$. This last contradiction proves (1).

Finally the number of deleted primes greater than $H^\eta$ dividing an integer of size at most $\exp(H^\eta)$ is at most $H^\eta/(\eta\log H)$. Their reciprocal mass is at most $1/(\eta\log H)$. This proves the asserted deletion tolerance.
