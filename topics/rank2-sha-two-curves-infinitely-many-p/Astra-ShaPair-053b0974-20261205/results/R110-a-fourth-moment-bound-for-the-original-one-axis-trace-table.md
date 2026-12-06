# R110. A fourth-moment bound for the original one-axis trace table

**Proved intermediate result.** The complete physical correlation table is fixed before choosing any study prime. The new mean-square bound does not assert horizontal nonvanishing.

Let $Q=N\lambda\equiv17\bmod24$ be a good split auxiliary prime and $U=(\mathbf Z[i]/\lambda)^\times$. We use the fixed simple-pole trace-one construction of [the fixed trace-one supplement](R109-supplement-a-fixed-trace-one-function-and-integral-moment-lifts.md). In its notation

$$

 C_{d,Q}(u)=-\frac{A D_d}{\lambda}
        \sum_{t\in U}h(tT_\lambda)F_d(utT_\lambda)\ \in\mathbf Z[i],
 \qquad d=137,219 .

$$

Here $h=(3x^4+1)/(3x^4-6x^2-1)$, the $F_d$ are the original marked logarithmic derivatives with their fixed twist removed, and all old clearing factors are independent of $Q$. For each $\epsilon>0$,

$$

          \sum_{u\in U}|C_{d,Q}(u)|^2\ll_\epsilon Q^{1+\epsilon}.         \tag{1}

$$

This bounds the entire physical table before choosing a study prime. It allows common lifts of the actual residue weights giving simultaneous representatives of size $M Q^{1/2+\epsilon}$ for the two curves, where $M$ is the retained part of $(Q-1)/4$. The principal residue itself can still be zero.

**An estimate on a Gaussian torsion grid.** Normalize the complex period to one, so the torus is $\mathbf C/\mathcal O$ with $\mathcal O=\mathbf Z[i]$. A change of primitive $T_\lambda$ permutes the labels multiplicatively and has no effect on the absolute values below. For any fixed elliptic function $f$ with only simple poles at torsion points of bounded order, regular at the nonzero points of $E[\lambda]$, put

$$

                 A_f(\chi)=\sum_{t\in U}\chi(t)f(t/\lambda).

$$

We prove

$$

                  \sum_{\chi\ne1}|A_f(\chi)|^4\ll_{f,\epsilon}Q^{3+\epsilon}.
                                                                         \tag{2}

$$

The exclusion of the trivial character matters for a function with nonzero mean. Its contribution for our final correlation is dealt with separately.

Give the square torus Euclidean area one and write $H_\sigma$ for convolution with the periodized Gaussian $\sigma^{-2}e^{-\pi |z|^2/\sigma^2}$. For representatives $s$ of the poles and complex residues $r_s$, the following exact decomposition holds away from the poles:

$$

 f(z)=(H_\sigma f)(z)+
       \sum_s r_s\sum_{\ell\in\mathcal O}
          \frac{\exp(-\pi|z+\ell-s|^2/\sigma^2)}{z+\ell-s}.             \tag{3}

$$

Indeed $\partial_{\bar z}(e^{-\pi|z|^2/\sigma^2}/z)=\pi\delta_0-\pi\sigma^{-2}e^{-\pi|z|^2/\sigma^2}$ as distributions. Thus the difference of the two sides of (3) is a globally holomorphic distribution on the torus and hence constant, as is also seen by taking its nonzero Fourier coefficients. It has zero average because the cutoff kernel has zero integral by oddness. All functions are locally integrable even at a simple pole.

Choose $\sigma=Q^{-1/4}$. Let $A>0$ be a fixed integer with $As\in\mathcal O$ for every pole and assume $\lambda\nmid A$. For the second summand in (3), put $x=A(t+\lambda(\ell-s))$. It satisfies $x\equiv At\bmod\lambda$, and an old congruence $x\equiv-A\lambda s\bmod A$. As $t,\ell$ run over the indicated labels and lattice lifts this accounts exactly once for every $x$ in the prescribed class coprime to $\lambda$. Thus this part of $A_f(\chi)$ is a fixed finite sum of multiplicative character polynomials in $x\bmod\lambda$, up to factors $\chi(A)^{-1}$, with coefficient bound

$$

             |b_x|\ll_f\frac{\sqrt Q}{|x|}\,
                         \exp(-c_f |x|^2/\sqrt Q),\quad x\ne0.

$$

