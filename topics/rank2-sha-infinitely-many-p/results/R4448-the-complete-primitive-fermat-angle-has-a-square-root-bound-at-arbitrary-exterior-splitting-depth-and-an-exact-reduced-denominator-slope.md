# R4448 — The complete primitive Fermat angle has a square-root bound at arbitrary exterior splitting depth and an exact reduced denominator slope

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-complete-primitive-fermat-angle-has-a-square-root-bound-at-arbitrary-exterior-splitting-depth-and-an-exact-reduced-denominator-slope.md)。以下保留全部证明正文。

# The complete primitive Fermat angle has a square-root bound at arbitrary exterior splitting depth and an exact reduced denominator slope

Fix $q=19$ or $37$. Take the actual signed primitive shell in [the simultaneous primitive deletion](../notes/2026-12-14-simultaneous-primitive-deletion-and-archimedean-cancellation-for-the-original-signed-fermat-angular-sums.md). In that notation $R=S\cup\{11\}$, $P=\prod_{r\in R}r$, $n=P^{2j}$, $j=h+1\ge2$, $J=8j$, and $L=\operatorname{lcm}_{r\in R}((r+1)/6)$. The set $S$ satisfies the dyadic and old congruence conditions there. Use its original weight $w_\beta$ at each physical pair $\beta=(a_0,b_0)$, including both old $3$ corrections and the full old $q$ correspondence. Write $\rho_\beta=b_0\bar a_0/(\bar b_0a_0)$, $s_\beta=\rho_\beta^{6L}$, and $\delta=\sqrt{-3}$. Both coordinates of every surviving pair are units at each place in $R$.

For an **arbitrary** $m=3^a$, $a\ge2$, put $b=m/3$ and set
$$
 E_m(t)=t^{1-2b}\Phi_m(2t)
       =2^{2b}t\big(1+(2t)^{-b}+(2t)^{-2b}\big),\qquad
 H_m(t)=\frac{\operatorname{Tay}_{1}^{<J}(E_m(t)^J\log t)}{E_m(t)^J}.
$$
Here the polynomial in $t-1$ uses $\log 1=0$. Use the input $(H_m(s_\beta)-H_m(s_\beta^{-1}))/(12L)$ in the signed sum and multiply that sum by $D_1/\delta$, where $D_1=c_qL\operatorname{lcm}(1,\ldots,J-1)$ clears the old constants and $12$ as in the cited note. Denote the result by $I_m$. The antisymmetrized argument lies in $\delta\mathbf Q$, so $I_m\in\mathbf Q$.

* The unscaled signed sum retains the actual congruence $(-p)^jK_pC_{q,p}\bmod p^{2j}$ at each $p\in S$, with the original Rubin normalization and Hecke factor $K_p$ of the primitive deletion. At $11$ one has $v_{11}(I_m)=j+v_{11}(D_1)$. In particular every $I_m$ is nonzero.
* Uniformly in the splitting depth $a$ and in $j$, one has $\log(2+|I_m|)\le(1/2+o(1))\log n$ on the cited dyadic family. Every rational prime in its reduced denominator is $1\bmod 3^a$. There is no upper constraint on $a$ in terms of the shell.
* Fix the shell and combine all occurrences of each oriented label to write $I_m=\sum_{s\in\mathcal T}c_sH_m(s)$ with nonzero coefficients $c_s\in K=\mathbf Q(\sqrt{-3})$. Remove $s=1$, whose value vanishes. For the usual absolute logarithmic Weil height one has, as $b=3^{a-1}\to\infty$,
$$
           \log\operatorname{den}(I_m)
                    =2bJ\sum_{s\in\mathcal T}h(2s)+o_{n,J,L,q}(b).           \tag{1}
$$
This is the reduced rational denominator after every old-color and angular cancellation. The sum is strictly positive by the $11$ reading.

### All finite places

