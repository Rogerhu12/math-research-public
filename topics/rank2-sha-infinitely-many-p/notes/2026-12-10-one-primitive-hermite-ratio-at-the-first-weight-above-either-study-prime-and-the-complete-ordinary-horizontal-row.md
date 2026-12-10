# One primitive Hermite ratio at the first angular weight and the complete ordinary horizontal row

Let $p>5$ be a sufficiently large good study prime for the [split local-index theorem](2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md) or the [inert local-index theorem](2026-12-10-the-same-divided-heegner-coefficient-at-every-sufficiently-large-inert-prime-on-a-common-quaternionic-curve.md). Use the real horizontal frame there for the original $C=E_{225}$ and the reference $R=E_{5625}$, and the fixed Néron Hermite derivatives $u_{A,n}$ of the degree-$360$ primitive square. Put $r=p-\chi_{-3}(p)$. Then
$$
 \begin{split}
   v_p(H_{R,1+r})&=-1,\\
   v_p(H_{C,1+r})&=v_p(u_{C,r}/u_{R,r})-1.                         \tag{1}
 \end{split}
$$
In particular the single actual Hermite value ratio at degree $r$ has valuation at least one. Valuation exactly one implies
$$
                        \mathrm{Sha}(C/\mathbf Q)[p^\infty]=0 .     \tag{2}
$$
One can use (1) with valuation $+\infty$ when the original characteristic-zero coefficient is zero. The denominator at the indicated index is nonzero. Condition (2) concerns the full usual primary group and requires no increasing auxiliary weight at a fixed $p$.

For a split prime, use $G_A=\sum H_{A,m}z^m$, $z=c\log q$ on the ordinary Serre–Tate disk and the integral differential $DG_A$ with $D=q\,d/dq$. Let $\mu_R$ be its Amice measure on $\mathbf Z_p$. The true tame Heegner sum divided by its primitive Gauss sum is a unit for $R$. By (2)–(4) of the split theorem this quotient is $\int_{\mathbf Z_p^\times}[x]/x\,d\mu_R(x)$. Reduction modulo $p$ agrees with $\int_{\mathbf Z_p}x^{p-1}d\mu_R(x)$, since both integrands are one on the units and zero on their complement modulo $p$, after extending the first by zero. Thus $c^p p!H_{R,p}=D^pG_R(1)$ is a unit. The frame factor $c$ is a unit, giving the first assertion of (1).

At an inert prime use the strict Honda coordinate $u$ at the Frobenius-conjugate center. The marked horizontal relation in the [full horizontal reduction](2026-12-09-the-full-horizontal-reduction-and-its-characteristic-zero-determinants-for-the-first-robert-residue.md) has $z=c u(1+u^{p+1}/p+\cdots)$ through degree $p+2$, up to adding a term integral at that degree. This follows directly by taking $x=u^{p+1}/p$: the numerator Hodge function divided by $u$ is $1\bmod p$, while the even Hodge function is $1-x\bmod p$. There are no intermediate positive degrees before $u^{p+1}$ in $z/u$. The first reference coefficient $H_{R,1}$ is a unit. The coefficient of degree $p+2$ of $G_R$ in $u$ is integral because its derivative is an integral differential and $p+2$ is a unit. Comparing degree $p+2$ gives
$$
         p c^{p+2} H_{R,p+2}^{\sigma}
                       \equiv -c H_{R,1}^{\sigma}\pmod p .
$$
Here $\sigma$ transports the old marks to the actual Frobenius quotient; it preserves the valuation upon transport of the marked embedding. This proves the claimed reference valuation at the inert primes as well.

