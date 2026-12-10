# R1681 — Nonzero primitive Heegner layers at every depth from one shallow conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-nonzero-primitive-heegner-layers-at-every-depth-from-a-single-shallow-initial-conductor.md)。以下保留全部证明正文。

# Nonzero primitive Heegner layers at every depth from a single shallow initial conductor

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$ and one initial pair $i,p$ of [the no-loss flag](../notes/2026-12-10-a-no-loss-heegner-flag-in-every-residual-dimension-and-an-upper-bound-from-one-initial-trace.md). Put $n=\dim\Sha(E/\mathbf Q)[p]>0$, let $b<(p-1)/2$ be the initial order, and put
$$
 \rho=b-\tfrac12\operatorname{length}_{\mathbf Z_p[\zeta_p]}
                              \Sha(H_i/F)[p^\infty].
$$
We have $0\le\rho\le b-n$ and $\rho$ even by [the fixed-ring identity](../notes/2026-12-10-an-exact-content-identity-for-all-the-mixed-derivatives-of-one-initial-heegner-trace.md).

For every $A\ge2$ one can choose $n$ further admissible conductors $J$ all deep to $A$. At any $2\le a\le A$ take **any** cyclic degree-$p^a$ slope $D/F$ on these $n$ conductors with every coefficient a unit. Write $\sigma$ for its generator, $d'=p^{a-1}$, $\beta=\sigma^{d'}$, $z=\sigma-1$. The initial field $K_i/F$ keeps degree $p$ with generator $\tau$. For $u\in\mathbf F_p^\times$ let $D_u$ be the fixed field of $\beta\tau^{-u}$ in $DK_i$. It has degree $p^a$ and contains the degree-$d'$ subfield $D'$ of $D$. Let $R_u$ be its complete Heegner trace and put
$$
        H_u=\ker(\operatorname{Res}_{D_u/F}E\longrightarrow
                         \operatorname{Res}_{D'/F}E).
$$
Then at least $p-1-\rho$ of the $p-1$ choices satisfy
$$
           R_u\ne0,\qquad
           \operatorname{ord}_z(R_u)\le \rho\,p^{a-1}+n,\qquad
           \operatorname{rank}_{\mathbf Z_p[\zeta_{p^a}]}H_u(F)^\wedge_p=1,
           \qquad \Sha(H_u/F)[p^\infty]=0.                          \tag{1}
$$
The order is in the actual primitive point lattice, and nonzero means nontorsion after completion. This includes the case of positive $\rho$. It requires no ordinary derivative hypothesis and no fixed upper bound on $n$. The new conductors work simultaneously for all the indicated depths and deep slopes. The successful $u$ may depend on the depth and slope.

## Moving the new primes to arbitrary depth

Keep the order-$p$ quotients of the new directions in the [single-ring sum argument](../notes/2026-12-10-the-sum-of-all-single-conductor-lengths-and-a-terminal-derivative-in-one-fixed-coefficient-ring.md). We show that its switches attaining the length equality can all be performed with $p^A\mid\ell+1$. Write $w=\tau-\tau^{-1}$, $\mathcal O=\mathbf Z_p[\zeta_p]$, $M=p-1-b$. For each stage use the previous definitions $P_J=\prod_{j\in J}D_1^{(j)}U_J$, $\delta_J=\operatorname{ord}_w P_J$, initially $\delta_\varnothing=b$.

At a new conductor put $e=v_p(\ell+1)\ge A$. The split local point group of the old kernel on $p$-completion is now $(\mathcal O/p^e)^2$, since squared elliptic Frobenius at this inert prime is $[-\ell]$. Total ramification of the new degree-$p$ direction does not change the residue field. The conductor specialization of the point **traced down to that direction** has the factor $g=(\ell+1)/p=p^{e-1}g_0$ with $g_0$ a unit. This is the same specialization by Frobenius on every old translate, with exactly the index of the degree-$p$ quotient many copies. The group of coefficients $H_i[w^m]$ for $m\le p-1$ is still constant here, with the same complementary finite and transverse coordinates.

In particular the corresponding $D_1$ acts on this specialization by $p(p-1)/2$, giving zero modulo $p^e$. This proves local divisibility for the descended $P_J/w^h$ when $m+h\le p-1$ just as before. In the inertia correction for a fresh prime the value up to orientation is
$$
                 -g\operatorname{Fr}_\ell\operatorname{red}
                            \left(pP_J/w^{m+h}\right).
$$
If the old primitive class is detected then $\operatorname{red}(P_J/w^{\delta_J})$ is primitive over $\mathcal O/p^e$, by the split Kummer sequence modulo $w$. Thus the displayed value has length $\max(0,m+h-\delta_J)$, since the extra $(e-1)(p-1)$ uniformizers from $g$ cancel precisely the extra length of the reduction group. The integral correction cocycles still use $p$, the degree of the chosen quotient. At the old places their descent and local conditions are unchanged.

For the prime choices in the equality argument one needs the signed residual evaluations and, at the steps with maximal complementary length $E'\ge2$, a nonzero second evaluation $Y(t)$ on a class with prescribed zero first value. Use the Frobenius prescription of the no-loss flag with the cyclotomic component equal to complex conjugation through $p^A$. To detail this change, over $F K(E[p])$ with $K$ the CM field, the residual translations have scalar weight one, the auxiliary $p$-radicals forcing splitting of the new degree-$p$ field at fixed places have weight two, and the old character and cyclotomic translations have weight zero. Only the order-$p$ quotient of the higher cyclotomic extension can intersect the elementary abelian part. The old anticyclotomic character is independent of it by reflection. Thus one can keep the required residual translations, the specified radical splitting and a trivial translation through the higher cyclotomic levels simultaneously. The commutator of the old character with a translation on $t$ gives the same free change of the second coordinate as in the flag, preserving the cyclotomic condition since that quotient is abelian. This argument applies to the old character at $i$ and the switched classes at every step, with the same exclusions of proper hyperplanes.

Apply the equality induction in the fixed-ring identity, which uses just these choices and the transverse length calculation. Explicitly at each step detect the current point and the negative generator when present. When $E'\ge2$ use $t$ in the longest complementary grade independent of the point, killing its first evaluation and making its second nonzero. The two finite directions then have total length at least $M+E'-1$. The transverse length bounds the drop $\Delta$ of the point order below by $E'-1$, and an old strict lift through $\Delta$ levels gives $\Delta\le E'$. The sign rule excludes equality with the even $E'$. When $E'=1$ detection of the negative line instead gives $\Delta=1$. In both cases the Selmer length drops by exactly $2\Delta$ and the induction on the complementary grades continues as in that proof. The final switched group has residual dimension one, positive, and length $M$. Consequently
$$
                    \operatorname{ord}_w P_J=\rho,\qquad |J|=n.    \tag{2}
$$
This uses the equality construction directly, with no change of the minimum over the original shallow prime set required.

## An interpolation identity between the top layer and the bottom trace

Write $L=DK_i$, $U$ for the complete trace to $L$, $U'=N_\beta U$ for its trace to $D'K_i$, and $U_1$ for its trace to $D_1 K_i$ with $[D_1:F]=p$. The $\tau$-norm kills $U$. Thus $R_u=N_{\beta\tau^{-u}}U$ lies in the relative norm kernel of (1). On this point $\beta$ acts as $\tau^u$. Use
$$
                  C_n(X)=\sum_{r=0}^{d'-1}\binom rn X^r .
$$
In the old $\tau$-norm-zero lattice we have
$$
                     \operatorname{ord}_w C_n(\sigma)U'=\rho.      \tag{3}
$$
Indeed modulo $p$ one can first trace down from $D'$ to $D_1$, since $n<p$ and the coefficients only depend on $r\bmod p$. At degree $p$ expand $\binom{\sum_j c_j r_j}n$ in the original $n$ coordinates with the unit slope coefficients $c_j$ reduced modulo $p$. Terms missing a variable are killed by its coordinate norm. Only $\prod_j c_j r_j$ remains, giving $\prod_j c_j$ times $P_J$ modulo $p$. This equality holds in the compositum containing the relevant order-$p$ quotients, with all fiber traces included. Inclusions of field lattices and norm kernels are $p$-saturated by absence of residual torsion. Dividing by $w$ on the rational $\tau$-norm-zero space preserves the smaller field whenever the result is integral upstairs, by injectivity of $w$ and invariance. Thus (2) and $\rho<p-1$ prove (3).

Suppose fewer than $p-1-\rho$ slopes meet the order bound of (1), counting zero traces as having infinite order. Choose a set $I$ of $k=p-2-\rho$ slopes containing all that meet it, and put $P(X)=\prod_{v\in I}(X-\tau^v)$. Decomposing under the commuting order-$p$ generators $\beta,\tau$ gives the integral identity
$$
        p C_n(\sigma)P(\beta)U
           =P(1)C_n(\sigma)U'
                    +\sum_{u\notin I}P(\tau^u)C_n(\sigma)R_u.       \tag{4}
$$
Indeed the sum of the norms of all order-$p$ subgroups of their product is $p$ times the identity plus the total group norm. The $\tau$-norm and the total norm kill $U$.

On each primitive layer in the sum, $P(\tau^u)$ has $z$-order $kd'$ because $\tau$ acts as a nonzero power of $\beta$. Also $C_n(\sigma)$ has order $d'-1-n$. To see the latter, modulo $p$ expand $X^n(d/dX)^n(1+\cdots+X^{d'-1})/n!$ as $X^n\binom{d'-1}n(X-1)^{d'-1-n}$. The binomial coefficient is a unit, and the order of $p$ on the primitive layer is $(p-1)d'$. Every summand therefore has order at least
$$
               kd'+(d'-1-n)+(\rho d'+n+1)=(p-1)d'.
$$
It is divisible by $p$ in the full lattice. But the first term on the right of (4) has $w$-order $k+\rho=p-2$ in the saturated $\tau$-norm-zero lattice by (3), hence is not divisible by $p$. This contradicts (4).

At the deep primes the primitive residual Kummer condition is transverse by total ramification. At $i$ the lower field splits, the inertia has order $p$, and the [shallow block calculation](../notes/2026-12-10-the-exact-order-of-the-heegner-trace-with-one-deep-cyclic-direction-and-several-shallow-directions.md) gives the same transverse condition. Elsewhere the ordinary finite conditions apply. The residual group therefore has dimension one by construction. For every successful slope a nontorsion point supplies this dimension after dividing out its exact uniformizer content. Hence the primitive point rank is one and the usual primary group has zero $z$-kernel, proving (1).

The ramification at $i$ has order $p$ at all these depths. Consequently the assertion does not give an ordinary derivative at higher precision on a tuple all of whose conductors are deep.
