# R1702 — The split differential and the full new primary at every minimum

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-differential-of-the-minimum-split-trace-spans-the-original-selmer-group-and-determines-the-full-new-primary.md)。以下保留全部证明正文。

# The differential of the minimum split trace spans the original Selmer group and determines the full new primary

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $V=E[p]$, $k=\mathbf F_p$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $d=\dim S$, $W=S\oplus kT_-$ over $F$. Retain the sufficiently large study primes and the homogeneous polynomial $Y$ of [the first nonzero split moment](../notes/2026-12-10-the-first-nonzero-split-moment-as-a-single-polynomial-on-all-tame-directions.md), of degree $h=1+\min b\le(p-1)/2$. Fix **any** $\chi$ with $x=Y(\chi)\ne0$. Let $L=\ker l_\chi\subset S$, a hyperplane containing $x$. Then
$$
   kx+dY_\chi(\mathcal X)=S,\qquad
   dY_\chi(\mathcal X)=S,\qquad
   \left\langle\,Y(\omega):\omega\in\mathcal X\,\right\rangle=S.     \tag{1}
$$
Indeed derivatives along fresh single-prime directions span $S/kx$, even omitting any further finite set of primes. The norm kernel $H/F$ for $D_\chi$ has rank one over $\mathcal O=\mathbf Z_p[\zeta_p]$ on its completed Mordell–Weil group, and for $z=\sigma-1$
$$
        \boxed{\quad
        \Sha(H/F)[p^\infty]\simeq
          (\mathcal O/z)^2\ \oplus\ (\mathcal O/z^2)^{d-2}.
                         \quad}                                    \tag{2}
$$
The original usual $\Sha(E/\mathbf Q)[p]$ is killed by restriction to a single finite compositum of these split fields. Formula (2) is for the auxiliary norm kernel.

## The twice extended coefficient and the local pairing

Use $A_e=k[t]/t^e$ and $T_e=V\otimes A_e$ with action twisted by $\exp(t\chi)$ for $e=1,2,3$. Write $\mathcal F_e$ for its finite global classes, with the isogeny conditions described in the first moment proof. On these coefficients use
$$
         [u,v]_e=[t^{e-1}]\,e_p(u(t),v(-t))
$$
where $e_p$ is the additive Weil pairing extended bilinearly before taking the coefficient. This is perfect, alternating for odd $e$ and symmetric for even $e$. The two twists cancel. Reflection acts on coefficients using $t\mapsto-t$, so the pairing acquires the extra factor $(-1)^{e-1}$ besides its action on $\mu_p$. All pairs of local finite classes cup to zero under this pairing. At $p$ the pairing extends over the integers by unramified descent, and the Brauer group of the local integer ring is zero. Off $p$ use unramified cohomology or acyclicity.

Recall the obstruction $b_\xi$ of [the split prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md) for a first-order twist by a character $\xi$. On $W$ it is symmetric for every allowed $\xi$. Indeed for two global first lifts compare the local discrepancies by the top-coefficient pairing on the twisted length-two module. The global sum is zero by reciprocity and the finite local pairs have zero invariant. The two discrepancies pair trivially with each other and the cross terms give $b_\xi(u,v)-b_\xi(v,u)$, since the bottom copies have opposite signs in that pairing. The required global lifts without finite conditions exist by the vanishing of $\Sha^2(F,V)$ proved in the split prescription. Reflection kills the same-sign blocks. Hence the projection $\mathcal F_2\to W$ has image exactly $L$, by the obstruction criterion and $l_\chi\ne0$.

For a fresh split direction $\delta$ to be specified below let $B_\delta(X,Z)$ denote the corresponding obstruction for $X,Z\in\mathcal F_2$, twisting **$T_2$** by $1+\epsilon\delta$ and using $[\, ,\,]_2$. The new prime splits in $D_\chi$, acts by $-1$ on $V$, and its degree-$p$ field splits at all fixed places including those over $p$, the support of $\chi$ and the ramified places of the cochains used below. The same prescriptions apply to sums of such directions when the indicated splitting is needed. Local finite lifts exist by splitting, acyclicity or the unramified procyclic quotient. Global cochain lifts exist because $\Sha^2(F,T_2)=0$. Indeed a locally trivial dual class vanishes upon restriction to the field cutting out the representation, by Chebotarev. On the finite image there is a central $-1$ acting by negation, since the residual image has order prime to $p$ and the cyclic character is disjoint from it. The same argument works for $T_3$.