The expansion of $E_m(t)^J$ at $1$ has integral coefficients even for its negative Laurent powers. The coefficient of degree $i$ after multiplying by $\log t$ has denominator dividing $\operatorname{lcm}(1,\ldots,i)$. At a study place $r$, $s_\beta\equiv1\bmod r$. A zero of $\Phi_m(2s_\beta)$ would put the norm $4$ of a root of $3$-power order in the $3$-primary subgroup of $\mathbf F_r^\times$. Since $r\equiv-1\bmod3$, that subgroup is trivial and $4\ne1$ in $\mathbf F_r$. Thus $E_m(s_\beta)$ is a unit. The omitted Taylor coefficients give $v_r(H_m(s_\beta)-\log_r s_\beta)\ge J-\lfloor\log_rJ\rfloor-1$, by summing the tail at $v_r(s_\beta-1)\ge1$. The same holds at $s_\beta^{-1}$. Since $L$ is a unit at every marked place, the original primitive comparison proves all stated congruences.

If $v(s)\ne0$, the rational prime is split, and $2$ is a unit there. For $v(s)>0$, $v(E_m(s))=(1-2b)v(s)<0$ and the scaled Taylor numerator is integral. For $v(s)<0$, $v(E_m(s))=v(s)$, whereas the numerator has degree at most $J-1$. Thus all original nonunit angular poles are removed. For $v(s)=0$, a new pole can occur only at a zero of $\Phi_m(2s)$ in the residue field. At $2$ this polynomial reduces to one. At every other inert prime its norm gives the same contradiction $4=1$ as above. At the ramified prime $3$, $s=\rho^{6L}$ has reduction $1$ and $\Phi_m(-1)=1$. At a split prime $\ell\nmid6$ a zero requires the residue of $2s$ to have exact order $m$ in $\mathbf F_\ell^\times$. This proves the asserted support with no growing exceptional set.

### The complex estimate is independent of the splitting depth

On $3/4\le|t|\le5/4$ both $E_m/2^{2b}$ and its reciprocal are uniformly bounded: the sum of the two error terms has absolute value at most $(2/3)^3+(2/3)^6<1$. On a fixed disk about $1$ in that annulus apply Cauchy's estimate to $(E_m/2^{2b})^J\log t$. Its first $J$ coefficients are bounded by $C^J$ for an absolute constant after enlargement. On a narrower fixed annulus the normalized Taylor quotient $H_m$ is consequently bounded by $C_1^J$. Its Fourier series on the unit circle therefore satisfies
$$
     \sum_{k\in\mathbf Z}|\widehat H_m(k)|(1+|k|)\log(2+|k|)\ll C_2^J
$$
uniformly in $m$. The constant mode cancels under inversion. Frequency $k$ has physical frequency $12Lk$. The single-mode square-root bound of the cited primitive deletion, obtained from its one-dimensional left and right torus weights and a cutoff below every nonzero coordinate, costs $n^{1/2+o(1)}(1+12L|k|)\log(2+nL(|k|+1))$. Summing the Fourier series and using $\log L=o(X)$, $\log n\gg jX$, and $\log\operatorname{lcm}(1,\ldots,J)=O(J)$ proves the complex bound. The factor $2^{2b}$ was used only to estimate a quotient over $\mathbf C$.

### The true denominator after all cancellations

Fix the shell. Include all archimedean places, the divisors of $6$, all nonzero $c_s$, all labels, and the constant denominators in a fixed finite set $S_0$ (for labels include places where they are nonunits). Each $s\in\mathcal T$ is nontorsion, and a ratio of two distinct labels cannot be a root of unity. Indeed the labels are $6L$th powers in $K$, whose roots of unity have order dividing six. Put $z_s=2s$. All complex absolute values of $z_s$ equal $2$. With the standard normalized local weights the product formula gives
$$
       \sum_{v\notin S_0}n_v\log^+|\Phi_3(z_s^b)|_v^{-1}
                            =2b\,h(z_s)+O_{S_0}(1).                         \tag{2}
