# One sequence of positive rational approximations to the inverse circular period converges at split primes to actual Fourier quotients with rational Hermitian norm

Use the [adjacent critical ratio](2026-12-13-the-adjacent-critical-ratio-is-a-positive-rational-approximation-to-the-inverse-circular-period-and-reads-the-primitive-numerator-when-its-opposite-test-is-a-unit.md) $Q_n$. Let $p=\pi\bar\pi$ be sufficiently large ordinary for the original curve, work at the place over $\bar\pi$ and choose a generator $S$ of the connected $E[\bar\pi]$. Write $\theta$ for the character of $\mathbf F_p^\times$ tautological at this place. For the actual functions $D=\partial G$ and $B$ put
$$
 \Xi_p=\frac{\sum_{a\ne0}\theta(a)D([a]S)}
                  {f\sum_{a\ne0}\theta(a)B([a]S)},\qquad f=90 .
$$
Both sums are nonzero. The scalar is independent of $S$, belongs to $\mathbf Q(\mu_{p-1})$, and satisfies the exact identities
$$
       \Xi_p\overline{\Xi_p}=p/f^2,\qquad
                  v_{\lambda^c}(\Xi_p)=m-t .                          \tag{1}
$$
Here $m$ is the valuation of the true positive-weight unit moment of $G$ at this connected place and $t$ is the complement $v_{\lambda^c}D^\pi_\omega$ on the opposite étale line, as in the [interchanged table](2026-12-13-a-real-two-coordinate-descent-and-a-single-original-fourier-row-recover-every-truncated-valuation-of-the-marked-ordinary-moment-at-both-conjugate-primes.md). In particular every complex conjugate has modulus $\sqrt p/f$; no integrality of this ratio at external primes is assumed.

Take $h\ge1$ and any positive $r\ge h$ with
$$
                r\equiv-1\bmod(p-1),\qquad r\equiv0\bmod p^{h-1}.
$$
Then $r\equiv5\bmod6$. For $h>t$ and $h\ge2$ one has
$$
 v_{\lambda^c}\big((r+1)Q_{r+2}-\Xi_p\big)
                    \ge h-t+\min(0,m-t),\qquad
 v_{\lambda^c}(Q_{r+2}-\Xi_p)
           \ge\min\{h-t+\min(0,m-t),\,h-1+m-t\}.                     \tag{2}
$$
The second formula (2) is the bound for the unscaled rational. In particular $r=(p-2)p^{h-1}$ gives $Q_{r+2}\to\Xi_p$ while the same positive rationals converge in $\mathbf R$ to $\sqrt3/(2\pi_{\rm real})$. The whole valuation $t$ is recovered without a unit hypothesis:
$$
                  \min(t,h)=\min(v_{\lambda^c}(b_r),h).               \tag{3}
$$

## The old companion is integral on the entire connected disc

In the [two fixed hypergeometric series](2026-12-13-a-single-low-weight-old-companion-gives-both-hypergeometric-coefficient-truncations-of-the-rational-adjacent-critical-ratio-at-the-moving-prime.md), $B_{\rm hol}=f\zeta G+R$ and $w\zeta=\sum_k g_k v^k/(1-6k)$, $v=w^6$, $g_k=(-225/4)^k\binom{2k}{k}$. For $p\equiv1\bmod6$ the entire latter series is $p$-integral. Indeed if $p^a\mid6k-1$, then $k\bmod p^a=(5p^a+1)/6$. With $d=5(p-1)/6$ its base-$p$ digits are $d+1,d,\ldots,d$, each above the halfway point. Adding $k$ to itself has at least $a$ carries, so the binomial coefficient removes the full denominator. Since $G$ vanishes to order six, $B_{\rm hol}$ is consequently integral as a formal function. Passing to an integral multiplicative coordinate gives its bounded Amice measure $\nu_B$. The reference curve and finitely many old denominators only exclude finitely many primes.

At every nonzero connected $p$-power torsion point $S$ the convergent formal zeta equals the algebraic completed zeta used in the true value $B(S)$. The formal meromorphic zeta satisfies the same rational addition formula, by its characteristic-zero germ and convergence on the open disc. For a point of finite order $n$, iterating this identity to $[n-1]S=-S$, using the tangent once when necessary, determines $n$ times the odd zeta value by the same algebraic chord expression on both sides. Division by $n$ is valid in characteristic zero. This justification does not evaluate an elliptic logarithm at a pole.

## The exact ratio and its simultaneous specializations

Let $\eta$ be the differential unit in $\partial=\eta(1+s)d/ds$, set $\zeta_S=1+s(S)$, and use the same multiplicative marking for both Amice measures. On summing their series with weight $\theta(a)$, the usual finite Gauss identity gives
$$
 \begin{aligned}
 D_\theta(S)&=\eta\tau_{\zeta_S}(\theta) M,\qquad
          M=\int_{\mathbf Z_p^\times}\langle x\rangle\,d\nu_G(x),\\
 B_\theta(S)&=\tau_{\zeta_S}(\theta) C,\qquad
          C=\int_{\mathbf Z_p^\times}\theta(x)^{-1}\,d\nu_B(x).
 \end{aligned}
$$
The common Gauss sum cancels. The [exact opposite Fourier law](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md) gives $|B_\theta|=p^{-1/2}|D_\theta|$ at every complex embedding, and nonvanishing of the marked derivative follows from the genuine angular Hecke value at one. A Galois automorphism over $K(\mu_{p-1})$ changes $S$ by the same scalar in both resolvents; their ratio is fixed. Since $K\subset\mathbf Q(\mu_{p-1})$, this proves the field and norm assertions. The opposite formula at this place gives $v(B_\theta)=1-1/(p-1)+t$, whereas the common Gauss sum has valuation $1-1/(p-1)$. Thus $v(C)=t$, $v(M)=m$, and $\Xi_p=\eta M/(fC)$ gives (1).

For the given exponents, nonunit moments of orders $r,r+1$ are zero modulo $p^h$. On units, $x^r\equiv\theta(x)^{-1}$ and $x^{r+1}\equiv\langle x\rangle$ modulo $p^h$. Hence $C_r=\int x^r d\nu_B$ and $M_{r+1}=\int x^{r+1}d\nu_G$ agree with $C,M$ to that precision. The [low-weight formula](2026-12-13-a-single-low-weight-old-companion-gives-both-hypergeometric-coefficient-truncations-of-the-rational-adjacent-critical-ratio-at-the-moving-prime.md) gives exactly
$$
       b_r=(\eta/f)^r C_r,\qquad
        (r+1)Q_{r+2}=\frac{\eta}{f}\frac{M_{r+1}}{C_r}.
$$
This proves (3). For $h>t$ the denominator $C_r$ has valuation $t$. Subtracting the two quotients gives the first bound in (2). When $h\ge2$, $r+1$ is a unit and its inverse differs from one by an element of valuation at least $h-1$. This gives the second bound.

One sequence can realize these limits at every prime in a finite set of ordinary primes for which no member divides another member minus one. Indeed the CRT conditions $r\equiv-1\bmod\operatorname{lcm}_{p}(p-1)$ and $r\equiv0\bmod\prod_p p^{h-1}$ are then compatible. Choose such positive $r$ tending to infinity with $h$. This proves simultaneous convergence at the prescribed embeddings and at the real place. It does not force the marked difference $m-t$ or either of its two original valuations at infinitely many primes.
