# R1744 — The universal compact norm and the entire divisible capitulation kernel in a fixed wild tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-universal-compact-norm-and-the-entire-divisible-capitulation-kernel-in-a-fixed-wild-tower.md)。以下保留全部证明正文。

# The universal compact norm and the entire divisible capitulation kernel in a fixed wild tower

Keep the sufficiently large nonanomalous ordinary study primes of [the ordinary wild graph](../notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md) for $E:y^2=x^3+225$ and $F=\mathbf Q(\sqrt{-11})$. Take any **fixed** finite tame abelian $p$-field $D/F$ from acyclic split conductors, including $D=F$. Write $G=\operatorname{Gal}(D/F)$, $g=|G|$, $L_m=DF_m$ for the anticyclotomic layers, and $\gamma$ for a wild generator. Put
$$
     K_m=T_p\operatorname{Sel}_{p^\infty}(E/L_m),\qquad
     M_m=E(L_m)^\wedge_p,\qquad
     T_m=\Sha(E/L_m)[p^\infty].
$$
Use the universal compact and point norm lattices
$$
 \mathcal U=\bigcap_m N_{m/0} K_m\subseteq K_0,\qquad
 \mathcal P=\bigcap_m N_{m/0} M_m\subseteq M_0 .
$$
Put $C_m=\ker(T_0\to T_m)$, $C=\bigcup_m C_m$, and let $\pi:K_0\to T_pT_0=K_0/M_0$ be the usual projection. Let $Z$ be the image of $\mathcal U\otimes\mathbf Q_p/\mathbf Z_p$ in $T_0$, obtained using $\pi$ and the natural identification $(T_pT_0)\otimes\mathbf Q_p/\mathbf Z_p=(T_0)_{\rm div}$.

Then
$$
 \boxed{\quad
      \mathcal U\otimes\mathbf Q_p\simeq\mathbf Q_p[G],\qquad
      \mathcal P\otimes\mathbf Q_p=(\mathcal U\cap M_0)\otimes\mathbf Q_p,
      \qquad C_{\rm div}=Z .
       \quad}                                                       \tag{1}
$$
More precisely, if $s=\operatorname{rank}_{\mathbf Z_p}\mathcal P$ and $r=\operatorname{rank}_{\mathbf Z_p}M_0$, then
$$
 \begin{split}
       \operatorname{length} C_m&=(g-s)m+O_{D,p}(1),\\
       v_p[M_0:N_{m/0}M_m]&=(r-s)m+O_{D,p}(1).
 \end{split}                                                        \tag{2}
$$
There is $c$ independent of $m$ such that $Z[p^{m-c}]\subseteq C_m\subseteq C[p^m]$ for all $m\ge c$, and $C/Z$ is finite. Even the kernel of restriction on the whole $p$-primary Weil–Châtelet group has the same divisible part and growth. No finiteness of $T_0$ is used.

In particular over $F$ itself the entire divisible kernel has corank **at most one**, and is zero precisely when the unique universal compact norm line is a point line over $\mathbf Q_p$. If the original usual primary is infinite, its even corank is at least two. A positive-corank divisible subgroup must then survive in the direct limit over the pure wild tower. The simultaneous point representation in the high wild orbit theorem uses tame fields that can vary with the precision.

## A single integral matrix in the tower

We give details of compatibility since the auxiliary test primes need not split throughout an infinite extension. At every finite level and precision use the ordinary split graph over the group algebra. Set $\Gamma=\langle\gamma\rangle\simeq\mathbf Z_p$ and
$$
             \Lambda=\mathbf Z_p[G][[\Gamma]]
                         =\mathbf Z_p[G][[X]],\quad X=\gamma-1 .
$$
The graph matrices have a fixed odd size $d+1$ where $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. They are alternating and present the full finite Selmer groups as kernels. At a pair of bounds $(N,t)$ they specialize compatibly to *every* smaller level $0\le m\le N$ and precision $b\le t$. Indeed project the free parameters of the relaxed graph, at the auxiliary places split throughout $L_N$ and the necessary division field, to any of the indicated quotients. The ordinary conditions at $p$ are kernels on the étale line, hence preserved. All lower graph parameters are obtained, and uniqueness identifies the specialized graph. This is compatibility of the matrix. The natural maps on its finite Selmer kernels are given by the same parameter projection, even though such kernel maps need not be surjective. They correspond to trace in the field variable and the ordinary coefficient projection in precision.

At each pair $(m,b)$ both the possible matrices and all identifications of their kernels with the actual finite groups form finite sets. Along an increasing sequence $(N,t)$ choose successively constant subsequences on all fixed pairs. The resulting matrices and kernel identifications are compatible on the entire countable grid. Taking limits gives one alternating matrix $A$ over $\Lambda$, with
$$
      \varprojlim_m K_m=\ker_\Lambda A,\qquad
        K_0=\ker_{\mathbf Z_p[G]} A(0).
$$
The inverse limit is by trace. Its image under $X=0$ is exactly $\mathcal U$. In fact any element in the intersection has compatible lifts to each finite tower by taking traces of one highest lift. The spaces of choices are compact and closed in the product of the $K_m$, giving an infinite lift. The same compactness statement holds for $\mathcal P$.

## The rank of the universal norm

