# R3130 — Prescribing every new finite Tate–Shafarevich elementary divisor in a point-stable cyclic block with trivial Galois action

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-prescribing-every-new-finite-tate-shafarevich-elementary-divisor-in-a-point-stable-cyclic-block-with-trivial-galois-action.md)。以下保留全部证明正文。

# Prescribing every new finite Tate–Shafarevich elementary divisor in a point-stable cyclic block with trivial Galois action

Let $E/\mathbf Q$ have good reduction and full $p$-adic image at $p\ge5$. Write $S(F)=\operatorname{Sel}_{p^\infty}(E/F)$ and $U(F)=\Sha(E/F)[p^\infty]/\mathrm{div}$. Let $s=\dim\operatorname{Sel}_p(E/\mathbf Q)$, $d=\operatorname{corank} S(\mathbf Q)$ and $r=s-d$. The elementary divisors of $U(\mathbf Q)$ are $p^{b_1},\ldots,p^{b_r}$ with $b_i>0$. Assume $s>0$, as for $389{\rm a}1$.

Choose any list of positive integers $c_1,\ldots,c_m$, with repetitions allowed, and $a>\max c_i$ (for an empty list any $a\ge1$ suffices). There exist infinitely many totally real cyclic extensions $L/\mathbf Q$ of degree $p^a$, split at any prescribed finite list of places including $p$ and every bad prime, for which the following holds in its unique degree-$p^j$ subfield $L_j$. Put
$$
     e_i(j)=\max(0,j-a+c_i),\qquad
     \nu_j=\#\{i:e_i(j)>0\}.
$$
For all $0\le j\le a$,
$$
 \begin{split}
 E(L_j)&=E(\mathbf Q),\\
 U(L_j)&\simeq
    \bigoplus_{\ell=1}^r\mathbf Z/p^{b_\ell+j}
     \ \oplus\ \bigoplus_{i=1}^m(\mathbf Z/p^{e_i(j)})^2,\\
 S(L_j)/\operatorname{res}S(\mathbf Q)&\simeq
       (\mathbf Z/p^j)^r\ \oplus\
          \bigoplus_{i=1}^m(\mathbf Z/p^{e_i(j)})^2 .
 \end{split}                                                       \tag{1}
$$
Zero exponents mean zero summands. Restriction identifies the full divisible subgroups, the entire cyclic Galois group acts trivially on $S(L_j)$ and its usual $\Sha$ quotient, and every faithful norm factor has zero full usual $p$-primary Selmer over $\mathbf Q$. In particular any finite abelian $p$-group $B$ can be added as $B\oplus B$ to the shifted old reduced factors on this fixed rank-two curve.

The old-factor shift and point stability are [R2666](../notes/2026-12-12-exact-growth-of-every-finite-primary-factor-in-point-stable-cyclic-fields-and-simultaneous-divisibility-over-one-northcott-field.md). [R2674](../notes/2026-12-12-exact-central-valuations-at-every-depth-and-the-full-trace-kernel-in-a-deeply-ramified-cyclic-block.md) established the Galois action and exact central values for its entirely ramified critical places. [R3118](../notes/2026-12-13-every-old-finite-tate-shafarevich-elementary-divisor-gains-one-exponent-per-layer-in-a-single-tame-cyclic-tower.md) minimizes their number in a Hilbert-class variant. Here each prime with full decomposition group and smaller inertia contributes two new finite factors even when the original finite quotient is zero.

## The faithful residual condition with smaller inertia

Let $q\nmid p$ be good and split completely on $E[p^a]$. Suppose the local cyclic character of order $p^j$ has full image on an arithmetic Frobenius lift and strictly smaller image on inertia. The faithful twist has Tate lattice $T_pE\otimes\mathcal O$ with $\mathcal O=\mathbf Z_p[\zeta_{p^j}]$, on which the second factor is acted on by the character or its inverse. Write $\lambda=\zeta_{p^j}-1$. Its ordinary local $\lambda$-Kummer condition on $E[p]$ is the full unramified plane.

