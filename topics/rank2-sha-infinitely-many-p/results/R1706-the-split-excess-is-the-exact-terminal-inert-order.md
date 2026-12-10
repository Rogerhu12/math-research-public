# R1706 — The split excess is the exact terminal inert order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-excess-degree-of-the-split-pfaffian-is-the-exact-terminal-inert-order-in-every-minimal-split-field.md)。以下保留全部证明正文。

# The excess degree of the split Pfaffian is the exact terminal inert order in every minimal split field

Keep the setting of [the split Pfaffian theorem](../notes/2026-12-10-a-primitive-pfaffian-divides-the-first-actual-split-moment-and-bounds-the-original-residual-dimension.md) for $E:y^2=x^3+225$ and $F=\mathbf Q(\sqrt{-11})$. Assume $n=\dim\Sha(E/\mathbf Q)[p]>0$ and $h=1+\min b\le(p-1)/2$. Put $e=\deg A=h-(n+1)$ with $A$ the scalar in that theorem. Let $\chi$ be **any** minimum direction, $D/F$ its degree-$p$ field, $H$ its norm kernel, $\sigma$ a generator, $w=\sigma-\sigma^{-1}$ and $\mathcal O=\mathbf Z_p[\zeta_p]$.

Use finite sets $J$ of distinct new primes inert in both $F$ and the CM field, with $p\mid\ell+1$, primitive negative point reduction, and degree-$p$ ring class field split at the fixed bad and study places and the support of $\chi$. Write $L_J$ for the compositum of these degree-$p$ fields and $U_J$ for the actual trace from the combined conductors to $DL_J$. With $D_j=\sum_{r=0}^{p-1}r\tau_j^r$ for the new generators define
$$
           P_J=w\prod_{j\in J}D_j U_J\in H(L_J)^\wedge_p,\qquad
           \delta_J=\operatorname{ord}_w P_J .
$$
One must include the initial $w$ here because the split norm produces a nonzero Euler operator. Then
$$
                 \boxed{\quad \min_J\delta_J=e.\quad}               \tag{1}
$$
For $|J|=n+1$ one has $\delta_J=e$ precisely when the ordinary residual Selmer group over $F$ switched to the transverse conditions at $J$ has dimension one. This uses **only $J$ for the residual switches**. It holds also with any finite extra fixed splitting conditions of the indicated kind and with the new primes required to be deep to any given $a$. Finally
$$
        e=0\quad\Longleftrightarrow\quad c=0                         \tag{2}
$$
for the stable ordinary common order of [the inert systems](../notes/2026-12-10-one-nonzero-derivative-stabilizes-the-content-at-all-depths-and-tests-every-initial-conductor.md).

## Descent with the extra $w$

The old split places are acyclic on $V=E[p]$. Hence the old residual conditions are the ordinary ones, and the dimensions of the positive and negative signs start at $(n+2,1)$. For the modified isogeny Selmer groups $\mathcal S_m(J)$ on $H[w^m]$, use finite conditions except at $J$, where the restriction kernel for the ramified degree-$p$ extension is used. At every new prime the old field splits since the rational inert ideal of $F$ is principal. The coefficient has the two constant elliptic coordinates over $\mathcal O/w^m$ for $m\le p-1$ and the finite and transverse free planes pair perfectly, by the same norm-kernel duality as in [the single-ring calculation](../notes/2026-12-10-the-sum-of-all-single-conductor-lengths-and-a-terminal-derivative-in-one-fixed-coefficient-ring.md). This description depends on the old cyclic group and its local splitting, not on the number of old conducting places.

Take $M=p-1-h\ge h$. One has $P_\varnothing=w R_\chi$ of order $h$. At the new directions $N_j U_J=0$ since $a_{\ell_j}=0$. Thus for $a\le\delta_J$, $m+a\le p-1$, the Kummer class of $P_J/w^a$ descends to $\mathcal S_m(J)$. In the correcting cocycle the value at $\tau_j$ is
$$
            \frac p{w^{m+a}}\,\prod_{i\ne j} D_i\, (wU_J),
