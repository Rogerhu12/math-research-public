# A strictly shorter simultaneous witness for a bounded number of rotation signs

Let $M=\mathbf Q(\sqrt{-3})$. Use the products $T,V,H,P,P_M$ as in [the mixed-sign correction theorem](R2119-short-split-primes-correct-arbitrarily-many-rotation-signs.md). Write $I=\mathbf Q(i)$, and let $P_I$ denote the analogous Gaussian product, where either empty subproduct is interpreted as one.
 **Theorem (proved).** Assume $E$ is non-CM, $J$ is a noncube, the number of independent rotation signs of the selected product is at most a fixed integer $r$, and $\max(P_M,P_I)\ge P^\kappa$ for fixed $\kappa>0$. There exists $b=b(r,\kappa)>0$ such that
$$
                              VT\gg_{r,\kappa} P^{2+b}.              \tag{1}
$$
Here $V$ has arbitrary size. As in [the positive logarithmic convolution argument](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md), the proof is by compactness and does not give numerically explicit constants. More generally it uses only a fixed-density small-prime minorant for the positive ternary rotation series on a range $q\le H^\eta$ for some fixed $\eta>0$.

**Positive and twisted series.** Use the [one octahedral positive series theorem](R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md). Write $G$ for the multiquadratic sign group, $c$ for complex conjugation, $a(n)$ for the nonnegative coefficients of the Artin series $1\oplus\rho$ of the true projective ternary $S_4$-field after deleting all primes of $6VTP$, and $R$ for its simple pole residue. For each undeleted $n$ write $g(n)$ for its sign Frobenius product in $G$. Unconditionally and uniformly, $P\ll H^2$ for sufficiently large $H$ by that theorem. We may also assume $H\le P^3$ or (1) already holds with $b<1$. The effective lower bound for $L(1,\rho)$ from [R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) and the polynomials of the additional deletions give $R\gg 1/(\log H)^C$ effectively for an absolute $C$. The imprimitive twists by characters of $G$ have conductor $O(H^2)$ before deletions. Indeed at every ramified prime of $V$ outside six the two eigenspaces of inertia on $1\oplus\rho$ both have dimension two, so a quadratic twist preserves the conductor exponent two. At primes of $T$ the signs are unramified. Every nontrivial twist is entire, by the nontrivial twist of the linear factor and the cubic-field Hecke induction of the rotation factor. Fixed group rank bounds the number of terms when using character orthogonality.

Set $L=\log H$. From the conductor bound and the degree-four Hecke functional equations, the positive measures
$$
 \mu_u=\frac1{RL}\sum_{g(n)=u}\frac{a(n)}n\,\delta_{\log n/L},
                             \qquad u\in G,
$$
converge vaguely to $dt/|G|$ on $(1,\infty)$ along sequences with $H\to\infty$ and fixed $G$. Here and below the measures live on $[0,\infty)$, and vague convergence on the whole half-line is first taken along a subsequence.

For details of the assertion away from the transition let $1<t_0<t_1$. On each dyadic block $n\asymp X$ with $H^{t_0}\ll X\ll H^{t_1}$ apply Mellin inversion with a fixed smooth multiplicative partition of unity to the function $w(n/X)f((\log n)/L)/(n/X)$ for $f\in C_c^\infty((t_0,t_1))$. All required derivatives are uniformly bounded. On $\Re s=1/2$ the primitive degree-four functions are $O_\epsilon(H^{1/2+\epsilon}(1+|t|)^B)$ and the finite deletions there cost $H^{o(1)}$. The error per block after weighting by $1/n$ is $O(H^{1/2+\epsilon}X^{-1/2})$; there are $O(L)$ blocks. The pole of the trivial twist supplies $R\int f((\log x)/L)\,dx/x$ after summing the partition, with orthogonality factor $1/|G|$. This proves the stated convergence.

**Tightness and no atom at the origin.** Write $A=\sum a(n)n^{-s}$. Uniformly $A(1+1/L)\ll RL$ by the near-one bound in R2040 and [the short split-prime theorem](R2119-strict-second-and-eighth-powers-for-the-entire-eisenstein-product.md); the additional Euler deletion changes this comparison by a bounded factor, since the logarithmic derivatives of its polynomials near one sum to $O((\log\log H)^2)$. Thus $\sum_u\mu_u([0,T_0])\ll_{T_0}1$ for every fixed $T_0$. If $P_M\ge P^\kappa$, by that theorem every undeleted prime $q\equiv1\pmod3$ with $q<H^{\eta}$ has $a(q)\ge1$, for some fixed $\eta=\eta(\kappa)>0$ since $P_M\ge H^{\kappa/3}$. The local argument at potentially good reduction applies to every Frobenius lift, and the Tate criterion excludes a pole in this short split range. These are the local assertions of the mixed-sign correction theorem.

If instead $P_I\ge P^\kappa$, take the progression $q\equiv5\bmod12$ in the same range, shrinking $\eta$ to ensure $4q^6<P_I$. The Tate exclusion and twelfth-power calculation apply over $I$ by [the ratio theorem, §1](R2119-simultaneous-rational-twists-at-the-eisenstein-and-gaussian-cartan-primes.md), using a Gaussian reference with $j=1728$. A root is $\zeta\pi$ with $\pi\in\mathbf Z[i]$ of norm $q$, $\zeta^{12}=1$. If $\zeta\notin I$, conjugation fixing $I$ sends it to a different root $\zeta'$. Equality of the two traces gives $\pi/\bar\pi=1/(\zeta\zeta')$, impossible at a split prime. Thus the root is in $\mathbf Z[i]$. Its trace cannot vanish modulo three, since a trace-zero element of $\mathbf F_9=\mathbf F_3[i]$ has square or zero norm, whereas $q\equiv-1\bmod3$. In particular the projective ternary action is not an involution and $a(q)\ge1$ at undeleted primes.

