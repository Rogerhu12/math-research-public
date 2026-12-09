# The horizontal cost and the actual new denominator primes of a fixed specialization of the elliptic difference equation

Use the ordinary marked elliptic function $G$, the Néron coordinate $t=-x/y$, and the additive coordinate $z=\log_E(t)$ of [the two fixed integrality tests](2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md). For $6\mid n$, $n>0$, its coefficient $a_n=[z^n]G(\exp_E z)$ is nonzero and $a_n/\delta$ is rational, where $\delta^2=-3$. The coefficients satisfy $\log|a_n|=O(n)$ in both directions. The complete 648-element orbit remains in $G$ throughout.

Restrict the Gauss operator there to $W=0$. Write
$$
 P_n(x)=(x^n-1)^4((x+1)^n-1)^4,\quad
 \tau_n(Z)=\sum_{a\ge1}P_n(a)Z^a,\quad
 J_n(Z)=(1-Z)^{8n+1}\tau_n(Z)\in\mathbf Z[Z].
$$
Put $c_n=\operatorname{cont}(J_n)>0$. For the logarithmic Mahler measure one has
$$
                 \log M(J_n/c_n)=8n\log n+O(n).                    \tag{1}
$$
Moreover for any fixed rational $0<r<1$, the logarithm of the positive numerator of $\tau_n(r)$ in lowest terms is $8n\log n+O_r(n)$. On the subsequence $6\mid n$, at least $7n\log n-O_r(n)$ of this logarithmic numerator survives in the denominator after division of $a_n/\delta$ by $\tau_n(r)$.

Indeed $\deg J_n\le8n+1$ by finite differences. Its first nonzero Taylor coefficient occurs at degree two and equals $(2^n-1)^4(3^n-1)^4$, so $\log c_n=O(n)$. On multiplying out $(1-Z)^{8n+1}$, the sum of absolute values of the resulting coefficients is at most $(8n+2)2^{8n+1}(8n+3)^{8n}$. This bounds $M(J_n)$ from above. At each fixed $0<r<1$, the pole of the exponential moment generating function $re^s/(1-re^s)$ nearest zero is $u=-\log r$. As in (5) of the linked proof,
$$
                \tau_n(r)\sim e^{u/2}(8n)!\,u^{-8n-1}.
$$
The inequality $|J_n(r)|\le(1+r)^{\deg J_n} M(J_n)$ follows by factoring into linear factors. Taking $r=1/2$ proves (1). At rational $r=A/B$ in lowest terms the denominator of $\tau_n(r)$ divides $(B-A)^{8n+1}$, by homogenizing $J_n$ to degree $8n+1$. This gives the asserted numerator size.

There is a single integer $D\ge1$ for which $D^{n+1} n!a_n/\delta$ is integral for every $n$. To see this in the actual parameter choose an affine neighborhood of the origin, defined over a fixed number field, on which $G/\delta$ is a regular function and the invariant vector field $\partial_z$ acts on the coordinate ring. Clearing finitely many denominators gives a fixed finite-type integral model on which $D G/\delta$ and $D\partial_z$ are regular, after scaling generators and the evaluation at the origin if necessary. More explicitly one may take an affine open in a projective integral Weierstrass model over the integers with the chosen coefficient ring inverted at fixed primes, and invert a denominator of $G$ nonzero at the origin. Its generators and their invariant derivatives are rational functions regular on this affine open. Choose the model generated over the ring of integers by these finitely many functions, including the inverted denominator. Multiplying each generator by a fixed integer makes its evaluation at the origin integral without changing the generic affine ring. Multiplying $\partial_z$ by a common integer makes its images of these new generators integral polynomials in the same generators. After scaling $G/\delta$ once on this ring, iteration and evaluation at the origin prove the assertion. Rationality then descends it to $\mathbf Z$. It follows that the rational numerator of $a_n/\delta$ has logarithmic size at most $\log(n!)+O(n)$, proving the stated survival bound.

## A specialization with infinitely many primes of nonintegrality in the Néron coordinate

Take $r=1/2$ and let
$$
 f(t)=\frac1{\delta}\sum_{n\ge1}\frac{a_n}{\tau_n(1/2)}
                                  (\log_E t)^n .
$$
For **every** finite set $S$ of rational primes there is a prime $p\notin S$ for which $f(t)\notin\mathbf Z_p[[t]]$. This concerns one fixed rational specialization, with no hypothesis on any Tate–Shafarevich group.

