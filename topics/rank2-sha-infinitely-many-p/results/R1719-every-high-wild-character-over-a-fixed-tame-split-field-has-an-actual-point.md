# R1719 — Every high wild character over a fixed tame split field has an actual point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-every-high-wild-character-over-a-fixed-tame-split-field-has-an-actual-point.md)。以下保留全部证明正文。

# Every high wild character over a fixed tame split field has an actual point

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$ and its [marked modular curve and CM orbit](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Let $p$ be a sufficiently large prime of good ordinary reduction for $E$. Write $F_\infty/F$ for the anticyclotomic $\mathbf Z_p$-extension in the ring class tower and $F_m$ for the layer of degree $p^m$. Let $D/F$ be a fixed finite abelian $p$-subextension of ring class fields of squarefree conductor on good primes split in $F$, avoiding $p$ and the level. The fields $D,F_\infty$ are disjoint over $F$, by the class number one ring class description. Write $G=\operatorname{Gal}(D/F)$ and $\Gamma=\operatorname{Gal}(F_\infty/F)$.

There exists $a=a(D,p)$ such that, for every character $\theta$ of $G$ and **every** character $\psi$ of $\Gamma$ of order $p^m$ with $m>a$,
$$
                    (E(DF_m)\otimes\overline{\mathbf Q}_p)_{\theta\psi}
                                  \ne0 .                             \tag{1}
$$
Here the group acts on points, leaving the coefficients fixed. In particular at these levels this holds for all extensions of the fixed tame character, even though Galois conjugation fixing its values can have several orbits. No uniformity of $a$ in the tame field is asserted.

## Initial nontriviality with the exact tame character

For each $\theta$ use its exact tame conductor $c$, a product of a subset of the split primes, with $c=1$ allowed. Work first in the subfield $D_\theta$ cut out by $\theta$. The ring class groups at $cp^{m+1}$ are the product of the local unit quotients at $c$ and at $p^{m+1}$, since the class number is one and the only quadratic-field units are rational. At $p$ the quotient decomposes as a torsion factor of order $p-\chi_F(p)$ and a cyclic group of order $p^m$. On the torsion subgroup of the tower prescribe $\theta$ on the tame part and the trivial character on the torsion factor at $p$.

Use E. Aflalo and J. Nekovář, [*Non-triviality of CM points in ring class field towers*](https://webusers.imj-prg.fr/~jan.nekovar/pu/ntcm.pdf), Israel J. Math. 175 (2010), §§2.4, 3.2, 4.2 and Theorem 4.3.1. We verify the test on the fixed curve. The ground field there is $\mathbf Q$, the quadratic field is $F$, the single varying prime is $p$, and the quotient of the Jacobian is the elliptic quotient $E$ (or its rational isogeny class). At $p$ the level is maximal and the representation unramified, hence both newness and goodness there hold. Start with the marked CM point of conductor one, make one downward step at each prime of $c$ and then follow a descending path at $p$. These points are in a single $p$-isogeny class, with conductors $cp^{m+1}$. The map formed using the Hodge class as in the theorem differs from the elliptic quotient map by an integer scaling and a translation, which have no effect on nontrivial character nonvanishing.

In the notation of §2.4.3 the geometric part is supported at $c$ and $11$ only. At each prime $q\mid c$ the local differential is spherical before translation and the center for the order of conductor exponent one at $q$ is a neighbor off the split apartment. Its translates by the local unit quotient permute the $q-1$ off-apartment neighbors of the starting vertex simply transitively. The character on this quotient is nontrivial by the choice of $c$. The resulting nonzero weighted sum of vertices has coefficient sum zero and maps to a nonzero vector in the local representation by Proposition 3.2.2(5) at distance one. Here the unit quotient is viewed as a subgroup of the torus modulo rational scalars. At the ramified prime $11$ the geometric quotient has order two. Its nontrivial element carries the maximal-order lattice to the adjacent lattice obtained by multiplication by a ramified uniformizer of norm valuation one. The two spherical vectors are independent, since the neighbor has nonzero image modulo the central spherical line by Proposition 3.2.2(4). The weighted sum there is nonzero as well.

These tests give the linear functional in Theorem 4.3.1 directly. The differential of the elliptic quotient is spherical at each tested prime, so the simultaneous weighted operator on it is nonzero by the tensor product decomposition. On the compact geometric torus modulo the center, project to the prescribed character (using the inverse convention for the action on differentials). On our vector this is the finite weighted sum just checked, up to normalization, since the local order units fix it. Compose that projector with a linear form nonzero on its image. This gives the prescribed equivariance and nonzero value, with no test-vector assumption at an additive bad prime.

The theorem now gives, for every sufficiently large $m$, at least one character of exact $p$-conductor $p^{m+1}$ with the specified torsion part whose CM point projection is nontorsion. We may invert characters or choose the opposite convention for projection. The assertion is about a nontorsion algebraic character sum and hence holds in the chosen $p$-adic realization after a choice of embedding. In particular for the prescribed tame part and some primitive $\psi$ the projection of
$$
       P_m=\operatorname{Tr}_{F[cp^{m+1}]/D_\theta F_m} f(x_m)
$$
is nonzero, since this trace acts by a nonzero integer there. Here $F[j]$ denotes the full ring class field of conductor $j$, and $x_m$ is the chosen point of conductor $cp^{m+1}$. We use a map normalized at the marked center. A fixed translation can also be removed from the following norm identities by taking compatible degree-zero CM divisors, or by applying a fixed wild difference which is nonzero on every primitive wild character.

## One integral power series for the chosen tame part

Take a topological generator $\gamma$ of $\Gamma$ and replace $P_m$ by $P'_m=(\gamma-1)P_m$. Then for $m\ge2$
$$
            \operatorname{Tr}_{m/m-1}P'_m=a_p P'_{m-1}-P'_{m-2}.
$$
Indeed at the positive-depth vertex there is one lower neighbor, and the $p$ upper neighbors form the trace from the next level. The Hecke operator acts on the elliptic Jacobian quotient by $a_p$, and the wild difference removes the constant. The degrees for the trace to $D_\theta F_m$ stay constant along this range and the fixed kernel factors restrict isomorphically at consecutive levels, giving the displayed identity after trace. Let $\alpha$ be the unit root of $X^2-a_pX+p$. Then
$$
                  U_m=\alpha^{-m}(P'_m-\alpha^{-1}P'_{m-1}),
                             \qquad m\ge1
$$
are trace compatible. At primitive wild characters for $m\ge2$ the second term has zero projection. Thus there is at least one nonzero primitive specialization of this system with the specified tame part.

For completeness, take $T=T_p E$ and the Shapiro Kummer classes over $F$ in
$$
 H^1\big(F,T\otimes\mathbf Z_p[\operatorname{Gal}(D_\theta F_m/F)]\big).
$$
The tautological twist and its evaluations use consistent inversion conventions throughout. The projection on group rings induces trace. We can choose **compatible cocycles** without any assertion about specializing a Selmer kernel surjectively. Take $g_*$ acting by $-1$ on $T$ and trivially on $D_\theta F_\infty$. Indeed the CM scalar $-1$ is available for sufficiently large $p$ over the compositum of $F$ and the CM field, and this involution is trivial on every common abelian pro-$p$ quotient. Each representative has a unique coboundary adjustment making its value at $g_*$ zero, because $g_*-1$ acts by $-2$. These adjusted cocycles are compatible, and after any character evaluation they are still zero at $g_*$. A nonzero such evaluated cocycle cannot be a coboundary even after inverting $p$.

Evaluate the tame variable at the chosen character, keeping the wild one. The values of the compatible cocycles are now vectors over $\mathcal O[[\gamma-1]]$ for the ring of integers generated by the character values. The nonzero specialization just obtained implies that at some group element one scalar coordinate is a nonzero power series. It has only finitely many zeros in the open unit disk by Weierstrass preparation. Consequently every sufficiently high primitive wild evaluation gives a nonzero cohomology class. Shapiro and the Kummer map give (1), since these classes are precisely the character projections of the point systems, and inclusion into $DF_m$ preserves nonvanishing. Taking the maximum threshold over the finitely many tame characters proves the result.