Indeed every inertia scalar differs from $1$ by a multiple of $\lambda^2$, being a power of $\zeta_{p^j}^p$. The arithmetic Frobenius on $T_pE$ is the identity modulo $p^a$, hence modulo $\lambda^2$. On the twisted lattice its difference from the identity is $\lambda$ times an invertible matrix because its character value is primitive. On the divisible coefficient module the locally rational $\lambda$-primary torsion is consequently exactly the whole $\lambda$-kernel. Rational points modulo $\lambda$ are computed on their $\lambda$-primary torsion at this residue characteristic: $\lambda$ is invertible on the open pro-$q$ subgroup and the prime-to-$p$ finite part. Divide a rational $\lambda$-torsion point by $\lambda$ in the geometric $\lambda^2$-torsion. Inertia fixes the division, and Frobenius minus one identifies its class modulo the $\lambda$-kernel with the whole kernel. The local Kummer image is therefore exactly the unramified plane.

The lattice is the faithful trace-kernel lattice of [Mazur–Rubin, *Diophantine stability*, §6 and Lemma 8.4](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/DIOPHANTINE-STABILITY.pdf): the kernel of the map from the cyclic regular group ring to its preceding quotient is the rank-one cyclotomic module, by multiplication by $\sigma^{p^{j-1}}-1$ from the quotient by $\Phi_{p^j}(\sigma)$. The decomposition group here is the entire group. At a good unramified place the faithful residual condition is unramified by good reduction, also when the local degree is smaller.

## A character with assigned local decomposition and inertia

Use $s$ good critical primes with Frobenius conjugate to a nonidentity integral unipotent through precision $p^a$, such that the whole rational residual Selmer maps isomorphically to their finite local lines. Include two silent good primes of distinct residue characteristics with Frobenius $-I$ modulo $p$. By the affine evaluation and radical disjointness argument of R3118 we may take a character $\psi$ of order $p^a$ with precisely this core support, totally ramified at each support prime and split at every prescribed place. This choice uses no ordinarity assumption. Let $L^0$ denote its field.

Choose distinct extra primes $q_i$ split completely on $E[p^a]$, with $\psi(\operatorname{Fr}_{q_i})$ primitive, also requiring all prescribed splitting primes to be $p^a$th powers modulo $q_i$. The division and radical fields in these conditions are unramified at the core primes, whereas every nontrivial subfield of $L^0$ is totally ramified there. Chebotarev therefore permits all conditions. Take a primitive Dirichlet character $\eta_i$ of order $p^{c_i}$ modulo $q_i$ and set $\chi=\psi\prod_i\eta_i$. At each core prime it retains full inertia. At $q_i$ it has inertia order $p^{c_i}$ and full decomposition group: in additive character coordinates the extra Frobenius contributions are multiples of $p$, and the contribution from $\psi$ is a unit. Its field is $L$. In $L_j$ the local degree at each $q_i$ is $p^j$ and the ramification index is $p^{e_i(j)}$, so just one place lies above each.

For every $j>0$ the faithful trace kernel $A_j=\ker(\operatorname{Tr}:\operatorname{Res}_{L_j/\mathbf Q}E\to\operatorname{Res}_{L_{j-1}/\mathbf Q}E)$ has residual $\lambda_j$-Selmer described on $E[p]$ by the local conditions above. At the extras the condition is unramified since $c_i<a$. At the totally ramified critical primes it is transverse to the unramified line by Mazur–Rubin Proposition 7.8. Silent primes have zero local cohomology. Relaxing the usual group at all the critical primes adds nothing by surjectivity of finite localization and Poitou–Tate; intersection with the new transverse conditions gives zero by injectivity of the same localization. Hence the faithful residual and full $p^\infty$-Selmer vanish. The relative trace factors yield no Mordell–Weil rank. A new point with a prime multiple old would generate an intermediate field totally ramified at both silent good primes, but its division torsor is unramified at every good prime other than that dividing the multiple. This proves equality of the full point groups.

## Successive layers and their full Galois action

Write $S_j=S(L_j)$. No $L_j$ contains nonzero $p$-torsion, by the $p$-group fixed-vector argument. The adjacent trace kernel over $L_{j-1}$ has Weil restriction $A_j$ over $\mathbf Q$ and hence zero usual $p^\infty$-Selmer by Shapiro. For the adjacent cyclic generator $\tau$, $\tau-1$ factors through this kernel, so kills all $S_j$.