In fact in this Gaussian case we can use **all** $q\equiv1\bmod4$ with $4q^6<P_I$ for the weaker assertion that the true trace is nonzero and is a Gaussian trace of norm $q$. The same argument applies before taking residues at three.

The same short Euler-logarithm calculation as in the short split-prime theorem, §3, gives
$$
                        \sum_u\mu_u([0,\lambda])\ll_\kappa\lambda^{1/4}
                         \quad (0<\lambda<\eta/2)
$$
for all sufficiently large $H$ in terms of the fixed $\lambda$. Here the fixed progression has density at least $1/4$, so its contribution to the logarithm difference is at least $(1/4)\log(1/\lambda)-O_\kappa(1)$. Deleting primes dividing $6VTP$ changes the Euler-logarithm **difference** at $1+1/L$ and $1+1/(\lambda L)$ by $o_\lambda(1)$ as above. Every limiting positive $\mu_u$ consequently has zero mass at $0$.

**The logarithmic convolution.** Set
$$
 \omega_u=\frac1L\sum_{g(q^j)=u}\frac{\operatorname{tr}((1\oplus\rho)(q)^j)\log q}{q^j}
                                   \delta_{j\log q/L},
$$
summing only over undeleted rational primes and $j\ge1$. Every coefficient is nonnegative and at most $4\log q$. The terms with $j\ge2$ have total mass $O(1/L)$. By the rational prime number theorem and partial summation, the full prime majorant $L^{-1}\sum_q 4(\log q)q^{-1}\delta_{\log q/L}$ converges vaguely to $4dt$ on the closed half-line, including zero. Thus on a common subsequence the measures converge to positive measures with densities $0\le h_u(t)\le4$. All sign groups and $c$ can be identified on that subsequence because $|G|\le2^r$. The exact Dirichlet logarithmic derivative identities, with labels multiplied in $G$, give
$$
                      t\mu_u=\sum_{v\in G}\mu_v*\omega_{uv^{-1}}.
$$
Positivity and local boundedness allow passage to the limit: for a compactly supported test function the sum-variable kernel can be restricted to a compact square and product measures converge there by continuous compact approximation. The limiting right-hand side is locally absolutely continuous, since the $\omega$ have bounded densities. It follows that every $\mu_u$ is locally absolutely continuous on $(0,\infty)$; there is no remaining atom at zero. Write its locally integrable density on $[0,\infty)$ as $f_u$.

For $t$ in a fixed compact interval the preceding equation therefore reads
$$
                t f_u(t)=\sum_{v\in G} (f_v*h_{uv^{-1}})(t)
                                      \quad\text{almost everywhere}.
$$
Each right summand has a continuous representative. Restrict both kernels to a sufficiently long compact interval, extend by zero to the real line, and use $\|f(\cdot+s)-f\|_1\to0$ against the bounded factor. The sum is finite. Each $f_u$ accordingly has a continuous representative on $(0,\infty)$, and its value at one is $1/|G|$ because its value for every $t>1$ is $1/|G|$.

**A witness free of true poles.** The previously proved positive-series estimate also gives a uniform negligible normalized mass on any compact log interval for integers divisible by any true pole. Indeed simultaneously $P\mid q^2-1$ at a true pole and the at most $2^{\omega(P)}$ residue classes yield reciprocal sum $P^{-1/2+o(1)}+P^{-1+o(1)}\log H$. With $a(n)\le d_4(n)$ and $d_4(qm)\le4d_4(m)$, the normalized mass up to $H^{T_0}$ that one deletes is $O_{T_0}(P^{-1/2+o(1)}(\log H)^{O(1)})$. This is $o(1)$ by $H\le P^3$. For any remaining $m$ with $g(m)=c$ and $a(m)>0$ the actual Hasse argument of the positive-series theorem gives $P\le2^{\omega(m)}\sqrt m$. It uses that at each selected non-involutive ternary Frobenius of odd exponent the trace on the same good fibre is nonzero, and is divisible by all full levels whose sign is negative there. The coefficient-prime deletions ensure applicability at every level.

If there were no uniform shortening, for integers $j\to\infty$ there would be unbounded inputs with no such $m\le H^{1-1/j}$. On the compactness subsequence just proved this would imply $f_c=0$ throughout $(0,1)$, since the excluded poles have negligible mass. Continuity would then give $f_c(1)=0$, contradicting $1/|G|$. Hence some fixed $\delta=\delta(r,\kappa)>0$ always gives a pole-free witness $m\le H^{1-\delta}$ for sufficiently large inputs. The Hasse bound including $2^{\omega(m)}=H^{o(1)}$ proves (1). $\square$

As a consequence if there are exactly two distinct rotation fields, one $M$ and the other $K$, no hypothesis on their relative depths is necessary. If $P_M\ge P^{1/3}$ use (1). Otherwise the complementary $P_K>P^{2/3}$ and the [fourth-power comparison for every non-Eisenstein field](R2119-the-original-cubic-partition-character-and-the-fourth-power-of-every-noneisenstein-same-field-level.md) gives $D_K T\gg_\epsilon P_K^{4-\epsilon}$, while $D_K\ll V$. This gives a strictly larger than quadratic exponent in either case. This last use of the non-Eisenstein theorem may be ineffective.
