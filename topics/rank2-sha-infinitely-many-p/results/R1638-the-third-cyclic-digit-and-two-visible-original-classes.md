# R1638 — Two visible original classes from the third cyclic digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-third-cyclic-digit-and-two-visible-classes-in-the-usual-tate-shafarevich-group.md)。以下保留全部证明正文。

# The third cyclic digit and two visible classes in the usual Tate–Shafarevich group

Keep the notation of [the two-prime divided trace](../notes/2026-12-10-the-divided-trace-in-every-mixed-cyclic-field-of-a-two-prime-heegner-conductor.md). Assume also that the two reduction maps on $V=E(\mathbf Q)/p$ are linearly independent after identifying their two one-dimensional target lines with $\mathbf F_p$. Every such identification gives the same independence criterion. Write $D_a=L^{\langle\sigma_1\sigma_2^a\rangle}$, $1\le a<p$, and $R_a=\mathrm{Tr}_{L/D_a}U$, with the actual conductor-$\ell_1\ell_2$ point $U$ centered so $cU=-U$. Put $\lambda_a=\sigma_2-\sigma_2^{-1}$ on its trace-zero lattice $A_a$.

Suppose the two one-prime classes vanish. Then $R_a\in\lambda_a^2A_a$. The point $W_a=R_a/\lambda_a^2$ has negative conjugation sign and defines a canonical class $\xi_a$ in the positive relative Weil–Châtelet kernel by taking the cyclic cocycle whose value at the image of $\sigma_2$ is $W_a$. We identify this positive group with the rational group via restriction across $F/\mathbf Q$. In fact
$$
 \xi_a\in\ker\bigl(\Sha(E/\mathbf Q)[p]\longrightarrow\Sha(E/D_a)[p]\bigr),
 \qquad
 \xi_a\ne0\ \Longleftrightarrow\
 D_3R_a\ne0\bmod p\ \Longleftrightarrow\ v_{\lambda_a}(R_a)=2.       \tag{1}
$$
There exist two classes $B_{21},B_{12}$ in the same **ordinary rational** $\Sha(E/\mathbf Q)[p]$, independent of $a$, for which
$$
                         -4\xi_a=a^2 B_{21}-a B_{12}.                \tag{2}
$$
If this pencil is nonzero there is at most one exceptional nonzero slope among the $p-1$ at which the third cyclic derivative vanishes. If $B_{21},B_{12}$ are independent, the $\xi_a$ give $p-1$ distinct lines in the ordinary residual group. These are tests for elements of the actual group, including when its divisible part is unknown.

## Positive classes on a twice ramified field

Let $M=E(D_a)\otimes\mathbf Z_p$. For this pair,
$$
       NM/pM^G=0,\qquad G=\mathrm{Gal}(D_a/F).
$$
Indeed the norm is zero in both ramified residue quotients modulo $p$. The positive part of $M^G/p$ injects into their product by the two independent rows on the two rational generators. The negative part injects by the assumed primitive reduction of the fixed generator of the twist by $-11$. All three dimensions of $M^G/p$ are thereby accounted for. Thus evaluation of cyclic cocycles identifies $A_a/\lambda_a A_a$ with the relative Weil–Châtelet kernel, with conjugation sign reversed. This uses no assumption about the Mordell–Weil rank in the new field.

The positive arithmetic part of that relative kernel localizes to zero everywhere. Away from the two ramified primes this is unramified good reduction or the fixed component-group bound. At each ramified prime the positive part of the local norm quotient is one-dimensional, and local duality on that sign is perfect. For an arithmetic positive global class, reciprocity against every member of $E(\mathbf Q)$ forces both local invariants to be zero separately, since the positive local norm rows are independent. It follows that
$$
 (A_a/\lambda_a A_a)^-\simeq
       \ker\bigl(\Sha(E/\mathbf Q)[p]\to\Sha(E/D_a)[p]\bigr).         \tag{3}