$$
At infinity the logarithm of the modulus is $2b\log2+O(1)$. At $|z_s|_v>1$ it is exactly $2b\log|z_s|_v$, and at $|z_s|_v<1$ it is zero. At any fixed unit place away from $3$ a zero in the residue field would require order $3b$, which eventually exceeds its multiplicative group order. The check at $3$ was given above.

We use Levin's Theorem 1.1 on gcds of coprime polynomial evaluations in a finitely generated subgroup of a torus. Provided the two polynomials do not both vanish at the origin, the logarithmic gcd is at most $\epsilon$ times the maximum coordinate height outside finitely many translates of proper subtori. For distinct $s,t$ take $\Phi_3(X),\Phi_3(Y)$ at $(z_s^b,z_t^b)$. A multiplicative relation modulo torsion on the two bases would, by their common complex absolute value $2$, have opposite exponents and make $s/t$ torsion. Thus each exceptional translate contains only finitely many such evaluations. The overlap of two different labels' denominator divisors costs $o(b)$.

For its own label $s$, the Taylor numerator is the evaluation of a fixed nonzero polynomial $P_s(Y,B)$ at $(2^b,b)$. In fact
$$
 E_m(t)^J=\sum_{k=0}^{2J}d_k(2^b)^{2J-k}t^{J-kb},
       \qquad \sum_kd_kx^k=(1+x+x^2)^J.
$$
The coefficient of $(t-1)^i$ in $t^{J-kb}\log t$ is $\left.\partial_u\binom ui\right|_{u=J-kb}$. The coefficient of $Y^{2J-1}B^{J-2}$ in $P_s$ is a nonzero rational multiple of $(s-1)^{J-1}$, from $k=1$ and $i=J-1$. Now use Levin's theorem for the coprime polynomials $\Phi_3(X),P_s(Y,B)$ at $(z_s^b,2^b,b)$. All coordinates are $S_0$-units, since $b=3^{a-1}$. Their maximum height is $O(b)$. Any exceptional character relation infinitely often would give $(z_s^u2^v)^bb^w=c$ on that subsequence. Taking complex absolute values forces $u+v=0$ and $w=0$; then nontorsion of $s$ forces $u=v=0$. The self-cancellation therefore costs $o(b)$.

Outside $S_0$, the remaining factors $s^{1-2b}$ and $c_s$ are units. For a fixed $J$, taking the $J$th power of a denominator increases each preceding gcd loss by at most a factor $J$. After self-cancellation, at a place with a unique largest pole that pole survives addition. The sum of the smaller orders is at most the sum of the pairwise minima. At a place with a tie for largest order, twice the sum of all pairwise minima bounds even the sum of all orders there. Thus all further loss from adding the labels is $o(b)$. There is eventually no pole in the fixed set $S_0$ by the support condition already established. Summing (2) now proves (1), since $I_m$ is rational.

The [earlier thin-progression series](../notes/2026-12-14-one-complex-unit-disc-series-has-the-exact-inert-radii-of-the-two-original-fermat-derivatives-and-split-denominators-in-an-arbitrarily-thin-progression.md) changes a function of a completed norm-one product. The new test acts separately at every physical quaternion in the original primitive sum. It preserves the simultaneous study readings, with a square-root complex bound independent of how far the permitted exterior primes are moved. Formula (1) gives the cost for that same sum when the exterior modulus grows at a fixed shell. Its error is not uniform in growing shells, and it leaves open nonvanishing of an original Rubin derivative at infinitely many primes.

[Levin, Invent. Math. 215 (2019), Theorem 1.1](https://doi.org/10.1007/s00222-018-0831-z) · [The fixed-polynomial theorem as stated in Theorem 1.1 of *Greatest common divisors with moving targets*](https://arxiv.org/pdf/1902.09109).
