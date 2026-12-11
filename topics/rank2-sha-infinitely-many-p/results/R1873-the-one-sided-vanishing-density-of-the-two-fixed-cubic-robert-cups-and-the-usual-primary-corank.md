# R1873 — The one-sided vanishing density of the two cubic Robert cups and the usual primary corank

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-one-sided-vanishing-density-of-the-two-fixed-cubic-robert-cups-and-the-usual-primary-corank.md)。以下保留全部证明正文。

# The one-sided vanishing density of the two cubic Robert cups and the usual primary corank

Fix the curve $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the cubic $A=K(\sqrt[3]{10})$, and the old set $S_0$ including the study prime and archimedean places, as in [the fixed strict dual calculation](../notes/2026-12-11-the-fixed-strict-selmer-dual-detected-by-differences-of-the-two-cubic-robert-cups.md). Take any sufficiently large good inert $p$, put $\mathcal O=\mathcal O_{K,p}$, $F=K_p$, $Q=p^2$, $b=p^a$, $O_a=\mathcal O/b$ and $T_b=E[b]$. Use the Weil pairing and the usual CM conjugation on its adjoint to identify the dual coefficient with $E[b]$. Write $W=E[p^\infty]$ and
$$
Y_\infty=\ker\left(H^1(G_{K,S_0},W)\longrightarrow
                    \bigoplus_{v\in S_0}H^1(K_v,W)\right).
$$
In finite precision denote the same kernel with coefficient $T_b$ by $Y_a$. Complex places make no contribution. We give a prime density whose denominator is specified without testing the localization of any Selmer group. Its decay rate recovers the usual primary corank, including the distinction between a nontrivial finite group and an infinite primary group.

## The prescribed prime population

Use precisely the finite torsion, old ray, and $S_A$-unit Kummer conditions of the fixed strict dual calculation. Thus $q=\lambda\bar\lambda$, all old and $b$-torsion markings split, the prescribed action modulo $p^{a+1}$ gives $v_p(q-1)=a$, and the fundamental units and principalizers over $A$ at $S_A$ are $b$th powers at the marked $w_0\mid\lambda$. We prescribe the value $1$ of each of the two nontrivial cubic projections $e_\chi z,e_{\chi^{-1}}z$ at $\operatorname{Fr}_{w_0}$, in one basis of $T_b$. Here $z$ is the actual smoothed Robert class from the original curve. Its two columns split off modulo the full usual group because their two local singular eigencoordinates are primitive in distinct cubic sectors for all sufficiently large inert $p$. These conditions are simultaneous for every $a$ by the joint Cartan and Kummer calculation in the cited note. **There is no Frobenius condition on a Mordell–Weil or Selmer class in this population.**

We count Frobenius with marks. More explicitly, pass to a finite normal quotient containing all the data below, use uniform counting of Frobenius elements, and condition on the indicated old, torsion, unit and Robert prescriptions. On rational primes this means weighting each conjugacy class by the fraction of its elements carrying the required marks and readings. Chebotarev gives exactly the indicated conditional counting measure; enlarging the quotient preserves it. This specifies the frequency even when a bare rational prime admits more than one compatible marking. A generator of tame inertia at $w_0$ is normalized by the compatible roots of unity in the marked torsion field. Replacing the generator by a unit multiple rescales both cups together.

Let $\eta$ be the order-$b$ additive ray character over $A$ ramified only at $w_0$ and taking value $1$ on this generator. It is zero at all places in $S_A$, by the principalizer conditions and $p\nmid h_A$. Put $S_\lambda=S_0\cup\{\lambda\}$, with **one** added prime of $K$. The following element is defined over this one-sided set:
$$
 X_\lambda=\operatorname{Cor}_{A/K}\bigl(
             (e_\chi z-e_{\chi^{-1}}z)\cup\eta\bigr)
             \quad\in H^2(G_{K,S_\lambda},T_b).
$$
Equivalently it is the difference of the two transferred cups with opposite projectors on $\eta$, by invariance of transfer. The two individual cups have equal primitive evaluation at $\lambda$, and all other local evaluations vanish. We take $P_a$ to be the marked conditional density of $X_\lambda=0$ in the indicated restricted global cohomology group.

## The exact density at finite precision

For every $a\geq1$ one has
$$
 P_a={1\over |Y_a|^2}
       \sum_{l\in\operatorname{Hom}_{O_a}(Y_a,T_b)}
                         |\operatorname{im}l|.                         \tag{1}
$$
Indeed, the evaluation of $Y_a$ at the marked Frobenius is a uniform $O_a$-linear functional $l$ with values in the free line $T_b$. Restriction to $A$ is injective as $[A:K]=3$ is invertible. The full Cartan translation result supplies the full dual on the usual group together with the two independent Robert columns; maps on $Y_a$ extend since $O_a$ is self-injective on finite modules. The $S_A$-unit radical conditions do not alter this translation group, as its central weight differs from the cyclotomic weight. Thus the possible $l$ occur on equally large fibers of the conditioned finite group, and their number is $|Y_a|$.

