# R2208 — Rigidity at the sharp capitulation rank and all cyclic intermediate fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-rigidity-at-the-sharp-capitulation-rank-and-all-cyclic-intermediate-fields.md)。以下保留全部证明正文。

# Rigidity at the sharp capitulation rank and all cyclic intermediate fields

Write $w(D)=\sum_i(p^{m_i}-1)$ for a finite abelian $p$-group with nontrivial elementary divisors $p^{m_i}$. We use the bound proved in [R2200](../notes/2026-12-12-the-sharp-sum-of-all-elementary-divisor-costs-by-mixed-orbit-polytopes.md). One feature of the equality case is that **every choice** of cocycles representing the given generators generates the new lattice, even for nonabelian Sylow groups.

## Rigidity for a finite group

Let $G$ act on a finite-rank free abelian group $M$, let $P$ be a Sylow $p$-subgroup, and take $D\subset H^1(G,M)[p^\infty]$. Assume
$$
                 \operatorname{rank}M-\operatorname{rank}M^P=w(D).
                 \tag{1}
$$
Put $\Lambda=\mathbf Z_p\otimes M$, $e=|P|^{-1}\sum_{h\in P} h$ on the rational space, and $L=\Lambda\cap\ker e$. Then

1. Restriction identifies $D$ with **all** $H^1(P,\Lambda)$ and $D=H^1(G,M)[p^\infty]$.
2. We have $\Lambda=\Lambda^P\oplus L$. In particular $\operatorname{Tr}_P\Lambda=|P|\Lambda^P$.
3. If $c_i$ represent any generating family of $\operatorname{res}_P D$, the $\mathbf Z_p$-span of all $c_i(h)$ for $h\in P$ equals $L$. Dually, if $D$ has $s$ elementary divisors, $L^*=\operatorname{Hom}_{\mathbf Z_p}(L,\mathbf Z_p)$ needs exactly $s$ generators over $\mathbf Z_p[P]$.

Here and below passage to $\mathbf Z_p$ in the cohomology of integral lattices follows by flat base change of the finite-group cochain complex. We will also use R2200 on full $P$-stable local lattices in the same rational representation or in the rational kernel of averaging. Indeed if $V$ is the underlying rational space over $\mathbf Q$ with a $P$-stable integral lattice $M_0$, any such local lattice lies between $p^a (M_0)_p$ and $p^{-a}(M_0)_p$ for some $a$. Taking the preimage of its subgroup in the common finite quotient gives a $P$-stable integral lattice with the required completion.

The weight $w$ strictly increases under a proper inclusion of finite abelian $p$-groups, and strictly decreases under a proper quotient. For an inclusion use the nested spaces $(p^{j-1}D)[p]$ inside the corresponding spaces of the larger group and the expansion
$$
              w(D)=\sum_{j\ge1}\varphi(p^j)\dim_{\mathbf F_p}(p^{j-1}D)[p].
$$
Equality of all dimensions would give equal cardinalities. Duality gives the quotient assertion. Restriction is injective on the given packet by transfer. Applying R2200 to the full cohomology over $P$ now proves part 1.

The quotient $\Lambda/L$ is a trivial free module. Hence $H^1(P,L)\to H^1(P,\Lambda)$ is surjective. Its source also has weight at most $w(D)$ by (1), so it is an isomorphism. The exact sequence on invariants gives $\Lambda^P\to\Lambda/L$ surjective, proving part 2.

For part 3 every cocycle takes values in $L$ by triviality and torsion-freeness of the quotient. The indicated span $N$ is $P$-stable by the cocycle law and $H^1(P,N)$ surjects onto $H^1(P,L)$. To handle arbitrary local cocycles without assuming that $N$ has a rational model, observe that $N$ is contained in $N_a=N+p^a L$ for every $a\ge1$. Each $N_a$ is full, so R2200 and the above surjectivity force
$$
             H^1(P,N_a)\overset{\sim}{\longrightarrow}H^1(P,L).
$$
Since $L^P=0$, the quotient $L/N_a$ has no $P$-fixed points. A nonzero finite $p$-group with a $p$-group action has nonzero fixed points by orbit counting. Thus $N+pL=L$ and $N=L$. Finally
$$
 (L/pL)^P\simeq H^1(P,L)[p]
$$
by multiplication by $p$. Duality and Nakayama over the local ring $\mathbf Z_p[P]$ give the last assertion.

## Cyclic Sylow groups

Suppose $P=\langle\sigma\rangle$ has order $p^a$. For $0\le j\le a$ let $H_j=\langle\sigma^{p^j}\rangle$ and $I_j=\ker(\mathbf Z_p[P/H_j]\to\mathbf Z_p)$, inflated to $P$. Then
$$
       \boxed{\qquad\Lambda\simeq \Lambda^P\oplus\bigoplus_i I_{m_i}.\qquad}
       \tag{2}
$$
In particular there is no choice of an additional integral gluing datum in (2). Each $m_i\le a$ by transfer. The following argument also proves that simultaneous equality among the character multiplicities is forced.

Write $r_k$ for the multiplicity of $\mathbf Q_p(\zeta_{p^k})$ in $L_{\mathbf Q_p}$ with $\sigma$ acting by the indicated root. Set $L_j=L^{H_j}$. The map
$$
                  (L_j)_P\longrightarrow L_P=H^1(P,L)=D
