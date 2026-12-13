# R2800 — The entire new-characteristic Selmer group descends to one coordinate at every stage of a growing mixed ring class tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-entire-new-characteristic-selmer-group-descends-to-one-coordinate-at-every-stage-of-a-growing-mixed-ring-class-tower.md)。以下保留全部证明正文。

# The entire new-characteristic Selmer group descends to one coordinate at every stage of a growing mixed ring class tower

Keep $A:y^2=x^3+225$, the companions $B,C$ of coefficients $2025,25$, and $K=\mathbf Q(\sqrt{-3})$. In [the infinite mixed stability tower](../notes/2026-12-12-one-infinite-mixed-ring-class-tower-with-exact-rational-point-stability-injective-weil-chatelet-restriction-and-unchanged-divisible-primary-groups.md) one can impose the following at **each new degree prime**, while retaining all its stability conclusions. Let $F/K$ be the previous field with group $H$, let $p$ be the new degree prime, $L_p/K$ the new cyclic coordinate ramified at the good split $s$, and $L=FL_p$. Then restriction gives the genuine integral isomorphisms
$$
\begin{split}
 \operatorname{Sel}_{p^\infty}(A/K)&\simeq\operatorname{Sel}_{p^\infty}(A/F),\\
 \operatorname{Sel}_{p^\infty}(A/L_p)&\simeq\operatorname{Sel}_{p^\infty}(A/L),\\
 \Sha(A/K)[p^\infty]&\simeq\Sha(A/F)[p^\infty],\\
 \Sha(A/L_p)[p^\infty]&\simeq\Sha(A/L)[p^\infty].
\end{split}                                                            \tag{1}
$$
All nontrivial old $H$-character components are zero at this new characteristic, **including** those on which the new degree-$p$ group also acts nontrivially. No semisimplicity in that new direction is presumed. The same assertions descend to the corresponding $c$-fixed fields, starting over $\mathbf Q$.

For the two companions,
$$
 \operatorname{Sel}_{p^\infty}(C/L)=0,\qquad
 \Sha(B/L)[p^\infty]=0,\qquad
 B(L)\otimes\mathbf Z_p
   =(\mathcal O_K\otimes\mathbf Z_p)[H\times C_p]\,U'_{F,s}
                            \quad\text{freely}.                         \tag{2}
$$
The generator is the actual exchanged Heegner trace with all preceding conductor letters retained. Thus the old field is allowed to grow, the new characteristic grows with the tower, and the entire remaining primary problem on $A$ is exactly that in the single new coordinate. An unknown original primary can survive in (1).

## A trace count with the growing degree prime

At a given stage $F$ is fixed. Put $m=|H|$. We may take $s\le X$ and $p>X^{0.67}$ in the [short-conductor large-factor family](../notes/2026-12-12-the-unsquared-selmer-pfaffian-in-the-actual-two-source-heegner-point-lattice-at-short-split-conductors.md), with $p\mid s-1$. We show that at cost $O_m(\sqrt X)$ pairs one can require for $D=A,B,C$
$$
 \text{neither residual eigenvalue of }\pi_D(\mathfrak s)
     \text{ has order dividing }3m,\qquad |a_s(D)|>2 .                \tag{3}
$$
Here $\pi_D(\mathfrak s)$ is the CM Frobenius in $\mathcal O_K$ at a marked prime of $K$ above $s$. A pair in the count has only one such large prime divisor. To see the estimate, fix $D$ and an integer polynomial $f_M(Z)$ whose roots are all $\zeta+\zeta^{-1}$ for $\zeta^M=1$, with $M=3m$. For instance take the resultant of $Y^M-1$ and $Y^2-ZY+1$. Since $s=1\bmod p$, the two residual Frobenius roots are inverse. Any failure of the eigenvalue condition forces $p\mid f_M(a)$, $a=a_s(D)$. One has $|a|\le 2\sqrt X$. If $f_M(a)\ne0$, it has $O_M(1)$ prime divisors above $X^{0.67}$ by its polynomial size in $X$. Also
$$
                4s=a^2+3b^2\qquad\text{for some }b\in\mathbf Z
$$
by the ring of integers of $K$ and $\pi_D\bar\pi_D=s$. For each fixed $a,p$ the congruence $3b^2=4-a^2\bmod p$ has at most two solutions, and $|b|\ll\sqrt X<p/2$ for $X$ sufficiently large. Hence there are $O(1)$ possible $s$ for this $a,p$. The finitely many integral roots of $f_M$ and the additional traces $|a|\le2$ allow $O(\sqrt X)$ values of $b$ in total. Summing the estimates proves (3). In particular every place of $F$ over $s$ has residue degree dividing $m$ over the split rational prime and $D[p]$ has no invariants there. This argument makes no splitting assumption on $s$ in $F$.

In addition to preserving $\gg X/\log X$ candidate pairs at this fixed stage, one can retain the many-conductor fibers for $\gg X^{0.67}/\log X$ distinct degree primes from the short-conductor result: dropping every degree prime that occurs even once in the exceptions costs only $O_m(\sqrt X)$ degree primes. All finite old exclusions below are harmless for large $X$. The constants and the threshold may depend on $F$, which suffices for construction by induction.

## Integral input over the old field

