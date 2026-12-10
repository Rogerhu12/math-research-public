# R1801 — The two nonzero slopes of each primitive column of the one-sided integral orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-two-nonzero-slopes-of-each-primitive-column-of-the-one-sided-integral-orbit.md)。以下保留全部证明正文。

# The two nonzero slopes of each primitive column of the one-sided integral orbit

Let $K=\mathbf Q(\sqrt{-3})$, $f=90$, $C=225$ and $R=5625$. Put $r=\bar\epsilon_R$ and $t=\bar\epsilon_C$, with $\psi_W((a))=\epsilon_W(a)a$. Fix the same periods, the old residue branch $\lambda\equiv1\bmod f$, the scalar $c_R$ and the nonzero $\Lambda_0\in K$ as in [the two cusp loops](../notes/2026-12-10-two-explicit-cusp-loops-splitting-the-integral-marked-period-at-all-large-study-primes.md). Here $\lambda$ generates a prime above the split rational prime $q$ and has norm $q$. For each $0\ne h\in\mathcal O_K$ prime to $f$, its **physical index** is its image in $(\mathcal O_K/\lambda)^\times/\mu_6$, whenever $\lambda\nmid h$. The characteristic-zero coefficient in this column is $J_R(h)$ of [the full marked orbit](../notes/2026-12-10-the-tame-fourier-reconstruction-and-the-fixed-index-columns-of-the-one-sided-integral-orbit.md).

There is a constant $B_{h,l}\in K$ for each $l=\lambda\bmod fh$ on this ray, such that
$$
 J_R(h)=\frac{\Lambda_0 t(h)}{fh}\lambda+
 e_C\overline{\left(\frac{\Lambda_0 r(h)}{fh}\right)}\bar\lambda+B_{h,l},
 \qquad e_C=\bar\Omega_C/\Omega_C.                                    \tag{1}
$$
Both displayed slopes are nonzero. In particular a fixed finite set of physical columns survives simultaneously modulo the *auxiliary* prime $\lambda$ for all but $O(\sqrt X)$ of the prime generators of norm at most $X$ on this ray. Moreover, for every sufficiently large *study* prime $p$, every $j\ge1$ and any prescribed set $\mathcal I$ of at most $(p-4)/4$ physical indices prime to $fp$, there is a positive-density set of split auxiliary primes $q$ on the original ray with $p^j\parallel(q-1)/6$, $p\nmid\#E_C(\mathbf F_q)$, such that every $J_R(h)$, $h\in\mathcal I$, is a unit at every place of $K$ over $p$. The threshold on $p$ is independent of $\mathcal I$ and $j$.

## The two coefficients

Write $T_x=x\Omega_C/f$ and $\rho=5^{1/3}$. The fixed rational functions $F_R,F_C$ of the marked orbit are sums of completed zeta translates with simple poles at $-T_x$ for $x\in(\mathcal O_K/f)^\times$. Their residues in the logarithmic parameter are $\rho r(x)/f$ and $t(x)/f$. The double poles of $F_R(Z)F_C(hZ)$ occur precisely at these common old points, since $h$ is a unit modulo $f$. The second principal coefficient at $-T_x$ is therefore
$$
 s_{-T_x}=\frac{\rho\,r(x)t(hx)}{f^2h}.
$$
All other poles are simple. Formula (8) of the full marked orbit shows that the coefficient of $\lambda$ is $(6c_R)^{-1}\sum_x s_{-T_x}\wp(\lambda T_x)$. Here $\lambda T_x=T_x$ and $E_2(T_x)=\wp(T_x)$. Equation (1) of the two cusp loops gives the first slope in (1). The support of the remaining simple poles is $fh$-torsion, so the constant in that distribution depends only on $h,l$. The coefficient of $\bar\lambda$ before evaluating it is the Laurent constant $v_0/(6c_R)$ from the same distribution.

