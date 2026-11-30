# The complete complementary genus sum on the second inducing field

**会话核验：2026-11-30。** N 指[真 D4 节点及两诱导](R1082-genuine-quartic-class-character-and-two-inductions-through627.md)，O 指[移动 CM 全 Sha 消失与整四槽](R1082-moving-cm-sha-vanishing-and-integral-four-corner-node.md)。本篇仍是原 E137 的 scalar Brandt 向量及完整 137 标，改用实际第二诱导域 Q√−33 的正确 toric 测试。根核实际 split p 的各单位陪集及非零 valuation shells、固定坏位、全 proper 类数、CST normalized β 和真实 Néron period 的全部 p 因子。

Let $E=E_{137}$, where $E_n:y^2=x^3-n^2x$. Fix the classical weight-two scalar Brandt vector $h$ of the original rational curve on the Hamilton quaternion algebra. Here “scalar” describes its coefficient at infinity. The study prime $p$ is supersingular for $E$. Use the separate progression (N1) of the dihedral-node proof, with fixed positive squarefree reference $d$, $(p/11)=(p/19)=-1$, and $(d/p)=1$. Set $K=\mathbf Q(\sqrt{-33})$, $D_K=-132$, $L=\mathbf Q(\sqrt{-627p})$. The field $K$ is fixed and both $19,p$ split in it. On the projective torus of $K$ take the actual character
$$
  \eta_p=\chi_L\circ N_{K/\mathbf Q}
        =\chi_{19p}\circ N_{K/\mathbf Q}.
$$
The equality follows from $\chi_{D_K}\circ N=1$. The two characters of the second induction in (N2) differ by $\eta_p$. The finite conductor of this torus character in the ring-class ordering is $19p$. At either split place $r=19,p$, on the ratio of the two eigenvalues its restriction to the units is the quadratic character of $\mathbf F_r^\times$.

**P1. The spherical test at the varying split prime.** Take as marked vertex any one of the neighbors of a vertex of the split apartment outside the apartment. Equivalently keep $h_p$ spherical and translate the embedding relative to it. With $d^\times t(\mathbf Z_p^\times)=1$, the toric integral of the unit-norm spherical matrix coefficient is
$$
  I_p={1-\Phi(2)\over p-1}={1+1/p\over p-1}.
$$
Indeed the units act transitively on the $p-1$ off-apartment children with stabilizer of index $p-1$. A stabilizer element has coefficient one, and the other cosets have coefficient $\Phi(2)$. The degree-$p+1$ adjacency operator has eigenvalue $a_p(E)=0$, hence $\Phi(1)=0$ and $1+p\Phi(2)=0$. The sum of the nontrivial quadratic character on the other cosets is $-1$. Each shell of nonzero valuation $k$ moves the vertex a distance $|k|+2$ for every unit in the shell, so its entire character integral is zero. This also makes the answer independent of the phase on a uniformizer. With the normalized local factor of the Waldspurger formula one gets
$$
 \beta_p={L_p(1,\chi_K)L_p(1,\operatorname{Ad}\pi)\over
   \zeta_p(2)L_p(1/2,\pi_K\otimes\eta_p)}\,I_p
       ={p\over(p-1)^2}.
 \tag{P1}
$$
Here $\pi=\pi(E)$ is in unitary normalization, the last local Rankin factor is one since the two quadratic twists at $p$ are ramified, the ratio of the two Satake roots of $\pi_p$ is $-1$, and the factor before $I_p$ is $(1-p^{-2})^{-1}$. The split prime $19$ admits the identical fixed test because $a_{19}(E)=0$.

**P2. One choice of marks at every fixed place.** Fix an embedding $K\hookrightarrow B$; such embeddings exist since $2,\infty$ do not split in $K$. At $2$ the local field is $\mathbf Q_2(i)$ and $19p=1\bmod8$, so $\eta_p$ is trivial and the actual original toric line applies. At $3,11$ the field is ramified and the character is locally trivial by (N2). With the spherical endpoint of the ramified torus edge the integral is nonzero: its two unit cosets have matrix coefficients $1$ and $a_r/(r+1)=0$. At $7$ the torus is split, $\eta_p$ is unramified and constant on the progression. Use the spherical apartment test. Its normalized integral is one in the unramified normalization. A fixed fine $7$-mark may be retained by taking all lifts of its class packet.