Explicitly, take a global correction $du=-\delta\cup X$ and local finite ones $u_v$. Pair their differences with $Z$ by $[\, ,\,]_2$ and sum the local invariants. This is $B_\delta(X,Z)$, independent of choices. A finite lift forces zero. The construction is linear in $\delta$, and the same definition works with the first-order twist $1+\epsilon t\delta$ of $T_3$, replacing $\delta\cup X$ by $t\delta\cup X$.

## Arbitrary mixed evaluations with zero first form

Fix a reflection-invariant $X\in\mathcal F_2$ reducing to $x$ and invariant $Z_i\in\mathcal F_2$ reducing to $y_i$, where $x,y_1,\ldots,y_{d-2}$ form a basis of $L$. Such lifts are obtained by the first assertion on $\mathcal F_2$ and averaging. At fresh single-prime directions $\delta$ one can prescribe simultaneously
$$
            l_\delta=0,\qquad
             (B_\delta(X,Z_i))_{i=1}^{d-2}
                        \text{ arbitrary in } k^{d-2}.             \tag{3}
$$
The argument applies to any independent list starting with $x$, with these lifts fixed before choosing the prime.

Here are the cochain details. For $X,Z_i$ choose invariant cocycle representatives and primitives
$$
                    d\theta_i=[X\cup Z_i]_2 .
$$
They exist by the local vanishing just proved and Brauer reciprocity, and can be taken anti-invariant by the sign of the pairing. Include these cochains in the fixed splitting and Frobenius prescriptions exactly as in the split prescription, along with the primitives for $W$. At Frobenius $g$ acting by $-1$ on $V$ and trivially on the cyclic field, the value for (3) is a common nonzero scalar times
$$
       \theta_i(g)-[(g-1)^{-1} X(g),Z_i(g)]_2.                       \tag{4}
$$
Indeed $[u\cup Z_i]_2-\delta\cup\theta_i$ is closed, the local finite corrections at the two new places use $X=ds_X$, and all other terms are split or unramified. The two new contributions add, since $\delta$ and the corrected primitive both change sign. The same normalization of the tame inertia value can be used for every pair.

Put $B=FK(E[p])$ with $K=\mathbf Q(\sqrt{-3})$. Over $B$ the character $\chi$, the vector evaluations of $W$ and the fixed splitting radicals have respective scalar weights zero, one and two. The first is onto by ramification and the second fills $\operatorname{Hom}(W,V)$ by the finite evaluation argument. They can be varied independently with the radicals fixed. One may start with $g$ over the scalar $-1$ fixing the radicals as in the split prescription, also fixing $D_\chi$ by disjointness. The commutators realizing $l_\delta=0$ there preserve $\chi=0$. Fix one such initial Frobenius by the finite Chebotarev construction. Its mixed values can be changed as follows.

Take $s\in G_B$ with $\chi(s)=1$ and zero vector translations, and $a\in G_B$ with $\chi(a)=0$, sending $x$ to a chosen vector $v$ and the other basis elements to zero. Both may fix the radicals. On their commutator $u=[s,a]$ the coefficient action on $T_2$ is trivial, the first evaluations all vanish, and
$$
                         X(u)=t v,\qquad Z_i(u)=0.
$$
Indeed on $G_B$ the representation is $1+t\chi$ on the two coordinates, and conjugation by $s$ changes a pure translation of $a$ by $t$ times its first value. Choose $b\in G_B$ fixing $D_\chi$ and the radicals with $y_i(b)=c_i w$ and $x(b)=0$, where $e_p(v,w)=1$. On the subgroup fixing $B D_\chi$ the $T_2$-valued cocycles are homomorphisms. On $[u,b]$ their values are zero and the primitive changes by $\pm c_i$ by its displayed coboundary identity. Every primitive for the first form is unchanged there because all first evaluations on $u$ vanish. Multiplication of the initial $g$ by $[u,b]$ keeps the correction part in (4) fixed. All requirements use continuous finite cochains, so one finite normal quotient and Chebotarev realize the resulting data at infinitely many primes. This proves (3).