In the step $L_j/L_{j-1}$ the active good places are the critical core and the $q_i$ with $e_i(j)>0$. These places are totally ramified in this step, the extras having completed their initial unramified segment. Their finite residual slots have total dimension $t_j=s+2\nu_j$, one line at each core prime and one plane at each active extra. Silent places have zero local cohomology and can be omitted. At each good inactive place inertia is unchanged, and $p$ and bad places split. At each active place the singular residual quotient restricts into the unramified condition, since the tame inertia parameter is multiplied by $p$. Inflation–restriction and triviality of the adjacent action thus identify the entire $\operatorname{Sel}_p(E/L_j)$ with the preceding residual group relaxed at the active places.

Inductively the finite localization over $L_{j-1}$ at its preceding active places, including the core, is an isomorphism. At $j=1$ use the initial core evaluation. In particular the localization of that preceding group at the now active places is injective. Residual Poitou–Tate therefore gives $\dim\operatorname{Sel}_p(E/L_j)=t_j$. The new finite localization into these $t_j$ slots is injective: a class zero there descends, and at each active place its descended class lies in the local restriction kernel. That kernel is precisely the transverse condition of the adjacent faithful twist by Mazur–Rubin Proposition 7.8 and its proof. The other descended conditions are the usual ones. Thus the class belongs to the zero Selmer group of that adjacent faithful twist. Equality of dimensions gives the induction isomorphism.

For the divisible coefficients the local restriction kernel at each active place is dual to $E(\mathbf F_v)/p$, by tame inertia or local norms. The compact group $\varprojlim_n\operatorname{Sel}_{p^n}(E/L_{j-1})$ has rank $d$: the faithful trace factors have zero rational Selmer, and the isogeny decomposition preserves rational coranks. Its reduction modulo $p$ embeds into the preceding residual group, hence into the active slots. Discrete/compact Poitou–Tate, using the annihilator of this compact image in the local discrepancy group, gives
$$
                S_j/\operatorname{res}S_{j-1}
                           \simeq(\mathbf Z/p)^{t_j-d}.              \tag{2}
$$
Divisible subgroups are identified by the finite-index restriction, and the reduced quotient of $S_j$ is canonically $U(L_j)$ because the Mordell–Weil tensor is divisible. This finite group has $t_j-d$ generators. Thus (2) gives $\operatorname{res}U(L_{j-1})=pU(L_j)$, by comparison with the full quotient modulo $p$. Each preceding exponent increases by one, and there are $t_j-t_{j-1}$ new exponents equal to one, taking $t_0=s$. This proves the list in (1). Point equality identifies the Mordell–Weil tensors and hence the divisible subgroups of the usual $\Sha$ as well.

Finally descend directly from $L_j$ to $\mathbf Q$. Inflation–restriction identifies the invariant Selmer with the rational global classes satisfying the original local conditions up to the explicit restriction kernels. At each high-precision core prime that kernel is dual to $\mathbf Z/p^j$, and at each $q_i$ to $(\mathbf Z/p^{e_i(j)})^2$. Indeed on tame inertia restriction multiplies by the ramification index up to a unit, while divisible unramified $H^1$ is zero on both sides, regardless of the initial residue degree. Division splitting and the prescribed core Smith form give the displayed group types. In the sum of their finite duals
$$
            (\mathbf Z/p^j)^s\ \oplus\
                   \bigoplus_i(\mathbf Z/p^{e_i(j)})^2
$$
the compact rational Selmer projects to a direct summand of rank $d$ over $\mathbf Z/p^j$ in the core slots because its residual columns are independent there. Its projection to the other factors is a homomorphic image of that direct summand and can be subtracted. The compact annihilator is therefore exactly the group in the last line of (1). Its order $p^{jr+2\sum_i e_i(j)}$ equals the whole index computed from (2), since $\sum_{k\le j}\nu_k=\sum_i e_i(j)$. This proves the assertion for the whole cyclic action. The finite growth is prescribed without changing the original divisible corank.
