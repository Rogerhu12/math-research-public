# A uniform sieve for varying Pell fields and varying ramification

Let $E/\mathbf Q$ be non-CM with integral cube invariant $J=t^3$ and with the projective image at four in a nonsplit Cartan normalizer. Let $p$ be an actual nonsplit-normalizer prime, and use $K,K_3,D,V$ as in [the ramification calculation](R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ.md). Thus $V$ is the product of the primes above three in size where the three quadratic ramification indicators are not all equal.

**Theorem.** The number of distinct pairs $(J,p)$ with
$$
               P\le p<2P,\qquad V\le p^{3/200}
$$
is $O(P^{99/100})$ as $P\to\infty$, with an absolute constant. There is no imposed bound on any of the three discriminants or the common ramification. This is a counting result allowing the underlying discriminants, the sets of differing primes and the Pell fields all to vary. It leaves the problem of individual outliers open.

## 1. A uniform supply of large prime periods

We prove an estimate that permits both splitting types. Let $\chi$ be a primitive quadratic character of conductor $f\le Z^{0.025}$. Then
$$
 \#\{q\le Z\text{ prime},\ q\nmid f:
         q-\chi(q)\text{ has a prime divisor }> Z^{0.55}\}
                                      \gg Z/\log Z .                  \tag{1}
$$
The implicit constant and lower threshold on $Z$ are absolute.

We give the needed mean estimate first. In the range $Z^{0.01}<\ell\le Z^{0.499}$ of prime moduli coprime to $f$, for $\theta=1$ or $\chi$, we have
$$
 \sum_\ell\frac1{\ell-1}\sum_{\psi\bmod\ell,\ \psi\ne1}
          \left|\sum_{n\le Z}\Lambda(n)\theta(n)\psi(n)\right|
                                        \ll Z^{1-0.0005}.            \tag{2}
$$
Here $\Lambda$ is von Mangoldt's function. For completeness split into dyadic $\ell\asymp L$. With $U=Z^{0.05}$ the exact convolution identity
$$
 \Lambda=\Lambda_{\le U}+\mu_{\le U}*\log
      -\mu_{\le U}*1*\Lambda_{\le U}
      +(\mu_{>U}*1)*\Lambda_{>U}
$$
follows from $\mu*1$ being the convolution identity. The short term and the next two terms together cost
$$
 \ll L\big(U+U^2\sqrt{Lf}\big)(\log Z)^{O(1)}.
$$
Indeed $\psi\theta$ is nonprincipal primitive of conductor $\ell$ or $\ell f$, so the free variable in the two convolutions uses Pólya–Vinogradov and partial summation. This bound is $O(Z^{0.87})$ for large $Z$.

For the last term use rectangles $m\asymp M,n\asymp N$, both variables $>U$, $MN\ll Z$, with coefficients $(\mu_{>U}*1)(m)\theta(m)$ and $\Lambda_{>U}(n)\theta(n)$. Their squared sums are $O(M(\log Z)^{O(1)})$ and $O(N(\log Z)^{O(1)})$ by the elementary divisor-square bound. The condition $mn\le Z$ costs at most logarithmic factors in separating variables: use truncated Perron at $\lfloor Z\rfloor+1/2$ with real part $1/\log Z$ and height $Z^{10}$. The pointwise cutoff error is $O(Z^{-9})$ since $mn$ is integral and $mn\ll Z$. The imaginary powers on each side preserve the squared sums. Cauchy–Schwarz and the classical multiplicative large sieve for primitive characters give for each rectangle, up to powers of $\log Z$,
$$
 \frac{\sqrt{MN(M+L^2)(N+L^2)}}L
 \ll Z/L+Z/\sqrt U +L\sqrt Z .
$$
Here the twist $\theta$ stays in the coefficients. For example the multiplicative sieve bound with factor $O(M+L^2)$ follows by the primitive Gauss sum identity, orthogonality on the reduced residues and the additive sieve at fractions of denominators at most $2L$ as proved in [the fixed-field sieve, §3](R2119-a-power-saving-for-the-number-of-exceptional-primes-in-the-seven-pell-neighbourhoods.md). The last displayed bound is $O(Z^{0.999})$, absorbing all logarithms into (2).

For primes $q\nmid f$ the condition $\ell\mid q-\chi(q)$ has indicator
$$
 \tfrac12(1_{q\equiv1}+1_{q\equiv-1})
 +\tfrac12\chi(q)(1_{q\equiv1}-1_{q\equiv-1})