## The actual lift forces a single third-level line

Use the lift in (2) of the first moment proof. Choose its specialization $\widetilde X\in\mathcal F_3$ at $\epsilon=0$ fixed for all fresh directions by undoing the scalar series there. Project to the positive reflection part, letting reflection act on $t$ by negation and fixing $\epsilon$. This preserves finiteness and the specified leading coefficients since $Y$ and its derivative take values in $S$. Take $X$ to be the truncation to $T_2$.

If $\widetilde Z\in\mathcal F_3$ and $Z$ is its truncation, then
$$
                         B_\delta(X,Z)=0                            \tag{5}
$$
for every fresh direction used in (3). In fact for the twist by $1+\epsilon t\delta$ the pair $\widetilde X,\widetilde Z$ has zero obstruction by the actual finite lift. To calculate this obstruction one may take as its correction $t u$ where $u$ is any correction for $X$ on $T_2$, since $t T_3$ is naturally $T_2$. The finite local corrections may be taken the same way. At the fixed split places the correction is zero, at good unramified places use unramified corrections, and at the new places the condition is automatic. Since $[tu,\widetilde Z]_3=[u,Z]_2$ the result is (5). If an independent $y$ in $L$ had a third lift, take its invariant lift by averaging. Formula (3) with this single test gives a contradiction to (5). Thus the projection from $\mathcal F_3$ has image exactly $kx$.

The residual dimension of $\operatorname{Sel}_{p^\infty}(H/F)[z]$ is $d+1$ and the dimensions liftable to levels two and three are $d-1$ and one. This uses the isogeny Kummer sequences and absence of $H(F)[z]$, and the coefficient projections agree up to units with multiplication by $z$. Since the actual trace is nontorsion it contributes at least one divisible $\mathcal O$-line. The ranks at the three levels therefore force exactly one divisible line, two length-one factors and $d-2$ length-two factors. The divisible line is entirely supplied by the points. This proves (2).

## The differential is onto

For fresh directions satisfying $l_\delta=0$, equation (3) of the first moment proof gives $dY_\chi(\delta)\in L$. If this derivative is a multiple of $x$, multiply the actual lift by $1-c\epsilon$ to make its derivative zero at $t=0$. It follows that
$$
                       B_\delta(X,Z_i)=0\qquad\text{for all }i.       \tag{6}
$$
Indeed the $\epsilon$-part of a cocycle for the lift can be made divisible by $t$ by subtracting a coboundary, because its reduction is the zero cohomology class. Dividing that part by $t$ gives a correction for the twist $1+\epsilon\delta$ of $X$ on $T_2$. This gives a finite global lift. To verify locality, before the division take the submodule $T_3+\epsilon t T_3$ in the deformed module and then map to $T_2+\epsilon T_2$ by truncating the constant part and dividing the second part by $t$. The submodule inclusion pulls back the finite condition by the flat exact sequence at $p$ and by inertia away from $p$, and the quotient map preserves it. This proves (6).

Choose $d-2$ fresh directions giving the coordinate vectors in (3). For every linear combination of them the lift with fixed specialization exists, using the full finite set in the first moment proof, and (6) still holds if the derivative lands in $kx$. The pairing values are linear in this combination. Thus these derivatives are independent modulo $kx$, and they span $L/kx$. A further fresh direction with $l_\delta(x)\ne0$ gives a derivative outside $L$. Since $dY_\chi(\chi)=h x\ne0$ by homogeneity, this proves (1) by interpolation. Finally each nonzero value is the first Kummer of a divided point up to units. It becomes an ordinary point class over its own field by the cyclic moment identity. Taking a finite set of values spanning $S$ proves the restriction assertion.
