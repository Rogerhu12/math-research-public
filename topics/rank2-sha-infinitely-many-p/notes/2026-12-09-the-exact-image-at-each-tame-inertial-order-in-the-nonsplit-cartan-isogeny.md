# The exact image at each tame inertial order in the nonsplit Cartan isogeny

Use the optimal curve $E=389{\rm a}1$, $N=389$, the double-minus subvariety $B=B_q$ of the Cartan Jacobian, and the surjection $\Psi:B[p^a]\twoheadrightarrow E[p^a]$ from [the Cartan isogeny](2026-12-09-a-finite-isogeny-on-the-nonsplit-cartan-jacobian-reading-the-original-one-prime-heegner-classes.md). Suppose
$$
                 v_p(q+1)=a\ge1,\qquad p^a\mid a_q(E).
$$
For each sufficiently large $p$ and every $a$ there are such primes $q$. Indeed the full $p$-adic image of this fixed non-CM curve is $\operatorname{GL}_2(\mathbf Z_p)$ for all sufficiently large $p$. Prescribe Frobenius modulo $p^{a+1}$ conjugate to $\operatorname{diag}(1,-1+p^a)$ and apply Chebotarev.

Among the rational simple isotypic factors of $B$, let $B_t$ be the connected sum of those whose semisimple $q$-inertial characters have exact order $p^t$, for $1\le t\le a$. For a subset $S$ let $B_S=\sum_{t\in S}B_t$. These are abelian subvarieties over $\mathbf Q$: order of the inertial character is unchanged under conjugation of the coefficient field. All multiplicities of each isotypic factor are included. We prove the exact identity of Galois submodules
$$
                       \Psi\bigl(B_S[p^a]\bigr)=E[p^{|S|}].                 \tag{1}
$$
In particular every indicated inertial order occurs. At every such order there is a characteristic-zero modular factor contributing the residual eigensystem of $E$ (this last assertion is about a constituent or congruence, not an integral projection onto any preassigned individual eigenform).

## Annihilating the complementary rational factors

Every rational newform in $B$ has $q$-conductor exponent exactly two. One can use the Chen–Edixhoven isogeny in mixed level at $q$ and the fact that $q$-unramified representations have normalizer-even Cartan invariants, while unramified Steinberg has none (subtract the constants from the permutation representation on the lines). Equivalently, full principal level $q$ permits conductor at most two, and the anti-Cartan part removes the two lower exponents. All representations here have trivial central character. Use the associated two-dimensional $p$-adic representations in the rational Tate space, with $p\ne q$.

For clarity, choose an element $\sigma$ of inertia mapping to a topological generator of its tame quotient. When monodromy is zero, inertia acts through a finite group, and its determinant is trivial. If it had a nonzero invariant vector, semisimplicity and the determinant would make the entire finite inertia action trivial. Thus its invariants have dimension zero and the conductor-two equality forces Swan conductor zero. Its two eigenvalues on $\sigma$ are $\zeta,\zeta^{-1}\ne1$. Frobenius preserves this pair and raises it to the $q$-th power, so the order $d$ divides $q-1$ or $q+1$. Its action is annihilated by the cyclotomic polynomial $\Phi_d(X)$. For nonzero monodromy the representation has special type, i.e. an unramified special representation twisted on inertia by a finite scalar character whose square is trivial. Conductor two forces this character to be the nontrivial tame quadratic. On this part $(\sigma+1)^2=0$. These descriptions apply also to duals. Only $d=p^t$ for $1\le t\le a$ gives $p\mid\Phi_d(1)$, and then $\Phi_{p^t}(1)=p$.

Write $B_0$ for the connected sum of all remaining isotypic factors, excluding every pure $p$-order above. There is an integral polynomial $P_0(X)$ annihilating $V_pB_0$ at $X=\sigma$, with $P_0(1)\in\mathbf Z_p^\times$: take $(X+1)^2$ when needed and one $\Phi_d$ for every remaining finite order. Use the polynomial $1$ if no such factor occurs. We use the inertia operator on Tate modules only; the assertion requires no action of $\sigma$ by algebraic endomorphisms of $B$.