$$
where both congruences are modulo $\ell$. In its character expansion the principal coefficient is $1/(\ell-1)$ and the twisted principal coefficient is zero. By (2), positivity when passing from prime powers to primes, and the prime number theorem, the contribution of the middle range to $\sum_{q\le Z,\ q\nmid f}\log(q-\chi(q))$, counting each such $\log\ell$ once per $q$, is at most
$$
                      (0.489+o(1)) Z .
$$
Indeed discard $q<Z/(\log Z)^3$ at cost $o(Z)$, divide the $\Lambda$ weights by $(1-o(1))\log Z$, and use $\sum \log\ell/(\ell-1)=(0.489+o(1))\log Z$ on this range. Any omitted $\ell\mid f$ in this range cost $o(Z)$ even by counting integers in the two progressions, since their total logarithm is at most $\log f$.

Higher powers contribute $o(Z)$ uniformly by comparison with both $q-1,q+1$ and the convergent series $\sum_{\ell,a\ge2}(\log\ell)/\ell^a$, as for the fixed-field sieve. For $\ell\le Z^{0.01}$ and $Z^{0.499}<\ell\le Z^{0.55}$ use Brun–Titchmarsh for both progressions and partial summation. The combined upper bound, divided by $Z$, is
$$
                     4\log(1/0.99)+4\log(0.501/0.45)+o(1).
$$
Adding $0.489$ gives less than $0.97$. The total logarithmic weight is $(1+o(1))Z$, proving (1).

## 2. Reduction to one integer in a variable quadratic order

Take $W=(2P)^{3/200}$ and use
$$
  s\in\mathbf Z,\quad t=4s(4-s^3),\quad x=s+1,\quad
  x^2+2=d w^2,\quad [h]=[K][K_3],\quad [K_3]=[-3Q(s)],
 \qquad Q(s)=s^2(s-1)^2-6s+9.
$$
Here $d,h$ are positive squarefree integers and $w>0$. By §1 of the ramification calculation the prime support of $dh$ outside $2,3$ is exactly that of $V$. Thus $d,h\le6W$ and the number of possible pairs $d,h$ is
$$
                \ll \sum_{v\le W}3^{\omega(v)}
                    \ll W(\log(2W))^2,
$$
by the ternary divisor function and harmonic summation.

Fix one such pair admitting solutions. We have $d>1$ by the difference of squares. Let $\epsilon>1$ generate the positive norm-one units of $\mathbf Z[\sqrt d]$. Then
$$
                1\ll\log\epsilon\ll\sqrt d\log(2d).
$$
Indeed the sixth power of the ordinary fundamental unit belongs to this order and has norm one. When the index is two this follows by reduction modulo two in the maximal order, where the unit group has order at most three. Use the quadratic class number formula. For $y=x+w\sqrt d$ the number $y^2/2=x^2+1+xw\sqrt d$ is a positive norm-one unit. Write $y^2/2=\epsilon^j$. If $d\ne2$ then $j$ must be odd, since otherwise $\sqrt2\in\mathbf Q(\sqrt d)$. If $d=2$, then $y/\sqrt2$ is a positive norm-one unit (as $x$ is even), so $j$ is even. Thus all solutions lie on a single orbit
$$
            y=\alpha\epsilon^n,\qquad j=2n+\delta,\qquad
            \alpha=\sqrt{2\epsilon^\delta}\in\mathbf Z[\sqrt d],
$$
where $\delta=0$ for $d=2$ and $1$ otherwise. Membership and norm $-2$ of $\alpha$ follow by dividing any one solution by $\epsilon^n$.

For $H=\log|J|$ large, uniformly
$$
         H=6|j|\log\epsilon+O(e^{-H/12})
$$
by the exact formula $|x|=(\epsilon^{|j|/2}-\epsilon^{-|j|/2})/\sqrt2$. In [the mixed Siegel unit proof](R2119-a-polynomial-upper-bound-for-all-seven-original-pell-neighbourhoods-by-mixed-siegel-units.md) §§1–2 the seven-row restriction is only used to identify the quadratic character. With these general data take $N=12p$ for $p\equiv1\bmod4$ and $N=3p$ for $p\equiv3\bmod4$. The character has square class $[dp]$ or $[3hp]$, respectively, by $[D][K_3]=[3d]$ and $[K][K_3]=[h]$. Write $R$ for the corresponding real quadratic regulator, so $R\ll\sqrt{PW}\log P$. The field is distinct from $\mathbf Q(\sqrt d)$ since $p>6W$ is ramified only in the former. For $H\ge Cp\log p$, the same product estimate gives
$$
    0<\left|mR-6B\,|j|\log\epsilon\right|\ll p^3 e^{-H/N}
