# Vanishing of the moving residual usual Selmer corners in the E137 dihedral tensor

**会话核验：2026-11-30。** 本文 N1–N4 指[真实四次类角色及双诱导](R1082-genuine-quartic-class-character-and-two-inductions-through627.md)的独立 CRT 子列。根已直接阅读 Burungale–Flach 原文 Corollary 2 及紧随的 rational CM 适用说明，逐项核验移动坏素 p、最小 Néron 模型、统一 Mellin 界及整个 usual 局部条件；这里清除的是三个伴随角。

Use the separate progression and the genuine dihedral weight-one representation $\rho$ of (N1)–(N4), where $\operatorname{ad}^0\rho=\chi_L\oplus\chi_{-132}\oplus\chi_{19p}$, $L=\mathbf Q(\sqrt{-627p})$. The three rational quadratic twists of $E=E_{137}$ in this adjoint are $E_{137\cdot627p}$, $E_{137\cdot33}$ and $E_{137\cdot19p}$. Their analytic rank zero, including for each of the moving additive twists, follows from the separate $2$-descent. Throughout, take the usual Kummer Selmer condition at every place, including the research prime.

**O1. The moving prime does not divide the order of the finite group.** In fact, fix any positive odd squarefree $c$ and consider large odd $p\nmid c$ for which the congruent-number curve $A=E_{cp}$ has analytic rank zero. Burungale–Flach, *The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication*, Corollary 2 (pp. 4–5), prove the exact BSD formula in this case. Their Theorem 1.1 assumes the full CM by $\mathcal O_K$, $F(E_{\rm tors})/K$ abelian, and nonvanishing over $F$. Here $F=K=\mathbf Q(i)$, all CM is defined there and the action on torsion is abelian. Since the rational curve is isomorphic to its $-4$ quadratic twist, $L(A/K,1)=L(A/\mathbf Q,1)^2\ne0$. The field of definition $F^+=\mathbf Q$ is the fixed field of complex conjugation. Corollary 2 descends the full BSD formula to $\mathbf Q$ with the usual real Néron period, and the sentence immediately following its proof explicitly includes every rational CM elliptic curve with nonzero central value. No good-reduction hypothesis at the variable prime is required. Source: https://arxiv.org/pdf/2206.09874 .

For an odd squarefree positive $n$ the model $E_n:y^2=x^3-n^2x$ has discriminant $64 n^6$. All valuations of this integral discriminant are less than twelve, so this model is minimal at every prime and $dx/(2y)$ is a global minimal differential. Transporting that differential under the real twist isomorphism gives the exact full-period equality $\Omega_n=\Omega_1/\sqrt n$. The real component index is the same for each positive twist. For the fixed $c$ under consideration $N(A)\ll_c p^2$: the previously good prime $p$ contributes exponent two from the tamely ramified quadratic twist of an unramified two-dimensional representation, and only finitely many local types at the old bad places can occur.

For the associated normalized weight-two newform of positive root number the Mellin integral split at $1/\sqrt{N(A)}$, followed by its functional equation on the lower half, gives the exact central formula
$$
 L(A,1)=2\sum_{n\ge1}\frac{a_n(A)}n
                                 e^{-2\pi n/\sqrt{N(A)}} .
$$
Here $|a_n(A)|\le d(n)\sqrt n$ by the elliptic good-prime bound with its prime-power recurrence and the bad Euler factors. From $\sum_{n\le x}d(n)\ll x\log(2x)$ and partial summation (or dyadic decomposition of the exponential tail),
$$
             |L(A,1)|\ll_c\sqrt p\log(2p).