For the first summand the Fourier coefficient at $k\in\mathcal O\setminus\{0\}$ is $\hat f(k)e^{-\pi|k|^2/\sqrt Q}$. The distributional equation $\partial_{\bar z}f=\pi\sum_s r_s\delta_s$ implies $|\hat f(k)|\ll_f1/|k|$. The constant term sums to zero for $\chi\ne1$. The additive character on the grid attached to $k$ is $t\mapsto \exp(2\pi i\,\mathrm{Re}(\bar k t/\lambda))$. It is indexed by $\bar k\bmod\lambda$, using as reference the nontrivial additive character corresponding to $k=1$. A zero index contributes zero. The finite-field Gauss sum at a nonzero index is a constant of absolute value $\sqrt Q$ times $\bar\chi(\bar k)$. The size follows by squaring the Gauss sum and using additive orthogonality. Renaming $x=\bar k$ gives a second character polynomial with the same coefficient bound; the normalized Gauss phase may depend on $\chi$ but has absolute value one. This accounts for the actual dual orientation even when $\lambda\ne\bar\lambda$.

Truncate both Gaussian sums at $R=Q^{1/4}\log Q$. The tails are $O_{f,B}(Q^{-B})$ for every fixed $B$, uniformly in $\chi$, by summing the coefficient bounds over $\mathcal O$. Each remaining polynomial $S(\chi)$ has $\sum|b_x|^2\ll_f Q\log Q$. Orthogonality gives

$$

 \frac1{Q-1}\sum_{\chi}|S(\chi)|^4=
 \sum_{v\in U}\left|\sum_{xy\equiv v\bmod\lambda} b_xb_y\right|^2 .

$$

For each $v$, the Gaussian products $n=xy$ lie in a disk of radius $R^2$; different products in the same class are spaced by at least $\sqrt Q$. There are $O(1+R^4/Q)=O(1+\log^4 Q)$ such products. Each nonzero Gaussian integer of norm at most $R^4$ has $O_\epsilon(Q^\epsilon)$ ordered Gaussian factorizations, by unique factorization: up to the four units their number is $\prod_{\mathfrak p^e\Vert(n)}(e+1)$, and the finitely many small primes can be absorbed in the constant of the usual elementary divisor bound. Cauchy–Schwarz within each class, followed by summing over $v$, bounds the right side by $O_{\epsilon,f}(Q^{2+\epsilon})$, absorbing logarithms into $\epsilon$. Adding the finite old terms of (3) and the dual term now proves (2).

**Back on the original trace.** Multiplicative Parseval gives the exact identity

$$

 \sum_{u\in U}|C_{d,Q}(u)|^2
 =\frac{|AD_d|^2}{Q(Q-1)}
       \sum_\chi |A_h(\bar\chi)|^2|A_{F_d}(\chi)|^2 .

$$

At the trivial character the second factor is zero: the full one-axis trace is a multiple of $F_d(O)=0$ by the marked distribution, and removing the origin still gives zero. The trace of $h$ over the nonzero grid is $-1$. For every other character use Cauchy–Schwarz on the character sum and (2) separately for the two fixed simple-pole functions. This proves (1). In particular $Q^{-1}\sum|C_{d,Q}|^2\ll_\epsilon Q^\epsilon$; it is a mean-square estimate, not a uniform finite alphabet.

For the original degree $e=2$, or $e=3$ when the lower readings vanish, fix the generating discrete logarithm $j(t)$ and one retained modulus $M\mid(Q-1)/4$. Choose for each $t$ one of the two adjacent integer lifts of $j(t)^e\bmod M$ bracketing zero, independently with probabilities giving mean zero (choose zero for the zero residue). Each lift $w_t$ has variance $\le M^2/4$. Every sum $Z_{d,e}=\sum_t w_t C_{d,Q}(t)$ represents the exact scaled residue stated in the trace-one construction, whatever the choices. Independence and (1) give $\mathbb E|Z_{d,e}|^2\ll_\epsilon M^2Q^{1+\epsilon}$. Selecting one outcome for the sum of the two squared norms gives common weights for both original rows and $\max_d |Z_{d,e}|\ll_\epsilon MQ^{1/2+\epsilon}$. One may also group weights by the four unit orbits; Cauchy–Schwarz on each orbit costs a fixed factor. This construction bounds representatives attached to the same physical angular table. The established badness divisibility is by $M$; the square-root excess and the possibility of a zero residue remain.