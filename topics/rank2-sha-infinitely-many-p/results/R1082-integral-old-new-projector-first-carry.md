# An integral old and new projector and the first coefficient of the entire toric sum

**会话核验：2026-11-30。** 本条接续 [同表示两完整 CM 包](R1082-same-representation-two-fixed-complete-cm-packets.md)，给出真实整旧新幂等、全部补谱的二次 Hecke 筛及原完整周期的一次可除项。主目标仍须该指定全局有号和对无穷研究素数非零。

Use the two fixed CM packets for $I=\mathbf Q(i)$ and $L=\mathbf Q(\sqrt{-d})$, the physical prime and the local and global test normalization of the preceding two-packet result. Write $h$ for its fixed quaternionic form for $E_1$, before twisting by the norm character at $137d$. The original integral target is $P_L/p$ modulo $p$ for the full packet, with $P_I$ a unit. The following identifies its first coefficient without computing a variable quaternionic eigenvector.

**The exact local projector.** Put $G=\mathrm{PGL}_2(\mathbf F_p)$, $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$, $m=p+1$. Let $\tau$ be the actual degree-$p-1$ cuspidal type of the companion, with torus character $\theta(u)=[\bar u/u]$ or its inverse. The two give the same representation. Take the lattice of the two-packet proof, whose reduction has quotient $1$ with kernel $\det\operatorname{Sym}^{p-3}$. Its dual has $1$ as subrepresentation. The $T$-invariants on both lattices are free lines, and the induced pairings between them are perfect, since the torus averaging projector $e_T$ is integral and self-transpose. Choose $v$ on the first invariant line mapping to $1$ in the residue quotient and $\lambda$ on the dual invariant line with $\lambda(v)=1$. Then
$$
 K(g)=\lambda(\tau(g)v)=\operatorname{Tr}(\tau(g)e_T),\qquad
 K(g)\equiv1\bmod p .
$$
The congruence uses the invariant *quotient*, not a splitting of the reduction. The finite sums lie in $\mathbf Z_p$: in the character table the nonsplit entries are $-[u]-[u]^{-1}$ for $u\in\mu_m$, fixed by $p$-Frobenius. The traces are integral at this physical place. The reduction and division by $p$ can also be seen over an unramified lattice. Set $C(g)=(K(g)-1)/p$.

On the permutation module of all $p(p-1)$ oriented markings $G/T$, Schur orthogonality gives, with either consistent right or left kernel convention,
$$
 (e_\tau)_{a,b}=\frac{K(a^{-1}b)}p,\qquad
 (e_{\mathbf 1})_{a,b}=\frac1{p(p-1)}.
$$
Here the coefficient is $\dim(\tau)/[G:T]$, and $\dim\tau^T=1$. Both kernels are symmetric since $\tau$ is realized as the real multiplicity-one summand of this permutation representation. Consequently
$$
 (e_\tau-(p-1)e_{\mathbf 1})_{a,b}=C(a^{-1}b),\qquad
 (e_\tau+e_{\mathbf 1})_{a,b}=C(a^{-1}b)+\frac1{p-1}.
$$
The second is an integral idempotent of rank $p$. The separate rational projectors have a simple $p$ denominator. The row of $C$ has exact sum $-(p-1)$ by the vanishing of the full $\tau$ average. Also $C(g)=0$ for $g\in N_G(T)$: the normalizer acts on the $T$-line through an involution which equals $1$ in the residue field. Thus there are individual nonzero reduced entries of the local row.

The row is explicit. For $h\in G$ choose a matrix representative over $\mathbf F_p$, put $D=(\operatorname{tr}h)^2-4\det h$ and $A=(\operatorname{tr}h)^2/\det h-2$, and choose any rational integer lifts $\widetilde D,\widetilde A$. Let $D_p(X)$ be the integer Dickson polynomial defined by $D_p(z+z^{-1})=z^p+z^{-p}$. For $h$ scalar write $b_h=1$ and otherwise $b_h=0$. The complete physical character modulo $p^2$ is
$$
  \mathcal X(h)=p b_h-
  \frac{1-\widetilde D^{\,p(p-1)/2}}2D_p(\widetilde A)
                      \pmod {p^2},\qquad
 C(g)\equiv\frac{m^{-1}\sum_{t\in T}\mathcal X(gt)-1}{p}\pmod p .