$$
where $m$ is a positive integer and $B$ is $96(p^2-1)$ or $8(p^2-1)$, respectively. Nonvanishing follows from the distinct fields. Both coefficients are $O(p^2(1+H))$, so the same Baker–Wüstholz bound, now retaining the second height, gives
$$
              H\ll p R(\log\epsilon)\log(p(2+H)).
$$
Consequently $H\ll P^4$ by monotonicity, and division by $\log\epsilon$ gives, also below the threshold,
$$
        |n|\le M=C_0 P^{3/2} W^{1/2}(\log P)^2.                       \tag{3}
$$
The cancellation of the moving Pell regulator here is important.

## 3. Both reduction types and the final sieve

Let $Z=M^{20/31}$, so for large $P$ we have $Z<P$ and $d,h\le Z^{0.02}$. Apply (1) with the character of $\mathbf Q(\sqrt d)$, whose conductor is at most $4d$. Ignore $q\mid6dh$. For the remaining primes put
$$
          q-\chi(q)=c\ell,\quad \ell>Z^{0.55}\text{ prime},
                  \quad c\le 2 Z^{0.45}.
$$
The norm-one group in the reduced quadratic algebra is cyclic of order $q-\chi(q)$, both for the split algebra and for the field. If $\epsilon^c$ fails to have order $\ell$, it equals one there. Discard such primes using the integer norms of $\epsilon^c-1$, whose total absolute logarithmic size summed over all these positive $c$ is
$$
                   O(Z^{0.90}\sqrt d\log(2d))=o(Z/\log Z).
$$
Harmonic summation gives a fixed $c$ and $\gg Z/(c\log^2 Z)$ distinct $\ell$, allowing for at most two possible $q$ per $\ell$.

For fixed $n=r+cm$ the reduction of $y$ as $m$ runs modulo $\ell$ lies on the coset parametrized by $a z^c$, with $a=\alpha\epsilon^r$ of norm $-2$ and $z$ in the norm-one group. Each element occurs once in $m$ and $c$ times in $z$. The character sum for $-3hQ(x-1)$ on this coset is $O(\sqrt q)$ also in the inert case. In detail, the norm-one torus has smooth projective completion a genus-zero conic with a rational point, with at most two points removed. The rational function on it given by
$$
             -3hQ\left(\tfrac12\operatorname{Tr}(a z^c)-1\right)
$$
has exactly $8c$ simple geometric zeros and only even poles. Indeed after base change the trace is $a z^c-2/(a z^c)$ in one multiplicative coordinate, so this is the same discriminant and resultant check as in §2 of the fixed-field sieve. The double cover adjoining its square root has genus $4c-1$ by Riemann–Hurwitz. Hasse–Weil counts points on the smooth completion up to $O(c\sqrt q)$, and removing the points above the boundary changes the count by $O(1)$. Division by $c$ gives the claim.

Since $\sqrt q\log q=o(\ell)$ uniformly, the trace-zero argument and supersingular count in the fixed-field sieve exclude at least a quarter of the residues of $m$ at every such $\ell$. The degree of the invariant map is still $24$ geometrically. Applying its additive sieve proof to these primes with $\ell\le 2Z/c$ gives at most
$$
             O\big((Z+Mc/Z)\log^2 Z\big)=O(M^{20/31}\log^2 M)
$$
exponents for these $d,h$. For a fixed exponent the field $K$ is fixed by $[-3hQ(s)]$. The graph isogeny argument of §4 there gives $O(1)$ coefficient primes in $[P,2P)$ since $H\ll P^4$ and $[K:\mathbf Q]=2$, with constants independent of $d,h$. Thus the total count is at most
$$
          O\big(W\log^2(2W) M^{20/31}\log^2 M\big)
                  \ll P^{99/100}
$$
by (3), since $3/200+(3/2+3/400)\,20/31<99/100$.