Now apply (5) of the split local-index theorem. That equality of algebraic numbers for the two fixed toric weight-two rows and the two real Hermite rows holds in characteristic zero for every $m=1\bmod6$ at which the common factor is nonzero. The proof via the real structure of the fixed indefinite quaternionic curve is independent of the reduction type of a place at which the equality is evaluated. At $m=1+r$ the nonzero reference coefficient just proved implies that the common primitive Hecke factor and the reference Hermite entry are both nonzero. All fixed normalizations, including the fixed base to the $m$th power, are units away from a fixed finite set. Taking a marked valuation thus gives the second assertion of (1). The divided Heegner coefficient is integral for $C$ at both types. At an inert prime its nonzero reduction is equivalent to length two of the rank-zero companion's finite group. At a split prime it is equivalent to $d_C+2t_C=2$ for the rank-one companion, including both the primitive-index-zero case and the zero-finite-quotient case. The corresponding residual comparisons give (2).

## All indices on the ordinary angular row

At a split prime choose the strict Artin–Hasse parameter $u$ by
$$
 q=E_p(u)=\exp\!\left(\sum_{i\ge0}u^{p^i}/p^i\right),\qquad
 z=c\,u\,L(x),\qquad x=u^{p-1}/p .
$$
This parameter is integral with integral inverse: the classical identity $E_p(u)=\prod_{(j,p)=1}(1-u^j)^{-\mu(j)/j}$ follows by comparing logarithms and gives integrality factor by factor. It satisfies $u(q^{[a]})=[a]u(q)$, and its scaled horizontal factor is
$$
 L(x)=\sum_{i\ge0}p^{s_i-i} x^{s_i},
          \qquad s_i=(p^i-1)/(p-1).
$$
In particular $\bar L=1+x$. Write $d_i=[u^i]G_C$. Then $i d_i$ is integral, $d_1=0$, and $d_p=c^pH_{C,p}$ is integral, as follows either from (1) or by applying Cartier to $\Phi_C^*\omega_C$ and using its vanishing at the center. The following formula is valid for every $h\ge1$, with no upper bound relative to $p$. Put $N=1+h(p-1)$. Then $p^{h-1} c^{N} H_{C,N}$ is integral, with exact reduction
$$
  \overline{p^{h-1} c^{N}H_{C,N}}
   =\begin{cases}
     (-1)^{a-1}\overline{c^p H_{C,p}},&N=p^a,\ a\ge1,\\
     0,& N\text{ is not a }p\text{-power}.
     \end{cases}                                                    \tag{3}
$$
Indeed, projecting onto degrees $1\bmod(p-1)$ and putting $Y=xL(x)^{p-1}$ gives
$$
 \sum_{h\ge0}p^{h-1}c^{1+h(p-1)}H_{C,1+h(p-1)}Y^h
     = L(x)^{-1}\sum_{h\ge0}p^{h-1}d_{1+h(p-1)}x^h.
$$
At $h=2$ the index $2p-1$ is a unit. At $h\ge3$ the index is less than $p^{h-1}$, so $p^{h-1} d_{1+h(p-1)}$ reduces to zero. This proves integrality of the right side. The substitution for $Y$ has integral inverse since its linear coefficient is one. The right side reduces to $\bar d_p x/(1+x)$. Set $V=x/(1+x)$ in the residue field; then $Y=V/(1-V)^p$, or $V=Y(1-V^p)$. Its unique solution based at zero is $\sum_{a\ge1}(-1)^{a-1}Y^{s_a}$, giving (3). The corresponding inert all-order row has its own binomial factors from the height-two horizontal period map.

There is also an integral approximation at every split depth. With $S_C,T_p$ the true elliptic logarithm sum and Gauss sum of the split local-index theorem, for every $a\ge1$ one has
$$
           c^{p^a}(p^a)!H_{C,p^a}
                            \equiv S_C/T_p\pmod {p^{a+1}} .          \tag{4}
$$
Use the same old phase on both sides as in (2) there. On the units $x^{p^a-1}\equiv[x]/x\bmod p^{a+1}$, by the principal-unit binomial expansion. On $p\mathbf Z_p$ the first integrand vanishes to valuation at least $p^a-1\ge a+1$. Integration against the bounded measure of $DG_C$ gives (4), in the normalized frame at the étale center. It bounds the depth needed to recover each digit of the specific ordinary Heegner logarithm. These identities do not prove nonvanishing of (1) modulo infinitely many distinct primes.