Fix one $l$. The strict dual over $S_\lambda$ equals $\ker l$: strictness at the newly allowed place implies descent to unramified cohomology there, and the unramified localization of an old class at $\lambda$ is given by $l$. No localization is imposed at the conjugate prime. Restricted Poitou–Tate duality identifies the locally zero target for $X_\lambda$ with $(\ker l)^\vee$. On the given fiber $X_\lambda$ is uniform in that whole group. Here are the details ensuring uniformity with the smaller strict group. For an additive generator $y$ of $\ker l$ of order $b'\mid b$, use its lift to the smaller coefficient $T_{b'}$ and a cochain $h_y$ on the old group over $A$ with $dh_y=x\cup_e y$, where $x=e_\chi z-e_{\chi^{-1}}z$ is reduced to that precision. The reduction, existence and ambiguity of these primitives are as in the fixed strict dual calculation: the places of $S_A$ give zero invariants, $\operatorname{Pic}(\mathcal O_{A,S_A})[p]=0$, and Kummer classes of the $S_A$-units evaluate trivially at the marked place. There are finitely many choices of $l,y$ to accommodate when constructing a single finite normal quotient.

At every place above $\lambda$ the class $y$ is zero since it descends from $K$ with $l(y)=0$. The cochain formula for the restricted pairing reduces to $\pm h_y(\operatorname{Fr}_{w_0})$. The first-order readings of both $x$ and $y$ there vanish. Inside the finite Galois group, take translation lifts $t,v$ with $x(t)=1$, $t$ zero on $Y_a$, $x(v)=0$, and arbitrary $O_a$-linear $v$-evaluation on $Y_a$. Multiplication of Frobenius by $[t,v]$ preserves **all** of the first-order and radical data. Its effect on the pairing at each generator is addition of the Weil functional $e(1,y(v))$, in the compatible smaller coefficient. The perfect unramified $\mathcal O$-trace pairing and extension of linear functionals from $\ker l$ to $Y_a$ give all of $(\ker l)^\vee$. Each multiplication is a permutation of the same finite fiber. The number of marked elements giving any one pairing is consequently constant on the target. The conditional zero probability is $1/|\ker l|$. Averaging this expression proves (1).

## Passage to the usual primary group

For sufficiently large inert $p$, the finite and infinite strict groups satisfy $Y_a=Y_\infty[b]$. Indeed $W(K)=0$, $W(K_p)=0$ by the tame action on CM $p$-torsion, and $W(K_v)=0$ at the fixed finite old places outside $p$ after discarding finitely many $p$. The last assertion follows from the finiteness of prime-to-residue-characteristic torsion over a fixed nonarchimedean local field for this fixed curve. The exact sequence for multiplication by $b$ on $W$ now gives the global and local identifications, with complex places handled directly. The usual finite local conditions at all good places outside $S_0$ are the unramified ones. At the fixed bad places they are zero for these large $p$.

Write $Y_\infty\simeq(F/\mathcal O)^s\oplus N$ with $N$ finite. The localization of the usual $p^\infty$ Selmer group at $p$ maps onto the corank-one finite local condition. A nontorsion global point has a nonzero local logarithm; multiplication by $\mathcal O$ in its closure gives an open sublattice, which induces surjectivity on the divisible local group. Thus strictness removes exactly one $\mathcal O$-corank. Restriction from $\mathbf Q$ to $K$ decomposes the usual groups into the plus and minus quadratic slots at odd $p$. The minus curve is $3$-isogenous to $E$ over $\mathbf Q$, through the rational CM norm-three isogeny. As $[F:\mathbf Q_p]=2$ this gives
$$
        s=1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
                                                                         \tag{2}
$$
Here the rational rank is two. The strict group is cofinitely generated since it is a subgroup of the usual Selmer group.

For $a$ above the exponent index of $N$ we have $|Y_a|=Q^{as}|N|$. A random functional on the free part $O_a^s$ has image of index $Q^d$, where $d$ is the minimum of the valuations of $s$ independent uniform scalars, truncated at $a$. Values of the functional on $N$ all lie in $p^{a-e}O_a$ for fixed $e$ with $p^eN=0$. Thus they have no effect when $d<a-e$, and the probability of the complementary event is $Q^{-s(a-e)}$. In particular the mean value of $|\operatorname{im}l|/Q^a$ tends to
$$
   \sum_{j\geq0}Q^{-j}(1-Q^{-s})Q^{-sj}
                ={1-Q^{-s}\over1-Q^{-(s+1)}}.
$$
Consequently
$$
 \lim_{a\to\infty}Q^{a(s-1)}P_a
           ={1-Q^{-s}\over(1-Q^{-(s+1)})|N|}.                         \tag{3}
$$

When the usual primary group is finite the factor $|N|$ can be read without a splitting choice. Let $I$ denote the index of the closure of the image of $E(K)\otimes\mathbf Z_p$ in the $p$-adic completion of $E(K_p)$. Then $|N|=I\,|\Sha(E/K)[p^\infty]|$. In fact the divisible part of the usual group over $K$ is the Mordell–Weil part, and its quotient is the given finite group. Split this sequence abstractly over $\mathcal O$ using divisibility. At $b$-torsion the finite summand maps into $p^{a-e'}O_a$ in the local finite line, where $p^{e'}$ kills this summand. For $a$ sufficiently large this is contained in the local Mordell–Weil image, whose index there is $I$. Comparing the orders of the global finite Selmer group, its local image, and its strict kernel gives the assertion independently of the abstract splitting.

Thus positivity of the limiting relative density, for one fixed study prime, is equivalent to finiteness of its whole usual primary group. At depth one, when $r=\dim_{\mathbf F_Q}Y_1$, the exact density is $(1+(Q^r-1)Q)/Q^{2r}$. Neither the existence of an auxiliary prime giving zero nor a positive density at a single finite depth yields a uniform lower bound in $a$. An independent estimate on these actual one-sided Frobenius conditions at unbounded study primes would be needed to deduce the asserted infinitude.