At $137$, $(-132/137)=(5/137)=-1$, so the torus is nonsplit unramified. The character $\chi_{19p,137}\circ N$ is trivial on it. The local representation is a principal series with trivial central character, the ramified quadratic twist of the good Gaussian spherical principal series. In its induced model the compact group $K_{137}^\times/\mathbf Q_{137}^\times$ acts transitively and freely on $\mathbf P^1(\mathbf Q_{137})$: identify the latter with the rational lines of the two-dimensional field. The stabilizer before passing to the compact group consists of scalars, acting trivially in the induced model. Consequently the torus-invariant functional is nonzero. The translates of the actual nonzero local test vector span the irreducible representation. Choose once a translate with nonzero torus projection. In the $E_1$ presentation this translates the entire physical 136-term quadratic Gauss test, preserving its scalar. It allows a fixed larger conductor for the class enumeration; no claim that a particular unshifted split $137$ test is invariant under this nonsplit torus is required. The local scalar and the translate are independent of $p$. At the remaining primes the local data are unramified with normalized factor one. The infinity vector and quadratic character are trivial on the projective compact real torus. All fixed local choices may equivalently be applied to the embeddings, keeping the global vector $h$ unchanged.

Choose a fixed $f_0$, divisible by $19$ exactly once, so that the fixed local tests are invariant under the units of the corresponding orders (and include every sheet of any retained fine mark). Make $p$ prime to $f_0$. The chosen split test at $p$ is invariant under the units of $\mathbf Z_p+p\mathcal O_{K_p}$. Thus the true finite proper-class sum is
$$
 S(p)=\sum_{A\in\operatorname{Pic}(\mathbf Z+f_0p\mathcal O_K)}
        \eta_p(A)\, h(\iota(A)g_p).
 \tag{P2}
$$
Here $g_p$ carries precisely these local positions, including the off-apartment at $19,p$; repetitions caused by fixed extra level are counted. The original rational Brandt realization makes $S(p)$ rational with a bounded common denominator. Alternatively the entire fixed Gauss factor can be retained in a fixed coefficient field and divided only once. Use the same real scaling for every $p$.

**P3. Exact ratio, including the conductor and period.** Choose one fixed study prime $p_0$ on (N1) sufficiently large to satisfy the preceding conditions. The global period is a fixed nonzero constant times $S(p)/h(f_0p)$, where $h(f)$ is the proper ring class number. Indeed the projective torus is fixed and compact globally, $\pm1$ are its only integral units, and the finite group of components of the indicated order is endowed with uniform mass. For split $p\nmid f_0D_K$, $h(f_0p)/h(f_0)=p-1$. Compare the full Waldspurger formula for $p$ and $p_0$, using the actual matrix coefficient estimates of (P1). The Petersson norm and the adjoint, discriminant, and fixed local factors cancel since the two representations and the torus are the same. An unramified place has normalized factor one even if the unramified character changes. The absolute square can be read as a square for the chosen real vector and quadratic character. Exactly
$$
 {S(p)^2\over S(p_0)^2}={p\over p_0}
 {L(E_{137\cdot19p},1)\,L(E_{137\cdot627p},1)
  \over L(E_{137\cdot19p_0},1)\,L(E_{137\cdot627p_0},1)} .
 \tag{P3}
$$
The character identity behind the two global factors is
$\operatorname{Ind}_K^\mathbf Q\eta_p=\chi_{19p}\oplus\chi_{19p}\chi_{-132}$.
The second twist is the curve with parameter $137\cdot627p$, including the negative fundamental discriminant $-2508p$ of the quadratic character. Both factors are nonzero by (N3). The factor $p/p_0$ comes from $(p-1)^2/(p_0-1)^2$ times the ratio of (P1). It is essential.

Write $A_n=L(E_n,1)/\Omega_n$ with the full minimal real Néron period. For the four positive odd squarefree parameters in (P3), $\Omega_n=\Omega_1/\sqrt n$. Their product ratio gives precisely $p_0/p$. The rank-zero integral BSD formula and the proof (O1)–(O2) yield $v_p(A_{137\cdot19p})=v_p(A_{137\cdot627p})=0$ for all sufficiently large $p$ on the progression. Specifically the groups $\Sha$ have order bounded by $O(p\log(2p))$ and a square order, the fixed possible Tamagawa factors are prime to large $p$, and the rational torsion is uniformly bounded. The algebraic values with $p_0$ and $S(p_0)\ne0$ are fixed. Therefore
$$
                       v_p(S(p))=0
 \tag{P4}
$$
for every sufficiently large $p$ on (N1). This is the second inducing field's complete original scalar complement. Its class group has size proportional to $p-1$; a small absolute bound on the sum was not needed. The $p$-new cusp representation attached to the varying partner is a different test; the calculation here uses the genuine spherical $h_p$. Relating the remaining trivial-character factor to usual $\Sha(E)$ still requires additional input.

The normalized toric formula and variation used here are Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger Formulae*, §2, (2.1), with the local integrals in §3.1 and the variation in Theorem 1.9, https://arxiv.org/pdf/1408.1733 . The integral period and the exact rank-zero BSD input used in (O1)–(O2) are Burungale–Flach, *The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication*, Corollary 2 and Remark 2, pp. 4–5, https://arxiv.org/pdf/2206.09874 .