$$
is injective since $(L/L_j)^P=0$ and coinvariants are cokernels of $\sigma-1$. Here the equality with cohomology uses $\operatorname{Tr}_P L=0$. The image is killed by $p^j$, since $\sum_{i=0}^{p^j-1}\sigma^i$ annihilates $L_j$. Its length is $\sum_{k\le j}r_k$ by the determinant of $\sigma-1$, as $\Phi_{p^k}(1)=p$. Thus
$$
           \sum_{k\le j}r_k\le\sum_i\min(j,m_i)
                      =\sum_{k\le j}\#\{i:m_i\ge k\},
$$
with equality at $j=a$. Both sequences $r_k$ and $\#\{i:m_i\ge k\}$ have the same weighted sum with weights $\varphi(p^k)$ by (1). These weights are strictly increasing for $k\ge1$. Summation by parts forces equality at every $j$. Consequently the image of $(L_j)_P$ is exactly $D[p^j]$.

Choose elementary generators of $D$ and lift each to $x_i\in L_{m_i}$. Sending $\sigma-1$ in $I_{m_i}$ to $x_i$ is well defined, since the cyclic norm of length $p^{m_i}$ kills $x_i$, which suffices by the presentation of that augmentation ideal. Their images span the coinvariants of $L$, hence generate $L$ by Nakayama. Equality of ranks proves (2).

## All intermediate kernels and points

Let $F/k$ be finite Galois with group $G$ and $A/k$ an abelian variety with $A(F)[p]=0$. Take a finite $p$-group $D$ in the Weil–Châtelet restriction kernel to $F$, possibly consisting of usual Tate–Shafarevich classes. Suppose
$$
        \operatorname{rank} A(F)-\operatorname{rank}A(F^P)=w(D).
$$
Use $M=A(F)/A(F)_{\rm tors}$ above. Inflation-restriction and vanishing of $p$-primary cohomology of the finite prime-to-$p$ torsion identify the full $p$-primary kernels with the indicated group cohomology groups. Thus the complete kernel over $k$ on $p$-primary classes is precisely $D$. The same is true over $F^P$ with the restricted classes. The point lattice splits integrally at $p$ as asserted above, with every system of cocycles giving generators of all trace-zero points over $\mathbf Z_p$.

For cyclic $P$ put $k_j=F^{H_j}$. For a pair of fields denote the $p$-primary Weil–Châtelet restriction kernel by $C_p(-,-)$. With $D$ identified with its image over $k_0$ one has, for $0\le j\le a$,
$$
\begin{aligned}
 \operatorname{rank}A(k_j)-\operatorname{rank}A(k_0)
              &=\sum_i(p^{\min(j,m_i)}-1),\\
 C_p(k_0,k_j)&=D[p^j],\\
 C_p(k_j,F)&=\operatorname{res}_{k_j}D\simeq D/D[p^j].
\end{aligned}
\tag{3}
$$
In particular if $D$ consists of locally trivial classes then **every class in every one of these kernels is locally trivial**. For $j\le l\le a$ the kernel $C_p(k_j,k_l)$ is the image of $D[p^l]$ at $k_j$.

Indeed, the invariants of $I_m$ under $H_j$ are identified with $I_{\min(j,m)}$ by using orbit sums. The cyclic cohomology of $H_j$ on $I_m$ is $\mathbf Z/p^{(m-j)_+}$ by the long exact sequence of augmentation, since the permutation module has zero first cohomology and its invariant augmentations are the multiples of the orbit length. The connecting map sends $1$ to the restriction of the original connecting class for $P$. This proves surjectivity and the kernel statement, including the cases of trivial orbits. The same orbit sums show that the trace from $F$ to $k_j$ on the summand $I_m$ has image
$$
                  p^{a-\max(m,j)} I_m^{H_j}.
$$
In fact a basis vector traces to its orbit sum multiplied by the stabilizer size, and any sum of orbit sums with coefficient sum zero lifts from the augmentation ideal. On the fixed summand the trace is multiplication by $p^{a-j}$.

Finally let $E=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, and $U/K$ be finite Galois with $U/\mathbf Q$ Galois and $E(U)[p]=0$. Write $B=U^{\langle c\rangle}$ for complex conjugation $c$. Suppose an original rational $p$-primary packet $D$ killed in $B$ satisfies
$$
                    \operatorname{rank} E(B)=2+w(D).
$$
For either prime type at sufficiently large $p$, R2200 doubles the packet over $K$ by adjoining its $\sqrt{-3}$-multiple. Since $\operatorname{rank}E(U)=2\operatorname{rank}E(B)$ and $\operatorname{rank}E(K)=4$, equality holds over $K$ for the doubled packet and $\operatorname{rank}E(U^P)=4$, where $P$ is Sylow in $\operatorname{Gal}(U/K)$. All the assertions above hold for this doubled packet. Also the full rational $p$-primary kernel to $B$ equals $D$, by strictness of $w$ and R2200. In the cyclic Sylow case (3) determines the entire tower above $U^P$, with each multiplicity doubled. If $c$ normalizes $P$, all $H_j$ are stable and the ranks of the reflection subfields are half those in (3) by the same CM exchange. No cyclicity of $P$ is needed for the integral direct sum or the generation assertion. These consequences of equality do not give a bound on the number of primes for which a nonzero divisible packet exists.