Reindex the finite correlation by $g\mapsto gh$. The coefficient $J_R(h^{-1})$ is obtained from $F_C(Z)F_R(hZ)$ with the same overall scalar and with $h$ still the original fixed algebraic integer in this product. The double-pole calculation with the slots exchanged gives coefficient $\Lambda_0 r(h)/(fh)$ on $\lambda$. The exact global functional equation of the full orbit on this ray is $J_R(h)=e_C\overline{J_R(h^{-1})}$. Hence its coefficient on $\bar\lambda$ is the second slope in (1). To separate the two slopes and the constant without any formal independence assumption, vary prime generators $\lambda$ in a fixed invertible residue class modulo $fh$. There are $\gg_{f,h}X/\log X$ such generators of split degree-one primes up to norm $X$, by the prime ideal theorem in ray classes. Each real affine line contains $O(\sqrt X+1)$ points of the Eisenstein lattice of that norm bound. A complex real-affine function on the plane that is zero on all these primes is identically zero. Both slopes belong to $K$, and subtracting them from the $K$-valued $J_R(h)$ proves $B_{h,l}\in K$.

## Simultaneous reduction at the auxiliary primes

For fixed $h,l$ write $A\ne0$ for the second slope of (1) and $B=B_{h,l}$. Clear the fixed denominators, ignoring finitely many $\lambda$. If $J_R(h)\equiv0\bmod\lambda$, we obtain $A'\bar\lambda+B'=\xi\lambda$ with integral $A'\ne0,B',\xi$. The complex absolute value of $\xi$ is bounded independently of $\lambda$, so there are finitely many possibilities. For each of them the solution set has real dimension at most one: the real-linear functions $z\mapsto z$ and $z\mapsto\bar z$ are independent over $\mathbf C$. The line count above gives the claimed $O(\sqrt X)$ bound, also after taking the union over the finitely many columns and their residue branches. In particular formula (6) of the tame Fourier reconstruction gives a density-one family of genuinely nonzero complementary Taylor convolutions in these prescribed columns.

## Simultaneous reduction at the study prime

The integral fixed-field correlation has denominators bounded independently of $\lambda$ and of its index after the factor $\lambda$ in the definition of $J_R$. Equivalently one may use that the denominators of each $d_{W,g}$ divide a fixed denominator times $\lambda$, that the original correlations are integral at every place away from $\lambda$ and a fixed finite set, and choose the auxiliary prime distinct from the prime of reduction. For $p$ outside this fixed set and the divisors of $N(fh)$ and of $\Lambda_0$, both slopes in (1) are $p$-units. Each $B_{h,l}$ is $p$-integral at both embeddings, as follows by evaluating (1) at one prime $\lambda'\ne p$ in the same ray. Thus there is no additional exceptional set depending on $h$ beyond the explicit requirement $(h,p)=1$.

Impose $\lambda\equiv1\bmod f\prod_{h\in\mathcal I}h$. In $\mathcal O_K/p$ prescribe a norm-one value $\xi$ for $\lambda$. At a place over $p$ reduction of (1), followed by multiplication by $\xi$, is a degree-two polynomial in the residue-field coordinate of $\xi$, with nonzero leading and constant coefficients. The norm-one group has $p-1$ elements in the split case and $p+1$ in the inert case. In the split case projection of this group onto either residue factor is bijective to $\mathbf F_p^\times$; in the inert case it embeds in $\mathbf F_{p^2}^\times$. Each $h$ therefore excludes at most four group elements for the simultaneous unit requirement. Also exclude $\xi=1$. The indicated size bound leaves a permissible element in either case. Lift it by its Teichmüller representative of norm one modulo $p^{j+1}$, then multiply by $1+p^j b$ with $b+\bar b\ne0\bmod p$. The norm is now exactly $1\bmod p^j$ and differs from $1\bmod p^{j+1}$. The Chinese remainder theorem and the prime ideal theorem in the resulting fixed ray supply a positive density for each given $(p,j,\mathcal I)$. The Frobenius on $E_C$ on the old ray is $[\lambda]$. Thus $\#E_C(\mathbf F_q)=N(1-\lambda)$, nonzero modulo $p$ since $\xi$ is a norm-one value different from $1$.

This proves simultaneous nondivisibility of the stated physical coefficients. The pushforward of the full orbit to a $p$-group adds coefficients along a prime-to-$p$ subgroup, and its second and third logarithmic moments involve all those sums. Formula (1) does not by itself certify nondivisibility of either complete moment.
