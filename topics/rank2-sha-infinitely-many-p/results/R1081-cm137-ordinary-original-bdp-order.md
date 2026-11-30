# R1081：E137普通支的原BDP阶数桥

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

补[原超奇异BDP桥](R1081-cm137-original-bdp-three-coefficients.md)的互补普通支。结论现在涵盖所有充分大且分裂于k=Q(√−7)的p；后接[固定Taylor判据](R1082-fixed-taylor-original-bdp-mellin.md)和[固定Hurwitz–Bernoulli全分母](R1082-fixed-hurwitz-bernoulli-original-order.md)。原序列分母无穷仍未证明。

Let $E:y^2=x^3-137^2x$, $K=\mathbf Q(i)$, $k=\mathbf Q(\sqrt{-7})$ and $N=32\cdot137^2$. Both primes dividing $N$ split in $k$, $h_k=1$, and $k^\times_{\rm tors}=\{\pm1\}$. Take $p\ge7$ good and split in both $k$ and $K$. Write $J$ for the augmentation prime of the anticyclotomic $\mathbf Z_p$-extension of $k$, and $\mathscr B_p$ for the original BDP **square root** for $(E,k)$ with the classical Heegner orientation. Write $s_\pm$ for the dimensions of the two conjugation eigenspaces of the rational usual Selmer group over $k$. Then
$$
 \operatorname{ord}_{J}\mathscr B_p\ \geq\ \max(s_+,s_-)-1 .
 \tag{1}
$$
Together with the previously proved supersingular case, (1) covers every sufficiently large rational $p$ split in $k$.

## Ordinary Heegner system for this representation

The two eigenlines of $T_pE$ over $K$ correspond to the two primes above the split CM prime $p$. Inertia at either place acts on the formal line by the cyclotomic character times an unramified character and trivially on the other, étale line. Both inertia subgroups occur inside $G_{kK}$, as both quadratic fields split at $p$. Their reductions generate the split Cartan. Since $K\ne k$, an element of $G_k$ conjugates the CM action and exchanges these lines. Consequently the residual $G_k$-module is absolutely irreducible. The commutator of a swapping element with a diagonal member $(u,1)$, for $u\ne1$ in $\mathbf F_p^\times$, has diagonal entries $u,u^{-1}$ in some order. This commutator has no eigenvalue 1. It follows that $E[p]$ has no fixed vector over **any** abelian extension of $k$. In particular this holds over the whole ring-class tower attached to each auxiliary Kolyvagin product.

Apply the proofs of Howard, *The Heegner point Kolyvagin system*, Proposition 2.1.3, Theorems 2.2.10 and 2.3.1. We verify the places where its running surjectivity assumption enters. For each arithmetic height-one specialization used in the proof of Theorem 2.2.10, the residual representation is $E[p]$ extended by scalars, because the image of the pro-$p$ anticyclotomic group modulo the maximal ideal is trivial. This verifies H.1; H.0 is freeness of rank two. In $F=k_\infty k(E[p^\infty])$ the Galois group over $k$ has a central element acting as $(-I,1)$ on the Tate module and anticyclotomic tower. Indeed lift the residual $-I$ to their joint image and take the limit of $p^{2j}$-th powers: the matrix $-I(1+pA)$ tends to $-I$ and the pro-$p$ anticyclotomic coordinate tends to 1. The joint image is compact. This element acts on the residual module by $-1$, so Sah's lemma supplies the vanishing of $H^1(F/k,E[p])$ required by H.2. The specialization is trivial on $G_F$, and $\mu_{p^\infty}\subset F$ by the Weil pairing.

For H.3–H.5 use the proof of Proposition 2.1.3. The rational Greenberg conditions are propagated to the integral quotients and are Cartesian there. The two ordinary lines at the conjugate $p$-places give the self-dual condition with pairing $e(v,cw)$, and the residual conjugation has eigenvalues $1,-1$ and preserves the semilocal conditions. These steps use the ordinary filtration, the Weil pairing and the anticyclotomic inversion, all valid here. Away from $p$ the two bad primes are split and potentially good additive, with no inertia invariants on $E[p]$ at these large primes. The primes over $p$ are totally ramified in $k_\infty/k$ by the split ring-class exact sequence and $h_k=1$. The local verifications of Howard §2.3 for all the derived classes use the norm relations and this total ramification. In particular the norm-surjectivity for the residue-field torsion used there follows from the vanishing of $H^1$ of a finite-field Galois group on $\widetilde E[p^\infty]$ in the ordinary étale direction, followed by the finite cyclic Herbrand-quotient argument (end of the $v\mid p$ case). No large-image hypothesis is required for these local steps. Globally the injections in the finite class descents and the uniqueness of the divisions in the finite–singular comparison use precisely the absence of $p$-torsion over ring-class fields established above. Non-anomalous reduction holds: the Hasse interval for $p\ge7$ has only $p$ as a possible positive multiple of $p$, while $4\mid\#E(\mathbf F_p)$ by the four distinct rational $2$-torsion points.

To identify the actual initial class, let $\alpha$ be the unit root of $X^2-a_pX+p$. Use Howard's $P_j[n]$ in §2.3, the full trace of the conductor-$np^{j+1}$ Heegner point from the finite tame kernel to $k_j[n]$. At levels $j\ge1$ take
$$
 Q_j[n]=\alpha^{-(j+1)}(P_j[n]-\alpha^{-1}P_{j-1}[n]).