The previous tower theorem gives $A(F)=A(K)$ and a finite total quotient $\Sha(A/F)/\operatorname{res}\Sha(A/K)$. We can avoid its prime divisors and those of the finite full groups of $B,C$ over $F$. Kummer then gives the first and third isomorphisms of (1). On the old full conductor we also have a true exchanged trace $U'_F$ generating $B(F)$ over $K[H]$ after tensoring with $\mathbf Q$. Indeed at each nontrivial character of its **primitive** conductor the exchanged trace is nonzero by its companion central value and rank-one derivative and the vanishing of the opposite $C$ part. At the trivial character the primitive point is $Q\ne0$. The omitted old Euler letters in the actual full trace contribute $a_v(A)-\bar\delta_v\rho_v-\delta_v\rho_v^{-1}$, where $\delta_v$ is the old cubic mark and $\rho_v$ the angular Frobenius. These are nonzero at every complex character since condition (3) at their original step included $|a_v(A)|>2$. The rank-one calculation at each old character therefore proves the required rational freeness on the full old support. At the initial step use $U'_\varnothing=Q$. Clear the fixed old denominators and choose $p$ prime to the finite index of this old group-ring lattice. This makes the same statement integral over $\mathcal R=\mathcal O_K\otimes\mathbf Z_p$.

Select $s,p$ as above, avoiding all the finite old indices and primes and enforcing the angular small-kernel bounds for all previous character twists as in the tower construction. In particular $B(L)$ has rank $2m p$ and $C(L)=C(K)$. Write $P=\operatorname{Gal}(L/F)=C_p$. For each $D=A,B,C$ one has
$$
                     \operatorname{Sel}_p(D/L)^P
                                 =\operatorname{res}\operatorname{Sel}_p(D/F).
                                                                        \tag{4}
$$
Indeed $D[p](L)=0$ from the uniform six-torsion bound in the ring class tower. Global inflation–restriction thus identifies all the residual cohomology invariants. At each place above $s$ the old local $H^1(F_w,D[p])$ is zero by (3), local Tate duality and the Euler formula away from $p$. There is no condition to descend there. All other good places are unramified, including the places over $p$. The norm on local points is surjective there: use the connected finite-field norm for the good reduction and the surjective unramified residue trace on the successive formal quotients, with completeness. By local duality this detects the usual Kummer condition after restriction. The fixed bad places over $2,3,5$ already split completely in every odd angular coordinate: their rational inert or ramified prime classes have order at most two. Infinity causes no $p$-term. These facts prove (4) including all ramified primes from earlier steps, at which the new field is unramified over $F$.

## The original primary and the mixed characters

The old group $H$ acts trivially on $\operatorname{Sel}_p(A/F)$ by the first equality of (1) and $A[p](F)=0$. Since $p\nmid|H|$, let $e=|H|^{-1}\sum_{h\in H}h\in\mathbf Z_p[H]$. The finite $\mathbf F_p[P]$-module $(1-e)\operatorname{Sel}_p(A/L)$ has zero invariants by (4), so is zero. The $p$-torsion of $\operatorname{Sel}_{p^\infty}(A/L)$ is exactly $\operatorname{Sel}_p(A/L)$ because there is no global $p$-torsion (equivalently use the two Kummer sequences). Any nonzero $p$-primary torsion module contains a nonzero element of order $p$. It follows that the full discrete Selmer group is fixed by $H$.

Restriction from $L_p$ identifies its Selmer group with those $H$-invariants. Indeed the degree $m$ is invertible on the coefficients; on usual classes the inverse on invariants is $m^{-1}$ times corestriction. Local norm and restriction preserve usual conditions, and the global restriction–corestriction identities give both directions. Kummer now gives the remaining two equalities in (1). Equivalently apply the same averaging directly to the usual group. All maps commute with complex conjugation. Restriction over a quadratic extension identifies the $p$-primary usual and Selmer groups of its fixed field with the invariants by the same degree argument. This proves the real-field statements.

## The two true companions

One has $\operatorname{Sel}_p(C/F)=0$ by the finite old exclusions and the torsion bound. Thus (4) and the invariants lemma give $\operatorname{Sel}_p(C/L)=0$, and the same holds at infinite depth. For $B$, the norm of the full exchanged trace to $F$ is
$$
        (a_s(A)-\bar\delta_s\rho_s-\delta_s\rho_s^{-1})\,U'_F .
$$
Its group-ring multiplier in $\mathcal R[H]$ is a unit. In fact at any residual character of $H$, vanishing would give a residual root of $A$ equal to a cubic root times an $m$-th root of unity or its inverse, by $s=1\bmod p$. This was excluded by (3). Thus the norm generates the whole old point lattice over $\mathcal R[H]$ at $p$.

The map from the full regular module modulo $p$ to $\operatorname{Sel}_p(B/L)$ sending its generator to the new point is injective. A nonzero kernel would have $P$-invariants; on the regular module those are exactly the norm times the old $\mathcal R[H]/p$ module. Their images are independent by the preceding norm formula and Kummer restriction from $F$. Conversely (4) gives $\mathbf F_p$-dimension $2m$ of the $P$-invariants of $\operatorname{Sel}_p(B/L)$. Dual Nakayama for $\mathbf F_p[P]$ bounds the whole dimension by $2m p$. The regular image already attains it and consists of point classes. Kummer, Nakayama and equal $\mathbf Z_p$-ranks yield (2). This construction leaves the original single-coordinate primary in (1) unestimated; it removes every other mixed component from that step at its own degree prime.
