# R2462 — An arbitrary number of genuine first derivative axes from one residual Heegner orbit at the same prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-arbitrary-number-of-genuine-first-derivative-axes-from-one-residual-heegner-orbit-at-the-same-prime.md)。以下保留全部证明正文。

# An arbitrary number of genuine first derivative axes from one residual Heegner orbit at the same prime

Keep $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$, and the fixed modular map and conductor-one CM point of [the cyclic derivative construction](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Fix a sufficiently large odd prime $p$ and an admissible rational $\ell_1$ inert in $F,K$ with $p\mid \ell_1+1$. Let $C_1/F$ be the degree-$p$ quotient of its ring class field. Suppose the actual trace $U_1=\operatorname{Tr}_{F[\ell_1]/C_1}f(x_{\ell_1})$ has residual cyclic orbit of dimension $m>0$ in $E(C_1)/p$. The [shifted-prime estimate](../notes/2026-12-12-a-positive-proportion-of-the-residual-orbit-of-the-actual-shifted-prime-heegner-trace.md) gives infinitely many such $p$ with $m\ge(1/134-o(1))(p-1)$ on the indicated auxiliary pairs.

There exist distinct admissible primes $\ell_2,\ell_3,\ldots$, chosen successively with infinitely many choices at each stage, all for this **same** $p$. For $c_s=\prod_{i=1}^s\ell_i$, put $C_s=\prod_{i=1}^sF[\ell_i]^{(p)}$, where the superscript denotes the unique degree-$p$ field. Take compatible actual CM points $x_{c_s}$, and let
$$
               U_s=\operatorname{Tr}_{F[c_s]/C_s}f(x_{c_s}).
$$
The group is $(\mathbf Z/p)^s$. For generators $\sigma_i$ in its individual factors put $t_i=\sigma_i-1$. Then
$$
        t_1^{\,m-1}\prod_{i=2}^s t_i^{\,p-2} U_s
                              \ne0\quad \text{in }E(C_s)/p,            \tag{1}
$$
and
$$
 \dim_{\mathbf F_p}\mathbf F_p[\operatorname{Gal}(C_s/F)]
                     (U_s\bmod p)\ \ge\ m(p-1)^{s-1}.                \tag{2}
$$
In the cyclic derivative notation $D_j^{(i)}=\sum_{a=0}^{p-1}\binom aj\sigma_i^a$, the actual nonzero point in (1) is equivalently detected by
$$
           D_{p-m}^{(1)}\,D_1^{(2)}\cdots D_1^{(s)}U_s\ne0\bmod p.     \tag{3}
$$
Thus all newly chosen conductor axes give the original first derivative together. Only the initial axis has the initial deficit $p-1-m$. One can also use any initial derivative index between $p-m$ and $p-1$ in (3).

For $s\ge2$ at least $m(p-1)^{s-2}$ distinct rational Galois orbits of characters, nontrivial in every one of the $s$ factors, occur in the actual rational span of $U_s$. At the shifted primes this is a fixed positive proportion, independent of $s$. This is a statement about one actual trace at each conductor, including its mod-$p$ orbit size, with no change of auxiliary ground field.

## Norms, descent and detection

The ring class group of $F$ at a squarefree product of the indicated inert primes is the product of their cyclic torus quotients of orders $\ell_i+1$. This follows from the ring class exact sequence, class number one, and the fact that the only global units are $\{\pm1\}$, already scalars at all the factors. Hence the degree-$p$ quotients in the theorem are jointly independent. Each rational prime $q$ inert in $F$ away from these conductors splits completely **over $F$** in their compositum, since its prime ideal in $F$ has rational generator $q$. The residue field at these places is $\mathbf F_{q^2}$.

The Hecke neighbor relation at each $\ell_i$, with the other conductor factors retained, has $a_{\ell_i}(E)=0$. It gives $N_iU_s=0$ for every $i$, where $N_i=\sum_{a=0}^{p-1}\sigma_i^a$. The reductions of the points used here may consequently be treated as modules killed by $t_i^{p-1}$, since $N_i\equiv t_i^{p-1}\bmod p$. Ring class fields away from $7$ all split over $F$ at the prime above $7$, as in the shifted-prime estimate. We avoid $7$ and fixed old primes. There is no $p$-torsion in their compositum for large $p$, so inflation–restriction identifies invariant coefficient cohomology over $C_s$ with $H^1(F,E[p])$.

We use the following established admissible-prime detection in precisely this latter group. Given a nonzero residual global class with a fixed sign for complex conjugation, there are infinitely many rational $q$ inert in both quadratic fields, prime to any fixed finite set, with $q\equiv-1\bmod p$ and with nonzero finite localization of that class at the unique place of $F$ above $q$. For an arbitrary nonzero class one can detect a nonzero sign component; the two nonzero sign projections cannot cancel because the unique place is conjugation-stable. This is the Chebotarev evaluation lemma in [the finite-to-transverse argument](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md), using irreducibility of $E[p]$ over $F$, the CM Cartan squares, a scalar nontrivial modulo $p$, and the two eigenspaces of complex conjugation. It detects general global cohomology classes, including classes ramified at preceding conductor primes, once these primes are avoided. At the new $q$ the class is unramified.

## One extension step on the last nonzero vector

Assume (1) at stage $s$. Increase the exponent of $t_1$ in (1) to the largest $a_s$ for which
$$
             A_s U_s\ne0\bmod p,\qquad
             A_s=t_1^{a_s}\prod_{i=2}^s t_i^{p-2}.
$$
Thus $m-1\le a_s\le p-2$. The resulting vector is killed modulo $p$ by every $t_i$. For $i\ge2$ this uses $N_iU_s=0$, while for $i=1$ it follows from the choice of $a_s$. Its nonzero Kummer class is invariant over $C_s$ and therefore descends to a nonzero class $x_s\in H^1(F,E[p])$. Choose $q=\ell_{s+1}$ detecting $x_s$ as above. All primes of $C_s$ over the new place of $F$ have the same local field as $F$ there. Consequently the reduction of $A_s U_s$ is nonzero modulo $p$ in $E(\mathbf F_{q^2})/p$ at a place above $q$. This uses good reduction and $q\ne p$.

Because $q$ is inert in $K$, its Frobenius on $E$ has trace zero and its square is $[-q]$. Thus $E(\mathbf F_{q^2})=E[q+1]$ as a group of geometric points. In this group $[(q+1)/p]$ sends a class nonzero modulo $p$ to a nonzero point of order $p$. This remains true if $p^2\mid q+1$.

At a prime above $q$ the new conductor-$q$ neighbor reduces to the arithmetic Frobenius of its lower conductor point with its prime-to-$q$ level. This is the same geometric reduction formula used in the original cyclic derivative construction, applied at conductor $c_s$ prime to $q$. It holds separately for each old conjugate and the modular map commutes with Frobenius. Taking the partial traces in the $q$ factor and in the old factors, then applying the integral group-ring operator $A_s$, gives
$$
      \operatorname{red}_q(A_s U_{s+1})
       =[(q+1)/p]\,\operatorname{Fr}_q
                    \big(\operatorname{red}_q(A_s U_s)\big)\ne O.      \tag{4}
$$
Compatible points and lifts of the generators can be chosen in the product ring class groups. Changing the selected neighbor within its torus orbit translates the trace and has no effect on the assertion.

The new degree-$p$ group is inertia at $q$ and acts trivially on the residue field. Put $L=\ker(N_{s+1}:E(C_{s+1})\otimes\mathbf Z_p\to E(C_{s+1})\otimes\mathbf Z_p)$. It is a free module over the DVR $\mathbf Z_p[\zeta_p]$, with $t_{s+1}$ a uniformizer. Its inclusion modulo $p$ in $E(C_{s+1})/p$ is injective since a norm kernel is saturated. The nonzero order-$p$ reduction in (4) persists in the $p$-completed reduction group. Every $t_{s+1}$-multiple in $L$ has zero reduction there. Hence $A_sU_{s+1}$ is primitive in $L$, which gives
$$
       t_{s+1}^{p-2} A_sU_{s+1}\ne0\pmod p.
$$
This proves (1) at stage $s+1$ since $a_s\ge m-1$. The maximum $a_s$ can indeed be retained or increased at each stage. The first step starts with $a_1=m-1$ by the cyclic module hypothesis.

[See also B. Howard, *The Heegner point Kolyvagin system*, §1.7, for the underlying Hecke and reduction relations.](https://doi.org/10.1112/S0010437X04000569)

## Counting the surviving vectors and derivatives

The vectors $t_1^{h_1}\cdots t_s^{h_s}U_s$, with $0\le h_1<m$ and $0\le h_i\le p-2$ for $i\ge2$, are independent modulo $p$. In a putative relation select the smallest $h_2$ occurring and multiply by $t_2^{p-2-h_2}$. All higher $h_2$ terms are killed. Do the same for $h_3,\ldots,h_s$ successively among the surviving formal coefficients. This leaves a nonzero polynomial in $t_1$ of degree at most $m-1$ applied to $\prod_{i=2}^s t_i^{p-2}U_s$. Its lowest-power coefficient is a unit. A unit constant plus a nilpotent operator is invertible, whereas $t_1^{m-1}$ of the indicated vector is nonzero by (1). This is the required contradiction, including the case $s=1$. It proves (2).

In the $i$th norm-zero module, $D_j^{(i)}$ is a unit times $t_i^{p-1-j}$ over $\mathbf Z_p[\zeta_p]$, by the cyclic derivative identity in the initial note. The unit can be represented by an invertible element on every submodule killed by $N_i$ and it commutes with the operators in the other factors. Thus (1) gives (3), and lowering the $t_1$ exponent gives the larger initial derivative indices. The rational representation generated by $U_s$ is a quotient of the regular rational representation of $(\mathbf Z/p)^s$, with just the characters nontrivial in each factor allowed by $N_iU_s=0$. Each rational orbit of these characters has degree $p-1$, occurs with multiplicity at most one, and the rational rank is at least the dimension of the residual image. This proves the final count.

The original one-prime implication to vanishing of the whole usual primary group requires $m=p-1$, or the two-prime implication requires both original first derivatives to occur together. The construction preserves a nonzero original residual vector along arbitrarily many new first derivatives; its initial exponent need not reach $p-2$ in two primes.