Here $\tau_n(1/2)$ is a positive ordinary integer, by the denominator computation above. For any finite $S$, there are arbitrarily large positive multiples of six $n$ for which the valuations of $\tau_n(1/2)$ at all $p\in S$ are bounded by a constant depending on $S$. Fix a positive multiple of six $n_0$. At an odd $p$ take $n\to\infty$ through integers congruent to $n_0$ modulo $(p-1)p^h$, with $h\to\infty$. On $\mathbf Z_p$ there is a bounded measure giving the residue class $b+p^j\mathbf Z_p$, $0\le b<p^j$, mass $r^b/(1-r^{p^j})$ for $r=1/2$. These masses are compatible by finite geometric summation. The denominators are units since $r\not\equiv1\bmod p$. Its additive transform is $1/(1-r(1+u))$, by finite geometric summation and passage to the limit at $|u|_p<1$. Equivalently, integrating any polynomial restricted to a finite collection of residue classes gives the same rational number as its complex geometrically weighted sum on the corresponding nonnegative integers. This last statement follows by differentiation of the finite geometric generating functions on the residue classes; differentiation is in the additive exponential parameter at zero.

The functions $x^n$ converge uniformly on $\mathbf Z_p$ to $x^{n_0}$ on the units and to zero on $p\mathbf Z_p$. Apply this also at $x+1$. Thus the $p$-adic limit of $\tau_n(r)$ is a rational number whose real value is the sum over $a\ge0$ with weights $r^a$, using $(x^{n_0}-1)^4$ when $x=a$ or $a+1$ is a $p$-unit and the value $1$ when $p\mid x$. Every summand is nonnegative and there are strictly positive ones. The term at $a=0$ vanishes. This nonzero rational limit proves the required local bound.

At $p=2$ use even $n$. One has $P_n(-1-a)=P_n(a)$ and $P_n(0)=P_n(-1)=0$. Rational power-sum inversion thus gives $\tau_n(1/Z)=-Z\tau_n(Z)$: the inverted expansion is $-\sum_{a\ge0}P_n(-a)Z^a$. The $2$-adic expansion of $\tau_n(2)$ has a unique term of least valuation at $a=2$. Indeed each term with $a\ge2$ has an odd neighbor $b\ge3$ among $a,a+1$, with $v_2(b^n-1)\ge2+v_2n$, and equality holds for $b=3$. The factor $2^a$ then singles out $a=2$. In particular
$$
                  v_2(\tau_n(1/2))=11+4v_2n .
$$
Choosing the congruences for the finitely many odd primes together and taking $n\equiv n_0\bmod 2^h$ and $n\equiv0\bmod6$ proves the simultaneous assertion.

Enlarge $S$ by the prime divisors of $D$ and by the fixed bad primes. For the indicated sequence of $n$, the part of $\tau_n(1/2)$ supported outside $S$ has logarithmic size $8n\log n+O_S(n)$. The absolute value of the nonzero integer $D^{n+1}n!a_n/\delta$ has logarithm at most $n\log n+O(n)$. Therefore at some $p\notin S$,
$$
             v_p\big(n!a_n/(\delta\,\tau_n(1/2))\big)<0.            \tag{2}
$$
If $f(t)$ were integral at this prime, repeated application of the integral invariant derivation $(dt/dz)d/dt$ would give $\partial_z^n f(0)\in\mathbf Z_p$. That derivative is exactly the argument of (2). This proves the claim in the Néron lattice and avoids identifying additive Taylor integrality with Néron integrality.

The fixed specialization in (2) can lose Gauss integrality through the moving horizontal factors. The proof gives no prescribed splitting type at the primes supplied by (2), and no nonintegrality of the generic Gauss solution at those primes. In particular the existence of these genuine scalar denominators does not prove any new prime of finiteness for the original usual primary group.

There is a simple comparison over $\mathbf Q(Z)$. The nonpolynomial series
$$
            H(Z,z)=\sum_{n\ge0}\frac{z^n}{\prod_{k=1}^n(Z-k)^8}
$$
has integral coefficients at every rational vertical Gauss valuation, since each denominator is monic. At every complex $Z$ outside the positive integers its specialization is entire of order $1/8$, by Stirling's formula or the consecutive-factor product. In particular $H$ is transcendental over $\mathbf Q(Z,z)$: an algebraic entire function of $z$ is a polynomial, whereas all these specialized coefficients are nonzero; a putative algebraic identity would specialize nontrivially at all but finitely many parameters. This illustrates the role of rationality over a number field and the full set of places in [Bost–Chambert-Loir, Theorem 6.1](https://arxiv.org/pdf/math/0702593). For the actual operator, (1) and (2) measure a horizontal cost which persists in its original elliptic coefficients.