Now $\prod_{t\in S}\Phi_{p^t}(\sigma)$ annihilates $V_pB_S$, hence its integral Tate lattice and its $p^a$-torsion. The target $E[p^a]$ is unramified at $q$. Equivariance of $\Psi$ shows that the left side of (1) is killed by $p^{|S|}$. For the other direction act on $T_pB$ with
$$
                  U_S=P_0(\sigma)\prod_{t\notin S,\ 1\le t\le a}
                                       \Phi_{p^t}(\sigma).
$$
The image lies in $V_pB_S$ because the polynomial kills each complementary rational factor. Integrality puts it in
$$
                    T_pB\cap V_pB_S=T_pB_S.
$$
The equality follows from the torsion-free Tate lattice of $B/B_S$. Reducing the map modulo $p^a$ and using $\Psi$, its image is therefore contained in $\Psi(B_S[p^a])$. But on the unramified target $U_S$ acts as the $p$-unit $P_0(1)$ times $p^{a-|S|}$, and $\Psi$ surjects before this operation. This proves the opposite inclusion in (1). In particular none of the $B_t$ can be empty. The Hecke equivariance in [the local index comparison](2026-12-09-the-analytic-rank-one-heegner-subgroups-and-the-local-index-in-the-cartan-isogeny-test.md) shows that the restriction to $B_t$ has the residual Hecke eigensystem of $E$ in its support. Reduction of the finite torsion-free Hecke algebra then puts a characteristic-zero eigenpacket above this residual maximal ideal.

## The integral intersection and the rank-one test

Let $S_1,\ldots,S_u$ partition $\{1,\ldots,a\}$ and set $k=\max |S_i|$. The finite gluing module of the Tate lattices has a Galois-equivariant surjection
$$
  T_pB\Big/\Big(T_pB_0+\sum_i T_pB_{S_i}\Big)
        \ \twoheadrightarrow\ E[p^a]/E[p^k]\simeq E[p^{a-k}].              \tag{2}
$$
Indeed compose reduction modulo $p^a$ with $\Psi$ and quotient by $E[p^k]$. The numerator surjects, (1) kills the specified summands and $P_0(1)$ being a unit kills the image of $B_0$. In particular dividing into the $a$ individual pure-order factors loses a quotient of order $p^{2(a-1)}$. The depth-$a$ obstruction is an integral feature of their joint lattice.

At the nonanomalous primes of the [rank-one index test](2026-12-09-the-analytic-rank-one-heegner-subgroups-and-the-local-index-in-the-cartan-isogeny-test.md), restriction to a complete $B_S$ gives a local isogeny of exact cokernel order $p^{|S|}$, whether or not its modular factors have analytic rank one. If its factors are multiplicity-one primitive analytic-rank-one forms of conductor $Nq^2$ with the specified signs, the subgroup $H_{B_S}$ of integral Hecke projections of the actual rational Heegner traces is open locally by that proof. Thus simultaneous vanishing of all original one-prime classes forces
$$
                 v_p[B_S(\mathbf Q_p):\overline{H_{B_S}}]\ \ge |S|.
$$
This supplies the full geometric side of that inequality, including arbitrarily large depths. The assertion that the arithmetic index violates the inequality for infinitely many study primes remains open. A rank-one factor identified only over characteristic zero need not by itself carry the congruence: the restriction to a single pure inertial order can read at most one power of $p$.

**References.** Kohen–Pacetti, [Heegner points on Cartan non-split curves](https://arxiv.org/pdf/1403.7801), §§1.4 and 2, for the mixed-level newform correspondence and the three possible local types. The finite isogeny and the integral Hecke comparison are proved in the two linked notes.