$$
Indeed the power of $\widetilde D$ is its Legendre symbol modulo $p^2$, including $D=0$. At a nonsplit regular element the eigenvalue ratio $u$ has norm one. In the unramified Witt ring $\widetilde A$ reduces to $u+u^{-1}$, and $D'_p(X)$ is divisible by $p$ in $\mathbf Z[X]$. Thus $D_p(\widetilde A)$ is $[u]+[u]^{-1}$ modulo $p^2$. At a split regular element the prefactor vanishes. The nontrivial unipotent and scalar traces are respectively $-1$ and $p-1$, exactly as displayed. Scalar changes of matrix representative multiply $D$ by a square and leave $A$ unchanged. This proves lift-independence of the formula, including both singular cases. These character values may be checked directly from the lattice in Reduzzi, Proposition 4.1 and Theorem 4.2, with $q=p,k=2$ and the inverse determinant twist (https://arxiv.org/pdf/0909.1359, printed pp. 20–21). On a prime-to-$p$ element, lift the eigenvalues of the residual quotient $\det^{-1}(V_{p+1}/\mathscr D V_2)$ by their Teichmüller representatives. The difference of its two symmetric-power traces is zero on split regular elements and $-[u]-[u]^{-1}$ on nonsplit regular elements. On a nontrivial unipotent, cuspidality makes the trivial additive character absent, and conjugation by the split diagonal torus permutes all $p-1$ nontrivial additive characters transitively. Dimension $p-1$ makes each occur once, giving trace $-1$. The scalar value is its dimension.

**One auxiliary Hecke polynomial of degree two.** Use the untwisted definite module with the same actual fixed type at $2$, spherical conditions away from $2,p$, and coefficient $\tau$ at $p$. Denote it by $\mathcal A$. Its integral block at the residual system of $E_1$ is a free line occupied by the companion. Each other residual eigensystem occurs in the coefficient $W=\det\operatorname{Sym}^{p-3}$ by exactness and the fact that coefficient $1$ has dimension one. Each such residual system lifts in that polynomial coefficient module, by integral base change for the definite finite stabilizers and the elementary characteristic-zero lifting lemma for a finite flat Hecke order. It therefore has residual traces of a crystalline representation of weights $\{1,p-1\}$. These are the polynomial lifts used in the preceding proof, not an assertion of crystallinity for the characteristic-zero $\tau$-type.

Choose a norm-one $u\in\mathbf F_{p^2}^\times$ of order $p+1$, and a local inertia element $s$ with $\omega_2(s)=u$. Write $a=[u]+[u]^{-1}$ and $b=[u]^3+[u]^{-3}$, in $\mathbf Z_p$. The trace in the desired residual block on this inertia element is $\bar a$. On every other residual block it is $2$ or $\bar b$. For the irreducible local case this follows from the two exponents $2p-1,p^2-p+1$ on niveau-two inertia, equal to $-3,3$ on the norm-one subgroup. In the reducible case all inertia characters are niveau one, so their values are $1$ there; any extensions do not affect trace. The classification used is Gee–Liu–Savitt, Definitions 4.1.3–4.1.4 and Theorem 4.1.6, https://arxiv.org/pdf/1309.0527 . The three reductions distinguish the desired trace from the other two for sufficiently large $p$.