$$
For $j\ge2$ the trace to $j-1$ equals $Q_{j-1}[n]$, since $\operatorname{Tr}P_j[n]=a_pP_{j-1}[n]-P_{j-2}[n]$ and $\operatorname{Tr}P_{j-1}[n]=pP_{j-1}[n]$. At $j=0$ take the trace of $Q_1[n]$. This agrees with the split ordinary stabilization at the bottom level by the two Frobenius factors. The norm and reduction congruences at auxiliary primes $\ell$ hold for the two summands term by term. Hence Howard's derivative construction applies to this stabilized family, and the automorphisms in the finite–singular relations change no initial class. Equivalently Howard's Theorem 2.3.7 makes his leading class a generator of the full inverse limit of modules spanned by the traced Heegner points; the stabilized physical system lies in that module. Replacing a generator by a nonzero multiple only weakens the one divisibility used here.

## The direction and the physical disk

Let $S$ be the compact ordinary Selmer group over the anticyclotomic algebra, $X$ its discrete counterpart's dual, and $\kappa$ the original ordinary Heegner class just described. If $\mathscr B_p=0$ identically, (1) holds with infinite left side. Otherwise the ordinary explicit reciprocity law gives $\kappa\ne0$. For $N^-=1$ this is the weight-two case of Castella–Hsieh Theorem 5.7; Burungale–Castella–Kim Theorem 4.4 writes it as $\mathrm{Log}_{\mathfrak p}(\mathrm{loc}_{\mathfrak p}\kappa)=-\sigma_{-1,\mathfrak p}\mathscr B_p$, with finite cokernel for the logarithm. Their residual absolute irreducibility over $k$ holds as above. Howard's argument now gives rank one for $S,X$ and
$$
 \ell_J(X_{\rm tors})\le 2\ell_J(S/\Lambda\kappa).
$$
Use Burungale–Castella–Kim Theorem 5.2 and its equations (17)–(18), with the ordinary rank-one localization and $c_J=\ell_J(\operatorname{coker}(\mathrm{loc}_{\mathfrak p}))$. They give, after unramified coefficient extension,
$$
 \ell_J(X_{\emptyset,0})=\ell_J(X_{\rm tors})+2c_J,\qquad
 \operatorname{ord}_J\mathscr B_p=\ell_J(S/\Lambda\kappa)+c_J.
$$
This implication requires $H^0(k,E[p])=0$ and the explicit reciprocity input. No equality of main conjectures from their Theorems 3.2 or 5.1 is invoked. For $X_{\emptyset,0}$ the discrete conditions are relaxed at $\mathfrak p$ and strict at $\bar{\mathfrak p}$. This is $X_{\bar{\mathfrak p}}$ in Castella–Hsu–Kundu–Lee–Liu, Theorem 1.5(ii). Their localization hypothesis holds as the two fixed independent rational points include a nontorsion point, whose image in each local $E(k_v)\otimes\mathbf Q_p$ is nonzero. Their bound on the algebraic characteristic order gives
$$
 2\max(s_+,s_-)-2\le\ell_J(X_{\emptyset,0})\le2\operatorname{ord}_J\mathscr B_p.
$$

In particular, by $p$-parity and the rank-two lower bound for $E$, infinite usual $\Sha(E/\mathbf Q)[p^\infty]$ implies $\mathscr B_p\in J^3$. Since the same physical BDP square root is used, the vanishing of its first three coefficients is the original class-number-one, $x^{-1}$-weighted measure at the marked CM point, with all Teichmüller directions. In the ordinary case its cusp form is $f^\flat=f-a_p V_p f+pV_p^2 f$. In the Gaussian theta expression, the primitive set consists of all $(u,v)\in\mathbf Z_p^2$ such that $p\nmid u^2+v^2$. Writing $i_p^2=-1$ in $\mathbf Z_p$, this deletes the union of the two lines $u=\pm i_pv$ modulo $p$. Their intersection occurs once. In the supersingular case only $(u,v)\equiv(0,0)$ is deleted. Combined with the fixed divided Hurwitz–Bernoulli sequence criterion, finiteness of the set of usual-Sha-good primes for $E$ would now force simultaneous integrality of that entire sequence outside one finite set of primes. Deciding the relevant denominators for the original eigenform remains open.

Primary sources: https://arxiv.org/pdf/1202.6340 §§2.1–2.3; https://arxiv.org/pdf/1908.09512 Theorems 4.4 and 5.2; https://arxiv.org/pdf/1505.08165 Theorem 5.7; https://arxiv.org/html/2308.10474v2 Theorem 1.5(ii).


## Root check at the augmentation prime

Only the Kolyvagin-system inequality is used from Howard. In Burungale–Castella–Kim Theorem 5.2 the hypotheses for the equivalence are stated separately from the surjectivity and ramification conditions of their Theorem 5.1. The root checked the proof and equations (17)–(18): the local cokernel occurs twice in the algebraic characteristic length and once in the square-root order. The resulting direction is
\[
 2(\max(s_+,s_-)-1)
 \ \le \ell_J(X_{\emptyset,0})
 \ \le 2\operatorname{ord}_J\mathscr B_p .
\]
The factor from reciprocity and the fixed change of modular parametrization are units at all the primes under discussion. The same centered Serre–Tate measure therefore appears in the preceding fixed-sequence results.

At a split CM prime the two distinct ordinary inertia axes and a swapping element suffice for residual absolute irreducibility and for the absence of \(p\)-torsion over every abelian ring-class extension. Full \(GL_2\) image is not asserted. The central limit \((-I,1)\) acts by \(-1\) on the residual module and verifies the precise \(H^1\)-vanishing needed in Howard H.2.

If only finitely many primes had finite usual entire \(\Sha(E_{137}/\mathbb Q)[p^\infty]\), the fixed sequence \(b_nH_n^3\) would consequently be integral outside one finite set. The genuine higher-level counterexample already recorded shows why this consequence alone is insufficient to contradict that supposition.