$$
integral on the norm kernel, with the commuting identities following from $(\tau_i-1)D_i=p-N_i$. At the old support and the fixed places we imposed splitting. Everywhere else off the new primes use unramified descent at good places. At a new prime of depth $r=v_p(\ell+1)$ the reduction of $wU_J$ has the conductor factor $g=(\ell+1)/p$ by specialization with all old translates. Applying the corresponding $D_j$ kills its $p$-part since the split reduction has module $(\mathcal O/p^r)^2$. This gives the transverse condition exactly as in [the deep specialization calculation](../notes/2026-12-10-nonzero-primitive-heegner-layers-at-every-depth-from-a-single-shallow-initial-conductor.md).

If a fresh prime detects the primitive residual class at $\delta=\delta_J\le h$, the transverse order for the enlarged tuple after division by $w^a$ at precision $m$ has length
$$
                          \max(0,m+a-\delta).
$$
Indeed the specialized correction is $-g\operatorname{Fr}_\ell$ times the reduction of $pP_J/w^{m+a}$ up to an orientation unit. The $r-1$ extra powers of $p$ in $g$ cancel the extra length in the reduction group. Taking $(a,m)=(0,\delta+1)$ gives $\delta'=\delta_{J\cup\{\ell\}}\le\delta$. At $(a,m)=(\delta',M)$ the new transverse image has length at least $M-\Delta$, with $\Delta=\delta-\delta'$. By duality the old finite image has length at most $M+\Delta$. The common strict kernel gives a decrease of length at most $2\Delta$ in the modified Selmer group. These comparisons also work when $M=h$, since $\delta+1\le p-1$ and the second estimate allows length zero.

## The exact flag

By [the minimum differential theorem](../notes/2026-12-10-the-differential-of-the-minimum-split-trace-spans-the-original-selmer-group-and-determines-the-full-new-primary.md) the initial $\mathcal S_M$ has a free point summand of length $M$, two length-one factors and $n$ length-two factors. The negative residual direction does not lift to level two. At every stage the primitive class of $P_J/w^{\delta_J}$ has a free lift of length $M$. Its arithmetic sign is
$$
                         (-1)^{1+|J|+\delta_J}.
$$
This follows by centering the original negative trace, the sign change under the initial $w$, the $|J|$ first differences on zero norms, division by $w^{\delta_J}$ and the sign of the connecting map. For the first differences use the skew operators $p/(\tau_j-\tau_j^{-1})$ on the corresponding norm kernels. They change the ordinary residual classes only by units, since the descended residual classes are invariant there. Initially the sign is positive since $h$ is odd.

Inductively suppose the point direction is positive, the negative space is zero or a nonlifting line, and the complement has exponent at most two in $w$. Select the next prime to detect the point and the negative line if present, as well as $T_-$. If the complement has length-two factors, take a positive liftable vector $t$ independent of the point. Require its finite first value zero and second value nonzero. The old character and the elliptic translations allow these choices as in [the equality induction](../notes/2026-12-10-an-exact-content-identity-for-all-the-mixed-derivatives-of-one-initial-heegner-trace.md). Indeed the old character is nonzero, has reflection sign minus, is disjoint from the division field and independent of the auxiliary radicals. The commutator of an old character translation with an elliptic translation on $t$ changes precisely the second value without changing any first values or the cyclotomic and radical prescriptions. The old conductors are split in $F$, but the new primes are inert there and their squares act trivially in the old cyclic extension, as required in this calculation.