Fix any accuracy $p^n$. In the simultaneous finite matrix images modulo $p^N$ of all the finitely many genuine characteristic-zero eigensystems of $\mathcal A$, replace $s$ by $s^{p^{2j}}$ for $j$ sufficiently large. This keeps each of the displayed prime-to-$p$ eigenvalues and removes all $p$-parts: the simultaneous residual eigenvalues have orders dividing $p+1$, and the kernel from the residue fields to a fixed finite precision is a $p$-group. A prime-to-$p$ matrix has unique Teichmüller lifts of its residual eigenvalues in an unramified extension, by the finite-order idempotents, also when both are $1$. The traces are consequently exactly $a$, $b$ or $2$ to this accuracy. Include the cyclotomic character in this same finite quotient: its value after exponentiation is $1$ to this accuracy because the initial residual norm was $1$. Finitely many fixed fields unramified at this research prime may simultaneously be required to split completely since inertia acts trivially on them. Chebotarev realizes the simultaneous conjugacy class by arbitrarily many good rational primes $q$. Thus $q\equiv1\bmod p^N$ and, with
$$
                     \mathcal R(T)=(T-2)(T-b),
$$
$\mathcal R(T_q)$ acts by a unit modulo $p$ on the true block and kills the complement modulo $p^n$ on the integral module. To make the last statement integral before choosing $q$, extend scalars to split all eigensystems, compare the fixed lattice to the direct sum of its intersections with the characteristic-zero eigenspaces, and increase $N$ by its finite index exponent. Good Hecke operators are simultaneously semisimple on this definite module after inverting $p$; for example they are commuting self-adjoint operators in its positive characteristic-zero Brandt realization. The same argument permits a rational integer representative of $b$ to arbitrary prescribed accuracy.

**Actual signed first coefficient.** On the fixed set of definite vertices let $\Gamma_x$ denote the finite effective rational stabilizer of the tame marking, and keep the true coefficient $h(x)$ in the fixed $2$-type. Choose the following lift in the integral $\tau$ module:
$$
       \widetilde h(x)=|\Gamma_x|^{-1}
              \sum_{\gamma\in\Gamma_x}\gamma\big(h(x)\otimes v\big).
$$
The action uses the genuine tame coefficient and reduction of the same quaternion at $p$; the group orders are units. This is a section of $h$ after passing to $\overline{\mathcal T}\to1$ and is extended by the actual automorphic covariance at all other frames. The $\mathfrak m$ projection of $\widetilde h$ is therefore a primitive generator. Normalize the companion by this generator. For either packet put
$$
            A_K=P_K(\mathcal R(T_q)\widetilde h).
$$
All prime-to-$p$ changes of test, local norm characters, class elements and stabilizer factors are those of the two-packet proof. On the block $\mathcal R(T_q)$ acts by the same unit in both cases, and for any prescribed $n$ the remaining terms contribute zero modulo $p^n$. In particular $A_I$ is a unit while $A_L/p\bmod p$ gives $P_L/p\bmod p$ up to a genuine unit, taking $n\ge2$.

Explicitly expand the finite sum $A_L$ over its actual CM classes, fixed tame tests, the stabilizer representatives just used, and the good Hecke neighbors. At each term the $p$-pairing is exactly $K(g)$ where $g$ is the product of the true frame changes modulo $p$, after conjugating the local torus to $T$. Everything outside this scalar is a fixed tame coefficient at that vertex and the weight of that actual Hecke term. The coefficients of $\mathcal R(T_q)$ are retained. Replacing $K(g)$ by $1$ in *all* terms gives zero in characteristic zero: the result is the complete fixed $L$-period for $h$ with the twist restored, multiplied by $\mathcal R(a_q(E_1))$. Its primitive $L$ product contains $L(E_{137},1)=0$. Thus the same signed sum with each $K(g)$ replaced by $C(g)$ computes $A_L/p$ exactly. The unramified identity $T_q^2=T_{q^2}+q$ with trivial central character leaves norms $1,q,q^2$ and includes the backtracking scalar. In an adjacency convention parametrizing only cyclic kernels of index $q^2$, the scalar is $q+1$ instead and the cyclic shell omits the one central pair. These are identical correspondences after the scalar term is restored. The local identity for the row sum does not determine this specified signed sum across the three shells. Its nonvanishing modulo $p$ for infinitely many research primes is still necessary for this test to prove the original claim.