$$
For the reverse inclusion, any rational class in the indicated kernel restricts to a positive class over $F$ and is in the relative kernel there by inflation–restriction; the quadratic restriction and corestriction identify the positive parts since $p$ is odd. The negative arithmetic relative classes correspond to the positive geometric quotient and by the same argument with the primitive twist have dimension at most one (their two possible local values satisfy one nonzero linear relation, and the negative $\Sha[p]$ is zero).

Apply (3) to $W_a$. Its sign is negative by construction. Formula (1) follows from $A_a\cap pM=pA_a$ and $\lambda^3 D_3/p$ being a unit on the trace-zero lattice, with $\lambda=\sigma_2-1$. Thus, if the usual residual group vanishes and the one-prime tests both vanish, all mixed traces have order at least three. More generally if the group in (3) vanishes, each nonzero negative trace in $A_a$ has odd $\lambda_a$-order: its first nonzero graded coefficient must come from a positive bottom class.

## Simultaneous descent of the cubic divided powers

Write $D_j^{(i)}=\sum_{k=0}^{p-1}\binom kj\sigma_i^k$. By the two-prime comparison, the lower class is zero in global cohomology, not just in a quotient of its localizations. Its restriction gives
$$
                 D_1^{(1)}D_1^{(2)}U=0 \quad\hbox{in }E(L)/p.       \tag{4}
$$
Tracing the full ring-class orbit to the selected degree-$p$ factors does not change the derived class modulo $p$: each exponent modulo $p$ is constant on its trace coset. The group-ring images of
$$
              D_2^{(1)}D_1^{(2)}U,\qquad D_1^{(1)}D_2^{(2)}U
$$
in $E(L)/p$ are fixed under both generators. Use $(\sigma_i-1)D_2^{(i)}=-\sigma_iD_1^{(i)}+\binom p2$ and $(\sigma_i-1)D_1^{(i)}=p-N_i$, with (4) and $N_iU=0$. Their Kummer classes have unique lifts to $H^1(F,E[p])$, since $E(L)[p]=0$. Denote the images in $H^1(F,E)[p]$ of these two lifts by $B_{21},B_{12}$ respectively.

In the quotient $G$, a monomial $\sigma_1^i\sigma_2^j$ maps to $\sigma_2^{j-ai}$. For $p>3$, reduction of the third divided power depends only on this exponent modulo $p$. Expanding $\binom{j-ai}{3}$, pure terms give zero by $N_iU=0$, the mixed quadratic correction is a multiple of (4), and the two cubic terms give exactly
$$
 D_3R_a
   =a^2D_2^{(1)}D_1^{(2)}U-aD_1^{(1)}D_2^{(2)}U
                             \quad\text{in } E(L)/p .                \tag{5}
$$
In detail the terms with both indices are $\binom{j}{2}(-ai)+j(a^2\binom i2+\tfrac12a(a+1)i)$. This identity uses the full trace and the actual group law on the mixed quotient.

The left side of (5) is invariant modulo $p$ already over $D_a$: on the norm-zero component $\lambda^3D_3/p\equiv(-\sigma_2)^2\bmod\lambda$, and $R_a=\lambda^2(1+\sigma_2^{-1})^2W_a$. Its descended Kummer class maps to the cyclic cocycle with value $-(\sigma_2-1)D_3R_a/p$ at $\sigma_2$. For the sign, choose a division point for $D_3R_a$ and subtract the unique $p$-division in $M$ of $(\sigma_2-1)D_3R_a$ in the descent formula; the first term is a coboundary in Weil–Châtelet cohomology. Evaluation on the quotient modulo $\lambda A_a$ consequently gives $-4W_a$, the factor $4$ coming from $(1+\sigma_2^{-1})^2$. This proves (2) over $F$ by uniqueness of Kummer descent. The left side is in the positive rational $\Sha[p]$ by (3). Two distinct nonzero values of $a$ give an invertible two-by-two system for $B_{21},B_{12}$. Hence both are in that same embedded rational group, proving the global assertion in (2). The zero count follows by dividing the right side by $a$.

In particular these third-order classes have a different arithmetic use from the nonzero first derivative, which forces the usual primary group to vanish. Formula (2) alone settles neither the existence of a nonzero member nor its image modulo the divisible part of the usual Tate–Shafarevich group.