$$
The rational torsion is uniformly bounded. For the two moving $c$ used here this also follows directly from the reductions at $5$ and $7$, good for all large $p$: the part prime to $5$ injects into $A(\mathbf F_5)$ and its $5$-primary part into $A(\mathbf F_7)$, both groups having bounded order. In the general fixed-$c$ assertion choose two fixed distinct good odd primes instead. All finite Tamagawa factors are positive integers. Thus the proved rank-zero BSD formula gives the uniform integer bound
$$
  1\le |\Sha(A/\mathbf Q)|=
    \frac{L(A,1)}{\Omega_A}
           \frac{|A(\mathbf Q)_{\rm tors}|^2}{\prod_q c_q(A)}
                    \ll_c p\log(2p)<p^2
$$
for all sufficiently large $p$. The nondegenerate Cassels–Tate pairing on the odd primary part of the finite Tate–Shafarevich group is alternating for an elliptic curve with its canonical principal polarization. A nontrivial $p$-primary subgroup would therefore have order at least $p^2$. It follows that $\Sha(E_{cp}/\mathbf Q)[p^\infty]=0$. The usual $\operatorname{Sel}_p$ and $\operatorname{Sel}_{p^\infty}$ are also zero for such a rank-zero twist once $p$ exceeds its uniform torsion bound.

**O2. The integral four-corner statement.** O1 applies to $c=137\cdot627$ and $c=137\cdot19$ by (N3). For $E_{137\cdot33}$ the curve is fixed and its finite rank-zero Tate–Shafarevich group, together with its rational torsion, has no $p$-part for sufficiently large $p$. Hence the three complementary usual residual Selmer groups in $E[p]\otimes\rho\otimes\rho$ vanish. The projectors on the four character summands are integral since $p$ is odd, and the local conditions here are by definition the direct sum of the usual local Kummer conditions transported from the four rational twists. Equivalently over the biquadratic field $F_0=L K_1$ the four eigenspaces for $\operatorname{Gal}(F_0/\mathbf Q)$ of the full Kummer Selmer group identify with these four twists: restriction and corestriction recover each character component since $[F_0:\mathbf Q]=4$ is prime to $p$, and the local Kummer maps commute with both operations, including at $p$. In particular,
$$
       \operatorname{Sel}_p(E/\mathbf Q)\xrightarrow{\sim}
                      \operatorname{Sel}_p(E/F_0).
$$
The same equality holds at every $p$-power level with the same usual conditions.

There is also an exact rational period scale on this node. For the three squarefree twisting factors $a=33,19p,627p$ the full real periods are $\Omega_{137a}=\Omega_{137}/\sqrt a$ and
$$
       33\cdot19p\cdot627p=(627p)^2 .
$$
Every Tamagawa number of these curves is a $p$-unit for $p>3$: the curves have potentially good reduction at every finite place, and their additive Kodaira component groups have order at most four. The rational torsion orders are uniformly prime to $p$ as above. By the same exact rank-zero BSD formulas the three individual $L(E_{137a},1)/\Omega_{137a}$ are rational $p$-units, so
$$
             627p\cdot\frac{L(E_{137},\operatorname{ad}^0\rho,1)}
                                     {\Omega_{137}^3}
                            \in\mathbf Z_{(p)}^\times .
$$

With the self-dual residual Selmer complex whose local conditions include full local $H^0$ and usual Kummer $H^1$, each of the three complementary complexes is acyclic. Its global $H^0$ is zero by absence of rational $p$-torsion, its $H^1$ is the just-computed usual Selmer group, and its other two groups are the duals by Poitou–Tate duality and self-orthogonality under the local Tate pairings. For a proposed deformation this proves an integral elimination statement only after its local complexes and their base change have been identified with these conditions. It neither imposes those conditions on an arbitrary deformation nor bounds the remaining original $E_{137}$-Selmer group.


## Alternating pairing source

For the nondegenerate alternating pairing on the elliptic-curve Tate–Shafarevich group modulo its divisible part, see Cassels' result as stated and used in Poonen–Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, Annals of Mathematics 150 (1999), 1109–1149, https://arxiv.org/abs/math/9911267 . Finiteness here has already been proved by the CM BSD theorem before the square-order implication is used.