For every tame character $\theta$ pass to its integer ring $\mathcal O_\theta$ and the matrix $A_\theta(X)$. By [multiplicity one at high wild characters](../notes/2026-12-10-exact-compact-selmer-multiplicity-one-for-every-high-wild-character-over-each-fixed-split-field.md), its specialization $X=\psi(\gamma)-1$ at each sufficiently high wild character has kernel of dimension one over the coefficient field. Consequently the generic rank of $A_\theta$ is exactly $d$. It is at least $d$ by one nonzero minor and at most $d$ by odd alternation. Its kernel over the fraction field is a line.

The image of the integral kernel at $X=0$ has rank exactly one over the coefficient ring. To see nonvanishing, take the nonzero column of submaximal Pfaffians and divide it by the highest power of $X$ common to all entries. The resulting vector is still in the kernel since $X$ is a nonzerodivisor. Its constant is nonzero. All such constants are collinear by vanishing of two-by-two minors of any two kernel vectors before specialization. These computations recover the rational character components of the original image. Indeed after scalar extension to a splitting field the character idempotents have a common bounded denominator $g$ on the whole power series ring. Thus a solution after character evaluation lifts in the corresponding idempotent factor after clearing a fixed denominator, and evaluation commutes with this operation. This proves the first assertion of (1).

## Actual norms and the lower bound for capitulation

Choose $a$ from the high multiplicity theorem. For any trace-compatible $U_m\in K_m$ and $m\ge a$, all components with wild order above $p^a$ are points over $\mathbf Q_p$. Hence
$$
                      (\gamma^{p^a}-1)U_m\in M_m                      \tag{3}
$$
by saturation. If $U_0\in M_0$, a second operator gives
$$
                 (1+\gamma+\cdots+\gamma^{p^a-1})U_m\in M_m .
$$
Indeed it kills all nontrivial characters of order at most $p^a$, while the trivial wild projection of $U_m$ is $p^{-m}\operatorname{res}_{L_m/D}U_0$ by trace. Once again saturation gives integrality. Taking traces yields
$$
              p^a(\mathcal U\cap M_0)\subseteq\mathcal P
                        \subseteq\mathcal U\cap M_0.                  \tag{4}
$$
This proves the second assertion of (1).

For arbitrary $U_0\in\mathcal U$ take a compatible family as above. In $K_m/M_m$ the image of $U_m$ is fixed by $\gamma^{p^a}$ by (3). The full norm thus gives
$$
          \operatorname{res}_{L_m/D}\pi(U_0)
                    \in p^{m-a} T_p T_m                             \tag{5}
$$
under the maps of compact quotients. Dividing by $p^{m-a}$ in the associated divisible groups, the class represented by $\pi(U_0)/p^{m-a}$ is killed over $L_m$. Put $h=\operatorname{rank}\pi(\mathcal U)=g-s$. The saturation of $\pi(\mathcal U)$ inside $T_pT_0$ contains it with a fixed finite index, say killed by $p^{c_0}$. Thus $Z$ has corank $h$ and $Z[p^{m-a-c_0}]\subseteq C_m$ for $m\ge a+c_0$. In particular $Z\subseteq C$.

## Matching upper bound from the entire Weil–Châtelet kernel

Let $W_m$ denote the kernel of restriction on $H^1(D,E)[p^\infty]$. By inflation-restriction this is
$$
       H^1(\operatorname{Gal}(L_m/D),E(L_m))
                 =H^1(\operatorname{Gal}(L_m/D),M_m).
$$
Cohomology in positive degrees here is killed by $p^m$, and completion gives the equality by the cyclic resolution. Write $r_j$ for the multiplicity of $\mathbf Q_p(\zeta_{p^j})$ in $M_m\otimes\mathbf Q_p$ under the wild group, $1\le j\le m$. It is independent of $m\ge j$ by taking invariants. The high multiplicity theorem gives $r_j=g$ for $j>a$. The cyclic Herbrand quotient gives
$$
       v_p[M_0:N_{m/0}M_m]-\operatorname{length} W_m
           =mr-\sum_{j=1}^m r_j=(r-g)m+O_{D,p}(1).                  \tag{6}
$$
Indeed changing an invariant lattice by finite index does not change this difference, since the cyclic quotient for a finite module is one by counting kernels and images. A trivial lattice of rank one contributes $m$, and the full cyclotomic integer ring of order $p^j$ contributes $-1$ since the trace is zero and the determinant of $\gamma-1$ has valuation one.

The norm image contains $\mathcal P+p^m M_0$, so the first term in (6) is at most $(r-s)m+O_{D,p}(1)$. Hence
$$
      (g-s)m-O_{D,p}(1)\le\operatorname{length} C_m
            \le \operatorname{length} W_m\le (g-s)m+O_{D,p}(1)
$$
by (5). This proves both estimates (2). In the union $W=\bigcup W_m$, the images of $W_m$ modulo $Z$ form an increasing sequence of bounded order by the same estimates and $Z[p^{m-a-c_0}]\subset W_m$. Therefore $W/Z$ is finite, and the maximal divisible groups of $C$ and $W$ both equal $Z$. Over $F$, the negative twist has rank one and trivial primary for these sufficiently large primes. The positive ordinary primary is the whole remaining primary, with even corank by the paired lengths. The asserted survival in the direct limit follows.
