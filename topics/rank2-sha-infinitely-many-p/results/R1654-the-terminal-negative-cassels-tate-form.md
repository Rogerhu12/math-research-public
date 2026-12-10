# R1654 — The terminal negative Cassels–Tate form is the old local graph

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-cassels-tate-pairing-on-a-terminal-negative-primary-is-the-old-local-graph.md)。以下保留全部证明正文。

# The Cassels–Tate pairing on a terminal negative primary is the old local graph

**Proved.** Keep the [terminal fields](../notes/2026-12-10-the-terminal-heegner-lines-and-the-exact-localization-rank-in-every-residual-dimension.md) $A/F$, with conductor set $I$ of size $n+1$. On the negative sign the old residual switched Selmer group at $I$ is zero. Let $\mathcal R$ be the negative residual group relaxed at $I$, with the ordinary finite conditions elsewhere. Locally write
$$
                     x_v=f_v(x)+t_v(x)\qquad (v\in I)
$$
in the finite and transverse lines for $V=E[p]$. Let $T_-$ be the old negative point class. Then restriction of the Weil–Châtelet images identifies
$$
             \mathcal R/\langle T_-\rangle
                   \ \simeq\ \Sha(E/A)[p^\infty]^- .
$$
For $x,y\in\mathcal R$ the perfect alternating pairing on the right is, up to the common convention of sign,
$$
 \boxed{\qquad
 \langle \operatorname{res} x,\operatorname{res} y\rangle_A
       =\sum_{v\in I}\operatorname{inv}_v e\big(t_v(x)\cup f_v(y)\big).
 \qquad}                                                           \tag{1}
$$
Here restriction in the left side includes the map to the usual primary. In particular the form is independent of the nonzero exponents of the cyclic character as long as the terminal hypotheses hold with the same places.

## Summing the correction before passing to cohomology

The presentation follows from the terminal calculation and Kummer: all the old negative local defects are killed by $p$, the old negative primary is zero, and the negative restriction kernel is zero. The kernel from the old points is just $\langle T_-\rangle$. The class $\operatorname{res} x$ belongs to the ordinary Selmer group since each transverse summand restricts to zero.

Write $M_j=(\operatorname{Res}_{A/F}E)[p^j]$, with diagonal $i$ and sum $N$. Choose a cocycle $Z$ in $M_2$ lifting $i x$ as a cocycle ($[p]Z=i x$). Such a lift exists: there are local Kummer lifts and $\Sha^2(F,M_1)=0$ by Shapiro and finite duality. Indeed over $A(V)$ an everywhere locally trivial class of degree one with coefficients in $V$ is zero by Chebotarev; the residual division group over $A$ has order prime to $p$ by the CM image. One can always correct a lifted class by a coboundary to match the chosen cocycle.

Lift $x$ to a cochain $\widetilde x$ with values in $E[p^2]$. Put $g=Z-i\widetilde x$ with values in $M_1$. Then $h=Ng$ is a global $V$-cocycle, since $dg=-i\,d\widetilde x$ and $Ni=p$ kills $V$. Keeping the sum at the cochain level matters because $H^1(F_v,V)\to H^1(F_v,E[p^2])$ need not be injective.

At a place $v$ use $f=x_v,t=0$ off $I$ and use the given finite/transverse decomposition on $I$. Choose a finite Kummer cocycle $F_v$ in $E[p^2]$ mapping to $f$ as a cocycle. At a conductor take $t$ represented by the additive tame character times a vector in $V$, and $f=x_v-t$. The diagonal $i t$ is a coboundary $dP$ for $P\in M_1$, since it restricts to zero upstairs. The tuple $P$ can be chosen with $NP=0$: its entries in cyclic order are an arithmetic progression in $V$ since the local action on $V$ is trivial, and $p$ is odd. Choose a lift $\widetilde P\in M_2$ with $N\widetilde P=0$, adjusting one coordinate by an element of $V$ if necessary. Off $I$ take $\widetilde P=0$.

The genuine local differences
$$
                    D_v=Z_v-i F_v-d\widetilde P
$$
are $M_1$-cocycles. Taking sums as **cochains** in the inclusion $V\subset E[p^2]$ gives
$$
                  ND_v=h_v+x_v-f=h_v+t .                            \tag{2}
$$
At a conductor $ND_v$ is transverse: under Shapiro this sum is corestriction, and restriction back to the ramified cyclic field is the sum of conjugates of a local $V$-class. The sum vanishes even if conjugation upstairs is nontrivial. Indeed $V$ is locally constant, so this action is a direct sum of two copies of the action on $H^1(A_w,\mathbf F_p)$, a space of dimension two (the residue characteristic differs from $p$ and the residue field contains $\mu_p$). On each copy a cyclic action of order dividing $p$ is unipotent of index at most two. Its norm is the $(p-1)$st power of the generator minus identity, hence zero for $p>2$. Thus also $h_v$ is transverse at every conductor by (2).

## The pairing

Use the standard computation of the Cassels–Tate pairing on $p$-Selmer classes by the differences of a global $p^2$-lift and local Kummer lifts (equivalently the Selmer pairing for $0\to E[p]\to E[p^2]\to E[p]\to0$; see A. Morgan and A. Smith, [*The Cassels–Tate pairing for finite Galois modules*](https://arxiv.org/abs/2103.08530), 2021 preprint). In the restriction of scalars use the product polarization. The local Kummer lifts are $i F_v+d\widetilde P$, and the second class is $i y$. Pairing with the diagonal amounts to taking the sum on the first factor, by the product Weil pairing. Thus up to the choice of order for the differences the answer is
$$
 \sum_v\operatorname{inv}_v e\big((h_v+t_v(x))\cup y_v\big).
$$
The $h$ contribution is zero by global reciprocity. The transverse lines pair to zero with each other locally, giving (1). In fact the last step only uses the sum identity (2), without requiring any separate local description of $h$. The negative primary is finite and equals its $p$-torsion, so the resulting form is perfect. This computation makes no assertion that the positive original classes admit the same presentation.