The old image has length at least $M+1$, by the full point and the opposite elliptic line of the second value. If the complement is nonempty and has only length-one factors, the negative line must be present by the opposite-sign first obstruction, and detection of that line gives the same length. Thus $\Delta\ge1$. The next primitive class lifts to level $\Delta$ with zero localization at the new prime by the transverse order, so in the old conditions it is independent of the point. Hence $\Delta\le2$, and equality would give negative sign for this new primitive class, impossible among the liftable old vectors. We have $\Delta=1$ and the length decreases by exactly two.

The new complement is a quotient of the common strict group, which injects into the old complement by primitive detection of the point. Thus the exponent bound persists. The positive dimension decreases by one and the negative dimension toggles between zero and one. When a negative line is created it cannot lift, by pairing its putative second lift against the old second lift of $t$ with first value zero and second value nonzero at the switching place. The pairing there is nonzero, contradicting reciprocity. Here the case without length-two factors cannot create a negative line, by the preceding paragraph. This completes the induction. After $n+1$ steps the residual dimensions are $(1,0)$ and the order is $h-(n+1)=e$.

## Minimality, prescribed tuples and comparison with the original system

Let $\rho=\min\delta_J\le e$. Divide every $P_J$ by $w^\rho$ and take the residual descent. The finite value at a fresh prime is nonzero exactly when the transverse value of the next class there is nonzero, by the same specialization formula, including when the old reduction is imprimitive. Nonzero classes have the sign $(-1)^{1+|J|+\rho}$. Take a smallest tuple with nonzero class. By comparison it is strict at every member. If nonempty it is positive, since the ordinary negative line is detected at every member. For the empty tuple positivity follows directly from the initial sign.

The opposite switched group must vanish. Otherwise detect it and the class at a fresh prime, giving exactly one nonzero contribution to reciprocity with the next class. The positive switched dimension must also be one. If it were larger, detect the present class at a new prime and retain a nonzero positive vector vanishing there. The next class is nonzero and negative, contradicting the opposite-group test. Thus the tuple has size at least $n+1$. Deleting any member gives a negative line with nonzero finite value at that member by the hyperbolic switch. The prime can therefore be replaced by a fresh one detecting that line and the current class, preserving nonvanishing by reciprocity on the enlarged tuple. If the size exceeded $n+1$, successive replacements could insert $n+2$ independent rows on $S$, contradicting strictness. The extra requirement at each step only excludes the span of the preceding rows in addition to the hyperplanes already excluded. Hence the size is $n+1$.

The [reversible exchange argument](../notes/2026-12-10-the-ordinary-and-fixed-ring-minima-on-every-terminal-tuple-with-one-switched-dimension.md) applies verbatim to this divided system. Its positive residual dimension starts at $n+2$, the negative space at one, and there is no additional old switch. Connect two one-dimensional tuples by inserting the same fresh prime in each, detecting both positive strict lines, both deletion negative lines and $T_-$. The exchange compares nonvanishing in both directions since the union has $n+2$ independent positive rows. Continuing to a common tuple gives simultaneous attainment on every tuple of the specified size with one-dimensional group. In particular the equality flag above attains $\rho$, proving (1) and the prescribed-tuple assertion. The radical and cyclotomic prescriptions can be retained throughout by the deep specialization argument.

Finally the bottom class of the **undivided** $P_J$ vanishes exactly when the ordinary inert product at $J$ vanishes. Indeed over $DL_J$ apply the old first moment to $w\prod D_j U_J$ modulo $p$. The identity $D_\sigma w=(p-N_\sigma)(1+\sigma^{-1})$ gives $-2N_\sigma\prod D_j U_J$ modulo $p$. The split norm contributes at each omitted old conductor the operator $a_q-\Phi-\Phi^{-1}$, acting on the inert derivative by the unit $a_q-2$. The ordinary derivative descends, and restriction of the elliptic mod-$p$ classes is injective. The bottom Kummer of the norm kernel is tested by precisely this moment. Thus $e=0$ gives a nonzero ordinary product. If $c=0$, the prescribed-tuple theorem for the ordinary system gives a nonzero product on the one-dimensional flag just built. This proves (2).
